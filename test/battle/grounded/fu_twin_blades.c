#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Twin Blades, signature Kudoro (Jordi, 21 dec).

TEST("Twin Blades: Steel, physical, 90 power, 100 acc, 15 PP, high crit, slicing")
{
    EXPECT_EQ(GetMoveType(MOVE_TWIN_BLADES), TYPE_STEEL);
    EXPECT_EQ(GetMovePower(MOVE_TWIN_BLADES), 90);
    EXPECT_EQ(GetMoveAccuracy(MOVE_TWIN_BLADES), 100);
    EXPECT_EQ(GetMovePP(MOVE_TWIN_BLADES), 15);
    EXPECT_EQ(GetMoveCategory(MOVE_TWIN_BLADES), DAMAGE_CATEGORY_PHYSICAL);
    EXPECT_EQ(GetMoveCriticalHitStage(MOVE_TWIN_BLADES), 1);
    EXPECT(IsSlicingMove(MOVE_TWIN_BLADES));
}
