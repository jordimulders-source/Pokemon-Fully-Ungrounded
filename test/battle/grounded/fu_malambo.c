#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Malambo, signature Ludicolo (gaucho) (Jordi, 22 dec: "Alles overnemen").

TEST("Malambo: Ground, physical, 80 power, 100 acc, 10 PP, dance")
{
    EXPECT_EQ(GetMoveType(MOVE_MALAMBO), TYPE_GROUND);
    EXPECT_EQ(GetMovePower(MOVE_MALAMBO), 80);
    EXPECT_EQ(GetMoveAccuracy(MOVE_MALAMBO), 100);
    EXPECT_EQ(GetMovePP(MOVE_MALAMBO), 10);
    EXPECT_EQ(GetMoveCategory(MOVE_MALAMBO), DAMAGE_CATEGORY_PHYSICAL);
    EXPECT(IsDanceMove(MOVE_MALAMBO));
}

SINGLE_BATTLE_TEST("Malambo raises the user's Speed by one stage")
{
    GIVEN {
        PLAYER(SPECIES_LUDICOLO_GAUCHO) { Ability(ABILITY_INTIMIDATE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_MALAMBO); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_MALAMBO, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + 1);
    }
}

DOUBLE_BATTLE_TEST("Malambo is copied by Dancer")
{
    GIVEN {
        PLAYER(SPECIES_LUDICOLO_GAUCHO) { Ability(ABILITY_INTIMIDATE); }
        PLAYER(SPECIES_LUDICOLO_GAUCHO) { Ability(ABILITY_DANCER); }
        OPPONENT(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_MALAMBO, target: opponentLeft); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_MALAMBO, playerLeft);
        ABILITY_POPUP(playerRight, ABILITY_DANCER);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_MALAMBO, playerRight);
    } THEN {
        EXPECT_EQ(playerRight->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + 1);
    }
}
