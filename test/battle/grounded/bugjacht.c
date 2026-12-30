#include "global.h"
#include "test/battle.h"

// Tests bij de fouten uit de grote bugjacht: elke fout hieronder liet het spel ooit crashen, vastlopen of iets anders doen dan de tekst belooft.

DOUBLE_BATTLE_TEST("Beaver Dam: a dam that breaks in another flood waits for its turn")
{
    GIVEN {
        PLAYER(SPECIES_BIBAREL) { HP(1); Speed(10); }
        PLAYER(SPECIES_BIBAREL) { HP(1); Speed(9); }
        PLAYER(SPECIES_MOONKEY) { Speed(5); }
        PLAYER(SPECIES_MOONKEY) { Speed(5); }
        OPPONENT(SPECIES_BIBAREL) { HP(1); Speed(8); }
        OPPONENT(SPECIES_MOONKEY) { HP(300); MaxHP(300); Speed(1); }
        OPPONENT(SPECIES_MOONKEY) { Speed(5); }
    } WHEN {
        TURN {
            MOVE(playerLeft, MOVE_BEAVER_DAM);
            MOVE(playerRight, MOVE_BEAVER_DAM);
            MOVE(opponentLeft, MOVE_BEAVER_DAM);
            MOVE(opponentRight, MOVE_TACKLE, target: playerLeft);
            SEND_OUT(playerLeft, 2);
            SEND_OUT(playerRight, 3);
            SEND_OUT(opponentLeft, 2);
        }
        TURN {}
    } SCENE {
        MESSAGE("Bibarel fainted!");
        MESSAGE("With no one to keep it up, Bibarel's dam burst!");
        MESSAGE("The opposing Bibarel was swept away by the flood!");
        MESSAGE("The opposing Bibarel fainted!");
        MESSAGE("The opposing Moonkey was swept away by the flood!");
        MESSAGE("With no one to keep it up, the opposing Bibarel's dam burst!");
        MESSAGE("Bibarel was swept away by the flood!");
        MESSAGE("Bibarel fainted!");
        MESSAGE("With no one to keep it up, Bibarel's dam burst!");
        MESSAGE("The opposing Moonkey was swept away by the flood!");
    }
}

SINGLE_BATTLE_TEST("Hole Up doesn't try to switch out without a teammate left")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY) { Ability(ABILITY_HOLE_UP); }
        OPPONENT(SPECIES_MOONKEY) { HP(1); }
        OPPONENT(SPECIES_MOONKEY);
    } WHEN {
        TURN { MOVE(player, MOVE_TACKLE); SEND_OUT(opponent, 1); }
        TURN { MOVE(player, MOVE_TACKLE); }
    } SCENE {
        MESSAGE("The opposing Moonkey fainted!");
        NOT ABILITY_POPUP(player, ABILITY_HOLE_UP);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_TACKLE, player);
    }
}

SINGLE_BATTLE_TEST("Fungal Control is blocked by Overcoat and Safety Goggles")
{
    enum Ability ability;
    enum Item item;
    PARAMETRIZE { ability = ABILITY_OVERCOAT; item = ITEM_NONE; }
    PARAMETRIZE { ability = ABILITY_OWN_TEMPO; item = ITEM_SAFETY_GOGGLES; }

    GIVEN {
        PLAYER(SPECIES_MOONKEY);
        OPPONENT(SPECIES_MOONKEY) { Ability(ability); Item(item); }
    } WHEN {
        TURN { MOVE(player, MOVE_FUNGAL_CONTROL, hit: TRUE); MOVE(opponent, MOVE_CELEBRATE); }
        TURN { MOVE(opponent, MOVE_CELEBRATE); }
    } SCENE {
        NOT ANIMATION(ANIM_TYPE_MOVE, MOVE_FUNGAL_CONTROL, player);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
    }
}

SINGLE_BATTLE_TEST("Foundation under Upper Realm lays a layer without raising stats")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY);
        PLAYER(SPECIES_MOONKEY) { Ability(ABILITY_FOUNDATION); }
        OPPONENT(SPECIES_MOONKEY) { Ability(ABILITY_UPPER_REALM); }
    } WHEN {
        TURN { SWITCH(player, 1); }
        TURN { MOVE(player, MOVE_DEMOLITION); }
    } THEN {
        EXPECT_EQ(player->statStages[STAT_DEF], DEFAULT_STAT_STAGE);
        EXPECT_EQ(player->statStages[STAT_SPDEF], DEFAULT_STAT_STAGE);
    }
}

DOUBLE_BATTLE_TEST("Pollen Puff heals an ally in Grassy Terrain")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY);
        PLAYER(SPECIES_MOONKEY) { MaxHP(400); HP(100); }
        OPPONENT(SPECIES_MOONKEY);
        OPPONENT(SPECIES_MOONKEY);
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_GRASSY_TERRAIN); }
        TURN { MOVE(playerLeft, MOVE_POLLEN_PUFF, target: playerRight); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_POLLEN_PUFF, playerLeft);
        HP_BAR(playerRight, damage: -200);
    }
}

DOUBLE_BATTLE_TEST("Snatched moves that affect both sides' partners give back control after the last target")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY) { Speed(4); }
        PLAYER(SPECIES_MOONKEY) { Speed(3); }
        OPPONENT(SPECIES_MOONKEY) { Speed(2); }
        OPPONENT(SPECIES_MOONKEY) { Speed(1); }
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_SNATCH); MOVE(opponentLeft, MOVE_HOWL); MOVE(opponentRight, MOVE_CELEBRATE); }
        TURN {}
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SNATCH, playerLeft);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponentRight);
    } THEN {
        EXPECT_EQ(playerLeft->statStages[STAT_ATK], DEFAULT_STAT_STAGE + 1);
        EXPECT_EQ(playerRight->statStages[STAT_ATK], DEFAULT_STAT_STAGE + 1);
        EXPECT_EQ(opponentLeft->statStages[STAT_ATK], DEFAULT_STAT_STAGE);
        EXPECT_EQ(opponentRight->statStages[STAT_ATK], DEFAULT_STAT_STAGE);
    }
}

SINGLE_BATTLE_TEST("Revival Blessing works after an earlier switch")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY) { HP(1); }
        PLAYER(SPECIES_MOONKEY);
        PLAYER(SPECIES_ABRA);
        OPPONENT(SPECIES_MOONKEY);
    } WHEN {
        TURN { MOVE(opponent, MOVE_TACKLE); SEND_OUT(player, 1); }
        TURN { SWITCH(player, 2); }
        TURN { MOVE(player, MOVE_REVIVAL_BLESSING, partyIndex: 0); }
    } SCENE {
        MESSAGE("Moonkey was revived and is ready to fight again!");
    }
}

AI_SINGLE_BATTLE_TEST("AI survives thinking about Beat Up with a small team")
{
    GIVEN {
        AI_FLAGS(AI_FLAG_CHECK_BAD_MOVE | AI_FLAG_CHECK_VIABILITY | AI_FLAG_TRY_TO_FAINT | AI_FLAG_OMNISCIENT);
        PLAYER(SPECIES_MOONKEY) { Moves(MOVE_BEAT_UP); }
        PLAYER(SPECIES_MOONKEY);
        PLAYER(SPECIES_MOONKEY);
        OPPONENT(SPECIES_MOONKEY) { Moves(MOVE_BEAT_UP, MOVE_CELEBRATE); }
    } WHEN {
        TURN { MOVE(player, MOVE_BEAT_UP); EXPECT_MOVE(opponent, MOVE_BEAT_UP); }
        TURN { MOVE(player, MOVE_BEAT_UP); EXPECT_MOVE(opponent, MOVE_BEAT_UP); }
    }
}

DOUBLE_BATTLE_TEST("A Pokémon recalled by Eject Button doesn't cheer for a KO")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY) { Speed(4); }
        PLAYER(SPECIES_MOONKEY) { Speed(3); }
        OPPONENT(SPECIES_MOONKEY) { Speed(2); Item(ITEM_EJECT_BUTTON); }
        OPPONENT(SPECIES_MOONKEY) { Speed(1); HP(1); }
        OPPONENT(SPECIES_MOONKEY) { Speed(1); }
        OPPONENT(SPECIES_MOONKEY) { Speed(1); }
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_EARTHQUAKE); SEND_OUT(opponentLeft, 2); SEND_OUT(opponentRight, 3); }
        TURN {}
    } SCENE {
        MESSAGE("The opposing Moonkey fainted!");
    }
}

SINGLE_BATTLE_TEST("Kelp Shroud stacks up to three layers that drain harder and also holds Grass types")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY) { Attack(1); }
        OPPONENT(SPECIES_IVYSAUR) { MaxHP(960); HP(960); Defense(999); }
    } WHEN {
        for (u32 i = 0; i < 4; i++)
            TURN { MOVE(player, MOVE_KELP_SHROUD); }
    } SCENE {
        MESSAGE("The opposing Ivysaur was shrouded in ghostly kelp!");
        HP_BAR(opponent, damage: 120);
        MESSAGE("The opposing Ivysaur is wrapped even tighter in kelp!");
        HP_BAR(opponent, damage: 160);
        MESSAGE("The opposing Ivysaur is wrapped even tighter in kelp!");
        HP_BAR(opponent, damage: 240);
        NOT MESSAGE("The opposing Ivysaur is wrapped even tighter in kelp!");
        HP_BAR(opponent, damage: 240);
    }
}

// De AI kende deze drie eigen statusmoves niet en gebruikte ze daardoor nooit
AI_SINGLE_BATTLE_TEST("AI uses Fungal Control, but not into Overcoat")
{
    enum Ability ability;

    PARAMETRIZE { ability = ABILITY_INNER_FOCUS; }
    PARAMETRIZE { ability = ABILITY_OVERCOAT; }

    GIVEN {
        AI_FLAGS(AI_FLAG_SMART_TRAINER | AI_FLAG_ABILITY_OMNISCIENCE);
        PLAYER(SPECIES_MOONKEY) { Ability(ability); Speed(1); Moves(MOVE_TACKLE, MOVE_HARDEN); }
        OPPONENT(SPECIES_MOONKEY) { Speed(5); Attack(1); Moves(MOVE_FUNGAL_CONTROL, MOVE_SCRATCH); }
    } WHEN {
        if (ability == ABILITY_OVERCOAT)
            TURN { MOVE(player, MOVE_TACKLE); NOT_EXPECT_MOVE(opponent, MOVE_FUNGAL_CONTROL); }
        else
            TURN { MOVE(player, MOVE_TACKLE); EXPECT_MOVE(opponent, MOVE_FUNGAL_CONTROL); }
    }
}

AI_SINGLE_BATTLE_TEST("AI uses Transmutation on a stronger target, but not twice")
{
    GIVEN {
        AI_FLAGS(AI_FLAG_SMART_TRAINER);
        PLAYER(SPECIES_SLAKING) { Speed(5); Moves(MOVE_CELEBRATE); }
        OPPONENT(SPECIES_ZIGZAGOON) { Speed(1); Moves(MOVE_TRANSMUTATION, MOVE_SCRATCH); }
    } WHEN {
        TURN { MOVE(player, MOVE_CELEBRATE); EXPECT_MOVE(opponent, MOVE_TRANSMUTATION); }
        TURN { MOVE(player, MOVE_CELEBRATE); NOT_EXPECT_MOVE(opponent, MOVE_TRANSMUTATION); }
    }
}

AI_SINGLE_BATTLE_TEST("AI keeps using Machine Learning while it is safe")
{
    GIVEN {
        AI_FLAGS(AI_FLAG_SMART_TRAINER);
        PLAYER(SPECIES_MOONKEY) { Speed(1); Moves(MOVE_CELEBRATE); }
        OPPONENT(SPECIES_PORYGON) { Speed(5); Moves(MOVE_MACHINE_LEARNING, MOVE_SWIFT); }
    } WHEN {
        TURN { MOVE(player, MOVE_CELEBRATE); EXPECT_MOVE(opponent, MOVE_MACHINE_LEARNING); }
        TURN { MOVE(player, MOVE_CELEBRATE); EXPECT_MOVE(opponent, MOVE_MACHINE_LEARNING); }
    }
}

AI_DOUBLE_BATTLE_TEST("AI uses Pack Howl when both allies attack with Attack")
{
    GIVEN {
        AI_FLAGS(AI_FLAG_SMART_TRAINER);
        PLAYER(SPECIES_MOONKEY) { Speed(3); Moves(MOVE_CELEBRATE); Attack(1); SpAttack(1); }
        PLAYER(SPECIES_MOONKEY) { Speed(4); Moves(MOVE_CELEBRATE); Attack(1); SpAttack(1); }
        OPPONENT(SPECIES_MOONKEY) { Speed(5); Moves(MOVE_PACK_HOWL, MOVE_SCRATCH); }
        OPPONENT(SPECIES_MOONKEY) { Speed(6); Moves(MOVE_SCRATCH); }
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_CELEBRATE); MOVE(playerRight, MOVE_CELEBRATE); EXPECT_MOVE(opponentLeft, MOVE_PACK_HOWL); }
    }
}

AI_DOUBLE_BATTLE_TEST("AI uses Primeval Ward in doubles when nothing threatens it")
{
    GIVEN {
        AI_FLAGS(AI_FLAG_SMART_TRAINER);
        PLAYER(SPECIES_MOONKEY) { Speed(3); Moves(MOVE_CELEBRATE, MOVE_SCRATCH); Attack(1); }
        PLAYER(SPECIES_MOONKEY) { Speed(4); Moves(MOVE_CELEBRATE, MOVE_SCRATCH); Attack(1); }
        OPPONENT(SPECIES_MOONKEY) { Speed(5); Attack(1); Moves(MOVE_PRIMEVAL_WARD, MOVE_SCRATCH); }
        OPPONENT(SPECIES_MOONKEY) { Speed(6); Moves(MOVE_SCRATCH); }
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_CELEBRATE); MOVE(playerRight, MOVE_CELEBRATE); EXPECT_MOVE(opponentLeft, MOVE_PRIMEVAL_WARD); }
    }
}

// Na een move die zijn categorie zelf kiest (Photon Geyser) telden statusmoves de beurt erna als aanval
SINGLE_BATTLE_TEST("Assault Vest still blocks status moves after a move with a dynamic category")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY) { Speed(1); Item(ITEM_ASSAULT_VEST); Moves(MOVE_PHOTON_GEYSER, MOVE_CELEBRATE); }
        OPPONENT(SPECIES_MOONKEY) { Speed(5); }
    } WHEN {
        TURN { MOVE(player, MOVE_PHOTON_GEYSER); }
        TURN { MOVE(player, MOVE_CELEBRATE, allowed: FALSE); MOVE(player, MOVE_PHOTON_GEYSER); }
    }
}

SINGLE_BATTLE_TEST("Assault Vest works right after a Future Sight from a benched user")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY) { Speed(1); }
        PLAYER(SPECIES_MOONKEY) { Speed(1); Item(ITEM_ASSAULT_VEST); Moves(MOVE_SCRATCH, MOVE_CELEBRATE); }
        OPPONENT(SPECIES_MOONKEY) { Speed(5); }
    } WHEN {
        TURN { MOVE(player, MOVE_FUTURE_SIGHT); }
        TURN { SWITCH(player, 1); }
        TURN { MOVE(player, MOVE_SCRATCH); }
        TURN { MOVE(player, MOVE_CELEBRATE, allowed: FALSE); MOVE(player, MOVE_SCRATCH); }
    }
}

SINGLE_BATTLE_TEST("Magic Bounce sends moves back without a failure message")
{
    enum Move move;

    PARAMETRIZE { move = MOVE_LEECH_SEED; }
    PARAMETRIZE { move = MOVE_FUNGAL_CONTROL; }
    PARAMETRIZE { move = MOVE_TOXIC; }
    PARAMETRIZE { move = MOVE_TAUNT; }

    GIVEN {
        PLAYER(SPECIES_MOONKEY) { Speed(5); }
        OPPONENT(SPECIES_MOONKEY) { Speed(1); Ability(ABILITY_MAGIC_BOUNCE); }
    } WHEN {
        TURN { MOVE(player, move, hit: TRUE); }
    } SCENE {
        NOT MESSAGE("But it failed!");
        ABILITY_POPUP(opponent, ABILITY_MAGIC_BOUNCE);
        if (move != MOVE_FUNGAL_CONTROL) // de teruggekaatste kan missen (60%)
            ANIMATION(ANIM_TYPE_MOVE, move, opponent);
    }
}

DOUBLE_BATTLE_TEST("Parting Shot bounced by the user's own ally doesn't break the next move")
{
    bool32 bank;

    PARAMETRIZE { bank = FALSE; }
    PARAMETRIZE { bank = TRUE; }

    GIVEN {
        PLAYER(SPECIES_MOONKEY) { Speed(5); }
        PLAYER(SPECIES_MOONKEY) { Speed(1); Ability(ABILITY_MAGIC_BOUNCE); }
        if (bank) PLAYER(SPECIES_MOONKEY) { Speed(1); }
        OPPONENT(SPECIES_MOONKEY) { Speed(3); }
        OPPONENT(SPECIES_MOONKEY) { Speed(2); }
    } WHEN {
        if (bank)
            TURN { MOVE(playerLeft, MOVE_PARTING_SHOT, target: playerRight); MOVE(opponentLeft, MOVE_SCRATCH, target: playerLeft); SEND_OUT(playerRight, 2); }
        else
            TURN { MOVE(playerLeft, MOVE_PARTING_SHOT, target: playerRight); MOVE(opponentLeft, MOVE_SCRATCH, target: playerLeft); }
    } SCENE {
        ABILITY_POPUP(playerRight, ABILITY_MAGIC_BOUNCE);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_PARTING_SHOT, playerRight);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRATCH, opponentLeft);
        HP_BAR(playerLeft);
    }
}

// Kan de gebruiker niet wisselen, dan moet de rest van de beurt gewoon doorgaan
SINGLE_BATTLE_TEST("U-turn without replacements still lets the target's item work")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY) { Speed(5); }
        OPPONENT(SPECIES_MOONKEY) { Speed(1); MaxHP(500); HP(251); Item(ITEM_SITRUS_BERRY); }
    } WHEN {
        TURN { MOVE(player, MOVE_U_TURN); MOVE(opponent, MOVE_CELEBRATE); }
        TURN {}
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_U_TURN, player);
        HP_BAR(opponent);
        ANIMATION(ANIM_TYPE_GENERAL, B_ANIM_HELD_ITEM_BERRY, opponent);
        ANIMATION(ANIM_TYPE_MOVE, MOVE_CELEBRATE, opponent);
    }
}

// De index van Damp overschreef die van de Aftermath-Pokémon; op de vierde plek schreef het spel buiten de lijst
DOUBLE_BATTLE_TEST("Damp in the last slot stops an ally's Aftermath")
{
    GIVEN {
        PLAYER(SPECIES_MOONKEY) { Speed(5); }
        PLAYER(SPECIES_MOONKEY) { Speed(4); }
        OPPONENT(SPECIES_MOONKEY) { Speed(1); HP(1); Ability(ABILITY_AFTERMATH); }
        OPPONENT(SPECIES_MOONKEY) { Speed(1); Ability(ABILITY_DAMP); }
    } WHEN {
        TURN { MOVE(playerLeft, MOVE_SCRATCH, target: opponentLeft); }
    } SCENE {
        ANIMATION(ANIM_TYPE_MOVE, MOVE_SCRATCH, playerLeft);
        ABILITY_POPUP(opponentRight, ABILITY_DAMP);
        NOT HP_BAR(playerLeft);
    } THEN {
        EXPECT_EQ(gAiPartyData->mons[B_SIDE_OPPONENT][0].ability, ABILITY_AFTERMATH);
    }
}
