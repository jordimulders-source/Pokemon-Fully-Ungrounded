#!/usr/bin/env python3
"""Goedgekeurde stilstaande overworld aansluiten: python3 aansluiten.py <soort>:<pad met 3 vakken> ... Schrijft af/, graphics/ en de drie bronbestanden (slaat over wat er al staat)."""
import os,sys,re,shutil,numpy as np
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../../../..')
def pal(n,s): return [tuple(map(int,r.split())) for r in open(f'graphics/pokemon/{n}/{s}.pal').read().split('\n')[3:19]]
for arg in sys.argv[1:]:
    n,p=arg.split(':');N=n.capitalize();i=Image.open(p).convert('P') if Image.open(p).mode=='P' else Image.open(p).convert('RGBA');P=np.array(pal(n,'normal'))
    a=np.asarray(i.convert('RGBA')).astype(int).copy()
    if i.mode=='P': a[...,3]=(np.asarray(i)>0)*255
    G=np.where(a[...,3]>0,1+((P[1:]-a[...,None,:3])**2).sum(-1).argmin(-1),0).astype('uint8');afw=int(np.abs(P[G]-a[...,:3])[G>0].max())
    V=[]
    for k in range(3):
        h=G.shape[0];b=G[:,k*h:k*h+h];y,x=np.where(b);V.append(b[y.min():y.max()+1,x.min():x.max()+1])
    s=32 if max(max(v.shape) for v in V)<=32 else 64;W=Image.new('P',(3*s,s),0);W.putpalette([int(v) for c in P for v in c])
    for k in range(3): v=V[k];W.paste(Image.fromarray(v),(k*s+(s-v.shape[1])//2,s-(3 if s==32 else 4)-v.shape[0]))
    A=f'docs/concept/sprites/{n}/overworld/af/';os.makedirs(A,exist_ok=True)
    for q in(A+'overworld.png',f'graphics/pokemon/{n}/overworld.png'): W.save(q,bits=4)
    for t in('normal','shiny'):
        for q in(A,f'graphics/pokemon/{n}/'): shutil.copy(f'graphics/pokemon/{n}/{t}.pal',q+f'overworld_{t}.pal')
    f='src/data/graphics/pokemon.h';S=open(f).read();m=s//8
    if f'gObjectEventPic_{N}[]' not in S:
        S,c=re.subn(r'(    const u8 gMonFootprint_%s\[\].*?#endif //P_FOOTPRINTS\n)'%N,lambda r:r[1]+f'''#if OW_POKEMON_OBJECT_EVENTS
    OW_PIC_STORAGE const u32 gObjectEventPic_{N}[] = INCGFX_COMP("graphics/pokemon/{n}/overworld.png", ".4bpp", "-mwidth {m} -mheight {m}");
#if OW_PKMN_OBJECTS_SHARE_PALETTES == FALSE
    OW_PIC_STORAGE const u16 gOverworldPalette_{N}[] = INCGFX_U16("graphics/pokemon/{n}/overworld_normal.pal", ".gbapal");
    OW_PIC_STORAGE const u16 gShinyOverworldPalette_{N}[] = INCGFX_U16("graphics/pokemon/{n}/overworld_shiny.pal", ".gbapal");
#endif //OW_PKMN_OBJECTS_SHARE_PALETTES
#endif //OW_POKEMON_OBJECT_EVENTS
''',S,count=1,flags=re.S);assert c==1;open(f,'w').write(S)
    f='src/data/object_events/object_event_pic_tables_followers.h';S=open(f).read()
    if f'sPicTable_{N}[]' not in S:
        e=S.rindex('\n#endif //OW_POKEMON_OBJECT_EVENTS');S=S[:e].rstrip('\n')+f'\nstatic const struct SpriteFrameImage sPicTable_{N}[] = {{\n    overworld_ascending_frames(gObjectEventPic_{N}, {m}, {m}),\n}};\n'+S[e:];open(f,'w').write(S)
    f='src/data/pokemon/species_info/fu_families.h';S=open(f).read();a=f'        FOOTPRINT({N})\n';assert S.count(a)==1
    if f'sPicTable_{N},' not in S:
        open(f,'w').write(S.replace(a,a+f'''        OVERWORLD(
            sPicTable_{N},
            SIZE_{s}x{s},
            SHADOW_SIZE_{'M' if s==32 else 'L'},
            TRACKS_NONE,
            sAnimTable_Stilstaand,
            gOverworldPalette_{N},
            gShinyOverworldPalette_{N}
        )
'''))
    print(n,s,[v.shape[::-1] for v in V],'kleurafwijking max',afw)
