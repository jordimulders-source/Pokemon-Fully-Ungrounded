#include "global.h"
#include "test/battle.h"

// FU: Demolition (signature Bibuilder), Foundation en de evolutie van Bibarel.

SINGLE_BATTLE_TEST("Demolition gains 30 power per dam layer and tears the dam down")
{
    s16 damage[4];
    GIVEN {
        ASSUME(GetMovePower(MOVE_DEMOLITION) == 60);
        ASSUME(GetMoveType(MOVE_DEMOLITION) == TYPE_WATER);
        PLAYER(SPECIES_BIBUILDER) { Ability(ABILITY_UNAWARE); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(2000); MaxHP(2000); }
    } WHEN {
        TURN { MOVE(player, MOVE_DEMOLITION); }
        TURN { MOVE(player, MOVE_BEAVER_DAM); }
        TURN { MOVE(player, MOVE_DEMOLITION); }
        TURN { MOVE(player, MOVE_BEAVER_DAM); }
        TURN { MOVE(player, MOVE_BEAVER_DAM); }
        TURN { MOVE(player, MOVE_BEAVER_DAM); }
        TURN { MOVE(player, MOVE_DEMOLITION); }
        TURN { MOVE(player, MOVE_DEMOLITION); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &damage[0]);
        NOT MESSAGE("Bibuilder tore down its own dam!");
        HP_BAR(opponent, captureDamage: &damage[1]);
        MESSAGE("Bibuilder tore down its own dam!");
        HP_BAR(opponent, captureDamage: &damage[2]);
        MESSAGE("Bibuilder tore down its own dam!");
        HP_BAR(opponent, captureDamage: &damage[3]);
    } THEN {
        EXPECT_MUL_EQ(damage[0], Q_4_12(1.5), damage[1]);
        EXPECT_MUL_EQ(damage[0], Q_4_12(2.5), damage[2]);
        EXPECT_EQ(damage[0], damage[3]);
        EXPECT_EQ(player->statStages[STAT_DEF], DEFAULT_STAT_STAGE);
        EXPECT_EQ(player->statStages[STAT_SPDEF], DEFAULT_STAT_STAGE);
    }
}

SINGLE_BATTLE_TEST("Demolition: no flood when Bibuilder faints after tearing down its dam")
{
    GIVEN {
        PLAYER(SPECIES_BIBUILDER) { Ability(ABILITY_FOUNDATION); HP(1); Speed(10); }
        PLAYER(SPECIES_WYNAUT) { Speed(10); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(1); }
    } WHEN {
        TURN { MOVE(player, MOVE_DEMOLITION); MOVE(opponent, MOVE_TACKLE); SEND_OUT(player, 1); }
    } SCENE {
        MESSAGE("Bibuilder tore down its own dam!");
        MESSAGE("Bibuilder fainted!");
        NOT MESSAGE("With no one to keep it up, Bibuilder's dam burst!");
    }
}

SINGLE_BATTLE_TEST("Demolition ignores plain Stockpile layers")
{
    GIVEN {
        PLAYER(SPECIES_BIBUILDER) { Ability(ABILITY_UNAWARE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_STOCKPILE); }
        TURN { MOVE(player, MOVE_DEMOLITION); }
    } SCENE {
        NOT MESSAGE("Bibuilder tore down its own dam!");
    } THEN {
        EXPECT_EQ(player->statStages[STAT_DEF], DEFAULT_STAT_STAGE + 1);
    }
}

SINGLE_BATTLE_TEST("Foundation lays the first dam layer on every entry")
{
    GIVEN {
        PLAYER(SPECIES_BIBUILDER) { Ability(ABILITY_FOUNDATION); }
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { SWITCH(player, 1); }
        TURN { SWITCH(player, 0); }
        TURN { MOVE(player, MOVE_BEAVER_DAM); }
    } SCENE {
        ABILITY_POPUP(player, ABILITY_FOUNDATION);
        MESSAGE("Bibuilder already laid the first layer of its dam! (1/3)");
        ABILITY_POPUP(player, ABILITY_FOUNDATION);
        MESSAGE("Bibuilder added a layer to its dam! (2/3)");
    } THEN {
        EXPECT_EQ(player->statStages[STAT_DEF], DEFAULT_STAT_STAGE + 2);
        EXPECT_EQ(player->statStages[STAT_SPDEF], DEFAULT_STAT_STAGE + 2);
        EXPECT(player->volatiles.stockpileDef == 2);
    }
}

SINGLE_BATTLE_TEST("Foundation: the dam bursts when Bibuilder faints without having used a move")
{
    GIVEN {
        PLAYER(SPECIES_BIBUILDER) { Ability(ABILITY_FOUNDATION); HP(1); }
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_TACKLE); SEND_OUT(player, 1); }
    } SCENE {
        MESSAGE("With no one to keep it up, Bibuilder's dam burst!");
        HP_BAR(opponent);
    }
}

AI_SINGLE_BATTLE_TEST("AI uses Demolition with a dam")
{
    GIVEN {
        AI_FLAGS(AI_FLAG_CHECK_BAD_MOVE | AI_FLAG_TRY_TO_FAINT | AI_FLAG_CHECK_VIABILITY | AI_FLAG_OMNISCIENT);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_BIBUILDER) { Ability(ABILITY_FOUNDATION); Moves(MOVE_DEMOLITION, MOVE_TACKLE); }
    } WHEN {
        TURN { EXPECT_MOVE(opponent, MOVE_DEMOLITION); }
    }
}
