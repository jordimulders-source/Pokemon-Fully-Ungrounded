#include "global.h"
#include "bg.h"
#include "decompress.h"
#include "event_data.h"
#include "gpu_regs.h"
#include "jukebox.h"
#include "m4a.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "menu_helpers.h"
#include "overworld.h"
#include "palette.h"
#include "random.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "text_window.h"
#include "trainer_pokemon_sprites.h"
#include "window.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// Fully Ungrounded: DJ Rotoms jukebox, een eigen scherm vanuit het startmenu.
// DJ Rotom danst op de maat van het nummer (de klok van de muziekspeler), achter hem een
// equalizer die de echte geluidskanalen leest. Liedlijst en graphics: tools/grounded/jukebox.py.

struct JukeboxSong
{
    u16 song;
    u16 flag; // 0 = altijd te kiezen, anders pas als deze flag aan staat (vrij te spelen nummers)
    const u8 *name;
};

struct JukeboxCategory
{
    const u8 *name;
    const struct JukeboxSong *songs;
    u8 count;
};

#include "data/jukebox_songs.h"

#define TAG_NOTE       0x5400
#define ROWS           7
#define ROW_HEIGHT     16
#define LIST_WIDTH     128
#define NUM_BARS       14
#define BAR_STEPS      16
#define CLOCKS_PER_BEAT 24 // mid2agb: 24 tikken per kwartnoot
#define FLOOR_COLOR    8   // BG-palet 0, kleuren 8-11: de dansvloer

enum { WIN_HEADER, WIN_LIST, WIN_BARS, WIN_FOOTER };
enum { C_NONE, C_WHITE, C_SHADOW, C_NAVY, C_ORANGE, C_MINT, C_DIM, C_BAR_LOW, C_BAR_MID, C_BAR_TOP };

struct Jukebox
{
    u16 playing;      // MUS_NONE = stil
    u8 changed;       // de speler heeft iets anders opgezet (of gestopt)
    u8 category;
    u8 cursor;
    u8 scroll;
    u8 spriteId;
    u8 notesOut;
    u32 beat;
    u8 bars[NUM_BARS];
    u8 bgTilemap[BG_SCREEN_SIZE];
};

static EWRAM_DATA struct Jukebox *sJukebox = NULL;
EWRAM_DATA u16 gJukeboxSong = 0;

static void Task_JukeboxMain(u8 taskId);

static const u32 sBgTiles[] = INCGFX_U32("graphics/jukebox/bg.png", ".4bpp.smol");
static const u32 sBgTilemap[] = INCGFX_U32("graphics/jukebox/bg.bin", ".smolTM");
static const u16 sBgPal[] = INCGFX_U16("graphics/jukebox/bg.png", ".gbapal");
static const u32 sNoteGfx[] = INCGFX_U32("graphics/jukebox/note.png", ".4bpp");
static const u16 sNotePal[] = INCGFX_U16("graphics/jukebox/note.png", ".gbapal");

static const u16 sTextPal[16] =
{
    [C_WHITE] = RGB(31, 31, 31), [C_SHADOW] = RGB(2, 2, 5), [C_NAVY] = RGB(4, 4, 8), [C_ORANGE] = RGB(24, 11, 4),
    [C_MINT] = RGB(15, 29, 22), [C_DIM] = RGB(14, 15, 20),
    [C_BAR_LOW] = RGB(7, 17, 15), [C_BAR_MID] = RGB(9, 13, 22), [C_BAR_TOP] = RGB(20, 9, 13),
};

static const struct BgTemplate sBgTemplates[] =
{
    {.bg = 0, .charBaseIndex = 0, .mapBaseIndex = 30, .priority = 2},
    {.bg = 1, .charBaseIndex = 2, .mapBaseIndex = 31, .priority = 3},
};

static const struct WindowTemplate sWindowTemplates[] =
{
    [WIN_HEADER] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 0, .width = 30, .height = 2, .paletteNum = 15, .baseBlock = 1},
    [WIN_LIST] = {.bg = 0, .tilemapLeft = 14, .tilemapTop = 2, .width = 16, .height = 15, .paletteNum = 15, .baseBlock = 61},
    [WIN_BARS] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 3, .width = 14, .height = 8, .paletteNum = 15, .baseBlock = 301},
    [WIN_FOOTER] = {.bg = 0, .tilemapLeft = 0, .tilemapTop = 17, .width = 30, .height = 3, .paletteNum = 15, .baseBlock = 413},
    DUMMY_WIN_TEMPLATE,
};

static const u8 sColorWhite[3] = {C_NONE, C_WHITE, C_SHADOW};
static const u8 sColorMint[3] = {C_NONE, C_MINT, C_SHADOW};
static const u8 sColorDim[3] = {C_NONE, C_DIM, C_SHADOW};
static const u8 sText_Title[] = _("DJ Rotom’s Jukebox");
static const u8 sText_Playing[] = _("Playing:");
static const u8 sText_Silence[] = _("Nothing");
static const u8 sText_Locked[] = _("???");
static const u8 sText_ButtonsPlay[] = _("{A_BUTTON}Play {B_BUTTON}Back");
static const u8 sText_ButtonsStop[] = _("{A_BUTTON}Stop {B_BUTTON}Back");
static const u8 sText_Left[] = _("{LEFT_ARROW}");
static const u8 sText_Right[] = _("{RIGHT_ARROW}");

// hoogte van de sprong per tik binnen een tel
static const u8 sHop[CLOCKS_PER_BEAT] = {0, 2, 3, 4, 5, 5, 5, 4, 3, 2, 1, 0};

static const union AnimCmd sAnim_Frame0[] = {ANIMCMD_FRAME(0, 1), ANIMCMD_END};
static const union AnimCmd sAnim_Frame1[] = {ANIMCMD_FRAME(1, 1), ANIMCMD_END};
static const union AnimCmd *const sAnims_Dj[] = {sAnim_Frame0, sAnim_Frame1};

static const struct OamData sNoteOam =
{
    .shape = SPRITE_SHAPE(16x16),
    .size = SPRITE_SIZE(16x16),
    .priority = 1,
};
static const union AnimCmd sAnim_Note1[] = {ANIMCMD_FRAME(4, 1), ANIMCMD_END};
static const union AnimCmd *const sAnims_Note[] = {sAnim_Frame0, sAnim_Note1};
static void SpriteCB_Note(struct Sprite *sprite);
static const struct SpriteSheet sNoteSheet = {sNoteGfx, 2 * 16 * 16 / 2, TAG_NOTE};
static const struct SpritePalette sNotePalette = {sNotePal, TAG_NOTE};
static const struct SpriteTemplate sNoteTemplate =
{
    .tileTag = TAG_NOTE,
    .paletteTag = TAG_NOTE,
    .oam = &sNoteOam,
    .anims = sAnims_Note,
    .callback = SpriteCB_Note,
};

// ---------- doorspelen tijdens het rondlopen (aangeroepen vanuit overworld.c, bike.c, field_effect.c) ----------
u16 Jukebox_OverrideMusic(u16 mapMusic)
{
    return gJukeboxSong != 0 ? gJukeboxSong : mapMusic;
}

// Sommige nummers (zoals de overwinningsmuziek of het titelscherm) kunnen aflopen: dan opnieuw beginnen
void Jukebox_RestartIfEnded(void)
{
    if (gJukeboxSong != 0 && GetCurrentMapMusic() == gJukeboxSong && IsBGMStopped()
     && IsNotWaitingForBGMStop() && IsFanfareTaskInactive())
        PlayNewMapMusic(gJukeboxSong);
}

static bool32 IsUnlocked(const struct JukeboxSong *song)
{
    return song->flag == 0 || FlagGet(song->flag);
}

static const struct JukeboxSong *GetSong(u32 index)
{
    return &sCategories[sJukebox->category].songs[index];
}

static const struct JukeboxSong *FindSong(u32 songNum, u8 *category, u8 *index)
{
    for (u32 c = 0; c < ARRAY_COUNT(sCategories); c++)
    {
        for (u32 i = 0; i < sCategories[c].count; i++)
        {
            if (sCategories[c].songs[i].song == songNum)
            {
                *category = c;
                *index = i;
                return &sCategories[c].songs[i];
            }
        }
    }
    return NULL;
}

static bool32 IsMusicRunning(void)
{
    return sJukebox->playing != MUS_NONE && !IsBGMPausedOrStopped();
}

static void Print(u32 window, u32 x, u32 y, const u8 *color, const u8 *text)
{
    AddTextPrinterParameterized3(window, FONT_NORMAL, x, y, color, TEXT_SKIP_DRAW, text);
}

static void DrawHeader(void)
{
    const u8 *name = sCategories[sJukebox->category].name;
    u32 mid = 112 + LIST_WIDTH / 2;

    FillWindowPixelBuffer(WIN_HEADER, PIXEL_FILL(C_NONE));
    Print(WIN_HEADER, 6, 0, sColorWhite, sText_Title);
    Print(WIN_HEADER, mid - GetStringWidth(FONT_NORMAL, name, 0) / 2, 0, sColorMint, name);
    Print(WIN_HEADER, 120, 0, sColorWhite, sText_Left);
    Print(WIN_HEADER, 226, 0, sColorWhite, sText_Right);
    CopyWindowToVram(WIN_HEADER, COPYWIN_GFX);
}

static void DrawList(void)
{
    u32 count = sCategories[sJukebox->category].count;

    FillWindowPixelBuffer(WIN_LIST, PIXEL_FILL(C_NONE));
    for (u32 row = 0; row < ROWS && sJukebox->scroll + row < count; row++)
    {
        u32 index = sJukebox->scroll + row;
        u32 y = 4 + row * ROW_HEIGHT;
        const struct JukeboxSong *song = GetSong(index);
        const u8 *color = sColorWhite;

        if (index == sJukebox->cursor)
            FillWindowPixelRect(WIN_LIST, PIXEL_FILL(C_ORANGE), 4, y, LIST_WIDTH - 14, ROW_HEIGHT - 1);
        if (!IsUnlocked(song))
            color = sColorDim;
        else if (song->song == sJukebox->playing && index != sJukebox->cursor) // mint op oranje leest slecht
            color = sColorMint;
        Print(WIN_LIST, 10, y, color, IsUnlocked(song) ? song->name : sText_Locked);
    }
    if (count > ROWS) // schuifbalkje
    {
        u32 track = ROWS * ROW_HEIGHT;
        u32 height = track * ROWS / count;

        FillWindowPixelRect(WIN_LIST, PIXEL_FILL(C_SHADOW), LIST_WIDTH - 6, 4, 3, track);
        FillWindowPixelRect(WIN_LIST, PIXEL_FILL(C_DIM), LIST_WIDTH - 6, 4 + (track - height) * sJukebox->scroll / (count - ROWS), 3, height);
    }
    CopyWindowToVram(WIN_LIST, COPYWIN_GFX);
}

static void DrawFooter(void)
{
    u8 category, index;
    const struct JukeboxSong *song = NULL;
    const u8 *buttons = GetSong(sJukebox->cursor)->song == sJukebox->playing ? sText_ButtonsStop : sText_ButtonsPlay;

    if (sJukebox->playing != MUS_NONE)
        song = FindSong(sJukebox->playing, &category, &index);

    FillWindowPixelBuffer(WIN_FOOTER, PIXEL_FILL(C_NONE));
    Print(WIN_FOOTER, 6, 5, sColorDim, sText_Playing);
    Print(WIN_FOOTER, 52, 5, sColorMint, song != NULL ? song->name : sText_Silence);
    Print(WIN_FOOTER, 234 - GetStringWidth(FONT_NORMAL, buttons, 0), 5, sColorWhite, buttons);
    CopyWindowToVram(WIN_FOOTER, COPYWIN_GFX);
}

static void MoveCursorTo(u32 index)
{
    u32 count = sCategories[sJukebox->category].count;

    sJukebox->cursor = index;
    if (count <= ROWS || index < ROWS / 2)
        sJukebox->scroll = 0;
    else
        sJukebox->scroll = min(index - ROWS / 2, count - ROWS);
}

// ---------- equalizer ----------
static void AddLevel(u8 *levels, u32 key, u32 volume)
{
    s32 bar = ((s32)key - 34) * NUM_BARS / 56;
    u32 level = min(BAR_STEPS, volume * BAR_STEPS / 96);

    bar = max(0, min(NUM_BARS - 1, bar));
    levels[bar] = max(levels[bar], level);
    if (bar > 0)
        levels[bar - 1] = max(levels[bar - 1], level / 2);
    if (bar < NUM_BARS - 1)
        levels[bar + 1] = max(levels[bar + 1], level / 2);
}

static void UpdateBars(void)
{
    struct SoundInfo *info = SOUND_INFO_PTR;
    u8 levels[NUM_BARS] = {0};
    bool32 changed = FALSE;

    if (IsMusicRunning())
    {
        for (u32 i = 0; i < MAX_DIRECTSOUND_CHANNELS; i++)
        {
            struct SoundChannel *chan = &info->chans[i];
            if (chan->statusFlags & SOUND_CHANNEL_SF_ON)
                AddLevel(levels, chan->key, (chan->leftVolume + chan->rightVolume) * chan->envelopeVolume >> 8);
        }
        for (u32 i = 0; i < 3; i++) // de twee blokgolven en de wave; ruis heeft geen toonhoogte
        {
            if (gCgbChans[i].statusFlags & SOUND_CHANNEL_SF_ON)
                AddLevel(levels, gCgbChans[i].midiKey, gCgbChans[i].envelopeVolume * 5);
        }
    }

    for (u32 i = 0; i < NUM_BARS; i++)
    {
        u32 old = sJukebox->bars[i];
        u32 new = levels[i] >= old ? levels[i] : old - 1; // springt omhoog, zakt langzaam

        if (new == old)
            continue;
        for (u32 step = min(old, new); step < max(old, new); step++)
        {
            u32 color = new < old ? C_NONE : step < 7 ? C_BAR_LOW : step < 12 ? C_BAR_MID : C_BAR_TOP;
            FillWindowPixelRect(WIN_BARS, PIXEL_FILL(color), i * 8 + 1, 61 - step * 4, 6, 3);
        }
        sJukebox->bars[i] = new;
        changed = TRUE;
    }
    if (changed)
        CopyWindowToVram(WIN_BARS, COPYWIN_GFX);
}

// ---------- DJ Rotom en de zaal ----------
#define sTimer data[0]
#define sDir   data[1]

static void SpriteCB_Note(struct Sprite *sprite)
{
    sprite->sTimer++;
    sprite->y2 = -sprite->sTimer * 3 / 4;
    sprite->x2 = sprite->sDir * (sprite->sTimer / 4 + ((sprite->sTimer / 8) & 1) * 2);
    if (sprite->sTimer > 40)
        sprite->invisible = sprite->sTimer & 2;
    if (sprite->sTimer > 56)
    {
        sJukebox->notesOut--;
        DestroySprite(sprite);
    }
}

static void SpawnNote(u32 beat)
{
    u32 right = (beat / 2) & 1;
    u32 spriteId;

    if (sJukebox->notesOut >= 4)
        return;
    spriteId = CreateSprite(&sNoteTemplate, right ? 90 : 20, right ? 58 : 72, 0);
    if (spriteId == MAX_SPRITES)
        return;
    gSprites[spriteId].sDir = right ? 1 : -1;
    StartSpriteAnim(&gSprites[spriteId], Random() & 1);
    sJukebox->notesOut++;
}

static void RotateFloorColors(u32 beat)
{
    for (u32 i = 0; i < 4; i++)
    {
        u16 color = sBgPal[FLOOR_COLOR + ((i + beat) & 3)];
        gPlttBufferUnfaded[BG_PLTT_ID(0) + FLOOR_COLOR + i] = color;
        gPlttBufferFaded[BG_PLTT_ID(0) + FLOOR_COLOR + i] = color;
    }
}

static void Dance(void)
{
    struct Sprite *dj = &gSprites[sJukebox->spriteId];
    u32 clock = gMPlayInfo_BGM.clock;
    u32 beat = clock / CLOCKS_PER_BEAT;
    u32 pos = clock % CLOCKS_PER_BEAT;

    if (!IsMusicRunning())
    {
        dj->x2 = dj->y2 = 0;
        StartSpriteAnim(dj, 0);
        return;
    }
    dj->y2 = -sHop[pos];
    dj->x2 = (beat & 1) ? 1 : -1;
    StartSpriteAnim(dj, pos < CLOCKS_PER_BEAT / 2);
    if (beat != sJukebox->beat)
    {
        sJukebox->beat = beat;
        if (!gPaletteFade.active)
            RotateFloorColors(beat);
        if (beat % 2 == 0)
            SpawnNote(beat);
    }
}

// ---------- scherm ----------
static void JukeboxVBlankCB(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static void CB2_JukeboxMain(void)
{
    RunTasks();
    if (sJukebox == NULL)
        return;
    Jukebox_RestartIfEnded();
    Dance();
    UpdateBars();
    AnimateSprites();
    BuildOamBuffer();
    DoScheduledBgTilemapCopiesToVram();
    UpdatePaletteFade();
}

static void Task_JukeboxExit(u8 taskId)
{
    if (gPaletteFade.active)
        return;

    // een gekozen nummer speelt door; na stoppen komt de muziek van de kaart terug
    if (sJukebox->changed && sJukebox->playing == MUS_NONE)
        Overworld_PlaySpecialMapMusic();
    FreeAndDestroyMonPicSprite(sJukebox->spriteId);
    ResetSpriteData();
    FreeAllSpritePalettes();
    FreeAllWindowBuffers();
    TRY_FREE_AND_SET_NULL(sJukebox);
    DestroyTask(taskId);
    SetMainCallback2(CB2_ReturnToFieldWithOpenMenu);
}

static void ToggleSong(const struct JukeboxSong *song)
{
    if (!IsUnlocked(song))
    {
        PlaySE(SE_FAILURE);
        return;
    }
    sJukebox->changed = TRUE;
    if (song->song == sJukebox->playing && IsMusicRunning())
    {
        StopMapMusic();
        gJukeboxSong = 0;
        sJukebox->playing = MUS_NONE;
    }
    else
    {
        sJukebox->playing = song->song;
        gJukeboxSong = song->song;
        PlayNewMapMusic(song->song);
    }
    sJukebox->beat = 0xFFFFFFFF;
    DrawList();
    DrawFooter();
}

static void Task_JukeboxMain(u8 taskId)
{
    u32 count = sCategories[sJukebox->category].count;

    if (gPaletteFade.active)
        return;

    if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_SELECT);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        gTasks[taskId].func = Task_JukeboxExit;
    }
    else if (JOY_NEW(A_BUTTON))
    {
        ToggleSong(GetSong(sJukebox->cursor));
    }
    else if (JOY_REPEAT(DPAD_UP | DPAD_DOWN))
    {
        if (JOY_REPEAT(DPAD_UP))
            MoveCursorTo(sJukebox->cursor == 0 ? count - 1 : sJukebox->cursor - 1);
        else
            MoveCursorTo(sJukebox->cursor + 1 == count ? 0 : sJukebox->cursor + 1);
        DrawList();
        DrawFooter();
    }
    else if (JOY_NEW(DPAD_LEFT | DPAD_RIGHT | L_BUTTON | R_BUTTON))
    {
        u32 step = JOY_NEW(DPAD_LEFT | L_BUTTON) ? ARRAY_COUNT(sCategories) - 1 : 1;

        sJukebox->category = (sJukebox->category + step) % ARRAY_COUNT(sCategories);
        MoveCursorTo(0);
        DrawHeader();
        DrawList();
        DrawFooter();
    }
}

static void CreateDj(void)
{
    struct Sprite *dj;

    sJukebox->spriteId = CreateMonPicSprite(SPECIES_ROTOM_DJ, FALSE, 0, TRUE, 56, 76, 15, TAG_NONE);
    dj = &gSprites[sJukebox->spriteId];
    dj->callback = SpriteCallbackDummy;
    dj->anims = sAnims_Dj;
    dj->oam.priority = 1;
    dj->subpriority = 1;
}

void CB2_OpenJukebox(void)
{
    switch (gMain.state)
    {
    case 0:
        sJukebox = AllocZeroed(sizeof(*sJukebox));
        if (sJukebox == NULL)
        {
            SetMainCallback2(CB2_ReturnToFieldWithOpenMenu);
            return;
        }
        SetVBlankHBlankCallbacksToNull();
        ClearScheduledBgCopiesToVram();
        ScanlineEffect_Stop();
        ResetPaletteFade();
        ResetSpriteData();
        FreeAllSpritePalettes();
        ResetTasks();
        ResetVramOamAndBgCntRegs();
        ResetAllBgsCoordinates();
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
        SetBgTilemapBuffer(1, sJukebox->bgTilemap);
        ResetTempTileDataBuffers();
        DecompressAndCopyTileDataToVram(1, sBgTiles, 0, 0, 0);
        gMain.state++;
        break;
    case 1:
        if (FreeTempTileDataBuffersIfPossible())
            break;
        DecompressDataWithHeaderWram(sBgTilemap, sJukebox->bgTilemap);
        InitWindows(sWindowTemplates);
        DeactivateAllTextPrinters();
        LoadPalette(sBgPal, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
        LoadPalette(sTextPal, BG_PLTT_ID(15), PLTT_SIZE_4BPP);
        gMain.state++;
        break;
    case 2:
        sJukebox->playing = IsBGMPausedOrStopped() ? MUS_NONE : GetCurrentMapMusic();
        if (FindSong(sJukebox->playing, &sJukebox->category, &sJukebox->cursor) != NULL)
            MoveCursorTo(sJukebox->cursor);
        LoadSpriteSheet(&sNoteSheet);
        CreateDj();
        LoadSpritePalette(&sNotePalette);
        for (u32 i = 0; i < WIN_FOOTER + 1; i++)
        {
            FillWindowPixelBuffer(i, PIXEL_FILL(C_NONE));
            PutWindowTilemap(i);
            CopyWindowToVram(i, COPYWIN_GFX);
        }
        DrawHeader();
        DrawList();
        DrawFooter();
        ScheduleBgCopyTilemapToVram(0);
        ScheduleBgCopyTilemapToVram(1);
        gMain.state++;
        break;
    default:
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_1D_MAP | DISPCNT_OBJ_ON);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        ShowBg(0);
        ShowBg(1);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        CreateTask(Task_JukeboxMain, 0);
        SetVBlankCallback(JukeboxVBlankCB);
        SetMainCallback2(CB2_JukeboxMain);
        break;
    }
}
