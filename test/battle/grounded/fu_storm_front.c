#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Storm Front, signature van Altaria (regional) (Jordi, 22 dec).

TEST("Storm Front: Dragon, special, 80 power, 100 acc, 10 PP")
{
    EXPECT_EQ(GetMoveType(MOVE_STORM_FRONT), TYPE_DRAGON);
    EXPECT_EQ(GetMovePower(MOVE_STORM_FRONT), 80);
    EXPECT_EQ(GetMoveAccuracy(MOVE_STORM_FRONT), 100);
    EXPECT_EQ(GetMovePP(MOVE_STORM_FRONT), 10);
    EXPECT_EQ(GetMoveCategory(MOVE_STORM_FRONT), DAMAGE_CATEGORY_SPECIAL);
}

SINGLE_BATTLE_TEST("Storm Front deals damage and then starts rain, also after a KO")
{
    u32 hp;
    PARAMETRIZE { hp = 400; }
    PARAMETRIZE { hp = 1; }
    GIVEN {
        PLAYER(SPECIES_ALTARIA_REGIONAL) { Speed(20); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(hp); MaxHP(400); Speed(10); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(10); }
    } WHEN {
        if (hp == 1)
            TURN { MOVE(player, MOVE_STORM_FRONT); SEND_OUT(opponent, 1); }
        else
            TURN { MOVE(player, MOVE_STORM_FRONT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_STORM_FRONT, player);
        HP_BAR(opponent);
        MESSAGE("It started to rain!");
    } THEN {
        EXPECT(gBattleWeather & B_WEATHER_RAIN);
    }
}
