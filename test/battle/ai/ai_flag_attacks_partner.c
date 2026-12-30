#include "global.h"
#include "test/battle.h"
#include "battle_ai_util.h"

// De verwachte keuzes zijn berekend op deze waarden, los van de base stats die Zigzagoon in dit project heeft
#define ZIGZAGOON_STAT(base, level) ((base) * 2 * (level) / 100 + 5)
#define ZIGZAGOON_STATS(level) \
    MaxHP(ZIGZAGOON_STAT(38, level) + (level) + 5); HP(ZIGZAGOON_STAT(38, level) + (level) + 5); \
    Attack(ZIGZAGOON_STAT(30, level)); Defense(ZIGZAGOON_STAT(41, level)); \
    SpAttack(ZIGZAGOON_STAT(30, level)); SpDefense(ZIGZAGOON_STAT(41, level))

AI_DOUBLE_BATTLE_TEST("AI_FLAG_ATTACKS_PARTNER is willing to kill either the partner or the player")
{
    ASSUME(GetMoveTarget(MOVE_EARTHQUAKE) == TARGET_FOES_AND_ALLY);

    enum Move move;
    u32 level;

    PARAMETRIZE { move = MOVE_BRUTAL_SWING; level = 1; }
    PARAMETRIZE { move = MOVE_MIGHTY_CLEAVE; level = 1; }
    PARAMETRIZE { move = MOVE_BRUTAL_SWING; level = 100; }
    PARAMETRIZE { move = MOVE_MIGHTY_CLEAVE; level = 100; }
    PARAMETRIZE { move = MOVE_BRUTAL_SWING; level = 50; }
    PARAMETRIZE { move = MOVE_MIGHTY_CLEAVE; level = 50; }

    GIVEN {
        ASSUME(GetMovePower(MOVE_OVERDRIVE) == 80);
        ASSUME(GetMovePower(MOVE_BRUTAL_SWING) == 60);
        ASSUME(GetMovePower(MOVE_MIGHTY_CLEAVE) == 95);
        AI_FLAGS(AI_FLAG_CHECK_BAD_MOVE | AI_FLAG_CHECK_VIABILITY | AI_FLAG_TRY_TO_FAINT | AI_FLAG_ATTACKS_PARTNER);
        PLAYER(SPECIES_ZIGZAGOON) { Level(50); ZIGZAGOON_STATS(50); }
        PLAYER(SPECIES_ZIGZAGOON) { Level(16); ZIGZAGOON_STATS(16); }
        OPPONENT(SPECIES_ZIGZAGOON) { Level(50); ZIGZAGOON_STATS(50); Moves(move, MOVE_OVERDRIVE, MOVE_TACKLE); }
        OPPONENT(SPECIES_ZIGZAGOON) { Level(level); ZIGZAGOON_STATS(level); Moves(MOVE_CELEBRATE); }
    } WHEN {
        TURN {
            if (move == MOVE_MIGHTY_CLEAVE)
            {
                if (level == 1)
                    EXPECT_MOVE(opponentLeft, move, target: opponentRight);
                else
                    EXPECT_MOVE(opponentLeft, move, target: playerRight);
            }
            else
            {
                if (level == 1 || AI_FLAG_ATTACKS_PARTNER_FOCUSES_PARTNER)
                    EXPECT_MOVE(opponentLeft, move);
                else
                    EXPECT_MOVE(opponentLeft, MOVE_OVERDRIVE);
            }
        }
    }
}

AI_DOUBLE_BATTLE_TEST("AI_FLAG_ATTACKS_PARTNER steps on its ally's weather")
{
    u32 weather1, move1, weather2, move2;

    PARAMETRIZE { weather1 = MOVE_SUNNY_DAY; move1 = MOVE_SOLAR_BEAM; weather2 = MOVE_RAIN_DANCE; move2 = MOVE_THUNDER; }
    PARAMETRIZE { weather1 = MOVE_RAIN_DANCE; move1 = MOVE_THUNDER; weather2 = MOVE_SUNNY_DAY; move2 = MOVE_SOLAR_BEAM; }

    GIVEN {
        AI_FLAGS(AI_FLAG_CHECK_BAD_MOVE | AI_FLAG_CHECK_VIABILITY | AI_FLAG_TRY_TO_FAINT | AI_FLAG_ATTACKS_PARTNER);
        PLAYER(SPECIES_MOONKEY) { Speed(50); }
        PLAYER(SPECIES_MOONKEY) { Speed(50); }
        OPPONENT(SPECIES_MOONKEY) { Speed(75); Moves(weather1, move1, MOVE_HEADBUTT); }
        OPPONENT(SPECIES_MOONKEY) { Speed(100); Moves(weather2, move2, MOVE_HEADBUTT); }
    } WHEN {
        TURN {
            EXPECT_MOVE(opponentLeft, weather1);
            EXPECT_MOVE(opponentRight, weather2);
        }
        TURN {
            EXPECT_MOVE(opponentLeft, move1);
            EXPECT_MOVE(opponentRight, weather2);
        }
    }
}
