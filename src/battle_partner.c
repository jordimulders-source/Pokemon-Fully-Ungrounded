#include "global.h"
#include "main.h"
#include "battle.h"
#include "battle_partner.h"
#include "data.h"
#include "difficulty.h"
#include "malloc.h"
#include "string_util.h"
#include "trainer_util.h"
#include "text.h"

#include "constants/abilities.h"
#include "constants/battle_ai.h"

#if !TESTING
const struct Trainer gBattlePartners[DIFFICULTY_COUNT][PARTNER_COUNT] =
{
#include "data/battle_partners.h"
};
#endif

#define STEVEN_OTID 61226

void FillPartnerParty(u16 trainerId)
{
    s32 i;

    ZeroPartyMons(gParties[B_TRAINER_PARTNER]);

    if (trainerId > TRAINER_PARTNER(PARTNER_NONE))
    {
        s32 lastIndex = AreMultiPartiesFullTeams() ? PARTY_SIZE : MULTI_PARTY_SIZE;

        const struct Trainer *partner = GetTrainerStructFromId(trainerId);
        struct TrainerGenerator partnerGen;
        MakePartnerGenerator(&partnerGen, partner);
        if (trainerId == TRAINER_PARTNER(PARTNER_STEVEN))
            partnerGen.otID = OTID_STRUCT_PRESET(STEVEN_OTID);
        for (i = 0; i < lastIndex && i < partner->partySize; i++)
        {
            GenerateMonFromTrainerMon(&gParties[B_TRAINER_PARTNER][i], &partner->party[i], &partnerGen);
        }
    }
}

// Fully Ungrounded: naam en klasse van een partner (gBattlePartners); stond in frontier_util.c
// (GetFrontierTrainerName/GetFrontierOpponentClass), dat met de Battle Frontier is verdwenen.
void GetBattlePartnerName(u8 *dst, u16 trainerId)
{
    s32 i = 0;

    if (trainerId > TRAINER_PARTNER(PARTNER_NONE))
    {
        const struct Trainer *partner = &gBattlePartners[GetBattlePartnerDifficultyLevel(trainerId)][trainerId - TRAINER_PARTNER(PARTNER_NONE)];
        for (i = 0; partner->trainerName[i] != EOS; i++)
            dst[i] = partner->trainerName[i];
    }
    dst[i] = EOS;
}

enum TrainerClassID GetBattlePartnerTrainerClass(u16 trainerId)
{
    if (trainerId > TRAINER_PARTNER(PARTNER_NONE))
        return gBattlePartners[GetBattlePartnerDifficultyLevel(trainerId)][trainerId - TRAINER_PARTNER(PARTNER_NONE)].trainerClass;
    return TRAINER_CLASS_PKMN_TRAINER_1;
}
