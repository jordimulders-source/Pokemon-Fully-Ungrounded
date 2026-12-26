#ifndef GUARD_GYM_STOET_H
#define GUARD_GYM_STOET_H

// Gym 6 (Bug, Rio de Saudade): De Stoet. Zie src/gym_stoet.c.
struct StoetTrom
{
    u8 x, y;
    u8 groep;
    u16 los;   // metatile als er niemand op staat
    u16 in;    // metatile als hij ingedrukt is
};

struct StoetGroep
{
    u16 vlag;           // gezet zodra alle trommels van deze groep tegelijk ingedrukt waren
    const u8 *script;   // opent de poort
};

void Stoet_SpelerBeweegt(u32 movementActionId);
bool32 Stoet_NaStap(void);

#endif // GUARD_GYM_STOET_H
