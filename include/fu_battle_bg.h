#ifndef GUARD_FU_BATTLE_BG_H
#define GUARD_FU_BATTLE_BG_H

// Levende gevechtsachtergronden (docs/concept/GEVECHTSACHTERGRONDEN.md)
enum FuBattleBg
{
    FU_BG_NONE,
    FU_BG_SALTERRA,
    FU_BG_JUNGLE,
    FU_BG_HELADO,
    FU_BG_KOSMOS,
    FU_BG_SALTERRA_NAT, // Salterra in de regentijd
    FU_BG_KRUINWOUD,    // Canopia
    FU_BG_ASTRAZONAS,
    FU_BG_NEVELWOUD,    // Shady Woods
    FU_BG_RODELAGUNE,   // Locro Lagoon
    FU_BG_MEERROUTE,    // Orilla Walk
    FU_BG_ZEEROUTE,     // Azul Strait
    FU_BG_CACTUSWOESTIJN, // Pincho Road
    FU_BG_KLOVEN,       // Cumbia Canyon
    FU_BG_WOESTIJNROUTE, // Dulce Dunes
    FU_BG_STRANDROUTE,  // Marea Coast
    FU_BG_WATERVAL,     // Garganta Falls
    FU_BG_HOOGVLAKTE,   // Altiplano Trail
    FU_BG_SNEEUWTOPPEN, // Dientes Blancos
    FU_BG_KLEURENBERG,  // Painted Mountains
    FU_BG_BERGROUTE,    // Nevado Pass
    FU_BG_VERDRONKENWOUD, // Igapó Forest
    FU_BG_FEEWERELD,    // Gnometopia
    FU_BG_KRIMPWERELD,  // Hormiga Fields
    FU_BG_ZWAMMENRIJK,  // Shroomville
    FU_BG_WOLKEN,       // Cloud Concourse
    FU_BG_IJSGROT,      // Mirror Cave
    FU_BG_LAGUNEGROT,   // Geyser Grotto
    FU_BG_KRATERGROT,   // The Stargazer
    FU_BG_SPOOKTUNNEL,  // Midnight Line
    FU_BG_ONWEERSMOERAS, // Blackout Bog
    FU_BG_SCHROOTHOOP,  // Station Unknown
    FU_BG_GYM_GROUND,
    FU_BG_GYM_FIRE,
    FU_BG_GYM_BUG,
    FU_BG_GYM_GRASS,
    FU_BG_GYM_DRAGON,
    FU_BG_GYM_ICE,
    FU_BG_GYM_POISON,
    FU_BG_GLETSJER,     // Hielo Viejo
    FU_BG_GLETSJERGROT, // Meltwater Cave
    FU_BG_ONDERWATER, // alle duikplekken
    FU_BG_COUNT,
};

extern u8 gFuBattleBgForce; // alleen voor testscripts: dwingt een scene af

bool32 FuBattleBg_Load(void);
bool32 FuBattleBg_IsActive(void);
void FuBattleBg_Stop(void);
void FuBattleBg_Reset(void);
void FuBattleBg_Update(void);
void FuBattleBg_UpdateSceneOnly(u32 dim, u16 dimColor, bool32 baked);
void FuBattleBg_VBlank(void);
void FuBattleBg_End(void);
bool32 FuBattleBg_FinaleDue(void);
bool32 FuBattleBg_FinaleRuns(void);
void FuBattleBg_PrepareFinale(void);
bool32 FuBattleBg_RunFinale(u32 moment);

#endif // GUARD_FU_BATTLE_BG_H
