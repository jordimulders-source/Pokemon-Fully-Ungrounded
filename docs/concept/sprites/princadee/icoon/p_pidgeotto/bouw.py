"""Princadee-versie van het Pidgeotto-icoon: Pidgeotto-icoon per onderdeel omkleuren naar pal5.
Vorm, houding, omlijning en schaduwopbouw komen uit graphics/pokemon/pidgeotto/icon.png.
Gelogde pixelfixes: kuif linkerlob weg (gesloten kuif), oog 2x2 = front-oog 1-op-1 [rood glans / rood pupil 14], masker eronder 15, kuifpunt 2 px paars.
python3 bouw.py   (vanuit de repo-root)"""
import sys
from PIL import Image
SRC='graphics/pokemon/pidgeotto/icon.png'; OUT='docs/concept/sprites/princadee/icoon/p_pidgeotto/'
src=Image.open(SRC); S=src.load()
def palf(k):
    L=open(f'graphics/pokemon/icon_palettes/pal{k}.pal').read().split('\n')
    return [int(v) for i in range(16) for v in L[3+i].split()[:3]]
P5=palf(5)
# Pidgeotto (pal0): 2 lgrijs 3 wit 4 donkergeel 5 geel 6 rood 7 oranje a roze b lichtroze e donkergrijs f lijn
# pal5: 1 grijs 2 lgrijs 3 wit 6 bruin 7 tan 8 donkergoud 9 geel 10 rood 11 paars 12 lila 13 oranje 14 dgrijs 15 lijn
KLEUR={
 'kuif':     {0xa:13,0x6:10,0xe:10,0x7:13,0x5:9,0x4:13},
 'kuifbasis':{0xa:9,0x6:13,0xe:10},
 'punt':     {0xa:11},
 'masker':   {0x6:14,0xe:14},
 'wenkbrauw':{0xa:9,0x6:13,0xe:14},   # onderste kuifbasisrij: donkere streep = bovenkant masker boven het oog
 'snavel':   {0xb:14,0xa:14},
 'snaveltop':{0xb:2},
 'keel':     {0x5:3,0xa:3,0xe:2},
 'buik':     {0x6:9,0x5:9,0xe:8,0x4:8,0x7:9,0xa:8},
 'poot':     {0xa:14,0xb:2,0x3:2},
 'staart':   {0x5:10,0x7:13,0xa:10,0x4:10,0x6:10,0xe:14},
 'lijf':     {0x6:6,0x7:7,0xe:14,0x5:7,0x4:6,0xa:6},
}
# per frame: (dx,dy) van kop/kuifbasis t.o.v. frame 1; staart/lijf dy; punt; weg te halen lob; oog
F={1:dict(oy=0, hx=0,hy=0, by=0, punt=[(13,14),(14,14)], weg=[(9,13),(8,14),(9,14),(10,14),(8,15),(9,15)], dicht=[(8,16),(9,16)]),
   2:dict(oy=32,hx=-1,hy=1,by=-1,punt=[(12,14),(13,14)],weg=[(8,13),(7,14),(8,14),(9,14),(7,15),(8,15)], dicht=[(7,16),(8,16)])}
def deel(x,y,f):
    c=F[f]; hx,hy,by=c['hx'],c['hy'],c['by']
    if (x,y) in c['punt']: return 'punt'
    if (x>=19 and y<=21+by) or (x>=18 and y<=17+by): return 'staart'
    if f==2 and y>=24 and x<=9: return 'lijf'   # vleugelpunt omlaag in frame 2
    if y<=16 and x<=17: return 'kuif'
    if f==1 and y==17 and x<=16: return 'kuif' if x>=14 else 'kuifbasis'
    if f==2 and y==17 and x<=12: return 'kuif'
    if y==18+hy and x<=13+hx: return 'wenkbrauw'
    if y==17+hy and x<=13+hx: return 'kuifbasis'
    # kop (frame 1 rijen 19-22): snavel, masker, keel
    X,Y=x-hx,y-hy
    if 19<=Y<=22 and X<=13 or (Y==23 and X<=11):
        if S[x,y+c['oy']] in (0xb,) and Y==20: return 'snaveltop'
        if S[x,y+c['oy']] in (0xb,) or (S[x,y+c['oy']]==0xa and X<=7): return 'snavel'
        if Y<=20 or (Y==21 and X<=11): return 'masker'
        return 'keel'
    if y>=27 or (y==26 and (x<=10 or x>=18)) or (f==2 and y==26 and x<=10): return 'poot'
    if x<=14+(1 if y>=25 else 0) and y>=23+min(by,0): return 'buik'
    return 'lijf'
out=Image.new('P',(32,64),0); O=out.load(); log=[]
for f in (1,2):
    oy=F[f]['oy']
    for y in range(32):
        for x in range(32):
            v=S[x,y+oy]
            if v==0: continue
            if v==0xf: O[x,y+oy]=15; continue
            d=deel(x,y,f); m=KLEUR[d]
            if v not in m and d!='masker': log.append(f'f{f} ({x},{y}) {d} idx {v:x} niet in map'); m=KLEUR['lijf']
            O[x,y+oy]=m.get(v,6)
    c=F[f]
    for (x,y) in c['weg']: O[x,y+oy]=0
    for (x,y) in c['dicht']: O[x,y+oy]=15
    # oog: front-oog 1-op-1 2x2 [rood, glans / rood, pupil] op de plek van Pidgeotto's oog
    ex,ey=10+c['hx'],19+c['hy']
    O[ex,ey+oy]=10; O[ex+1,ey+oy]=3; O[ex,ey+1+oy]=10; O[ex+1,ey+1+oy]=14
    # zwart masker onder het oog (pupil 14 = front-pupil, lichter dan het masker)
    O[ex,ey+2+oy]=15; O[ex+1,ey+2+oy]=15
# rand dicht: elke gekleurde pixel die aan transparant grenst wordt 15
for f in (1,2):
    oy=F[f]['oy']; fix=[]
    for y in range(32):
        for x in range(32):
            if O[x,y+oy] in (0,15): continue
            for ddx,ddy in ((1,0),(-1,0),(0,1),(0,-1)):
                xx,yy=x+ddx,y+ddy
                if not(0<=xx<32 and 0<=yy<32) or O[xx,yy+oy]==0: fix.append((x,y)); break
    for x,y in fix: O[x,y+oy]=15; log.append(f'f{f} rand dicht ({x},{y})')
out.putpalette(P5+[0]*(768-48)); out.info['transparency']=0
out.save(OUT+'icon.png',transparency=0)
out.convert('RGBA').resize((256,512),Image.NEAREST).save(OUT+'icon_8x.png')
print('\n'.join(log))
