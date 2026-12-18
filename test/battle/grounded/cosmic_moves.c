#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: de 13 moves die Cosmic werden (COSMIC.md). Type, typetabel en STAB per move,
// plus het effect van elke move na de typewissel. Laser Beam en Implosion hebben daarnaast
// eigen testbestanden (laser_beam.c, implosion.c); de status-moves ook de upstream-tests in move_effect/.

static const u16 sCosmicMoves[] =
{
    MOVE_SWIFT, MOVE_MOONBLAST, MOVE_METEOR_MASH, MOVE_METEOR_BEAM, MOVE_IMPLOSION, MOVE_LASER_BEAM,
    MOVE_GRAVITY, MOVE_LUNAR_DANCE, MOVE_MOONLIGHT, MOVE_LUNAR_BLESSING, MOVE_TRICK_ROOM,
    MOVE_COSMIC_POWER, MOVE_COMET_PUNCH,
};

TEST("Cosmic: alle 13 moves zijn Cosmic")
{
    u32 i;
    for (i = 0; i < ARRAY_COUNT(sCosmicMoves); i++)
        EXPECT_EQ(GetMoveType(sCosmicMoves[i]), TYPE_COSMIC);
}

// --- Typetabel ---

SINGLE_BATTLE_TEST("Cosmic: aanvallende Cosmic-moves zijn 4x tegen Beldum (Steel/Cosmic)")
{
    u32 move;
    PARAMETRIZE { move = MOVE_SWIFT; }
    PARAMETRIZE { move = MOVE_MOONBLAST; }
    PARAMETRIZE { move = MOVE_METEOR_MASH; }
    PARAMETRIZE { move = MOVE_LASER_BEAM; }
    PARAMETRIZE { move = MOVE_COMET_PUNCH; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(move); }
        OPPONENT(SPECIES_BELDUM) { HP(999); MaxHP(999); }
    } WHEN {
        TURN { MOVE(player, move, hit: TRUE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, move, player);
        MESSAGE("It's extremely effective!"); // 4x
    }
}

SINGLE_BATTLE_TEST("Cosmic: SE tegen Steel, Electric, Fairy, Cosmic; NVE tegen Bug, Rock, Ice")
{
    u32 species;
    bool32 superEffective;
    PARAMETRIZE { species = SPECIES_SKARMORY; superEffective = TRUE; }   // Steel/Flying
    PARAMETRIZE { species = SPECIES_PIKACHU;  superEffective = TRUE; }   // Electric
    PARAMETRIZE { species = SPECIES_ELGYEM;   superEffective = TRUE; }   // Cosmic
    PARAMETRIZE { species = SPECIES_SNORUNT;  superEffective = FALSE; }  // Ice
    PARAMETRIZE { species = SPECIES_GEODUDE;  superEffective = FALSE; }  // Rock/Ground
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_SWIFT); }
        OPPONENT(species) { HP(999); MaxHP(999); }
    } WHEN {
        TURN { MOVE(player, MOVE_SWIFT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SWIFT, player);
        if (superEffective)
            MESSAGE("It's super effective!");
        else
            MESSAGE("It's not very effective…");
    }
}

SINGLE_BATTLE_TEST("Cosmic: Fairy-moves doen niets tegen Cosmic")
{
    GIVEN {
        ASSUME(GetMoveType(MOVE_FAIRY_WIND) == TYPE_FAIRY);
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_FAIRY_WIND); }
        OPPONENT(SPECIES_ELGYEM);
    } WHEN {
        TURN { MOVE(player, MOVE_FAIRY_WIND); }
    } SCENE {
        NOT ANIMATION(ANIM_TYPE_MOVE, MOVE_FAIRY_WIND, player);
        MESSAGE("It doesn't affect the opposing Elgyem…");
    }
}

SINGLE_BATTLE_TEST("Cosmic: Cosmic resisteert Steel, Fire en Water; zwak voor Poison, Rock, Psychic", s16 damage)
{
    u32 move;
    PARAMETRIZE { move = MOVE_FLASH_CANNON; } // Steel 80
    PARAMETRIZE { move = MOVE_FLAMETHROWER; } // Fire 90
    PARAMETRIZE { move = MOVE_SURF; }         // Water 90
    PARAMETRIZE { move = MOVE_SLUDGE_BOMB; }  // Poison 90
    PARAMETRIZE { move = MOVE_POWER_GEM; }    // Rock 80
    PARAMETRIZE { move = MOVE_PSYCHIC; }      // Psychic 90
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(move); }
        OPPONENT(SPECIES_ELGYEM) { HP(999); MaxHP(999); }
    } WHEN {
        TURN { MOVE(player, move, hit: TRUE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, move, player);
        if (i < 3)
            MESSAGE("It's not very effective…");
        else
            MESSAGE("It's super effective!");
    }
}

SINGLE_BATTLE_TEST("Cosmic: STAB voor een Cosmic-soort (Swift 1,5x)", s16 damage)
{
    u32 species;
    PARAMETRIZE { species = SPECIES_ELGYEM; }   // Cosmic
    PARAMETRIZE { species = SPECIES_SNORUNT; }  // geen Cosmic
    GIVEN {
        PLAYER(species) { Moves(MOVE_SWIFT); SpAttack(100); }
        OPPONENT(SPECIES_SNORLAX) { HP(999); MaxHP(999); SpDefense(100); }
    } WHEN {
        TURN { MOVE(player, MOVE_SWIFT, WITH_RNG(RNG_DAMAGE_MODIFIER, 0)); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[1].damage, Q_4_12(1.5), results[0].damage);
    }
}

// --- Effecten per move ---

SINGLE_BATTLE_TEST("Cosmic: Swift mist nooit, ook niet tegen +6 ontwijking")
{
    PASSES_RANDOMLY(100, 100, RNG_ACCURACY);
    GIVEN {
        ASSUME(GetMoveAccuracy(MOVE_SWIFT) == 0);
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_SWIFT); }
        OPPONENT(SPECIES_WOBBUFFET) { Moves(MOVE_MINIMIZE, MOVE_CELEBRATE); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_MINIMIZE); MOVE(player, MOVE_SWIFT); }
        TURN { MOVE(opponent, MOVE_MINIMIZE); MOVE(player, MOVE_SWIFT); }
        TURN { MOVE(opponent, MOVE_MINIMIZE); MOVE(player, MOVE_SWIFT); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SWIFT, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SWIFT, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SWIFT, player);
        HP_BAR(opponent);
    }
}

SINGLE_BATTLE_TEST("Cosmic: Moonblast kan de Sp. Atk van het doelwit verlagen")
{
    PASSES_RANDOMLY(GetMoveAdditionalEffectById(MOVE_MOONBLAST, 0)->chance, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_MOONBLAST); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_MOONBLAST); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_MOONBLAST, player);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, opponent);
        MESSAGE("The opposing Wobbuffet's Sp. Atk fell!");
    }
}

SINGLE_BATTLE_TEST("Cosmic: Meteor Mash kan de Attack van de gebruiker verhogen")
{
    PASSES_RANDOMLY(20, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_METEOR_MASH); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_METEOR_MASH, hit: TRUE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_METEOR_MASH, player);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
        MESSAGE("Wobbuffet's Attack rose!");
    }
}

SINGLE_BATTLE_TEST("Cosmic: Meteor Beam laadt een beurt, verhoogt Sp. Atk en raakt de beurt erna")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_METEOR_BEAM); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_METEOR_BEAM, hit: TRUE); }
        TURN { SKIP_TURN(player); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_METEOR_BEAM, player);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
        MESSAGE("Wobbuffet's Sp. Atk rose!");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_METEOR_BEAM, player);
        HP_BAR(opponent);
    }
}

SINGLE_BATTLE_TEST("Cosmic: Comet Punch raakt 2 tot 5 keer")
{
    GIVEN {
        ASSUME(IsMultiHitMove(MOVE_COMET_PUNCH));
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_COMET_PUNCH); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_COMET_PUNCH, hit: TRUE, WITH_RNG(RNG_HITS, 5)); }
    } SCENE {
        HP_BAR(opponent);
        HP_BAR(opponent);
        HP_BAR(opponent);
        HP_BAR(opponent);
        HP_BAR(opponent);
        MESSAGE("The Pokémon was hit 5 times!");
    }
}

SINGLE_BATTLE_TEST("Cosmic: Cosmic Power verhoogt Defense en Sp. Def")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_COSMIC_POWER); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_COSMIC_POWER); }
    } THEN {
        EXPECT_EQ(player->statStages[STAT_DEF], DEFAULT_STAT_STAGE + 1);
        EXPECT_EQ(player->statStages[STAT_SPDEF], DEFAULT_STAT_STAGE + 1);
    }
}

SINGLE_BATTLE_TEST("Cosmic: Moonlight geneest de helft")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { HP(1); MaxHP(400); Moves(MOVE_MOONLIGHT); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_MOONLIGHT); }
    } SCENE {
        HP_BAR(player, damage: -200);
    }
}

SINGLE_BATTLE_TEST("Cosmic: Lunar Blessing geneest een kwart en heelt de status")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { HP(1); MaxHP(400); Status1(STATUS1_POISON); Moves(MOVE_LUNAR_BLESSING); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_LUNAR_BLESSING); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_LUNAR_BLESSING, player);
        HP_BAR(player, damage: -100);
        STATUS_ICON(player, none: TRUE);
    }
}

SINGLE_BATTLE_TEST("Cosmic: Lunar Dance laat de gebruiker flauwvallen en geneest de vervanger")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_LUNAR_DANCE); }
        PLAYER(SPECIES_WYNAUT) { HP(1); Status1(STATUS1_BURN); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_LUNAR_DANCE); SEND_OUT(player, 1); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_LUNAR_DANCE, player);
        MESSAGE("Wobbuffet fainted!");
        MESSAGE("Wynaut became cloaked in mystical moonlight!");
        HP_BAR(player);
        STATUS_ICON(player, none: TRUE);
    }
}

SINGLE_BATTLE_TEST("Cosmic: Trick Room laat de tragere eerst gaan")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Speed(10); Moves(MOVE_TRICK_ROOM, MOVE_CELEBRATE); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); Moves(MOVE_CELEBRATE); }
    } WHEN {
        TURN { MOVE(player, MOVE_TRICK_ROOM); MOVE(opponent, MOVE_CELEBRATE); }
        TURN { MOVE(player, MOVE_CELEBRATE); MOVE(opponent, MOVE_CELEBRATE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TRICK_ROOM, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
    }
}

SINGLE_BATTLE_TEST("Cosmic: Gravity maakt Flying-types raakbaar voor Ground")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Moves(MOVE_GRAVITY, MOVE_EARTHQUAKE); }
        OPPONENT(SPECIES_PIDGEY) { HP(999); MaxHP(999); }
    } WHEN {
        TURN { MOVE(player, MOVE_GRAVITY); }
        TURN { MOVE(player, MOVE_EARTHQUAKE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_GRAVITY, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_EARTHQUAKE, player);
        HP_BAR(opponent);
    }
}
