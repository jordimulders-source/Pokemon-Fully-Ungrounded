#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Pick a Card, signature van Alakazam (regional) (Jordi, 22 dec: "alle 4 de kaarten hebben een
// ander side effect naast de damage").

SINGLE_BATTLE_TEST("Pick a Card adds the effect of the drawn suit and always deals the same damage", s16 damage)
{
    u32 card;
    PARAMETRIZE { card = PICKED_CARD_HEARTS; }
    PARAMETRIZE { card = PICKED_CARD_SPADES; }
    PARAMETRIZE { card = PICKED_CARD_CLUBS; }
    PARAMETRIZE { card = PICKED_CARD_DIAMONDS; }
    GIVEN {
        ASSUME(GetMoveType(MOVE_PICK_A_CARD) == TYPE_DARK);
        ASSUME(GetMovePower(MOVE_PICK_A_CARD) == 90);
        ASSUME(GetMoveCategory(MOVE_PICK_A_CARD) == DAMAGE_CATEGORY_SPECIAL);
        PLAYER(SPECIES_ALAKAZAM_REGIONAL) { Speed(20); HP(10); MaxHP(400); }
        OPPONENT(SPECIES_BLISSEY) { Speed(10); }
    } WHEN {
        TURN { MOVE(player, MOVE_PICK_A_CARD, WITH_RNG(RNG_PICK_A_CARD, card)); MOVE(opponent, MOVE_CELEBRATE, WITH_RNG(RNG_CONFUSION, FALSE)); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_PICK_A_CARD, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
        if (card == PICKED_CARD_HEARTS)
        {
            HP_BAR(player);
            ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
        }
        else if (card == PICKED_CARD_SPADES)
        {
            NONE_OF {
                HP_BAR(player);
                ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
            }
        }
        else
        {
            NOT HP_BAR(player);
            ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
        }
    } THEN {
        EXPECT((opponent->volatiles.confusionTimer != 0) == (card == PICKED_CARD_CLUBS));
        EXPECT_EQ(opponent->statStages[STAT_SPDEF], card == PICKED_CARD_DIAMONDS ? DEFAULT_STAT_STAGE - 1 : DEFAULT_STAT_STAGE);
    } FINALLY {
        EXPECT_EQ(results[0].damage, results[1].damage);
        EXPECT_EQ(results[0].damage, results[2].damage);
        EXPECT_EQ(results[0].damage, results[3].damage);
    }
}

SINGLE_BATTLE_TEST("Pick a Card: Shield Dust blocks every suit except hearts")
{
    u32 card;
    PARAMETRIZE { card = PICKED_CARD_HEARTS; }
    PARAMETRIZE { card = PICKED_CARD_SPADES; }
    PARAMETRIZE { card = PICKED_CARD_CLUBS; }
    PARAMETRIZE { card = PICKED_CARD_DIAMONDS; }
    GIVEN {
        PLAYER(SPECIES_ALAKAZAM_REGIONAL) { Speed(20); HP(10); MaxHP(400); }
        OPPONENT(SPECIES_BLISSEY) { Ability(ABILITY_SHIELD_DUST); Speed(10); }
    } WHEN {
        TURN { MOVE(player, MOVE_PICK_A_CARD, WITH_RNG(RNG_PICK_A_CARD, card)); MOVE(opponent, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_PICK_A_CARD, player);
        HP_BAR(opponent);
        if (card == PICKED_CARD_HEARTS)
            HP_BAR(player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
    } THEN {
        EXPECT(opponent->volatiles.confusionTimer == 0);
        EXPECT_EQ(opponent->statStages[STAT_SPDEF], DEFAULT_STAT_STAGE);
    }
}

SINGLE_BATTLE_TEST("Pick a Card: hearts also heals after a KO, the other suits do nothing extra")
{
    u32 card;
    PARAMETRIZE { card = PICKED_CARD_HEARTS; }
    PARAMETRIZE { card = PICKED_CARD_SPADES; }
    PARAMETRIZE { card = PICKED_CARD_CLUBS; }
    PARAMETRIZE { card = PICKED_CARD_DIAMONDS; }
    GIVEN {
        PLAYER(SPECIES_ALAKAZAM_REGIONAL) { Speed(20); HP(10); MaxHP(400); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(20); Speed(10); }
        OPPONENT(SPECIES_BLISSEY) { Speed(10); }
    } WHEN {
        TURN { MOVE(player, MOVE_PICK_A_CARD, WITH_RNG(RNG_PICK_A_CARD, card)); SEND_OUT(opponent, 1); }
    } SCENE {
        HP_BAR(opponent, hp: 0);
        if (card == PICKED_CARD_HEARTS)
            HP_BAR(player);
        MESSAGE("The opposing Wobbuffet fainted!");
    } THEN {
        EXPECT_EQ(player->hp, card == PICKED_CARD_HEARTS ? 20 : 10);
        EXPECT_EQ(opponent->statStages[STAT_SPDEF], DEFAULT_STAT_STAGE);
    }
}
