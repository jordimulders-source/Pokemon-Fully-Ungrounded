#include "global.h"
#include "test/battle.h"

// Fully Ungrounded: fysieke Cosmic-moves Re-entry, Moonfall, Supernova, Gravity Assist, Barycenter en Liftoff (Jordi, 20 dec).

TEST("Cosmic 4: de fysieke Cosmic-moves hebben de afgesproken kracht, accuracy, categorie en contact")
{
    static const struct { u16 move; u8 power; u8 accuracy; u8 pp; bool8 contact; } sMoves[] =
    {
        { MOVE_RE_ENTRY,       120, 100, 15, TRUE  },
        { MOVE_MOONFALL,       100,  85,  5, FALSE },
        { MOVE_SUPERNOVA,      130, 100,  5, TRUE  },
        { MOVE_GRAVITY_ASSIST,  80, 100, 10, TRUE  },
        { MOVE_BARYCENTER,      70, 100, 10, TRUE  },
        { MOVE_LIFTOFF,         75, 100, 15, TRUE  },
    };
    u32 i;
    for (i = 0; i < ARRAY_COUNT(sMoves); i++)
    {
        EXPECT_EQ(GetMoveType(sMoves[i].move), TYPE_COSMIC);
        EXPECT_EQ(GetMoveCategory(sMoves[i].move), DAMAGE_CATEGORY_PHYSICAL);
        EXPECT_EQ(GetMovePower(sMoves[i].move), sMoves[i].power);
        EXPECT_EQ(GetMoveAccuracy(sMoves[i].move), sMoves[i].accuracy);
        EXPECT_EQ(GetMovePP(sMoves[i].move), sMoves[i].pp);
        EXPECT_EQ(GetMovePriority(sMoves[i].move), 0);
        EXPECT_EQ(MoveMakesContact(sMoves[i].move), sMoves[i].contact);
    }
    EXPECT_EQ(GetMoveEffect(MOVE_RE_ENTRY), EFFECT_RECOIL);
    EXPECT_EQ(GetMoveRecoil(MOVE_RE_ENTRY), GetMoveRecoil(MOVE_FLARE_BLITZ));
    EXPECT(MoveHasAdditionalEffect(MOVE_RE_ENTRY, MOVE_EFFECT_BURN));
    EXPECT_EQ(GetMoveCriticalHitStage(MOVE_MOONFALL), GetMoveCriticalHitStage(MOVE_STONE_EDGE));
    EXPECT_EQ(GetMoveEffect(MOVE_GRAVITY_ASSIST), EFFECT_GRAVITY_ASSIST);
}

// --- Re-entry ---

SINGLE_BATTLE_TEST("Re-entry: de gebruiker krijgt 33% van de toegebrachte schade terug")
{
    s16 damage, recoil;
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_RE_ENTRY); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_RE_ENTRY, player);
        HP_BAR(opponent, captureDamage: &damage);
        HP_BAR(player, captureDamage: &recoil);
    } THEN {
        EXPECT_EQ(recoil, damage * 33 / 100);
    }
}

SINGLE_BATTLE_TEST("Re-entry: 10% kans op een brandwond")
{
    PASSES_RANDOMLY(10, 100, RNG_SECONDARY_EFFECT);
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_RE_ENTRY); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_RE_ENTRY, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_STATUS, B_ANIM_STATUS_BRN, opponent);
        STATUS_ICON(opponent, burn: TRUE);
    }
}

// --- Moonfall ---

SINGLE_BATTLE_TEST("Moonfall: hoge crit-kans (zoals Stone Edge)")
{
    PASSES_RANDOMLY(1, 8, RNG_CRITICAL_HIT);
    GIVEN {
        ASSUME(GetMoveCriticalHitStage(MOVE_MOONFALL) == 1);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_MOONFALL, hit: TRUE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_MOONFALL, player);
        MESSAGE("A critical hit!");
    }
}

// --- Supernova ---

SINGLE_BATTLE_TEST("Supernova: verlaagt Def en Sp. Def van de gebruiker met 1")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_SUPERNOVA); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SUPERNOVA, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_DEF], DEFAULT_STAT_STAGE - 1);
        EXPECT_EQ(player->statStages[STAT_SPDEF], DEFAULT_STAT_STAGE - 1);
        EXPECT_EQ(player->statStages[STAT_ATK], DEFAULT_STAT_STAGE);
    }
}

// --- Gravity Assist ---

SINGLE_BATTLE_TEST("Gravity Assist: rekent met de Speed van het doelwit, niet met de Atk van de gebruiker", s16 damage)
{
    u32 speed, attack;
    PARAMETRIZE { speed = 100; attack = 100; }
    PARAMETRIZE { speed = 200; attack = 100; }
    PARAMETRIZE { speed = 100; attack = 300; }
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Attack(attack); Speed(300); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(speed); }
    } WHEN {
        TURN { MOVE(player, MOVE_GRAVITY_ASSIST); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_GRAVITY_ASSIST, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_GT(results[1].damage, results[0].damage);
        EXPECT_EQ(results[2].damage, results[0].damage);
    }
}

SINGLE_BATTLE_TEST("Gravity Assist: Speed-boosts van het doelwit tellen mee", s16 damage)
{
    enum Move move;
    PARAMETRIZE { move = MOVE_CELEBRATE; }
    PARAMETRIZE { move = MOVE_AGILITY; }
    GIVEN {
        ASSUME_STAT_CHANGE(MOVE_AGILITY, speed: +2);
        PLAYER(SPECIES_WOBBUFFET) { Speed(1); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(100); }
    } WHEN {
        TURN { MOVE(opponent, move); MOVE(player, MOVE_GRAVITY_ASSIST); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_GRAVITY_ASSIST, player);
        HP_BAR(opponent, captureDamage: &results[i].damage);
    } FINALLY {
        EXPECT_MUL_EQ(results[0].damage, Q_4_12(2.0), results[1].damage);
    }
}

// --- Barycenter ---

SINGLE_BATTLE_TEST("Barycenter: na de treffer ruilen gebruiker en doelwit hun Speed")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Speed(6); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(10); }
    } WHEN {
        TURN { MOVE(opponent, MOVE_CELEBRATE); MOVE(player, MOVE_BARYCENTER); }
        TURN { MOVE(opponent, MOVE_SCRATCH); MOVE(player, MOVE_SCRATCH); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_BARYCENTER, player);
        HP_BAR(opponent);
        MESSAGE("Wobbuffet switched Speed with its target!");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRATCH, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRATCH, opponent);
    } THEN {
        EXPECT_EQ(player->speed, 10);
        EXPECT_EQ(opponent->speed, 6);
    }
}

SINGLE_BATTLE_TEST("Barycenter: geen ruil als het doelwit flauwvalt")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET) { Speed(6); }
        OPPONENT(SPECIES_WOBBUFFET) { Speed(10); HP(1); }
        OPPONENT(SPECIES_WYNAUT) { Speed(1); }
    } WHEN {
        TURN { MOVE(player, MOVE_BARYCENTER); SEND_OUT(opponent, 1); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_BARYCENTER, player);
        HP_BAR(opponent);
        NOT MESSAGE("Wobbuffet switched Speed with its target!");
    } THEN {
        EXPECT_EQ(player->speed, 6);
    }
}

// --- Liftoff ---

SINGLE_BATTLE_TEST("Liftoff: het doelwit zweeft en Ground-moves missen")
{
    GIVEN {
        ASSUME(GetMoveType(MOVE_EARTHQUAKE) == TYPE_GROUND);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WYNAUT);
    } WHEN {
        TURN { MOVE(player, MOVE_LIFTOFF); }
        TURN { MOVE(player, MOVE_EARTHQUAKE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_LIFTOFF, player);
        HP_BAR(opponent);
        MESSAGE("The opposing Wynaut was hurled into the air!");
        MESSAGE("Wobbuffet used Earthquake!");
        NONE_OF {
            ANIMATION(ANIM_TYPE_MOVE, MOVE_EARTHQUAKE, player);
            HP_BAR(opponent);
        }
    }
}

SINGLE_BATTLE_TEST("Liftoff: moves met lage accuracy raken het zwevende doelwit altijd")
{
    GIVEN {
        ASSUME(GetMoveAccuracy(MOVE_SCREECH) < 100);
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WYNAUT);
    } WHEN {
        TURN { MOVE(player, MOVE_LIFTOFF); }
        TURN { MOVE(player, MOVE_SCREECH, hit: FALSE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_LIFTOFF, player);
        MESSAGE("The opposing Wynaut was hurled into the air!");
        MESSAGE("Wobbuffet used Screech!");
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCREECH, player);
        NOT MESSAGE("The opposing Wynaut avoided the attack!");
    }
}

SINGLE_BATTLE_TEST("Liftoff: geen zweven onder Gravity")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WYNAUT);
    } WHEN {
        TURN { MOVE(opponent, MOVE_GRAVITY); MOVE(player, MOVE_LIFTOFF); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_GRAVITY, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_LIFTOFF, player);
        HP_BAR(opponent);
        NOT MESSAGE("The opposing Wynaut was hurled into the air!");
    }
}

SINGLE_BATTLE_TEST("Liftoff: geen zweven bij soorten waar Telekinesis niet werkt")
{
    GIVEN {
        ASSUME(IsTelekinesisBannedSpecies(SPECIES_DIGLETT));
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_DIGLETT);
    } WHEN {
        TURN { MOVE(player, MOVE_LIFTOFF); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_LIFTOFF, player);
        HP_BAR(opponent);
        NOT MESSAGE("The opposing Diglett was hurled into the air!");
    }
}
