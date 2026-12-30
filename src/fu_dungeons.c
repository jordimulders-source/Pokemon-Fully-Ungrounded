#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_camera.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "fu_dungeons.h"
#include "main.h"
#include "overworld.h"
#include "palette.h"
#include "script.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "trig.h"
#include "constants/event_object_movement.h"
#include "constants/event_objects.h"
#include "constants/rgb.h"
#include "constants/songs.h"

/* De zeven dungeons van Sielo. Een kaart bestaat uit een basis en alt-tekeningen van dezelfde maat; een lapje (FuPatch)
 * is een rechthoek die uit een alt-kaart komt zolang zijn bit aan staat. De stand per dungeon is één u32 in SaveBlock1.
 * Dezelfde tabellen zijn door de oplosser in tools/concept/kaarten/dungeons.py nagerekend: alles is te halen en je
 * zit nergens vast. Alle verdiepingen van een dungeon staan op één kaart, met ladders als warp naar dezelfde kaart.
 * Bij binnenkomst gaat de puzzel terug naar het begin, of naar de oplossing als je hem al eens uitliep. */

enum
{
    FU_SPOOR,       // mijnkar over spoor met wissels
    FU_IJS,         // spiegelbeeld loopt gespiegeld mee
    FU_LAGUNE,      // geisers delen één druk
    FU_KRATER,      // lichtlijnen tussen sterren
    FU_SPOOK,       // seinlicht aan of uit
    FU_GLETSJER,    // schotsen drijven met de stroom mee
    FU_ZWAM,        // sporen planten
};

struct FuPatch { u8 bit, alt, x, y, w, h; };
struct FuPunt { u8 x, y, arg; };
struct FuDungeon
{
    u16 map;
    u8 soort;
    u8 aantalPatches;
    u8 aantalPunten;
    u8 beginX, beginY, verX, verY;  // ingang van de puzzel en de andere uitgang
    u32 start, opgelost, blijft;    // stand bij binnenkomst, stand als hij opgelost is, bits die altijd blijven
    const struct FuPatch *patches;
    const struct FuPunt *punten;
    const u16 *alt[4];
};
struct FuSpoorRit { u8 naar; const u8 *pad; };              // pad: paren (richting, aantal), 0 = einde
struct FuVent { u8 dir, laag, hoog; };
struct FuTocht { u8 x, y, dir, n; };
struct FuLijn { u8 a, b; };
struct FuKalf { u8 plek, groot; u16 route; };
struct FuKamer { u8 x, y, b, h, jijX, jijY, beeldX, beeldY; };  // jijX 255: alleen de plaat van je spiegelbeeld telt

#include "data/fu_dungeons.h"

#define BIT_OPGELOST    (1u << 31)
#define BIT_VAN_BEGIN   (1u << 30)
#define BIT_CAMERA_VAST (1u << 29)
#define STAND_MASKER    0x1FFFFFFF
#define KAR_HOOGTE      7       // zoveel pixels staat de speler hoger dan de rails
#define GEEN_LIJN       31
#define LOCALID_SPIEGELBEELD 200

enum { ACTIE_GEEN, ACTIE_KAR, ACTIE_GEISER, ACTIE_SCHOTS, ACTIE_GROEI, ACTIE_CAMERA_IN, ACTIE_CAMERA_UIT };

struct FuActie
{
    u8 soort, fase, bit, sprite, sprite2;
    s16 t, x, y, doelX, doelY;
    const u8 *pad;
    u32 tijdelijk;              // bits die alleen tijdens de rit aan staan (de kar is onderweg)
    u32 verborgen;              // bits die nog moeten uitgroeien
    u16 route, einde;
};
static EWRAM_DATA struct FuActie sActie = {0};
static EWRAM_DATA struct { bool8 actief, nieuw; u8 kamer; s16 x, y, vorigeX, vorigeY; } sBeeld = {0};
static EWRAM_DATA u8 sAnker = 0;

static void Task_FuActie(u8 taskId);
static void SpriteCB_Anker(struct Sprite *sprite) {}

extern const u8 FuDungeon_EventScript_Action[];
extern const u8 FuDungeon_EventScript_NoSpores[];
extern const u8 FuDungeon_EventScript_FoundSpore[];
extern const u8 FuDungeon_EventScript_ChannelFull[];

static const u16 sKar_Pal[] = INCGFX_U16("graphics/fu_dungeons/kar.png", ".gbapal");
static const u32 sKar_Gfx[] = INCGFX_U32("graphics/fu_dungeons/kar.png", ".4bpp");
static const u16 sSchots_Pal[] = INCGFX_U16("graphics/fu_dungeons/schots.png", ".gbapal");
static const u32 sSchots_Gfx[] = INCGFX_U32("graphics/fu_dungeons/schots.png", ".4bpp");
#define TAG_FU_DUNGEON 0x7A31
static const struct SpritePalette sPals[] = { {sKar_Pal, TAG_FU_DUNGEON}, {sSchots_Pal, TAG_FU_DUNGEON} };
static const struct SpriteFrameImage sKar_Img[] = { {sKar_Gfx, 0x200}, {sKar_Gfx + 0x80, 0x200}, {sKar_Gfx + 0x100, 0x200}, {sKar_Gfx + 0x180, 0x200} };   // opzij, voorwand opzij, van achteren, voorwand van achteren
static const struct SpriteFrameImage sSchots_Img[] = { {sSchots_Gfx, 0x200} };
static const struct OamData sOam = { .shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 2 };
static const union AnimCmd sAnim_Stil[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_JUMP(0) };
static const union AnimCmd sAnim_1[] = { ANIMCMD_FRAME(1, 1), ANIMCMD_JUMP(0) };
static const union AnimCmd sAnim_2[] = { ANIMCMD_FRAME(2, 1), ANIMCMD_JUMP(0) };
static const union AnimCmd sAnim_3[] = { ANIMCMD_FRAME(3, 1), ANIMCMD_JUMP(0) };
static const union AnimCmd *const sAnims[] = { sAnim_Stil, sAnim_1, sAnim_2, sAnim_3 };
static const struct SpriteTemplate sTemplates[] =
{
    { TAG_NONE, TAG_FU_DUNGEON, &sOam, sAnims, sKar_Img, gDummySpriteAffineAnimTable, SpriteCallbackDummy },
    { TAG_NONE, TAG_FU_DUNGEON, &sOam, sAnims, sSchots_Img, gDummySpriteAffineAnimTable, SpriteCallbackDummy },
};

static u32 HuidigNr(void)
{
    u32 i, map = gSaveBlock1Ptr->location.mapGroup << 8 | gSaveBlock1Ptr->location.mapNum;

    for (i = 0; i < ARRAY_COUNT(sDungeons); i++)
    {
        if (sDungeons[i].map == map)
            return i;
    }
    return ARRAY_COUNT(sDungeons);
}

#define STAND(nr) (gSaveBlock1Ptr->fuDungeons[nr])

static struct ObjectEvent *Speler(void)
{
    return &gObjectEvents[gPlayerAvatar.objectEventId];
}

// ---- de kaart naar de stand zetten
static u32 LijnVan(u32 stand, u32 i)
{
    return (stand >> (i * 5)) & 31;
}

static u32 AantalOpen(u32 stand)
{
    u32 i, n = 0;

    for (i = 0; i < ARRAY_COUNT(sVents); i++)
        n += !((stand >> i) & 1);
    return n;
}

static u32 PatchMasker(const struct FuDungeon *d, u32 stand)
{
    u32 i, m = 0;

    switch (d->soort)
    {
    case FU_LAGUNE:
        for (i = 0; i < ARRAY_COUNT(sVents); i++)
        {
            if ((stand >> i) & 1)
                m |= 1 << i;
            else if (AantalOpen(stand) < ARRAY_COUNT(sVents))
                m |= 1 << (i + (AantalOpen(stand) == 1 ? 8 : 4));
        }
        return m;
    case FU_KRATER:
        for (i = 0; i < 4; i++)
        {
            if (LijnVan(stand, i) != GEEN_LIJN)
                m |= 1 << LijnVan(stand, i);
        }
        if (stand & BIT_OPGELOST)                           // eenmaal opgelost blijft de hele route verlicht
            m |= STERREN_KLAAR;
        return m | (stand & (3 << 27)) << 1;                // poorten: stand 27/28 -> lapje 28/29
    default:
        return (stand & STAND_MASKER) | sActie.tijdelijk;
    }
}

static void ZetCellen(const u16 *bron, u32 x, u32 y, u32 w, u32 h)
{
    u32 i, j, W = gMapHeader.mapLayout->width;

    for (j = y; j < y + h; j++)
    {
        for (i = x; i < x + w; i++)
            gBackupMapLayout.map[i + MAP_OFFSET + (j + MAP_OFFSET) * gBackupMapLayout.width] = bron[i + j * W];
    }
}

static void ZetKaart(const struct FuDungeon *d, u32 stand)
{
    u32 i, m = PatchMasker(d, stand) & ~sActie.verborgen;

    for (i = 0; i < d->aantalPatches; i++)
        ZetCellen(gMapHeader.mapLayout->map, d->patches[i].x, d->patches[i].y, d->patches[i].w, d->patches[i].h);
    for (i = 0; i < d->aantalPatches; i++)
    {
        if (m & (1u << d->patches[i].bit))
            ZetCellen(d->alt[d->patches[i].alt], d->patches[i].x, d->patches[i].y, d->patches[i].w, d->patches[i].h);
    }
}

static void NieuweStand(u32 nr, u32 stand)
{
    STAND(nr) = stand;
    ZetKaart(&sDungeons[nr], stand);
    DrawWholeMapView();
}

// ON_TRANSITION: alleen bij binnenkomst via een warp
void FuDungeon_Enter(void)
{
    u32 nr = HuidigNr(), s;
    const struct FuDungeon *d;

    if (nr == ARRAY_COUNT(sDungeons))
        return;
    // een ladder naar een andere verdieping van dezelfde dungeon: alles blijft zoals je het achterliet
    if (gLastUsedWarp.mapGroup == gSaveBlock1Ptr->location.mapGroup && gLastUsedWarp.mapNum == gSaveBlock1Ptr->location.mapNum)
        return;
    d = &sDungeons[nr];
    s = STAND(nr) & (d->blijft | BIT_OPGELOST);
    s |= (s & BIT_OPGELOST) ? d->opgelost : d->start;
    if (abs(gSaveBlock1Ptr->pos.x - d->beginX) + abs(gSaveBlock1Ptr->pos.y - d->beginY) < 8)
        s |= BIT_VAN_BEGIN;
    STAND(nr) = s;
    memset(&sActie, 0, sizeof(sActie));
    memset(&sBeeld, 0, sizeof(sBeeld));
}

// ON_LOAD: elke keer dat de kaartgegevens worden opgebouwd, ook na laden van een save
void FuDungeon_Load(void)
{
    u32 nr = HuidigNr(), i;

    if (nr == ARRAY_COUNT(sDungeons))
        return;
    memset(&sActie, 0, sizeof(sActie));
    memset(&sBeeld, 0, sizeof(sBeeld));
    if (STAND(nr) & BIT_CAMERA_VAST)
    {   // opgeslagen in een spiegelkamer: begin weer voor de ingang, zonder spiegelbeeld (dat staat in de save als los object)
        struct ObjectEvent *speler = Speler();
        const struct FuKamer *q = &sKamers[0];

        for (i = 0; i < ARRAY_COUNT(sKamers); i++)
        {
            if (speler->currentCoords.x - MAP_OFFSET >= sKamers[i].x && speler->currentCoords.x - MAP_OFFSET < sKamers[i].x + sKamers[i].b
             && speler->currentCoords.y - MAP_OFFSET >= sKamers[i].y && speler->currentCoords.y - MAP_OFFSET < sKamers[i].y + sKamers[i].h)
                q = &sKamers[i];
        }
        for (i = 0; i < OBJECT_EVENTS_COUNT; i++)
        {
            if (gObjectEvents[i].active && gObjectEvents[i].localId == LOCALID_SPIEGELBEELD)
                gObjectEvents[i].active = FALSE;
        }
        STAND(nr) &= ~BIT_CAMERA_VAST;
        gSaveBlock1Ptr->pos.x = q->x + 2;
        gSaveBlock1Ptr->pos.y = q->y + q->h;
        speler->currentCoords.x = speler->previousCoords.x = q->x + 2 + MAP_OFFSET;
        speler->currentCoords.y = speler->previousCoords.y = q->y + q->h + MAP_OFFSET;
    }
    ZetKaart(&sDungeons[nr], STAND(nr));
}

static void StartActie(u32 soort)
{
    sActie.soort = soort;
    sActie.fase = 0;
    sActie.t = 0;
    ScriptContext_SetupScript(FuDungeon_EventScript_Action);
}

// special uit het script: de taak doet het werk en geeft het script weer vrij
void FuDungeon_DoAction(void)
{
    CreateTask(Task_FuActie, 80);
}

static void ActieKlaar(u8 taskId)
{
    u32 nr = HuidigNr();

    sActie.tijdelijk = sActie.verborgen = 0;
    if (nr != ARRAY_COUNT(sDungeons))
        NieuweStand(nr, STAND(nr));
    sActie.soort = ACTIE_GEEN;
    DestroyTask(taskId);
    ScriptContext_Enable();
}

// ---- A-knop
static s32 ZoekPunt(const struct FuDungeon *d, s32 x, s32 y)
{
    u32 i;

    for (i = 0; i < d->aantalPunten; i++)
    {
        if (d->punten[i].x == x && d->punten[i].y == y)
            return d->punten[i].arg;
    }
    return -1;
}

static void StartGroei(u32 bit, s32 vanX, s32 vanY)
{
    sActie.bit = bit;
    sActie.verborgen = 1u << bit;
    sActie.x = vanX;
    sActie.y = vanY;
    StartActie(ACTIE_GROEI);
}

static bool32 SterKijken(u32 nr, u32 ster, u32 dir)
{
    static const s8 sDx[] = {0, 0, 0, -1, 1}, sDy[] = {0, 1, -1, 0, 0};
    const struct FuDungeon *d = &sDungeons[nr];
    u32 i, j, s = STAND(nr), n, m = 0;

    for (i = 0; i < ARRAY_COUNT(sLijnen); i++)
    {
        u32 ander;
        s32 dx, dy;

        if (sLijnen[i].a == ster)
            ander = sLijnen[i].b;
        else if (sLijnen[i].b == ster)
            ander = sLijnen[i].a;
        else
            continue;
        dx = d->punten[ander].x - d->punten[ster].x;
        dy = d->punten[ander].y - d->punten[ster].y;
        if ((dx > 0) - (dx < 0) != sDx[dir] || (dy > 0) - (dy < 0) != sDy[dir])
            continue;
        if ((s & BIT_OPGELOST) && (STERREN_KLAAR >> i & 1))
            return FALSE;
        for (j = 0; j < 4; j++)
        {
            if (LijnVan(s, j) == i)
                return FALSE;
        }
        // vooraan de oudste lijn; er passen er vier tegelijk
        n = (s & 0xFFFFF);
        for (j = 0; j < 4 && LijnVan(n, j) != GEEN_LIJN; j++)
            ;
        if (j < 4)
            n = (n & ~(31u << (j * 5))) | i << (j * 5);
        else
            n = n >> 5 | i << 15;
        s = (s & ~0xFFFFF) | n;
        for (j = 0; j < 4; j++)
        {
            if (LijnVan(s, j) != GEEN_LIJN)
                m |= 1u << LijnVan(s, j);
        }
        for (j = 0; j < ARRAY_COUNT(sSterrenbeelden); j++)
        {
            if ((m & sSterrenbeelden[j]) == sSterrenbeelden[j] && !(s >> (27 + j) & 1))
            {
                s |= 1u << (27 + j);
                sActie.einde = TRUE;                        // na de lijn: hoorbaar dat er een poort opengaat
            }
        }
        STAND(nr) = s;
        PlaySE(SE_M_MOONLIGHT);
        StartGroei(i, d->punten[ster].x, d->punten[ster].y);
        return TRUE;
    }
    PlaySE(SE_FAILURE);
    return FALSE;
}

static s32 AantalSporen(u32 stand)                          // na het oplossen staan er meer bruggen dan je sporen hebt: dan onder nul
{
    return 2 + ((stand >> 16) & 1) + ((stand >> 17) & 1) - (s32)__builtin_popcount(stand & 0xFFFF);
}

static bool32 Zwam(u32 nr, u32 arg, s32 x, s32 y)
{
    u32 s = STAND(nr);

    if (arg & 0x80)
    {
        if ((s >> (16 + (arg & 1))) & 1)
            return FALSE;
        NieuweStand(nr, s | 1u << (16 + (arg & 1)));
        ConvertIntToDecimalStringN(gStringVar1, max(0, AantalSporen(STAND(nr))), STR_CONV_MODE_LEFT_ALIGN, 1);
        ScriptContext_SetupScript(FuDungeon_EventScript_FoundSpore);
        return TRUE;
    }
    if (s & (1u << arg))
    {
        PlaySE(SE_REPEL);
        NieuweStand(nr, s & ~(1u << arg));
        return FALSE;
    }
    if (AantalSporen(s) <= 0)
    {
        ScriptContext_SetupScript(FuDungeon_EventScript_NoSpores);
        return TRUE;
    }
    STAND(nr) = s | 1u << arg;
    PlaySE(SE_SHINY);
    StartGroei(arg, x, y);
    return TRUE;
}

static bool32 Kalf(u32 nr, u32 arg)
{
    u32 s = STAND(nr), p;

    if (arg & 0x80)
    {
        if (!(s & 0x3F))
            return FALSE;
        PlaySE(SE_ICE_BREAK);
        NieuweStand(nr, s & ~0x3F);
        return FALSE;
    }
    p = sKalven[arg].plek;
    if (s >> p & 1)
    {
        ScriptContext_SetupScript(FuDungeon_EventScript_ChannelFull);
        return TRUE;
    }
    while (p < ARRAY_COUNT(sLigplaatsen) - 1 && !(sKalven[arg].groot && (NAUWTES >> p & 1)) && !(s >> (p + 1) & 1))
        p++;
    sActie.bit = p;
    sActie.route = sKalven[arg].route;
    sActie.einde = sLigplaatsen[p];
    PlaySE(SE_ICE_CRACK);
    StartActie(ACTIE_SCHOTS);
    return TRUE;
}

bool32 FuDungeon_TryInteract(void)
{
    u32 nr = HuidigNr();
    const struct FuDungeon *d;
    s16 x, y;
    s32 arg;
    u32 dir = GetPlayerFacingDirection();

    if (nr == ARRAY_COUNT(sDungeons))
        return FALSE;
    d = &sDungeons[nr];
    if (d->soort == FU_KRATER)
    {
        PlayerGetDestCoords(&x, &y);
        arg = ZoekPunt(d, x - MAP_OFFSET, y - MAP_OFFSET);
        if (arg >= 0)
            return SterKijken(nr, arg, dir);
        return FALSE;
    }
    GetXYCoordsOneStepInFrontOfPlayer(&x, &y);
    x -= MAP_OFFSET;
    y -= MAP_OFFSET;
    arg = ZoekPunt(d, x, y);
    if (arg < 0)
        return FALSE;
    switch (d->soort)
    {
    case FU_SPOOR:
        PlaySE(SE_CLICK);
        NieuweStand(nr, STAND(nr) ^ 1u << arg);
        return FALSE;
    case FU_LAGUNE:
        PlaySE(SE_SWITCH);
        NieuweStand(nr, STAND(nr) ^ 1u << arg);
        return FALSE;
    case FU_SPOOK:
        PlaySE(SE_SWITCH);
        BeginNormalPaletteFade(PALETTES_BG, 0, 12, 0, RGB(20, 31, 29));
        NieuweStand(nr, STAND(nr) ^ 1);
        return FALSE;
    case FU_GLETSJER:
        return Kalf(nr, arg);
    case FU_ZWAM:
        return Zwam(nr, arg, x, y);
    }
    return FALSE;
}

// ---- na elke stap
static s32 InKamer(s32 x, s32 y)
{
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sKamers); i++)
    {
        if (x >= sKamers[i].x && x < sKamers[i].x + sKamers[i].b && y >= sKamers[i].y && y < sKamers[i].y + sKamers[i].h)
            return i;
    }
    return -1;
}

static struct ObjectEvent *Beeld(void)
{
    u8 id;

    if (TryGetObjectEventIdByLocalIdAndMap(LOCALID_SPIEGELBEELD, gSaveBlock1Ptr->location.mapNum, gSaveBlock1Ptr->location.mapGroup, &id))
        return NULL;
    return &gObjectEvents[id];
}

static bool32 IJsStap(u32 nr, s32 x, s32 y)
{
    s32 k = InKamer(x, y);
    const struct FuKamer *q;

    if (sBeeld.actief)
    {
        q = &sKamers[sBeeld.kamer];
        if (k != sBeeld.kamer)
        {   // de kamer uit: het spiegelbeeld blijft achter en de camera komt terug
            StartActie(ACTIE_CAMERA_UIT);
            return TRUE;
        }
        if (sBeeld.x == q->beeldX && sBeeld.y == q->beeldY && (q->jijX == 255 || (x == q->jijX && y == q->jijY)))
        {
            PlaySE(SE_ICE_BREAK);
            NieuweStand(nr, STAND(nr) | 1u << sBeeld.kamer);
            StartActie(ACTIE_CAMERA_UIT);
            return TRUE;
        }
        return FALSE;
    }
    if (k < 0 || (STAND(nr) >> k & 1))
        return FALSE;
    sBeeld.kamer = k;
    StartActie(ACTIE_CAMERA_IN);
    return TRUE;
}

bool32 FuDungeon_TryStep(void)
{
    u32 nr = HuidigNr(), i, s;
    const struct FuDungeon *d;
    s16 x, y;

    if (nr == ARRAY_COUNT(sDungeons))
        return FALSE;
    d = &sDungeons[nr];
    PlayerGetDestCoords(&x, &y);
    x -= MAP_OFFSET;
    y -= MAP_OFFSET;
    s = STAND(nr);
    if ((s & BIT_VAN_BEGIN) && !(s & BIT_OPGELOST) && abs(x - d->verX) + abs(y - d->verY) < 4)
        STAND(nr) |= BIT_OPGELOST;
    switch (d->soort)
    {
    case FU_SPOOR:
        for (i = 0; i < ARRAY_COUNT(sHaltes); i++)
        {
            if (sHaltes[i][0] == x && sHaltes[i][1] == y)
            {
                sActie.pad = sSpoorRitten[i][s & 7].pad;
                sActie.tijdelijk = 1 << (8 + i) | 1 << (8 + sSpoorRitten[i][s & 7].naar);
                StartActie(ACTIE_KAR);
                return TRUE;
            }
        }
        return FALSE;
    case FU_IJS:
        return IJsStap(nr, x, y);
    case FU_LAGUNE:
        for (i = 0; i < d->aantalPunten; i++)
        {
            if (d->punten[i].x == x && d->punten[i].y == y)
            {
                u32 n = AantalOpen(s);

                if ((s >> i & 1) || n == ARRAY_COUNT(sVents))
                    return FALSE;
                sActie.x = sVents[i].dir;
                sActie.y = (n == 1) ? sVents[i].hoog : sVents[i].laag;
                StartActie(ACTIE_GEISER);
                return TRUE;
            }
        }
        for (i = 0; i < ARRAY_COUNT(sTochtgaten); i++)
        {
            if (sTochtgaten[i].x == x && sTochtgaten[i].y == y)
            {
                sActie.x = sTochtgaten[i].dir;
                sActie.y = sTochtgaten[i].n;
                StartActie(ACTIE_GEISER);
                return TRUE;
            }
        }
        return FALSE;
    }
    return FALSE;
}

// ---- het spiegelbeeld loopt elke stap gespiegeld mee
static void ZetAnker(s32 dx, s32 dy)
{
    u8 id = CreateInvisibleSprite(SpriteCB_Anker);

    gSprites[id].x = gSprites[Speler()->spriteId].x + dx;
    gSprites[id].y = gSprites[Speler()->spriteId].y + dy;
    gSprites[id].coordOffsetEnabled = TRUE;
    sAnker = id;
    CameraObjectSetFollowedSpriteId(id);
}

static bool32 AnkerLeeft(void)
{
    return gSprites[sAnker].inUse && gSprites[sAnker].callback == SpriteCB_Anker;
}

void FuDungeon_PerStepCallback(u8 taskId)
{
    static const u8 sSpiegel[] = {DIR_NONE, DIR_SOUTH, DIR_NORTH, DIR_EAST, DIR_WEST};
    struct ObjectEvent *speler = Speler(), *beeld;
    const struct FuKamer *q;
    s16 x = speler->currentCoords.x, y = speler->currentCoords.y;
    s32 dx, dy, nx, ny;
    u32 dir;

    if (!sBeeld.actief || sActie.soort != ACTIE_GEEN)
        return;
    q = &sKamers[sBeeld.kamer];
    beeld = Beeld();
    if (!AnkerLeeft())                                      // terug uit een menu: camera weer op het midden van de kamer
        ZetAnker((q->x + 7 + MAP_OFFSET - x) * 16, (q->y + 4 + MAP_OFFSET - y) * 16);
    if (beeld == NULL)
        return;
    if (sBeeld.nieuw)
    {
        sBeeld.nieuw = FALSE;
        sBeeld.vorigeX = x;
        sBeeld.vorigeY = y;
    }
    if (ObjectEventIsHeldMovementActive(beeld))
        ObjectEventClearHeldMovementIfFinished(beeld);
    dx = x - sBeeld.vorigeX;
    dy = y - sBeeld.vorigeY;
    if (dx == 0 && dy == 0)
    {
        dir = sSpiegel[speler->facingDirection];
        if (!ObjectEventIsHeldMovementActive(beeld) && beeld->facingDirection != dir)
            ObjectEventSetHeldMovement(beeld, GetFaceDirectionMovementAction(dir));
        return;
    }
    sBeeld.vorigeX = x;
    sBeeld.vorigeY = y;
    dir = dx > 0 ? DIR_WEST : dx < 0 ? DIR_EAST : dy > 0 ? DIR_SOUTH : DIR_NORTH;
    nx = sBeeld.x - dx;
    ny = sBeeld.y + dy;
    if (nx < q->x + q->b + 2 || nx >= q->x + 2 * q->b + 2 || ny < q->y || ny >= q->y + q->h
     || MapGridGetCollisionAt(nx + MAP_OFFSET, ny + MAP_OFFSET))
    {
        ObjectEventForceSetHeldMovement(beeld, GetFaceDirectionMovementAction(dir));
        return;
    }
    sBeeld.x = nx;
    sBeeld.y = ny;
    if (gPlayerAvatar.flags & (PLAYER_AVATAR_FLAG_DASH | PLAYER_AVATAR_FLAG_BIKE))
        ObjectEventForceSetHeldMovement(beeld, GetWalkFastMovementAction(dir));
    else
        ObjectEventForceSetHeldMovement(beeld, GetWalkNormalMovementAction(dir));
}

// ---- de taak achter een rit, een vlucht, een schots, een groeiende brug of een camerabeweging
static bool32 LoopPad(struct ObjectEvent *speler, bool32 glijden)
{
    if (ObjectEventIsHeldMovementActive(speler) && !ObjectEventClearHeldMovementIfFinished(speler))
        return TRUE;
    if (sActie.pad[0] == 0)
        return FALSE;
    ObjectEventSetHeldMovement(speler, glijden ? GetSlideMovementAction(sActie.pad[0]) : GetWalkFasterMovementAction(sActie.pad[0]));
    if (++sActie.t >= sActie.pad[1])
    {
        sActie.t = 0;
        sActie.pad += 2;
    }
    return TRUE;
}

static u8 MaakSprite(u32 soort, s32 x, s32 y)
{
    u8 id;

    LoadSpritePalette(&sPals[soort]);
    id = CreateSprite(&sTemplates[soort], x, y, 0);
    gSprites[id].coordOffsetEnabled = TRUE;
    return id;
}

static void WegSprite(u8 id)
{
    if (id < MAX_SPRITES)
        DestroySprite(&gSprites[id]);
    FreeSpritePaletteByTag(TAG_FU_DUNGEON);
}

// de kar is twee sprites: de hele bak achter de speler, de voorwand (data[0]) ervoor; zo zit je er echt in.
// Als callback, want dan is de speler dit frame al verschoven en loopt de kar niet achter
static void SpriteCB_Kar(struct Sprite *kar)
{
    struct Sprite *speler = &gSprites[Speler()->spriteId];
    u32 dir = Speler()->facingDirection;

    kar->x = speler->x;
    kar->y = speler->y + 8;
    kar->oam.priority = speler->oam.priority;
    if (kar->data[0])
        kar->subpriority = speler->subpriority ? speler->subpriority - 1 : 0;
    else
        kar->subpriority = speler->subpriority + 1;
    StartSpriteAnimIfDifferent(kar, ((dir == DIR_NORTH || dir == DIR_SOUTH) ? 2 : 0) + kar->data[0]);
}

static bool32 SchuifAnker(s32 doelX, s32 doelY)
{
    struct Sprite *a = &gSprites[sAnker];

    if (a->x != doelX)
        a->x += a->x < doelX ? 4 : -4;
    else if (a->y != doelY)
        a->y += a->y < doelY ? 4 : -4;
    return a->x != doelX || a->y != doelY;
}

static void Task_FuActie(u8 taskId)
{
    static EWRAM_DATA u8 sPad[4] = {0};
    u32 nr = HuidigNr();
    const struct FuDungeon *d = &sDungeons[nr];
    struct ObjectEvent *speler = Speler(), *beeld;
    struct Sprite *sprite = &gSprites[speler->spriteId];
    const struct FuKamer *q;
    const struct FuPatch *p;
    u32 i, n;

    switch (sActie.soort)
    {
    case ACTIE_KAR:
        switch (sActie.fase)
        {
        case 0:
            NieuweStand(nr, STAND(nr));                     // de kar op de kaart wordt een sprite
            sActie.sprite = MaakSprite(0, sprite->x, sprite->y);
            sActie.sprite2 = MaakSprite(0, sprite->x, sprite->y);
            gSprites[sActie.sprite2].data[0] = TRUE;
            gSprites[sActie.sprite].callback = gSprites[sActie.sprite2].callback = SpriteCB_Kar;
            sprite->y2 = -KAR_HOOGTE;
            PlaySE(SE_TRUCK_DOOR);
            sActie.fase++;
            break;
        case 1:
            if (++sActie.t < 16)
                break;
            sActie.t = 0;
            sActie.fase++;
            break;
        case 2:
            if ((gMain.vblankCounter1 & 31) == 0)
                PlaySE(SE_BRIDGE_WALK);
            sprite->y2 = ((gMain.vblankCounter1 >> 2) & 1) - KAR_HOOGTE;
            if (!LoopPad(speler, FALSE))
            {
                sprite->y2 = 0;
                WegSprite(sActie.sprite);
                WegSprite(sActie.sprite2);
                PlaySE(SE_TRUCK_STOP);
                ActieKlaar(taskId);
                return;
            }
            break;
        }
        break;
    case ACTIE_GEISER:
        if (sActie.fase == 0)
        {
            sPad[0] = sActie.x;
            sPad[1] = sActie.y;
            sPad[2] = 0;
            sActie.pad = sPad;
            sActie.route = sActie.y * 2;                    // twee frames per cel
            sActie.einde = 0;
            sActie.fase++;
            PlaySE(SE_M_WHIRLPOOL);
        }
        else if (sActie.fase == 1)
        {
            if (sActie.einde < sActie.route)
                sActie.einde++;
            sprite->y2 = -((gSineTable[sActie.einde * 128 / sActie.route] * (sActie.route > 40 ? 52 : 32)) >> 8);
            if (!LoopPad(speler, TRUE))
            {
                sprite->y2 = 0;
                PlaySE(SE_LEDGE);
                ActieKlaar(taskId);
            }
        }
        break;
    case ACTIE_SCHOTS:
        if (sActie.fase == 0)
        {
            i = sActie.route;
            sActie.x = (sRivier[i][0] + MAP_OFFSET - speler->currentCoords.x) * 16 + sprite->x + 8;     // linkerbovenhoek van de cel -> midden van de schots
            sActie.y = (sRivier[i][1] + MAP_OFFSET - speler->currentCoords.y) * 16 + sprite->y - sprite->centerToCornerVecY - 16 + 16;
            sActie.sprite = MaakSprite(1, sActie.x, sActie.y);
            gSprites[sActie.sprite].oam.priority = 3;
            sActie.fase++;
        }
        else if (sActie.route < sActie.einde)
        {
            struct Sprite *s = &gSprites[sActie.sprite];
            s32 sx = s->x + gSpriteCoordOffsetX, sy = s->y + gSpriteCoordOffsetY;

            s->x += (sRivier[sActie.route + 1][0] - sRivier[sActie.route][0]) * 2;
            s->y += (sRivier[sActie.route + 1][1] - sRivier[sActie.route][1]) * 2;
            if (++sActie.t == 8)
            {
                sActie.t = 0;
                sActie.route++;
            }
            if (sx < -24 || sx > DISPLAY_WIDTH + 24 || sy < -24 || sy > DISPLAY_HEIGHT + 24)
                sActie.route = sActie.einde;                // uit beeld: verderop hoor je hem vastlopen
        }
        else
        {
            STAND(nr) |= 1u << sActie.bit;
            WegSprite(sActie.sprite);
            PlaySE(SE_ICE_STAIRS);
            ActieKlaar(taskId);
        }
        break;
    case ACTIE_GROEI:
        if (sActie.fase == 0)
        {
            ZetKaart(d, STAND(nr));
            DrawWholeMapView();
            sActie.fase = 1;
        }
        if (++sActie.t & 1)
            break;
        for (i = 0; i < d->aantalPatches; i++)
        {
            p = &d->patches[i];
            if (p->bit != sActie.bit)
                continue;
            n = max(p->w, p->h);
            if (sActie.t / 2 > n)
            {
                if (n > 1)
                {
                    sActie.verborgen = 0;
                    if (sActie.einde)
                        PlaySE(SE_UNLOCK);
                    sActie.einde = FALSE;
                    ActieKlaar(taskId);
                    return;
                }
                continue;
            }
            n = sActie.t / 2;
            if (p->w >= p->h)                               // van de kant van de speler naar de overkant
                ZetCellen(d->alt[p->alt], p->x + p->w / 2 < sActie.x ? p->x + p->w - n : p->x, p->y, n, p->h);
            else
                ZetCellen(d->alt[p->alt], p->x, p->y + p->h / 2 < sActie.y ? p->y + p->h - n : p->y, p->w, n);
        }
        DrawWholeMapView();
        break;
    case ACTIE_CAMERA_IN:
        q = &sKamers[sBeeld.kamer];
        if (sActie.fase == 0)
        {
            sBeeld.x = 2 * q->x + 2 * q->b + 1 - (speler->currentCoords.x - MAP_OFFSET);
            sBeeld.y = speler->currentCoords.y - MAP_OFFSET;
            ZetAnker(0, 0);
            sActie.doelX = sprite->x + (q->x + 7 + MAP_OFFSET - speler->currentCoords.x) * 16;
            sActie.doelY = sprite->y + (q->y + 4 + MAP_OFFSET - speler->currentCoords.y) * 16;
            sActie.fase++;
        }
        else if (sActie.fase == 1)
        {
            if (!SchuifAnker(sActie.doelX, sActie.doelY))
                sActie.fase++;
        }
        else if (++sActie.t == 4)
        {
            SpawnSpecialObjectEventParameterized(speler->graphicsId, MOVEMENT_TYPE_FACE_UP, LOCALID_SPIEGELBEELD, sBeeld.x + MAP_OFFSET, sBeeld.y + MAP_OFFSET, 3);
            PlaySE(SE_GLASS_FLUTE);
            sBeeld.actief = TRUE;
            STAND(nr) |= BIT_CAMERA_VAST;
            sBeeld.nieuw = TRUE;
            ActieKlaar(taskId);
        }
        break;
    case ACTIE_CAMERA_UIT:
        if (sActie.fase == 0)
        {
            beeld = Beeld();
            if (beeld != NULL)
                RemoveObjectEvent(beeld);
            sBeeld.actief = FALSE;
            STAND(nr) &= ~BIT_CAMERA_VAST;
            if (!AnkerLeeft())
            {
                ActieKlaar(taskId);
                return;
            }
            sActie.fase++;
        }
        else if (sActie.fase == 1)
        {
            if (!SchuifAnker(sprite->x, sprite->y))
                sActie.fase++;
        }
        else if (++sActie.t == 2)
        {
            CameraObjectSetFollowedSpriteId(speler->spriteId);
            DestroySprite(&gSprites[sAnker]);
            ActieKlaar(taskId);
        }
        break;
    default:
        ActieKlaar(taskId);
        break;
    }
}
