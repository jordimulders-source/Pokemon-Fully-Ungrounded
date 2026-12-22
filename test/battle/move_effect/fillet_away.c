#include "global.h"
#include "test/battle.h"

ASSUMPTIONS
{
    ASSUME(GetMoveEffect(MOVE_FILLET_AWAY) == EFFECT_STAT_CHANGE_HALF_HP);
}

SINGLE_BATTLE_TEST("Fillet Away cuts the user's HP in half")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY);
        OPPONENT(SPECIES_MOONKEY);
    } WHEN {
        TURN { MOVE(player, MOVE_FILLET_AWAY); }
    } SCENE {
        s32 maxHP = GetMonData(&PLAYER_PARTY[0], MON_DATA_MAX_HP);
        HP_BAR(player, hp: maxHP / 2);
    }
}

SINGLE_BATTLE_TEST("Fillet Away sharply raises Attack, Sp. Atk, and Speed")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY);
        OPPONENT(SPECIES_MOONKEY);
    } WHEN {
        TURN { MOVE(player, MOVE_FILLET_AWAY); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FILLET_AWAY, player);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
        MESSAGE("Moonkey's Attack rose sharply!");
        MESSAGE("Moonkey's Sp. Atk rose sharply!");
        MESSAGE("Moonkey's Speed rose sharply!");
        HP_BAR(player);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE + 2);
        EXPECT_EQ(player->statStages[STAT_SPATK], DEFAULT_STAT_STAGE + 2);
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + 2);
    }
}

SINGLE_BATTLE_TEST("Fillet Away fails if user's current HP is half or less than half its maximum")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY) { MaxHP(100); HP(50); }
        OPPONENT(SPECIES_MOONKEY);
    } WHEN {
        TURN { MOVE(player, MOVE_FILLET_AWAY); }
    } SCENE {
        MESSAGE("But it failed!");
        NONE_OF {
            ANIMATION(ANIM_TYPE_MOVE, MOVE_FILLET_AWAY, player);
            ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
            HP_BAR(player);
        }
    }
}

SINGLE_BATTLE_TEST("Fillet Away's HP cost doesn't trigger effects that trigger on damage taken")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY) { Item(ITEM_AIR_BALLOON); }
        OPPONENT(SPECIES_MOONKEY);
    } WHEN {
        TURN { MOVE(player, MOVE_FILLET_AWAY); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FILLET_AWAY, player);
        MESSAGE("Moonkey's Attack rose sharply!");
        MESSAGE("Moonkey's Sp. Atk rose sharply!");
        MESSAGE("Moonkey's Speed rose sharply!");
        NOT MESSAGE("Moonkey's Air Balloon popped!");
    }
}

SINGLE_BATTLE_TEST("Fillet Away fails if the user's Attack, Sp. Atk and Speed are all maxed out")
{
    GIVEN {
        PLAYER(SPECIES_BIBAREL) { Ability(ABILITY_SIMPLE); MaxHP(300); HP(300); }
        OPPONENT(SPECIES_MOONKEY);
    } WHEN {
        for (u32 j = 0; j < 2; j++)
        {
            TURN { MOVE(player, MOVE_FILLET_AWAY); }
            TURN { MOVE(player, MOVE_RECOVER); }
        }
        TURN { MOVE(player, MOVE_FILLET_AWAY); }
    } SCENE {
        for (u32 j = 0; j < 2; j++)
            ANIMATION(ANIM_TYPE_MOVE, MOVE_FILLET_AWAY, player);
        NOT ANIMATION(ANIM_TYPE_MOVE, MOVE_FILLET_AWAY, player);
        MESSAGE("But it failed!");
    } THEN {
        EXPECT_EQ(player->hp, player->maxHP);
        EXPECT_EQ(player->statStages[STAT_ATK], MAX_STAT_STAGE);
        EXPECT_EQ(player->statStages[STAT_SPATK], MAX_STAT_STAGE);
        EXPECT_EQ(player->statStages[STAT_SPEED], MAX_STAT_STAGE);
    }
}
