// Gevechtsintro van BLEB FLORP, B_TRANSITION_BLEB_FLORP. Ingevoegd in src/battle_transition.c.
// Idee van Jordi: de cirkels van het patroon komen op de maat in beeld in de kleur van de florp, en bij de kreet (BLEH) staat zijn
// hoofd er. SLUNK, FLOYL en OOUMP: de cirkels gaan spiralen zodra ze er allemaal zijn. KLUNP: alle vormen komen twee keer langs en
// de laatste, zijn eigen piramide, blijft hangen. Schetsen en feedback: docs/concept/intros/bleb_florp/.
// Alles staat per beeld in tabellen (tools/grounded/bleb_intro.py); hier wordt alleen getekend.
//
// Tekenen: per beeldlijn staan de randen van de ringen als losse bits klaar, een XOR van links naar rechts vult ze (binnen een rand
// wisselt de kleur). Bij elke volgende ring telt alleen wat buiten de kleinere ringen uitsteekt.

#define BF_MAX_RINGEN 18
#define BF_PUNTEN     48
#define BF_LATENCY    2       // het geluid klinkt twee beelden na de start van een noot
#define BF_TILES      BG_CHAR_ADDR(2)
#define BF_KAART      1       // vlag: buiten de ringen is de kaart nog te zien
#define BF_FLITS      2       // vlag: kleuren omgekeerd
#define BF_GENEST     4       // vlag: geen ring steekt buiten de volgende uit, de randen mogen meteen in de bits

struct BlebBeeld
{
    u8 aantal, binnen, vlaggen, kromme;
    s16 hoek, twist, uitslag, y;
    u16 straal[BF_MAX_RINGEN];
};

struct BlebFlorp
{
    const u32 *hoofd;
    u16 hoofdkleur, neuskleur;
    u8 midden[2];             // tweemaal het midden van het hoofd
};

static const u16 sBleb_Ringen[] = INCBIN_U16("graphics/battle_transitions/bleb_ringen.bin");
static const u16 sBleb_Vormen[] = INCBIN_U16("graphics/battle_transitions/bleb_vormen.bin");
static const u16 sBleb_Krommen[] = INCBIN_U16("graphics/battle_transitions/bleb_krommen.bin");
static const u8 sBleb_Punten[] = INCBIN_U8("graphics/battle_transitions/bleb_punten.bin");   // hoeveel punten elke kromme echt heeft
static const u16 sBleb_Sinus[] = INCBIN_U16("graphics/battle_transitions/bleb_sinus.bin");
static const u32 sBleb_Deel[] = INCBIN_U32("graphics/battle_transitions/bleb_deel.bin");
static const u32 sBleb_Hoofd_Slunk[] = INCBIN_U32("graphics/battle_transitions/bleb_hoofd_slunk.bin");
static const u32 sBleb_Hoofd_Floyl[] = INCBIN_U32("graphics/battle_transitions/bleb_hoofd_floyl.bin");
static const u32 sBleb_Hoofd_Ooump[] = INCBIN_U32("graphics/battle_transitions/bleb_hoofd_ooump.bin");
static const u32 sBleb_Hoofd_Klunp[] = INCBIN_U32("graphics/battle_transitions/bleb_hoofd_klunp.bin");
static const u16 sBleb_HoofdPal[] = INCBIN_U16("graphics/battle_transitions/bleb_hoofd_pal.bin");

enum { BF_SLUNK, BF_FLOYL, BF_OOUMP, BF_KLUNP };

#include "bleb_intro_tijden.h"

struct BlebIntro
{
    u32 bits[DISPLAY_HEIGHT][8];
    u16 venster[2][DISPLAY_HEIGHT + 1];
    u16 schaal;
    u8 florp;
    vbool8 klaar;             // een nieuw beeld ligt klaar voor de VBlank
    bool8 vol, hoofd, geladen;
};

static EWRAM_DATA struct BlebIntro *sBleb = NULL;
static IWRAM_DATA u32 sBleb_Lut[256];   // acht pixels van 1 bit naar 4 bits

#define BLEB_VUL(dest, waarde, aantal) do { u32 *vul_ = (u32 *)(dest); s32 n_; for (n_ = (aantal); n_ > 0; n_--) *vul_++ = (waarde); } while (0)
#define BLEB_ARM __attribute__((noinline, section(".iwram.code"), target("arm"), long_call, optimize("O2")))

static BLEB_ARM void Bleb_Draw(const struct BlebBeeld *b, const s16 *kromme, s32 punten, u32 *dest, u16 *venster)
{
    u32 bits[DISPLAY_HEIGHT * 8];   // op de stack, dus in het snelle geheugen (IWRAM: ruim 11 KB vrij)
    u8 cl[DISPLAY_HEIGHT] ALIGNED(4), cr[DISPLAY_HEIGHT] ALIGNED(4), l[DISPLAY_HEIGHT] ALIGNED(4), r[DISPLAY_HEIGHT] ALIGNED(4);
    s32 i, j, y;
    u32 *rij;
    bool32 genest = (b->vlaggen & BF_GENEST) != 0;

    BLEB_VUL(bits, 0, DISPLAY_HEIGHT * 8);
    BLEB_VUL(cl, 0xFFFFFFFF, DISPLAY_HEIGHT / 4);
    BLEB_VUL(cr, 0, DISPLAY_HEIGHT / 4);

    for (j = 0; j < b->aantal; j++)
    {
        s32 hoek = (b->hoek + (((j + 1) * b->twist) >> 4)) & 2047;
        s32 s = (s16)sBleb_Sinus[hoek], c = (s16)sBleb_Sinus[hoek + 512], straal = b->straal[j];
        s32 cx = 1912 + ((b->uitslag * c) >> 14), cy = 1272 + b->y + ((b->uitslag * s) >> 14);

        if (!genest)
        {
            BLEB_VUL(l, 0xFFFFFFFF, DISPLAY_HEIGHT / 4);
            BLEB_VUL(r, 0, DISPLAY_HEIGHT / 4);
        }

        if (kromme == NULL)      // op halve pixels: dan is een cirkel links/rechts en boven/onder gelijk
            cx = (cx + 4) & ~7, cy = (cy + 4) & ~7;

        if (kromme == NULL && genest)   // een kwart uitrekenen, vier keer zetten
        {
            s32 dy = cy & 15, d = (straal & ~15) + (cx & 15);
            for (; dy < straal; dy += 16)
            {
                s32 h = straal * straal - dy * dy, x, x2, onder = (cy + dy) >> 4, boven = (cy - dy) >> 4;
                u32 m, m2;
                while (d >= 0 && d * d > h)
                    d -= 16;
                if (d < 0)
                    break;
                if (onder >= DISPLAY_HEIGHT && boven < 0)
                    break;
                x = (cx - d) >> 4;
                x2 = ((cx + d) >> 4) + 1;
                x = x < 0 ? 0 : x;
                x2 = x2 > DISPLAY_WIDTH ? DISPLAY_WIDTH : x2;
                m = 1u << (x & 31), m2 = 1u << (x2 & 31);
                x >>= 5, x2 >>= 5;
                if (onder < DISPLAY_HEIGHT)
                {
                    rij = &bits[onder * 8];
                    rij[x] ^= m;
                    rij[x2] ^= m2;
                }
                if (boven >= 0 && boven != onder)
                {
                    rij = &bits[boven * 8];
                    rij[x] ^= m;
                    rij[x2] ^= m2;
                }
            }
            continue;
        }

        if (kromme == NULL)      // de rand loopt van lijn tot lijn mee
        {
            s32 links = (cx & 15) - 16, rechts = (-cx & 15) - 16;
            for (y = 0; y < DISPLAY_HEIGHT; y++)
            {
                s32 dy = y * 16 - cy, h = straal * straal - dy * dy, x, x2;
                if (h <= 0)
                    continue;
                while ((links + 16) * (links + 16) <= h)
                    links += 16;
                while (links > 0 && links * links > h)
                    links -= 16;
                while ((rechts + 16) * (rechts + 16) <= h)
                    rechts += 16;
                while (rechts > 0 && rechts * rechts > h)
                    rechts -= 16;
                x = (cx - links) >> 4;
                x = x < 0 ? 0 : x > DISPLAY_WIDTH ? DISPLAY_WIDTH : x;
                x2 = ((cx + rechts) >> 4) + 1;
                x2 = x2 < 0 ? 0 : x2 > DISPLAY_WIDTH ? DISPLAY_WIDTH : x2;
                l[y] = x, r[y] = x2;
            }
        }
        else                     // bolle veelhoek: naar beneden lopende zijden liggen rechts
        {
            s32 rc = (straal * c) >> 8, rs = (straal * s) >> 8;
            const s16 *p = &kromme[(punten - 1) * 2];
            s32 x0 = cx + ((p[0] * rc - p[1] * rs) >> 16), y0 = cy + ((p[0] * rs + p[1] * rc) >> 16);
            for (i = 0, p = kromme; i < punten; i++, p += 2)
            {
                s32 x1 = cx + ((p[0] * rc - p[1] * rs) >> 16), y1 = cy + ((p[0] * rs + p[1] * rc) >> 16);
                s32 ax = x0, ay = y0, bx = x1, by = y1, van, tot;
                u8 *kant = r;
                x0 = x1, y0 = y1;
                if (by < ay)
                {
                    s32 h = ax;
                    ax = bx, bx = h;
                    h = ay, ay = by, by = h;
                    kant = l;
                }
                van = (ay + 15) >> 4;
                tot = (by + 15) >> 4;
                if (van < 0)
                    van = 0;
                if (tot > DISPLAY_HEIGHT)
                    tot = DISPLAY_HEIGHT;
                if (van < tot)
                {
                    s32 dx = bx - ax, dy = by - ay, stap, x;
                    while (dy >= 1024)
                        dy >>= 1, dx >>= 1;
                    stap = dx * (s32)sBleb_Deel[dy];
                    x = (ax << 12) + (((van * 16 - ay) * (stap >> 2)) >> 2) + 0xFFFF;
                    if (genest)
                    {
                        for (rij = &bits[van * 8]; van < tot; van++, x += stap, rij += 8)
                        {
                            s32 px = x >> 16;
                            px = px < 0 ? 0 : px > DISPLAY_WIDTH ? DISPLAY_WIDTH : px;
                            rij[px >> 5] ^= 1u << (px & 31);
                        }
                        continue;
                    }
                    for (y = van; y < tot; y++, x += stap)
                    {
                        s32 px = x >> 16;
                        kant[y] = px < 0 ? 0 : px > DISPLAY_WIDTH ? DISPLAY_WIDTH : px;
                    }
                }
            }
        }

        if (genest)
            continue;
        for (y = 0, rij = bits; y < DISPLAY_HEIGHT; y++, rij += 8)
        {
            u32 a = l[y], e = r[y];
            if (cl[y] < a)
                a = cl[y];
            if (cr[y] > e)
                e = cr[y];
            cl[y] = a, cr[y] = e;
            if (a < e)
            {
                rij[a >> 5] ^= 1u << (a & 31);
                rij[e >> 5] ^= 1u << (e & 31);
            }
        }
    }

    for (y = 0, rij = bits; y < DISPLAY_HEIGHT; y++)
    {
        u32 vorige = ((b->binnen + b->aantal) & 1) ? 0xFFFFFFFF : 0;
        for (i = 0; i < 8; i++)
        {
            u32 w = *rij++;
            w ^= w << 1;
            w ^= w << 2;
            w ^= w << 4;
            w ^= w << 8;
            w ^= w << 16;
            w ^= vorige;
            vorige = (s32)w >> 31;
            *dest++ = w;
        }
        venster[y] = cl[y] < cr[y] ? (cl[y] << 8) | cr[y] : 0;
    }
}

// in de VBlank: 160 lijnen van 30 tegels, van boven naar beneden, dus altijd voor de beeldstraal uit
static BLEB_ARM void Bleb_Copy(const u32 *bits, const u32 *lut, u32 *tiles)
{
    s32 x, y;

    for (y = 0; y < DISPLAY_HEIGHT; y++, bits += 8)
    {
        u32 *dest = tiles + (y >> 3) * 30 * 8 + (y & 7), w;
        for (x = 0; x < 7; x++, dest += 32)
        {
            w = bits[x];
            dest[0] = lut[w & 0xFF];
            dest[8] = lut[(w >> 8) & 0xFF];
            dest[16] = lut[(w >> 16) & 0xFF];
            dest[24] = lut[w >> 24];
        }
        w = bits[7];
        dest[0] = lut[w & 0xFF];
        dest[8] = lut[(w >> 8) & 0xFF];
    }
}

static void VBlankCB_Bleb(void)
{
    struct BlebIntro *bf = sBleb;

    DmaStop(0);
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
    if (bf == NULL)
        return;

    if (bf->hoofd)
    {
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_1 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG2_ON);
        REG_BG2PA = REG_BG2PD = bf->schaal;
        REG_BG2PB = REG_BG2PC = 0;
        REG_BG2X = sBleb_Florps[bf->florp].midden[0] * 128 - DISPLAY_WIDTH / 2 * bf->schaal;
        REG_BG2Y = sBleb_Florps[bf->florp].midden[1] * 128 - DISPLAY_HEIGHT / 2 * bf->schaal;
        return;
    }
    if (bf->klaar && bf->vol)
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_1 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG0_ON);
    if (!bf->vol || !bf->klaar)
    {
        if (bf->klaar)
            CpuCopy16(bf->venster[0], bf->venster[1], sizeof(bf->venster[0]));
        REG_WIN0H = bf->venster[1][0];
        DmaSet(0, &bf->venster[1][1], &REG_WIN0H, ((DMA_ENABLE | DMA_START_HBLANK | DMA_REPEAT | DMA_SRC_INC | DMA_DEST_FIXED | DMA_16BIT) << 16) | 1);
    }
    if (bf->klaar)
    {
        Bleb_Copy(bf->bits[0], sBleb_Lut, (u32 *)BF_TILES);
        bf->klaar = FALSE;
    }
}

static void Bleb_Teken(const struct BlebBeeld *b)
{
    const struct BlebFlorp *florp = &sBleb_Florps[sBleb->florp];
    bool32 flits = (b->vlaggen & BF_FLITS) != 0;

    Bleb_Draw(b, b->kromme ? (const s16 *)&sBleb_Krommen[(b->kromme - 1) * BF_PUNTEN * 2] : NULL, b->kromme ? sBleb_Punten[b->kromme - 1] : 0, sBleb->bits[0], sBleb->venster[0]);
    gPaletteFade.bufferTransferDisabled = TRUE;
    gPlttBufferFaded[BG_PLTT_ID(15) + 1] = flits ? florp->neuskleur : florp->hoofdkleur;
    gPlttBufferFaded[BG_PLTT_ID(15) + 2] = flits ? florp->hoofdkleur : florp->neuskleur;
    gPaletteFade.bufferTransferDisabled = FALSE;
    if (!(b->vlaggen & BF_KAART))
        sBleb->vol = TRUE;
    sBleb->klaar = TRUE;
}

// het hoofd klaarzetten terwijl de ringen het hele beeld vullen
static void Bleb_LaadHoofd(void)
{
    u32 i, j;
    u16 map[16 * 8];

    for (i = 0; i < 8; i++)
        for (j = 0; j < 16; j += 2)
            map[i * 8 + j / 2] = j < 8 ? (1 + i * 8 + j) | (2 + i * 8 + j) << 8 : 0;
    CpuCopy16(sBleb_Florps[sBleb->florp].hoofd, (void *)BG_CHAR_ADDR(0), 65 * 64);
    CpuFill16(0, (void *)BG_SCREEN_ADDR(4), 256);
    CpuCopy16(map, (void *)BG_SCREEN_ADDR(4), 8 * 16);
    SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(4) | BGCNT_256COLOR | BGCNT_AFF128x128);
    CpuCopy16(&sBleb_HoofdPal[sBleb->florp * 16], gPlttBufferFaded, PLTT_SIZE_4BPP);
    sBleb->geladen = TRUE;
}

// springt op de kreet naar voren, veert terug en komt op elke snareslag dichterbij
static void Bleb_Hoofd(s32 t)
{
    static const u8 sVeer[] = {128, 92, 65, 47, 33, 24, 17, 12, 9, 6, 4, 3, 2, 2, 1};
    s32 zoom = 512;
    u32 i;

    if (t - BF_BLEH < (s32)ARRAY_COUNT(sVeer))
        zoom += sVeer[t - BF_BLEH];
    for (i = 0; i < ARRAY_COUNT(sBleb_Snares); i++)
        if (t >= sBleb_Snares[i])
            zoom += 115;
    sBleb->schaal = 65536 / zoom;
    sBleb->hoofd = TRUE;
}

static u32 Bleb_WelkeFlorp(void)
{
    switch (GetTrainerPicFromId(TRAINER_BATTLE_PARAM.opponentA))
    {
    case TRAINER_PIC_KLUNP:
        return BF_KLUNP;
    case TRAINER_PIC_FLOYL:
        return BF_FLOYL;
    case TRAINER_PIC_OOUMP:
        return BF_OOUMP;
    default:
        return BF_SLUNK;
    }
}

static void Task_BlebFlorp(u8 taskId)
{
    s32 t = max((s32)Tapu_Elapsed() - BF_LATENCY, 0);
    u32 i, j;

    switch (gTasks[taskId].tState)
    {
    case 0:
        InitTransitionData();
        ScanlineEffect_Clear();
        sBleb = AllocZeroed(sizeof(*sBleb));
        if (sBleb == NULL)
        {
            FadeScreenBlack();
            DestroyTask(taskId);
            return;
        }
        sBleb->florp = Bleb_WelkeFlorp();
        for (i = 0; i < 256; i++)
        {
            u32 lut = 0;
            for (j = 0; j < 8; j++)
                lut |= (((i >> j) & 1) + 1) << (j * 4);
            sBleb_Lut[i] = lut;
        }
        SetGpuReg(REG_OFFSET_WIN0H, 0);
        SetGpuReg(REG_OFFSET_WIN0V, DISPLAY_HEIGHT);
        SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG0);
        SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG1 | WINOUT_WIN01_BG2 | WINOUT_WIN01_BG3 | WINOUT_WIN01_OBJ);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON | DISPCNT_BG0_ON);
        SetVBlankCallback(VBlankCB_Bleb);
        gTasks[taskId].tState++;
        return;
    case 1:   // de vensters staan nu goed: BG0 is nergens te zien
        for (i = 0; i < 20; i++)
            for (j = 0; j < 30; j++)
                ((u16 *)BG_SCREEN_ADDR(31))[i * 32 + j] = (i * 30 + j) | 0xF000;
        SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(2) | BGCNT_SCREENBASE(31) | BGCNT_16COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG0HOFS, 0);
        SetGpuReg(REG_OFFSET_BG0VOFS, 0);
        gTasks[taskId].tState++;
        break;
    case 2:
        if (t >= BF_EIND)
        {
            gTasks[taskId].tState++;
        }
        else if (t >= BF_BLEH)
        {
            Bleb_Hoofd(t);
        }
        else if (!sBleb->klaar)
        {
            if (sBleb->vol && !sBleb->geladen)
                Bleb_LaadHoofd();
            if (sBleb->florp == BF_KLUNP)
                Bleb_Teken((const struct BlebBeeld *)sBleb_Vormen + min(t, (s32)(sizeof(sBleb_Vormen) / sizeof(struct BlebBeeld)) - 1));
            else
                Bleb_Teken((const struct BlebBeeld *)sBleb_Ringen + min(t, (s32)(sizeof(sBleb_Ringen) / sizeof(struct BlebBeeld)) - 1));
        }
        break;
    default:
        DmaStop(0);
        SetVBlankCallback(VBlankCB_BattleTransition);
        CpuFill16(RGB_BLACK, gPlttBufferFaded, PLTT_SIZE);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP);
        SetGpuReg(REG_OFFSET_WIN0H, 0);
        SetGpuReg(REG_OFFSET_WIN0V, 0);
        ResetSpriteData();   // ObjectEvent blijft staan, na het gevecht is iedereen er weer
        FREE_AND_SET_NULL(sBleb);
        FadeScreenBlack();
        DestroyTask(taskId);
        return;
    }
}
