#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: signature moves Totality (Solclipse), Crimson Moon (Lunacrim) en Hero Dive (Ledinaut) (Jordi, 20 dec).

TEST("Cosmic 3: Totality, Crimson Moon en Hero Dive zijn Cosmic met de afgesproken kracht, accuracy en categorie")
{
    static const struct { u16 move; u8 power; u8 accuracy; u8 category; u8 pp; } sMoves[] =
    {
        { MOVE_TOTALITY,      0,   0, DAMAGE_CATEGORY_STATUS,   10 },
        { MOVE_CRIMSON_MOON, 90, 100, DAMAGE_CATEGORY_SPECIAL,  10 },
        { MOVE_HERO_DIVE,   100, 100, DAMAGE_CATEGORY_PHYSICAL, 10 },
    };
    u32 i;
    for (i = 0; i < ARRAY_COUNT(sMoves); i++)
    {
        EXPECT_EQ(GetMoveType(sMoves[i].move), TYPE_COSMIC);
        EXPECT_EQ(GetMovePower(sMoves[i].move), sMoves[i].power);
        EXPECT_EQ(GetMoveAccuracy(sMoves[i].move), sMoves[i].accuracy);
        EXPECT_EQ(GetMoveCategory(sMoves[i].move), sMoves[i].category);
        EXPECT_EQ(GetMovePP(sMoves[i].move), sMoves[i].pp);
        EXPECT_EQ(GetMovePriority(sMoves[i].move), 0);
    }
    EXPECT(MoveMakesContact(MOVE_HERO_DIVE));
}

// --- Totality ---

SINGLE_BATTLE_TEST("Totality: supereffectieve treffers op de eigen kant tellen als neutraal", s16 damage)
{
    enum Move move;
    PARAMETRIZE { move = MOVE_CELEBRATE; }
    PARAMETRIZE { move = MOVE_TOTALITY; }
    GIVEN {
        ASSUME(GetMoveEffect(MOVE_TOTALITY) == EFFECT_TOTALITY);
        ASSUME(GetMoveType(MOVE_SKY_UPPERCUT) == TYPE_FIGHTING);
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, move); MOVE(opponent, MOVE_SKY_UPPERCUT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, move, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SKY_UPPERCUT, opponent);
        HP_BAR(player, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[1].damage, Q_4_12(2.0), results[0].damage);
    }
}

SINGLE_BATTLE_TEST("Totality: geen 'super effective'-bericht en eigen startbericht")
{
    GIVEN {
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_TOTALITY); MOVE(opponent, MOVE_SKY_UPPERCUT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TOTALITY, player);
        MESSAGE("A corona shields your side!");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SKY_UPPERCUT, opponent);
        HP_BAR(player);
        NOT MESSAGE("It's super effective!");
    }
}

SINGLE_BATTLE_TEST("Totality: blijft staan na een wissel")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_TOTALITY); }
        TURN { SWITCH(player, 1); MOVE(opponent, MOVE_SKY_UPPERCUT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TOTALITY, player);
        SWITCH_OUT_MESSAGE("Wobbuffet");
        SEND_IN_MESSAGE("Wynaut");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SKY_UPPERCUT, opponent);
        HP_BAR(player);
        NOT MESSAGE("It's super effective!");
    }
}

SINGLE_BATTLE_TEST("Totality: loopt na 5 beurten af met een eigen bericht")
{
    GIVEN {
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_TOTALITY); }
        TURN { }
        TURN { }
        TURN { }
        TURN { MOVE(opponent, MOVE_SKY_UPPERCUT); }
        TURN { MOVE(opponent, MOVE_SKY_UPPERCUT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TOTALITY, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SKY_UPPERCUT, opponent);
        NOT MESSAGE("It's super effective!");
        MESSAGE("The eclipse over your side has passed!");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SKY_UPPERCUT, opponent);
        MESSAGE("It's super effective!");
    }
}

SINGLE_BATTLE_TEST("Totality: Brick Break haalt het weg")
{
    GIVEN {
        ASSUME(GetMoveType(MOVE_BRICK_BREAK) == TYPE_FIGHTING);
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_TOTALITY); }
        TURN { MOVE(opponent, MOVE_BRICK_BREAK); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TOTALITY, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_BRICK_BREAK, opponent);
        MESSAGE("Your side's Totality wore off!");
        HP_BAR(player);
        MESSAGE("It's super effective!");
    }
}

SINGLE_BATTLE_TEST("Totality: Infiltrator gaat er doorheen")
{
    GIVEN {
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_NINJASK) { Ability(ABILITY_INFILTRATOR); }
    } WHEN {
        TURN { MOVE(player, MOVE_TOTALITY); MOVE(opponent, MOVE_SKY_UPPERCUT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TOTALITY, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SKY_UPPERCUT, opponent);
        MESSAGE("It's super effective!");
    }
}

SINGLE_BATTLE_TEST("Totality: faalt als het al actief is")
{
    GIVEN {
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_TOTALITY); }
        TURN { MOVE(player, MOVE_TOTALITY); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TOTALITY, player);
        MESSAGE("Wynaut used Totality!");
        MESSAGE("But it failed!");
    }
}

// --- Crimson Moon ---

SINGLE_BATTLE_TEST("Crimson Moon: de gebruiker heelt de helft van de schade")
{
    s16 damage;
    s16 healed;
    GIVEN {
        ASSUME(MoveHasAdditionalEffect(MOVE_CRIMSON_MOON, MOVE_EFFECT_ABSORB));
        PLAYER(SPECIES_WOBBUFFET) { HP(1); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_CRIMSON_MOON); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CRIMSON_MOON, player);
        HP_BAR(opponent, captureDamage: &damage);
        HP_BAR(player, captureDamage: &healed);
    } THEN {
        EXPECT_MUL_EQ(damage, Q_4_12(-0.5), healed);
    }
}

TEST("Crimson Moon: 's nachts sterker, net als de maankant van Eclipse")
{
    EXPECT_EQ(GetMoveEffect(MOVE_CRIMSON_MOON), EFFECT_CRIMSON_MOON);
    EXPECT(IsEclipseTimeBoosted(FALSE, TIME_NIGHT));
    EXPECT(!IsEclipseTimeBoosted(FALSE, TIME_DAY));
}

// --- Hero Dive ---

SINGLE_BATTLE_TEST("Hero Dive: gaat eerst als het doelwit onder 1/3 HP zit, anders niet")
{
    u32 hp;
    PARAMETRIZE { hp = 1000; }
    PARAMETRIZE { hp = 333; }
    GIVEN {
        ASSUME(GetMoveEffect(MOVE_HERO_DIVE) == EFFECT_HERO_DIVE);
        PLAYER(SPECIES_WOBBUFFET) { Speed(1); Moves(MOVE_HERO_DIVE); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); MaxHP(1000); HP(hp); Moves(MOVE_CELEBRATE); }
    } WHEN {
        TURN { MOVE(player, MOVE_HERO_DIVE); MOVE(opponent, MOVE_CELEBRATE); }
    } SCENE {
        if (hp == 333)
        {
            ANIMATION(ANIM_TYPE_MOVE, MOVE_HERO_DIVE, player);
            ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
        }
        else
        {
            ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
            ANIMATION(ANIM_TYPE_MOVE, MOVE_HERO_DIVE, player);
        }
    }
}

SINGLE_BATTLE_TEST("Hero Dive: precies 1/3 HP is niet genoeg")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Speed(1); Moves(MOVE_HERO_DIVE); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); MaxHP(900); HP(300); Moves(MOVE_CELEBRATE); }
    } WHEN {
        TURN { MOVE(player, MOVE_HERO_DIVE); MOVE(opponent, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_HERO_DIVE, player);
    }
}
