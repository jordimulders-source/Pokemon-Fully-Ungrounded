// FU: eigen animatie-onderdelen voor Jab (Palpaca-lijn) en Showstopper (Cholucha).
// Scripts staan in data/battle_anim_scripts_fu_g.s. Showstopper hergebruikt de sprong, duik, inslag en
// salto van Hero Dive (src/battle_anim_fu_d.c, zonder komeet).
#include "global.h"
#include "battle_anim.h"
#include "battle_anim_fu_g.h"
#include "gpu_regs.h"
#include "sprite.h"
#include "constants/battle_anim.h"

// Schijnwerper op de gebruiker (de Flatter-spotlight staat altijd op het doelwit).
// Vooraf AnimTask_CreateSpotlight + donker maken, achteraf terug + AnimTask_RemoveSpotlight.
// args: x, y (t.o.v. de gebruiker), duur
static void SpriteCB_FuShowSpotlight(struct Sprite *sprite)
{
    SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG_ALL | WINOUT_WIN01_OBJ | WINOUT_WIN01_CLR | WINOUT_WINOBJ_BG_ALL | WINOUT_WINOBJ_OBJ);
    SetGpuRegBits(REG_OFFSET_DISPCNT, DISPCNT_OBJWIN_ON);
    gBattle_WIN0H = 0;
    gBattle_WIN0V = 0;
    SetGpuReg(REG_OFFSET_WIN0H, gBattle_WIN0H);
    SetGpuReg(REG_OFFSET_WIN0V, gBattle_WIN0V);

    sprite->data[0] = gBattleAnimArgs[2];
    InitSpritePosToAnimAttacker(sprite, FALSE);
    sprite->oam.objMode = ST_OAM_OBJ_WINDOW;
    sprite->invisible = TRUE;
    sprite->callback = AnimFlatterSpotlight_Step;
}

const struct SpriteTemplate gFuShowSpotlightSpriteTemplate =
{
    .tileTag = ANIM_TAG_SPOTLIGHT,
    .paletteTag = ANIM_TAG_SPOTLIGHT,
    .oam = &gOamData_AffineDouble_ObjNormal_64x64,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gSpotlightAffineAnimTable,
    .callback = SpriteCB_FuShowSpotlight,
};
