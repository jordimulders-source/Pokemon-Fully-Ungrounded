#include "global.h"
#include "test/battle.h"

ASSUMPTIONS
{
    ASSUME(GetMoveEffect(MOVE_FLY) == EFFECT_SEMI_INVULNERABLE);
    ASSUME(GetTwoTurnMoveSemiInvulnerability(MOVE_FLY) == STATE_ON_AIR);
    ASSUME(GetMoveEffect(MOVE_DIG) == EFFECT_SEMI_INVULNERABLE);
    ASSUME(GetTwoTurnMoveSemiInvulnerability(MOVE_DIG) == STATE_UNDERGROUND);
    ASSUME(GetMoveEffect(MOVE_BOUNCE) == EFFECT_SEMI_INVULNERABLE);
    ASSUME(GetTwoTurnMoveSemiInvulnerability(MOVE_BOUNCE) == STATE_ON_AIR);
    ASSUME(GetMoveEffect(MOVE_DIVE) == EFFECT_SEMI_INVULNERABLE);
    ASSUME(GetTwoTurnMoveSemiInvulnerability(MOVE_DIVE) == STATE_UNDERWATER);
    ASSUME(GetMoveEffect(MOVE_PHANTOM_FORCE) == EFFECT_SEMI_INVULNERABLE);
    ASSUME(GetTwoTurnMoveSemiInvulnerability(MOVE_PHANTOM_FORCE) == STATE_PHANTOM_FORCE);
    ASSUME(GetMoveEffect(MOVE_SHADOW_FORCE) == EFFECT_SEMI_INVULNERABLE);
    ASSUME(GetTwoTurnMoveSemiInvulnerability(MOVE_SHADOW_FORCE) == STATE_PHANTOM_FORCE);
}

SINGLE_BATTLE_TEST("Semi-invulnerable moves make the user semi-invulnerable turn 1, then strike turn 2")
{
    enum Move move;

    PARAMETRIZE { move = MOVE_FLY; }
    PARAMETRIZE { move = MOVE_DIG; }
    PARAMETRIZE { move = MOVE_BOUNCE; }
    PARAMETRIZE { move = MOVE_DIVE; }
    PARAMETRIZE { move = MOVE_PHANTOM_FORCE; }
    PARAMETRIZE { move = MOVE_SHADOW_FORCE; }

    GIVEN {
        PLAYER(SPECIES_MOONKEY);
        OPPONENT(SPECIES_MOONKEY);
    } WHEN {
        TURN { MOVE(player, move); MOVE(opponent, MOVE_AERIAL_ACE); }
        TURN { SKIP_TURN(player); }
    } SCENE {
        // Charging turn
        if (B_UPDATED_MOVE_DATA >= GEN_5)
        {
            switch (move)
            {
                case MOVE_FLY:
                    NOT MESSAGE("Moonkey flew up high!");
                    MESSAGE("Moonkey used Fly!");
                    break;
                case MOVE_DIG:
                    NOT MESSAGE("Moonkey dug a hole!");
                    MESSAGE("Moonkey used Dig!");
                    break;
                case MOVE_BOUNCE:
                    NOT MESSAGE("Moonkey sprang up!");
                    MESSAGE("Moonkey used Bounce!");
                    break;
                case MOVE_DIVE:
                    NOT MESSAGE("Moonkey hid underwater!");
                    MESSAGE("Moonkey used Dive!");
                    break;
                case MOVE_PHANTOM_FORCE:
                    NOT MESSAGE("Moonkey vanished instantly!");
                    MESSAGE("Moonkey used Phantom Force!");
                    break;
                case MOVE_SHADOW_FORCE:
                    NOT MESSAGE("Moonkey vanished instantly!");
                    MESSAGE("Moonkey used Shadow Force!");
                    break;
                default:
                    break;
            }
        } else {
            ANIMATION(ANIM_TYPE_MOVE, move, player);
        }
        if (B_UPDATED_MOVE_DATA < GEN_5)
        {
            switch (move)
            {
                case MOVE_FLY:
                    MESSAGE("Moonkey flew up high!");
                    break;
                case MOVE_DIG:
                    MESSAGE("Moonkey dug a hole!");
                    break;
                case MOVE_BOUNCE:
                    MESSAGE("Moonkey sprang up!");
                    break;
                case MOVE_DIVE:
                    MESSAGE("Moonkey hid underwater!");
                    break;
                case MOVE_PHANTOM_FORCE:
                case MOVE_SHADOW_FORCE:
                    MESSAGE("Moonkey vanished instantly!");
                    break;
                default:
                    break;
            }
        }
        else
            ANIMATION(ANIM_TYPE_MOVE, move, player);

        // Aerial Ace cannot miss unless the target is semi-invulnerable
        MESSAGE("The opposing Moonkey used Aerial Ace!");
        MESSAGE("Moonkey avoided the attack!");
        // Attack turn
        switch (move)
        {
            case MOVE_FLY:
                MESSAGE("Moonkey used Fly!");
                break;
            case MOVE_DIG:
                MESSAGE("Moonkey used Dig!");
                break;
            case MOVE_BOUNCE:
                MESSAGE("Moonkey used Bounce!");
                break;
            case MOVE_DIVE:
                MESSAGE("Moonkey used Dive!");
                break;
            case MOVE_PHANTOM_FORCE:
                MESSAGE("Moonkey used Phantom Force!");
                break;
            case MOVE_SHADOW_FORCE:
                MESSAGE("Moonkey used Shadow Force!");
                break;
            default:
                break;
        }
        ANIMATION(ANIM_TYPE_MOVE, move, player);
        HP_BAR(opponent);
    }
}

SINGLE_BATTLE_TEST("Semi-invulnerable moves don't need to charge with Power Herb")
{
    enum Move move;

    PARAMETRIZE { move = MOVE_FLY; }
    PARAMETRIZE { move = MOVE_DIG; }
    PARAMETRIZE { move = MOVE_BOUNCE; }
    PARAMETRIZE { move = MOVE_DIVE; }
    PARAMETRIZE { move = MOVE_PHANTOM_FORCE; }
    PARAMETRIZE { move = MOVE_SHADOW_FORCE; }

    GIVEN {
        ASSUME(GetItemHoldEffect(ITEM_POWER_HERB) == HOLD_EFFECT_POWER_HERB);
        PLAYER(SPECIES_MOONKEY) { Item(ITEM_POWER_HERB); }
        OPPONENT(SPECIES_MOONKEY);
    } WHEN {
        TURN { MOVE(player, move); }
    } SCENE {
        // Charging turn
        if (B_UPDATED_MOVE_DATA >= GEN_5)
        {
            switch (move)
            {
                case MOVE_FLY:
                    NOT MESSAGE("Moonkey flew up high!");
                    MESSAGE("Moonkey used Fly!");
                    break;
                case MOVE_DIG:
                    NOT MESSAGE("Moonkey dug a hole!");
                    MESSAGE("Moonkey used Dig!");
                    break;
                case MOVE_BOUNCE:
                    NOT MESSAGE("Moonkey sprang up!");
                    MESSAGE("Moonkey used Bounce!");
                    break;
                case MOVE_DIVE:
                    NOT MESSAGE("Moonkey hid underwater!");
                    MESSAGE("Moonkey used Dive!");
                    break;
                case MOVE_PHANTOM_FORCE:
                    NOT MESSAGE("Moonkey vanished instantly!");
                    MESSAGE("Moonkey used Phantom Force!");
                    break;
                case MOVE_SHADOW_FORCE:
                    NOT MESSAGE("Moonkey vanished instantly!");
                    MESSAGE("Moonkey used Shadow Force!");
                    break;
                default:
                    break;
            }
        } else {
            ANIMATION(ANIM_TYPE_MOVE, move, player);
        }
        if (B_UPDATED_MOVE_DATA < GEN_5)
        {
            switch (move)
            {
                case MOVE_FLY:
                    MESSAGE("Moonkey flew up high!");
                    break;
                case MOVE_DIG:
                    MESSAGE("Moonkey dug a hole!");
                    break;
                case MOVE_BOUNCE:
                    MESSAGE("Moonkey sprang up!");
                    break;
                case MOVE_DIVE:
                    MESSAGE("Moonkey hid underwater!");
                    break;
                case MOVE_PHANTOM_FORCE:
                case MOVE_SHADOW_FORCE:
                    MESSAGE("Moonkey vanished instantly!");
                    break;
                default:
                    break;
            }
        }
        else
            ANIMATION(ANIM_TYPE_MOVE, move, player);
        MESSAGE("Moonkey became fully charged due to its Power Herb!");
        if (B_UPDATED_MOVE_DATA < GEN_5)
        {
            switch (move)
            {
                case MOVE_FLY:
                    MESSAGE("Moonkey used Fly!");
                    break;
                case MOVE_DIG:
                    MESSAGE("Moonkey used Dig!");
                    break;
                case MOVE_BOUNCE:
                    MESSAGE("Moonkey used Bounce!");
                    break;
                case MOVE_DIVE:
                    MESSAGE("Moonkey used Dive!");
                    break;
                case MOVE_PHANTOM_FORCE:
                    MESSAGE("Moonkey used Phantom Force!");
                    break;
                case MOVE_SHADOW_FORCE:
                    MESSAGE("Moonkey used Shadow Force!");
                    break;
                default:
                    break;
            }
        }
        ANIMATION(ANIM_TYPE_MOVE, move, player);
        HP_BAR(opponent);
    }
}

SINGLE_BATTLE_TEST("Power Herb semi-invulnerable moves do not keep the user untargetable that turn")
{
    GIVEN {
        ASSUME(GetItemHoldEffect(ITEM_POWER_HERB) == HOLD_EFFECT_POWER_HERB);
        PLAYER(SPECIES_BASCULEGION) { Item(ITEM_POWER_HERB); Speed(20); }
        OPPONENT(SPECIES_MOONKEY) { Speed(10); }
    } WHEN {
        TURN { MOVE(player, MOVE_PHANTOM_FORCE); MOVE(opponent, MOVE_WATER_GUN); }
    } SCENE {
        NOT MESSAGE("Basculegion vanished instantly!");
        MESSAGE("Basculegion used Phantom Force!");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_PHANTOM_FORCE, player);
        MESSAGE("Basculegion became fully charged due to its Power Herb!");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_PHANTOM_FORCE, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_WATER_GUN, opponent);
        HP_BAR(player);
    }
}

// No way to apply this test with Shadow Force/Phantom Force
SINGLE_BATTLE_TEST("Semi-invulnerable moves apply a status that won't block certain moves")
{
    enum Move move, opMove;

    PARAMETRIZE { move = MOVE_FLY; opMove = MOVE_SKY_UPPERCUT; }
    PARAMETRIZE { move = MOVE_DIG; opMove = MOVE_EARTHQUAKE; }
    PARAMETRIZE { move = MOVE_BOUNCE; opMove = MOVE_THUNDER; }
    PARAMETRIZE { move = MOVE_DIVE; opMove = MOVE_SURF; }

    GIVEN {
        PLAYER(SPECIES_MOONKEY);
        OPPONENT(SPECIES_MOONKEY);
    } WHEN {
        TURN { MOVE(player, move); MOVE(opponent, opMove); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, move, player);
        ANIMATION(ANIM_TYPE_MOVE, opMove, opponent);
        HP_BAR(player);
    }
}
