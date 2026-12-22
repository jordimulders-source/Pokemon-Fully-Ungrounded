#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Siren Song, signature Jynx (regional) (Jordi, 22 dec: "Siren Song goed").

TEST("Siren Song: Dark, special, 80 power, 100 acc, 10 PP, sound")
{
    EXPECT_EQ(GetMoveType(MOVE_SIREN_SONG), TYPE_DARK);
    EXPECT_EQ(GetMovePower(MOVE_SIREN_SONG), 80);
    EXPECT_EQ(GetMoveAccuracy(MOVE_SIREN_SONG), 100);
    EXPECT_EQ(GetMovePP(MOVE_SIREN_SONG), 10);
    EXPECT_EQ(GetMoveCategory(MOVE_SIREN_SONG), DAMAGE_CATEGORY_SPECIAL);
    EXPECT(IsSoundMove(MOVE_SIREN_SONG));
}

SINGLE_BATTLE_TEST("Siren Song prevents the target from escaping")
{
    GIVEN {
        PLAYER(SPECIES_JYNX_REGIONAL);
        OPPONENT(SPECIES_SLOWPOKE) { MaxHP(999); HP(999); }
    } WHEN {
        TURN { MOVE(player, MOVE_SIREN_SONG); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SIREN_SONG, player);
        HP_BAR(opponent);
    } THEN {
        EXPECT(opponent->volatiles.escapePrevention);
    }
}

SINGLE_BATTLE_TEST("Siren Song does nothing to a target with Soundproof")
{
    GIVEN {
        PLAYER(SPECIES_JYNX_REGIONAL);
        OPPONENT(SPECIES_EXPLOUD) { Ability(ABILITY_SOUNDPROOF); }
    } WHEN {
        TURN { MOVE(player, MOVE_SIREN_SONG); }
    } SCENE {
        ABILITY_POPUP(opponent, ABILITY_SOUNDPROOF);
        NOT HP_BAR(opponent);
    } THEN {
        EXPECT(!opponent->volatiles.escapePrevention);
    }
}

TEST("Smoochum evolves into the regional Jynx at level 30")
{
    const struct Evolution *evolutions = GetSpeciesEvolutions(SPECIES_SMOOCHUM);

    EXPECT_EQ(evolutions[0].method, EVO_LEVEL);
    EXPECT_EQ(evolutions[0].param, 30);
    EXPECT_EQ(evolutions[0].targetSpecies, SPECIES_JYNX_REGIONAL);
}
