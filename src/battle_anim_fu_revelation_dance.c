// FU: Revelation Dance kleurt mee met het type van de move (Jordi, 22 dec: "kleur Revelation Dance per type").
// Laadt de drie paletten van de animatie vooraf en zet hun tinten om naar de typekleur: licht blijft licht, donker blijft
// donker. Normal houdt het gewone geel. Aangeroepen bovenaan gBattleAnimMove_RevelationDance.
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "battle_anim_fu_revelation_dance.h"
#include "palette.h"
#include "sprite.h"
#include "constants/battle_anim.h"
#include "constants/rgb.h"

static const u16 sFuRevelationPalTags[] = { ANIM_TAG_ORBS, ANIM_TAG_JAGGED_MUSIC_NOTE, ANIM_TAG_SMALL_EMBER };

static u32 FuRevelationTypeColor(enum Type type)
{
    switch (type)
    {
    // de gewone typekleuren hiervan zijn te donker of te flets op de zwarte achtergrond
    case TYPE_FIRE:    return RGB(31, 13, 4);
    case TYPE_ELECTRIC: return RGB(31, 24, 2);
    case TYPE_GRASS:   return RGB(8, 25, 7);
    case TYPE_WATER:   return RGB(6, 15, 31);
    case TYPE_PSYCHIC: return RGB(31, 12, 20);
    case TYPE_GHOST:   return RGB(17, 10, 26);
    case TYPE_DARK:    return RGB(15, 9, 13);
    default:           return gTypesInfo[type].teraTypeRGBValue;
    }
}

static u32 FuRevelationLight(u16 color)
{
    return GET_R(color) * 3 + GET_G(color) * 5 + GET_B(color);
}

// pos 0-64: van een donkere versie van de typekleur (0) via de typekleur (40) naar halverwege wit (64); lichter en de bollen lijken allemaal wit
static u32 FuRevelationChannel(u32 c, u32 pos)
{
    if (pos < 40)
        return (c * (40 + pos)) / 80;
    return c + ((31 - c) * (pos - 40)) / 48;
}

void AnimTask_FuRevelationDanceColor(u8 taskId)
{
    enum Type type = GetBattleMoveType(gCurrentMove);

    if (!gMain.inBattle || type == TYPE_NORMAL || type == TYPE_NONE || type == TYPE_MYSTERY)
    {
        DestroyAnimVisualTask(taskId);
        return;
    }

    u32 color = FuRevelationTypeColor(type);
    for (u32 i = 0; i < ARRAY_COUNT(sFuRevelationPalTags); i++)
    {
        u32 slot, offset, j, light, min = 9 * 31, max = 0;

        if (!TryLoadPal(sFuRevelationPalTags[i]) || (slot = IndexOfSpritePaletteTag(sFuRevelationPalTags[i])) == 0xFF)
            continue;
        offset = OBJ_PLTT_ID(slot);
        for (j = 1; j < 16; j++)
        {
            light = FuRevelationLight(gPlttBufferUnfaded[offset + j]);
            min = min(min, light);
            max = max(max, light);
        }
        if (max == min)
            continue;
        for (j = 1; j < 16; j++)
        {
            u32 pos = (FuRevelationLight(gPlttBufferUnfaded[offset + j]) - min) * 64 / (max - min);

            gPlttBufferUnfaded[offset + j] = gPlttBufferFaded[offset + j] = RGB(FuRevelationChannel(GET_R(color), pos),
                FuRevelationChannel(GET_G(color), pos), FuRevelationChannel(GET_B(color), pos));
        }
    }
    DestroyAnimVisualTask(taskId);
}
