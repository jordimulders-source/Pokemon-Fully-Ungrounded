#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_camera.h"
#include "field_player_avatar.h"
#include "field_specials.h"
#include "fieldmap.h"
#include "gym_lont.h"
#include "overworld.h"
#include "palette.h"
#include "script.h"
#include "sound.h"
#include "sprite.h"
#include "task.h"
#include "constants/event_objects.h"
#include "constants/flags.h"
#include "constants/maps.h"
#include "constants/songs.h"

// Gym 3 (San Picante): De Lont.
// Met een zak kruit laat de speler op elke tegel een spoor achter. Steekt hij het bij de oven aan, dan rent de vlam de lijst van tegels af,
// met de camera erachteraan. Alles wat recht naast het spoor staat, vat vlam: korven gaan branden, touwen breken en trekken aan hun brug of hek.
// Komt de speler op zijn eigen spoor, dan vervalt de lus ertussen. De zaal zelf (tegels, plekken) komt uit tools/concept/kaarten/lont.py
// via tools/grounded/maptools/gymzaal_lont.py, dat src/data/gym_lont.h schrijft.

#define ZAAL_X0     2       // kaartcoördinaat van de linkerkolom van een zaal
#define ZAAL_B      15
#define ZAAL_H      9
#define MAX_KORVEN  3
#define MAX_TOUWEN  5
#define GEEN        0xFF
#define TAG_VLAM    0x4C4F  // 'LO'
#define TAG_VLAMMETJE 0x4C50

struct LontWissel
{
    u8 x, y;
    u16 cel[2];             // metatile en botsing, voor en na
};

struct LontGroep
{
    const struct LontWissel *wissels;
    u16 aantal;
    u16 vlag;
    u8 x, y;                // waar de camera heen kijkt: de brug, het hek of de deur
};

struct LontZaal
{
    u8 y0, y1;              // bovenste en onderste gang
    u8 aantalKorven, aantalTouwen;
    u8 korven[MAX_KORVEN][2];
    u8 touwen[MAX_TOUWEN][2];
    u8 groepen[MAX_TOUWEN];
    u8 deur;                // groep van de deur; zijn vlag is ook 'zaal gehaald'
};

#include "data/gym_lont.h"

enum { SPOOR_GEEN, SPOOR_KRUIT, SPOOR_AS, SPOOR_ROET };
enum { VLAM_VAST, VLAM_KOP, VLAM_STAART };

struct Lont
{
    bool8 draagt;           // de speler heeft een zak kruit
    bool8 uitgelegd;
    u8 zaal;
    u8 n;                   // lengte van de lont
    u8 x[ZAAL_B * ZAAL_H];
    u8 y[ZAAL_B * ZAAL_H];
    u8 vak[ZAAL_H][ZAAL_B]; // soort << 4 | verbindingen (1 noord, 2 zuid, 4 west, 8 oost)
    u8 korfSprite[MAX_KORVEN];
};

static EWRAM_DATA struct Lont sLont = {0};

static void Task_Lont(u8 taskId);
static void Task_Vlam(u8 taskId);
static void SpriteCB_Vlam(struct Sprite *sprite);

static const u32 sVlam_Gfx[] = INCGFX_U32("graphics/gym_lont/vlam.png", ".4bpp");
static const u32 sVlammetje_Gfx[] = INCGFX_U32("graphics/gym_lont/vlammetje.png", ".4bpp");
static const u16 sVlam_Pal[] = INCGFX_U16("graphics/gym_lont/vlam.png", ".gbapal");

static const struct SpriteSheet sVlamSheets[] =
{
    {.data = sVlam_Gfx, .size = sizeof(sVlam_Gfx), .tag = TAG_VLAM},
    {.data = sVlammetje_Gfx, .size = sizeof(sVlammetje_Gfx), .tag = TAG_VLAMMETJE},
};
static const struct SpritePalette sVlamPalette = {.data = sVlam_Pal, .tag = TAG_VLAM};

static const struct OamData sOam_Vlam = {.shape = SPRITE_SHAPE(16x32), .size = SPRITE_SIZE(16x32), .priority = 2};
static const struct OamData sOam_Vlammetje = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 2};

static const union AnimCmd sAnim_Vlam[] =
{
    ANIMCMD_FRAME(0, 6), ANIMCMD_FRAME(8, 6), ANIMCMD_FRAME(16, 6), ANIMCMD_FRAME(24, 6), ANIMCMD_JUMP(0),
};
static const union AnimCmd sAnim_Vlammetje[] =
{
    ANIMCMD_FRAME(0, 6), ANIMCMD_FRAME(4, 6), ANIMCMD_FRAME(8, 6), ANIMCMD_FRAME(12, 6), ANIMCMD_JUMP(0),
};
static const union AnimCmd *const sAnims_Vlam[] = {sAnim_Vlam};
static const union AnimCmd *const sAnims_Vlammetje[] = {sAnim_Vlammetje};

static const struct SpriteTemplate sTemplate_Vlam =
{
    .tileTag = TAG_VLAM, .paletteTag = TAG_VLAM, .oam = &sOam_Vlam, .anims = sAnims_Vlam, .callback = SpriteCB_Vlam,
};
static const struct SpriteTemplate sTemplate_Vlammetje =
{
    .tileTag = TAG_VLAMMETJE, .paletteTag = TAG_VLAM, .oam = &sOam_Vlammetje, .anims = sAnims_Vlammetje, .callback = SpriteCB_Vlam,
};

static bool32 InDeGym(void)
{
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_WOESTIJNDORP_GYM) && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_WOESTIJNDORP_GYM);
}

// ---- vlammen
#define sLeven  data[0]     // beeldjes tot hij dooft; 0 = blijft
#define sDx     data[1]
#define sDy     data[2]

static void SpriteCB_Vlam(struct Sprite *sprite)
{
    s32 x, y;

    sprite->x += sprite->sDx;
    sprite->y += sprite->sDy;
    if (sprite->sLeven != 0 && --sprite->sLeven == 0)
    {
        DestroySprite(sprite);
        return;
    }
    // buiten beeld verbergen: de hoogte in OAM telt maar tot 256 en komt anders bovenaan terug
    x = sprite->x + gSpriteCoordOffsetX;
    y = sprite->y + gSpriteCoordOffsetY;
    sprite->invisible = (x < -16 || x > DISPLAY_WIDTH + 16 || y < -24 || y > DISPLAY_HEIGHT + 24);
    SetObjectSubpriorityByElevation(3, sprite, 1);
}

static u8 MaakVlam(const struct SpriteTemplate *template, s16 x, s16 y, s16 dy)
{
    u8 spriteId;

    x += MAP_OFFSET;
    y += MAP_OFFSET;
    SetSpritePosToOffsetMapCoords(&x, &y, 8, dy);
    spriteId = CreateSpriteAtEnd(template, x, y, 0);
    if (spriteId != MAX_SPRITES)
    {
        gSprites[spriteId].coordOffsetEnabled = TRUE;
        StartSpriteAnim(&gSprites[spriteId], 0);
        SpriteCB_Vlam(&gSprites[spriteId]);
    }
    return spriteId;
}

static u8 MaakKorfVlam(u32 x, u32 y)
{
    return MaakVlam(&sTemplate_Vlam, x, y, -14);
}

static void DoofVlam(u8 *spriteId)
{
    if (*spriteId < MAX_SPRITES && gSprites[*spriteId].inUse && gSprites[*spriteId].callback == SpriteCB_Vlam)
        DestroySprite(&gSprites[*spriteId]);
    *spriteId = MAX_SPRITES;
}

// ---- tegels
static void ZetGroep(u32 g, u32 stand, bool32 teken)
{
    u32 i;
    const struct LontGroep *groep = &sGroepen[g];

    for (i = 0; i < groep->aantal; i++)
    {
        const struct LontWissel *w = &groep->wissels[i];
        MapGridSetMetatileIdAt(w->x + MAP_OFFSET, w->y + MAP_OFFSET, w->cel[stand]);
        if (teken)
            CurrentMapDrawMetatileAt(w->x + MAP_OFFSET, w->y + MAP_OFFSET);
    }
}

static u8 *Vak(s32 x, s32 y)
{
    x -= ZAAL_X0;
    y -= sZalen[sLont.zaal].y0;
    if (x < 0 || x >= ZAAL_B || y < 0 || y >= ZAAL_H || y > sZalen[sLont.zaal].y1 - sZalen[sLont.zaal].y0)
        return NULL;
    return &sLont.vak[y][x];
}

// Aangeroepen door field_camera.c na elke getekende metatile: legt het spoor over de vloer, onder de speler.
void LontTekenSpoor(u32 offset, s32 x, s32 y, u32 laag)
{
    u32 i;
    u8 *vak;

    if (!InDeGym())
        return;
    vak = Vak(x - MAP_OFFSET, y - MAP_OFFSET);
    if (vak == NULL || *vak >> 4 == SPOOR_GEEN)
        return;
    for (i = 0; i < 4; i++)
    {
        u32 plek = offset + (i & 1) + (i >> 1) * 0x20;
        if (laag == METATILE_LAYER_TYPE_COVERED && (gOverworldTilemapBuffer_Bg2[plek] & 0x3FF) != 0) // hier staat al iets op de vloer (een dicht hek)
            continue;
        if (laag == METATILE_LAYER_TYPE_NORMAL) // er hangt iets boven deze cel: de vloer mag een laag zakken
            gOverworldTilemapBuffer_Bg3[plek] = gOverworldTilemapBuffer_Bg2[plek];
        gOverworldTilemapBuffer_Bg2[plek] = sSpoorTegels[(*vak >> 4) - 1][*vak & 15][i];
    }
}

static void ZetVak(s32 x, s32 y, u32 waarde)
{
    u8 *vak = Vak(x, y);

    if (vak != NULL && *vak != waarde)
    {
        *vak = waarde;
        CurrentMapDrawMetatileAt(x + MAP_OFFSET, y + MAP_OFFSET);
    }
}

static void VeegSpoor(void)
{
    s32 x, y;
    s32 y0 = sZalen[sLont.zaal].y0;

    for (y = 0; y < ZAAL_H; y++)
        for (x = 0; x < ZAAL_B; x++)
            if (sLont.vak[y][x] != 0)
                ZetVak(x + ZAAL_X0, y + y0, 0);
    sLont.n = 0;
}

static u32 Richting(u32 van, u32 naar)
{
    if (sLont.y[naar] < sLont.y[van])
        return 1;
    if (sLont.y[naar] > sLont.y[van])
        return 2;
    return sLont.x[naar] < sLont.x[van] ? 4 : 8;
}

static u32 Verbindingen(u32 i)
{
    u32 m = 0;

    if (i > 0)
        m |= Richting(i, i - 1);
    if (i + 1 < sLont.n)
        m |= Richting(i, i + 1);
    return m;
}

static void TekenLont(u32 i, u32 soort)
{
    ZetVak(sLont.x[i], sLont.y[i], soort << 4 | Verbindingen(i));
}

static bool32 Naast(const u8 *ding, u32 x, u32 y)
{
    return abs(ding[0] - (s32)x) + abs(ding[1] - (s32)y) == 1;
}

// Ligt het spoor nu langs iets dat vlam kan vatten? Dan klikt het, zodat je het onder het lopen al hoort
static bool32 RaaktIets(u32 x, u32 y)
{
    u32 i;
    const struct LontZaal *zaal = &sZalen[sLont.zaal];

    for (i = 0; i < zaal->aantalKorven; i++)
        if (Naast(zaal->korven[i], x, y))
            return TRUE;
    for (i = 0; i < zaal->aantalTouwen; i++)
        if (Naast(zaal->touwen[i], x, y) && !FlagGet(sGroepen[zaal->groepen[i]].vlag))
            return TRUE;
    return FALSE;
}

// Eén tegel erbij. Lag er al kruit, dan vervalt de lus ertussen: de vlam zou toch de kortste weg nemen.
static void LegKruit(u32 x, u32 y)
{
    u32 i, j;

    for (i = 0; i < sLont.n; i++)
    {
        if (sLont.x[i] == x && sLont.y[i] == y)
        {
            bool32 lus = sLont.n - i > 2;
            for (j = i + 1; j < sLont.n; j++)
            {
                if (lus)
                    TekenLont(j, SPOOR_AS);
                else
                    ZetVak(sLont.x[j], sLont.y[j], 0);  // één stap terug: gewoon weer opgeveegd
            }
            if (lus)
                PlaySE(SE_M_SAND_ATTACK);
            sLont.n = i + 1;
            TekenLont(i, SPOOR_KRUIT);
            return;
        }
    }
    if (sLont.n == ARRAY_COUNT(sLont.x))
        return;
    sLont.x[sLont.n] = x;
    sLont.y[sLont.n] = y;
    sLont.n++;
    if (RaaktIets(x, y))
        PlaySE(SE_CLICK);
    TekenLont(sLont.n - 1, SPOOR_KRUIT);
    if (sLont.n > 1)
        TekenLont(sLont.n - 2, SPOOR_KRUIT);
}

static bool32 Gehaald(u32 zaal)
{
    return FlagGet(sGroepen[sZalen[zaal].deur].vlag);
}

// De vlammen die altijd branden: ovens, gehaalde zalen en de korven bij het podium
static void VasteVlammen(void)
{
    u32 i, z;

    for (z = 0; z < ARRAY_COUNT(sZalen); z++)
    {
        MaakVlam(&sTemplate_Vlammetje, LONT_OVEN_X, sZalen[z].y1 - 1, -1);
        if (Gehaald(z))
            for (i = 0; i < sZalen[z].aantalKorven; i++)
                MaakKorfVlam(sZalen[z].korven[i][0], sZalen[z].korven[i][1]);
    }
    for (i = 0; i < ARRAY_COUNT(sLeiderKorven); i++)
        MaakKorfVlam(sLeiderKorven[i][0], sLeiderKorven[i][1]);
    MaakVlam(&sTemplate_Vlammetje, LONT_OVEN_X, LONT_LEIDER_OVEN_Y, 5);
}

// previousCoords is de laatste tegel waar de speler echt is aangekomen, ook als hij doorloopt
static void Task_Lont(u8 taskId)
{
    struct ObjectEvent *speler = &gObjectEvents[gPlayerAvatar.objectEventId];
    s32 x = speler->previousCoords.x - MAP_OFFSET;
    s32 y = speler->previousCoords.y - MAP_OFFSET;

    // Pas in het eerste beeldje: tijdens OnResume staat de camera-afstand van de vorige kaart er nog in
    if (!gTasks[taskId].data[0])
    {
        gTasks[taskId].data[0] = TRUE;
        VasteVlammen();
    }
    if (!sLont.draagt || FuncIsActiveTask(Task_Vlam) || (sLont.x[sLont.n - 1] == x && sLont.y[sLont.n - 1] == y))
        return;
    if (Vak(x, y) != NULL)
    {
        LegKruit(x, y);
    }
    else if (!ArePlayerFieldControlsLocked())   // de zaal uit: de zak blijft hier
    {
        VeegSpoor();
        sLont.draagt = FALSE;
        LockPlayerFieldControls();
        ScriptContext_SetupScript(Woestijndorp_Gym_EventScript_Kwijt);
    }
}

// ---- specials
static u32 ZaalVanSpeler(void)
{
    u32 z;

    for (z = 0; z < ARRAY_COUNT(sZalen); z++)
        if (gSaveBlock1Ptr->pos.y >= sZalen[z].y0 && gSaveBlock1Ptr->pos.y <= sZalen[z].y1)
            return z;
    return 0;
}

// OnLoad: doorgebrande touwen en open deuren terugzetten
void LontLaden(void)
{
    u32 g;

    memset(&sLont, 0, sizeof(sLont));
    memset(sLont.korfSprite, MAX_SPRITES, sizeof(sLont.korfSprite));
    for (g = 0; g < ARRAY_COUNT(sGroepen); g++)
        if (FlagGet(sGroepen[g].vlag))
            ZetGroep(g, 1, FALSE);
}

// OnResume: na het laden en na elk menu zijn alle sprites en taken weg
void LontHervat(void)
{
    u32 i;
    u8 taskId;

    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Vlam)
            DestroySprite(&gSprites[i]);
    for (i = 0; i < ARRAY_COUNT(sVlamSheets); i++)
        if (GetSpriteTileStartByTag(sVlamSheets[i].tag) == TAG_NONE)
            LoadSpriteSheet(&sVlamSheets[i]);
    LoadSpritePalette(&sVlamPalette);
    taskId = FindTaskIdByFunc(Task_Lont);
    if (taskId == TASK_NONE)
        taskId = CreateTask(Task_Lont, 80);
    gTasks[taskId].data[0] = FALSE;  // vlammen opnieuw maken
}

// Het kruitvat. VAR_RESULT: 0 gepakt, 1 teruggezet, 2 zaal is al gehaald, 3 voor het eerst gepakt
void LontVat(void)
{
    u32 zaal = ZaalVanSpeler();

    if (sLont.draagt)
    {
        VeegSpoor();
        sLont.draagt = FALSE;
        gSpecialVar_Result = 1;
        return;
    }
    if (Gehaald(zaal))
    {
        gSpecialVar_Result = 2;
        return;
    }
    VeegSpoor();                // roet van de vorige keer
    sLont.zaal = zaal;
    memset(sLont.vak, 0, sizeof(sLont.vak));
    sLont.draagt = TRUE;
    LegKruit(gSaveBlock1Ptr->pos.x, gSaveBlock1Ptr->pos.y);
    gSpecialVar_Result = sLont.uitgelegd ? 0 : 3;
    sLont.uitgelegd = TRUE;
}

// De emmer. VAR_RESULT: TRUE als er in deze zaal een touw door is
void LontIetsVerbrand(void)
{
    u32 i;
    const struct LontZaal *zaal = &sZalen[ZaalVanSpeler()];

    gSpecialVar_Result = FALSE;
    if (Gehaald(ZaalVanSpeler()))
        return;
    for (i = 0; i < zaal->aantalTouwen; i++)
        if (FlagGet(sGroepen[zaal->groepen[i]].vlag))
            gSpecialVar_Result = TRUE;
}

void LontZaalTerug(void)
{
    u32 i;
    const struct LontZaal *zaal = &sZalen[ZaalVanSpeler()];

    for (i = 0; i < zaal->aantalTouwen; i++)
    {
        FlagClear(sGroepen[zaal->groepen[i]].vlag);
        ZetGroep(zaal->groepen[i], 0, TRUE);
    }
    VeegSpoor();
    sLont.draagt = FALSE;
}

// ---- de vlam rent
#define tStand   data[0]
#define tPlek    data[1]    // tegel van de lont waar de kop is
#define tTijd    data[2]
#define tKop     data[3]    // sprite
#define tCamera  data[4]    // object event
#define tGebrand data[5]    // korven die branden, als bits
#define tKort    data[6]    // touwen die nu doorbranden, als bits
#define tGroep   data[7]
#define tDoelX   data[8]
#define tDoelY   data[9]
#define tStaart  data[10]   // korf die als volgende dooft

enum
{
    V_BEGIN, V_TEGEL, V_ONDERWEG, V_SMEULT, V_HEEN, V_KIJK, V_KLAP, V_TERUG, V_OP, V_DOOF, V_DEUR, V_EIND,
};

// Eén stap van de camera naar (x, y); TRUE als hij er is
static bool32 CameraNaar(struct Task *task, s32 x, s32 y)
{
    struct ObjectEvent *camera = &gObjectEvents[task->tCamera];
    s32 dx = x + MAP_OFFSET - camera->currentCoords.x;
    s32 dy = y + MAP_OFFSET - camera->currentCoords.y;
    u32 richting;

    if (ObjectEventIsMovementOverridden(camera) && !ObjectEventClearHeldMovementIfFinished(camera))
        return FALSE;
    if (dx == 0 && dy == 0)
        return TRUE;
    if (dx != 0)
        richting = dx > 0 ? DIR_EAST : DIR_WEST;
    else
        richting = dy > 0 ? DIR_SOUTH : DIR_NORTH;
    ObjectEventSetHeldMovement(camera, GetWalkFasterMovementAction(richting));
    return FALSE;
}

// Alleen kijken als het doel niet al goed in beeld is
static void KiesDoel(struct Task *task, u32 g)
{
    struct ObjectEvent *camera = &gObjectEvents[task->tCamera];
    s32 x = camera->currentCoords.x - MAP_OFFSET, y = camera->currentCoords.y - MAP_OFFSET;

    task->tGroep = g;
    task->tDoelX = x;
    task->tDoelY = y;
    if (abs(sGroepen[g].x - x) > 5)
        task->tDoelX = sGroepen[g].x + (sGroepen[g].x > x ? -4 : 4);
    if (abs(sGroepen[g].y - y) > 3)
        task->tDoelY = sGroepen[g].y + (sGroepen[g].y > y ? -2 : 2);
}

// Het vuur springt over: een vlammetje op het touwtje tussen het spoor en het ding ernaast
static void SpringOver(const u8 *ding, u32 x, u32 y)
{
    u8 spriteId = MaakVlam(&sTemplate_Vlammetje, x, y, 0);

    if (spriteId == MAX_SPRITES)
        return;
    gSprites[spriteId].x += (ding[0] - (s32)x) * 8;
    gSprites[spriteId].y += (ding[1] - (s32)y) * 8;
    gSprites[spriteId].sLeven = 26;
}

static void SteekAan(struct Task *task, const struct LontZaal *zaal, u32 x, u32 y)
{
    u32 i;

    for (i = 0; i < zaal->aantalKorven; i++)
    {
        if (Naast(zaal->korven[i], x, y) && !(task->tGebrand & (1 << i)))
        {
            task->tGebrand |= 1 << i;
            SpringOver(zaal->korven[i], x, y);
            sLont.korfSprite[i] = MaakKorfVlam(zaal->korven[i][0], zaal->korven[i][1]);
            PlaySE(SE_M_FLAME_WHEEL2);
        }
    }
    for (i = 0; i < zaal->aantalTouwen; i++)
    {
        if (Naast(zaal->touwen[i], x, y) && !FlagGet(sGroepen[zaal->groepen[i]].vlag))
        {
            u8 spriteId = MaakVlam(&sTemplate_Vlammetje, zaal->touwen[i][0], zaal->touwen[i][1], 0);
            if (spriteId != MAX_SPRITES)
                gSprites[spriteId].sLeven = 40;
            SpringOver(zaal->touwen[i], x, y);
            task->tKort |= 1 << i;
        }
    }
}

static void Task_Vlam(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    const struct LontZaal *zaal = &sZalen[sLont.zaal];
    u32 i = task->tPlek;
    u32 k;
    s16 x, y;

    switch (task->tStand)
    {
    case V_BEGIN:
        if (!CameraNaar(task, sLont.x[0], sLont.y[0]))
            break;
        task->tKop = MaakVlam(&sTemplate_Vlam, sLont.x[0], sLont.y[0], -3);
        PlaySE(SE_M_EMBER);
        task->tStand = V_TEGEL;
        break;
    case V_TEGEL:
        TekenLont(i, SPOOR_ROET);
        k = MaakVlam(&sTemplate_Vlammetje, sLont.x[i], sLont.y[i], 5);
        if (k != MAX_SPRITES)
            gSprites[k].sLeven = 26;
        SteekAan(task, zaal, sLont.x[i], sLont.y[i]);
        if (task->tKort != 0)
        {
            PlaySE(SE_M_EMBER);
            task->tTijd = 40;
            task->tStand = V_SMEULT;
            break;
        }
        // fallthrough
    case V_OP:
        task->tStand = V_ONDERWEG;
        if (i + 1 >= sLont.n)
        {
            u8 kop = task->tKop;
            DoofVlam(&kop);
            task->tTijd = 40;
            task->tStand = V_DOOF;
            break;
        }
        if (i % 6 == 0)
            PlaySE(SE_M_FLAME_WHEEL);
        k = Richting(i, i + 1);
        if (task->tKop != MAX_SPRITES)
        {
            gSprites[task->tKop].sDx = k == 4 ? -2 : k == 8 ? 2 : 0;
            gSprites[task->tKop].sDy = k == 1 ? -2 : k == 2 ? 2 : 0;
        }
        ObjectEventClearHeldMovementIfFinished(&gObjectEvents[task->tCamera]);
        ObjectEventSetHeldMovement(&gObjectEvents[task->tCamera], GetWalkFastMovementAction(k == 1 ? DIR_NORTH : k == 2 ? DIR_SOUTH : k == 4 ? DIR_WEST : DIR_EAST));
        task->tTijd = 8;
        break;
    case V_ONDERWEG:
        if (task->tTijd != 0 && --task->tTijd == 0 && task->tKop != MAX_SPRITES)
            gSprites[task->tKop].sDx = gSprites[task->tKop].sDy = 0;
        if (task->tTijd == 0 && ObjectEventClearHeldMovementIfFinished(&gObjectEvents[task->tCamera]))
        {
            // weer precies op de tegel, ook als een beeldje is overgeslagen
            task->tPlek = ++i;
            x = sLont.x[i] + MAP_OFFSET;
            y = sLont.y[i] + MAP_OFFSET;
            SetSpritePosToOffsetMapCoords(&x, &y, 8, -3);
            if (task->tKop != MAX_SPRITES)
            {
                gSprites[task->tKop].x = x;
                gSprites[task->tKop].y = y;
            }
            task->tStand = V_TEGEL;
        }
        break;
    case V_SMEULT:              // het touw smeult door; daarna kijkt de camera naar wat eraan vastzat
        if (--task->tTijd != 0)
            break;
        for (k = 0; !(task->tKort & (1 << k)); k++)
            ;
        task->tKort &= ~(1 << k);
        KiesDoel(task, zaal->groepen[k]);
        task->tStand = V_HEEN;
        break;
    case V_HEEN:
        if (CameraNaar(task, task->tDoelX, task->tDoelY))
        {
            task->tTijd = 12;
            task->tStand = V_KIJK;
        }
        break;
    case V_KIJK:
        if (--task->tTijd != 0)
            break;
        FlagSet(sGroepen[task->tGroep].vlag);
        ZetGroep(task->tGroep, 1, TRUE);
        PlaySE(task->tGroep == zaal->deur ? SE_UNLOCK : SE_M_STRENGTH);
        task->tTijd = 36;
        task->tStand = V_KLAP;
        break;
    case V_KLAP:
        if (--task->tTijd == 0)
            task->tStand = V_TERUG;
        break;
    case V_TERUG:
        if (!CameraNaar(task, sLont.x[i], sLont.y[i]))
            break;
        if (task->tGroep == zaal->deur)
        {
            task->tStand = V_EIND;
        }
        else if (task->tKort != 0)
        {
            task->tTijd = 1;
            task->tStand = V_SMEULT;
        }
        else
        {
            task->tStand = V_OP;
        }
        break;
    case V_DOOF:                // klaar: alles aan? dan de deur, anders gaan de korven een voor een weer uit
        if (--task->tTijd != 0)
            break;
        if (task->tGebrand == (1 << zaal->aantalKorven) - 1)
        {
            PlaySE(SE_SUCCESS);
            KiesDoel(task, zaal->deur);
            task->tTijd = 30;
            task->tStand = V_DEUR;
            break;
        }
        for (; task->tStaart < zaal->aantalKorven; task->tStaart++)
        {
            if (task->tGebrand & (1 << task->tStaart))
            {
                DoofVlam(&sLont.korfSprite[task->tStaart++]);
                PlaySE(SE_M_SAND_ATTACK);
                task->tTijd = 20;
                return;
            }
        }
        task->tStand = V_EIND;
        break;
    case V_DEUR:
        if (--task->tTijd == 0)
            task->tStand = V_HEEN;
        break;
    case V_EIND:
        RemoveCameraObject();
        DestroyTask(taskId);
        ScriptContext_Enable();
        break;
    }
}

// Bij de vuurmond. VAR_RESULT: FALSE als er niets aan te steken valt; anders waitstate tot de vlam klaar is
void LontAansteken(void)
{
    u8 taskId;

    gSpecialVar_Result = FALSE;
    if (!sLont.draagt)
        return;
    gSpecialVar_Result = TRUE;
    sLont.draagt = FALSE;
    SpawnCameraObject();
    taskId = CreateTask(Task_Vlam, 80);
    gTasks[taskId].tCamera = GetObjectEventIdByLocalIdAndMap(LOCALID_CAMERA, gSaveBlock1Ptr->location.mapNum, gSaveBlock1Ptr->location.mapGroup);
    gTasks[taskId].tKop = MAX_SPRITES;
}
