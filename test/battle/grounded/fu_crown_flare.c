#include "global.h"
#include "test/battle.h"
#include "test/overworld_script.h"
#include "evolution_scene.h"

// Fully Ungrounded: Crown Flare, signature Sunperor; Princadee evolueert zodra hij hem kent (Jordi, 20 dec).

TEST("Crown Flare: Fire, special, 80 power, 100 acc, 10 PP")
{
    EXPECT_EQ(GetMoveType(MOVE_CROWN_FLARE), TYPE_FIRE);
    EXPECT_EQ(GetMovePower(MOVE_CROWN_FLARE), 80);
    EXPECT_EQ(GetMoveAccuracy(MOVE_CROWN_FLARE), 100);
    EXPECT_EQ(GetMovePP(MOVE_CROWN_FLARE), 10);
    EXPECT_EQ(GetMoveCategory(MOVE_CROWN_FLARE), DAMAGE_CATEGORY_SPECIAL);
}

SINGLE_BATTLE_TEST("Crown Flare verhoogt altijd de Sp. Atk van de gebruiker")
{
    GIVEN {
        PLAYER(SPECIES_WOBBUFFET);
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(player, MOVE_CROWN_FLARE); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CROWN_FLARE, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_STATS_CHANGE, player);
    } THEN {
        EXPECT_EQ(player->statStages[STAT_SPATK], DEFAULT_STAT_STAGE + 1);
    }
}

TEST("Princadee evolueert in Sunperor zodra hij Crown Flare kent")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    ZeroPlayerPartyMons();
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_PRINCADEE, 45;
    );
    for (u32 i = 0; i < MAX_MON_MOVES; i++)
        SetMonMoveSlot(mon, MOVE_TACKLE, i);
    EXPECT_EQ(GetEvolutionTargetSpecies(mon, EVO_MODE_NORMAL, 0, NULL, NULL, CHECK_EVO), SPECIES_NONE);
    SetMonMoveSlot(mon, MOVE_CROWN_FLARE, 0);
    EXPECT_EQ(GetEvolutionTargetSpecies(mon, EVO_MODE_NORMAL, 0, NULL, NULL, CHECK_EVO), SPECIES_SUNPEROR);
}

TEST("Kiskiddo evolueert op level 18 in Princadee")
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];
    ZeroPlayerPartyMons();
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_KISKIDDO, 17;
    );
    EXPECT_EQ(GetEvolutionTargetSpecies(mon, EVO_MODE_NORMAL, 0, NULL, NULL, CHECK_EVO), SPECIES_NONE);
    RUN_OVERWORLD_SCRIPT(
        givemon SPECIES_KISKIDDO, 18;
    );
    EXPECT_EQ(GetEvolutionTargetSpecies(&gParties[B_TRAINER_PLAYER][1], EVO_MODE_NORMAL, 0, NULL, NULL, CHECK_EVO), SPECIES_PRINCADEE);
}
