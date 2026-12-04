#include "global.h"
#include "malloc.h"
#include "battle_anim.h"
#include "battle_interface.h"
#include "bg.h"
#include "data.h"
#include "daycare.h"
#include "decompress.h"
#include "event_data.h"
#include "evolution_scene.h"
#include "field_screen_effect.h"
#include "gpu_regs.h"
#include "graphics.h"
#include "international_string_util.h"
#include "link.h"
#include "load_save.h"
#include "mail.h"
#include "main.h"
#include "overworld.h"
#include "palette.h"
#include "party_menu.h"
#include "pokeball.h"
#include "pokedex.h"
#include "pokemon_icon.h"
#include "pokemon_summary_screen.h"
#include "pokemon_storage_system.h"
#include "random.h"
#include "save.h"
#include "script.h"
#include "sound.h"
#include "string_util.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "text_window.h"
#include "trainer_card.h"
#include "trade.h"
#include "util.h"
#include "window.h"
#include "constants/contest.h"
#include "constants/items.h"
#include "constants/moves.h"
#include "constants/party_menu.h"
#include "constants/region_map_sections.h"
#include "constants/rgb.h"
#include "constants/songs.h"

struct InGameTrade {
    u8 nickname[POKEMON_NAME_LENGTH + 1];
    enum Species species;
    u8 ivs[NUM_STATS];
    u8 abilityNum;
    u32 otId;
    u8 conditions[CONTEST_CATEGORIES_COUNT];
    u32 personality;
    enum Item heldItem;
    u8 mailNum;
    u8 otName[TRAINER_NAME_LENGTH + 1];
    u8 otGender;
    u8 sheen;
    enum Species requestedSpecies;
};

EWRAM_DATA struct Mail gTradeMail[PARTY_SIZE] = {0};
EWRAM_DATA u8 gSelectedTradeMonPositions[2] = {0};
static EWRAM_DATA struct {
    struct Pokemon tempMon; // Used as a temp variable when swapping Pokémon
    u32 timer;
    u32 monPersonalities[2];
    u8 filler_70[2];
    u8 playerFinishStatus;
    u8 partnerFinishStatus;
    u16 linkData[10];
    u8 linkTimeoutZero1;
    u8 linkTimeoutZero2;
    u16 linkTimeoutTimer;
    u16 neverRead_8C;
    u8 monSpriteIds[2];
    u8 connectionSpriteId1; // Multi-purpose sprite ids used during the transfer sequence
    u8 connectionSpriteId2;
    u8 cableEndSpriteId;
    u8 scheduleLinkTransfer;
    u16 state;
    u8 filler_96[0x3C];
    u8 releasePokeballSpriteId;
    u8 bouncingPokeballSpriteId;
    u16 texX;
    u16 texY;
    u16 neverRead_D8;
    u16 neverRead_DA;
    u16 scrX;
    u16 scrY;
    s16 bg1vofs;
    s16 bg1hofs;
    s16 bg2vofs;
    s16 bg2hofs;
    u16 sXY;
    u16 gbaScale;
    u16 alpha;
    enum Species monSpecies[2];
    u16 cachedMapMusic;
    u8 textColors[3];
    u8 filler_F9;
    u8 wirelessWinLeft;
    u8 wirelessWinTop;
    u8 wirelessWinRight;
    u8 wirelessWinBottom;
} *sTradeAnim = NULL;

static void SpriteCB_LinkMonGlow(struct Sprite *);
static void SpriteCB_LinkMonShadow(struct Sprite *);
static void SpriteCB_GbaScreen(struct Sprite *);
static void TradeAnimInit_LoadGfx(void);
static void CB2_InGameTrade(void);
static void SetTradeSequenceBgGpuRegs(u8);
static void LoadTradeSequenceSpriteSheetsAndPalettes(void);
static void BufferTradeSceneStrings(void);
static bool8 DoTradeAnim(void);
static bool8 DoTradeAnim_Wireless(void);
static void SpriteCB_BouncingPokeball(struct Sprite *);
static void SpriteCB_BouncingPokeballDepart(struct Sprite *);
static void SpriteCB_BouncingPokeballDepartEnd(struct Sprite *);
static void SpriteCB_BouncingPokeballArrive(struct Sprite *);
static void BufferInGameTradeMonName(void);
static void GetInGameTradeMail(struct Mail *, const struct InGameTrade *);
static void Task_InGameTrade(u8);
static void CheckPartnersMonForRibbons(void);
static void Task_AnimateWirelessSignal(u8);
static void Task_OpenCenterWhiteColumn(u8);
static void Task_CloseCenterWhiteColumn(u8);

#include "data/trade.h"

static void SpriteCB_LinkMonGlow(struct Sprite *sprite)
{
    if (++sprite->data[0] == 10)
    {
        PlaySE(SE_BALL);
        sprite->data[0] = 0;
    }
}

static void SpriteCB_LinkMonGlowWireless(struct Sprite *sprite)
{
    if (!sprite->invisible && ++sprite->data[0] == 10)
    {
        PlaySE(SE_M_SWAGGER2);
        sprite->data[0] = 0;
    }
}

// Palette flash for trade glow core
static void SpriteCB_LinkMonShadow(struct Sprite *sprite)
{
    if (!sprite->data[1])
    {
        if (++sprite->data[0] == 12)
            sprite->data[0] = 0;

        LoadPalette(&sLinkMonShadow_Pal[sprite->data[0]], OBJ_PLTT_ID2(sprite->oam.paletteNum) + 4, PLTT_SIZEOF(1));
    }
}

// Move cable down offscreen
// Move cable up onscreen
static void SpriteCB_GbaScreen(struct Sprite *sprite)
{
    if (++sprite->data[0] == 15)
    {
        PlaySE(SE_M_MINIMIZE);
        sprite->data[0] = 0;
    }
}

static void SetTradeBGAffine(void)
{
    struct BgAffineDstData affine;

    DoBgAffineSet(&affine, sTradeAnim->texX * 0x100, sTradeAnim->texY * 0x100, sTradeAnim->scrX, sTradeAnim->scrY, sTradeAnim->sXY, sTradeAnim->sXY, sTradeAnim->alpha);
    SetGpuReg(REG_OFFSET_BG2PA, affine.pa);
    SetGpuReg(REG_OFFSET_BG2PB, affine.pb);
    SetGpuReg(REG_OFFSET_BG2PC, affine.pc);
    SetGpuReg(REG_OFFSET_BG2PD, affine.pd);
    SetGpuReg(REG_OFFSET_BG2X_L, affine.dx);
    SetGpuReg(REG_OFFSET_BG2X_H, affine.dx >> 16);
    SetGpuReg(REG_OFFSET_BG2Y_L, affine.dy);
    SetGpuReg(REG_OFFSET_BG2Y_H, affine.dy >> 16);
}

static void SetTradeGpuRegs(void)
{
    u16 dispcnt;

    SetGpuReg(REG_OFFSET_BG1VOFS, sTradeAnim->bg1vofs);
    SetGpuReg(REG_OFFSET_BG1HOFS, sTradeAnim->bg1hofs);

    dispcnt = GetGpuReg(REG_OFFSET_DISPCNT);
    if ((dispcnt & 7) == DISPCNT_MODE_0)
    {
        SetGpuReg(REG_OFFSET_BG2VOFS, sTradeAnim->bg2vofs);
        SetGpuReg(REG_OFFSET_BG2HOFS, sTradeAnim->bg2hofs);
    }
    else
    {
        SetTradeBGAffine();
    }
}

static void VBlankCB_TradeAnim(void)
{
    SetTradeGpuRegs();
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static void LoadTradeMonPic(struct Pokemon *mon, u8 state)
{
    enum Species species;
    u32 personality;
    u32 whichParty = state / 2;
    species = GetMonData(mon, MON_DATA_SPECIES_OR_EGG);
    switch (state % 2)
    {
    case 0:
        personality = GetMonData(mon, MON_DATA_PERSONALITY);

        HandleLoadSpecialPokePic(TRUE, gMonSpritesGfxPtr->spritesGfx[whichParty * 2 + B_POSITION_OPPONENT_LEFT], species, personality);

        LoadSpritePaletteWithTag(GetMonFrontSpritePal(mon), species);
        sTradeAnim->monSpecies[whichParty] = species;
        sTradeAnim->monPersonalities[whichParty] = personality;
        break;
    case 1:
        SetMultiuseSpriteTemplateToPokemon(species, whichParty * 2 + B_POSITION_OPPONENT_LEFT);
        sTradeAnim->monSpriteIds[whichParty] = CreateSprite(&gMultiuseSpriteTemplate, 120, 60, 6);
        gSprites[sTradeAnim->monSpriteIds[whichParty]].invisible = TRUE;
        gSprites[sTradeAnim->monSpriteIds[whichParty]].callback = SpriteCallbackDummy;
        break;
    }

}

void InitTradeSequenceBgGpuRegs(void)
{
    SetTradeSequenceBgGpuRegs(5);
    SetTradeSequenceBgGpuRegs(0);
}

void LinkTradeDrawWindow(void)
{
    FillWindowPixelBuffer(0, PIXEL_FILL(15));
    PutWindowTilemap(0);
    CopyWindowToVram(0, COPYWIN_FULL);
}

static void TradeAnimInit_LoadGfx(void)
{
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    ResetBgsAndClearDma3BusyFlags(0);
    InitBgsFromTemplates(0, sTradeSequenceBgTemplates, ARRAY_COUNT(sTradeSequenceBgTemplates));
    ChangeBgX(0, 0, BG_COORD_SET);
    ChangeBgY(0, 0, BG_COORD_SET);
    SetBgTilemapBuffer(0, Alloc(BG_SCREEN_SIZE));
    SetBgTilemapBuffer(1, Alloc(BG_SCREEN_SIZE));
    SetBgTilemapBuffer(3, Alloc(BG_SCREEN_SIZE));
    DeactivateAllTextPrinters();
    // Doing the graphics load.
    DecompressAndLoadBgGfxUsingHeap(0, gBattleTextboxTiles, 0, 0, 0);
    DecompressAndCopyToBgTilemapBuffer(0, gBattleTextboxTilemap, BG_SCREEN_SIZE, 0);
    LoadPalette(gBattleTextboxPalette, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
    InitWindows(sTradeSequenceWindowTemplates);
}

static void CB2_InitInGameTrade(void)
{
    u8 otName[11];

    struct Pokemon *playerMon;
    if (gSpecialVar_0x8004 == PC_MON_CHOSEN)
        playerMon = &gParties[B_TRAINER_OPPONENT_A][TRADEMON_FROM_PC];
    else
        playerMon = &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];

    switch (gMain.state)
    {
    case 0:
        //If ChooseBoxMon points to a pc mon, we store it into gPartiesCount[B_TRAINER_OPPONENT_A]
        if (gSpecialVar_0x8004 == PC_MON_CHOSEN)
        {
            gSelectedTradeMonPositions[TRADE_PLAYER] = TRADEMON_FROM_PC;
            RemoveSelectedPcMon(&gParties[B_TRAINER_OPPONENT_A][TRADEMON_FROM_PC]);
        }
        else
        {
            gSelectedTradeMonPositions[TRADE_PLAYER] = gSpecialVar_0x8004;
        }
        gSelectedTradeMonPositions[TRADE_PARTNER] = PARTY_SIZE;
        StringCopy(gLinkPlayers[0].name, gSaveBlock2Ptr->playerName);
        GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_OT_NAME, otName);
        StringCopy(gLinkPlayers[1].name, otName);
        gLinkPlayers[0].language = GAME_LANGUAGE;
        gLinkPlayers[1].language = GetMonData(&gParties[B_TRAINER_OPPONENT_A][0], MON_DATA_LANGUAGE);
        sTradeAnim = AllocZeroed(sizeof(*sTradeAnim));
        AllocateMonSpritesGfx();
        ResetTasks();
        ResetSpriteData();
        FreeAllSpritePalettes();
        SetVBlankCallback(VBlankCB_TradeAnim);
        TradeAnimInit_LoadGfx();
        sTradeAnim->neverRead_8C = 0;
        sTradeAnim->state = 0;
        sTradeAnim->texX = 64;
        sTradeAnim->texY = 64;
        sTradeAnim->neverRead_D8 = 0;
        sTradeAnim->neverRead_DA = 0;
        sTradeAnim->scrX = DISPLAY_WIDTH / 2;
        sTradeAnim->scrY = DISPLAY_HEIGHT / 2;
        sTradeAnim->sXY = 256;
        sTradeAnim->alpha = 0;
        sTradeAnim->timer = 0;
        gMain.state = 5;
        break;
    case 5:
        LoadTradeMonPic(playerMon, 0);
        gMain.state++;
        break;
    case 6:
        LoadTradeMonPic(playerMon, 1);
        gMain.state++;
        break;
    case 7:
        LoadTradeMonPic(&gParties[B_TRAINER_OPPONENT_A][0], 2);
        ShowBg(0);
        gMain.state++;
        break;
    case 8:
        LoadTradeMonPic(&gParties[B_TRAINER_OPPONENT_A][0], 3);
        FillWindowPixelBuffer(0, PIXEL_FILL(15));
        PutWindowTilemap(0);
        CopyWindowToVram(0, COPYWIN_FULL);
        gMain.state++;
        break;
    case 9:
        LoadTradeSequenceSpriteSheetsAndPalettes();
        LoadSpriteSheet(&sPokeBallSpriteSheet);
        LoadSpritePalette(&sPokeBallSpritePalette);
        gMain.state++;
        break;
    case 10:
        ShowBg(0);
        gMain.state++;
        break;
    case 11:
        SetTradeSequenceBgGpuRegs(5);
        SetTradeSequenceBgGpuRegs(0);
        BufferTradeSceneStrings();
        gMain.state++;
        break;
    case 12:
        SetMainCallback2(CB2_InGameTrade);
        break;
    }

    RunTasks();
    RunTextPrinters();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

static void UpdatePokedexForReceivedMon(u8 partyIdx)
{
    struct Pokemon *mon;
    if (partyIdx == PC_MON_CHOSEN)
        mon = &gParties[B_TRAINER_OPPONENT_A][TRADEMON_FROM_PC];
    else
        mon = &gParties[B_TRAINER_PLAYER][partyIdx];

    if (!GetMonData(mon, MON_DATA_IS_EGG))
    {
        enum Species species = GetMonData(mon, MON_DATA_SPECIES);
        u32 personality = GetMonData(mon, MON_DATA_PERSONALITY);
        enum NationalDexOrder dexNum = SpeciesToNationalPokedexNum(species);
        GetSetPokedexFlag(dexNum, FLAG_SET_SEEN);
        HandleSetPokedexFlag(dexNum, FLAG_SET_CAUGHT, personality);
    }
}

static void TradeMons(u8 playerPartyIdx, u8 partnerPartyIdx)
{
    u8 friendship;
    struct Pokemon *playerMon, *partnerMon;
    if (playerPartyIdx == PC_MON_CHOSEN)
        playerMon = &gParties[B_TRAINER_OPPONENT_A][TRADEMON_FROM_PC];
    else
        playerMon = &gParties[B_TRAINER_PLAYER][playerPartyIdx];

    partnerMon = &gParties[B_TRAINER_OPPONENT_A][partnerPartyIdx];

    // Project Grounded: mail staat uit (MAIL_COUNT 0), dus de mail-array niet aanraken.

    SWAP(*playerMon, *partnerMon, sTradeAnim->tempMon);

    // By default, a Pokémon received from a trade will have 70 Friendship.
    // Eggs use Friendship to track egg cycles, so don't set this on Eggs.
    friendship = 70;
    if (!GetMonData(playerMon, MON_DATA_IS_EGG))
        SetMonData(playerMon, MON_DATA_FRIENDSHIP, &friendship);

    UpdatePokedexForReceivedMon(playerPartyIdx);
    if (playerPartyIdx == PC_MON_CHOSEN)
        CopyMonToPC(playerMon);
}

static void CB2_InGameTrade(void)
{
    DoTradeAnim();
    RunTasks();
    RunTextPrinters();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

static void SetTradeSequenceBgGpuRegs(u8 state)
{
    switch (state)
    {
    case 0:
        sTradeAnim->bg2vofs = 0;
        sTradeAnim->bg2hofs = 180;
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 |
                                      DISPCNT_OBJ_1D_MAP |
                                      DISPCNT_BG0_ON |
                                      DISPCNT_BG2_ON |
                                      DISPCNT_OBJ_ON);
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(2) |
                                     BGCNT_CHARBASE(1) |
                                     BGCNT_16COLOR |
                                     BGCNT_SCREENBASE(18) |
                                     BGCNT_TXT512x256);
        LoadPalette(gTradeGba2_Pal, BG_PLTT_ID(1), 3 * PLTT_SIZE_4BPP);
        DmaCopyLarge16(3, gTradeGba_Gfx, (void *) BG_CHAR_ADDR(1), 0x1420, 0x1000);
        DmaCopy16Defvars(3, gTradePlatform_Tilemap, (void *) BG_SCREEN_ADDR(18), 0x1000);
        break;
    case 1:
        sTradeAnim->bg1hofs = 0;
        sTradeAnim->bg1vofs = 348;
        SetGpuReg(REG_OFFSET_BG1VOFS, 348);
        SetGpuReg(REG_OFFSET_BG1CNT, BGCNT_PRIORITY(2) |
                                     BGCNT_CHARBASE(0) |
                                     BGCNT_16COLOR |
                                     BGCNT_SCREENBASE(5) |
                                     BGCNT_TXT256x512);
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(2) |
                                     BGCNT_CHARBASE(1) |
                                     BGCNT_16COLOR |
                                     BGCNT_SCREENBASE(18) |
                                     BGCNT_TXT256x512);

        DmaCopy16Defvars(3, sGbaMapWireless, (void *) BG_SCREEN_ADDR(5), 0x1000);

        DmaCopyLarge16(3, gTradeGba_Gfx, (void *) BG_CHAR_ADDR(0), 0x1420, 0x1000);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 |
                                      DISPCNT_OBJ_1D_MAP |
                                      DISPCNT_BG1_ON |
                                      DISPCNT_OBJ_ON);
        break;
    case 2:
        sTradeAnim->bg1vofs = 0;
        sTradeAnim->bg1hofs = 0;
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_1 |
                                      DISPCNT_OBJ_1D_MAP |
                                      DISPCNT_BG1_ON |
                                      DISPCNT_OBJ_ON);
        DecompressDataWithHeaderVram(sWirelessCloseup_Map, (void *) BG_SCREEN_ADDR(5));
        BlendPalettes(0x8, 16, RGB_BLACK);
        break;
    case 3:
        LoadPalette(sWirelessSignalNone_Pal, BG_PLTT_ID(3), PLTT_SIZE_4BPP);
        DecompressDataWithHeaderVram(sWirelessSignal_Gfx, (void *) BG_CHAR_ADDR(1));
        DecompressDataWithHeaderVram(sWirelessSignal_Tilemap, (void *) BG_SCREEN_ADDR(18));
        sTradeAnim->bg2vofs = 80;
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 |
                                      DISPCNT_OBJ_1D_MAP |
                                      DISPCNT_BG1_ON |
                                      DISPCNT_BG2_ON |
                                      DISPCNT_OBJ_ON);
        break;
    case 4:
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_1 |
                                      DISPCNT_OBJ_1D_MAP |
                                      DISPCNT_BG2_ON |
                                      DISPCNT_OBJ_ON);
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(3) |
                                     BGCNT_CHARBASE(1) |
                                     BGCNT_256COLOR |
                                     BGCNT_SCREENBASE(18) |
                                     BGCNT_AFF128x128);
        sTradeAnim->texX = 64;
        sTradeAnim->texY = 92;
        sTradeAnim->sXY = 32;
        sTradeAnim->gbaScale = 1024;
        sTradeAnim->alpha = 0;

        DmaCopyLarge16(3, sGbaAffine_Gfx, (void *) BG_CHAR_ADDR(1), 0x2840, 0x1000);

        DmaCopy16Defvars(3, sGbaAffineMapWireless, (void *) BG_SCREEN_ADDR(18), 0x100);
        break;
    case 5:
        sTradeAnim->bg1vofs = 0;
        sTradeAnim->bg1hofs = 0;
        break;
    case 6:
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_1 |
                                      DISPCNT_OBJ_1D_MAP |
                                      DISPCNT_BG2_ON |
                                      DISPCNT_OBJ_ON);
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(3) |
                                     BGCNT_CHARBASE(1) |
                                     BGCNT_256COLOR |
                                     BGCNT_SCREENBASE(18) |
                                     BGCNT_AFF128x128);
        sTradeAnim->texX = 64;
        sTradeAnim->texY = 92;
        sTradeAnim->sXY = 256;
        sTradeAnim->gbaScale = 128;
        sTradeAnim->scrX = 120;
        sTradeAnim->scrY = 80;
        sTradeAnim->alpha = 0;

        DmaCopyLarge16(3, sGbaAffine_Gfx, (void *) BG_CHAR_ADDR(1), 0x2840, 0x1000);

        DmaCopy16Defvars(3, sGbaAffineMapWireless, (void *) BG_SCREEN_ADDR(18), 0x100);
        break;
    case 7:
        sTradeAnim->bg2vofs = 0;
        sTradeAnim->bg2hofs = 0;
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BG2CNT, BGCNT_PRIORITY(2) |
                                     BGCNT_CHARBASE(1) |
                                     BGCNT_16COLOR |
                                     BGCNT_SCREENBASE(18) |
                                     BGCNT_TXT512x256);
        LoadPalette(gTradeGba2_Pal, BG_PLTT_ID(1), 3 * PLTT_SIZE_4BPP);
        DmaCopyLarge16(3, gTradeGba_Gfx, (void *) BG_CHAR_ADDR(1), 0x1420, 0x1000);
        DmaCopy16Defvars(3, gTradePlatform_Tilemap, (void *) BG_SCREEN_ADDR(18), 0x1000);
        break;
    }
}

static void LoadTradeSequenceSpriteSheetsAndPalettes(void)
{
    LoadSpriteSheet(&sSpriteSheet_LinkMonGlow);
    LoadSpriteSheet(&sSpriteSheet_LinkMonShadow);
    LoadSpriteSheet(&sSpriteSheet_GbaScreen);
    LoadSpritePalette(&sSpritePalette_LinkMon);
    LoadSpritePalette(&sSpritePalette_Gba);
}

// Buffers "[Pokemon] will be sent to [Trainer]" strings
static void BufferTradeSceneStrings(void)
{
    u8 name[POKEMON_NAME_BUFFER_SIZE];
    const struct InGameTrade *ingameTrade = &sIngameTrades[gSpecialVar_0x8005];

    StringCopy(gStringVar1, ingameTrade->otName);
    StringCopy_Nickname(gStringVar3, ingameTrade->nickname);
    if (gSpecialVar_0x8004 == PC_MON_CHOSEN)
        GetMonData(&gParties[B_TRAINER_OPPONENT_A][TRADEMON_FROM_PC], MON_DATA_NICKNAME, name);
    else
        GetMonData(&gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004], MON_DATA_NICKNAME, name);
    StringCopy_Nickname(gStringVar2, name);
}

// Fully Ungrounded: alleen nog ruilen in de game; die gebruiken altijd de "draadloze" ruilscène.
static bool8 DoTradeAnim(void)
{
    return DoTradeAnim_Wireless();
}

// Below are the states for the main switch in DoTradeAnim_Cable and DoTradeAnim_Wireless
// When DoTradeAnim_Wireless has a unique version of a state used by DoTradeAnim_Cable, it adds the below modifier
#define STATE_WIRELESS 100
enum {
    STATE_START,
    STATE_MON_SLIDE_IN,
    // 2-9 unused
    STATE_SEND_MSG = 10,
    STATE_BYE_BYE,
    STATE_POKEBALL_DEPART,
    STATE_POKEBALL_DEPART_WAIT,
    STATE_FADE_OUT_TO_GBA_SEND,
    // 15-19 unused
    STATE_WAIT_FADE_OUT_TO_GBA_SEND = 20,
    STATE_FADE_IN_TO_GBA_SEND,
    STATE_WAIT_FADE_IN_TO_GBA_SEND,
    STATE_GBA_ZOOM_OUT,
    STATE_GBA_FLASH_SEND,
    STATE_GBA_STOP_FLASH_SEND,
    STATE_PAN_AWAY_GBA,
    STATE_CREATE_LINK_MON_LEAVING,
    STATE_LINK_MON_TRAVEL_OUT,
    STATE_FADE_OUT_TO_CROSSING,
    STATE_WAIT_FADE_OUT_TO_CROSSING,
    STATE_FADE_IN_TO_CROSSING,
    STATE_WAIT_FADE_IN_TO_CROSSING,
    STATE_CROSSING_LINK_MONS_ENTER,
    STATE_CROSSING_BLEND_WHITE_1,
    STATE_CROSSING_BLEND_WHITE_2,
    STATE_CROSSING_BLEND_WHITE_3,
    STATE_CROSSING_CREATE_MON_PICS,
    STATE_CROSSING_MON_PICS_MOVE,
    STATE_CROSSING_LINK_MONS_EXIT,
    STATE_CREATE_LINK_MON_ARRIVING,
    STATE_FADE_OUT_TO_GBA_RECV,
    STATE_WAIT_FADE_OUT_TO_GBA_RECV,
    STATE_LINK_MON_TRAVEL_IN,
    STATE_PAN_TO_GBA,
    STATE_DESTROY_LINK_MON,
    STATE_LINK_MON_ARRIVED_DELAY,
    STATE_MOVE_GBA_TO_CENTER,
    STATE_GBA_FLASH_RECV,
    STATE_UNUSED,
    STATE_GBA_STOP_FLASH_RECV,
    STATE_GBA_ZOOM_IN,
    STATE_FADE_OUT_TO_NEW_MON,
    // 53-59 unused
    STATE_WAIT_FADE_OUT_TO_NEW_MON = 60,
    STATE_FADE_IN_TO_NEW_MON,
    STATE_WAIT_FADE_IN_TO_NEW_MON,
    STATE_POKEBALL_ARRIVE,
    STATE_FADE_POKEBALL_TO_NORMAL,
    STATE_POKEBALL_ARRIVE_WAIT,
    STATE_SHOW_NEW_MON,
    STATE_NEW_MON_MSG,
    STATE_TAKE_CARE_OF_MON,
    STATE_AFTER_NEW_MON_DELAY,
    STATE_CHECK_RIBBONS,
    STATE_END_LINK_TRADE,
    STATE_TRY_EVOLUTION,
    STATE_FADE_OUT_END,
    STATE_WAIT_FADE_OUT_END,
    // Special states
    STATE_GBA_FLASH_SEND_WIRELESS = STATE_GBA_FLASH_SEND + STATE_WIRELESS,
    STATE_GBA_STOP_FLASH_SEND_WIRELESS,
    STATE_WAIT_WIRELESS_SIGNAL_SEND,
    STATE_PAN_TO_GBA_WIRELESS = STATE_PAN_TO_GBA + STATE_WIRELESS,
    STATE_DESTROY_LINK_MON_WIRELESS,
    STATE_WAIT_WIRELESS_SIGNAL_RECV,
    STATE_DELAY_FOR_MON_ANIM = 167,
    STATE_LINK_MON_TRAVEL_OFFSCREEN = 200,
    STATE_WAIT_FOR_MON_CRY = 267,
};

// Task data for Task_AnimateWirelessSignal
#define tIdx               data[0]
#define tCounter           data[1]
#define tSignalComingBack  data[2]

static bool8 DoTradeAnim_Wireless(void)
{
    u32 evoTarget;

    switch (sTradeAnim->state)
    {
    case STATE_START:
        gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].invisible = FALSE;
        gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].x2 = -180;
        gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].y2 = gSpeciesInfo[sTradeAnim->monSpecies[TRADE_PLAYER]].frontPicYOffset;
        sTradeAnim->state++;
        sTradeAnim->cachedMapMusic = GetCurrentMapMusic();
        PlayNewMapMusic(MUS_EVOLUTION);
        break;
    case STATE_MON_SLIDE_IN:
        if (sTradeAnim->bg2hofs > 0)
        {
            gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].x2 += 3;
            sTradeAnim->bg2hofs -= 3;
        }
        else
        {
            gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].x2 = 0;
            sTradeAnim->bg2hofs = 0;
            sTradeAnim->state = STATE_SEND_MSG;
        }
        break;
    case STATE_SEND_MSG:
        StringExpandPlaceholders(gStringVar4, gText_XWillBeSentToY);
        DrawTextOnTradeWindow(0, gStringVar4, 0);

        if (sTradeAnim->monSpecies[TRADE_PLAYER] != SPECIES_EGG)
            PlayCry_Normal(sTradeAnim->monSpecies[TRADE_PLAYER], 0);

        sTradeAnim->state = STATE_BYE_BYE;
        sTradeAnim->timer = 0;
        break;
    case STATE_BYE_BYE:
        if (++sTradeAnim->timer == 80)
        {
            sTradeAnim->releasePokeballSpriteId = CreateTradePokeballSprite(sTradeAnim->monSpriteIds[TRADE_PLAYER], gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].oam.paletteNum, 120, 32, 2, 1, 0x14, 0xfffff);
            sTradeAnim->state++;
            StringExpandPlaceholders(gStringVar4, gText_ByeByeVar1);
            DrawTextOnTradeWindow(0, gStringVar4, 0);
        }
        break;
    case STATE_POKEBALL_DEPART:
        if (gSprites[sTradeAnim->releasePokeballSpriteId].callback == SpriteCallbackDummy)
        {
            sTradeAnim->bouncingPokeballSpriteId = CreateSprite(&sSpriteTemplate_Pokeball, 120, 32, 0);
            gSprites[sTradeAnim->bouncingPokeballSpriteId].callback = SpriteCB_BouncingPokeballDepart;
            DestroySprite(&gSprites[sTradeAnim->releasePokeballSpriteId]);
            sTradeAnim->state++;
        }
        break;
    case STATE_POKEBALL_DEPART_WAIT:
        // The game waits here for the sprite to finish its animation sequence.
        break;
    case STATE_FADE_OUT_TO_GBA_SEND:
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        sTradeAnim->state = STATE_WAIT_FADE_OUT_TO_GBA_SEND;
        break;
    case STATE_WAIT_FADE_OUT_TO_GBA_SEND:
        if (!gPaletteFade.active)
        {
            SetTradeSequenceBgGpuRegs(4);
            FillWindowPixelBuffer(0, PIXEL_FILL(15));
            CopyWindowToVram(0, COPYWIN_FULL);
            sTradeAnim->state++;
        }
        break;
    case STATE_FADE_IN_TO_GBA_SEND:
        BeginNormalPaletteFade(PALETTES_ALL, -1, 16, 0, RGB_BLACK);
        sTradeAnim->state++;
        break;
    case STATE_WAIT_FADE_IN_TO_GBA_SEND:
        if (!gPaletteFade.active)
            sTradeAnim->state = STATE_GBA_ZOOM_OUT;
        break;
    case STATE_GBA_ZOOM_OUT:
        if (sTradeAnim->gbaScale > 0x100)
        {
            sTradeAnim->gbaScale -= 0x34;
        }
        else
        {
            SetTradeSequenceBgGpuRegs(1);
            sTradeAnim->gbaScale = 0x80;
            sTradeAnim->state = STATE_GBA_FLASH_SEND_WIRELESS;
            sTradeAnim->timer = 0;
        }
        sTradeAnim->sXY = 0x8000 / sTradeAnim->gbaScale;
        break;
    case STATE_GBA_FLASH_SEND_WIRELESS:
        if (++sTradeAnim->timer > 20)
        {
            SetTradeSequenceBgGpuRegs(3);
            sTradeAnim->connectionSpriteId2 = CreateSprite(&sSpriteTemplate_GbaScreenFlash_Short, 120, 80, 0);
            sTradeAnim->state++;
        }
        break;
    case STATE_GBA_STOP_FLASH_SEND_WIRELESS:
        if (gSprites[sTradeAnim->connectionSpriteId2].animEnded)
        {
            DestroySprite(&gSprites[sTradeAnim->connectionSpriteId2]);
            SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_TGT1_BG1 |
                                         BLDCNT_TGT1_OBJ |
                                         BLDCNT_EFFECT_BLEND |
                                         BLDCNT_TGT2_BG2);
            SetGpuReg(REG_OFFSET_BLDALPHA, BLDALPHA_BLEND(16, 4));

            // Start wireless signal effect
            CreateTask(Task_AnimateWirelessSignal, 5);
            sTradeAnim->state++;
        }
        break;
    case STATE_WAIT_WIRELESS_SIGNAL_SEND:
        if (!FuncIsActiveTask(Task_AnimateWirelessSignal))
            sTradeAnim->state = STATE_PAN_AWAY_GBA;
        break;
    case STATE_PAN_AWAY_GBA:
        if (--sTradeAnim->bg1vofs == 316)
            sTradeAnim->state++;
        break;
    case STATE_CREATE_LINK_MON_LEAVING:
        sTradeAnim->connectionSpriteId1 = CreateSprite(&sSpriteTemplate_LinkMonGlow, 120, 80, 3);
        gSprites[sTradeAnim->connectionSpriteId1].callback = SpriteCB_LinkMonGlowWireless;
        sTradeAnim->connectionSpriteId2 = CreateSprite(&sSpriteTemplate_LinkMonShadow, 120, 80, 0);
        StartSpriteAnim(&gSprites[sTradeAnim->connectionSpriteId2], ANIM_LINKMON_SMALL);
        sTradeAnim->state++;
        break;
    case STATE_LINK_MON_TRAVEL_OUT:
        if ((sTradeAnim->bg1vofs -= 3) == 166)
            sTradeAnim->state = STATE_LINK_MON_TRAVEL_OFFSCREEN;

        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_1 |
                                      DISPCNT_OBJ_1D_MAP |
                                      DISPCNT_BG1_ON |
                                      DISPCNT_OBJ_ON);
        break;
    case STATE_LINK_MON_TRAVEL_OFFSCREEN:
        gSprites[sTradeAnim->connectionSpriteId1].y -= 2;
        gSprites[sTradeAnim->connectionSpriteId2].y -= 2;
        if (gSprites[sTradeAnim->connectionSpriteId1].y < -8)
            sTradeAnim->state = STATE_FADE_OUT_TO_CROSSING;
        break;
    case STATE_FADE_OUT_TO_CROSSING:
        BeginNormalPaletteFade(PALETTES_ALL, -1, 0, 16, RGB_BLACK);
        sTradeAnim->state = STATE_WAIT_FADE_OUT_TO_CROSSING;
        break;
    case STATE_WAIT_FADE_OUT_TO_CROSSING:
        if (!gPaletteFade.active)
        {
            DestroySprite(&gSprites[sTradeAnim->connectionSpriteId1]);
            DestroySprite(&gSprites[sTradeAnim->connectionSpriteId2]);
            SetTradeSequenceBgGpuRegs(2);
            sTradeAnim->state++;
        }
        break;
    case STATE_FADE_IN_TO_CROSSING:
        BeginNormalPaletteFade(PALETTES_ALL, -1, 16, 0, RGB_BLACK);
        sTradeAnim->connectionSpriteId1 = CreateSprite(&sSpriteTemplate_LinkMonShadow, 111, 170, 0);
        sTradeAnim->connectionSpriteId2 = CreateSprite(&sSpriteTemplate_LinkMonShadow, 129, -10, 0);
        sTradeAnim->state++;
        break;
    case STATE_WAIT_FADE_IN_TO_CROSSING:
        if (!gPaletteFade.active)
        {
            PlaySE(SE_WARP_OUT);
            sTradeAnim->state++;
        }
        gSprites[sTradeAnim->connectionSpriteId1].y2 -= 3;
        gSprites[sTradeAnim->connectionSpriteId2].y2 += 3;
        break;
    case STATE_CROSSING_LINK_MONS_ENTER:
        gSprites[sTradeAnim->connectionSpriteId1].y2 -= 3;
        gSprites[sTradeAnim->connectionSpriteId2].y2 += 3;
        if (gSprites[sTradeAnim->connectionSpriteId1].y2 <= -90)
        {
            gSprites[sTradeAnim->connectionSpriteId1].data[1] = 1;
            gSprites[sTradeAnim->connectionSpriteId2].data[1] = 1;
            sTradeAnim->state++;
            CreateTask(Task_OpenCenterWhiteColumn, 5);
        }
        break;
    case STATE_CROSSING_BLEND_WHITE_1:
        BlendPalettes(0x8, 16, RGB_WHITEALPHA);
        sTradeAnim->state++;
        break;
    case STATE_CROSSING_BLEND_WHITE_2:
        BlendPalettes(0x8, 16, RGB_WHITEALPHA);
        sTradeAnim->state++;
        break;
    case STATE_CROSSING_BLEND_WHITE_3:
        BlendPalettes(0x8, 16, RGB_WHITEALPHA);
        sTradeAnim->state++;
        break;
    case STATE_CROSSING_CREATE_MON_PICS:
        if (!IsMonSpriteNotFlipped(sTradeAnim->monSpecies[TRADE_PLAYER]))
        {
            gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].affineAnims = sAffineAnims_CrossingMonPics;
            gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].oam.affineMode = ST_OAM_AFFINE_DOUBLE;
            CalcCenterToCornerVec(&gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]], SPRITE_SHAPE(64x64), SPRITE_SIZE(64x64), ST_OAM_AFFINE_DOUBLE);
            StartSpriteAffineAnim(&gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]], 0);
        }
        else
        {
            StartSpriteAffineAnim(&gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]], 0);
        }
        StartSpriteAffineAnim(&gSprites[sTradeAnim->monSpriteIds[TRADE_PARTNER]], 0);
        gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].x = 40;
        gSprites[sTradeAnim->monSpriteIds[TRADE_PARTNER]].x = 200;
        gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].y = 192;
        gSprites[sTradeAnim->monSpriteIds[TRADE_PARTNER]].y = -32;
        gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].invisible = FALSE;
        gSprites[sTradeAnim->monSpriteIds[TRADE_PARTNER]].invisible = FALSE;
        sTradeAnim->state++;
        break;
    case STATE_CROSSING_MON_PICS_MOVE:
        gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].y2 -= 3;
        gSprites[sTradeAnim->monSpriteIds[TRADE_PARTNER]].y2 += 3;
        if (gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].y2 < -DISPLAY_HEIGHT
         && gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].y2 >= -DISPLAY_HEIGHT - 3)
        {
            PlaySE(SE_WARP_IN);
        }
        if (gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].y2 < -222)
        {
            gSprites[sTradeAnim->connectionSpriteId1].data[1] = 0;
            gSprites[sTradeAnim->connectionSpriteId2].data[1] = 0;
            sTradeAnim->state++;
            gSprites[sTradeAnim->monSpriteIds[TRADE_PLAYER]].invisible = TRUE;
            gSprites[sTradeAnim->monSpriteIds[TRADE_PARTNER]].invisible = TRUE;
            CreateTask(Task_CloseCenterWhiteColumn, 5);
        }
        break;
    case STATE_CROSSING_LINK_MONS_EXIT:
        gSprites[sTradeAnim->connectionSpriteId1].y2 -= 3;
        gSprites[sTradeAnim->connectionSpriteId2].y2 += 3;
        if (gSprites[sTradeAnim->connectionSpriteId1].y2 <= -222)
        {
            BeginNormalPaletteFade(PALETTES_ALL, -1, 0, 16, RGB_BLACK);
            sTradeAnim->state++;
            DestroySprite(&gSprites[sTradeAnim->connectionSpriteId1]);
            DestroySprite(&gSprites[sTradeAnim->connectionSpriteId2]);
        }
        break;
    case STATE_CREATE_LINK_MON_ARRIVING:
        if (!gPaletteFade.active)
        {
            sTradeAnim->state++;
            SetTradeSequenceBgGpuRegs(1);
            sTradeAnim->bg1vofs = 166;
            SetTradeSequenceBgGpuRegs(3);
            sTradeAnim->bg2vofs = 412;
            sTradeAnim->connectionSpriteId1 = CreateSprite(&sSpriteTemplate_LinkMonGlow, 120, -20, 3);
            gSprites[sTradeAnim->connectionSpriteId1].callback = SpriteCB_LinkMonGlowWireless;
            sTradeAnim->connectionSpriteId2 = CreateSprite(&sSpriteTemplate_LinkMonShadow, 120, -20, 0);
            StartSpriteAnim(&gSprites[sTradeAnim->connectionSpriteId2], ANIM_LINKMON_SMALL);
        }
        break;
    case STATE_FADE_OUT_TO_GBA_RECV:
        BeginNormalPaletteFade(PALETTES_ALL, -1, 16, 0, RGB_BLACK);
        sTradeAnim->state++;
        break;
    case STATE_WAIT_FADE_OUT_TO_GBA_RECV:
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 |
                                      DISPCNT_OBJ_1D_MAP |
                                      DISPCNT_BG1_ON |
                                      DISPCNT_OBJ_ON);
        if (!gPaletteFade.active)
            sTradeAnim->state++;
        break;
    case STATE_LINK_MON_TRAVEL_IN:
        gSprites[sTradeAnim->connectionSpriteId1].y2 += 4;
        gSprites[sTradeAnim->connectionSpriteId2].y2 += 4;
        if (gSprites[sTradeAnim->connectionSpriteId1].y2 + gSprites[sTradeAnim->connectionSpriteId1].y == 64)
        {
            sTradeAnim->state = STATE_PAN_TO_GBA_WIRELESS;
            sTradeAnim->timer = 0;
        }
        break;
    case STATE_PAN_TO_GBA_WIRELESS:
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 |
                                      DISPCNT_OBJ_1D_MAP |
                                      DISPCNT_BG1_ON |
                                      DISPCNT_BG2_ON |
                                      DISPCNT_OBJ_ON);
        sTradeAnim->bg1vofs += 3;
        sTradeAnim->bg2vofs += 3;
        if (++sTradeAnim->timer == 10)
        {
            u8 taskId = CreateTask(Task_AnimateWirelessSignal, 5);
            gTasks[taskId].tSignalComingBack = TRUE;
        }
        if (sTradeAnim->bg1vofs > 316)
        {
            sTradeAnim->bg1vofs = 316;
            sTradeAnim->state++;
        }
        break;
    case STATE_DESTROY_LINK_MON_WIRELESS:
        DestroySprite(&gSprites[sTradeAnim->connectionSpriteId1]);
        DestroySprite(&gSprites[sTradeAnim->connectionSpriteId2]);
        sTradeAnim->state++;
        sTradeAnim->timer = 0;
        break;
    case STATE_WAIT_WIRELESS_SIGNAL_RECV:
        if (!FuncIsActiveTask(Task_AnimateWirelessSignal))
        {
            sTradeAnim->state = STATE_LINK_MON_ARRIVED_DELAY;
            sTradeAnim->timer = 0;
        }
        break;
    case STATE_LINK_MON_ARRIVED_DELAY:
        if (++sTradeAnim->timer == 10)
            sTradeAnim->state++;
        break;
    case STATE_MOVE_GBA_TO_CENTER:
        if (++sTradeAnim->bg1vofs > 348)
        {
            sTradeAnim->bg1vofs = 348;
            sTradeAnim->state++;
        }
        break;
    case STATE_GBA_FLASH_RECV:
        sTradeAnim->connectionSpriteId2 = CreateSprite(&sSpriteTemplate_GbaScreenFlash_Long, 120, 80, 0);
        sTradeAnim->state = STATE_GBA_STOP_FLASH_RECV;
        break;
    case STATE_GBA_STOP_FLASH_RECV:
        if (gSprites[sTradeAnim->connectionSpriteId2].animEnded)
        {
            DestroySprite(&gSprites[sTradeAnim->connectionSpriteId2]);
            SetTradeSequenceBgGpuRegs(6);
            sTradeAnim->state++;
            PlaySE(SE_M_SAND_ATTACK);
        }
        break;
    case STATE_GBA_ZOOM_IN:
        if (sTradeAnim->gbaScale < 0x400)
        {
            sTradeAnim->gbaScale += 0x34;
        }
        else
        {
            sTradeAnim->gbaScale = 0x400;
            sTradeAnim->state++;
        }
        sTradeAnim->sXY = 0x8000 / sTradeAnim->gbaScale;
        break;
    case STATE_FADE_OUT_TO_NEW_MON:
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        sTradeAnim->state = STATE_WAIT_FADE_OUT_TO_NEW_MON;
        break;
    case STATE_WAIT_FADE_OUT_TO_NEW_MON:
        if (!gPaletteFade.active)
        {
            SetTradeSequenceBgGpuRegs(5);
            SetTradeSequenceBgGpuRegs(7);
            gPaletteFade.bufferTransferDisabled = TRUE;
            sTradeAnim->state++;
        }
        break;
    case STATE_FADE_IN_TO_NEW_MON:
        gPaletteFade.bufferTransferDisabled = FALSE;
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        sTradeAnim->state++;
        break;
    case STATE_WAIT_FADE_IN_TO_NEW_MON:
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 |
                                      DISPCNT_OBJ_1D_MAP |
                                      DISPCNT_BG2_ON |
                                      DISPCNT_OBJ_ON);
        if (!gPaletteFade.active)
            sTradeAnim->state++;
        break;
    case STATE_POKEBALL_ARRIVE:
        sTradeAnim->bouncingPokeballSpriteId = CreateSprite(&sSpriteTemplate_Pokeball, 120, -8, 0);
        gSprites[sTradeAnim->bouncingPokeballSpriteId].data[3] = 74;
        gSprites[sTradeAnim->bouncingPokeballSpriteId].callback = SpriteCB_BouncingPokeballArrive;
        StartSpriteAnim(&gSprites[sTradeAnim->bouncingPokeballSpriteId], 1);
        StartSpriteAffineAnim(&gSprites[sTradeAnim->bouncingPokeballSpriteId], 2);
        BlendPalettes(1 << (16 + gSprites[sTradeAnim->bouncingPokeballSpriteId].oam.paletteNum), 16, RGB_WHITEALPHA);
        sTradeAnim->state++;
        sTradeAnim->timer = 0;
        break;
    case STATE_FADE_POKEBALL_TO_NORMAL:
        BeginNormalPaletteFade(1 << (16 + gSprites[sTradeAnim->bouncingPokeballSpriteId].oam.paletteNum), 1, 16, 0, RGB_WHITEALPHA);
        sTradeAnim->state++;
        break;
    case STATE_POKEBALL_ARRIVE_WAIT:
        if (gSprites[sTradeAnim->bouncingPokeballSpriteId].callback == SpriteCallbackDummy)
        {
            HandleLoadSpecialPokePic(TRUE,
                                      gMonSpritesGfxPtr->spritesGfx[B_POSITION_OPPONENT_RIGHT],
                                      sTradeAnim->monSpecies[TRADE_PARTNER],
                                      sTradeAnim->monPersonalities[TRADE_PARTNER]);
            sTradeAnim->state++;
        }
        break;
    case STATE_SHOW_NEW_MON:
        gSprites[sTradeAnim->monSpriteIds[TRADE_PARTNER]].x = 120;
        gSprites[sTradeAnim->monSpriteIds[TRADE_PARTNER]].y = gSpeciesInfo[sTradeAnim->monSpecies[TRADE_PARTNER]].frontPicYOffset + 60;
        gSprites[sTradeAnim->monSpriteIds[TRADE_PARTNER]].x2 = 0;
        gSprites[sTradeAnim->monSpriteIds[TRADE_PARTNER]].y2 = 0;
        StartSpriteAnim(&gSprites[sTradeAnim->monSpriteIds[TRADE_PARTNER]], 0);
        CreatePokeballSpriteToReleaseMon(sTradeAnim->monSpriteIds[TRADE_PARTNER], gSprites[sTradeAnim->monSpriteIds[TRADE_PARTNER]].oam.paletteNum, 120, 84, 2, 1, 20, PALETTES_BG | (0xF << 16), sTradeAnim->monSpecies[TRADE_PARTNER]);
        FreeSpriteOamMatrix(&gSprites[sTradeAnim->bouncingPokeballSpriteId]);
        DestroySprite(&gSprites[sTradeAnim->bouncingPokeballSpriteId]);
        sTradeAnim->state++;
        break;
    case STATE_NEW_MON_MSG:
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 |
                                      DISPCNT_OBJ_1D_MAP |
                                      DISPCNT_BG0_ON |
                                      DISPCNT_BG2_ON |
                                      DISPCNT_OBJ_ON);
        StringExpandPlaceholders(gStringVar4, gText_XSentOverY);
        DrawTextOnTradeWindow(0, gStringVar4, 0);
        sTradeAnim->state = STATE_DELAY_FOR_MON_ANIM;
        sTradeAnim->timer = 0;
        break;
    case STATE_DELAY_FOR_MON_ANIM:
        if (++sTradeAnim->timer > 60)
        {
            sTradeAnim->state = STATE_WAIT_FOR_MON_CRY;
            sTradeAnim->timer = 0;
        }
        break;
    case STATE_WAIT_FOR_MON_CRY:
        if (IsCryFinished())
            sTradeAnim->state = STATE_TAKE_CARE_OF_MON;
        break;
    case STATE_TAKE_CARE_OF_MON:
        if (++sTradeAnim->timer == 10)
            PlayFanfare(MUS_EVOLVED);

        if (sTradeAnim->timer == 250)
        {
            sTradeAnim->state++;
            StringExpandPlaceholders(gStringVar4, gText_TakeGoodCareOfX);
            DrawTextOnTradeWindow(0, gStringVar4, 0);
            sTradeAnim->timer = 0;
        }
        break;
    case STATE_AFTER_NEW_MON_DELAY:
        if (++sTradeAnim->timer == 60)
            sTradeAnim->state++;
        break;
    case STATE_CHECK_RIBBONS:
        CheckPartnersMonForRibbons();
        sTradeAnim->state++;
        break;
    case STATE_END_LINK_TRADE:
        if (JOY_NEW(A_BUTTON))
            sTradeAnim->state++;
        break;
    case STATE_TRY_EVOLUTION: // Only if in-game trade, link trades use CB2_TryLinkTradeEvolution
        TradeMons(gSpecialVar_0x8004, 0);
        gCB2_AfterEvolution = CB2_InGameTrade;
        struct Pokemon *canEvolveMon;
        if (gSpecialVar_0x8004 == PC_MON_CHOSEN)
            canEvolveMon = &gParties[B_TRAINER_OPPONENT_A][TRADEMON_FROM_PC];
        else
            canEvolveMon = &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];
        evoTarget = GetEvolutionTargetSpecies(canEvolveMon, EVO_MODE_TRADE, ITEM_NONE, &gParties[B_TRAINER_OPPONENT_A][0], NULL, CHECK_EVO);
        if (evoTarget != SPECIES_NONE)
        {
            GetEvolutionTargetSpecies(canEvolveMon, EVO_MODE_TRADE, ITEM_NONE, &gParties[B_TRAINER_OPPONENT_A][0], NULL, DO_EVO);
            TradeEvolutionScene(canEvolveMon, evoTarget, sTradeAnim->monSpriteIds[TRADE_PARTNER], gSpecialVar_0x8004);
        }
        sTradeAnim->state++;
        break;
    case STATE_FADE_OUT_END:
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        sTradeAnim->state++;
        break;
    case STATE_WAIT_FADE_OUT_END:
        if (!gPaletteFade.active)
        {
            PlayNewMapMusic(sTradeAnim->cachedMapMusic);
            if (sTradeAnim)
            {
                FreeAllWindowBuffers();
                Free(GetBgTilemapBuffer(3));
                Free(GetBgTilemapBuffer(1));
                Free(GetBgTilemapBuffer(0));
                FreeMonSpritesGfx();
                FREE_AND_SET_NULL(sTradeAnim);
            }
            SetMainCallback2(CB2_ReturnToField);
            BufferInGameTradeMonName();
        }
        break;
    }
    return FALSE;
}

static void SpriteCB_BouncingPokeball(struct Sprite *sprite)
{
    sprite->y += sprite->data[0] / 10;
    sprite->data[5] += sprite->data[1];
    sprite->x = sprite->data[5] / 10;
    if (sprite->y > 0x4c)
    {
        sprite->y = 0x4c;
        sprite->data[0] = -(sprite->data[0] * sprite->data[2]) / 100;
        sprite->data[3] ++;
    }
    if (sprite->x == 0x78)
        sprite->data[1] = 0;
    sprite->data[0] += sprite->data[4];
    if (sprite->data[3] == 4)
    {
        sprite->data[7] = 1;
        sprite->callback = SpriteCallbackDummy;
    }
}

static void SpriteCB_BouncingPokeballDepart(struct Sprite *sprite)
{
    sprite->y2 += sTradeBallVerticalVelocityTable[sprite->data[0]];
    if (sprite->data[0] == 22)
        PlaySE(SE_BALL_BOUNCE_1);
    if (++ sprite->data[0] == 44)
    {
        PlaySE(SE_M_MEGA_KICK);
        sprite->callback = SpriteCB_BouncingPokeballDepartEnd;
        sprite->data[0] = 0;
        BeginNormalPaletteFade(1 << (16 + sprite->oam.paletteNum), -1, 0, 16, RGB_WHITEALPHA);
    }
}

static void SpriteCB_BouncingPokeballDepartEnd(struct Sprite *sprite)
{
    if (sprite->data[1] == 20)
        StartSpriteAffineAnim(sprite, 1);
    if (++ sprite->data[1] > 20)
    {
        sprite->y2 -= sTradeBallVerticalVelocityTable[sprite->data[0]];
        if (++ sprite->data[0] == 23)
        {
            DestroySprite(sprite);
            sTradeAnim->state = STATE_FADE_OUT_TO_GBA_SEND; // Resume the master trade animation
        }
    }
}

static void SpriteCB_BouncingPokeballArrive(struct Sprite *sprite)
{
    if (sprite->data[2] == 0)
    {
        if ((sprite->y += 4) > sprite->data[3])
        {
            sprite->data[2] ++;
            sprite->data[0] = 0x16;
            PlaySE(SE_BALL_BOUNCE_1);
        }
    }
    else
    {
        if (sprite->data[0] == 0x42)
            PlaySE(SE_BALL_BOUNCE_2);
        if (sprite->data[0] == 0x5c)
            PlaySE(SE_BALL_BOUNCE_3);
        if (sprite->data[0] == 0x6b)
            PlaySE(SE_BALL_BOUNCE_4);
        sprite->y2 += sTradeBallVerticalVelocityTable[sprite->data[0]];
        if (++sprite->data[0] == 0x6c)
            sprite->callback = SpriteCallbackDummy;
    }
}

u16 GetInGameTradeSpeciesInfo(void)
{
    const struct InGameTrade *inGameTrade = &sIngameTrades[gSpecialVar_0x8005];
    StringCopy(gStringVar1, GetSpeciesName(inGameTrade->requestedSpecies));
    StringCopy(gStringVar2, GetSpeciesName(inGameTrade->species));
    return inGameTrade->requestedSpecies;
}

static void BufferInGameTradeMonName(void)
{
    u8 nickname[max(32, POKEMON_NAME_BUFFER_SIZE)];
    const struct InGameTrade *inGameTrade = &sIngameTrades[gSpecialVar_0x8005];
    GetMonData(&gParties[B_TRAINER_PLAYER][gSpecialVar_0x8005], MON_DATA_NICKNAME, nickname);
    StringCopy_Nickname(gStringVar1, nickname);
    StringCopy(gStringVar2, GetSpeciesName(inGameTrade->species));
}

static void CreateInGameTradePokemonInternal(u8 whichPlayerMon, u8 whichInGameTrade)
{
    const struct InGameTrade *inGameTrade = &sIngameTrades[whichInGameTrade];
    struct BoxPokemon *boxmon = GetSelectedBoxMonFromPcOrParty();
    u32 level = GetLevelFromBoxMonExp(boxmon);

    struct Mail mail;
    metloc_u8_t metLocation = METLOC_IN_GAME_TRADE;
    u8 mailNum;
    struct Pokemon *pokemon = &gParties[B_TRAINER_OPPONENT_A][0];

    CreateMon(pokemon, inGameTrade->species, level, inGameTrade->personality, OTID_STRUCT_PRESET(inGameTrade->otId));
    GiveMonInitialMoveset(pokemon);

    SetMonData(pokemon, MON_DATA_HP_IV, &inGameTrade->ivs[0]);
    SetMonData(pokemon, MON_DATA_ATK_IV, &inGameTrade->ivs[1]);
    SetMonData(pokemon, MON_DATA_DEF_IV, &inGameTrade->ivs[2]);
    SetMonData(pokemon, MON_DATA_SPEED_IV, &inGameTrade->ivs[3]);
    SetMonData(pokemon, MON_DATA_SPATK_IV, &inGameTrade->ivs[4]);
    SetMonData(pokemon, MON_DATA_SPDEF_IV, &inGameTrade->ivs[5]);
    SetMonData(pokemon, MON_DATA_NICKNAME, inGameTrade->nickname);
    SetMonData(pokemon, MON_DATA_OT_NAME, inGameTrade->otName);
    SetMonData(pokemon, MON_DATA_OT_GENDER, &inGameTrade->otGender);
    SetMonData(pokemon, MON_DATA_ABILITY_NUM, &inGameTrade->abilityNum);
    SetMonData(pokemon, MON_DATA_BEAUTY, &inGameTrade->conditions[1]);
    SetMonData(pokemon, MON_DATA_CUTE, &inGameTrade->conditions[2]);
    SetMonData(pokemon, MON_DATA_COOL, &inGameTrade->conditions[0]);
    SetMonData(pokemon, MON_DATA_SMART, &inGameTrade->conditions[3]);
    SetMonData(pokemon, MON_DATA_TOUGH, &inGameTrade->conditions[4]);
    SetMonData(pokemon, MON_DATA_SHEEN, &inGameTrade->sheen);
    SetMonData(pokemon, MON_DATA_MET_LOCATION, &metLocation);

    mailNum = 0;
    if (inGameTrade->heldItem != ITEM_NONE)
    {
        if (ItemIsMail(inGameTrade->heldItem))
        {
            GetInGameTradeMail(&mail, inGameTrade);
            gTradeMail[0] = mail;
            SetMonData(pokemon, MON_DATA_MAIL, &mailNum);
            SetMonData(pokemon, MON_DATA_HELD_ITEM, &inGameTrade->heldItem);
        }
        else
        {
            SetMonData(pokemon, MON_DATA_HELD_ITEM, &inGameTrade->heldItem);
        }
    }
    CalculateMonStats(&gParties[B_TRAINER_OPPONENT_A][0]);
}

static void GetInGameTradeMail(struct Mail *mail, const struct InGameTrade *trade)
{
    s32 i;

    for (i = 0; i < MAIL_WORDS_COUNT; i++)
        mail->words[i] = sIngameTradeMail[trade->mailNum][i];

    StringCopy(mail->playerName, trade->otName);
    PadNameString(mail->playerName, CHAR_SPACE);

    mail->trainerId[0] = trade->otId >> 24;
    mail->trainerId[1] = trade->otId >> 16;
    mail->trainerId[2] = trade->otId >> 8;
    mail->trainerId[3] = trade->otId;
    mail->species = trade->species;
    mail->itemId = trade->heldItem;
}

enum Species GetTradeSpecies(void)
{
    struct BoxPokemon *boxmon = GetSelectedBoxMonFromPcOrParty();
    if (GetBoxMonData(boxmon, MON_DATA_IS_EGG))
        return SPECIES_NONE;
    enum Species species = GetBoxMonData(boxmon, MON_DATA_SPECIES);
    return species;
}

void CreateInGameTradePokemon(void)
{
    CreateInGameTradePokemonInternal(gSpecialVar_0x8004, gSpecialVar_0x8005);
}

void DoInGameTradeScene(void)
{
    LockPlayerFieldControls();
    CreateTask(Task_InGameTrade, 10);
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
}

static void Task_InGameTrade(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        SetMainCallback2(CB2_InitInGameTrade);
        gFieldCallback = FieldCB_ContinueScriptHandleMusic;
        DestroyTask(taskId);
    }
}

static void CheckPartnersMonForRibbons(void)
{
    u8 i;
    u8 numRibbons = 0;
    for (i = 0; i < (MON_DATA_WORLD_RIBBON - MON_DATA_CHAMPION_RIBBON + 1); i++)
        numRibbons += GetMonData(&gParties[B_TRAINER_OPPONENT_A][gSelectedTradeMonPositions[TRADE_PARTNER] % PARTY_SIZE], MON_DATA_CHAMPION_RIBBON + i);

    if (numRibbons != 0)
        FlagSet(FLAG_SYS_RIBBON_GET);
}

void LoadTradeAnimGfx(void)
{
    TradeAnimInit_LoadGfx();
}

void DrawTextOnTradeWindow(u8 windowId, const u8 *str, u8 speed)
{
    FillWindowPixelBuffer(windowId, PIXEL_FILL(15));
    sTradeAnim->textColors[0] = TEXT_DYNAMIC_COLOR_6;
    sTradeAnim->textColors[1] = TEXT_COLOR_WHITE;
    sTradeAnim->textColors[2] = TEXT_COLOR_GREEN;
    AddTextPrinterParameterized4(windowId, FONT_NORMAL, 0, 2, 0, 0, sTradeAnim->textColors, speed, str);
    CopyWindowToVram(windowId, COPYWIN_FULL);
}

static void Task_AnimateWirelessSignal(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    u16 paletteIdx = sWirelessSignalAnimParams[tIdx][0] * 16;

    if (!tSignalComingBack)
    {
        if (paletteIdx == 256)
            LoadPalette(sWirelessSignalNone_Pal, BG_PLTT_ID(3), PLTT_SIZE_4BPP);
        else
            LoadPalette(&sWirelessSignalSend_Pal[paletteIdx], BG_PLTT_ID(3), PLTT_SIZE_4BPP);
    }
    else
    {
        if (paletteIdx == 256)
            LoadPalette(sWirelessSignalNone_Pal, BG_PLTT_ID(3), PLTT_SIZE_4BPP);
        else
            LoadPalette(&sWirelessSignalRecv_Pal[paletteIdx], BG_PLTT_ID(3), PLTT_SIZE_4BPP);
    }

    if (sWirelessSignalAnimParams[tIdx][0] == 0 && tCounter == 0)
        PlaySE(SE_M_HEAL_BELL);

    if (tCounter == sWirelessSignalAnimParams[tIdx][1])
    {
        tIdx++;
        tCounter = 0;
        if (sWirelessSignalAnimParams[tIdx][1] == 0xFF)
        {
            DestroyTask(taskId);
        }
    }
    else
    {
        tCounter++;
    }
}

#undef tIdx
#undef tCounter
#undef tSignalComingBack

static void Task_OpenCenterWhiteColumn(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    if (data[0] == 0)
    {
        sTradeAnim->wirelessWinLeft = sTradeAnim->wirelessWinRight = DISPLAY_WIDTH / 2;
        sTradeAnim->wirelessWinTop = 0;
        sTradeAnim->wirelessWinBottom = DISPLAY_HEIGHT;
        SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON);
        SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_OBJ);
        SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG0 |
                                    WININ_WIN0_BG1 |
                                    WININ_WIN0_OBJ);
    }

    SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE2(sTradeAnim->wirelessWinLeft, sTradeAnim->wirelessWinRight));
    SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE2(sTradeAnim->wirelessWinTop, sTradeAnim->wirelessWinBottom));

    data[0]++;
    sTradeAnim->wirelessWinLeft -= 5;
    sTradeAnim->wirelessWinRight += 5;

    if (sTradeAnim->wirelessWinLeft < 80)
        DestroyTask(taskId);
}

static void Task_CloseCenterWhiteColumn(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    if (data[0] == 0)
    {
        sTradeAnim->wirelessWinLeft = 80;
        sTradeAnim->wirelessWinRight = DISPLAY_WIDTH - 80;
        SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_OBJ);
        SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG0 |
                                    WININ_WIN0_BG1 |
                                    WININ_WIN0_OBJ);
    }

    SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE2(sTradeAnim->wirelessWinLeft, sTradeAnim->wirelessWinRight));
    SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE2(sTradeAnim->wirelessWinTop, sTradeAnim->wirelessWinBottom));

    if (sTradeAnim->wirelessWinLeft != DISPLAY_WIDTH / 2)
    {
        data[0]++;
        sTradeAnim->wirelessWinLeft += 5;
        sTradeAnim->wirelessWinRight -= 5;

        if (sTradeAnim->wirelessWinLeft > DISPLAY_WIDTH / 2 - 5)
            BlendPalettes(0x8, 0, RGB_WHITEALPHA);
    }
    else
    {
        ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON);
        DestroyTask(taskId);
    }
}
