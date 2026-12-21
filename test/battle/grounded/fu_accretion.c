#include "global.h"
#include "test/battle.h"

// FU: Accretion (Singulord) = Cosmic-moves doen niets en genezen 1/4 HP.

SINGLE_BATTLE_TEST("Accretion heals 25% when hit by Cosmic moves")
{
    GIVEN {
        ASSUME(GetMoveType(MOVE_MOONBLAST) == TYPE_COSMIC);
        PLAYER(SPECIES_SINGULORD) { Ability(ABILITY_ACCRETION); HP(1); MaxHP(100); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_MOONBLAST); }
    } SCENE {
        ABILITY_POPUP(player, ABILITY_ACCRETION);
        HP_BAR(player, damage: -25);
    } THEN {
        EXPECT_EQ(player->hp, 26);
    }
}

SINGLE_BATTLE_TEST("Accretion does not absorb other types")
{
    GIVEN {
        ASSUME(GetMoveType(MOVE_DRAGON_PULSE) == TYPE_DRAGON);
        PLAYER(SPECIES_SINGULORD) { Ability(ABILITY_ACCRETION); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_DRAGON_PULSE); }
    } SCENE {
        NOT ABILITY_POPUP(player, ABILITY_ACCRETION);
        HP_BAR(player);
    }
}
