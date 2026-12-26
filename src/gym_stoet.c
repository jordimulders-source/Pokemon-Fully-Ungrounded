#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "event_scripts.h"
#include "field_camera.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "gym_stoet.h"
#include "script.h"
#include "sound.h"
#include "constants/event_object_movement.h"
#include "constants/event_objects.h"
#include "constants/map_groups.h"
#include "constants/songs.h"

/*
 * Gym 6 (Bug, Rio de Saudade): De Stoet.
 * Dansers sluiten achter de speler aan en lopen precies zijn pad na. De hele stand staat in de objecten zelf
 * (trainerRange_berryTreeId, bij deze NPC's verder ongebruikt), dus hij overleeft menu's, gevechten en opslaan
 * vanzelf en er zijn geen eigen variabelen of save-velden nodig. Opnieuw laden van de kaart = zaal opnieuw.
 *
 * Aansluiten gaat zoals bij Snake: de nieuwe danser komt vooraan, direct achter de speler. Bij de eerstvolgende stap
 * stapt hij de rij in en blijft de rest één tel staan. Zo hoeft er nooit iemand ergens heen te lopen.
 * De zaal en het bewijs dat je nooit vastloopt: tools/concept/kaarten/stoet.py en stoet_zoek.cpp.
 */

#define STOET_MAX    6
#define STOET_NR     0x07   // plek in de rij: 1 = direct achter de speler, 0 = niet in de stoet
#define STOET_WACHT  0x80   // is er net bij en staat nog naast de rij

#define sStoet trainerRange_berryTreeId

#include "data/gym_stoet.h"

static bool32 InStoetGym(void)
{
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_STRANDSTAD_GYM)
        && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_STRANDSTAD_GYM);
}

static struct ObjectEvent *Danser(u32 nr)
{
    for (u32 i = 0; i < OBJECT_EVENTS_COUNT; i++)
    {
        struct ObjectEvent *obj = &gObjectEvents[i];
        if (obj->active && !obj->isPlayer && obj->localId <= STOET_DANSERS && (obj->sStoet & STOET_NR) == nr)
            return obj;
    }
    return NULL;
}

static struct ObjectEvent *LaatstAangesproken(void)
{
    u32 id = GetObjectEventIdByLocalId(gSpecialVar_LastTalked);
    return id < OBJECT_EVENTS_COUNT ? &gObjectEvents[id] : NULL;
}

// Wordt aangeroepen op het moment dat de speler een beweging inzet: de stoet begint in hetzelfde beeldje en in hetzelfde tempo.
void Stoet_SpelerBeweegt(u32 actie)
{
    bool32 snel;

    if (actie >= MOVEMENT_ACTION_WALK_NORMAL_DOWN && actie <= MOVEMENT_ACTION_WALK_NORMAL_RIGHT)
        snel = FALSE;
    else if ((actie >= MOVEMENT_ACTION_PLAYER_RUN_DOWN && actie <= MOVEMENT_ACTION_PLAYER_RUN_RIGHT)
          || (actie >= MOVEMENT_ACTION_WALK_FAST_DOWN && actie <= MOVEMENT_ACTION_WALK_FAST_RIGHT))
        snel = TRUE;
    else
        return;
    if (!InStoetGym())
        return;

    s16 x = gObjectEvents[gPlayerAvatar.objectEventId].currentCoords.x;
    s16 y = gObjectEvents[gPlayerAvatar.objectEventId].currentCoords.y;
    for (u32 nr = 1; nr <= STOET_MAX; nr++)
    {
        struct ObjectEvent *obj = Danser(nr);
        if (obj == NULL)
            break;

        s16 oudX = obj->currentCoords.x, oudY = obj->currentCoords.y;
        enum Direction richting = GetDirectionToFace(oudX, oudY, x, y);
        ObjectEventForceSetHeldMovement(obj, snel ? GetWalkFastMovementAction(richting) : GetWalkNormalMovementAction(richting));
        x = oudX;
        y = oudY;
        if (obj->sStoet & STOET_WACHT)   // stapt nu pas de rij in: de rest wacht deze stap
        {
            obj->sStoet &= ~STOET_WACHT;
            break;
        }
    }
}

static bool32 IemandOp(s16 x, s16 y)
{
    struct ObjectEvent *speler = &gObjectEvents[gPlayerAvatar.objectEventId];
    if (speler->currentCoords.x == x && speler->currentCoords.y == y)
        return TRUE;
    for (u32 nr = 1; nr <= STOET_MAX; nr++)
    {
        struct ObjectEvent *obj = Danser(nr);
        if (obj == NULL)
            break;
        if (obj->currentCoords.x == x && obj->currentCoords.y == y)
            return TRUE;
    }
    return FALSE;
}

// Na elke stap: trommels indrukken en loslaten. TRUE = een poort gaat open (er loopt een script).
bool32 Stoet_NaStap(void)
{
    bool8 vol[ARRAY_COUNT(sStoetGroepen)];
    bool32 klank = FALSE;

    if (!InStoetGym())
        return FALSE;

    for (u32 g = 0; g < ARRAY_COUNT(sStoetGroepen); g++)
        vol[g] = !FlagGet(sStoetGroepen[g].vlag);

    for (u32 i = 0; i < ARRAY_COUNT(sStoetTrommels); i++)
    {
        const struct StoetTrom *trom = &sStoetTrommels[i];
        s16 x = trom->x + MAP_OFFSET, y = trom->y + MAP_OFFSET;

        if (FlagGet(sStoetGroepen[trom->groep].vlag))
            continue;
        bool32 op = IemandOp(x, y);
        u32 metatile = op ? trom->in : trom->los;
        if (!op)
            vol[trom->groep] = FALSE;
        if (MapGridGetMetatileIdAt(x, y) != metatile)
        {
            MapGridSetMetatileIdAt(x, y, metatile);
            CurrentMapDrawMetatileAt(x, y);
            klank |= op;
        }
    }
    if (klank)
        PlaySE(SE_M_BELLY_DRUM);

    for (u32 g = 0; g < ARRAY_COUNT(sStoetGroepen); g++)
    {
        if (vol[g])
        {
            FlagSet(sStoetGroepen[g].vlag);
            ScriptContext_SetupScript(sStoetGroepen[g].script);
            return TRUE;
        }
    }
    return FALSE;
}

// ---- specials (data/maps/Strandstad_Gym/scripts.inc)

// VAR_RESULT = TRUE als de aangesproken danser al in de stoet loopt
void Stoet_InStoet(void)
{
    struct ObjectEvent *obj = LaatstAangesproken();
    gSpecialVar_Result = obj != NULL && (obj->sStoet & STOET_NR) != 0;
}

void Stoet_SluitAan(void)
{
    struct ObjectEvent *obj = LaatstAangesproken();

    if (obj == NULL || (obj->sStoet & STOET_NR))
        return;
    for (u32 nr = STOET_MAX - 1; nr >= 1; nr--)   // iedereen schuift een plek op
    {
        struct ObjectEvent *ander = Danser(nr);
        if (ander != NULL)
            ander->sStoet++;
    }
    obj->sStoet = 1 | STOET_WACHT;
    SetTrainerMovementType(obj, MOVEMENT_TYPE_NONE);
}

// Wisselt een danser op zijn plek om voor een Pokémon (de vormen verschillen van maat en palet, dus een nieuw object met hetzelfde local id)
static struct ObjectEvent *Verpop(u32 nr, u32 graphicsId)
{
    struct ObjectEvent *obj = Danser(nr);
    u32 localId, elevation, id;
    s16 x, y;

    if (obj == NULL || obj->graphicsId == graphicsId)
        return obj;
    localId = obj->localId;
    x = obj->currentCoords.x;
    y = obj->currentCoords.y;
    elevation = obj->currentElevation;
    RemoveObjectEvent(obj);
    id = SpawnSpecialObjectEventParameterized(graphicsId, MOVEMENT_TYPE_NONE, localId, x, y, elevation);
    if (id >= OBJECT_EVENTS_COUNT)
        return NULL;
    gObjectEvents[id].sStoet = nr;
    return &gObjectEvents[id];
}

// Slot van zaal 3: de rups gaat liggen als cocons ...
void Stoet_Cocons(void)
{
    for (u32 nr = 1; nr <= STOET_MAX; nr++)
        Verpop(nr, OBJ_EVENT_GFX_SPECIES(METAPOD));
}

// ... en komt één voor één als vlinder overeind. VAR_0x8004 = plek in de rij, VAR_0x8005 = zijn local id
void Stoet_Vlinder(void)
{
    struct ObjectEvent *obj = Verpop(gSpecialVar_0x8004, OBJ_EVENT_GFX_SPECIES(BUTTERFREE));

    if (obj == NULL)
        return;
    obj->fixedPriority = TRUE;   // vliegt over de wagens en wanden heen
    gSprites[obj->spriteId].subspriteTableNum = 0;
    gSprites[obj->spriteId].oam.priority = 1;
    gSpecialVar_0x8005 = obj->localId;
}
