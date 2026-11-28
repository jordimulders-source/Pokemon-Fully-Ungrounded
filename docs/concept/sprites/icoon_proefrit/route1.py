"""Route 1 (bestaand icoon omkleuren), gedeeld gereedschap voor de batch van 28 nov.
Gebruik vanuit een soort-script:
    import route1 as R
    R.bouw(naam, orig_icon, front, pal, kleur, uit, f1_extra={}, f2_extra={})
- kleur(x,y,v) -> nieuwe index, in frame 1-coordinaten (frame 1 = y 0-31).
- Frame 2 wordt NIET apart gekleurd: elke pixel van het originele frame 2 krijgt de nieuwe kleur van de
  overeenkomende frame 1-pixel (lokale verschuiving gezocht door 5x5-vensters van het origineel te vergelijken),
  dus frame 2 beweegt precies zoals het origineel.
- f1_extra / f2_extra: {(x,y): index} pixelfixes/omkleuringen na de zones (y in 0-31 per frame); 0 = transparant.
Uitvoer in uit/: icon.png, icon_8x.png (front 4x | origineel 8x | frame 1 8x | frame 2 8x), icon_anim.gif, raster.txt."""
import os
from PIL import Image
RT='/home/user/Pokemon-Fully-Ungrounded/'
BG=(110,190,160)
def pal(k):
    L=open(RT+'graphics/pokemon/icon_palettes/pal%d.pal'%k).read().split('\n'); return [tuple(int(v) for v in L[3+i].split()[:3]) for i in range(16)]
def lees(p):
    im=Image.open(RT+p); return [[im.getpixel((x,y)) for x in range(32)] for y in range(64)]
def overeenkomst(o):
    """voor elke frame 2-pixel (x,y) -> (x1,y1) in frame 1 of None"""
    f1=o[:32]; f2=o[32:]; M={}
    offs=sorted([(dx,dy) for dx in range(-3,4) for dy in range(-4,5)],key=lambda d:abs(d[0])+abs(d[1]))
    for y in range(32):
        for x in range(32):
            v=f2[y][x]
            if not v: continue
            best=None;bs=-1
            for dx,dy in offs:
                X,Y=x+dx,y+dy
                if not(0<=X<32 and 0<=Y<32) or f1[Y][X]!=v: continue
                s=0
                for j in range(-2,3):
                    for i in range(-2,3):
                        a=f2[y+j][x+i] if 0<=y+j<32 and 0<=x+i<32 else 0
                        b=f1[Y+j][X+i] if 0<=Y+j<32 and 0<=X+i<32 else 0
                        s+=(a==b)
                if s>bs: bs=s;best=(X,Y)
            M[(x,y)]=best if bs>=15 else None
    return M
def rgba(im,P):
    a=Image.new('RGBA',im.size,(0,0,0,0))
    for y in range(im.height):
        for x in range(im.width):
            v=im.getpixel((x,y))
            if v: a.putpixel((x,y),P[v]+(255,))
    return a
def front_rgba(p):
    im=Image.open(RT+p).convert('P') if not p.endswith('png') else Image.open(RT+p)
    a=im.convert('RGBA')
    if im.mode=='P':
        for y in range(im.height):
            for x in range(im.width):
                if im.getpixel((x,y))==0: a.putpixel((x,y),(0,0,0,0))
    return a
def bouw(orig,front,pk,kleur,uit,f1_extra={},f2_extra={},orig_pal=None,dx=0):
    o=lees(orig); n=[[0]*32 for _ in range(64)]
    for y in range(32):
        for x in range(32):
            if o[y][x]: n[y][x]=kleur(x,y,o[y][x])
    for (x,y),v in f1_extra.items(): n[y][x]=v
    M=overeenkomst(o); los=[]
    for y in range(32):
        for x in range(32):
            if not o[32+y][x]: continue
            m=M[(x,y)]
            if m and o[m[1]][m[0]]==o[32+y][x]: n[32+y][x]=n[m[1]][m[0]] if (m not in f1_extra or n[m[1]][m[0]]) else kleur(x,m[1],o[32+y][x])
            else: n[32+y][x]=kleur(x,y,o[32+y][x]); los.append((x,y))
    for (x,y),v in f2_extra.items(): n[32+y][x]=v
    if dx: n=[[ (r[x-dx] if 0<=x-dx<32 else 0) for x in range(32)] for r in n]   # heel icoon verschuiven (midden-check)
    os.makedirs(uit,exist_ok=True)
    P=pal(pk); im=Image.new('P',(32,64),0); im.putpalette([c for t in P for c in t])
    for y in range(64):
        for x in range(32): im.putpixel((x,y),n[y][x])
    im.info['transparency']=0
    im.save(uit+'/icon.png',transparency=0)
    open(uit+'/raster.txt','w').write('\n'.join(''.join('.' if v==0 else '%x'%v for v in r) for r in n)+'\n')
    ic=rgba(im,P)
    oi=Image.open(RT+orig).copy(); OP=pal(orig_pal) if orig_pal is not None else P
    oc=rgba(oi,OP)
    fr=front_rgba(front).resize((256,256),Image.NEAREST)
    W=Image.new('RGB',(256*4+60,276),BG); W.paste(fr,(0,10),fr)
    for k,src in enumerate([oc.crop((0,0,32,32)),ic.crop((0,0,32,32)),ic.crop((0,32,32,64))]):
        c=src.resize((256,256),Image.NEAREST); W.paste(c,(276+k*266,10),c)
    W.save(uit+'/icon_8x.png')
    fs=[]
    for k in range(2):
        f=Image.new('RGB',(32,32),BG); c=ic.crop((0,32*k,32,32*k+32)); f.paste(c,(0,0),c); fs.append(f.resize((128,128),Image.NEAREST))
    fs[0].save(uit+'/icon_anim.gif',save_all=True,append_images=fs[1:],duration=250,loop=0)
    print('frame 2-pixels zonder overeenkomst (zone-kleur gebruikt):',los)
    for i,r in enumerate(n):
        s=''.join('.' if v==0 else '%x'%v for v in r)
        if s.strip('.'): print('%2d %s'%(i,s))
    return n
