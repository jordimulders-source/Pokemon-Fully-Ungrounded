"""Ronde 4 van Switi Moksi City: kramen en huizen opnieuw getekend (Jordi, 31 dec: "marktkramen die 2d zijn met nep spullen, huizen die deels
afgeknipt zijn aan de bovenkant of aan de zijkant, perspectief dat wederom niet klopt").
Vaste opbouw: dak in één rechte lijn van nok naar goot (nooit een knik naar recht omlaag), goot met schaduw op de muur, muur recht van voren, plint op de grond.
python3 switi_bouw4.py <uit.png> = proefvel in een stukje kaart"""
import sys,math
import numpy as np
from eigen import C,hx
import switi_geb3 as g3
from switi_natuur4 import rand
from switi_geb import HOUT,WIT_,ROOD,BLW,GROENL,GOUD_,RUIT,DAKG,BAKST
from switi_geb2 import LEI,ROZ as ROZE
from switi_geb import STRO_ as STRO,GROENL as GROEN
PAN=BAKST; GEEL=GOUD_; TEAK=HOUT
def lijn_(a,b,y0,y1,y): return a+(b-a)*(y-y0)/max(1,y1-y0)
def dakvorm(c,x0,x1,y0,y1,ins,R,soort,krul=0,goot=WIT_,nok=None):
    """voorvlak van een schilddak, zoals je er schuin bovenop kijkt: nok boven (smaller), goot onder (breder). De zijkanten lopen in één lijn van
    nok naar goot. Links een lichte en rechts een donkere hoekbalk geven de ronding; krul>0 = holle lijn met opwippende hoeken."""
    nok=nok or R; n=y1-y0
    for y in range(y0,y1+1):
        t=(y-y0)/n; q=t if not krul else t**1.7*.75+t*.25; k=ins*(1-q); a,b=round(x0+k),round(x1-k)
        for x in range(a,b+1):
            r=(y1-y)%8; s=0 if t<.16 else 1
            if soort=='pan': rij=(y1-y)//8; v=(x+(rij%2)*4)%8; s=2 if r==0 else (0 if v in(2,3) and r>2 else s) if v!=7 else 2
            elif soort=='lei': rij=(y1-y)//4; v=(x+(rij%2)*4)%8; s=2 if (y1-y)%4==0 or v==7 else 0 if rij%4==1 and (x+4)//8%4==1 else s
            elif soort=='zink': v=x%8; s=2 if v==7 else 0 if v==0 else s
            elif soort=='stro': v=(x*5+y*3)%16; s=2 if r==0 or (r==1 and x%4<2) else 0 if x%4==1 and r>3 else s
            elif soort=='rond': v=x%6; s=0 if v in(1,2) else 2 if v==5 else 1
            if y>y1-3: s=min(3,s+1)
            c.p(x,y,R[s])
        for i in range(3): c.p(a+i,y,R[0] if i<2 else R[2]); c.p(b-i,y,R[3] if i<2 else R[2])
        c.p(a-1,y,R[4]); c.p(b+1,y,R[4])
    a,b=round(x0+ins),round(x1-ins); c.r(a-2,y0-4,b+2,y0+1,R[4]); c.r(a-1,y0-3,b+1,y0,nok[1]); c.r(a-1,y0-3,b+1,y0-2,nok[0]); c.r(b,y0-3,b+1,y0,nok[2])
    if krul:                                                     # opwippende dakhoeken
        for s,x in((-1,x0),(1,x1)):
            for i in range(5): X=x+s*(i+1); Y=y1+2-round(i*i*.35); c.r(X,Y-1,X,Y+3-i//2,goot[1]); c.p(X,Y-1,goot[0]); c.p(X,Y+3-i//2,goot[2])
    c.r(x0-2,y1+1,x1+2,y1+5,(goot)[4]); c.r(x0-1,y1+2,x1+1,y1+4,goot[1]); c.r(x0-1,y1+2,x1+1,y1+2,goot[0]); c.r(x0-1,y1+4,x1+1,y1+4,goot[2])
def wand(c,x0,x1,y0,y1,R,soort='plank',plint=BAKST):
    """muur recht van voren: schaduw onder de dakrand, licht links, donker rechts, bakstenen plint"""
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            s=1
            if soort=='plank': s=2 if (y1-y)%5==4 else 1 if R is not WIT_ else 0
            elif soort=='steen': j=(y1-y)%4; s=2 if j==0 or (x+((y1-y)//4%2)*4)%8==7 else 1
            elif soort=='vlecht': s=1 if ((x//4)+(y//4))%2 else 0
            if y<y0+4: s=min(3,s+1)
            if x<x0+2: s=max(0,s-1)
            if x>x1-3: s=min(3,s+1)
            c.p(x,y,R[s])
    if plint:
        for y in range(y1-7,y1+1):
            for x in range(x0-1,x1+2): j=(y1-y)%4; c.p(x,y,plint[0] if y==y1-7 else plint[2 if j==0 or (x+((y1-y)//4%2)*4)%8==7 or x>x1-2 else 1])
        c.r(x0-2,y1-8,x1+2,y1-8,plint[4]); c.r(x0-2,y1-8,x0-2,y1,plint[4]); c.r(x1+2,y1-8,x1+2,y1,plint[4])
    c.r(x0-1,y0,x0-1,y1-(8 if plint else 0),R[4]); c.r(x1+1,y0,x1+1,y1-(8 if plint else 0),R[4]); c.r(x0-1,y1+1,x1+1,y1+1,(plint or R)[4])
def raam(c,cx,y,L=GROENL,w=8,h=13,luik=True,boog=False):
    """raam met kozijn, spiegeling, vensterbank die uitsteekt en luiken"""
    a,b=cx-w//2,cx+w//2-1; c.r(a-2,y-2,b+2,y+h+1,WIT_[4]); c.r(a-1,y-1,b+1,y+h,WIT_[0]); c.r(a,y,b,y+h-1,RUIT[1]); c.r(a,y,b,y+1,RUIT[2]); c.r(cx-1,y,cx,y+h-1,WIT_[1]); c.r(a,y+h//2,b,y+h//2,WIT_[1])
    for x,k in((a,0),(cx+1,0)): c.p(x+1,y+3,RUIT[0]); c.p(x,y+4,RUIT[0])
    if luik:
        for x in(a-6,b+3): c.r(x-1,y-2,x+4,y+h+1,L[4]); c.r(x,y-1,x+3,y+h,L[1]); [c.r(x+1,q,x+2,q,L[2]) for q in range(y+1,y+h,2)]; c.r(x,y-1,x,y+h,L[0])
        a-=5; b+=5
    c.r(a-3,y+h+1,b+3,y+h+4,WIT_[4]); c.r(a-2,y+h+1,b+2,y+h+3,WIT_[0]); c.r(a-2,y+h+3,b+2,y+h+3,WIT_[2])
def stoep(c,cx,yb,b=13,h=4):
    """trede voor de deur: bovenkant licht, voorkant donker"""
    c.r(cx-b-1,yb-h,cx+b,yb,WIT_[4]); c.r(cx-b,yb-h+1,cx+b-1,yb-3+1,WIT_[0]); c.r(cx-b,yb-1,cx+b-1,yb-1,WIT_[2])
def paal(c,x,y0,y1,R=WIT_,b=2): c.r(x-b-1,y0,x+b,y1,R[4]); c.r(x-b,y0,x+b-1,y1,R[1]); c.r(x-b,y0,x-b,y1,R[0]); c.r(x+b-1,y0,x+b-1,y1,R[2]); c.r(x-b-2,y1-2,x+b+1,y1+1,R[4]); c.r(x-b-1,y1-2,x+b,y1,R[1])
def hek(c,x0,x1,y,R=WIT_):
    """balustrade: brede leuning (bovenkant) met spijlen, schaduw erachter"""
    c.r(x0,y+4,x1,y+10,R[3]); [c.r(x,y+4,x+1,y+10,R[1]) for x in range(x0+1,x1,4)]; c.r(x0-1,y,x1+1,y+4,R[4]); c.r(x0,y+1,x1,y+3,R[0]); c.r(x0,y+3,x1,y+3,R[2]); c.r(x0-1,y+11,x1+1,y+14,R[4]); c.r(x0,y+11,x1,y+13,R[1]); c.r(x0,y+13,x1,y+13,R[2])
def dakkapel(c,cx,y,D):
    """kapelletje dat uit het dak steekt: eigen dakje met schaduw rechts op het dak"""
    c.r(cx+8,y+8,cx+11,y+18,D[3]); c.r(cx-7,y+7,cx+6,y+18,WIT_[4]); c.r(cx-6,y+8,cx+5,y+17,WIT_[0]); c.r(cx-4,y+9,cx+3,y+16,RUIT[1]); c.r(cx-4,y+9,cx+3,y+10,RUIT[2]); c.r(cx-1,y+9,cx,y+16,WIT_[1])
    for i in range(9): a=cx-1-i-1; b=cx+i+1; c.r(a-1,y+i,b+1,y+i,D[4]); c.r(a,y+i,cx-1,y+i,D[0]); c.r(cx,y+i,b,y+i,D[2])
    c.r(cx-11,y+9,cx+10,y+9,D[4])
def koloniaal(D=LEI,L=GROENL):
    """wit houten stadshuis: steil leien dak met kapel, balkon op palen over de stoep"""
    W,H=80,120; c=C(W,H); cx=40; dakvorm(c,5,74,8,45,15,D,'lei'); dakkapel(c,cx,16,D)
    wand(c,10,69,51,112,WIT_); [raam(c,x,55,L,h=10) for x in(22,57)]; raam(c,cx,55,L,h=10,luik=False)
    c.r(8,84,71,90,WIT_[3]); [raam(c,x,88,L,h=12) for x in(20,59)]; g3.d_hout(c,cx,112,L)
    hek(c,6,73,68); c.r(7,82,72,84,WIT_[3]); [paal(c,x,82,115) for x in(8,26,54,72)]; stoep(c,cx,117); rand(c,WIT_[4]); return c
def galerij(D=PAN,L=ROOD):
    """breed laag huis op neuten met een galerij rondom: groot pannendak, hek, trap"""
    W,H=112,112; c=C(W,H); cx=56; dakvorm(c,3,108,8,45,24,D,'zink'); wand(c,12,99,51,90,WIT_,plint=None); [raam(c,x,57,L,h=13) for x in(26,85)]; g3.d_hout(c,cx,88,L)
    hek(c,6,40,76); hek(c,71,105,76); c.r(41,89,70,90,TEAK[1]); [paal(c,x,51,88) for x in(7,40,71,104)]
    for x in(10,35,76,101): c.r(x-5,91,x+4,103,BAKST[4]); c.r(x-4,91,x+3,102,BAKST[1]); c.r(x-4,91,x+3,93,BAKST[3]); c.r(x-4,97,x+3,97,BAKST[2]); c.r(x+2,91,x+3,102,BAKST[2])
    for x in range(6,106):
        if not c.a[92,x,3]: c.r(x,91,x,97,HOUT[4])                 # donkere ruimte onder de vloer
    for i in range(4): y=90+i*5; c.r(cx-14,y,cx+13,y+5,WIT_[4]); c.r(cx-13,y+1,cx+12,y+3,WIT_[0]); c.r(cx-13,y+4,cx+12,y+4,WIT_[2])
    rand(c,WIT_[4]); return c
def winkelhuis(M=GEEL,L=BLW,A=ROOD):
    """gepleisterd winkelpand met plat dak: je kijkt op het dak met opstaande rand; zonnescherm boven de etalage"""
    W,H=80,112; c=C(W,H); cx=40
    c.r(7,6,72,40,WIT_[4]); c.r(8,7,71,39,WIT_[1]); c.r(8,7,71,8,WIT_[0]); c.r(8,7,9,39,WIT_[0]); c.r(70,9,71,39,WIT_[2])      # opstaande rand rondom
    c.r(12,11,67,34,WIT_[4]); c.r(13,12,66,33,LEI[0]); c.r(13,12,66,16,LEI[1]); c.r(13,12,16,33,LEI[1]); c.r(13,35,66,35,WIT_[0])   # dakvlak ligt lager: schaduw langs achter- en linkerrand
    for y in(20,27): c.r(17,y,66,y,LEI[1])                       # naden in het dak
    wand(c,10,69,41,104,M,'glad'); c.r(8,41,71,44,M[4]); c.r(9,41,70,43,WIT_[0]); c.r(9,43,70,43,WIT_[2]); [raam(c,x,49,L,h=11) for x in(24,55)]
    for x0 in(13,51): c.r(x0-1,83,x0+17,97,HOUT[4]); c.r(x0,84,x0+16,96,RUIT[1]); c.r(x0,84,x0+16,86,RUIT[2]); [c.p(x0+3+i,93-i,RUIT[0]) for i in range(6)]; [c.p(x0+6+i,93-i,RUIT[0]) for i in range(6)]
    g3.d_hout(c,cx,104,L)
    for i in range(17):                                          # zonnescherm: loopt naar voren uit, schaduw eronder
        k=max(0,4-i//3); y=65+i
        for x in range(7+k,73-k): s=((x-8)//8)%2; R=A if s else WIT_; (i<13 or (x-8)%8 in range(1+(i>14),7-(i>14))) and c.p(x,y,R[0 if i<4 else 1 if i<13 else 2])
    c.r(11,80,68,82,M[3]) if 0 else None; stoep(c,cx,109); rand(c,M[4]); c.a[:88,40:]=c.a[:88,:40][:,::-1]; c.a[88:,49:]=c.a[88:,:31][:,::-1]
    X=46; c.r(X+17,16,X+20,31,LEI[2]); c.r(X+4,30,X+19,32,LEI[2])  # schaduw van de tank op het dak
    for i in range(16):                                          # ronde watertank: ovale bovenkant, ronde wand
        e=round(3*math.sqrt(1-((i-7.5)/8)**2)); s=0 if i<4 else 1 if i<10 else 2 if i<14 else 3; c.r(X+i,8,X+i,26+e,DAKG[4]); c.r(X+i,8,X+i,25+e,DAKG[s]); c.r(X+i,8-e,X+i,8+e,DAKG[0]); c.p(X+i,8+e,DAKG[2]); c.p(X+i,16+e,DAKG[min(3,s+1)])
    c.r(X-1,9,X-1,26,DAKG[4]); c.r(X+16,9,X+16,26,DAKG[4]); rand(c,DAKG[4]); return c
def chinees():
    """winkel met groen gebogen pannendak in twee lagen, rode zuilen en lampions"""
    W,H=80,120; c=C(W,H); cx=40; G_=GOUD_; dakvorm(c,11,68,10,37,13,GROEN,'rond',1,GOUD_); wand(c,16,63,43,54,ROOD,'glad',None)
    for x in(24,40,56): c.r(x-5,45,x+4,52,ROOD[4]); c.r(x-4,46,x+3,51,G_[0]); c.r(x-1,46,x,51,ROOD[3]); c.r(x-4,48,x+3,48,ROOD[3])
    dakvorm(c,8,71,56,75,9,GROEN,'rond',1,GOUD_); wand(c,12,67,81,112,ROOD,'glad',WIT_)
    for x0 in(16,51): c.r(x0-1,84,x0+13,100,ROOD[4]); c.r(x0,85,x0+12,99,G_[0]); [c.r(x,85,x,99,ROOD[3]) for x in(x0+4,x0+8)]; [c.r(x0,y,x0+12,y,ROOD[3]) for y in(89,94)]
    g3.d_schuif(c,cx,112,ROOD); [paal(c,x,81,115,ROOD) for x in(9,71)]; stoep(c,cx,117)
    for x in(18,62): c.r(x-1,79,x,81,HOUT[4]); c.r(x-4,81,x+3,90,ROOD[4]); c.r(x-5,83,x+4,88,ROOD[4]); c.r(x-4,83,x+3,88,ROOD[1]); c.r(x-3,82,x+2,89,ROOD[1]); c.r(x-3,83,x-2,86,ROOD[0]); c.r(x-3,82,x+2,82,G_[1]); c.r(x-3,89,x+2,89,G_[1]); c.r(x-1,90,x,92,G_[1])
    rand(c,HOUT[4]); return c
def javaans():
    """houten huis met een laag breed onderdak en een steile kap erbovenop, open voorgalerij"""
    W,H=112,112; c=C(W,H); cx=56; dakvorm(c,3,108,36,59,32,TEAK,'pan',goot=TEAK); dakvorm(c,29,82,8,38,13,TEAK,'pan',goot=TEAK); wand(c,14,97,65,100,STRO,'plank',WIT_)
    [raam(c,x,71,TEAK,h=12) for x in(30,81)]; g3.d_bamboe(c,cx,100,HOUT); [paal(c,x,65,103,TEAK) for x in(9,43,69,103)]; stoep(c,cx,107); rand(c,HOUT[4]); return c
def marron():
    """hut met een diep rieten dak en een beschilderde houtgesneden gevel eronder"""
    W,H=80,96; c=C(W,H); cx=40; dakvorm(c,4,75,10,51,24,STRO,'stro',goot=STRO); wand(c,13,66,57,86,TEAK,'plank',BAKST)
    [raam(c,x,66,BLW,w=8,h=10,luik=False) for x in(21,59)]; g3.d_hout(c,cx,86,ROOD); [paal(c,x,57,89,TEAK) for x in(8,72)]; stoep(c,cx,92); rand(c,HOUT[4]); return c
# ---- kraam: open toonbank met echte verkoper erachter
NANAB=ROZE; PINAP=GOUD_; ORAN=BLW; CHERI=ROOD; WATM=__import__('switi_geb').BLAD
def bes4(c,x,y,n,steel=False):
    R=dict(nanab=NANAB,pinap=PINAP,oran=ORAN,cheri=CHERI,watmel=WATM)[n]
    if n=='pinap':
        c.r(x+1,y+3,x+5,y+9,R[3]); c.r(x,y+4,x+6,y+8,R[3]); c.r(x+1,y+4,x+5,y+8,R[1]); c.r(x+1,y+4,x+2,y+5,R[0]); [c.p(x+1+(i*2+j)%5,y+5+j,R[2]) for i in range(2) for j in range(4)]; c.r(x+2,y,x+4,y+3,GROENL[2]); c.p(x+1,y+1,GROENL[2]); c.p(x+5,y+1,GROENL[2]); c.p(x+3,y+1,GROENL[0])
    elif n=='nanab':
        for i in range(3): X=x+i*2; c.r(X,y+1,X+2,y+7,R[3]); c.r(X+1,y+2,X+1,y+6,R[1]); c.p(X+1,y+2,R[0])
        c.r(x+2,y,x+4,y+1,GOUD_[0]); c.r(x+5,y+3,x+5,y+6,R[2])
    else:                                                        # ronde vrucht van 7 px: rand, licht linksboven, schaduw rechtsonder
        for j,r in enumerate(('..333..','.30112.','3001113','3011123','3111223','.31223.','..333..')):
            for i,q in enumerate(r): q!='.' and c.p(x+i,y+j,R[int(q)])
        if n=='watmel': [c.p(x+i,y+j,R[2]) for i,j in((3,1),(4,2),(4,3),(4,4),(3,5),(1,4),(2,5))]
        if steel and n in('oran','cheri'): c.p(x+3,y,GROENL[1]); c.p(x+4,y-1,GROENL[2])
def vul(c,X,br,n,y=41):
    """bak vol: ronde vruchten in drie verspringende rijen, grote soorten in twee rijen"""
    if n in('pinap','pinap'):
        k=br//7
        for j in range(2):
            for q in range(k): bes4(c,X+(br-k*7)//2+q*7,(y-3 if n=='pinap' else y)+j*4,n)
        return
    k=(br-2)//5
    for j in range(3):                                           # achterste rij eerst; de vruchten ervoor bedekken de onderkant
        m_=k-j%2
        for q in range(m_): bes4(c,X+(br-m_*5-2)//2+q*5,y-2+j*4,n,j==0)
def kraam4(A=ROOD,waar=('oran','pinap')):
    """marktkraam: je kijkt op het zeil én op de toonbank; daartussen is ruimte waar de verkoper (echte sprite, een cel erachter) staat"""
    W,H=48,64; c=C(W,H); y0=0
    for x in(4,43): c.r(x-2,16,x+1,44,HOUT[4]); c.r(x-1,16,x,44,HOUT[1])
    for y in range(20):                                          # zeil: nok achter, loopt naar voren breder uit
        k=max(0,5-y//2); a,b=1+k,46-k
        for x in range(a,b+1):
            s=((x-4)//8)%2; R=A if s==0 else WIT_
            if y>15 and (x-4)%8 in((0,7) if y<19 else (0,1,6,7)): continue
            c.p(x,y0+1+y,R[1 if y<3 else 0 if y<9 else 1 if y<15 else 2])
        if y<15: c.p(a,y0+1+y,WIT_[0]); c.p(b,y0+1+y,A[3])
    c.r(2,42,45,62,HOUT[4]); c.r(3,43,44,55,HOUT[0]); [c.r(3,y,44,y,HOUT[1]) for y in(47,51)]; c.r(3,56,44,61,HOUT[2]); c.r(43,56,44,61,HOUT[3])      # blad van boven, voorkant eronder
    m=len(waar); br=40//m
    for i,n in enumerate(waar):                                  # bakken op het blad, je kijkt erin; bessen in rijen, verspringend
        X=4+i*br; c.r(X+1,43,X+br-2,54,HOUT[2]); c.r(X+2,43,X+br-3,52,HOUT[3]); c.r(X+1,53,X+br-2,54,HOUT[1])
        vul(c,X+2,br-3,n)
        c.r(X+1,53,X+br-2,54,HOUT[1]); c.r(X+1,53,X+br-2,53,HOUT[0])
    for x in range(3,45): x%8<7 and c.r(x,56,x,58,A[1] if (x//8)%2 else WIT_[0]); x%8 in(1,2,3,4,5) and c.p(x,59,A[2] if (x//8)%2 else WIT_[2])
    rand(c,HOUT[4]); return c
def krat4():
    """twee open kratten naast elkaar: je kijkt erin, voorkant van latten eronder"""
    c=C(32,24)
    for X,n in((0,'cheri'),(16,'oran')): c.r(X,3,X+15,22,HOUT[4]); c.r(X+1,4,X+14,16,HOUT[0]); c.r(X+2,5,X+13,15,HOUT[3]); vul(c,X+1,14,n,7); c.r(X+1,16,X+14,21,HOUT[1]); c.r(X+1,16,X+14,16,HOUT[0]); c.r(X+1,19,X+14,19,HOUT[3]); c.r(X+13,17,X+14,21,HOUT[2])
    rand(c,HOUT[4]); return c
def bus4():
    """beschilderde stadsbus: je kijkt op het dak (ribbels, bagage) en op de zijkant"""
    W,H=64,56; c=C(W,H); Z=hx('b8b0c0','888098','585070','403858','281c38'); T=DAKG
    c.r(4,8,59,22,WIT_[1]); c.r(4,8,59,9,WIT_[0]); [c.r(x,10,x,21,WIT_[2]) for x in range(11,58,8)]; c.r(57,9,59,22,WIT_[2]); c.r(3,22,60,23,WIT_[4])       # dak: bovenvlak
    for x,b,R in((9,13,ROOD),(25,14,GOUD_),(42,13,GROENL)):      # bagage: bol bovenvlak en donkere voorkant, spanbanden
        c.r(x+1,3,x+b-2,17,R[4]); c.r(x,4,x+b-1,16,R[4]); c.r(x+1,4,x+b-2,10,R[0]); c.r(x+1,8,x+b-2,12,R[1]); c.r(x+1,13,x+b-2,16,R[2]); [c.r(q,4,q,16,R[3]) for q in(x+3,x+b-4)]; c.r(x+1,17,x+b,18,WIT_[3])
    c.r(3,24,60,46,T[1]); c.r(3,24,60,25,T[0]); c.r(58,24,60,46,T[2]); c.r(5,27,48,36,T[4])
    for x in(6,17,28,39): c.r(x,28,x+9,35,RUIT[1]); c.r(x,28,x+9,29,RUIT[2]); [c.p(x+2+i,34-i,RUIT[0]) for i in range(5)]; [c.p(x+3+i,34-i,RUIT[0]) for i in range(5)]
    c.r(50,27,57,45,T[4]); c.r(51,28,56,44,RUIT[1]); c.r(51,28,56,29,RUIT[2]); c.r(53,28,54,44,T[3])
    for x in range(3,50):                                        # geschilderde golf
        y=40+round(1.6*math.sin(x*.35)); c.r(x,y,x,46,ROOD[1]); c.p(x,y,GOUD_[1]); c.p(x,y+1,GOUD_[1])
    c.r(3,45,60,47,Z[3]); 
    for cx in(14,43):
        for y in range(-6,7):
            for x in range(-6,7):
                d=math.hypot(x+.5,y+.5) if 0 else math.hypot(x,y)
                if d<6.4: c.p(cx+x,47+y,Z[4] if d>5.3 else Z[3] if d>3.2 else Z[0] if x+y<0 else Z[1])
    c.r(59,40,61,42,GOUD_[0]); rand(c,Z[3])
    KLINK=__import__('switimoksi2').KLINK
    for x in range(4,64):
        for y in range(47,55):
            if not c.a[y,x,3] and y<54-(x<6)-(x>61): c.p(x,y,KLINK[2])
    return c
def riet4():
    """oeverriet: losse stengels die elk op een eigen hoogte het water in gaan, met een rimpel eromheen"""
    from switi_natuur4 import WATER; c=C(16,32)
    for x,h_,s,v in((2,13,-1,27),(5,20,-1,29),(8,24,0,28),(11,18,1,30),(13,12,1,27)):
        for i in range(h_): X=x+int(s*(i/h_)**2*2); c.r(X,v-i,X+1,v-i,GROENL[2]); c.p(X,v-i,GROENL[1])
        if h_>14: X=x+s*2; c.r(X,v-h_-4,X+1,v-h_+2,HOUT[2]); c.r(X,v-h_-4,X,v-h_+1,HOUT[1])
    rand(c,GROENL[4])
    for x,v in((2,27),(5,29),(8,28),(11,30),(13,27)): c.r(max(0,x-1),v,min(15,x+2),v,WATER[1])
    return c
def lelie4():
    """reuzenlelieblad: plat op het water, dunne opstaande rand, bloem erop, schaduw in het water"""
    from switi_geb import MAGR; from switi_natuur4 import LOOF,WATER; c=C(32,24)
    for y in range(24):
        for x in range(32):
            f=lambda dy,a,b:((x-15.5)/a)**2+((y-12-dy)/b)**2
            if f(2.5,14.2,8.2)<1: c.p(x,y,WATER[2])
            if f(1,14.2,8.4)<1: c.p(x,y,LOOF[4] if f(1,13.4,7.6)>=1 else LOOF[2])
            if f(0,13.4,7.6)<1: c.p(x,y,LOOF[0] if f(0,12.4,6.7)>=1 else LOOF[1])
            if f(0,14.2,8.4)<1<=f(0,13.4,7.6) and y<12: c.p(x,y,LOOF[4])
    for i in range(1,7): [c.p(round(15.5+s*i*1.6),round(12+q*i*.8),LOOF[2]) for s in(-1,1) for q in(-1,1)]
    for x,y in((12,10),(17,10),(14,8),(14,11)): c.r(x,y,x+3,y+2,MAGR[3]); c.r(x+(x>14),y,x+2,y+1,WIT_[0] if y<11 else MAGR[0])
    c.r(15,10,16,10,GOUD_[1]); return c
def terras4():
    """tafeltje met krukken onder een parasol van palmblad: alles in dezelfde kijkhoek, steel zichtbaar"""
    W,H=48,56; c=C(W,H); cx=24
    def schijf(x0,y0,a,b,R,dik):
        for x in range(-a,a+1):
            e=round(b*math.sqrt(max(0,1-(x/(a+.5))**2))); c.r(x0+x,y0-e,x0+x,y0+e+dik,HOUT[4]); 
            if abs(x)<a: e=max(0,e-1); c.r(x0+x,y0+e+1,x0+x,y0+e+dik,R[2]); c.r(x0+x,y0-e,x0+x,y0+e,R[0] if x<a*.35 else R[1])
    for x in(7,40): c.r(x-3,46,x+3,51,HOUT[4]); c.r(x-2,46,x-1,50,HOUT[2]); c.r(x+1,46,x+2,50,HOUT[2]); schijf(x,44,5,3,GROENL,2)
    c.r(cx-3,44,cx+2,53,HOUT[4]); c.r(cx-2,44,cx+1,52,HOUT[2]); schijf(cx,41,11,6,HOUT,3); c.r(cx-1,18,cx,41,HOUT[1]); c.r(cx-2,18,cx-2,40,HOUT[4]); c.r(cx+1,18,cx+1,40,HOUT[4])
    for y in range(3,24):                                        # parasol: lage kegel van riet, twee ringen, gekartelde voorrand
        t=(y-3)/20; k=round(2+20*t**.72); 
        for x in range(cx-k,cx+k):
            u=(x+.5-cx)/max(1,k); 
            if y>17+round(6*math.sqrt(max(0,1-u*u))): continue
            s=0 if u<-.1 and t<.75 else 1 if u<.5 else 2; r=y-round(3*math.sqrt(max(0,1-u*u))); s=min(3,s+1) if r in(7,13) else s; s=min(3,s+1) if y>=16+round(6*math.sqrt(max(0,1-u*u))) else s
            c.p(x,y,STRO[s])
    c.r(cx-1,1,cx,3,HOUT[1]); rand(c,HOUT[4]); return c
def meerpalen():
    """kop van een steiger: twee palen die boven de planken uitsteken"""
    c=C(32,24)
    for x in(1,24): c.r(x,2,x+6,17,HOUT[4]); c.r(x+1,3,x+5,16,HOUT[1]); c.r(x+1,3,x+5,6,HOUT[0]); c.r(x+5,7,x+5,16,HOUT[2]); c.r(x+1,10,x+5,11,WIT_[1])
    return c
# ---- bijzondere gebouwen
def fronton(c,cx,b,y0,h,D,M=WIT_):
    """driehoekige gevel boven een portiek met zijn eigen dakje, dat naar achteren het hoofddak in loopt"""
    for i in range(h+8):                                         # dakje van het portiek: twee schuine vlakken, van achter naar voor
        k=round((i)*b/h); y=y0-8+i; a_,b_=cx-min(b,k)-1,cx+min(b,k)
        c.r(a_-1,y,b_+1,y,D[4]); c.r(a_,y,cx-1,y,D[0]); c.r(cx,y,b_,y,D[2])
    for i in range(h): k=round(i*(b-3)/h); y=y0+i+1; c.r(cx-k-2,y,cx+k+1,y,M[2]); c.r(cx-k,y,cx+k-1,y,M[0] if i>2 else M[2])
    c.r(cx-b-2,y0+h,cx+b+1,y0+h+5,M[4]); c.r(cx-b-1,y0+h+1,cx+b,y0+h+4,M[0]); c.r(cx-b-1,y0+h+4,cx+b,y0+h+4,M[2])
def zuilen4():
    """wit houten gebedshuis met leien dak en een zuilenportiek met driehoekige gevel"""
    W,H=112,120; c=C(W,H); cx=56; dakvorm(c,4,107,8,50,20,BLW,'lei'); wand(c,10,101,56,108,WIT_,plint=BAKST)
    for x in(20,91): raam(c,x,68,GROENL,w=8,h=22,luik=True)
    c.r(29,58,82,100,WIT_[3]); g3.d_hout(c,cx,108,GROENL); fronton(c,cx,30,32,22,BLW); [paal(c,x,60,111,WIT_,3) for x in(30,43,68,81)]
    for j,r in enumerate(('..1..','.111.','11111','.111.','..1..')):
        for i,q in enumerate(r): q=='1' and c.r(cx-5+i*2,43+j*2-1,cx-4+i*2,43+j*2,BLW[1])
    stoep(c,cx,114,18,6); rand(c,WIT_[4]); return c
def klok4():
    """bakstenen gebouw met witte zuilen en een witte klokkentoren die achter de nok staat"""
    W,H=112,184; c=C(W,H); cx=56
    for i in range(20):                                          # ui-vormige spits
        k=[1,1,2,2,3,4,6,8,10,11,12,12,12,11,10,9,9,10,12,14][i]; y=10+i; c.r(cx-k-1,y,cx+k,y,LEI[4]); [c.p(x,y,LEI[0 if (x-cx+k)/(2*k+.1)<.3 else 1 if (x-cx+k)/(2*k+.1)<.6 else 2 if (x-cx+k)/(2*k+.1)<.86 else 3]) for x in range(cx-k,cx+k)]
    c.r(cx-1,2,cx,10,GOUD_[1]); c.r(cx-2,4,cx+1,5,GOUD_[0])
    c.r(cx-18,30,cx+17,35,WIT_[4]); c.r(cx-17,31,cx+16,34,WIT_[0]); c.r(cx-17,34,cx+16,34,WIT_[2]); wand(c,cx-13,cx+12,36,76,WIT_,'plank',None)
    for y in range(-8,9):
        for x in range(-8,9):
            d=math.hypot(x+.5,y); 
            if d<8.6: c.p(cx+x,50+y,WIT_[4] if d>7.4 else WIT_[0])
    c.r(cx-1,45,cx,50,HOUT[4]); c.r(cx,50,cx+4,51,HOUT[4]); c.r(cx-18,63,cx+17,67,WIT_[4]); c.r(cx-17,64,cx+16,66,WIT_[0])
    dakvorm(c,4,107,76,108,18,LEI,'lei'); wand(c,10,101,114,172,BAKST,'steen',None)
    for x in(22,40,71,89): raam(c,x,119,GROENL,h=11,luik=False)
    c.r(10,140,101,146,BAKST[3]); 
    for x in(24,87): raam(c,x,148,GROENL,h=14,luik=False)
    g3.d_steen(c,cx,172,GROENL); c.r(5,133,106,139,WIT_[4]); c.r(6,134,105,138,WIT_[0]); c.r(6,138,105,138,WIT_[2]); [paal(c,x,140,175,WIT_,3) for x in(10,36,75,101)]; stoep(c,cx,178,16,6); rand(c,WIT_[4]); return c
def koepel4():
    """witte moskee: plat dak met opstaande rand, koepel op een trommel, twee slanke torens op de voorhoeken"""
    W,H=112,136; c=C(W,H); cx=56; G_=DAKG
    c.r(9,38,102,72,WIT_[4]); c.r(10,39,101,71,WIT_[1]); c.r(10,39,101,40,WIT_[0]); c.r(14,43,97,66,WIT_[4]); c.r(15,44,96,65,WIT_[2]); c.r(15,44,96,47,WIT_[3]); c.r(15,44,17,65,WIT_[3])
    for i in range(64):                                          # trommel en schaduw op het dak
        x=cx-32+i; e=round(7*math.sqrt(max(0,1-((i-31.5)/32)**2))); 
        if 6<=i<58: e2=round(6*math.sqrt(max(0,1-((i-31.5)/26)**2))); c.r(x+6,58,x+6,62+e2,WIT_[3])
    for i in range(52): x=cx-26+i; e=round(6*math.sqrt(1-((i-25.5)/26)**2)); f=i/52; c.r(x,46,x,58+e,WIT_[0 if f<.3 else 1 if f<.75 else 2]); c.p(x,59+e,WIT_[4])
    for y in range(11,56):                                       # koepel: licht linksboven, ribben die naar de top buigen
        t=(y-11)/38; k=round(24*math.sin(min(1.62,(t+.02)**.62*1.62))) if y<50 else 24
        zak=0
        for x in range(cx-k,cx+k):
            u=(x+.5-cx)/max(1,k); 
            if y>=50 and (y-50)>6*math.sqrt(max(0,1-u*u))-1: continue
            l=-u*u*.95+(.66-t)*.95; s=0 if l>.42 else 1 if l>-.28 else 2 if l>-.75 else 3; r=abs(((math.asin(max(-1,min(1,u)))/math.pi*6)+3)%1-.5)>.46
            c.p(x,y,G_[min(3,s+(1 if r else 0))])
    rand(c,G_[4]); c.r(cx-1,2,cx,11,GOUD_[1]); c.r(cx-3,6,cx+2,8,GOUD_[1]); c.r(cx-3,6,cx-1,7,GOUD_[0])
    wand(c,10,101,72,124,WIT_,'glad',None); c.r(7,70,104,75,WIT_[4]); c.r(8,71,103,74,WIT_[0]); c.r(8,74,103,74,G_[1])
    c.r(9,116,102,124,WIT_[4]); c.r(10,117,101,123,LEI[1]); c.r(10,117,101,118,LEI[0]); [c.r(x,119,x,123,LEI[2]) for x in range(17,101,8)]
    for x in(30,81):
        for i in range(12): e=round(math.sqrt(max(0,30-(i-5.5)**2))); c.r(x-6+i,95-e,x-6+i,111,G_[4]); 0<i<11 and c.r(x-6+i,96-e,x-6+i,110,G_[1] if i in(1,10) else RUIT[2] if i in(5,6) else RUIT[1])
        c.r(x-8,111,x+7,114,WIT_[4]); c.r(x-7,111,x+6,113,WIT_[0])
    g3.d_steen(c,cx,124,GROENL)
    for x in(8,103):                                             # torens
        c.r(x-6,44,x+5,127,WIT_[4]); c.r(x-5,44,x+4,126,WIT_[1]); c.r(x-5,44,x-4,126,WIT_[0]); c.r(x+2,44,x+4,126,WIT_[2]); [ (c.r(x-7,y,x+6,y+4,WIT_[4]),c.r(x-6,y+1,x+5,y+3,G_[1]),c.r(x-6,y+1,x+5,y+1,G_[0])) for y in(44,66)]
        for i in range(18): k=[1,2,3,4,5,6,6,7,7,7,7,7,7,6,6,6,5,5][i]; y=27+i; c.r(x-k-1,y,x+k,y,G_[4]); [c.p(q,y,G_[0 if (q-x)<-k*.3 else 1 if q-x<k*.35 else 2]) for q in range(x-k,x+k)]
        c.r(x-1,20,x,27,GOUD_[1])
    stoep(c,cx,129,16,5); rand(c,WIT_[4]); return c
def markthal4():
    """lange open markthal: zinken dak op witte zuilen, doorlopende toonbank met bakken; verkopers (echte sprites) erachter"""
    W,H=176,104; c=C(W,H); dakvorm(c,3,172,8,44,22,GROEN,'zink'); c.r(9,50,166,54,HOUT[3])
    for x in(13,63,112,162): c.r(x-4,96,x+3,102,WIT_[4]); c.r(x-3,97,x+2,101,WIT_[1]); c.r(x-3,97,x+2,97,WIT_[0]); c.r(x-3,50,x+2,96,WIT_[4]); c.r(x-2,50,x+1,96,WIT_[1]); c.r(x-2,50,x-2,96,WIT_[0]); c.r(x+1,50,x+1,96,WIT_[2])
    for x0,ww,A in((19,('oran','watmel'),BLW),(67,('cheri','pinap'),ROOD),(115,('oran','watmel'),BLW)): o=kraam4(A,ww); c.at(type('S',(),dict(a=np.where((np.arange(64)[:,None,None]>=36)&((np.arange(64)[:,None,None]>=42)|((np.arange(48)[None,:,None]>5)&(np.arange(48)[None,:,None]<40))),o.a,0).astype(np.uint8),w=48,h=64))(),x0-3,H-64)
    rand(c,HOUT[4]); return c
def pot4():
    """pottenkraam: gemetseld fornuis met vuur in het stookgat, grote pan erop, tafel met kommen; de kok (echte sprite) staat erachter"""
    W,H=80,72; c=C(W,H); P_=LEI
    for x in(4,75): c.r(x-2,18,x+1,56,HOUT[4]); c.r(x-1,18,x,56,HOUT[1])
    for y in range(22):
        k=max(0,6-y//2); a,b=1+k,78-k
        for x in range(a,b+1):
            s=((x-4)//8)%2; R=ROOD if s==0 else WIT_
            if y>17 and (x-4)%8 in((0,7) if y<21 else (0,1,6,7)): continue
            c.p(x,1+y,R[1 if y<3 else 0 if y<10 else 1 if y<17 else 2])
    c.r(2,48,77,70,HOUT[4]); c.r(3,49,38,58,WIT_[1]); c.r(3,49,38,50,WIT_[0])
    for y in range(59,70):
        for x in range(3,39): j=(69-y)%4; c.p(x,y,BAKST[2 if j==3 or (x+((69-y)//4%2)*4)%8==7 else 1])
    for i in range(16): e=round(math.sqrt(max(0,64-(i-7.5)**2))*.8); c.r(12+i,68-e,12+i,69,HOUT[4]); vl=[0,2,4,3,1,3,6,7,5,3,5,4,2,3,1,0][i]; vl and (c.r(12+i,70-vl,12+i,69,ROOD[1]),vl>3 and c.r(12+i,72-vl,12+i,69,GOUD_[1]))
    for i in range(28):                                          # pan: ovale opening met soep, bolle buik
        x=7+i; q=math.sqrt(1-((i-13.5)/14)**2); e=round(5*q); o=round(11*q**.8); f=i/28; c.r(x,42,x,45+o,P_[0 if f<.18 else 1 if f<.55 else 2 if f<.85 else 3]); c.r(x,42-e,x,42+e,P_[0]); 
        if 3<=i<25: e2=round(3.6*math.sqrt(1-((i-13.5)/11)**2)); c.r(x,42-e2,x,42+e2,GOUD_[1]); c.p(x,42-e2,GOUD_[2])
    for x,y,R in((14,42,GROENL),(20,43,ROOD),(25,41,GROENL),(18,40,ROOD)): c.r(x,y,x+1,y,R[1])
    c.r(40,49,76,62,HOUT[0]); [c.r(40,y,76,y,HOUT[1]) for y in(53,58)]; c.r(39,49,39,69,HOUT[4]); c.r(40,63,76,69,HOUT[2]); c.r(40,63,76,63,HOUT[1])
    for i,(x,y) in enumerate(((43,48),(54,48),(65,48),(48,54),(60,54))):
        R=(BLW,ROOD,GROENL,ROOD,BLW)[i]; c.r(x+1,y,x+7,y+6,R[4]); c.r(x,y+1,x+8,y+4,R[4]); c.r(x+1,y+1,x+7,y+3,WIT_[0]); c.r(x+2,y+1,x+6,y+2,GOUD_[1]); c.r(x+1,y+4,x+7,y+4,R[1]); c.r(x+2,y+5,x+6,y+5,R[2])
    rand(c,HOUT[4]); return c
def hut4():
    """open hut met rieten dak en een hangmat tussen de palen"""
    W,H=80,88; c=C(W,H); cx=40; [ (c.r(x-2,40,x+1,72,HOUT[4]),c.r(x-1,40,x,72,HOUT[2])) for x in(18,61)]
    dakvorm(c,3,76,8,46,27,STRO,'stro',goot=STRO)
    for i in range(52): x=14+i; u=(i-25.5)/26; y=74-round(12*u*u); d=round(7*(1-u*u)); [c.p(x,y+q-d//2,(ROOD if (i//5)%2 else WIT_)[0 if q<d*.35 else 1 if q<d*.75 else 2]) for q in range(d+1)]
    [paal(c,x,52,84,TEAK) for x in(11,68)]; rand(c,HOUT[4]); return c
def kruin(c):
    from switi_natuur4 import dome,LOOF
    B=[(24,58,20,14),(120,58,20,14),(48,64,20,13),(96,64,20,13),(72,66,20,13),(16,42,15,14),(128,42,15,14),(38,46,19,15),(106,46,19,15),(72,48,21,16),(28,28,17,14),(116,28,17,14),(54,28,19,15),(92,28,19,15),(72,17,20,14)]
    c.at(rand(dome(c.w,c.h,B,LOOF,9),LOOF[4]),0,0)
def reus4():
    """kankantrie: zelfde kruin als op de gym, met een dikke stam en plankwortels"""
    from switi_natuur4 import STAM
    W,H=144,120; c=C(W,H); cx=72
    for y in range(64,H-2):
        k=11+round(max(0,(y-84)/32)**2.2*20)
        for x in range(cx-k,cx+k):
            f=(x-cx+k)/(2*k); s=0 if f<.16 else 1 if f<.52 else 2 if f<.86 else 3; q=abs(f-.5)
            if y>94 and (.17<q<.21 or q<.03): s=min(3,s+1)       # plooien tussen de plankwortels
            if y<86: s=min(3,s+1)
            lob=abs(((x-cx)/9.)%1-.5)*2; 
            if y>H-3-round(5*lob**2): continue                   # wortels eindigen in ronde tenen
            c.p(x,y,STAM[s])
    rand(c,STAM[4]); kruin(c); return c
def gym4():
    """Grass-gym: groot houten gebouw met groen dak; de reuzenboom staat erachter en steekt boven de nok uit, twee wortels liggen over het dak"""
    from gyms import gympoort,t_blad; from switi_natuur4 import dome,LOOF,STAM
    W,H=144,208; c=C(W,H); cx=72; yb=196
    for y in range(56,112):                                      # stam achter het dak
        k=13+round(max(0,(y-78)/26)**2*9)
        for x in range(cx-k,cx+k): f=(x-cx+k)/(2*k); s=0 if f<.2 else 1 if f<.52 else 2 if f<.84 else 3; s=min(3,s+(y<78)); s=min(3,s+1) if (x-cx)%7==0 and (y//9+x)%3 else s; c.p(x,y,STAM[s])
    rand(c,STAM[4])
    kruin(c)
    dakvorm(c,5,138,104,148,24,GROEN,'pan'); wand(c,12,131,154,yb-4,WIT_,'plank',BAKST)
    for y in range(104,124):
        for x in range(24,120):
            if ((x-cx)/46)**2+((y-104)/15)**2<1: c.shade(x,y,x,y,[GROEN])
    for s in(-1,1):                                              # wortels: van achter de nok schuin over het dak tot de grond naast de gevel
        P=[(cx+s*12,97,7),(cx+s*24,109,6.5),(cx+s*41,122,5.5),(cx+s*53,140,5),(cx+s*56,160,5),(cx+s*57,yb-10,5.5),(cx+s*58,yb+1,7)]
        r=C(W,H); n=240
        for i in range(n):
            t=i/n*(len(P)-1); j=int(t); f=t-j; f_=f*f*(3-2*f); x,y,b=(P[j][q]+(P[j+1][q]-P[j][q])*f for q in range(3))
            for q in range(-int(b),int(b)+1):
                for w_ in(0,1): u=q/b; r.p(round(x+q),round(y+w_),STAM[0 if u<-.45 else 1 if u<.2 else 2 if u<.7 else 3])
        for i in range(3): X=round(cx+s*58)+(-7,0,7)[i]; [r.r(X-k,yb+2+j,X+k-1,yb+2+j,STAM[1 if j<2 else 2]) for j,k in enumerate((4,3,2))]
        rand(r,STAM[4]); r.a[:104,:][~(c.a[:104,:,3]>0)]=0; c.at(r,0,0)
    for y in range(84,104):                                      # stam en wortels lopen in elkaar over
        k=12+round(max(0,(y-84)/20)**2*6)
        for x in range(cx-k,cx+k): f=(x-cx+k)/(2*k); c.p(x,y,STAM[0 if f<.2 else 1 if f<.52 else 2 if f<.84 else 3])
    for x in(34,109): raam(c,x,160,GROENL,h=15)
    gympoort(c,cx,yb-2,g3.GKALK,GROEN,t_blad,diep=14,dak_=GROEN,h=58); rand(c,WIT_[4]); return c
if __name__=='__main__':
    from switi_proef4 import scene; import switi_natuur4 as n
    G=lambda o,x,y:(o,x,y,'gebouw',((o.w+15)//16,4))
    K=lambda o,x,y:(o,x,y,'gebouw',(3,1))
    scene(sys.argv[1],[G(koloniaal(),1,8),G(chinees(),6,8),G(galerij(),11,8),G(winkelhuis(),18,8),G(koloniaal(PAN),23,8),G(javaans(),1,17),G(marron(),9,17),G(winkelhuis(ROZE,GROENL,BLW),14,17),
      K(kraam4(ROOD,('cheri','pinap')),20,13),K(kraam4(BLW,('oran','watmel')),24,13),K(kraam4(GOUD_,('pinap','pinap')),21,17),K(kraam4(GROENL,('watmel','cheri')),25,17)],paden=[(0,9,29,19)],
      volk=[('man_3',21,12,0),('woman_5',25,12,0),('old_woman',22,16,0),('boy_2',26,16,0),('brendan/walking',21,14,1),('girl_1',25,14,1),('fat_man',12,10,0)])
