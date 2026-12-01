#include "global.h"
#include "link.h"

// Fully Ungrounded: link-functies (kabel, draadloos, Union Room, Mystery Gift, Record Mixing) zijn uit de game.
// Wat hier staat is een minimale stub-laag voor code die nog naar de link-toestand vraagt (gevechten, ruilscène,
// menu's): er is nooit een verbinding, dus alles geeft "geen link" terug. Opruimen zodra er geen aanroepers meer zijn.

EWRAM_DATA struct LinkPlayer gLinkPlayers[MAX_RFU_PLAYERS] = {};
EWRAM_DATA u16 gBlockRecvBuffer[MAX_RFU_PLAYERS][BLOCK_BUFFER_SIZE / 2] = {};
EWRAM_DATA u8 gBlockSendBuffer[BLOCK_BUFFER_SIZE] = {};
EWRAM_DATA u16 gLinkType = 0;
COMMON_DATA u16 ALIGNED(4) gRecvCmds[MAX_RFU_PLAYERS][CMD_LENGTH] = {0};
COMMON_DATA u16 gSendCmd[CMD_LENGTH] = {0};
COMMON_DATA bool8 gReceivedRemoteLinkPlayers = 0;
COMMON_DATA u8 gWirelessCommType = 0;

void OpenLink(void)
{
}

void CloseLink(void)
{
    gReceivedRemoteLinkPlayers = FALSE;
    gWirelessCommType = 0;
}

u8 GetLinkPlayerCount(void)
{
    return 1;
}

u8 GetLinkPlayerCount_2(void)
{
    return 1;
}

u8 GetSavedPlayerCount(void)
{
    return 1;
}

u8 GetLinkPlayerCountAsBitFlags(void)
{
    return 1;
}

u8 GetMultiplayerId(void)
{
    return 0;
}

u8 BitmaskAllOtherLinkPlayers(void)
{
    return 0;
}

bool8 IsLinkMaster(void)
{
    return TRUE;
}

u32 GetLinkPlayerTrainerId(u8 who)
{
    return gLinkPlayers[who].trainerId;
}

bool8 IsLinkPlayerDataExchangeComplete(void)
{
    return TRUE;
}

bool8 SendBlock(u8 unused, const void *src, u16 size)
{
    return FALSE;
}

bool8 SendBlockRequest(u8 blockReqType)
{
    return FALSE;
}

u8 GetBlockReceivedStatus(void)
{
    return 0;
}

void ResetBlockReceivedFlags(void)
{
}

void ResetBlockReceivedFlag(u8 who)
{
}

bool8 IsLinkTaskFinished(void)
{
    return TRUE;
}

bool8 HasLinkErrorOccurred(void)
{
    return FALSE;
}

void SetLinkStandbyCallback(void)
{
}

void SetCloseLinkCallback(void)
{
}

void SetCloseLinkCallbackAndType(u16 type)
{
}

void ClearLinkCallback(void)
{
}

void ClearLinkCallback_2(void)
{
}

void CheckShouldAdvanceLinkState(void)
{
}

void SetBerryBlenderLinkCallback(void)
{
}

void SetLinkDebugValues(u32 seed, u32 flags)
{
}

void SetWirelessCommType0(void)
{
    gWirelessCommType = 0;
}

void SetWirelessCommType1(void)
{
}

u32 GetLinkRecvQueueLength(void)
{
    return 0;
}

void CB2_LinkError(void)
{
}

// Tijdelijk, zie link.h (Contests/Berry Blender/Trainer Hill).
EWRAM_DATA u8 gWirelessStatusIndicatorSpriteId = 0;

void LoadWirelessStatusIndicatorSpriteGfx(void)
{
}

void CreateWirelessStatusIndicatorSprite(u8 x, u8 y)
{
}

void DestroyWirelessStatusIndicatorSprite(void)
{
}

bool32 ReadTrainerHillAndValidate(void)
{
    return FALSE;
}
