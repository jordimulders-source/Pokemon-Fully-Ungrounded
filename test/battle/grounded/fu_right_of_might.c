#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Right of Might, ability van Blasphlamous (Jordi, 21 dec): Sp. Atk +1 na een KO.

SINGLE_BATTLE_TEST("Right of Might raises Sp. Atk by one stage after a KO")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Ability(ABILITY_RIGHT_OF_MIGHT); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(1); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_CALAMITY); SEND_OUT(opponent, 1); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CALAMITY, player);
        MESSAGE("The opposing Wobbuffet fainted!");
        ABILITY_POPUP(player, ABILITY_RIGHT_OF_MIGHT);
        MESSAGE("Wobbuffet's Sp. Atk rose!");
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPATK], DEFAULT_STAT_STAGE + 1);
    }
}
