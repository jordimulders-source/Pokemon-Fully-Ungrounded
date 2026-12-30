#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_camera.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "gym_planeten.h"
#include "palette.h"
#include "script.h"
#include "sound.h"
#include "sprite.h"
#include "task.h"
#include "trig.h"
#include "constants/event_object_movement.h"
#include "constants/event_objects.h"
#include "constants/flags.h"
#include "constants/map_groups.h"
#include "constants/songs.h"
#include "constants/vars.h"

/*
 * Gym 8 (Cosmic, Astrazonas): De Planeten.
 * De ruimte staat stil. Elke stap van de speler is een tik: dan schuift elke planeet een plek (een cel) op langs zijn baan.
 * Op een planeet loopt de speler op de plaats: de bol rolt onder zijn voeten door en neemt hem mee. Met A springt hij recht vooruit naar wat daar
 * precies twee cellen verderop ligt; springen en missen kosten geen tik, dus wat je ziet is wat je krijgt.
 * Vaart zijn planeet door puin, dan zweeft hij terug naar het plateau. Vanaf de binnenste baan springt hij recht het zwarte gat in (de uitgang).
 *
 * De hele stand is de klok (VAR_TEMP_0) en de planeet van de speler (VAR_TEMP_1). Tijdelijke variabelen gaan mee in de save en worden gewist bij een warp,
 * dus opslaan op een planeet werkt en elke zaal begint vanzelf op nul. Er zijn geen eigen save-velden.
 * De tegels onder de planeten zijn gewoon dicht; Planeten_Stap neemt de besturing over zolang de speler niet op vaste grond staat.
 * Zalen, banen en het bewijs dat je nooit vastloopt: tools/concept/kaarten/planeten.py -> src/data/gym_planeten.h.
 */

#define VAR_KLOK        VAR_TEMP_0
#define VAR_PLANEET     VAR_TEMP_1      // 0 = op vaste grond, anders nummer + 1
#define MAX_PLANETEN    8
#define MAX_PUIN        6
#define GEEN            0xFF
#define TAG_BOL         0x504C          // 'PL', + gezicht
#define TAG_RING        0x5060
#define TAG_PIJL        0x5061
#define TIK_LOPEN       16              // beeldjes per tik; deelt 16, zodat de camera op hele pixels blijft
#define TIK_RENNEN      8
#define BOL_Y           12              // het midden van een bol ligt iets onder het midden van de cel: daar staan de voeten

struct PlBaan
{
    const s8 (*plek)[2];
    u8 lengte;
};

struct PlGezicht
{
    const u8 *textuur;                  // 64x64, naadloos; 0-2 stof, 3-4 geeft zelf licht
    const u16 *palet;
};

struct PlPlaneet
{
    u8 baan, begin, gezicht;
    u16 bewoner;                        // graphics-id; zolang hij er woont kan de speler hier niet landen
    u16 vlag;                           // gezet zodra hij na zijn gevecht is vertrokken
    const u8 *script;
};

struct PlZaal
{
    u8 gatY, plateauY;
    u8 buiten;                          // buitenste baan: die komt langs het plateau
    u8 aantal, aantalPuin;
    s8 richting[3];
    struct PlPlaneet planeten[MAX_PLANETEN];
    u8 puin[MAX_PUIN][2];               // baan, plek
    const u8 *script;                   // het gat in
};

#include "data/gym_planeten.h"

enum { S_RUST, S_TIK, S_SPRONG, S_MIS, S_TERUG, S_GAT, S_WEG };

struct Planeten
{
    u8 stand;
    u8 zaal;                            // GEEN: deze plek hoort niet bij een zaal
    bool8 klaar;                        // sprites staan er
    bool8 eigen;                        // de speler wordt door deze gym bewogen (anders loopt hij gewoon)
    u8 tijd, duur;
    u8 richting;                        // waar de speler heen loopt of springt
    u8 draai;                           // even wachten na omdraaien, zoals bij gewoon lopen
    u8 na;                              // beeldjes tot de loopbeweging stopt
    u8 doel;                            // planeet waar hij heen springt, GEEN = plateau
    u8 fase;                            // draaiing van de schijf
    s8 dx, dy;                          // verplaatsing van de speler in cellen
    s16 restX, restY;                   // nog te zweven, in pixels
    s16 basisX, basisY;                 // spriteplek van cel (0, 0)
    u8 bol[MAX_PLANETEN];
    u8 ring[MAX_PLANETEN];
    u8 mens[MAX_PLANETEN];
    u8 pijl[4];
    u8 u[MAX_PLANETEN], v[MAX_PLANETEN]; // hoe ver de bol gerold is
    u16 vuil;                           // bollen die opnieuw getekend moeten worden
};

static EWRAM_DATA struct Planeten sP = {0};

static void Task_Planeten(u8 taskId);

static const u16 sBolPlek[] = INCBIN_U16("graphics/gym_planeten/plek.bin");
static const u8 ALIGNED(4) sBolLicht[] = INCBIN_U8("graphics/gym_planeten/licht.bin");
static const u32 sRing_Gfx[] = INCGFX_U32("graphics/gym_planeten/ring.png", ".4bpp");
static const u32 sPijl_Gfx[] = INCGFX_U32("graphics/gym_planeten/pijl.png", ".4bpp");
static const u16 sPijl_Pal[] = INCGFX_U16("graphics/gym_planeten/pijl.png", ".gbapal");

static const struct SpriteSheet sSheets[] =
{
    {.data = sRing_Gfx, .size = sizeof(sRing_Gfx), .tag = TAG_RING},
    {.data = sPijl_Gfx, .size = sizeof(sPijl_Gfx), .tag = TAG_PIJL},
};
static const struct SpritePalette sPijlPalet = {.data = sPijl_Pal, .tag = TAG_PIJL};

static const struct OamData sOam_Bol = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 2};
static const struct OamData sOam_Ring = {.shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 2};
static const struct OamData sOam_Pijl = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};

// Elke bol heeft eigen tegels, want hij wordt per beeld opnieuw getekend
static const struct SpriteFrameImage sBolTegels[] = {{.data = sRing_Gfx, .size = 16 * TILE_SIZE_4BPP}};

static const union AnimCmd sAnim_PijlOp[] = {ANIMCMD_FRAME(0, 1), ANIMCMD_END};
static const union AnimCmd sAnim_PijlNeer[] = {ANIMCMD_FRAME(0, 1, .vFlip = TRUE), ANIMCMD_END};
static const union AnimCmd sAnim_PijlRechts[] = {ANIMCMD_FRAME(4, 1), ANIMCMD_END};
static const union AnimCmd sAnim_PijlLinks[] = {ANIMCMD_FRAME(4, 1, .hFlip = TRUE), ANIMCMD_END};
static const union AnimCmd *const sAnims_Pijl[] = {sAnim_PijlNeer, sAnim_PijlOp, sAnim_PijlLinks, sAnim_PijlRechts}; // DIR_SOUTH..DIR_EAST

static const s8 sKant[][2] = {[DIR_NONE] = {0, 0}, [DIR_SOUTH] = {0, 1}, [DIR_NORTH] = {0, -1}, [DIR_WEST] = {-1, 0}, [DIR_EAST] = {1, 0}};
static const u8 sTol[] = {DIR_SOUTH, DIR_WEST, DIR_NORTH, DIR_EAST};

// ---- klok en banen
static bool32 InDeGym(void)
{
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_DIEPEJUNGLE_GYM) && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_DIEPEJUNGLE_GYM);
}

static struct ObjectEvent *Speler(void)
{
    return &gObjectEvents[gPlayerAvatar.objectEventId];
}

static struct Sprite *SpelerSprite(void)
{
    return &gSprites[Speler()->spriteId];
}

static u32 Baanplek(u32 i, u32 klok)
{
    const struct PlPlaneet *p = &sZalen[sP.zaal].planeten[i];
    s32 n = sBanen[p->baan].lengte;
    s32 plek = (s32)(p->begin + (klok % n) * sZalen[sP.zaal].richting[p->baan]) % n;

    return plek < 0 ? plek + n : plek;
}

// Kaartcel van planeet i op tijdstip klok
static void Cel(u32 i, u32 klok, s32 *x, s32 *y)
{
    const s8 *plek = sBanen[sZalen[sP.zaal].planeten[i].baan].plek[Baanplek(i, klok)];

    *x = GAT_X + plek[0];
    *y = sZalen[sP.zaal].gatY + plek[1];
}

static bool32 InPuin(u32 i, u32 klok)
{
    const struct PlZaal *zaal = &sZalen[sP.zaal];
    u32 k, plek = Baanplek(i, klok);

    for (k = 0; k < zaal->aantalPuin; k++)
        if (zaal->puin[k][0] == zaal->planeten[i].baan && zaal->puin[k][1] == plek)
            return TRUE;
    return FALSE;
}

static bool32 BewonerThuis(u32 i)
{
    const struct PlPlaneet *p = &sZalen[sP.zaal].planeten[i];

    return p->bewoner != 0 && !FlagGet(p->vlag);
}

static u32 Klok(void)
{
    return VarGet(VAR_KLOK) % PLANETEN_KLOK;
}

static u32 EigenPlaneet(void)
{
    u32 p = VarGet(VAR_PLANEET);

    return p == 0 || sP.zaal == GEEN || p > sZalen[sP.zaal].aantal ? GEEN : p - 1;
}

static bool32 OpVoorrand(s32 x, s32 y)
{
    return y == sZalen[sP.zaal].plateauY && abs(x - GAT_X) <= PLATEAU_BREED;
}

static bool32 VasteGrond(s32 x, s32 y)
{
    return !MapGridGetCollisionAt(x + MAP_OFFSET, y + MAP_OFFSET);
}

// ---- tekenen
// Tekent bol i in zijn eigen tegels: per pixel de plek in de textuur en de lichtval uit een tabel (planeten_bollen.py)
static void TekenBol(u32 i)
{
    const u8 *textuur = sGezichten[sZalen[sP.zaal].planeten[i].gezicht].textuur;
    const u16 *plek = sBolPlek;
    const u8 *licht = sBolLicht;
    u32 *doel = (u32 *)(OBJ_VRAM0 + gSprites[sP.bol[i]].oam.tileNum * TILE_SIZE_4BPP);
    u32 u = sP.u[i], v = sP.v[i];
    u32 rij, s, w, l, m;

    for (rij = 0; rij < 32 * 32 / 8; rij++)
    {
        w = 0;
        for (s = 0; s < 32; s += 4, plek++, licht++)
        {
            l = *licht;
            if (l > 1)
            {
                m = textuur[((*plek + (v << 6)) & (63 << 6)) | ((*plek + u) & 63)];
                l = m < 3 ? m * 4 + l : 11 + m;
            }
            w |= l << s;
        }
        *doel++ = w;
    }
}

static void SpriteCB_Planeten(struct Sprite *sprite)
{
}

static void ZetSprite(u32 spriteId, s32 x, s32 y, s32 marge)
{
    struct Sprite *sprite = &gSprites[spriteId];
    s32 sx = x + gSpriteCoordOffsetX, sy = y + gSpriteCoordOffsetY;

    sprite->x = x;
    sprite->y = y;
    // buiten beeld verbergen: de hoogte in OAM telt maar tot 256 en komt anders bovenaan terug
    sprite->invisible = (sx < -marge || sx > DISPLAY_WIDTH + marge || sy < -marge || sy > DISPLAY_HEIGHT + marge);
}

// Een bewoner die zijn gevecht verloor zweeft weg, op dezelfde manier als de speler zweeft
static void ZweefWeg(u32 i)
{
    struct Sprite *sprite = &gSprites[sP.mens[i]];

    sprite->y2 -= 2;
    if (sprite->y2 % 12 == 0)
        StartSpriteAnim(sprite, GetFaceDirectionAnimNum(sTol[(-sprite->y2 / 12) % 4]));
    if (sprite->y2 < -DISPLAY_HEIGHT)
    {
        DestroySprite(sprite);
        sP.mens[i] = MAX_SPRITES;
    }
}

// Zet alles op zijn plek; tijdens een tik ertussenin. De klok staat dan al op de nieuwe stand.
static void ZetPlaneten(void)
{
    u32 i, klok = Klok();
    s32 x, y, ox, oy;

    for (i = 0; i < sZalen[sP.zaal].aantal; i++)
    {
        Cel(i, klok, &x, &y);
        x *= 16;
        y *= 16;
        if (sP.stand == S_TIK)
        {
            Cel(i, (klok + PLANETEN_KLOK - 1) % PLANETEN_KLOK, &ox, &oy);
            x = ox * 16 + (x - ox * 16) * sP.tijd / sP.duur;
            y = oy * 16 + (y - oy * 16) * sP.tijd / sP.duur;
        }
        x += sP.basisX;
        y += sP.basisY;
        if (sP.bol[i] != MAX_SPRITES)
            ZetSprite(sP.bol[i], x, y, 20);
        if (sP.ring[i] != MAX_SPRITES)
            ZetSprite(sP.ring[i], x, y, 34);
        if (sP.mens[i] != MAX_SPRITES)
        {
            ZetSprite(sP.mens[i], x, y - BOL_Y, 20);
            if (!BewonerThuis(i))
                ZweefWeg(i);
        }
    }
}

static u32 MaakSprite(u32 tag, u32 paletTag, const struct OamData *oam, const struct SpriteFrameImage *images, u32 subpriority)
{
    struct SpriteTemplate template = gDummySpriteTemplate;
    u32 id;

    template.tileTag = tag;
    template.paletteTag = paletTag;
    template.oam = oam;
    template.images = images;
    if (tag == TAG_PIJL)
        template.anims = sAnims_Pijl;
    template.callback = SpriteCB_Planeten;
    id = CreateSpriteAtEnd(&template, 0, 0, subpriority);
    if (id != MAX_SPRITES)
    {
        gSprites[id].coordOffsetEnabled = TRUE;
        gSprites[id].invisible = TRUE;
    }
    return id;
}

static void ZetPijlen(void);
static bool32 NaastSpeler(u32 i, u32 *richting);

// Pas in het eerste beeldje: tijdens OnResume staat de camera-afstand van de vorige kaart er nog in
static void MaakZaal(void)
{
    const struct PlZaal *zaal;
    s16 x = MAP_OFFSET, y = MAP_OFFSET;
    u32 i, richting;

    sP.zaal = GEEN;
    for (i = 0; i < ARRAY_COUNT(sZalen); i++)
        if (gSaveBlock1Ptr->pos.y >= sZalen[i].gatY - 9 && gSaveBlock1Ptr->pos.y <= sZalen[i].plateauY + (i == 0 ? 20 : 5))
            sP.zaal = i;
    memset(sP.bol, MAX_SPRITES, sizeof(sP.bol));
    memset(sP.ring, MAX_SPRITES, sizeof(sP.ring));
    memset(sP.mens, MAX_SPRITES, sizeof(sP.mens));
    memset(sP.pijl, MAX_SPRITES, sizeof(sP.pijl));
    sP.stand = S_RUST;
    sP.eigen = FALSE;
    sP.klaar = TRUE;
    if (sP.zaal == GEEN)
        return;

    SetSpritePosToOffsetMapCoords(&x, &y, 8, BOL_Y);
    sP.basisX = x;
    sP.basisY = y;
    zaal = &sZalen[sP.zaal];
    for (i = 0; i < zaal->aantal; i++)
    {
        const struct PlPlaneet *p = &zaal->planeten[i];
        struct SpritePalette palet = {.data = sGezichten[p->gezicht].palet, .tag = TAG_BOL + p->gezicht};

        LoadSpritePalette(&palet);
        sP.bol[i] = MaakSprite(TAG_NONE, palet.tag, &sOam_Bol, sBolTegels, 240);
        if (sP.bol[i] != MAX_SPRITES)
            TekenBol(i);
        if (p->gezicht == GEZICHT_GAS)
            sP.ring[i] = MaakSprite(TAG_RING, TAG_PIJL, &sOam_Ring, NULL, 239);
        if (BewonerThuis(i))
        {
            sP.mens[i] = CreateObjectGraphicsSprite(p->bewoner, SpriteCB_Planeten, 0, 0, 200);
            if (sP.mens[i] != MAX_SPRITES)
            {
                gSprites[sP.mens[i]].coordOffsetEnabled = TRUE;
                gSprites[sP.mens[i]].oam.priority = 2;
                StartSpriteAnim(&gSprites[sP.mens[i]], NaastSpeler(i, &richting) ? GetFaceDirectionAnimNum(GetOppositeDirection(richting)) : ANIM_STD_FACE_SOUTH); // na het gevecht kijkt hij je nog aan
            }
        }
    }
    for (i = 0; i < ARRAY_COUNT(sP.pijl); i++)
    {
        sP.pijl[i] = MaakSprite(TAG_PIJL, TAG_PIJL, &sOam_Pijl, NULL, 0);
        if (sP.pijl[i] != MAX_SPRITES)
            StartSpriteAnim(&gSprites[sP.pijl[i]], i);
    }
    ZetPlaneten();
    ZetPijlen();
}

// De schijf draait alleen mee als de klok loopt. Zes stappen, dus na zes keer staat hij weer gelijk.
static void DraaiSchijf(void)
{
    u32 i;

    if (gPaletteFade.active)
        return;
    sP.fase = (sP.fase + 1) % 6;
    for (i = 0; i < ARRAY_COUNT(sSchijf); i++)
    {
        u16 kleur = gMapHeader.mapLayout->primaryTileset->palettes[sSchijf[i / 6 * 6 + (i + sP.fase) % 6] / 16][sSchijf[i / 6 * 6 + (i + sP.fase) % 6] % 16];
        gPlttBufferUnfaded[sSchijf[i]] = kleur;
        gPlttBufferFaded[sSchijf[i]] = kleur;
    }
}

// ---- springen
enum { D_NIETS, D_PLANEET, D_PLATEAU, D_GAT, D_BEWONER };

// Ligt planeet i precies twee cellen recht van de speler af?
static bool32 NaastSpeler(u32 i, u32 *richting)
{
    s32 x, y;
    u32 r;

    Cel(i, Klok(), &x, &y);
    x -= Speler()->currentCoords.x - MAP_OFFSET;
    y -= Speler()->currentCoords.y - MAP_OFFSET;
    for (r = DIR_SOUTH; r <= DIR_EAST; r++)
    {
        if (x == 2 * sKant[r][0] && y == 2 * sKant[r][1])
        {
            *richting = r;
            return TRUE;
        }
    }
    return FALSE;
}

// Wat ligt er in deze richting onder handbereik? Dezelfde regels als sprongen() in planeten.py
static u32 Doel(u32 richting, u32 *planeet)
{
    s32 dx = sKant[richting][0], dy = sKant[richting][1];
    s32 x = Speler()->currentCoords.x - MAP_OFFSET, y = Speler()->currentCoords.y - MAP_OFFSET;
    u32 i, op = EigenPlaneet(), klok = Klok();
    s32 px, py;

    *planeet = GEEN;
    if (op == GEEN && (richting != DIR_NORTH || !OpVoorrand(x, y)))
        return D_NIETS;
    for (i = 0; i < sZalen[sP.zaal].aantal; i++)
    {
        Cel(i, klok, &px, &py);
        if (i == op || px != x + 2 * dx || py != y + 2 * dy || InPuin(i, klok))
            continue;
        *planeet = i;
        return BewonerThuis(i) ? D_BEWONER : D_PLANEET;
    }
    if (op == GEEN)
        return D_NIETS;
    if (dy == 1 && OpVoorrand(x, y + 2))
        return D_PLATEAU;
    if (sZalen[sP.zaal].planeten[op].baan == 0 && x + 3 * dx == GAT_X && y + 3 * dy == sZalen[sP.zaal].gatY)
        return D_GAT;
    return D_NIETS;
}

static void ZetPijlen(void)
{
    u32 r, planeet, doel;
    s32 x = Speler()->currentCoords.x - MAP_OFFSET, y = Speler()->currentCoords.y - MAP_OFFSET;

    for (r = DIR_SOUTH; r <= DIR_EAST; r++)
    {
        u32 id = sP.pijl[r - DIR_SOUTH];

        if (id == MAX_SPRITES)
            continue;
        doel = sP.stand == S_RUST && !ArePlayerFieldControlsLocked() ? Doel(r, &planeet) : D_NIETS;
        if (doel == D_NIETS)
        {
            gSprites[id].invisible = TRUE;
            continue;
        }
        ZetSprite(id, sP.basisX + x * 16 + sKant[r][0] * 19, sP.basisY + y * 16 + sKant[r][1] * 19 - (r == DIR_NORTH ? 4 : 0), 16);
        gSprites[id].x2 = sKant[r][0] * ((gMain.vblankCounter1 >> 4) & 1);
        gSprites[id].y2 = sKant[r][1] * ((gMain.vblankCounter1 >> 4) & 1);
    }
}

// ---- de speler bewegen
static void Kijk(u32 richting)
{
    ObjectEventTurn(Speler(), richting);
    SpelerSprite()->animPaused = TRUE;
}

static void Verplaats(s32 dx, s32 dy)
{
    struct ObjectEvent *speler = Speler();

    speler->previousCoords = speler->currentCoords;
    speler->currentCoords.x += dx;
    speler->currentCoords.y += dy;
}

// Klok een verder. eigen: de speler loopt op de plaats, op zijn planeet of aan de rand van het plateau
static void StartTik(u32 duur, bool32 eigen)
{
    u32 op = EigenPlaneet(), klok = Klok();
    s32 x, y, nx, ny;

    sP.dx = sP.dy = 0;
    if (op != GEEN)
    {
        Cel(op, klok, &x, &y);
        Cel(op, (klok + 1) % PLANETEN_KLOK, &nx, &ny);
        sP.dx = nx - x;
        sP.dy = ny - y;
        Verplaats(sP.dx, sP.dy);
    }
    VarSet(VAR_KLOK, (klok + 1) % PLANETEN_KLOK);
    sP.stand = S_TIK;
    sP.eigen = eigen;
    sP.tijd = 0;
    sP.duur = duur;
}

// Terug naar het midden van het plateau; staat daar een trainer die naar de speler toe gelopen is, dan ernaast
static void StartTerug(void)
{
    s32 x = GAT_X, y = sZalen[sP.zaal].plateauY + 1;
    s32 dx, dy;

    while (x < GAT_X + 2 && GetObjectEventIdByXY(x + MAP_OFFSET, y + MAP_OFFSET) != OBJECT_EVENTS_COUNT)
        x++;
    dx = x - (Speler()->currentCoords.x - MAP_OFFSET);
    dy = y - (Speler()->currentCoords.y - MAP_OFFSET);

    VarSet(VAR_PLANEET, 0);
    Verplaats(dx, dy);
    sP.restX = dx * 16;
    sP.restY = dy * 16;
    sP.stand = S_TERUG;
    sP.eigen = TRUE;
    sP.tijd = 0;
    PlaySE(SE_M_ROCK_THROW);
}

static void EindTik(void)
{
    u32 op = EigenPlaneet();

    sP.stand = S_RUST;
    sP.na = 2;
    if (op != GEEN && InPuin(op, Klok()))
        StartTerug();
}

static void Spring(u32 richting)
{
    u32 planeet, doel = Doel(richting, &planeet);

    if (doel == D_BEWONER)
    {
        if (sP.mens[planeet] != MAX_SPRITES)
            StartSpriteAnim(&gSprites[sP.mens[planeet]], GetFaceDirectionAnimNum(GetOppositeDirection(richting)));
        LockPlayerFieldControls();
        ScriptContext_SetupScript(sZalen[sP.zaal].planeten[planeet].script);
        return;
    }
    sP.richting = richting;
    sP.eigen = TRUE;
    sP.tijd = 0;
    sP.doel = planeet;
    PlaySE(SE_LEDGE);
    if (doel == D_NIETS)
    {
        sP.stand = S_MIS;
        return;
    }
    sP.dx = sKant[richting][0] * (doel == D_GAT ? 3 : 2);
    sP.dy = sKant[richting][1] * (doel == D_GAT ? 3 : 2);
    sP.duur = doel == D_GAT ? 24 : 16;
    sP.stand = doel == D_GAT ? S_GAT : S_SPRONG;
    Verplaats(sP.dx, sP.dy);
}

static void Loopbeeld(u32 richting, bool32 rennen)
{
    struct Sprite *sprite = SpelerSprite();
    u32 anim = rennen ? GetRunningDirectionAnimNum(richting) : GetMoveDirectionAnimNum(richting);

    SetObjectEventDirection(Speler(), richting);
    if (sprite->animNum != anim || sprite->animEnded)
        StartSpriteAnim(sprite, anim);
    sprite->animPaused = FALSE;
}

static void Task_Planeten(u8 taskId)
{
    struct Sprite *sprite;
    u32 i, op;

    if (!sP.klaar)
        MaakZaal();
    if (sP.zaal == GEEN)
        return;
    sprite = SpelerSprite();
    op = EigenPlaneet();

    switch (sP.stand)
    {
    case S_RUST:
        if (sP.na != 0 && --sP.na == 0 && op != GEEN)
            Kijk(Speler()->facingDirection);
        else if (sP.na == 1 && sP.eigen && !Speler()->heldMovementActive && ArePlayerFieldControlsLocked())
            Kijk(Speler()->facingDirection);
        break;
    case S_TIK:
        sP.tijd++;
        sprite->x += sP.dx * 16 / sP.duur;
        sprite->y += sP.dy * 16 / sP.duur;
        for (i = 0; i < sZalen[sP.zaal].aantal; i++)
        {
            if (i == op)                // rolt onder de voeten door
            {
                sP.u[i] += sKant[sP.richting][0] * 16 / sP.duur;
                sP.v[i] += sKant[sP.richting][1] * 16 / sP.duur;
                if (sP.tijd % 2 == 0)
                    sP.vuil |= 1 << i;
            }
            else if (sP.tijd == 1 + i % 4)
            {
                sP.u[i] += 3;
                sP.vuil |= 1 << i;
            }
        }
        if (sP.tijd % 4 == 0)
            DraaiSchijf();
        if (sP.tijd >= sP.duur)
            EindTik();
        break;
    case S_SPRONG:
    case S_GAT:
        sP.tijd++;
        if (sP.tijd <= sP.duur)
        {
            sprite->x += sP.dx * 16 / sP.duur;
            sprite->y += sP.dy * 16 / sP.duur;
            sprite->y2 = -Sin(sP.tijd * 128 / sP.duur, sP.stand == S_GAT ? 18 : 12);
        }
        if (sP.stand == S_SPRONG)
        {
            if (sP.tijd < sP.duur)
                break;
            sprite->y2 = 0;
            VarSet(VAR_PLANEET, sP.doel == GEEN ? 0 : sP.doel + 1);
            sP.stand = S_RUST;
            Kijk(sP.richting);
            break;
        }
        // het gat in: steeds sneller tollen en dan weg
        if (sP.tijd == sP.duur)
            PlaySE(SE_M_TELEPORT);
        if (sP.tijd % (sP.tijd < sP.duur ? 6 : 3) == 0)
            Kijk(sTol[(sP.tijd / 3) % 4]);
        if (sP.tijd % 3 == 0)
            DraaiSchijf();
        if (sP.tijd == sP.duur + 36)
        {
            Speler()->invisible = TRUE;
            sP.stand = S_WEG;
            LockPlayerFieldControls();
            ScriptContext_SetupScript(sZalen[sP.zaal].script);
        }
        break;
    case S_MIS:                         // een eindje de ruimte in en rustig weer terug
        sP.tijd++;
        sprite->x2 = sKant[sP.richting][0] * Sin(sP.tijd * 128 / 72, 26);
        sprite->y2 = sKant[sP.richting][1] * Sin(sP.tijd * 128 / 72, 26) - Sin(sP.tijd * 128 / 72, 5);
        if (sP.tijd % 9 == 0)
            Kijk(sTol[(sP.tijd / 9) % 4]);
        if (sP.tijd == 72)
        {
            sprite->x2 = sprite->y2 = 0;
            sP.stand = S_RUST;
            Kijk(sP.richting);
        }
        break;
    case S_TERUG:
        sP.tijd++;
        if (sP.tijd < 12)
            break;
        i = min(4, abs(sP.restX));
        sprite->x += sP.restX < 0 ? -(s32)i : i;
        sP.restX += sP.restX < 0 ? i : -(s32)i;
        i = min(4, abs(sP.restY));
        sprite->y += sP.restY < 0 ? -(s32)i : i;
        sP.restY += sP.restY < 0 ? i : -(s32)i;
        if (sP.tijd % 6 == 0)
            Kijk(sTol[(sP.tijd / 6) % 4]);
        if (sP.restX == 0 && sP.restY == 0)
        {
            sP.stand = S_RUST;
            Kijk(DIR_NORTH);
        }
        break;
    }
    ZetPlaneten();
    ZetPijlen();
    if (sP.vuil != 0)                   // eentje per beeldje, die van de speler eerst
    {
        for (i = op != GEEN && (sP.vuil & (1 << op)) ? op : 0; !(sP.vuil & (1 << i)); i++)
            ;
        sP.vuil &= ~(1 << i);
        if (sP.bol[i] != MAX_SPRITES && !gSprites[sP.bol[i]].invisible)
            TekenBol(i);
    }
}

// ---- aanroepen vanuit field_player_avatar.c
bool32 Planeten_Bezig(void)
{
    return InDeGym() && sP.klaar && sP.eigen && sP.stand != S_RUST && sP.stand != S_WEG; // bij S_WEG wacht het script tot de speler stilstaat
}

// Een gewone stap op vaste grond: de ruimte schuift in hetzelfde tempo een plek op
void Planeten_SpelerBeweegt(u32 actie)
{
    u32 duur;

    if (actie >= MOVEMENT_ACTION_WALK_NORMAL_DOWN && actie <= MOVEMENT_ACTION_WALK_NORMAL_RIGHT)
        duur = TIK_LOPEN;
    else if ((actie >= MOVEMENT_ACTION_PLAYER_RUN_DOWN && actie <= MOVEMENT_ACTION_PLAYER_RUN_RIGHT)
          || (actie >= MOVEMENT_ACTION_WALK_FAST_DOWN && actie <= MOVEMENT_ACTION_WALK_FAST_RIGHT))
        duur = TIK_RENNEN;
    else
        return;
    if (!InDeGym() || !sP.klaar || sP.zaal == GEEN || EigenPlaneet() != GEEN)
        return;
    if (sP.stand == S_RUST || sP.stand == S_TIK)
        StartTik(duur, FALSE);
}

bool32 Planeten_Stap(enum Direction richting, u16 newKeys, u16 heldKeys)
{
    struct ObjectEvent *speler;
    s32 x, y;
    u32 op;
    bool32 rand, rennen;

    if (!InDeGym() || !sP.klaar || sP.zaal == GEEN)
        return FALSE;
    if (sP.stand != S_RUST)
    {
        if (sP.eigen)
            return TRUE;
        sP.tijd = sP.duur;              // de gewone stap is klaar: dan is de tik dat ook
        EindTik();
    }
    speler = Speler();
    x = speler->currentCoords.x - MAP_OFFSET;
    y = speler->currentCoords.y - MAP_OFFSET;
    op = EigenPlaneet();
    if (op == GEEN && !VasteGrond(x, y))
    {
        StartTerug();                   // kan niet voorkomen, maar dan zit je in elk geval nooit vast
        return TRUE;
    }
    rand = op == GEEN && speler->facingDirection == DIR_NORTH && OpVoorrand(x, y);
    if ((newKeys & A_BUTTON) && (op != GEEN || rand))
    {
        Spring(speler->facingDirection);
        return TRUE;
    }
    if (op == GEEN && !(rand && richting == DIR_NORTH))
    {
        sP.draai = 0;
        return FALSE;
    }
    if (richting == DIR_NONE)
    {
        sP.draai = 0;
        return TRUE;
    }
    if (richting != speler->facingDirection && sP.na == 0)
    {
        Kijk(richting);
        sP.draai = 8;
        return TRUE;
    }
    if (sP.draai != 0)
    {
        sP.draai--;
        return TRUE;
    }
    rennen = (heldKeys & B_BUTTON) && FlagGet(FLAG_SYS_B_DASH);
    sP.richting = richting;
    Loopbeeld(richting, rennen);
    StartTik(rennen ? TIK_RENNEN : TIK_LOPEN, TRUE);
    return TRUE;
}

// ---- special: OnResume, na het laden en na elk menu; alle sprites en taken zijn dan weg
void PlanetenHervat(void)
{
    u32 i;

    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Planeten)
            DestroySprite(&gSprites[i]);
    for (i = 0; i < ARRAY_COUNT(sSheets); i++)
        if (GetSpriteTileStartByTag(sSheets[i].tag) == TAG_NONE)
            LoadSpriteSheet(&sSheets[i]);
    LoadSpritePalette(&sPijlPalet);
    if (FindTaskIdByFunc(Task_Planeten) == TASK_NONE)
        CreateTask(Task_Planeten, 80);
    sP.klaar = FALSE;                   // sprites in het eerste beeldje opnieuw maken
    sP.vuil = 0;
    sP.na = 0;
}
