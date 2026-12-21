#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: Hiking Trail, signature Gnometrotter (Jordi, 21 dec: "niet afhankelijk van weer of omgeving").

SINGLE_BATTLE_TEST("Hiking Trail: type en bijeffect horen bij de vorm, ook in ander weer")
{
    enum Species vorm, doel;
    enum Move weer;
    PARAMETRIZE { vorm = SPECIES_GNOMETROTTER_ROCK;  doel = SPECIES_CHARMANDER; weer = MOVE_CELEBRATE; }
    PARAMETRIZE { vorm = SPECIES_GNOMETROTTER_ROCK;  doel = SPECIES_CHARMANDER; weer = MOVE_RAIN_DANCE; }
    PARAMETRIZE { vorm = SPECIES_GNOMETROTTER_ICE;   doel = SPECIES_TRAPINCH;   weer = MOVE_CELEBRATE; }
    PARAMETRIZE { vorm = SPECIES_GNOMETROTTER_ICE;   doel = SPECIES_TRAPINCH;   weer = MOVE_RAIN_DANCE; }
    PARAMETRIZE { vorm = SPECIES_GNOMETROTTER_GRASS; doel = SPECIES_SQUIRTLE;   weer = MOVE_CELEBRATE; }
    PARAMETRIZE { vorm = SPECIES_GNOMETROTTER_GRASS; doel = SPECIES_SQUIRTLE;   weer = MOVE_RAIN_DANCE; }
    GIVEN {
        PLAYER(vorm) { Speed(1); }
        OPPONENT(doel) { Speed(10); HP(900); MaxHP(900); }
    } WHEN {
        TURN { MOVE(opponent, weer); MOVE(player, MOVE_HIKING_TRAIL); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_HIKING_TRAIL, player);
        MESSAGE("It's super effective!");
        if (vorm == SPECIES_GNOMETROTTER_ICE)
            STATUS_ICON(opponent, freeze: TRUE);
        else if (vorm == SPECIES_GNOMETROTTER_GRASS)
            STATUS_ICON(opponent, paralysis: TRUE);
    } THEN {
        if (vorm == SPECIES_GNOMETROTTER_ROCK)
            EXPECT_EQ(opponent->statStages[STAT_ACC], DEFAULT_STAT_STAGE - 1);
    }
}

SINGLE_BATTLE_TEST("Hiking Trail: verlammen 20%, bevriezen 10%")
{
    enum Species vorm;
    u32 kans;
    PARAMETRIZE { vorm = SPECIES_GNOMETROTTER_GRASS; kans = 20; }
    PARAMETRIZE { vorm = SPECIES_GNOMETROTTER_ICE;   kans = 10; }
    PASSES_RANDOMLY(kans, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        PLAYER(vorm);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_HIKING_TRAIL); }
    } SCENE {
        if (vorm == SPECIES_GNOMETROTTER_ICE)
            STATUS_ICON(opponent, freeze: TRUE);
        else
            STATUS_ICON(opponent, paralysis: TRUE);
    }
}

SINGLE_BATTLE_TEST("Hiking Trail: de kracht verandert niet door het weer", s16 damage)
{
    enum Move weer;
    PARAMETRIZE { weer = MOVE_CELEBRATE; }
    PARAMETRIZE { weer = MOVE_RAIN_DANCE; }
    GIVEN {
        PLAYER(SPECIES_GNOMETROTTER_ROCK) { Speed(1); Ability(ABILITY_OWN_TEMPO); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(10); }
    } WHEN {
        TURN { MOVE(opponent, weer); MOVE(player, MOVE_HIKING_TRAIL, WITH_RNG(RNG_SECONDARY_EFFECT, 0)); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_EQ(results[0].damage, results[1].damage);
    }
}
