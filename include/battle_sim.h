#ifndef GUARD_BATTLE_SIM_H
#define GUARD_BATTLE_SIM_H

// Fully Ungrounded: battle sim (aparte ROM, `make battlesim`; BATTLE_SIM komt uit de Makefile).
// Zelfde bron, data en gevechtsmotor als de hoofdgame; alleen het opstartpad en de menu's verschillen.
// Uitleg: docs/battle_sim/BATTLE_SIM.md

#ifndef BATTLE_SIM
#define BATTLE_SIM 0
#endif

struct Trainer;

extern u8 gBattleSimAutoplay; // alleen in de sim-ROM: de AI speelt ook de spelerskant (testscripts)

void CB2_BattleSim_Init(void);
const struct Trainer *BattleSim_GetOpponent(void);

#endif // GUARD_BATTLE_SIM_H
