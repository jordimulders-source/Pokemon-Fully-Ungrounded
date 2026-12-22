#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_bg.h"
#include "battle_gfx_sfx_util.h"
#include "battle_main.h"
#include "battle_message.h"
#include "battle_util2.h"
#include "bg.h"
#include "fu_opening_shots.h"
#include "gpu_regs.h"
#include "m4a.h"
#include "main.h"
#include "malloc.h"
#include "move.h"
#include "palette.h"
#include "pokemon.h"
#include "scanline_effect.h"
#include "sprite.h"
#include "string_util.h"
#include "task.h"
#include "text.h"
#include "trainer_util.h"
#include "window.h"
#include "constants/battle_anim.h"
#include "constants/songs.h"

// Fully Ungrounded: battle shots in de opening (src/data/fu_opening.h). Een echt gevechtsbeeld (achtergrond, tekstvak, twee Pokémon)
// zonder gevechtsmotor: alleen wat een aanvalsanimatie nodig heeft. De animatie zelf is precies die uit het gevecht.

static EWRAM_DATA struct Pokemon sSavedMon = {0};   // de eigen party staat er al (het opslagbestand is dan geladen)
static EWRAM_DATA u8 sSavedCount = 0;
static EWRAM_DATA bool8 sActive = FALSE;

static void MakeMon(struct Pokemon *mon, enum Species species)
{
    CreateMon(mon, species, 70, 0x5F5F5F00, OTID_STRUCT_PRESET(0x12345678));
}

void FuShots_Start(void)
{
    if (sActive)
        return;
    sSavedMon = gParties[B_TRAINER_PLAYER][0];
    sSavedCount = gPartiesCount[B_TRAINER_PLAYER];
    gBattleTypeFlags = 0;
    gBattlersCount = 2;
    gBattlerPositions[0] = B_POSITION_PLAYER_LEFT;
    gBattlerPositions[1] = B_POSITION_OPPONENT_LEFT;
    gBattlerPartyIndexes[0] = gBattlerPartyIndexes[1] = 0;
    gAbsentBattlerFlags = (1 << 2) | (1 << 3);
    gFieldStatuses = 0;
    gBattleWeather = 0;
    memset(&gFieldTimers, 0, sizeof(gFieldTimers));
    memset(gBattleMons, 0, sizeof(gBattleMons));
    memset(&gBattleScripting, 0, sizeof(gBattleScripting));
    AllocateBattleResources();
    AllocateBattleSpritesData();
    AllocateMonSpritesGfx();
    gMain.inBattle = TRUE;
    sActive = TRUE;
}

static void Tick(void)
{
    if (gAnimScriptActive)
        gAnimScriptCallback();
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

// alles in één keer; het beeld staat dan op forced blank (wit): dat is de flits tussen twee shots
void FuShots_Load(const struct FuShot *shot)
{
    u32 i;
    enum BattlerId attacker = shot->fromFoe;

    SetVBlankCallback(VBlankCB_OpeningKeys);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_FORCED_BLANK);
    ScanlineEffect_Stop();
    ScanlineEffect_Clear();
    CpuFill32(0, (void *)VRAM, VRAM_SIZE);
    SetGpuReg(REG_OFFSET_MOSAIC, 0);
    SetGpuReg(REG_OFFSET_WIN0H, 0);
    SetGpuReg(REG_OFFSET_WIN0V, 0);
    SetGpuReg(REG_OFFSET_WIN1H, 0);
    SetGpuReg(REG_OFFSET_WIN1V, 0);
    SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_ALL | WININ_WIN1_ALL);
    SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_ALL | WINOUT_WINOBJ_ALL);
    gBattle_BG0_X = gBattle_BG0_Y = gBattle_BG1_X = gBattle_BG1_Y = 0;
    gBattle_BG2_X = gBattle_BG2_Y = gBattle_BG3_X = gBattle_BG3_Y = 0;
    gBattle_WIN0H = gBattle_WIN0V = gBattle_WIN1H = gBattle_WIN1V = 0;
    ResetPaletteFade();
    ResetSpriteData();
    ResetTasks();
    FreeAllSpritePalettes();
    gReservedSpritePaletteCount = MAX_BATTLERS_COUNT;
    ClearBattleAnimationVars();
    FreeAllWindowBuffers();
    memset(gBattleSpritesDataPtr->battlerData, 0, sizeof(struct BattleSpriteInfo) * MAX_BATTLERS_COUNT);
    gBattleEnvironment = shot->environment;
    InitBattleBgsVideo();
    SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_FORCED_BLANK);
    LoadBattleTextboxAndBackground();
    for (i = 0; i < 4; i++)
        ShowBg(i);
    SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_FORCED_BLANK);

    MakeMon(&gParties[B_TRAINER_PLAYER][0], shot->fromFoe ? shot->target : shot->user);
    MakeMon(&gParties[B_TRAINER_OPPONENT_A][0], shot->fromFoe ? shot->user : shot->target);
    CreateInvisibleSprite(SpriteCallbackDummy);   // sprite 0: de healthboxen die er niet zijn (hun nummers staan op 0)
    memset(gHealthboxSpriteIds, 0, sizeof(gHealthboxSpriteIds));
    memset(gBattlerSpriteIds, MAX_SPRITES, sizeof(gBattlerSpriteIds));   // geen partners
    for (i = 0; i < 2; i++)
    {
        struct Pokemon *mon = GetBattlerMon(i);
        enum Species species = GetMonData(mon, MON_DATA_SPECIES);
        struct Sprite *sprite;

        gBattleMons[i].species = species;
        gBattleMons[i].level = 70;
        gBattleMons[i].maxHP = gBattleMons[i].hp = 200;
        BattleLoadMonSpriteGfx(mon, i);
        SetMultiuseSpriteTemplateToPokemon(species, GetBattlerPosition(i));
        gBattlerSpriteIds[i] = CreateSprite(&gMultiuseSpriteTemplate, GetBattlerSpriteCoord(i, BATTLER_COORD_X_2),
                                            GetBattlerSpriteDefault_Y(i), GetBattlerSpriteSubpriority(i));
        sprite = &gSprites[gBattlerSpriteIds[i]];
        sprite->data[0] = i;
        sprite->data[2] = species;
        sprite->oam.paletteNum = i;
        sprite->callback = SpriteCallbackDummy;
        StartSpriteAnim(sprite, 0);
    }
    StringCopy(gDisplayedStringBattle, GetSpeciesName(shot->user));
    StringAppend(gDisplayedStringBattle, COMPOUND_STRING(" used\n"));
    StringAppend(gDisplayedStringBattle, GetMoveName(shot->move));
    StringAppend(gDisplayedStringBattle, COMPOUND_STRING("!"));
    BattlePutTextOnWindow(gDisplayedStringBattle, B_WIN_MSG);

    gBattlerAttacker = gBattleAnimAttacker = attacker;
    gBattlerTarget = gBattleAnimTarget = attacker ^ 1;
    gCurrentMove = gChosenMove = shot->move;
    LaunchBattleAnimation(ANIM_TYPE_MOVE, shot->move);
    for (i = 0; i < shot->skip; i++)   // de aanloop, onder de flits
        Tick();
}

static void VBlankCB_Shot(void)
{
    VBlankCB_OpeningKeys();
    VBlankCB_Battle();
}

void FuShots_Show(void)
{
    SetVBlankCallback(VBlankCB_Shot);
    ClearGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_FORCED_BLANK);
}

void FuShots_Frame(void)
{
    RunTextPrinters();
    Tick();
}

void FuShots_End(void)
{
    if (!sActive)
        return;
    SetVBlankCallback(NULL);
    ScanlineEffect_Stop();
    ResetTasks();
    ResetSpriteData();
    FreeAllSpritePalettes();
    gReservedSpritePaletteCount = 0;
    ClearBattleAnimationVars();
    FreeAllWindowBuffers();
    FreeMonSpritesGfx();
    FreeBattleSpritesData();
    FreeBattleResources();
    ZeroEnemyPartyMons();
    gParties[B_TRAINER_PLAYER][0] = sSavedMon;
    gPartiesCount[B_TRAINER_PLAYER] = sSavedCount;
    gAbsentBattlerFlags = 0;
    gBattlersCount = 0;
    gMain.inBattle = FALSE;
    m4aMPlayVolumeControl(&gMPlayInfo_BGM, TRACKS_ALL, 256);
    sActive = FALSE;
}
