#include "global.h"
#include "test/battle.h"

// FU: Decoy Drop (signature Guarangle) en Caffeine Kick (Guaraneye-lijn).

SINGLE_BATTLE_TEST("Decoy Drop deals damage and switches the user out")
{
    GIVEN {
        ASSUME(GetMoveType(MOVE_DECOY_DROP) == TYPE_GRASS);
        ASSUME(GetMovePower(MOVE_DECOY_DROP) == 70);
        PLAYER(SPECIES_GUARANGLE);
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_DECOY_DROP); SEND_OUT(player, 1); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_DECOY_DROP, player);
        HP_BAR(opponent);
    } THEN {
        EXPECT_EQ(player->species, SPECIES_WYNAUT);
    }
}

SINGLE_BATTLE_TEST("Caffeine Kick raises Speed by one stage on every entry")
{
    GIVEN {
        PLAYER(SPECIES_GUARANGLE) { Ability(ABILITY_CAFFEINE_KICK); }
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { SWITCH(player, 1); }
        TURN { SWITCH(player, 0); }
    } SCENE {
        ABILITY_POPUP(player, ABILITY_CAFFEINE_KICK);
        ABILITY_POPUP(player, ABILITY_CAFFEINE_KICK);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + 1);
    }
}

SINGLE_BATTLE_TEST("Caffeine Kick prevents sleep from Hypnosis, Yawn and Rest")
{
    enum Move move;
    PARAMETRIZE { move = MOVE_HYPNOSIS; }
    PARAMETRIZE { move = MOVE_YAWN; }
    PARAMETRIZE { move = MOVE_REST; }
    GIVEN {
        PLAYER(SPECIES_GUARANGLE) { Ability(ABILITY_CAFFEINE_KICK); HP(50); MaxHP(100); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        if (move == MOVE_REST)
            TURN { MOVE(player, MOVE_REST); }
        else
            TURN { MOVE(opponent, move, hit: TRUE); }
        TURN { }
    } THEN {
        EXPECT_EQ(player->status1, STATUS1_NONE);
    }
}
