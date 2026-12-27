"""Echte Game Freak-meubels (Emerald en FireRed) los van hun vloer geknipt, omgezet naar de kleurreeksen van een kamer.
Alles deelt dus kijkhoek, lijnkleur en schaduwkant. Eigen stukken: interieur.py, in dezelfde regels.
Vel met alle stukken: python3 -B echt.py uit.png"""
import struct,os,sys,colorsys
import numpy as np
from PIL import Image,ImageDraw
from eigen import C
REPO=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'))+'/'; R=REPO+'data/tilesets/'
SET=dict(G=('building','generic_building',1),F=('building_frlg','generic_building_1_frlg',0),P=('building','pokemon_center',1),D=('building_frlg','fan_club_daycare_frlg',1),V=('building','pokemon_fan_club',1),
 W=('building','pretty_petal_flower_shop',1),Z=('building','seashore_house',1),Y=('building','pokemon_day_care',1),R=('building_frlg','restaurant_hotel_frlg',1),L=('building','lab',1),B=('building','brendans_mays_house',1),S=('building','shop',1),K=('building','pokemon_school',1))
def _pal(d): return [[tuple(map(int,l.split()[:3])) for l in open(f'{d}/palettes/{i:02}.pal').read().split('\n')[3:19]] for i in range(16)]
def _tiles(d): a=np.array(Image.open(d+'/tiles.png'))&15; h,w=a.shape; return a.reshape(h//8,8,w//8,8).swapaxes(1,2).reshape(-1,8,8)
_c={}
def blad(k):
    """alle metatiles van een set: (n,16,16,3), plat op elkaar"""
    if k in _c: return _c[k]
    p,q,deel=SET[k]; p,q=R+'primary/'+p,R+'secondary/'+q; f='frlg' in p; n=640 if f else 512; a,b=_pal(p),_pal(q); z=7 if f else 6; P=np.array(a[:z]+b[z:],np.uint8); T=[_tiles(p),_tiles(q)]
    M=np.fromfile((q if deel else p)+'/metatiles.bin','<u2').reshape(-1,8); o=np.zeros((len(M),16,16,3),np.uint8)
    for i,m in enumerate(M):
        for j,e in enumerate(m):
            e=int(e); t=e&1023; l=T[t>=n]; t-=n*(t>=n)
            if t>=len(l): continue
            g=l[t][::-1 if e&2048 else 1,::-1 if e&1024 else 1]; x,y=j%2*8,j%4//2*8; v=o[i,y:y+8,x:x+8]; v[g>0]=P[e>>12][g[g>0]]
    _c[k]=o; return o
def lijn(a): a=a.astype(int); return (a.max(-1)<118)&(a[...,2]>=a[...,0])&(a.max(-1)-a.min(-1)<48)                 # het leiblauw van alle omlijningen
GROND=dict(G='4,2 5,2 6,2 7,2 13,2 14,2 15,2 1,3 2,3 3,3 1,2 9,2 6,13 3,18 6,18 11,18 12,18 13,18 14,18 3,19 4,19 5,19 11,19 9,29 11,29 12,29 4,17 5,17 0,2 5,0 13,0 12,0 8,1 10,12 7,19 4,22 1,25 9,28 14,31 15,31 1,29 0,29 2,29 12,1 13,1 10,1 3,26 13,3 11,17 3,16',
 F='1,0 2,0 3,0 4,0 9,0 10,0 11,0 12,0 0,2 8,2 0,4 1,4 2,4 3,4 4,4 10,4 0,8 1,8 2,8 9,7 8,6 11,6 9,6 9,10 1,11 0,11 8,10 10,10 3,10 11,9 8,13 9,13 11,12 12,12 6,16 7,16 8,16 9,16 10,16 0,17 1,17 2,17 11,18 13,18 8,19 9,19 11,21 12,21 5,4 14,5 1,16 11,10 13,12',
 P='2,0 6,0 7,0 0,2 5,2 7,2 9,2 0,3 1,3 2,3 8,3 9,3 10,3 11,3 12,3 0,4 1,4 2,4 3,4 4,4 0,1 3,1 7,1 11,1 13,1 14,1 11,0 12,2 15,2 0,6 1,6 3,6 7,6 11,6 12,6 13,6 6,7 7,7 11,7 13,7 6,8 14,8 15,8 1,12 5,12 13,12',
 D='7,0 8,0 15,0 0,1 2,1 4,1 5,1 6,1 10,1 11,1 12,1 2,2 3,2 4,2 2,3 3,3 10,3 11,3 13,3 4,4 5,5 6,5 0,5 13,6 14,6 10,6 10,8 11,8 12,8 14,9 15,9 6,9 7,9 13,8 4,0 12,0 9,0 5,3 6,3 14,2 15,2 13,2',
 V='1,0 2,0 3,0 4,0 5,0 6,0 1,1 2,1 4,1 12,1 13,1 1,2 2,2 9,2 10,2 11,2 12,2 0,3 1,3 2,3 3,3 4,3 7,3 9,3 10,3 11,3 12,3 13,3 14,3 3,5 11,5 5,6 6,6 4,2 5,2 8,2',
 W='1,0 2,0 3,0 8,0 9,0 10,0 11,0 12,0 0,1 1,1 2,1 3,1 8,1 9,1 10,1 11,1 10,2 0,2 1,2 2,2 14,3',Z='4,1 5,1 10,1 11,1 13,1 2,2 3,2 4,2 5,2 6,2 10,2 11,2 12,2 13,2 9,0 10,0 11,0 14,1',
 Y='1,0 2,0 4,0 5,0 6,0 7,0 8,0 9,0 10,1 14,1 11,2 12,2 13,2 6,2 3,3 8,3 9,3 10,3 11,4 12,0',R='13,1 14,1 0,2 1,2 5,1 6,1 7,1 5,2 6,2 7,2 8,2 9,2 1,3 2,3 5,4 12,4 15,4 4,5 5,5 6,5 10,5 11,5 13,3 14,3 4,0 5,0 12,0 13,0 15,0 0,6 1,5 14,0',
 L='2,0 3,0 4,0 5,0 8,0 10,0 6,2 10,2 11,2 12,3 13,3 14,3 15,3 6,4 7,4 14,4 15,4 2,5 5,5 7,6 9,6 10,6 15,6 10,7 15,7 10,5 15,5',
 B='1,0 4,0 5,0 6,0 7,0 0,1 5,1 6,1 8,1 5,3 6,3 13,3 14,3 5,4 13,4 12,5 7,7 8,7 9,7 11,7 12,7 0,8 1,8 2,8 9,9 8,10 3,10 4,10 5,10 0,2 5,2 8,2 9,2 14,9',
 S='4,1 1,1 5,1 12,1 3,2 4,2 8,3 9,3 3,4 10,4 11,4 12,4 13,4 8,6 9,6 0,7 1,7 8,7 9,7 5,3',K='1,0 2,0 3,0 4,0 0,1 3,1 0,2 1,2 9,1 10,1 8,0 9,0 8,3 9,3')
_g={}
def grond(k):
    if k not in _g: b=blad(k); _g[k]=b[[int(r)*16+int(c) for c,r in (q.split(',') for q in GROND[k].split()) if int(r)*16+int(c)<len(b)]]
    return _g[k]
def knip(k,*rijen,snij=(0,0,0,0),gat=(),houd=(),weg=(),ook=()):
    """rijen: per rij (kolom,rij,breedte) op het blad. snij: boven,links,onder,rechts eraf; gat: extra beginpunten die ook vloer zijn; houd: rechthoeken die blijven; weg: rechthoeken die leeg worden"""
    b=blad(k); a=np.concatenate([np.concatenate([b[r*16+c+i] for i in range(w)],1) for c,r,w in rijen],0); H,W=a.shape[:2]; g=np.zeros((H,W),bool)
    for y in range(0,H,16):                                      # vloer = pixel voor pixel gelijk aan een lege tegel op dezelfde plek
        for x in range(0,W,16): g[y:y+16,x:x+16]=(a[None,y:y+16,x:x+16]==grond(k)).all(-1).any(0)
    for q in ook: g|=(a==np.array(q)).all(-1)
    t,l,o,r=snij; a=a[t:H-o,l:W-r]; vr=g[t:H-o,l:W-r]&~lijn(a); H,W=a.shape[:2]; B=np.zeros((H,W),bool); D=lijn(a); rand=[(y,x) for y in range(H) for x in range(W) if y in(0,H-1) or x in(0,W-1)]
    for x0,y0,x1,y1 in houd: vr[y0:y1+1,x0:x1+1]=False; D[y0:y1+1,x0:x1+1]=False
    def vul(st):
        while st:
            y,x=st.pop()
            if 0<=y<H and 0<=x<W and vr[y,x] and not B[y,x]: B[y,x]=True; st+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    vul(rand+[(y,x) for x,y in gat])
    for _ in range(max(H,W)):                                    # losse vloerlijnen die van de rand komen
        n=0
        for y in range(H):
            for x in range(W):
                if D[y,x] and not B[y,x]:
                    f=lambda j,i:not(0<=j<H and 0<=i<W) or B[j,i]
                    if f(y-1,x) and f(y+1,x) and (f(y,x-1) or f(y,x+1)): B[y,x]=True; n+=1; vul([(y,x+1),(y,x-1)])
        if not n: break
    for x0,y0,x1,y1 in weg: B[y0:y1+1,x0:x1+1]=True
    m=~B; ys,xs=np.nonzero(m); c=C(xs.max()-xs.min()+1,ys.max()-ys.min()+1); c.a[...,:3]=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; c.a[...,3]=m[ys.min():ys.max()+1,xs.min():xs.max()+1]*255; return c
ST=dict(
 plantbol=('G',(2,2,1)),plantblik=('G',(10,2,1)),stoelL=('G',(11,2,1)),stoelR=('G',(12,2,1)),houtL=('G',(4,3,1)),houtR=('G',(12,3,1)),
 tafel=('G',(10,4,2),(2,5,2)),tafelstreep=('G',(12,4,2),(4,5,2)),kussen=('G',(4,4,1)),bed1=('G',(10,5,2),(2,6,2)),bed2=('G',(12,5,2),(4,6,2)),
 boekG=('G',(14,6,2),(6,7,2),(14,7,2)),spoel=('G',(12,6,2),(4,7,2)),laden=('G',(1,8,2)),glaskast=('G',(6,8,2),(14,8,2),(6,9,2)),potten=('G',(3,11,1)),
 tafel3=('G',(8,14,3),(0,15,3)),stronk=('G',(14,27,2),(6,28,2)),tafelF=('G',(6,29,2)),ladenF=('G',(12,27,2),(4,28,2)),
 geruit=('F',(0,1,2),(8,1,2)),blauwL=('F',(3,2,1)),blauwR=('F',(4,2,1)),spar=('F',(7,4,1)),bankje=('F',(8,4,3),(8,5,3)),aanrecht=('F',(1,3,2),(9,3,2)),kastF=('F',(6,3,2),(14,2,2)),
 varen=('F',(2,16,1)),potplant=('F',(3,16,1)),potje=('F',(2,12,1),(2,13,1)),boekF=('F',(3,3,2),(11,2,2)),stoelF=('F',(3,23,1)),stoelF2=('F',(3,22,1)),tafelF2=('F',(8,18,2),(0,19,2)),boek=('F',(7,15,1)),
 heler=('P',(2,2,2),(10,2,2)),heler2=('P',(8,4,2),(8,5,2)),glastafel=('P',(13,3,2),(5,4,2)),krukR=('P',(6,2,1)),krukG=('P',(4,3,1)),rek=('P',(13,2,2),(5,3,2)),plantC=('P',(10,0,1),(10,1,1)),plantC2=('P',(9,0,1),(9,1,1)),bankC=('P',(7,4,1),(7,5,1)),pc=('P',(5,6,1)),kaart=('P',(13,0,2),(5,1,2)),plantC3=('P',(6,9,1),(14,9,1)),
 lang=('D',(13,1,3),(5,2,3)),sofa=('D',(10,4,2)),sofaA=('D',(0,4,2)),sofaB=('D',(8,4,2)),poef=('D',(7,8,1)),kastD=('D',(4,3,1)),glasD=('D',(5,4,2)),
 sofaV=('V',(8,5,3)),stoelV=('V',(13,2,2)),stoelV2=('V',(5,3,2)),plantV=('V',(4,4,1),(12,4,1)),boekV=('V',(8,4,2)),
 rekW=('W',(3,2,2)),bloemtafel=('W',(3,3,2)),bloemtafel2=('W',(11,3,2)),bak=('W',(6,3,1)),krukW=('W',(13,3,1)),tulpen=('W',(7,1,1),(7,2,1)),bloemen=('W',(14,1,1),(14,2,1)),hangW=('W',(5,2,1),(5,3,1)),
 plankbank=('Z',(8,1,2)),plankbank2=('Z',(0,2,2)),bbq=('Z',(2,1,1)),brander=('Z',(7,2,1)),zak=('Z',(15,1,1)),
 laag=('Y',(9,2,2),(1,3,2)),krukY=('Y',(8,2,1)),krukY2=('Y',(0,3,1)),plantY=('Y',(5,2,1)),flessen=('Y',(0,4,2)),spiegel=('Y',(4,1,1)),
 rond=('R',(9,3,2),(1,4,2)),bord=('R',(3,4,1)),bord2=('R',(7,6,1)),stoelA=('R',(9,4,1)),fauteuil=('R',(0,3,1),(0,4,1)),kastR=('R',(6,4,1),),blauwF=('R',(5,6,1)),
 struik=('L',(14,2,1)),stoelL1=('L',(9,3,1)),doos=('L',(1,3,1)),bol=('L',(4,1,2)),boekL=('L',(8,1,2),(4,3,2)),stapel=('L',(2,3,1)),
 bedB=('B',(4,8,2),(0,9,2)),klok=('B',(7,2,1)),tafelB=('B',(10,1,2),(2,2,2)),groenL=('B',(9,1,1)),groenR=('B',(12,1,1)),kastB=('B',(11,3,2)),tv=('B',(9,5,1)),
 vitrine=('S',(8,2,2)),drank=('S',(11,2,2),(11,3,2)),bakS=('S',(1,6,2)),krukS=('S',(6,7,1)),automaat=('S',(7,7,1)),schooltafel=('K',(4,2,2)),bureau=('K',(12,0,1)))
LEEG=dict(laag=((4,27,27,31),),stronk=((0,29,1,31),(30,29,31,31),(2,31,3,31),(28,31,29,31)))      # stukjes vloer die binnen de omlijning zijn blijven zitten
VAST=dict(bed1=((6,1,25,3),(6,4,8,8),(23,4,25,8)))                                  # stukjes die dezelfde kleur hebben als de vloer erachter
def stuk(n,**k): s=ST[n]; return knip(s[0],*s[1:],weg=LEEG.get(n,()),houd=VAST.get(n,()),**k)
if __name__=='__main__':
    im=Image.new('RGB',(560,760),(150,175,150)); d=ImageDraw.Draw(im); x=y=4; h=0
    for n in ST:
        c=stuk(n); w=max(c.w,34)
        if x+w>555: x=4; y+=h+14; h=0
        im.paste(Image.fromarray(c.a[...,:3]),(x,y+10),Image.fromarray(c.a[...,3])); d.text((x,y-1),n,fill=(0,0,0)); x+=w+6; h=max(h,c.h)
    im.crop((0,0,560,y+h+14)).resize((1680,3*(y+h+14)),0).save(sys.argv[1])
