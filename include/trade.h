#ifndef GUARD_TRADE_H
#define GUARD_TRADE_H

#include "link.h"
#include "constants/trade.h"

#define TRADEMON_FROM_PC 1

extern struct Mail gTradeMail[PARTY_SIZE];
extern u8 gSelectedTradeMonPositions[2];

extern const u16 gTradePlatform_Tilemap[];
extern const struct WindowTemplate gTradeEvolutionSceneYesNoWindowTemplate;

void InitTradeSequenceBgGpuRegs(void);
void LinkTradeDrawWindow(void);
void LoadTradeAnimGfx(void);
void DrawTextOnTradeWindow(u8 windowId, const u8 *str, u8 speed);

#endif //GUARD_TRADE_H
