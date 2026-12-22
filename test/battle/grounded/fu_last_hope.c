#include "global.h"
#include "test/battle.h"

// FU: Last Hope (Ledinaut) = Attack +1 bij binnenkomst als een teamgenoot deze of de vorige beurt is uitgeschakeld.

SINGLE_BATTLE_TEST("Last Hope raises Attack when replacing a fainted teammate")
{
    GIVEN {
        PLAYER(SPECIES_WYNAUT) { HP(1); }
        PLAYER(SPECIES_LEDINAUT) { Ability(ABILITY_LAST_HOPE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SCRATCH); SEND_OUT(player, 1); }
    } SCENE {
        ABILITY_POPUP(player, ABILITY_LAST_HOPE);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE + 1);
    }
}

SINGLE_BATTLE_TEST("Last Hope raises Attack for the opponent's side too")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WYNAUT) { HP(1); }
        OPPONENT(SPECIES_LEDINAUT) { Ability(ABILITY_LAST_HOPE); }
    } WHEN {
        TURN { MOVE(player, MOVE_SCRATCH); SEND_OUT(opponent, 1); }
    } SCENE {
        ABILITY_POPUP(opponent, ABILITY_LAST_HOPE);
    } THEN {
        EXPECT_EQ(opponent->statStages[STAT_ATK], DEFAULT_STAT_STAGE + 1);
    }
}

SINGLE_BATTLE_TEST("Last Hope doesn't activate on a normal switch or when only a foe fainted")
{
    bool32 foeFaints;
    PARAMETRIZE { foeFaints = FALSE; }
    PARAMETRIZE { foeFaints = TRUE; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_LEDINAUT) { Ability(ABILITY_LAST_HOPE); }
        OPPONENT(SPECIES_WYNAUT) { HP(1); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        if (foeFaints)
            TURN { MOVE(player, MOVE_SCRATCH); SEND_OUT(opponent, 1); }
        TURN { SWITCH(player, 1); }
    } SCENE {
        NOT ABILITY_POPUP(player, ABILITY_LAST_HOPE);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE);
    }
}

SINGLE_BATTLE_TEST("Last Hope works on a switch the turn after a teammate fainted, but not later")
{
    u32 wait;
    PARAMETRIZE { wait = 0; }
    PARAMETRIZE { wait = 1; }
    GIVEN {
        PLAYER(SPECIES_WYNAUT) { HP(1); }
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_LEDINAUT) { Ability(ABILITY_LAST_HOPE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SCRATCH); SEND_OUT(player, 1); }
        if (wait)
            TURN {}
        TURN { SWITCH(player, 2); }
    } THEN {
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE + (wait ? 0 : 1));
    }
}
