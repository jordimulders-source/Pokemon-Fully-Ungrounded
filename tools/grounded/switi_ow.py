"""Zet de bus en de bootjes van Switi Moksi City als losse figuren in de game (64x64, één beeld, elk een eigen palet van 15 kleuren).
Bron: de goedgekeurde tekening (tools/concept/kaarten/switimoksi6.py). Plek op de kaart: switimoksi_rom.py. Opnieuw draaien kan altijd; volgorde van L is vast (palettags)."""
import os,sys
import numpy as np
from PIL import Image
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../..')+'/'; os.chdir(R); sys.path.insert(0,R+'tools/concept/kaarten')
import switimoksi6 as m,gba
L='bus taxi taxi2 korjaal korjaal2'.split(); P='graphics/object_events/pics/misc/switi/'; S='src/data/object_events/'; os.makedirs(P,exist_ok=True)
def beeld(n):
    a=m.z.spul(n).a.astype(np.uint8); b=np.zeros((64,64,4),np.uint8); b[64-a.shape[0]:]=a; b[...,:3]&=0xF8; op=b[...,3]>0; c,k=np.unique(b[op][:,:3],axis=0,return_counts=True)
    q=(gba.reduce15(c,k.astype(float)) if len(c)>15 else c).astype(np.uint8); i=np.zeros((64,64),np.uint8); i[op]=((((b[op][:,None,:3].astype(float)-q[None])*gba.W3)**2).sum(-1)).argmin(1)+1
    im=Image.fromarray(i,'P'); im.putpalette([255,0,255]+q.ravel().tolist()+[0]*(45-3*len(q))); return im
def erbij(f,merk,tekst,voor):
    s=open(f).read()
    if merk in s: return
    assert s.count(voor)==1,(f,voor,s.count(voor)); open(f,'w').write(s.replace(voor,tekst+voor))
for i,n in enumerate(L):
    C='Switi'+n.capitalize(); U='SWITI_'+n.upper(); png=f'{P}{n}.png'; beeld(n).save(png,bits=4)
    erbij('include/constants/event_objects.h',f'OBJ_EVENT_GFX_{U},',f'    OBJ_EVENT_GFX_{U}, // Fully Ungrounded: Switi Moksi City (tools/grounded/switi_ow.py)\n','    NUM_OBJ_EVENT_GFX,\n')
    erbij('include/constants/event_objects.h',f'OBJ_EVENT_PAL_TAG_{U} ',f'#define OBJ_EVENT_PAL_TAG_{U:<24}0x{0x11B0+i:X} // Sielo: Switi Moksi City (tools/grounded/switi_ow.py)\n','#define OBJ_EVENT_PAL_TAG_HOOPA_RING ')
    erbij('src/event_object_movement.c',f'gObjectEventPal_{C},',f'    {{gObjectEventPal_{C}, OBJ_EVENT_PAL_TAG_{U}}},\n','    {gObjectEventPal_HoopaRing, ')
    erbij(S+'object_event_graphics.h',f'Pal_{C}[]',f'const u16 gObjectEventPal_{C}[] = INCGFX_U16("{png}", ".gbapal");\nconst u32 gObjectEventPic_{C}[] = INCGFX_U32("{png}", ".4bpp");\n','const u16 gObjectEventPal_Klunp[]')
    erbij(S+'object_event_pic_tables.h',f'sPicTable_{C}[]',f'static const struct SpriteFrameImage sPicTable_{C}[] = {{\n    obj_frame_tiles(gObjectEventPic_{C}),\n}};\n','static const struct SpriteFrameImage sPicTable_Klunp[]')
    erbij(S+'object_event_graphics_info.h',f'GraphicsInfo_{C} =',f'''const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{C} = {{
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_{U},
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 2048,
    .width = 64,
    .height = 64,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = TRUE,
    .compressed = FALSE,
    .tracks = TRACKS_NONE,
    .oam = &gObjectEventBaseOam_64x64,
    .subspriteTables = sOamTables_64x64,
    .anims = sAnimTable_Inanimate,
    .images = sPicTable_{C},
}};

''','const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Klunp = {')
    erbij(S+'object_event_graphics_info_pointers.h',f'GraphicsInfo_{C};',f'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{C};\n','extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Klunp;')
    erbij(S+'object_event_graphics_info_pointers.h',f'GFX_{U}]',f'    [OBJ_EVENT_GFX_{U}] = &gObjectEventGraphicsInfo_{C},\n','    [OBJ_EVENT_GFX_KLUNP] =')
