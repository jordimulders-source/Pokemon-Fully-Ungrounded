#include "global.h"
#include "test/battle.h"

ASSUMPTIONS {
    ASSUME(GetMoveType(MOVE_POUND) == TYPE_NORMAL);
    ASSUME(GetMoveType(MOVE_ROCK_THROW) == TYPE_ROCK);
    ASSUME(GetMoveType(MOVE_WATER_GUN) == TYPE_WATER);
    ASSUME(GetMoveType(MOVE_KARATE_CHOP) == TYPE_FIGHTING);
}

SINGLE_BATTLE_TEST("Effectiveness strings are correct in Single Battles")
{
    enum Move move;
    PARAMETRIZE { move = MOVE_POUND; } // It's mostly ineffective…
    PARAMETRIZE { move = MOVE_ROCK_THROW; } // It's not very effective…
    PARAMETRIZE { move = MOVE_WATER_GUN; } // It's super effective!
    PARAMETRIZE { move = MOVE_KARATE_CHOP; } // It's extremely effective!
    GIVEN {
        PLAYER(SPECIES_BASTIODON);
        OPPONENT(SPECIES_BASTIODON);
    } WHEN {
        TURN { MOVE(player, move); MOVE(opponent, move); }
    } SCENE {
        switch (move)
        {
            case MOVE_POUND:
                MESSAGE("It's mostly ineffective…");
                break;
            case MOVE_ROCK_THROW:
                MESSAGE("It's not very effective…");
                break;
            case MOVE_WATER_GUN:
                MESSAGE("It's super effective!");
                break;
            case MOVE_KARATE_CHOP:
                MESSAGE("It's extremely effective!");
                break;
            default:
                break;
        }
    }
}

DOUBLE_BATTLE_TEST("Effectiveness strings are correct in Double Battles")
{
    enum Move move;
    PARAMETRIZE { move = MOVE_BOOMBURST; } // It's mostly ineffective…
    PARAMETRIZE { move = MOVE_SYNCHRONOISE; } // It's not very effective…
    PARAMETRIZE { move = MOVE_SURF; } // It's super effective!
    PARAMETRIZE { move = MOVE_EARTHQUAKE; } // It's extremely effective!
    GIVEN {
        ASSUME(GetMoveTarget(move) == TARGET_FOES_AND_ALLY);
        PLAYER(SPECIES_BASTIODON) { Attack(1); SpAttack(1); }
        PLAYER(SPECIES_BASTIODON) { Attack(1); SpAttack(1); }
        OPPONENT(SPECIES_BASTIODON) { Attack(1); SpAttack(1); }
        OPPONENT(SPECIES_BASTIODON) { Attack(1); SpAttack(1); }
    } WHEN {
        TURN { MOVE(playerLeft, move); MOVE(opponentLeft, move); }
    } SCENE {
        switch (move)
        {
            case MOVE_BOOMBURST:
                MESSAGE("It's mostly ineffective on the opposing Bastiodon and Bastiodon.");
                MESSAGE("It's mostly ineffective on Bastiodon and Bastiodon.");
                break;
            case MOVE_SYNCHRONOISE:
                MESSAGE("It's not very effective on the opposing Bastiodon and Bastiodon.");
                MESSAGE("It's not very effective on Bastiodon and Bastiodon.");
                break;
            case MOVE_SURF:
                MESSAGE("It's super effective on the opposing Bastiodon and Bastiodon!");
                MESSAGE("It's super effective on Bastiodon and Bastiodon!");
                break;
            case MOVE_EARTHQUAKE:
                MESSAGE("It's extremely effective on the opposing Bastiodon and Bastiodon!");
                MESSAGE("It's extremely effective on Bastiodon and Bastiodon!");
                break;
            default:
                break;
        }
    }
}
