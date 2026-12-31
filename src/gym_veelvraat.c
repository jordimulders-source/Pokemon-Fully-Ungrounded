#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_camera.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "gym_veelvraat.h"
#include "overworld.h"
#include "script.h"
#include "sound.h"
#include "sprite.h"
#include "task.h"
#include "constants/event_object_movement.h"
#include "constants/event_objects.h"
#include "constants/flags.h"
#include "constants/map_groups.h"
#include "constants/songs.h"
#include "constants/species.h"
#include "constants/vars.h"

/*
 * Gym 5 (Poison, Malos Aires): De Veelvraat.
 * In elke zaal loopt een tamme Gulpin met je mee, die vaten en verslagen trainers heel doorslikt en weer uitspuugt. Leeg past hij door een kier
 * (dan loopt hij rechtdoor tot iets hem tegenhoudt, en is dat eetbaar, dan eet hij het op), met iets erin is hij zwaar genoeg voor een drukplaat,
 * en met twee dingen erin is hij precies zo dik als het gat in de vloer. Een poort is open zolang zijn plaat gewicht heeft of er iets in de poort staat.
 *
 * De stand van een zaal staat in drie tijdelijke variabelen. Die gaan mee in de save en worden gewist bij een warp: een zaal begint dan opnieuw,
 * en een gehaalde zaal (vlag) staat dan open. Een gehaalde zaal gaat ook open zodra hij uit beeld is, zodat je altijd terug naar buiten kunt.
 * Zalen, regels en bewijs: tools/concept/kaarten/veelvraat.py en veelvraat_zoek.cpp. src/data/gym_veelvraat.h komt uit tools/grounded/maptools/gymzaal_veelvraat.py.
 */

#define ZALEN       3
#define ZAAL_X0     1       // kaartcoördinaat van de linkerkolom van een zaal
#define ZAAL_B      13
#define ZAAL_H      9
#define MAX_DING    3
#define MAX_TEGEL   5
#define UIT_X       6       // kolom van de doorgang naar de volgende zaal
#define IN_MAAG     127     // plek van een ding dat in Gulpin zit
#define BUITEN      (-20)   // sjabloon ver buiten de kaart: het object bestaat even niet

enum { VOLG, WACHT, VER, KLAAR };   // VER = aan de andere kant van een kier; KLAAR = de zaal is gehaald

struct VeelWissel
{
    u8 x, y;
    u16 cel[2];
};

struct VeelTegel
{
    char soort;             // A-B poort, a-b drukplaat, G gat
    u8 cel;
    u8 aantal;
    const struct VeelWissel *wissels;
};

struct VeelZaal
{
    const char *kaart;      // 13 x 9, zie veelvraat.py; op de plek van de dingen staat een punt
    struct VeelTegel tegels[MAX_TEGEL];
    u8 aantal, dingen, y0, gulpinId;
    u8 dingId[MAX_DING], dingCel[MAX_DING];
    u8 gulpin;              // beginplek
    u16 vlag;
};

struct Stand
{
    u8 gulpin, modus, maag, laatste, gepraat;
    u8 ding[MAX_DING];
};

#include "data/gym_veelvraat.h"

static const s8 sDX[] = {[DIR_NONE] = 0, [DIR_SOUTH] = 0, [DIR_NORTH] = 0, [DIR_WEST] = -1, [DIR_EAST] = 1};
static const s8 sDY[] = {[DIR_NONE] = 0, [DIR_SOUTH] = 1, [DIR_NORTH] = -1, [DIR_WEST] = 0, [DIR_EAST] = 0};

static void Task_Veel(u8 taskId);

// ---- de stand
static void Lees(u32 z, struct Stand *s)
{
    u16 a = VarGet(VAR_TEMP_0 + 3 * z), b = VarGet(VAR_TEMP_1 + 3 * z), c = VarGet(VAR_TEMP_2 + 3 * z);

    s->gulpin = a & 0x7F;
    s->modus = (a >> 7) & 3;
    s->maag = (a >> 9) & 3;
    s->laatste = (a >> 11) & 3;
    s->ding[0] = b & 0x7F;
    s->ding[1] = (b >> 7) & 0x7F;
    s->ding[2] = c & 0x7F;
    s->gepraat = (c >> 7) & 7;
}

static void Schrijf(u32 z, const struct Stand *s)
{
    VarSet(VAR_TEMP_0 + 3 * z, s->gulpin | s->modus << 7 | s->maag << 9 | s->laatste << 11);
    VarSet(VAR_TEMP_1 + 3 * z, s->ding[0] | s->ding[1] << 7);
    VarSet(VAR_TEMP_2 + 3 * z, s->ding[2] | s->gepraat << 7);
}

static void BeginStand(u32 z, struct Stand *s)
{
    const struct VeelZaal *zaal = &sZalen[z];

    memset(s, 0, sizeof(*s));
    s->gulpin = zaal->gulpin;
    for (u32 i = 0; i < MAX_DING; i++)
        s->ding[i] = i < zaal->dingen ? zaal->dingCel[i] : IN_MAAG;
    if (FlagGet(zaal->vlag))
        s->modus = KLAAR;
}

static bool32 InGym(void)
{
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_HAVENSTAD_GYM)
        && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_HAVENSTAD_GYM);
}

// cel van een kaartplek (zonder MAP_OFFSET) in zaal z, of -1
static s32 CelVan(u32 z, s32 x, s32 y)
{
    x -= ZAAL_X0;
    y -= sZalen[z].y0;
    if (x < 0 || y < 0 || x >= ZAAL_B || y >= ZAAL_H)
        return -1;
    return y * ZAAL_B + x;
}

static u32 ZaalOp(s32 y)
{
    u32 z;

    for (z = 0; z < ZALEN; z++)
        if (y >= sZalen[z].y0 && y < sZalen[z].y0 + ZAAL_H)
            break;
    return z;
}

static s32 Buur(s32 cel, u32 richting)
{
    s32 x = cel % ZAAL_B + sDX[richting], y = cel / ZAAL_B + sDY[richting];

    if (x < 0 || y < 0 || x >= ZAAL_B || y >= ZAAL_H)
        return -1;
    return y * ZAAL_B + x;
}

static struct ObjectEvent *Speler(void)
{
    return &gObjectEvents[gPlayerAvatar.objectEventId];
}

static s32 SpelerCel(u32 z)
{
    return CelVan(z, Speler()->currentCoords.x - MAP_OFFSET, Speler()->currentCoords.y - MAP_OFFSET);
}

static s32 DingOp(u32 z, const struct Stand *s, s32 cel)
{
    for (u32 i = 0; i < sZalen[z].dingen; i++)
        if (s->ding[i] == cel)
            return i;
    return -1;
}

// 0 = zoals getekend (poort dicht, plaat omhoog, gat open), 1 = anders. Dezelfde regels als Spel in veelvraat_zoek.cpp
static u32 TegelStand(u32 z, const struct Stand *s, const struct VeelTegel *t)
{
    if (s->modus == KLAAR)
        return 1;
    if (t->soort == 'G')
        return s->gulpin == t->cel;
    if (DingOp(z, s, t->cel) >= 0)
        return 1;
    if (t->soort >= 'a')
        return s->gulpin == t->cel && s->maag != 0;
    if (s->gulpin == t->cel || SpelerCel(z) == t->cel)
        return 1;
    for (u32 i = 0; i < sZalen[z].aantal; i++)
        if (sZalen[z].tegels[i].soort == t->soort + 'a' - 'A')
            return TegelStand(z, s, &sZalen[z].tegels[i]);
    return 0;
}

static bool32 Vloer(u32 z, const struct Stand *s, s32 cel)
{
    char c;

    if (cel < 0)
        return FALSE;
    c = sZalen[z].kaart[cel];
    if (c == 'A' || c == 'B')
    {
        for (u32 i = 0; i < sZalen[z].aantal; i++)
            if (sZalen[z].tegels[i].cel == cel)
                return TegelStand(z, s, &sZalen[z].tegels[i]);
    }
    return c == '.' || c == 'a' || c == 'b';
}

// ---- tegels en objecten naar de stand zetten
static void ZetTegels(u32 z, bool32 teken)
{
    struct Stand s;
    bool32 plaat = FALSE, poort = FALSE;

    Lees(z, &s);
    for (u32 i = 0; i < sZalen[z].aantal; i++)
    {
        const struct VeelTegel *t = &sZalen[z].tegels[i];
        u32 stand = TegelStand(z, &s, t);
        bool32 anders = FALSE;

        for (u32 k = 0; k < t->aantal; k++)
        {
            const struct VeelWissel *w = &t->wissels[k];
            if (MapGridGetMetatileIdAt(w->x + MAP_OFFSET, w->y + MAP_OFFSET) == (w->cel[stand] & MAPGRID_METATILE_ID_MASK))
                continue;
            anders = TRUE;
            MapGridSetMetatileIdAt(w->x + MAP_OFFSET, w->y + MAP_OFFSET, w->cel[stand]);
            if (teken)
                CurrentMapDrawMetatileAt(w->x + MAP_OFFSET, w->y + MAP_OFFSET);
        }
        if (anders && t->soort != 'G')
        {
            if (t->soort >= 'a')
                plaat = TRUE;
            else
                poort = TRUE;
        }
    }
    if (!teken)
        return;
    if (poort)
        PlaySE(SE_M_STRENGTH);
    else if (plaat)
        PlaySE(SE_SWITCH);
}

static struct ObjectEvent *Object(u32 localId)
{
    u8 id;

    if (TryGetObjectEventIdByLocalIdAndMap(localId, gSaveBlock1Ptr->location.mapNum, gSaveBlock1Ptr->location.mapGroup, &id))
        return NULL;
    return &gObjectEvents[id];
}

static u32 GulpinGfx(u32 maag)
{
    return OBJ_EVENT_GFX_VEEL_GULPIN + maag;
}

static void ZetSjabloon(u32 z, u32 localId, s32 cel, u32 gfx)
{
    for (u32 i = 0; i < OBJECT_EVENT_TEMPLATES_COUNT; i++)
    {
        struct ObjectEventTemplate *t = &gSaveBlock1Ptr->objectEventTemplates[i];
        if (t->localId != localId)
            continue;
        t->x = cel == IN_MAAG ? BUITEN : cel % ZAAL_B + ZAAL_X0;
        t->y = cel == IN_MAAG ? sZalen[z].y0 : cel / ZAAL_B + sZalen[z].y0;
        if (gfx != 0)
            t->graphicsId = gfx;
        return;
    }
}

static void ZetSjablonen(u32 z)
{
    const struct VeelZaal *zaal = &sZalen[z];
    struct Stand s;

    Lees(z, &s);
    // in een gehaalde zaal is Gulpin de stop in het gat, en dus een tegel
    ZetSjabloon(z, zaal->gulpinId, s.modus == KLAAR ? IN_MAAG : s.gulpin, GulpinGfx(s.maag));
    for (u32 i = 0; i < zaal->dingen; i++)
        ZetSjabloon(z, zaal->dingId[i], s.ding[i], 0);
}

static bool32 InGat(u32 z, const struct Stand *s)
{
    return s->modus != KLAAR && sZalen[z].kaart[s->gulpin] == 'G';
}

static void ZetZichtbaar(u32 z)
{
    struct Stand s;
    struct ObjectEvent *obj = Object(sZalen[z].gulpinId);

    Lees(z, &s);
    if (obj != NULL)
        obj->invisible = InGat(z, &s);
}

static void Verdwijn(u32 localId)
{
    struct ObjectEvent *obj = Object(localId);

    if (obj != NULL)
        RemoveObjectEvent(obj);
}

static void Verschijn(void)
{
    TrySpawnObjectEvents(0, 0);
}

static void OpnieuwInZaal(u32 z)
{
    struct Stand s;

    BeginStand(z, &s);
    Schrijf(z, &s);
    ZetSjablonen(z);
}

// ---- specials van de kaartscripts
void Veel_Overgang(void)
{
    for (u32 z = 0; z < ZALEN; z++)
        OpnieuwInZaal(z);
}

void Veel_Laden(void)
{
    for (u32 z = 0; z < ZALEN; z++)
        ZetTegels(z, FALSE);
}

void Veel_Hervat(void)
{
    for (u32 z = 0; z < ZALEN; z++)
        ZetZichtbaar(z);
}

// ---- lopen
// Mag de speler naar deze cel, ook al staat Gulpin er? Ze wisselen dan van plek; zit hij in het gat, dan loop je over hem heen
bool32 Veel_MagErdoor(s16 x, s16 y)
{
    struct Stand s;
    u32 z;

    if (!InGym())
        return FALSE;
    z = ZaalOp(y - MAP_OFFSET);
    if (z == ZALEN)
        return FALSE;
    Lees(z, &s);
    return s.modus == VOLG && CelVan(z, x - MAP_OFFSET, y - MAP_OFFSET) == s.gulpin;
}

static void Stap(struct ObjectEvent *obj, u32 richting, bool32 snel)
{
    ObjectEventForceSetHeldMovement(obj, snel ? GetWalkFastMovementAction(richting) : GetWalkNormalMovementAction(richting));
}

// Op het moment dat de speler een stap inzet: Gulpin gaat naar de cel die de speler verlaat, in hetzelfde tempo
void Veel_SpelerBeweegt(u32 actie)
{
    static const u8 sRichting[] = {DIR_SOUTH, DIR_NORTH, DIR_WEST, DIR_EAST};
    struct ObjectEvent *obj;
    struct Stand s;
    bool32 snel;
    s32 oud, nieuw;
    u32 z, richting;

    if (actie >= MOVEMENT_ACTION_WALK_NORMAL_DOWN && actie <= MOVEMENT_ACTION_WALK_NORMAL_RIGHT)
        snel = FALSE, richting = sRichting[actie - MOVEMENT_ACTION_WALK_NORMAL_DOWN];
    else if (actie >= MOVEMENT_ACTION_PLAYER_RUN_DOWN && actie <= MOVEMENT_ACTION_PLAYER_RUN_RIGHT)
        snel = TRUE, richting = sRichting[actie - MOVEMENT_ACTION_PLAYER_RUN_DOWN];
    else if (actie >= MOVEMENT_ACTION_WALK_FAST_DOWN && actie <= MOVEMENT_ACTION_WALK_FAST_RIGHT)
        snel = TRUE, richting = sRichting[actie - MOVEMENT_ACTION_WALK_FAST_DOWN];
    else
        return;
    if (!InGym())
        return;
    z = ZaalOp(Speler()->currentCoords.y - MAP_OFFSET);
    if (z == ZALEN || (oud = SpelerCel(z)) < 0 || (nieuw = Buur(oud, richting)) < 0)    // hij blijft in zijn eigen zaal
        return;
    Lees(z, &s);
    if (s.modus != VOLG || s.gulpin == oud || (s.gulpin == nieuw && sZalen[z].kaart[nieuw] == 'G'))
        return;

    obj = Object(sZalen[z].gulpinId);
    if (obj != NULL)
    {
        s32 dx = oud % ZAAL_B - s.gulpin % ZAAL_B, dy = oud / ZAAL_B - s.gulpin / ZAAL_B;
        obj->invisible = FALSE;
        if (abs(dx) + abs(dy) == 1)
            Stap(obj, dx < 0 ? DIR_WEST : dx > 0 ? DIR_EAST : dy < 0 ? DIR_NORTH : DIR_SOUTH, snel);
        else
            MoveObjectEventToMapCoords(obj, oud % ZAAL_B + ZAAL_X0 + MAP_OFFSET, oud / ZAAL_B + sZalen[z].y0 + MAP_OFFSET);
    }
    s.gulpin = oud;
    Schrijf(z, &s);
    ZetSjabloon(z, sZalen[z].gulpinId, oud, 0);
}

void Veel_NaStap(void)
{
    s32 y;

    if (!InGym())
        return;
    y = Speler()->currentCoords.y - MAP_OFFSET;
    for (u32 z = 0; z < ZALEN; z++)
    {
        const struct VeelZaal *zaal = &sZalen[z];
        struct Stand s;

        if (y >= zaal->y0 && y < zaal->y0 + ZAAL_H)
        {
            if (SpelerCel(z) == UIT_X)
                FlagSet(zaal->vlag);
            ZetTegels(z, TRUE);
            continue;
        }
        Lees(z, &s);
        if (FlagGet(zaal->vlag) && s.modus != KLAAR && (y < zaal->y0 - 6 || y > zaal->y0 + ZAAL_H + 6))    // uit beeld
        {
            Verdwijn(zaal->gulpinId);
            for (u32 i = 0; i < zaal->dingen; i++)
                Verdwijn(zaal->dingId[i]);
            OpnieuwInZaal(z);
            ZetTegels(z, FALSE);
            Verschijn();
        }
    }
}

// ---- slikken, spugen, de kier en het gat
enum { DOE_SLIK, DOE_SPUUG, DOE_KIER, DOE_TERUG, DOE_GAT };
enum { F_LOOP, F_OPEN, F_VLIEG, F_SLIK, F_KLAAR };
#define tSoort      data[0]
#define tFase       data[1]
#define tTijd       data[2]
#define tZaal       data[3]
#define tDing       data[4]
#define tRichting   data[5]
#define tStappen    data[6]
#define tX          data[7]     // waar het ding vandaan komt of heen gaat, in pixels
#define tY          data[8]
#define VLUCHT      20

static void Start(u32 soort, u32 z, u32 ding, u32 richting, u32 stappen)
{
    u8 taskId = CreateTask(Task_Veel, 80);

    gTasks[taskId].tSoort = soort;
    gTasks[taskId].tZaal = z;
    gTasks[taskId].tDing = ding;
    gTasks[taskId].tRichting = richting;
    gTasks[taskId].tStappen = stappen;
}

static void Beeld(struct ObjectEvent *obj, u32 beeld)
{
    struct Sprite *sprite = &gSprites[obj->spriteId];

    if (obj->graphicsId != OBJ_EVENT_GFX_VEEL_HAP)
        ObjectEventSetGraphicsId(obj, OBJ_EVENT_GFX_VEEL_HAP);
    sprite->animPaused = FALSE;
    StartSpriteAnim(sprite, beeld);
}

static void Maat(struct ObjectEvent *obj, u32 maag, u32 richting)
{
    ObjectEventSetGraphicsId(obj, GulpinGfx(maag));
    gSprites[obj->spriteId].animPaused = FALSE;
    ObjectEventTurn(obj, richting);
}

// Boog tussen (x,y) en de eigen plek; t loopt van 0 (ver) naar VLUCHT (thuis)
static void Boog(struct ObjectEvent *obj, s32 x, s32 y, s32 t)
{
    struct Sprite *sprite = &gSprites[obj->spriteId];

    sprite->x2 = x * (VLUCHT - t) / VLUCHT;
    sprite->y2 = y * (VLUCHT - t) / VLUCHT - t * (VLUCHT - t) / 5;
}

static void NaarVoren(struct ObjectEvent *obj, bool32 aan)
{
    obj->fixedPriority = aan;
    gSprites[obj->spriteId].oam.priority = aan ? 1 : 2;
    if (aan)
        gSprites[obj->spriteId].subspriteTableNum = 0;
}

static void KlaarMetTaak(u8 taskId)
{
    DestroyTask(taskId);
    ScriptContext_Enable();
}

static void Task_Veel(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    const struct VeelZaal *zaal = &sZalen[task->tZaal];
    struct ObjectEvent *gulpin = Object(zaal->gulpinId), *ding = Object(zaal->dingId[task->tDing]);
    struct Stand s;

    Lees(task->tZaal, &s);
    if (gulpin == NULL)
    {
        ZetSjablonen(task->tZaal);
        ZetTegels(task->tZaal, TRUE);
        KlaarMetTaak(taskId);
        return;
    }
    switch (task->tFase)
    {
    case F_LOOP:                // door de kier, of terug
        UnfreezeObjectEvent(gulpin);
        if (ObjectEventIsMovementOverridden(gulpin) && !ObjectEventClearHeldMovementIfFinished(gulpin))
            break;
        if (task->tStappen != 0)
        {
            task->tStappen--;
            ObjectEventSetHeldMovement(gulpin, GetWalkFastMovementAction(task->tRichting));
            break;
        }
        ZetSjablonen(task->tZaal);
        if ((task->tSoort == DOE_KIER && s.maag == 0) || task->tSoort == DOE_TERUG)
        {
            task->tFase = F_KLAAR;
            break;
        }
        if (task->tSoort == DOE_GAT)
        {
            task->tX = gulpin->currentCoords.x * 16;
            task->tY = gulpin->currentCoords.y * 16;
            MoveObjectEventToMapCoords(gulpin, s.gulpin % ZAAL_B + ZAAL_X0 + MAP_OFFSET, s.gulpin / ZAAL_B + zaal->y0 + MAP_OFFSET);
            task->tX -= gulpin->currentCoords.x * 16;
            task->tY -= gulpin->currentCoords.y * 16;
            NaarVoren(gulpin, TRUE);
            Boog(gulpin, task->tX, task->tY, 0);
            PlaySE(SE_LEDGE);
            task->tTijd = 0;
            task->tFase = F_VLIEG;
            break;
        }
        Beeld(gulpin, 0);
        task->tTijd = 0;
        task->tFase = F_OPEN;
        break;
    case F_OPEN:                // de bek gaat open
        if (++task->tTijd == 6)
            Beeld(gulpin, 1);
        if (task->tTijd < 12)
            break;
        if (task->tSoort == DOE_SPUUG)
        {
            Verschijn();
            ding = Object(zaal->dingId[task->tDing]);
            PlaySE(SE_M_SPIT_UP);
        }
        if (ding != NULL)
        {
            task->tX = (gulpin->currentCoords.x - ding->currentCoords.x) * 16;
            task->tY = (gulpin->currentCoords.y - ding->currentCoords.y) * 16 - 4;
            NaarVoren(ding, TRUE);
            if (task->tSoort == DOE_SPUUG)
                Boog(ding, task->tX, task->tY, 0);
        }
        if (task->tSoort != DOE_SPUUG)
            PlaySE(SE_M_HORN_ATTACK);
        task->tTijd = 0;
        task->tFase = F_VLIEG;
        break;
    case F_VLIEG:
        task->tTijd++;
        if (task->tSoort == DOE_GAT)
            Boog(gulpin, task->tX, task->tY, task->tTijd);
        else if (ding != NULL)
            Boog(ding, task->tX, task->tY, task->tSoort == DOE_SPUUG ? task->tTijd : VLUCHT - task->tTijd);
        if (task->tTijd < VLUCHT)
            break;
        task->tTijd = 0;
        if (task->tSoort == DOE_GAT)
        {
            NaarVoren(gulpin, FALSE);
            PlaySE(SE_M_HEADBUTT);
            ZetZichtbaar(task->tZaal);
            task->tFase = F_KLAAR;
            break;
        }
        if (ding != NULL)
        {
            NaarVoren(ding, FALSE);
            if (task->tSoort != DOE_SPUUG)
                RemoveObjectEvent(ding);
        }
        PlaySE(task->tSoort == DOE_SPUUG ? SE_M_HEADBUTT : SE_M_BITE);
        task->tFase = F_SLIK;
        break;
    case F_SLIK:                // kauwen, plat, terugveren
        if (task->tTijd % 8 == 0)
        {
            if (task->tTijd == 24 || (task->tSoort == DOE_SPUUG && task->tTijd == 8))
            {
                Maat(gulpin, s.maag, s.modus == VER ? DIR_SOUTH : GetOppositeDirection(task->tRichting));
                ZetSjablonen(task->tZaal);
                task->tFase = F_KLAAR;
                break;
            }
            Beeld(gulpin, task->tSoort == DOE_SPUUG ? 4 : 2 + task->tTijd / 8);
        }
        task->tTijd++;
        break;
    case F_KLAAR:
        ZetTegels(task->tZaal, TRUE);
        KlaarMetTaak(taskId);
        break;
    }
}

// Het ding waar je tegen praat. VAR_RESULT: 0 = Gulpin kan het slikken, 1 = Gulpin is er niet bij, 2 = hij zit vol. VAR_0x8005 = het is de eerste keer
static s32 KanSlikken(u32 *zaal, struct Stand *s)
{
    u32 z = ZaalOp(Speler()->currentCoords.y - MAP_OFFSET);

    gSpecialVar_Result = 1;
    if (z == ZALEN)
        return -1;
    *zaal = z;
    Lees(z, s);
    if (s->modus != VOLG)
        return -1;
    if (s->maag > 1)
    {
        gSpecialVar_Result = 2;
        return -1;
    }
    for (u32 i = 0; i < sZalen[z].dingen; i++)
    {
        if (sZalen[z].dingId[i] == gSpecialVar_LastTalked)
        {
            gSpecialVar_0x8005 = !(s->gepraat >> i & 1);
            gSpecialVar_Result = 0;
            return i;
        }
    }
    return -1;
}

void Veel_Kan(void)
{
    struct Stand s;
    u32 z;

    KanSlikken(&z, &s);
}

void Veel_Slik(void)
{
    struct Stand s;
    u32 z;
    s32 i = KanSlikken(&z, &s);

    if (i < 0)
    {
        ScriptContext_Enable();
        return;
    }
    s.gepraat |= 1 << i;
    s.ding[i] = IN_MAAG;
    s.laatste = i;
    s.maag++;
    Schrijf(z, &s);
    Start(DOE_SLIK, z, i, Speler()->facingDirection, 0);
}

static bool32 Spuug(u32 z, struct Stand *s, u32 richting)
{
    s32 naar = Buur(s->gulpin, richting);
    u32 i = s->laatste;

    if (s->maag == 0 || !Vloer(z, s, naar) || DingOp(z, s, naar) >= 0 || SpelerCel(z) == naar)
        return FALSE;
    if (s->ding[i] != IN_MAAG)
        for (i = 0; s->ding[i] != IN_MAAG; i++)
            ;
    s->ding[i] = naar;
    s->maag--;
    Schrijf(z, s);
    ZetSjabloon(z, sZalen[z].dingId[i], naar, 0);
    Start(DOE_SPUUG, z, i, richting, 0);
    return TRUE;
}

// Gulpin aangesproken. VAR_RESULT: 0 = loopt mee, 1 = wacht, 2 = hij zit in het gat; VAR_0x8005 = hoeveel er in zit
void Veel_Gulpin(void)
{
    u32 z = ZaalOp(Speler()->currentCoords.y - MAP_OFFSET);
    struct Stand s;

    gSpecialVar_Result = 2;
    if (z == ZALEN)
        return;
    Lees(z, &s);
    gSpecialVar_0x8005 = s.maag;
    if (!InGat(z, &s))
        gSpecialVar_Result = s.modus == WACHT;
}

void Veel_Wissel(void)
{
    u32 z = ZaalOp(Speler()->currentCoords.y - MAP_OFFSET);
    struct Stand s;

    if (z == ZALEN)
        return;
    Lees(z, &s);
    s.modus = s.modus == VOLG ? WACHT : VOLG;
    Schrijf(z, &s);
}

// VAR_RESULT: TRUE = hij spuugt (waitstate), FALSE = er is geen plek achter hem
void Veel_Spuug(void)
{
    u32 z = ZaalOp(Speler()->currentCoords.y - MAP_OFFSET);
    struct Stand s;

    gSpecialVar_Result = FALSE;
    if (z == ZALEN)
        return;
    Lees(z, &s);
    gSpecialVar_Result = Spuug(z, &s, Speler()->facingDirection);
}

// VAR_RESULT: 0 = er gebeurt iets (waitstate), 1 = Gulpin is er niet bij, 2 = te dik voor de kier, 3 = er staat iets vlak achter de kier, 4 = geen plek om te spugen
void Veel_Kier(void)
{
    u32 z = ZaalOp(Speler()->currentCoords.y - MAP_OFFSET), richting = Speler()->facingDirection, n;
    struct Stand s;
    s32 kier, cel, volgende, i;

    gSpecialVar_Result = 1;
    if (z == ZALEN)
        return;
    Lees(z, &s);
    kier = Buur(SpelerCel(z), richting);
    if (s.modus == VOLG)
    {
        if (s.maag != 0)
        {
            gSpecialVar_Result = 2;
            return;
        }
        cel = Buur(kier, richting);
        if (!Vloer(z, &s, cel) || DingOp(z, &s, cel) >= 0)
        {
            gSpecialVar_Result = 3;
            return;
        }
        for (n = 2; Vloer(z, &s, volgende = Buur(cel, richting)) && DingOp(z, &s, volgende) < 0; n++)
            cel = volgende;
        s.gulpin = cel;
        s.modus = VER;
        i = volgende < 0 ? -1 : DingOp(z, &s, volgende);
        if (i >= 0)
        {
            s.ding[i] = IN_MAAG;
            s.laatste = i;
            s.maag = 1;
        }
        Schrijf(z, &s);
        // hij staat achter of naast de speler: eerst naar de cel van de speler, dan pas rechtdoor
        {
            struct ObjectEvent *obj = Object(sZalen[z].gulpinId);
            if (obj != NULL)
                MoveObjectEventToMapCoords(obj, Speler()->currentCoords.x, Speler()->currentCoords.y);
        }
        gSpecialVar_Result = 0;
        Start(DOE_KIER, z, i < 0 ? 0 : i, richting, n);
        return;
    }
    if (s.modus != VER)
        return;
    // hij staat in een rechte lijn achter de kier
    for (n = 1, cel = kier; cel >= 0 && cel != s.gulpin; n++)
        cel = Buur(cel, richting);
    if (cel < 0)
        return;
    if (s.maag != 0)
    {
        gSpecialVar_Result = Spuug(z, &s, richting) ? 0 : 4;
        return;
    }
    s.gulpin = SpelerCel(z);
    s.modus = VOLG;
    Schrijf(z, &s);
    gSpecialVar_Result = 0;
    Start(DOE_TERUG, z, 0, GetOppositeDirection(richting), n);
}

// VAR_RESULT: 0 = Gulpin springt erin (waitstate), 1 = hij is er niet bij, 2 = hij is niet dik genoeg, 3 = er zit er al een in (gehaalde zaal)
void Veel_Gat(void)
{
    u32 z = ZaalOp(Speler()->currentCoords.y - MAP_OFFSET);
    struct Stand s;

    gSpecialVar_Result = 1;
    if (z == ZALEN)
        return;
    Lees(z, &s);
    if (s.modus == KLAAR)
        gSpecialVar_Result = 3;
    if (s.modus != VOLG)
        return;
    if (s.maag != 2)
    {
        gSpecialVar_Result = 2;
        return;
    }
    s.gulpin = Buur(SpelerCel(z), Speler()->facingDirection);
    Schrijf(z, &s);
    gSpecialVar_Result = 0;
    Start(DOE_GAT, z, 0, Speler()->facingDirection, 0);
}
