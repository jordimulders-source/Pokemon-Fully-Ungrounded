#include "global.h"
#include "test/battle.h"

// FU: Jungle Runner (Pitaling-lijn) = Speed x2 op Grassy Terrain (zoals Surge Surfer).

SINGLE_BATTLE_TEST("Jungle Runner doubles Speed on Grassy Terrain")
{
    GIVEN {
        PLAYER(SPECIES_PITALEAP) { Ability(ABILITY_JUNGLE_RUNNER); Speed(100); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(190); }
    } WHEN {
        TURN { MOVE(player, MOVE_GRASSY_TERRAIN); MOVE(opponent, MOVE_CELEBRATE); }
        TURN { MOVE(player, MOVE_CELEBRATE); MOVE(opponent, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_GRASSY_TERRAIN, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
    }
}
