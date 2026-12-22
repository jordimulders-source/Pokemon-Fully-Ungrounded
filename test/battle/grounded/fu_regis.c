#include "global.h"
#include "test/battle.h"

// FU: Regiaqua (Maelstrom, Crush Depth) en Regicosmo (Celestial Body, Alignment).

SINGLE_BATTLE_TEST("Maelstrom traps attackers that make contact in a vortex")
{
    enum Move move;
    PARAMETRIZE { move = MOVE_SCRATCH; }
    PARAMETRIZE { move = MOVE_SWIFT; }
    GIVEN {
        ASSUME(MoveMakesContact(MOVE_SCRATCH));
        ASSUME(!MoveMakesContact(MOVE_SWIFT));
        PLAYER(SPECIES_REGIAQUA) { Ability(ABILITY_MAELSTROM); }
        OPPONENT(SPECIES_WOBBUFFET) { MaxHP(400); HP(400); }
    } WHEN {
        TURN { MOVE(opponent, move); }
    } SCENE {
        if (move == MOVE_SCRATCH) {
            ABILITY_POPUP(player, ABILITY_MAELSTROM);
            MESSAGE("The opposing Wobbuffet became trapped in the vortex!");
            HP_BAR(opponent, damage: 50);
        } else {
            NOT ABILITY_POPUP(player, ABILITY_MAELSTROM);
        }
    } THEN {
        EXPECT(opponent->volatiles.wrapped == (move == MOVE_SCRATCH));
    }
}

SINGLE_BATTLE_TEST("Maelstrom does not activate on an already trapped foe")
{
    GIVEN {
        PLAYER(SPECIES_REGIAQUA) { Ability(ABILITY_MAELSTROM); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_WHIRLPOOL); MOVE(opponent, MOVE_SCRATCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_WHIRLPOOL, player);
        NOT ABILITY_POPUP(player, ABILITY_MAELSTROM);
    }
}

SINGLE_BATTLE_TEST("Celestial Body halves contact damage only", s16 damage)
{
    enum Move move;
    enum Ability ability;
    PARAMETRIZE { move = MOVE_SCRATCH; ability = ABILITY_CLEAR_BODY; }
    PARAMETRIZE { move = MOVE_SCRATCH; ability = ABILITY_CELESTIAL_BODY; }
    PARAMETRIZE { move = MOVE_TRI_ATTACK; ability = ABILITY_CLEAR_BODY; }
    PARAMETRIZE { move = MOVE_TRI_ATTACK; ability = ABILITY_CELESTIAL_BODY; }
    GIVEN {
        PLAYER(SPECIES_REGICOSMO) { Ability(ability); }
        OPPONENT(SPECIES_MEWTWO);
    } WHEN {
        TURN { MOVE(opponent, move); }
    } SCENE {
        HP_BAR(player, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(0.5), results[1].damage);
        EXPECT_EQ(results[2].damage, results[3].damage);
    }
}

SINGLE_BATTLE_TEST("Crush Depth always lowers Defense")
{
    GIVEN {
        PLAYER(SPECIES_REGIAQUA);
        OPPONENT(SPECIES_WOBBUFFET) { MaxHP(999); HP(999); }
    } WHEN {
        TURN { MOVE(player, MOVE_CRUSH_DEPTH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CRUSH_DEPTH, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, opponent);
    } THEN {
        EXPECT_EQ(opponent->statStages[STAT_DEF], DEFAULT_STAT_STAGE - 1);
    }
}

SINGLE_BATTLE_TEST("Alignment hits two turns after it is used")
{
    GIVEN {
        PLAYER(SPECIES_REGICOSMO);
        OPPONENT(SPECIES_WOBBUFFET) { MaxHP(999); HP(999); }
    } WHEN {
        TURN { MOVE(player, MOVE_ALIGNMENT); }
        TURN { }
        TURN { }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ALIGNMENT, player);
        MESSAGE("The planets began to align!");
        MESSAGE("The planets are aligned!");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ALIGNMENT, player);
        HP_BAR(opponent);
    }
}
