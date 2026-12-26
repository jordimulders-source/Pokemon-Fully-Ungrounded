#ifndef GUARD_FU_DUNGEONS_H
#define GUARD_FU_DUNGEONS_H

// Fully Ungrounded: de dungeons van Sielo, elk met een eigen mechaniek.
// Tabellen: src/data/fu_dungeons.h (uit tools/concept/kaarten/dungeons.py); uitleg: docs/concept/kaarten/dungeons/README.md
bool32 FuDungeon_TryInteract(void);
bool32 FuDungeon_TryStep(void);
void FuDungeon_PerStepCallback(u8 taskId);
void FuDungeon_Enter(void);
void FuDungeon_Load(void);
void FuDungeon_DoAction(void);

#endif // GUARD_FU_DUNGEONS_H
