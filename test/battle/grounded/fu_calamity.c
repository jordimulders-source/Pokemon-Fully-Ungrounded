#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Calamity, signature Blasphlamous (Jordi, 21 dec).

TEST("Calamity: Fire, special, 90 power, 100 acc, 10 PP")
{
    EXPECT_EQ(GetMoveType(MOVE_CALAMITY), TYPE_FIRE);
    EXPECT_EQ(GetMovePower(MOVE_CALAMITY), 90);
    EXPECT_EQ(GetMoveAccuracy(MOVE_CALAMITY), 100);
    EXPECT_EQ(GetMovePP(MOVE_CALAMITY), 10);
    EXPECT_EQ(GetMoveCategory(MOVE_CALAMITY), DAMAGE_CATEGORY_SPECIAL);
}
