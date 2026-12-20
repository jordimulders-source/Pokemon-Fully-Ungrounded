#include "global.h"
#include "test/battle.h"

// FU: Share the Loot (Vigiloot)
ASSUMPTIONS
{
    ASSUME(GetMoveEffect(MOVE_SHARE_THE_LOOT) == EFFECT_SHARE_THE_LOOT);
}

SINGLE_BATTLE_TEST("Share the Loot knocks off the item and heals the weakest benched teammate")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(400); HP(300); }
        PLAYER(SPECIES_WYNAUT) { MaxHP(200); HP(40); }
        OPPONENT(SPECIES_WOBBUFFET) { Item(ITEM_LEFTOVERS); }
    } WHEN {
        TURN { MOVE(player, MOVE_SHARE_THE_LOOT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SHARE_THE_LOOT, player);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_ITEM_KNOCKOFF, opponent);
        MESSAGE("Wobbuffet knocked off the opposing Wobbuffet's Leftovers!");
        MESSAGE("Wynaut got a share of the loot!");
    } THEN {
        EXPECT(opponent->item == ITEM_NONE);
        EXPECT_EQ(GetMonData(&gPlayerParty[1], MON_DATA_HP), 90);
    }
}

SINGLE_BATTLE_TEST("Share the Loot heals the user if it is the weakest")
{
    s16 heal;
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(400); HP(100); }
        PLAYER(SPECIES_WYNAUT) { MaxHP(200); HP(150); }
        OPPONENT(SPECIES_WOBBUFFET) { Item(ITEM_LEFTOVERS); }
    } WHEN {
        TURN { MOVE(player, MOVE_SHARE_THE_LOOT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_ITEM_KNOCKOFF, opponent);
        HP_BAR(player, captureDamage: &heal);
        MESSAGE("Wobbuffet got a share of the loot!");
    } THEN {
        EXPECT_EQ(heal, -100);
    }
}

SINGLE_BATTLE_TEST("Share the Loot heals no one if the foe has no item")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { MaxHP(400); HP(100); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SHARE_THE_LOOT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SHARE_THE_LOOT, player);
        NOT MESSAGE("Wobbuffet got a share of the loot!");
    }
}
