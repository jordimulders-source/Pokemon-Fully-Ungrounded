#include "global.h"
#include "test/battle.h"

// Dimensional Warp = Trick Room bij binnenkomst; de tekst noemt wie de ability heeft.

SINGLE_BATTLE_TEST("Dimensional Warp names the Pokemon with the ability on a switch-in")
{
    GIVEN {
        PLAYER(SPECIES_SINGULORD);
        OPPONENT(SPECIES_MOONKEY);
        OPPONENT(SPECIES_BEHEEYEM) { Ability(ABILITY_DIMENSIONAL_WARP); }
    } WHEN {
        TURN { MOVE(player, MOVE_CELEBRATE); MOVE(opponent, MOVE_CELEBRATE); }
        TURN { SWITCH(opponent, 1); MOVE(player, MOVE_CELEBRATE); }
    } SCENE {
        ABILITY_POPUP(opponent, ABILITY_DIMENSIONAL_WARP);
        MESSAGE("The opposing Beheeyem twisted the dimensions!");
    } THEN {
        EXPECT(gFieldStatuses & STATUS_FIELD_TRICK_ROOM);
    }
}

SINGLE_BATTLE_TEST("Dimensional Warp names the Pokemon with the ability after a faint")
{
    GIVEN {
        PLAYER(SPECIES_SINGULORD);
        OPPONENT(SPECIES_MOONKEY) { HP(1); }
        OPPONENT(SPECIES_BEHEEYEM) { Ability(ABILITY_DIMENSIONAL_WARP); }
    } WHEN {
        TURN { MOVE(player, MOVE_DRAGON_PULSE); SEND_OUT(opponent, 1); }
    } SCENE {
        ABILITY_POPUP(opponent, ABILITY_DIMENSIONAL_WARP);
        MESSAGE("The opposing Beheeyem twisted the dimensions!");
    }
}

SINGLE_BATTLE_TEST("Dimensional Warp keeps the attacker when it is dragged in by Dragon Tail")
{
    GIVEN {
        PLAYER(SPECIES_SINGULORD) { Item(ITEM_LIFE_ORB); }
        OPPONENT(SPECIES_MOONKEY);
        OPPONENT(SPECIES_BEHEEYEM) { Ability(ABILITY_DIMENSIONAL_WARP); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_CELEBRATE); MOVE(player, MOVE_DRAGON_TAIL); }
    } SCENE {
        ABILITY_POPUP(opponent, ABILITY_DIMENSIONAL_WARP);
        MESSAGE("The opposing Beheeyem twisted the dimensions!");
    } THEN {
        EXPECT_LT(player->hp, player->maxHP); // Life Orb kost de aanvaller HP
        EXPECT_EQ(opponent->hp, opponent->maxHP);
        EXPECT(gBattleStruct->savedAttackerCount == 0);
    }
}
