#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Poliwag-lijn (regional) (Jordi, 22 dec): ability Cinnabar en signature move Quicksilver.

SINGLE_BATTLE_TEST("Cinnabar badly poisons an attacker that hits with a Fire move, contact or not")
{
    enum Move move;
    PARAMETRIZE { move = MOVE_EMBER; }
    PARAMETRIZE { move = MOVE_FIRE_PUNCH; }
    GIVEN {
        ASSUME(GetMoveType(MOVE_EMBER) == TYPE_FIRE);
        ASSUME(GetMoveType(MOVE_FIRE_PUNCH) == TYPE_FIRE);
        PLAYER(SPECIES_POLIWRATH_REGIONAL) { Ability(ABILITY_CINNABAR); HP(500); MaxHP(500); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, move, secondaryEffect: FALSE); }
    } SCENE {
        HP_BAR(player);
        ABILITY_POPUP(player, ABILITY_CINNABAR);
        STATUS_ICON(opponent, badPoison: TRUE);
    }
}

SINGLE_BATTLE_TEST("Cinnabar does not trigger on other types, status moves or a Substitute")
{
    enum Move move;
    PARAMETRIZE { move = MOVE_SCRATCH; }
    PARAMETRIZE { move = MOVE_WILL_O_WISP; }
    PARAMETRIZE { move = MOVE_EMBER; }
    GIVEN {
        ASSUME(GetMoveType(MOVE_SCRATCH) == TYPE_NORMAL);
        PLAYER(SPECIES_POLIWRATH_REGIONAL) { Ability(ABILITY_CINNABAR); HP(500); MaxHP(500); Speed(2); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(1); Attack(1); SpAttack(1); }
    } WHEN {
        TURN { MOVE(player, move == MOVE_EMBER ? MOVE_SUBSTITUTE : MOVE_CELEBRATE); MOVE(opponent, move, secondaryEffect: FALSE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, move, opponent);
        NONE_OF {
            ABILITY_POPUP(player, ABILITY_CINNABAR);
            STATUS_ICON(opponent, badPoison: TRUE);
        }
    }
}

SINGLE_BATTLE_TEST("Cinnabar cannot poison Poison- or Steel-type attackers")
{
    enum Species species;
    PARAMETRIZE { species = SPECIES_CROAGUNK; }
    PARAMETRIZE { species = SPECIES_MAGNEMITE; }
    GIVEN {
        PLAYER(SPECIES_POLIWRATH_REGIONAL) { Ability(ABILITY_CINNABAR); HP(500); MaxHP(500); }
        OPPONENT(species);
    } WHEN {
        TURN { MOVE(opponent, MOVE_EMBER, secondaryEffect: FALSE); }
    } SCENE {
        HP_BAR(player);
        NOT STATUS_ICON(opponent, badPoison: TRUE);
    }
}

SINGLE_BATTLE_TEST("Quicksilver: Poison, physical, 40 power, 100 acc, 20 PP, punch, goes first")
{
    GIVEN {
        PLAYER(SPECIES_POLIWRATH_REGIONAL) { Speed(1); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); }
    } WHEN {
        TURN { MOVE(player, MOVE_QUICKSILVER); MOVE(opponent, MOVE_SCRATCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_QUICKSILVER, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRATCH, opponent);
    } THEN {
        EXPECT_EQ(GetMoveType(MOVE_QUICKSILVER), TYPE_POISON);
        EXPECT_EQ(GetMovePower(MOVE_QUICKSILVER), 40);
        EXPECT_EQ(GetMoveAccuracy(MOVE_QUICKSILVER), 100);
        EXPECT_EQ(GetMovePP(MOVE_QUICKSILVER), 20);
        EXPECT_EQ(GetMoveCategory(MOVE_QUICKSILVER), DAMAGE_CATEGORY_PHYSICAL);
        EXPECT(IsPunchingMove(MOVE_QUICKSILVER));
    }
}
