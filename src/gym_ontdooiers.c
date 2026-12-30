#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_camera.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "gym_ontdooiers.h"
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
#include "constants/species.h"
#include "constants/vars.h"

/*
 * Gym 2 (Ice, Helado Heights): De Ontdooiers.
 * Iedereen in de zaal is midden in een beweging bevroren. Een ketel van de kachel is goed voor één blok ijs; wie ontdooid is, loopt rechtdoor
 * tot iets hem tegenhoudt. Is dat een hendel, dan trekt een mens (of een zwemmer) eraan; is dat een slee, dan duwt een Pokémon hem weg, ook rechtdoor.
 * Een slee die in het water komt is een brug, en een bevroren zwemmer is een schots waar je overheen kunt.
 *
 * De hele stand van een zaal is de volgorde van ontdooien (één tijdelijke variabele per zaal). Alles volgt daaruit: Speel() speelt de rij na.
 * Tijdelijke variabelen gaan mee in de save en worden gewist bij een warp; een gehaalde zaal (vlag) krijgt dan de vaste oplossing, zodat de weg open blijft.
 * Zalen, regels en bewijs: tools/concept/kaarten/ontdooiers.py en ontdooiers_zoek.cpp. src/data/gym_ontdooiers.h komt uit tools/grounded/maptools/gymzaal_ontdooiers.py.
 */

#define ZALEN       3
#define ZAAL_X0     1       // kaartcoördinaat van de linkerkolom van een zaal
#define ZAAL_B      13
#define ZAAL_H      9
#define MAX_WIE     7
#define MAX_SLEE    2
#define GEEN        0xFF
#define BEVROREN_GFX OBJ_EVENT_GFX_ITEM_BALL // onzichtbaar onder het blok ijs; spaart kleurenpaletten zolang iemand bevroren is
#define TAG_BLOK    0x4F49  // 'OI', vier paletten
#define TAG_ZWEM    0x4F4D
#define TAG_DINGEN  0x4F4E

enum { MENS, DUWER, TRAINER, ZWEMMER };

struct OntWissel
{
    u8 x, y;
    u16 cel[5];             // metatile en botsing per stand
};

struct OntGroep
{
    const struct OntWissel *wissels;
    u32 aantal;
};

struct OntWie
{
    u8 soort, x, y, richting;
    u8 localId;             // 0 = zwemmer: heeft geen object
    u8 palet, beeld;        // blok ijs in sBeelden_Blok
    s8 schuif;              // het blok staat een paar pixels opzij: tegen de wand, naast de kachel
    u16 gfx;
};

struct OntPlek { u8 x, y, groep; };

struct OntZaal
{
    const char *kaart;      // 13 x 9, zie ontdooiers.py
    const struct OntWie *wie;
    u8 aantal, y0, ketels, sleeen;
    u8 sleeId[MAX_SLEE];
    u8 ketelGroep, hendelGroep;
    u8 kijkX, kijkBreed;    // midden van de balken die de hendel beweegt
    u8 kijkY;
    u8 gevechten;           // zoveel van de mensen in deze zaal willen vechten
    struct OntPlek brug;    // de enige plek waar een slee in het water kan komen; groep GEEN = kan hier niet
    struct OntPlek schots;
    u16 oplossing;
    u16 vlag;
};

static const u32 sBlok0[] = INCGFX_U32("graphics/gym_ontdooiers/blok0.png", ".4bpp");
static const u32 sBlok1[] = INCGFX_U32("graphics/gym_ontdooiers/blok1.png", ".4bpp");
static const u32 sBlok2[] = INCGFX_U32("graphics/gym_ontdooiers/blok2.png", ".4bpp");
static const u32 sBlok3[] = INCGFX_U32("graphics/gym_ontdooiers/blok3.png", ".4bpp");
static const u32 sZwem_Gfx[] = INCGFX_U32("graphics/gym_ontdooiers/zwem.png", ".4bpp");
static const u32 sDingen_Gfx[] = INCGFX_U32("graphics/gym_ontdooiers/dingen.png", ".4bpp");
static const u32 sSlee_Gfx[] = INCGFX_U32("graphics/gym_ontdooiers/slee.png", ".4bpp");
static const u16 sBlok0_Pal[] = INCGFX_U16("graphics/gym_ontdooiers/blok0.png", ".gbapal");
static const u16 sBlok1_Pal[] = INCGFX_U16("graphics/gym_ontdooiers/blok1.png", ".gbapal");
static const u16 sBlok2_Pal[] = INCGFX_U16("graphics/gym_ontdooiers/blok2.png", ".gbapal");
static const u16 sBlok3_Pal[] = INCGFX_U16("graphics/gym_ontdooiers/blok3.png", ".gbapal");
static const u16 sZwem_Pal[] = INCGFX_U16("graphics/gym_ontdooiers/zwem.png", ".gbapal");
static const u16 sDingen_Pal[] = INCGFX_U16("graphics/gym_ontdooiers/dingen.png", ".gbapal");

#include "data/gym_ontdooiers.h"

static const struct SpritePalette sPaletten[] =
{
    {sBlok0_Pal, TAG_BLOK}, {sBlok1_Pal, TAG_BLOK + 1}, {sBlok2_Pal, TAG_BLOK + 2}, {sBlok3_Pal, TAG_BLOK + 3},
    {sZwem_Pal, TAG_ZWEM}, {sDingen_Pal, TAG_DINGEN}, {},
};

struct Stand
{
    char kaart[ZAAL_B * ZAAL_H];
    s8 x[MAX_WIE], y[MAX_WIE];
    s8 sleeX[MAX_SLEE], sleeY[MAX_SLEE];
    bool8 brug;             // er ligt een slee in het water
    bool8 om;               // de hendel is om
    bool8 vrij[MAX_WIE];    // ontdooid
};

struct Loopje
{
    u8 stappen, duw, slee;
    bool8 hendel, brug;
};

struct Ontdooiers
{
    u8 blok[ZALEN][MAX_WIE];
    u8 slee[ZALEN][MAX_SLEE];
    u8 zwem[ZALEN];
    u8 ketel;
    u8 beeld;               // stand van het blok dat nu smelt
    u8 bezigZaal, bezigWie; // wie er nu smelt
    bool8 schenkt;
};

static EWRAM_DATA struct Ontdooiers sOnt = {0};
static const s8 sDX[] = {[DIR_SOUTH] = 0, [DIR_NORTH] = 0, [DIR_WEST] = -1, [DIR_EAST] = 1};
static const s8 sDY[] = {[DIR_SOUTH] = 1, [DIR_NORTH] = -1, [DIR_WEST] = 0, [DIR_EAST] = 0};

static void Task_Ontdooiers(u8 taskId);
static void Task_Smelt(u8 taskId);
static void Task_Loop(u8 taskId);

// ---- de stand: bits 0-11 wie er ontdooid zijn (3 bits per ketel), 12-14 hoeveel, 15 de speler draagt een ketel
#define ST_AANTAL(v)    (((v) >> 12) & 7)
#define ST_WIE(v, n)    (((v) >> (3 * (n))) & 7)
#define ST_DRAAGT       0x8000

static u16 StandVan(u32 z)
{
    return VarGet(VAR_TEMP_0 + z);
}

static u32 ZaalVanSpeler(void)
{
    u32 z;

    for (z = 0; z < ZALEN; z++)
        if (gSaveBlock1Ptr->pos.y >= sZalen[z].y0 && gSaveBlock1Ptr->pos.y < sZalen[z].y0 + ZAAL_H)
            return z;
    return ZALEN;
}

static char Cel(const struct Stand *s, s32 x, s32 y)
{
    if (x < 0 || y < 0 || x >= ZAAL_B || y >= ZAAL_H)
        return '#';
    return s->kaart[y * ZAAL_B + x];
}

static bool32 Bezet(const struct OntZaal *zaal, const struct Stand *s, s32 x, s32 y)
{
    u32 i;

    for (i = 0; i < zaal->aantal; i++)
        if (s->x[i] == x && s->y[i] == y)
            return TRUE;
    return FALSE;
}

static bool32 Tegen(const struct OntZaal *zaal, const struct Stand *s, s32 x, s32 y)
{
    char c = Cel(s, x, y);

    return !(c == '.' || (c >= 'a' && c <= 'c')) || Bezet(zaal, s, x, y);
}

static bool32 Water(const struct OntZaal *zaal, const struct Stand *s, s32 x, s32 y)
{
    return Cel(s, x, y) == '~' && !Bezet(zaal, s, x, y);
}

static void BeginStand(const struct OntZaal *zaal, struct Stand *s)
{
    u32 i, n = 0;

    memset(s, 0, sizeof(*s));
    memcpy(s->kaart, zaal->kaart, sizeof(s->kaart));
    for (i = 0; i < zaal->aantal; i++)
    {
        s->x[i] = zaal->wie[i].x;
        s->y[i] = zaal->wie[i].y;
    }
    for (i = 0; i < sizeof(s->kaart); i++)
    {
        if (s->kaart[i] == 'S' && n < MAX_SLEE)
        {
            s->sleeX[n] = i % ZAAL_B;
            s->sleeY[n++] = i / ZAAL_B;
        }
    }
}

// Dezelfde regels als Stand.ontdooi in ontdooiers.py en ontdooi() in ontdooiers_zoek.cpp
static void Ontdooi(const struct OntZaal *zaal, struct Stand *s, u32 i, struct Loopje *l)
{
    const struct OntWie *wie = &zaal->wie[i];
    s32 dx = sDX[wie->richting], dy = sDY[wie->richting];
    s32 x = s->x[i], y = s->y[i];
    u32 k;
    char c;

    memset(l, 0, sizeof(*l));
    l->slee = GEEN;
    s->vrij[i] = TRUE;
    while (wie->soort == ZWEMMER ? Water(zaal, s, x + dx, y + dy) : !Tegen(zaal, s, x + dx, y + dy))
    {
        s->x[i] = x += dx;
        s->y[i] = y += dy;
        l->stappen++;
    }
    x += dx;
    y += dy;
    c = Cel(s, x, y);
    if ((wie->soort == MENS || wie->soort == ZWEMMER) && c >= '1' && c <= '3')
    {
        l->hendel = TRUE;
        s->om ^= 1;
        for (k = 0; k < sizeof(s->kaart); k++)
        {
            if (s->kaart[k] == c - '1' + 'A')
                s->kaart[k] += 'a' - 'A';
            else if (s->kaart[k] == c - '1' + 'a')
                s->kaart[k] -= 'a' - 'A';
        }
    }
    if (wie->soort == DUWER && c == 'S')
    {
        for (k = 0; k < zaal->sleeen; k++)
            if (s->sleeX[k] == x && s->sleeY[k] == y)
                l->slee = k;
        s->kaart[y * ZAAL_B + x] = '.';
        while (TRUE)
        {
            if (Water(zaal, s, x + dx, y + dy))
                l->brug = TRUE;
            else if (Tegen(zaal, s, x + dx, y + dy))
                break;
            x += dx;
            y += dy;
            l->duw++;
            if (l->brug)
                break;
        }
        s->kaart[y * ZAAL_B + x] = l->brug ? '.' : 'S';
        s->sleeX[l->slee] = x;
        s->sleeY[l->slee] = y;
        s->brug |= l->brug;
    }
}

// De stand na de eerste n ontdooide figuren
static void Speel(u32 z, u32 n, struct Stand *s)
{
    u32 i;
    struct Loopje l;
    u16 v = StandVan(z);

    BeginStand(&sZalen[z], s);
    for (i = 0; i < n; i++)
        Ontdooi(&sZalen[z], s, ST_WIE(v, i), &l);
}

static bool32 IsVrij(u32 z, u32 i)
{
    u32 k;
    u16 v = StandVan(z);

    for (k = 0; k < ST_AANTAL(v); k++)
        if (ST_WIE(v, k) == i)
            return TRUE;
    return FALSE;
}

// ---- tegels en objecten naar de stand zetten
static void ZetGroep(u32 g, u32 stand, bool32 teken)
{
    u32 i;

    if (g == GEEN)
        return;
    for (i = 0; i < sGroepen[g].aantal; i++)
    {
        const struct OntWissel *w = &sGroepen[g].wissels[i];
        MapGridSetMetatileIdAt(w->x + MAP_OFFSET, w->y + MAP_OFFSET, w->cel[stand]);
        if (teken)
            CurrentMapDrawMetatileAt(w->x + MAP_OFFSET, w->y + MAP_OFFSET);
    }
}

static void ZetKetels(u32 z, bool32 teken)
{
    u16 v = StandVan(z);

    ZetGroep(sZalen[z].ketelGroep, ST_AANTAL(v) + ((v & ST_DRAAGT) != 0), teken);
}

static void ZetTegels(u32 z, bool32 teken)
{
    struct Stand s;
    const struct OntZaal *zaal = &sZalen[z];
    u32 i;

    Speel(z, ST_AANTAL(StandVan(z)), &s);
    ZetKetels(z, teken);
    ZetGroep(zaal->hendelGroep, s.om, teken);
    ZetGroep(zaal->brug.groep, s.brug, teken);
    for (i = 0; i < zaal->aantal; i++)
        if (zaal->wie[i].soort == ZWEMMER)
            ZetGroep(zaal->schots.groep, s.vrij[i], teken);
}

static struct ObjectEvent *Object(u32 localId)
{
    u8 id;

    if (localId == 0 || TryGetObjectEventIdByLocalIdAndMap(localId, gSaveBlock1Ptr->location.mapNum, gSaveBlock1Ptr->location.mapGroup, &id))
        return NULL;
    return &gObjectEvents[id];
}

static void ZetSjabloon(u32 localId, s32 x, s32 y, u32 gfx)
{
    u32 i;

    for (i = 0; i < OBJECT_EVENT_TEMPLATES_COUNT; i++)
    {
        struct ObjectEventTemplate *t = &gSaveBlock1Ptr->objectEventTemplates[i];
        if (t->localId == localId)
        {
            t->x = x;
            t->y = y;
            t->graphicsId = gfx;
            return;
        }
    }
}

// Haalt een object weg; TrySpawnObjectEvents maakt het opnieuw volgens het sjabloon, met het goede palet
static void Opnieuw(u32 localId)
{
    struct ObjectEvent *obj = Object(localId);

    if (obj != NULL)
        RemoveObjectEvent(obj);
}

static void ZetSjablonen(u32 z)
{
    struct Stand s;
    const struct OntZaal *zaal = &sZalen[z];
    u32 i;

    Speel(z, ST_AANTAL(StandVan(z)), &s);
    for (i = 0; i < zaal->aantal; i++)
        if (zaal->wie[i].localId != 0)
            ZetSjabloon(zaal->wie[i].localId, s.x[i] + ZAAL_X0, s.y[i] + zaal->y0, s.vrij[i] ? zaal->wie[i].gfx : BEVROREN_GFX);
    for (i = 0; i < zaal->sleeen; i++)
    {
        if (Cel(&s, s.sleeX[i], s.sleeY[i]) == 'S')
            ZetSjabloon(zaal->sleeId[i], s.sleeX[i] + ZAAL_X0, s.sleeY[i] + zaal->y0, BEVROREN_GFX);
        else
            ZetSjabloon(zaal->sleeId[i], 0, zaal->y0, BEVROREN_GFX);  // hij is nu een brug: het object gaat de muur in
    }
}

// ---- sprites
static const struct OamData sOam_Blok = {.shape = SPRITE_SHAPE(32x64), .size = SPRITE_SIZE(32x64), .priority = 2};
static const struct OamData sOam_Zwem = {.shape = SPRITE_SHAPE(32x32), .size = SPRITE_SIZE(32x32), .priority = 2};
static const struct OamData sOam_Slee = {.shape = SPRITE_SHAPE(16x32), .size = SPRITE_SIZE(16x32), .priority = 2};
static const struct OamData sOam_Klein = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 2};

static const union AnimCmd sAnim_0[] = {ANIMCMD_FRAME(0, 1), ANIMCMD_END};
static const union AnimCmd sAnim_1[] = {ANIMCMD_FRAME(1, 1), ANIMCMD_END};
static const union AnimCmd sAnim_2[] = {ANIMCMD_FRAME(2, 1), ANIMCMD_END};
static const union AnimCmd sAnim_3[] = {ANIMCMD_FRAME(3, 1), ANIMCMD_END};
static const union AnimCmd *const sAnims_Blok[] = {sAnim_0, sAnim_1, sAnim_2, sAnim_3};
static const union AnimCmd sAnim_ZwemOp[] = {ANIMCMD_FRAME(0, 20), ANIMCMD_FRAME(1, 20), ANIMCMD_JUMP(0)};
static const union AnimCmd sAnim_ZwemOpzij[] = {ANIMCMD_FRAME(2, 20), ANIMCMD_FRAME(3, 20), ANIMCMD_JUMP(0)};
static const union AnimCmd *const sAnims_Zwem[] = {sAnim_ZwemOp, sAnim_ZwemOpzij};
static const union AnimCmd sAnim_Stoom[] = {ANIMCMD_FRAME(1, 6), ANIMCMD_FRAME(2, 7), ANIMCMD_FRAME(3, 8), ANIMCMD_FRAME(4, 8), ANIMCMD_END};
static const union AnimCmd *const sAnims_Klein[] = {sAnim_0, sAnim_Stoom};

static const struct SpriteFrameImage sBeelden_Zwem[] =
{
    overworld_frame(sZwem_Gfx, 4, 4, 0), overworld_frame(sZwem_Gfx, 4, 4, 1), overworld_frame(sZwem_Gfx, 4, 4, 2), overworld_frame(sZwem_Gfx, 4, 4, 3),
};
static const struct SpriteFrameImage sBeelden_Klein[] =
{
    overworld_frame(sDingen_Gfx, 2, 2, 0), overworld_frame(sDingen_Gfx, 2, 2, 1), overworld_frame(sDingen_Gfx, 2, 2, 2), overworld_frame(sDingen_Gfx, 2, 2, 3), overworld_frame(sDingen_Gfx, 2, 2, 4),
};
static const struct SpriteFrameImage sBeelden_Slee[] = {overworld_frame(sSlee_Gfx, 2, 4, 0)};

static void SpriteCB_Vast(struct Sprite *sprite)
{
}

static void SpriteCB_Stoom(struct Sprite *sprite)
{
    if (++sprite->data[0] & 1)
        sprite->y2--;
    if (sprite->animEnded)
        DestroySprite(sprite);
}

static void SpriteCB_Ketel(struct Sprite *sprite);
static void SpriteCB_Zwem(struct Sprite *sprite);

static const struct SpriteTemplate sTemplate_Blok = {.tileTag = TAG_NONE, .paletteTag = TAG_BLOK, .oam = &sOam_Blok, .anims = sAnims_Blok, .callback = SpriteCB_Vast};
static const struct SpriteTemplate sTemplate_Slee = {.tileTag = TAG_NONE, .paletteTag = TAG_DINGEN, .oam = &sOam_Slee, .anims = sAnims_Blok, .images = sBeelden_Slee, .callback = SpriteCB_Vast};
static const struct SpriteTemplate sTemplate_Zwem = {.tileTag = TAG_NONE, .paletteTag = TAG_ZWEM, .oam = &sOam_Zwem, .anims = sAnims_Zwem, .images = sBeelden_Zwem, .callback = SpriteCB_Zwem};
static const struct SpriteTemplate sTemplate_Ketel = {.tileTag = TAG_NONE, .paletteTag = TAG_DINGEN, .oam = &sOam_Klein, .anims = sAnims_Klein, .images = sBeelden_Klein, .callback = SpriteCB_Ketel};
static const struct SpriteTemplate sTemplate_Stoom = {.tileTag = TAG_NONE, .paletteTag = TAG_DINGEN, .oam = &sOam_Klein, .anims = sAnims_Klein, .images = sBeelden_Klein, .callback = SpriteCB_Stoom};

static u8 Maak(const struct SpriteTemplate *template, s32 x, s32 y)
{
    u8 id = CreateSprite(template, x, y, 0);

    if (id != MAX_SPRITES)
        gSprites[id].coordOffsetEnabled = TRUE;
    return id;
}

static void Weg(u8 *id)
{
    if (*id < MAX_SPRITES)
        DestroySprite(&gSprites[*id]);
    *id = MAX_SPRITES;
}

// De kist of het ijs volgt het onzichtbare object eronder, dus ook zijn diepte en zijn stappen
static void Volg(u8 id, struct ObjectEvent *obj, s32 hoogte, s32 dx)
{
    struct Sprite *van, *sprite;

    obj->invisible = TRUE;
    if (id >= MAX_SPRITES)
        return;
    van = &gSprites[obj->spriteId];
    sprite = &gSprites[id];
    sprite->x = van->x + dx;
    sprite->y = van->y - van->centerToCornerVecY - hoogte / 2;
    sprite->x2 = van->x2;
    sprite->y2 = van->y2;
    sprite->subpriority = van->subpriority;
    sprite->oam.priority = van->oam.priority;
}

static void SpriteCB_Zwem(struct Sprite *sprite)
{
    s32 x = sprite->x + gSpriteCoordOffsetX;
    s32 y = sprite->y + gSpriteCoordOffsetY;

    sprite->invisible = (x < -16 || x > DISPLAY_WIDTH + 16 || y < -16 || y > DISPLAY_HEIGHT + 16);
    SetObjectSubpriorityByElevation(3, sprite, 1);
}

static void SpriteCB_Ketel(struct Sprite *sprite)
{
    static const s8 sPlek[][2] = {[DIR_SOUTH] = {7, 5}, [DIR_NORTH] = {-7, 3}, [DIR_WEST] = {-8, 5}, [DIR_EAST] = {8, 5}};
    struct ObjectEvent *speler = &gObjectEvents[gPlayerAvatar.objectEventId];
    struct Sprite *van = &gSprites[speler->spriteId];
    u32 r = speler->facingDirection;

    if (r > DIR_EAST)
        r = DIR_SOUTH;
    sprite->x = van->x;
    sprite->y = van->y;
    sprite->x2 = van->x2 + sPlek[r][0];
    sprite->y2 = van->y2 + sPlek[r][1];
    sprite->hFlip = (r == DIR_WEST || r == DIR_NORTH);
    sprite->oam.priority = van->oam.priority;
    sprite->subpriority = r == DIR_NORTH ? van->subpriority + 1 : van->subpriority - (van->subpriority != 0);
    sprite->invisible = van->invisible;
}

static void MaakZwemmer(u32 z, const struct OntWie *wie, s32 x, s32 y)
{
    s16 px = x + ZAAL_X0 + MAP_OFFSET, py = y + sZalen[z].y0 + MAP_OFFSET;

    SetSpritePosToOffsetMapCoords(&px, &py, 8, 0);
    sOnt.zwem[z] = Maak(&sTemplate_Zwem, px, py);
    if (sOnt.zwem[z] != MAX_SPRITES)
        StartSpriteAnim(&gSprites[sOnt.zwem[z]], wie->richting == DIR_NORTH ? 0 : 1);
}

static void Stoom(s32 x, s32 y, u32 n)
{
    static const s8 sWolk[][2] = {{-7, 4}, {6, 0}, {0, -8}, {-9, -8}, {8, -12}, {-2, 6}, {4, -16}, {-6, -18}};
    u8 id = Maak(&sTemplate_Stoom, x + sWolk[n % ARRAY_COUNT(sWolk)][0], y + sWolk[n % ARRAY_COUNT(sWolk)][1]);

    if (id != MAX_SPRITES)
        StartSpriteAnim(&gSprites[id], 1);
}

static void ZorgVoorZaal(u32 z)
{
    const struct OntZaal *zaal = &sZalen[z];
    struct ObjectEvent *obj;
    u32 i;

    for (i = 0; i < zaal->aantal; i++)
    {
        const struct OntWie *wie = &zaal->wie[i];
        bool32 vrij = IsVrij(z, i);

        if (wie->soort == ZWEMMER)
        {
            if (!vrij)
            {
                if (!(sOnt.bezigZaal == z && sOnt.bezigWie == i))
                    Weg(&sOnt.zwem[z]);
            }
            else if (sOnt.zwem[z] == MAX_SPRITES)
            {
                struct Stand s;
                Speel(z, ST_AANTAL(StandVan(z)), &s);
                MaakZwemmer(z, wie, s.x[i], s.y[i]);
            }
            continue;
        }
        obj = Object(wie->localId);
        if (vrij || obj == NULL)
        {
            Weg(&sOnt.blok[z][i]);
            continue;
        }
        if (sOnt.blok[z][i] == MAX_SPRITES)
        {
            struct SpriteTemplate t = sTemplate_Blok;
            t.paletteTag += wie->palet;
            t.images = &sBeelden_Blok[wie->beeld];
            sOnt.blok[z][i] = Maak(&t, 0, 0);
        }
        Volg(sOnt.blok[z][i], obj, 64, wie->schuif);
    }
    for (i = 0; i < zaal->sleeen; i++)
    {
        obj = Object(zaal->sleeId[i]);
        if (obj == NULL || obj->currentCoords.x == MAP_OFFSET)
        {
            if (obj != NULL)
                obj->invisible = TRUE;
            Weg(&sOnt.slee[z][i]);
            continue;
        }
        if (sOnt.slee[z][i] == MAX_SPRITES)
            sOnt.slee[z][i] = Maak(&sTemplate_Slee, 0, 0);
        Volg(sOnt.slee[z][i], obj, 32, 0);
    }
}

static void Task_Ontdooiers(u8 taskId)
{
    struct ObjectEvent *speler = &gObjectEvents[gPlayerAvatar.objectEventId];
    s32 y = speler->currentCoords.y - MAP_OFFSET;
    bool32 draagt = FALSE;
    u32 z;

    for (z = 0; z < ZALEN; z++)
    {
        ZorgVoorZaal(z);
        // De deur door: deze zaal is gehaald, en een ketel die je nog had blijft hier. Loop je terug zonder te halen, dan ook
        if (y == sZalen[z].y0 - 1 && !FlagGet(sZalen[z].vlag))
            FlagSet(sZalen[z].vlag);
        if (StandVan(z) & ST_DRAAGT)
        {
            if (y < sZalen[z].y0 || y >= sZalen[z].y0 + ZAAL_H)
            {
                VarSet(VAR_TEMP_0 + z, StandVan(z) & ~ST_DRAAGT);
                ZetKetels(z, TRUE);
            }
            else
            {
                draagt = !sOnt.schenkt;
            }
        }
    }
    if (!draagt)
        Weg(&sOnt.ketel);
    else if (sOnt.ketel == MAX_SPRITES)
        sOnt.ketel = Maak(&sTemplate_Ketel, 0, 0);
}

// ---- specials
// OnTransition: een nieuwe binnenkomst. Gehaalde zalen staan opgelost, de rest is weer bevroren
void Ontdooi_Overgang(void)
{
    u32 z;

    for (z = 0; z < ZALEN; z++)
    {
        VarSet(VAR_TEMP_0 + z, FlagGet(sZalen[z].vlag) ? sZalen[z].oplossing : 0);
        ZetSjablonen(z);
    }
}

// OnLoad
void Ontdooi_Laden(void)
{
    u32 z;

    for (z = 0; z < ZALEN; z++)
        ZetTegels(z, FALSE);
}

// OnResume: na het laden, een menu en een gevecht zijn alle sprites en taken weg
void Ontdooi_Hervat(void)
{
    u32 i;

    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && (gSprites[i].callback == SpriteCB_Vast || gSprites[i].callback == SpriteCB_Zwem || gSprites[i].callback == SpriteCB_Ketel || gSprites[i].callback == SpriteCB_Stoom))
            DestroySprite(&gSprites[i]);
    memset(&sOnt, MAX_SPRITES, sizeof(sOnt));
    sOnt.bezigZaal = GEEN;
    sOnt.schenkt = FALSE;
    LoadSpritePalettes(sPaletten);
    if (!FuncIsActiveTask(Task_Ontdooiers))
        CreateTask(Task_Ontdooiers, 80);
}

// VAR_RESULT: 0 ketel gepakt, 1 je hebt er al een (en er is nog niemand ontdooid), 2 alles opnieuw bevriezen?, 3 deze zaal is al gehaald
void Ontdooi_Kachel(void)
{
    u32 z = ZaalVanSpeler();
    u16 v;

    gSpecialVar_Result = 3;
    if (z == ZALEN || FlagGet(sZalen[z].vlag))
        return;
    v = StandVan(z);
    if (v & ST_DRAAGT || ST_AANTAL(v) == sZalen[z].ketels)
    {
        gSpecialVar_Result = ST_AANTAL(v) == 0 ? 1 : 2;
        return;
    }
    VarSet(VAR_TEMP_0 + z, v | ST_DRAAGT);
    ZetKetels(z, TRUE);
    gSpecialVar_Result = 0;
}

// Iedereen weer bevroren op zijn oude plek
void Ontdooi_Terug(void)
{
    u32 i, z = ZaalVanSpeler();
    const struct OntZaal *zaal = &sZalen[z];

    if (z == ZALEN)
        return;
    VarSet(VAR_TEMP_0 + z, 0);
    ZetSjablonen(z);
    ZetTegels(z, TRUE);
    for (i = 0; i < zaal->aantal; i++)
        Opnieuw(zaal->wie[i].localId);
    for (i = 0; i < zaal->sleeen; i++)
        Opnieuw(zaal->sleeId[i]);
    TrySpawnObjectEvents(0, 0);
}

// VAR_0x8004 = wie. VAR_RESULT: 0 geen ketel, 1 het kan, 2 je staat voor zijn neus, 3 al ontdooid, 4 de zaal is al gehaald
void Ontdooi_Mag(void)
{
    u32 z = ZaalVanSpeler(), i = gSpecialVar_0x8004;
    const struct OntWie *wie = &sZalen[z].wie[i];

    if (z == ZALEN || IsVrij(z, i))
        gSpecialVar_Result = 3;
    else if (FlagGet(sZalen[z].vlag))
        gSpecialVar_Result = 4;
    else if (!(StandVan(z) & ST_DRAAGT))
        gSpecialVar_Result = 0;
    else if (gSaveBlock1Ptr->pos.x == ZAAL_X0 + wie->x + sDX[wie->richting] && gSaveBlock1Ptr->pos.y == sZalen[z].y0 + wie->y + sDY[wie->richting])
        gSpecialVar_Result = 2;
    else
        gSpecialVar_Result = 1;
}

// VAR_0x8004 = wie. VAR_RESULT: TRUE als deze persoon wil vechten. De loting hangt aan het trainernummer van de speler:
// elke speelstand heeft andere trainers, maar binnen een speelstand blijven het dezelfde.
void Ontdooi_Vecht(void)
{
    u32 z = ZaalVanSpeler(), i, mensen = 0, nog, loting;

    gSpecialVar_Result = FALSE;
    if (z == ZALEN)
        return;
    for (i = 0; i < sZalen[z].aantal; i++)
        if (sZalen[z].wie[i].soort == MENS || sZalen[z].wie[i].soort == TRAINER)
            mensen++;
    nog = sZalen[z].gevechten;
    loting = ((T1_READ_32(gSaveBlock2Ptr->playerTrainerId) ^ ((z + 1) * 0x9E3779B9)) * 0x41C64E6D + 0x6073) >> 12;
    for (i = 0; i < sZalen[z].aantal; i++)
    {
        bool32 vecht;

        if (sZalen[z].wie[i].soort != MENS && sZalen[z].wie[i].soort != TRAINER)
            continue;
        vecht = loting % mensen < nog;
        loting /= mensen;
        mensen--;
        nog -= vecht;
        if (i == gSpecialVar_0x8004)
            gSpecialVar_Result = vecht;
    }
}

#define tFase    data[0]
#define tTijd    data[1]
#define tZaal    data[2]
#define tWie     data[3]
#define tStap    data[4]
#define tX       data[5]
#define tY       data[6]
#define tCamera  data[7]    // object event, of GEEN
#define tDoelX   data[8]
#define tDoelY   data[9]

static void KlaarMetTaak(u8 taskId)
{
    DestroyTask(taskId);
    ScriptContext_Enable();
}

// Het ijs barst, zakt in en is weg. Daarna pas telt hij als ontdooid
static void Task_Smelt(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    const struct OntZaal *zaal = &sZalen[task->tZaal];
    const struct OntWie *wie = &zaal->wie[task->tWie];
    u8 blok = sOnt.blok[task->tZaal][task->tWie];
    u16 v;

    if (task->tTijd % 5 == 0 && task->tTijd < 52)
        Stoom(task->tX, task->tY, task->tTijd / 5);
    switch (task->tTijd++)
    {
    case 0:
        PlaySE(SE_M_BUBBLE3);
        break;
    case 16:
        PlaySE(SE_ICE_CRACK);
        if (blok < MAX_SPRITES)
            StartSpriteAnim(&gSprites[blok], 1);
        break;
    case 34:
        PlaySE(SE_ICE_CRACK);
        if (blok < MAX_SPRITES)
            StartSpriteAnim(&gSprites[blok], 2);
        break;
    case 50:
        PlaySE(SE_ICE_BREAK);
        if (wie->soort == ZWEMMER)
        {
            ZetGroep(zaal->schots.groep, 1, TRUE);
            MaakZwemmer(task->tZaal, wie, wie->x, wie->y);
        }
        else if (blok < MAX_SPRITES)
        {
            StartSpriteAnim(&gSprites[blok], 3);
        }
        break;
    case 66:
        v = StandVan(task->tZaal) & ~ST_DRAAGT;
        v |= task->tWie << (3 * ST_AANTAL(v));
        VarSet(VAR_TEMP_0 + task->tZaal, v + (1 << 12));
        ZetKetels(task->tZaal, TRUE);
        sOnt.bezigZaal = GEEN;
        sOnt.schenkt = FALSE;
        if (wie->soort != ZWEMMER)
        {
            ZetSjabloon(wie->localId, wie->x + ZAAL_X0, wie->y + zaal->y0, wie->gfx);
            Opnieuw(wie->localId);
            TrySpawnObjectEvents(0, 0);
        }
        break;
    case 80:
        KlaarMetTaak(taskId);
        break;
    }
}

// Schenk de ketel leeg over figuur VAR_0x8004; daarna waitstate
void Ontdooi_Smelt(void)
{
    u32 z = ZaalVanSpeler();
    const struct OntWie *wie = &sZalen[z].wie[gSpecialVar_0x8004];
    u8 taskId = CreateTask(Task_Smelt, 81);
    s16 x = wie->x + ZAAL_X0 + MAP_OFFSET, y = wie->y + sZalen[z].y0 + MAP_OFFSET;

    SetSpritePosToOffsetMapCoords(&x, &y, 8, 4);
    gTasks[taskId].tZaal = sOnt.bezigZaal = z;
    gTasks[taskId].tWie = sOnt.bezigWie = gSpecialVar_0x8004;
    gTasks[taskId].tX = x;
    gTasks[taskId].tY = y;
    sOnt.schenkt = TRUE;
}

static bool32 Stap(struct ObjectEvent *obj, u32 richting, s16 *stappen)
{
    if (obj == NULL)            // buiten beeld: het sjabloon staat zo meteen goed
        return TRUE;
    if (ObjectEventIsMovementOverridden(obj) && !ObjectEventClearHeldMovementIfFinished(obj))
        return FALSE;
    if (*stappen == 0)
        return TRUE;
    --*stappen;
    ObjectEventSetHeldMovement(obj, GetWalkFastMovementAction(richting));
    return FALSE;
}

static bool32 CameraNaar(struct Task *task, s32 x, s32 y)
{
    struct ObjectEvent *camera = &gObjectEvents[task->tCamera];
    s32 dx = x + MAP_OFFSET - camera->currentCoords.x;
    s32 dy = y + MAP_OFFSET - camera->currentCoords.y;

    if (ObjectEventIsMovementOverridden(camera) && !ObjectEventClearHeldMovementIfFinished(camera))
        return FALSE;
    if (dx == 0 && dy == 0)
        return TRUE;
    ObjectEventSetHeldMovement(camera, GetWalkFasterMovementAction(dx > 0 ? DIR_EAST : dx < 0 ? DIR_WEST : dy > 0 ? DIR_SOUTH : DIR_NORTH));
    return FALSE;
}

// Alleen kijken als het niet al goed in beeld is
static void Kijk(struct Task *task, s32 x, s32 y, s32 breed)
{
    s32 dx = x - gSaveBlock1Ptr->pos.x, dy = y - gSaveBlock1Ptr->pos.y;

    task->tDoelX = gSaveBlock1Ptr->pos.x + (dx > breed ? dx - breed : dx < -breed ? dx + breed : 0);
    task->tDoelY = gSaveBlock1Ptr->pos.y + (dy > 3 ? dy - 3 : dy < -3 ? dy + 3 : 0);
    if (task->tDoelX == gSaveBlock1Ptr->pos.x && task->tDoelY == gSaveBlock1Ptr->pos.y)
        return;
    SpawnCameraObject();
    task->tCamera = GetObjectEventIdByLocalIdAndMap(LOCALID_CAMERA, gSaveBlock1Ptr->location.mapNum, gSaveBlock1Ptr->location.mapGroup);
}

enum { L_LOOP, L_AANKOMST, L_HEEN, L_KIJK, L_DUW, L_PLONS, L_NAKIJK, L_TERUG, L_EIND };

static void Task_Loop(u8 taskId)
{
    struct Task *task = &gTasks[taskId];
    u32 z = task->tZaal, i = task->tWie;
    const struct OntZaal *zaal = &sZalen[z];
    const struct OntWie *wie = &zaal->wie[i];
    struct Stand s;
    struct Loopje l;
    s32 x, y;

    Speel(z, ST_AANTAL(StandVan(z)) - 1, &s);
    Ontdooi(zaal, &s, i, &l);
    switch (task->tFase)
    {
    case L_LOOP:
        if (wie->soort == ZWEMMER)
        {
            u8 id = sOnt.zwem[z];
            if (task->tStap == 0)
            {
                task->tFase = L_AANKOMST;
                break;
            }
            if (task->tTijd % 16 == 0)
                PlaySE(SE_PUDDLE);
            if (id != MAX_SPRITES)
            {
                gSprites[id].x += sDX[wie->richting] * 2;
                gSprites[id].y += sDY[wie->richting] * 2;
            }
            if (++task->tTijd % 8 == 0)
                task->tStap--;
            break;
        }
        if (Stap(Object(wie->localId), wie->richting, &task->tStap))
            task->tFase = L_AANKOMST;
        break;
    case L_AANKOMST:
        task->tTijd = 10;
        if (l.hendel)
        {
            Kijk(task, zaal->kijkX + ZAAL_X0, zaal->kijkY + zaal->y0, zaal->kijkBreed);
            task->tFase = L_HEEN;
        }
        else if (l.slee != GEEN && l.duw != 0)
        {
            Kijk(task, s.sleeX[l.slee] + ZAAL_X0, s.sleeY[l.slee] + zaal->y0, 6);
            task->tFase = L_HEEN;
        }
        else
        {
            if (l.stappen != 0 || l.slee != GEEN)
                PlaySE(l.slee != GEEN ? SE_M_HEADBUTT : SE_LEDGE);
            task->tFase = L_NAKIJK;
        }
        break;
    case L_HEEN:
        if (task->tCamera != GEEN && !CameraNaar(task, task->tDoelX, task->tDoelY))
            break;
        task->tFase = L_KIJK;
        break;
    case L_KIJK:
        if (--task->tTijd != 0)
            break;
        if (l.hendel)
        {
            PlaySE(SE_SWITCH);
            ZetGroep(zaal->hendelGroep, s.om, TRUE);
            PlaySE(SE_M_STRENGTH);
            task->tTijd = 34;
            task->tFase = L_NAKIJK;
        }
        else
        {
            PlaySE(SE_M_STRENGTH);
            task->tStap = l.duw;
            task->tFase = L_DUW;
        }
        break;
    case L_DUW:
        if (!Stap(Object(zaal->sleeId[l.slee]), wie->richting, &task->tStap))
            break;
        task->tTijd = 24;
        task->tFase = L_NAKIJK;
        if (l.brug)
        {
            struct ObjectEvent *obj = Object(zaal->sleeId[l.slee]);
            PlaySE(SE_M_CRABHAMMER);
            ZetGroep(zaal->brug.groep, 1, TRUE);
            if (obj != NULL)
                MoveObjectEventToMapCoords(obj, MAP_OFFSET, zaal->y0 + MAP_OFFSET);
        }
        else
        {
            PlaySE(SE_M_HEADBUTT);
        }
        break;
    case L_NAKIJK:
        if (--task->tTijd == 0)
            task->tFase = L_TERUG;
        break;
    case L_TERUG:
        if (task->tCamera != GEEN)
        {
            if (CameraNaar(task, gObjectEvents[gPlayerAvatar.objectEventId].currentCoords.x - MAP_OFFSET, gObjectEvents[gPlayerAvatar.objectEventId].currentCoords.y - MAP_OFFSET))
                task->tFase = L_EIND;           // pas in het volgende beeldje weghalen: de veldcamera loopt er één achter
            break;
        }
        // fallthrough
    case L_EIND:
        if (task->tCamera != GEEN)
            RemoveCameraObject();
        ZetSjablonen(z);
        x = s.x[i] + ZAAL_X0;
        y = s.y[i] + zaal->y0;
        if (Object(wie->localId) != NULL)           // wie buiten beeld liep, staat nu ook echt op zijn plek
            if (Object(wie->localId)->currentCoords.x != x + MAP_OFFSET || Object(wie->localId)->currentCoords.y != y + MAP_OFFSET)
                MoveObjectEventToMapCoords(Object(wie->localId), x + MAP_OFFSET, y + MAP_OFFSET);
        TrySpawnObjectEvents(0, 0);
        KlaarMetTaak(taskId);
        break;
    }
}

// De laatst ontdooide figuur doet wat hij van plan was; daarna waitstate
void Ontdooi_Loop(void)
{
    u32 z = ZaalVanSpeler();
    u16 v = StandVan(z);
    u8 taskId = CreateTask(Task_Loop, 81);
    struct Stand s;
    struct Loopje l;

    gTasks[taskId].tZaal = z;
    gTasks[taskId].tWie = ST_WIE(v, ST_AANTAL(v) - 1);
    gTasks[taskId].tCamera = GEEN;
    Speel(z, ST_AANTAL(v) - 1, &s);
    Ontdooi(&sZalen[z], &s, gTasks[taskId].tWie, &l);
    gTasks[taskId].tStap = l.stappen;
}
