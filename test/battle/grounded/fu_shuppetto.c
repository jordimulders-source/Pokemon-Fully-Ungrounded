#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Puppet Show en Twin Puppets, Shuppetto (Jordi, 21 dec).

SINGLE_BATTLE_TEST("Puppet Show: a second hit of 25% damage, only above half HP")
{
    u32 hp;
    s16 first, second;
    PARAMETRIZE { hp = 400; }
    PARAMETRIZE { hp = 201; }
    PARAMETRIZE { hp = 200; }
    GIVEN {
        ASSUME(GetMoveStrikeCount(MOVE_FEINT_ATTACK) < 2);
        PLAYER(SPECIES_SHUPPETTO) { Ability(ABILITY_PUPPET_SHOW); HP(hp); MaxHP(400); }
        OPPONENT(SPECIES_SNORLAX) { HP(900); MaxHP(900); }
    } WHEN {
        TURN { MOVE(player, MOVE_FEINT_ATTACK, criticalHit: FALSE); MOVE(opponent, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_FEINT_ATTACK, player);
        HP_BAR(opponent, captureDamage: &first);
        if (hp > 200)
            HP_BAR(opponent, captureDamage: &second);
        else
            NOT HP_BAR(opponent);
    } THEN {
        if (hp > 200)
            EXPECT_MUL_EQ(first, Q_4_12(0.25), second);
    }
}

SINGLE_BATTLE_TEST("Twin Puppets hits exactly twice, also with Puppet Show")
{
    enum Ability ability;
    PARAMETRIZE { ability = ABILITY_PUPPET_SHOW; }
    PARAMETRIZE { ability = ABILITY_PRANKSTER; }
    GIVEN {
        ASSUME(GetMoveType(MOVE_TWIN_PUPPETS) == TYPE_GHOST);
        ASSUME(GetMovePower(MOVE_TWIN_PUPPETS) == 50);
        ASSUME(GetMoveCategory(MOVE_TWIN_PUPPETS) == DAMAGE_CATEGORY_PHYSICAL);
        PLAYER(SPECIES_SHUPPETTO) { Ability(ability); }
        OPPONENT(SPECIES_TROPIUS) { HP(900); MaxHP(900); }
    } WHEN {
        TURN { MOVE(player, MOVE_TWIN_PUPPETS); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TWIN_PUPPETS, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TWIN_PUPPETS, player);
        HP_BAR(opponent);
        NOT HP_BAR(opponent);
    }
}

DOUBLE_BATTLE_TEST("Twin Puppets hits both foes once each")
{
    GIVEN {
        PLAYER(SPECIES_SHUPPETTO);
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_TROPIUS);
        OPPONENT(SPECIES_TROPIUS);
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_TWIN_PUPPETS, target: opponentLeft); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TWIN_PUPPETS, playerLeft);
        HP_BAR(opponentLeft);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TWIN_PUPPETS, playerLeft);
        HP_BAR(opponentRight);
    }
}
