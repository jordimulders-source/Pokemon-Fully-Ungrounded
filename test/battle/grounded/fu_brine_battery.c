#include "global.h"
#include "test/battle.h"

// FU: Brine Battery (Silicobra-lijn) = Ice- en Water-moves doen niets, genezen 1/4 HP en laden hem op.

SINGLE_BATTLE_TEST("Brine Battery heals 25% and charges when hit by Ice or Water moves")
{
    enum Move move;
    PARAMETRIZE { move = MOVE_ICE_BEAM; }
    PARAMETRIZE { move = MOVE_SURF; }
    GIVEN {
        ASSUME(GetMoveType(MOVE_ICE_BEAM) == TYPE_ICE);
        ASSUME(GetMoveType(MOVE_SURF) == TYPE_WATER);
        PLAYER(SPECIES_SALTICONDA) { Ability(ABILITY_BRINE_BATTERY); HP(1); MaxHP(100); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, move); }
    } SCENE {
        ABILITY_POPUP(player, ABILITY_BRINE_BATTERY);
        HP_BAR(player, damage: -25);
    } THEN {
        EXPECT_EQ(player->hp, 26);
        EXPECT(player->volatiles.chargeTimer == 1);
    }
}

SINGLE_BATTLE_TEST("Brine Battery doubles only the next Electric move, also when charged at full HP")
{
    s16 dmg[3];
    GIVEN {
        ASSUME(GetMoveType(MOVE_THUNDER_SHOCK) == TYPE_ELECTRIC);
        PLAYER(SPECIES_SALTICONDA) { Ability(ABILITY_BRINE_BATTERY); }
        OPPONENT(SPECIES_WOBBUFFET) { HP(999); MaxHP(999); }
    } WHEN {
        TURN { MOVE(player, MOVE_THUNDER_SHOCK, secondaryEffect: FALSE); }
        TURN { MOVE(opponent, MOVE_SURF); }
        TURN { MOVE(player, MOVE_THUNDER_SHOCK, secondaryEffect: FALSE); }
        TURN { MOVE(player, MOVE_THUNDER_SHOCK, secondaryEffect: FALSE); }
    } SCENE {
        HP_BAR(opponent, captureDamage: &dmg[0]);
        ABILITY_POPUP(player, ABILITY_BRINE_BATTERY);
        NOT HP_BAR(player);
        HP_BAR(opponent, captureDamage: &dmg[1]);
        HP_BAR(opponent, captureDamage: &dmg[2]);
    } THEN {
        EXPECT_MUL_EQ(dmg[0], Q_4_12(2.0), dmg[1]);
        EXPECT_EQ(dmg[0], dmg[2]);
    }
}

SINGLE_BATTLE_TEST("Brine Battery does not absorb other types")
{
    GIVEN {
        PLAYER(SPECIES_SALTICONDA) { Ability(ABILITY_BRINE_BATTERY); }
        OPPONENT(SPECIES_WOBBUFFET);
    } WHEN {
        TURN { MOVE(opponent, MOVE_DRAGON_PULSE); }
    } SCENE {
        NOT ABILITY_POPUP(player, ABILITY_BRINE_BATTERY);
        HP_BAR(player);
    }
}
