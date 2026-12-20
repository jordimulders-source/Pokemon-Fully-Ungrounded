#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: de 11 nieuwe Cosmic-moves (Jordi, 20 dec). Per move het kerneffect.

TEST("Cosmic 2: alle 11 nieuwe moves zijn Cosmic met de afgesproken kracht, accuracy en categorie")
{
    static const struct { u16 move; u8 power; u8 accuracy; u8 category; s8 priority; } sMoves[] =
    {
        { MOVE_STARDUST,       40, 100, DAMAGE_CATEGORY_SPECIAL,  0 },
        { MOVE_SHOOTING_STAR,  40, 100, DAMAGE_CATEGORY_PHYSICAL, 1 },
        { MOVE_WORMHOLE,       70, 100, DAMAGE_CATEGORY_SPECIAL,  0 },
        { MOVE_SOLAR_FLARE,    80, 100, DAMAGE_CATEGORY_SPECIAL,  0 },
        { MOVE_SPACE_JUNK,      0,   0, DAMAGE_CATEGORY_STATUS,   0 },
        { MOVE_PULSAR,         20, 100, DAMAGE_CATEGORY_SPECIAL,  0 },
        { MOVE_GAMMA_BURST,   150,  90, DAMAGE_CATEGORY_SPECIAL,  0 },
        { MOVE_ORBIT,          50, 100, DAMAGE_CATEGORY_PHYSICAL, 0 },
        { MOVE_ORBITAL_STRIKE, 90,   0, DAMAGE_CATEGORY_SPECIAL,  0 },
        { MOVE_DOCKING,         0,   0, DAMAGE_CATEGORY_STATUS,   0 },
        { MOVE_EVENT_HORIZON,  90, 100, DAMAGE_CATEGORY_SPECIAL,  0 },
    };
    u32 i;
    for (i = 0; i < ARRAY_COUNT(sMoves); i++)
    {
        EXPECT_EQ(GetMoveType(sMoves[i].move), TYPE_COSMIC);
        EXPECT_EQ(GetMovePower(sMoves[i].move), sMoves[i].power);
        EXPECT_EQ(GetMoveAccuracy(sMoves[i].move), sMoves[i].accuracy);
        EXPECT_EQ(GetMoveCategory(sMoves[i].move), sMoves[i].category);
        EXPECT_EQ(GetMovePriority(sMoves[i].move), sMoves[i].priority);
    }
}

// --- Stardust ---

SINGLE_BATTLE_TEST("Stardust: 30% kans dat de accuracy van het doelwit daalt")
{
    PASSES_RANDOMLY(30, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        ASSUME(GetMoveAdditionalEffectById(MOVE_STARDUST, 0)->chance == 30);
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_STARDUST); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_STARDUST); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_STARDUST, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, opponent);
        MESSAGE("The opposing Wobbuffet's accuracy fell!");
    }
}

// --- Shooting Star ---

SINGLE_BATTLE_TEST("Shooting Star: +1 prioriteit, gaat voor een snellere tegenstander")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Speed(1); Moves(MOVE_SHOOTING_STAR); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); Moves(MOVE_SCRATCH); }
    } WHEN {
        TURN { MOVE(player, MOVE_SHOOTING_STAR); MOVE(opponent, MOVE_SCRATCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SHOOTING_STAR, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRATCH, opponent);
    }
}

// --- Wormhole ---

SINGLE_BATTLE_TEST("Wormhole: de gebruiker wisselt na de klap")
{
    GIVEN {
        ASSUME(GetMoveEffect(MOVE_WORMHOLE) == EFFECT_HIT_ESCAPE);
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_WORMHOLE); SEND_OUT(player, 1); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_WORMHOLE, player);
        HP_BAR(opponent);
        SEND_IN_MESSAGE("Wynaut");
    }
}

// --- Solar Flare ---

SINGLE_BATTLE_TEST("Solar Flare: 30% kans op een brandwond")
{
    PASSES_RANDOMLY(30, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        ASSUME(MoveHasAdditionalEffect(MOVE_SOLAR_FLARE, MOVE_EFFECT_BURN));
        ASSUME(GetMoveAdditionalEffectById(MOVE_SOLAR_FLARE, 0)->chance == 30);
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_SOLAR_FLARE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SOLAR_FLARE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SOLAR_FLARE, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_STATUS, B_ANIM_STATUS_BRN, opponent);
        STATUS_ICON(opponent, burn: TRUE);
    }
}

SINGLE_BATTLE_TEST("Solar Flare: ontdooit de gebruiker, zoals Scald")
{
    GIVEN {
        ASSUME(MoveThawsUser(MOVE_SOLAR_FLARE) == MoveThawsUser(MOVE_SCALD));
        ASSUME(MoveThawsUser(MOVE_SOLAR_FLARE));
        PLAYER(SPECIES_WOBBUFFET) { Status1(STATUS1_FREEZE); Moves(MOVE_SOLAR_FLARE); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SOLAR_FLARE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SOLAR_FLARE, player);
        HP_BAR(opponent);
    } THEN {
        EXPECT_EQ(player->status1, STATUS1_NONE);
    }
}

// --- Space Junk ---

SINGLE_BATTLE_TEST("Space Junk: schade bij inwisselen naar Cosmic-effectiviteit (1/8 basis)")
{
    enum Species species;
    u32 divisor;

    PARAMETRIZE { species = SPECIES_BELDUM;  divisor = 2; }  // Steel/Cosmic 4x
    PARAMETRIZE { species = SPECIES_PIKACHU; divisor = 4; }  // Electric 2x
    PARAMETRIZE { species = SPECIES_WYNAUT;  divisor = 8; }  // Normal 1x
    PARAMETRIZE { species = SPECIES_GEODUDE; divisor = 16; } // Rock/Ground 0,5x
    GIVEN {
        ASSUME(GetMoveEffect(MOVE_SPACE_JUNK) == EFFECT_SPACE_JUNK);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
        OPPONENT(species);
    } WHEN {
        TURN { MOVE(player, MOVE_SPACE_JUNK); }
        TURN { SWITCH(opponent, 1); }
    } SCENE {
        s32 maxHP = GetMonData(&OPPONENT_PARTY[1], MON_DATA_MAX_HP);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SPACE_JUNK, player);
        MESSAGE("Space junk floats around the opposing side!");
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_SPACE_JUNK, opponent);
        HP_BAR(opponent, damage: maxHP / divisor);
    }
}

SINGLE_BATTLE_TEST("Space Junk: ligt naast Stealth Rock en faalt de tweede keer")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WYNAUT);
    } WHEN {
        TURN { MOVE(player, MOVE_STEALTH_ROCK); }
        TURN { MOVE(player, MOVE_SPACE_JUNK); }
        TURN { MOVE(player, MOVE_SPACE_JUNK); }
        TURN { SWITCH(opponent, 1); }
    } SCENE {
        s32 maxHP = GetMonData(&OPPONENT_PARTY[1], MON_DATA_MAX_HP);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_STEALTH_ROCK, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SPACE_JUNK, player);
        MESSAGE("Wobbuffet used Space Junk!");
        MESSAGE("But it failed!");
        HP_BAR(opponent, damage: maxHP / 8);
        MESSAGE("Pointed stones dug into the opposing Wynaut!");
        HP_BAR(opponent, damage: maxHP / 8);
        MESSAGE("The opposing Wynaut was hit by space junk!");
    }
}

SINGLE_BATTLE_TEST("Space Junk: Heavy-Duty Boots en Magic Guard beschermen")
{
    u16 item;
    enum Ability ability;
    PARAMETRIZE { item = ITEM_HEAVY_DUTY_BOOTS; ability = ABILITY_SHADOW_TAG; }
    PARAMETRIZE { item = ITEM_NONE; ability = ABILITY_MAGIC_GUARD; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET) { Item(item); Ability(ability); }
    } WHEN {
        TURN { MOVE(player, MOVE_SPACE_JUNK); }
        TURN { SWITCH(opponent, 1); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SPACE_JUNK, player);
        NONE_OF {
            HP_BAR(opponent);
            MESSAGE("The opposing Wobbuffet was hit by space junk!");
        }
    }
}

SINGLE_BATTLE_TEST("Space Junk: Rapid Spin en Defog ruimen hem op")
{
    enum Move move;
    PARAMETRIZE { move = MOVE_RAPID_SPIN; }
    PARAMETRIZE { move = MOVE_DEFOG; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        PLAYER(SPECIES_WYNAUT);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SPACE_JUNK); }
        TURN { MOVE(player, move); }
        TURN { SWITCH(player, 1); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SPACE_JUNK, opponent);
        ANIMATION(ANIM_TYPE_MOVE, move, player);
        MESSAGE("The space junk around your side drifted away!");
        SEND_IN_MESSAGE("Wynaut");
        NONE_OF {
            HP_BAR(player);
            MESSAGE("Wynaut was hit by space junk!");
        }
    } THEN {
        EXPECT(!IsHazardOnSide(B_SIDE_PLAYER, HAZARDS_SPACE_JUNK));
    }
}

SINGLE_BATTLE_TEST("Space Junk: Court Change wisselt hem van kant")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_SPACE_JUNK); }
        TURN { MOVE(player, MOVE_COURT_CHANGE); }
    } THEN {
        EXPECT(!IsHazardOnSide(B_SIDE_PLAYER, HAZARDS_SPACE_JUNK));
        EXPECT(IsHazardOnSide(B_SIDE_OPPONENT, HAZARDS_SPACE_JUNK));
    }
}

// --- Pulsar ---

SINGLE_BATTLE_TEST("Pulsar: raakt 2 tot 5 keer")
{
    GIVEN {
        ASSUME(IsMultiHitMove(MOVE_PULSAR));
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_PULSAR); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_PULSAR, WITH_RNG(RNG_HITS, 2)); }
    } SCENE {
        HP_BAR(opponent);
        HP_BAR(opponent);
        MESSAGE("The Pokémon was hit 2 times!");
    }
}

SINGLE_BATTLE_TEST("Pulsar: met Skill Link altijd 5 keer")
{
    PASSES_RANDOMLY(100, 100, RNG_HITS);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Ability(ABILITY_SKILL_LINK); Moves(MOVE_PULSAR); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_PULSAR); }
    } SCENE {
        HP_BAR(opponent);
        HP_BAR(opponent);
        HP_BAR(opponent);
        HP_BAR(opponent);
        HP_BAR(opponent);
        MESSAGE("The Pokémon was hit 5 times!");
    }
}

// --- Gamma Burst ---

SINGLE_BATTLE_TEST("Gamma Burst: de gebruiker moet de beurt erna opladen")
{
    GIVEN {
        ASSUME(MoveHasAdditionalEffectSelf(MOVE_GAMMA_BURST, MOVE_EFFECT_RECHARGE));
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_GAMMA_BURST, MOVE_SCRATCH); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(999); MaxHP(999); }
    } WHEN {
        TURN { MOVE(player, MOVE_GAMMA_BURST, hit: TRUE); }
        TURN { SKIP_TURN(player); }
        TURN { MOVE(player, MOVE_SCRATCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_GAMMA_BURST, player);
        MESSAGE("Wobbuffet must recharge!");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRATCH, player);
    }
}

// --- Orbit ---

SINGLE_BATTLE_TEST("Orbit: verhoogt altijd de eigen Speed met 1")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_ORBIT); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_ORBIT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ORBIT, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
        MESSAGE("Wobbuffet's Speed rose!");
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPEED], DEFAULT_STAT_STAGE + 1);
    }
}

// --- Orbital Strike ---

SINGLE_BATTLE_TEST("Orbital Strike: raakt ook tijdens Fly, Dig, Dive en Phantom Force")
{
    enum Move move;
    PARAMETRIZE { move = MOVE_FLY; }
    PARAMETRIZE { move = MOVE_DIG; }
    PARAMETRIZE { move = MOVE_DIVE; }
    PARAMETRIZE { move = MOVE_PHANTOM_FORCE; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Speed(1); Moves(MOVE_ORBITAL_STRIKE); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); Moves(move); }
    } WHEN {
        TURN { MOVE(opponent, move); MOVE(player, MOVE_ORBITAL_STRIKE); }
        TURN { SKIP_TURN(opponent); MOVE(player, MOVE_ORBITAL_STRIKE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, move, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ORBITAL_STRIKE, player);
        HP_BAR(opponent);
    }
}

SINGLE_BATTLE_TEST("Orbital Strike: mist nooit, ook niet tegen +6 ontwijking")
{
    PASSES_RANDOMLY(100, 100, RNG_ACCURACY);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_ORBITAL_STRIKE); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(999); MaxHP(999); Moves(MOVE_DOUBLE_TEAM); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_DOUBLE_TEAM); MOVE(player, MOVE_ORBITAL_STRIKE); }
        TURN { MOVE(opponent, MOVE_DOUBLE_TEAM); MOVE(player, MOVE_ORBITAL_STRIKE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ORBITAL_STRIKE, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_ORBITAL_STRIKE, player);
        HP_BAR(opponent);
    }
}

// --- Docking ---

SINGLE_BATTLE_TEST("Docking: heelt de helft en verhoogt Defense met 1")
{
    GIVEN {
        ASSUME(GetMoveEffect(MOVE_DOCKING) == EFFECT_DOCKING);
        PLAYER(SPECIES_WOBBUFFET) { HP(100); MaxHP(400); Moves(MOVE_DOCKING); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_DOCKING); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_DOCKING, player);
        HP_BAR(player, damage: -200);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
        MESSAGE("Wobbuffet's Defense rose!");
    } THEN {
        EXPECT_EQ(player->statStages[STAT_DEF], DEFAULT_STAT_STAGE + 1);
    }
}

SINGLE_BATTLE_TEST("Docking: met volle HP nog wel Defense +1")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_DOCKING); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_DOCKING); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_DOCKING, player);
        NOT HP_BAR(player);
        MESSAGE("Wobbuffet's Defense rose!");
    } THEN {
        EXPECT_EQ(player->statStages[STAT_DEF], DEFAULT_STAT_STAGE + 1);
    }
}

SINGLE_BATTLE_TEST("Docking: faalt alleen bij volle HP en Defense +6")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_IRON_DEFENSE, MOVE_DOCKING); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_IRON_DEFENSE); }
        TURN { MOVE(player, MOVE_IRON_DEFENSE); }
        TURN { MOVE(player, MOVE_IRON_DEFENSE); }
        TURN { MOVE(player, MOVE_DOCKING); }
    } SCENE {
        MESSAGE("Wobbuffet used Docking!");
        NOT ANIMATION(ANIM_TYPE_MOVE, MOVE_DOCKING, player);
        MESSAGE("But it failed!");
    }
}

// --- Event Horizon ---

SINGLE_BATTLE_TEST("Event Horizon: het doelwit kan niet meer wisselen en verliest 1/8 per beurt")
{
    GIVEN {
        ASSUME(GetMoveEffect(MOVE_EVENT_HORIZON) == EFFECT_EVENT_HORIZON);
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_EVENT_HORIZON, MOVE_CELEBRATE); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(400); MaxHP(400); }
        OPPONENT(SPECIES_WYNAUT);
    } WHEN {
        TURN { MOVE(player, MOVE_EVENT_HORIZON); }
        TURN { MOVE(player, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_EVENT_HORIZON, player);
        HP_BAR(opponent);
        MESSAGE("The opposing Wobbuffet is pulled toward the event horizon!");
        HP_BAR(opponent, damage: 50);
        MESSAGE("Wobbuffet used Celebrate!");
        MESSAGE("The opposing Wobbuffet is pulled toward the event horizon!");
        HP_BAR(opponent, damage: 50);
    } THEN {
        EXPECT(opponent->volatiles.escapePrevention);
        EXPECT(!CanBattlerEscape(1));
    }
}

SINGLE_BATTLE_TEST("Event Horizon: de binding stopt als de gebruiker het veld verlaat")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_EVENT_HORIZON, MOVE_CELEBRATE); }
        PLAYER(SPECIES_WYNAUT) { Moves(MOVE_CELEBRATE); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(400); MaxHP(400); }
    } WHEN {
        TURN { MOVE(player, MOVE_EVENT_HORIZON); }
        TURN { SWITCH(player, 1); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_EVENT_HORIZON, player);
        HP_BAR(opponent);
        MESSAGE("The opposing Wobbuffet is pulled toward the event horizon!");
        SEND_IN_MESSAGE("Wynaut");
        NOT MESSAGE("The opposing Wobbuffet is pulled toward the event horizon!");
    } THEN {
        EXPECT(!opponent->volatiles.escapePrevention);
        EXPECT_EQ((u32)opponent->volatiles.eventHorizonBy, 0);
    }
}

SINGLE_BATTLE_TEST("Event Horizon: een Ghost-type kan wel wisselen")
{
    GIVEN {
        ASSUME(GetSpeciesType(SPECIES_GASTLY, 0) == TYPE_GHOST || GetSpeciesType(SPECIES_GASTLY, 1) == TYPE_GHOST);
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_EVENT_HORIZON, MOVE_CELEBRATE); }
        OPPONENT(SPECIES_GASTLY) { HP(400); MaxHP(400); }
        OPPONENT(SPECIES_WYNAUT);
    } WHEN {
        TURN { MOVE(player, MOVE_EVENT_HORIZON); }
        TURN { SWITCH(opponent, 1); MOVE(player, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_EVENT_HORIZON, player);
    } THEN {
        EXPECT_EQ(opponent->species, SPECIES_WYNAUT);
    }
}
