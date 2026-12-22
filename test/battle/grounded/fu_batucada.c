#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Batucada, signature Hitmongroove (Jordi, 21 dec: "batucada goed").

TEST("Batucada: Ground, physical, 75 power, 100 acc, 10 PP, sound")
{
    EXPECT_EQ(GetMoveType(MOVE_BATUCADA), TYPE_GROUND);
    EXPECT_EQ(GetMovePower(MOVE_BATUCADA), 75);
    EXPECT_EQ(GetMoveAccuracy(MOVE_BATUCADA), 100);
    EXPECT_EQ(GetMovePP(MOVE_BATUCADA), 10);
    EXPECT_EQ(GetMoveCategory(MOVE_BATUCADA), DAMAGE_CATEGORY_PHYSICAL);
    EXPECT(IsSoundMove(MOVE_BATUCADA));
}

DOUBLE_BATTLE_TEST("Batucada hits both foes, not the ally, and raises Rhythmic's Speed once")
{
    GIVEN {
        PLAYER(SPECIES_HITMONGROOVE) { Ability(ABILITY_RHYTHMIC); }
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_BATUCADA); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_BATUCADA, playerLeft);
        HP_BAR(opponentLeft);
        HP_BAR(opponentRight);
        NOT HP_BAR(playerRight);
        ABILITY_POPUP(playerLeft, ABILITY_RHYTHMIC);
    } THEN {
        EXPECT_EQ(playerLeft->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + 1);
    }
}
