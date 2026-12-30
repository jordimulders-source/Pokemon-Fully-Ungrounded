"""Zet de overworlds van de gymleaders in de game: graphics, palet, tabellen (alleen stilstaande frames, zoals Brawly in Emerald).
Bron: docs/concept/sprites/gymleaders/<naam>/af/<naam>_overworld.png. Opnieuw draaien kan altijd; een nieuwe leader komt achteraan in L.
Hun plek op het podium: LEIDERS in tools/grounded/maptools/gymzalen.py."""
import os, shutil
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../..')+'/'; os.chdir(R)
L='salvador ignacio amara siouxsie joaninha ray cosmo nieves'.split()   # volgorde vast: palettags tellen door
P='graphics/object_events/pics/people/gym_leaders/'; S='src/data/object_events/'
def erbij(f,merk,tekst,voor):
    s=open(f).read()
    if merk in s: return
    assert s.count(voor)==1,(f,voor,s.count(voor)); open(f,'w').write(s.replace(voor,tekst+voor))
for i,n in enumerate(L):
    C='Leader'+n.capitalize(); U='LEADER_'+n.upper(); png=f'{P}{n}.png'; shutil.copy(f'docs/concept/sprites/gymleaders/{n}/af/{n}_overworld.png',png)
    erbij('include/constants/event_objects.h',f'OBJ_EVENT_GFX_{U},',f'    OBJ_EVENT_GFX_{U}, // Fully Ungrounded: gymleader (tools/grounded/leaders_ow.py)\n','    NUM_OBJ_EVENT_GFX,\n')
    erbij('include/constants/event_objects.h',f'OBJ_EVENT_PAL_TAG_{U} ',f'#define OBJ_EVENT_PAL_TAG_{U:<24}0x{0x11A2+i:X} // Sielo: gymleader (tools/grounded/leaders_ow.py)\n','#define OBJ_EVENT_PAL_TAG_HOOPA_RING ')
    erbij('src/event_object_movement.c',f'gObjectEventPal_{C},',f'    {{gObjectEventPal_{C}, OBJ_EVENT_PAL_TAG_{U}}},\n','    {gObjectEventPal_HoopaRing, ')
    erbij(S+'object_event_graphics.h',f'Pal_{C}[]',f'const u16 gObjectEventPal_{C}[] = INCGFX_U16("{png}", ".gbapal");\nconst u32 gObjectEventPic_{C}[] = INCGFX_U32("{png}", ".4bpp", "-mwidth 2 -mheight 4");\n','const u16 gObjectEventPal_Klunp[]')
    erbij(S+'object_event_pic_tables.h',f'sPicTable_{C}[]',f'static const struct SpriteFrameImage sPicTable_{C}[] = {{\n'+''.join(f'    overworld_frame(gObjectEventPic_{C}, 2, 4, {k}),\n' for k in (0,1,2,0,0,1,1,2,2))+'};\n','static const struct SpriteFrameImage sPicTable_Klunp[]')
    erbij(S+'object_event_graphics_info.h',f'GraphicsInfo_{C} =',f'''const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{C} = {{
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_{U},
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 256,
    .width = 16,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .compressed = FALSE,
    .tracks = TRACKS_FOOT,
    .oam = &gObjectEventBaseOam_16x32,
    .subspriteTables = sOamTables_16x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_{C},
}};

''','const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Klunp = {')
    erbij(S+'object_event_graphics_info_pointers.h',f'GraphicsInfo_{C};',f'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{C};\n','extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Klunp;')
    erbij(S+'object_event_graphics_info_pointers.h',f'GFX_{U}]',f'    [OBJ_EVENT_GFX_{U}] = &gObjectEventGraphicsInfo_{C},\n','    [OBJ_EVENT_GFX_KLUNP] =')
