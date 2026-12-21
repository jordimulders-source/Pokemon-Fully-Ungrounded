#include "global.h"
#include "test/battle.h"

// FU: Ill Omen (Bootoo) = moves van tegenstanders krijgen geen bijeffecten.

SINGLE_BATTLE_TEST("Ill Omen prevents the foe's secondary effects on Bootoo")
{
    GIVEN {
        PLAYER(SPECIES_BOOTOO) { Ability(ABILITY_ILL_OMEN); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_NUZZLE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_NUZZLE, opponent);
        NOT STATUS_ICON(player, paralysis: TRUE);
    }
}

SINGLE_BATTLE_TEST("Ill Omen prevents the foe's secondary self-boosts")
{
    GIVEN {
        PLAYER(SPECIES_BOOTOO) { Ability(ABILITY_ILL_OMEN); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_FLAME_CHARGE); }
    } THEN {
        EXPECT_EQ(opponent->statStages[STAT_SPEED], DEFAULT_STAT_STAGE);
    }
}

SINGLE_BATTLE_TEST("Ill Omen does not block primary effects or Bootoo's own secondary effects")
{
    GIVEN {
        PLAYER(SPECIES_BOOTOO) { Ability(ABILITY_ILL_OMEN); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_FLAME_CHARGE); MOVE(opponent, MOVE_OVERHEAT); }
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + 1);
        EXPECT_EQ(opponent->statStages[STAT_SPATK], DEFAULT_STAT_STAGE - 2);
    }
}
