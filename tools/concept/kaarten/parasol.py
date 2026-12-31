"""Terrasje met parasol waarbij alles echt in één kijkhoek staat (Jordi, 30 dec: 'de parasol zelf in ene ander perspectief dan de tafel').
Doek, tafel, paal en krukjes zijn 3D-vormen die met dezelfde hoek op het scherm worden gezet; s = hoe plat een cirkel wordt (1 = recht van boven, 0 = van opzij).
python3 parasol.py <uit.png> = proefvel met de oude, die van r10 en de nieuwe versies"""
import sys,kleurset
from spullen10 import *
def terras(K=R3,s=.62,R=17,top=9,zr=17,tafel=11.5,zt=7,W=48,H=48,voet=33,kruk=True,banen=8,Z=K3):
    """R/top/zr: straal, bolling en hoogte van het doek; tafel/zt: straal en hoogte van het blad; voet: schermregel van het midden op de grond"""
    c=C(W,H); q=math.sqrt(1-s*s); cx=W/2-.5+1e-6; diep=np.full((H,W),-1e9); deel=np.zeros((H,W),int); kl={}
    def punt(x,y,z,d,k):                                        # y = naar de kijker toe, z = omhoog
        X=round(cx+x); Y=round(voet+y*s-z*q); t=y*q+z*s
        if 0<=X<W and 0<=Y<H and t>diep[Y,X]: diep[Y,X]=t; deel[Y,X]=d; kl[Y,X]=k
    G=np.arange(-24,24.01,.33)
    def schijf(x0,y0,r,z,dik,d,T,V):
        for x in G:
            for y in G:
                if x*x+y*y<=r*r: punt(x0+x,y0+y,z,d,T[0] if x-y<r*.35 else T[1])
        for a in np.arange(0,math.pi,.02):
            for h in np.arange(0,dik,.3): punt(x0+r*math.cos(a),y0+r*math.sin(a),z-h,d,V)
    for h in np.arange(0,zr+top,.3):                            # paal
        for x,k in ((-1.5,D),(-.5,H3[0]),(.5,H3[2]),(1.5,D)): punt(x,0,h,1,k)
    if tafel: schijf(0,0,4.5,2,2,5,(H3[1],H3[1]),H3[2]); schijf(0,0,2.5,zt-1,zt-2,5,(H3[1],H3[1]),H3[2]); schijf(0,0,tafel,zt,2.4,2,(H3[0],H3[0]),H3[2])
    if kruk:
        for i,x in enumerate((-1,1)):
            schijf(x*(tafel+5.5),2,4.6,6,2.2,3+i,(K[0],K[1]),K[2]); schijf(x*(tafel+5.5),2,2.6,3.6,3.6,6+i,(H3[1],H3[1]),H3[2])
    for a in np.arange(.003,math.tau,.006):                        # doek: bol met banen, iets doorhangend randje
        b=int((a/math.tau+.5/banen)*banen)%banen; k_=K if b%2 else Z
        for u in np.arange(0,1.001,.02):
            x,y=R*u*math.cos(a),R*u*math.sin(a); l=-x*.5-y*.45+R*.25                # licht van linksboven
            punt(x,y,zr+top*(1-u*u),10+b,k_[0] if l>R*.25 else k_[1] if l>-R*.42 else k_[2])
        for h in np.arange(0,2.2,.3): punt(R*math.cos(a),R*math.sin(a),zr-h,10+b,k_[2])
    schijf(0,0,1.6,zr+top+2,2,30,(O3[0],O3[0]),O3[1])
    if tafel:                                                   # schaduw van het doek: ronde vlek achter op het blad
        for (Y,X),k in list(kl.items()):
            if deel[Y,X]==2 and k==H3[0] and ((X-cx-2)/(tafel*.62))**2+((Y-(voet-zt*q-tafel*s*.25))/(tafel*s*.5))**2<1: kl[Y,X]=H3[1]
    groep=lambda d:0 if d==0 else 1 if d==1 else 9 if 10<=d<30 else d
    for (Y,X),k in kl.items(): c.p(X,Y,k)
    for Y in range(H):                                          # omlijning per voorwerp
        for X in range(W):
            if not deel[Y,X]: continue
            g=groep(deel[Y,X])
            for j,i in ((0,1),(0,-1),(1,0),(-1,0)):
                y,x=Y+j,X+i; n=groep(deel[y,x]) if 0<=y<H and 0<=x<W else 0
                if n==0 or (n!=g and diep[Y,X]>diep[y,x]+(.5)) and g!=1: c.p(X,Y,D); break
    c.merk='parasol'; return kleurset.tuin(c)
VERSIES=dict(A=dict(s=.6,R=15,top=7,zr=34,tafel=10,zt=11,voet=42),B=dict(s=.6,R=17,top=8,zr=34,tafel=10.5,zt=11,voet=42),C=dict(s=.7,R=15,top=7,zr=38,tafel=10,zt=12,voet=41),D=dict(s=.5,R=16,top=8,zr=33,tafel=10.5,zt=11,voet=43),
 # E = de hoek van de parasols van Route 109 (doek 31 breed en 27 hoog, knop op een derde); F = los, zonder tafel, zoals Emerald ze heeft
 E1=dict(s=.78,R=15.5,top=7,zr=40,tafel=9.5,zt=10,voet=40,H=52),E2=dict(s=.78,R=15.5,top=7,zr=42,tafel=11,zt=10,voet=40,H=52),E3=dict(s=.82,R=15.5,top=8,zr=44,tafel=10.5,zt=10,voet=40,H=52),
 F=dict(s=.8,R=15.5,top=8,zr=36,tafel=0,kruk=False,voet=44,H=52))
# stoeltjes zoals Emerald ze tekent: grote zitting van boven, smalle voorkant, kleine pootjes. poef = Pokemon Center, stoel = huizen van Hoenn (leuning aan de buitenkant)
POEF='''..xxxxxxxx..
.xaaaaaaaax.
xaawwaaaabbx
xaawaaaaabbx
xaaaaaaaabbx
xaaaacbaabbx
xaaaabbaabbx
xaaaaaaaabbx
xabaaaaabbbx
xcbbbbbbbbcx
xccccccccccx
.xcccccccccx
..xxxxxxxx..
..xx....xx..'''.split('\n')
KRUK='''...xxxxxx...
.xxaaaaaaxx.
xaaaaaaaaaax
xaaaaaaaaaax
xaaaaaaaaaax
xbaaaaaaaabx
xcbbaaaabbcx
xccbbbbbbccx
.xxccccccxx.
.xoxxxxxxox.
.xox....xox.
.xx......xx.'''.split('\n')
STOEL='''xxx.........
xabx........
xabx........
xabxxxxxxxx.
xabxaaaaaabx
xabaaawaaabx
xabaaaaaaabx
xabaaacaaabx
xabaaaaaaabx
xbbaaaaaabbx
xcbbbbbbbbcx
xcccccccccx.
.xxxxxxxxx..
.xox...xox..
.xx.....xx..'''.split('\n')
def terras2(soort='poef',K=R3,doek=dict(s=.82,R=15.5,top=8,zr=28,tafel=0,kruk=False,voet=30,H=48)):
    """doek in de hoek van Emerald, met een tafel en stoeltjes die op pixelmaat getekend zijn"""
    from spullen9 import plak
    c=C(48,48); d=terras(K,**doek); cx,cy,rx,ry=23.5,34,11.5,8.5
    for x in (15,29): c.r(x,40,x+3,46,D); c.r(x+1,40,x+2,45,H3[2])                      # poten
    for y in range(24,48):
        for x in range(11,37):
            t=((x-cx)/rx)**2
            if t>1: continue
            q=ry*math.sqrt(1-t); a,b=round(cy-q),round(cy+q)
            if a<=y<=b+2:
                r_=y==a or y==b+2 or ((abs(x-cx)+1)/rx)**2>1
                c.p(x,y,D if r_ else H3[2] if y>b else O3[0] if y==b else H3[1] if ((x-cx-1)/9)**2+((y-28)/4.5)**2<1 else H3[0])
    V=dict(poef=POEF,kruk=KRUK,stoel=STOEL)[soort]; A=dict(x=D,a=K[0],b=K[1],c=K[2],w=W_,o=H3[2])
    B=dict(poef=[v for v in V],kruk=V,stoel=[v[::-1] for v in V])[soort]
    plak(c,0,47-len(V),V,A); plak(c,36,47-len(V),B,A)
    k=d.a[...,3]>0; k[31:]=False; c.a[k]=d.a[k]; c.merk='parasol'; return kleurset.tuin(c)
if __name__=='__main__':
    from PIL import Image,ImageDraw
    F=[('oud',spullen9.parasol9(ROOD)),('r10',parasol())]+[(n,terras(**v)) for n,v in VERSIES.items()]
    b=Image.new('RGB',(len(F)*56+8,68),(224,200,120)); d=[]
    for i,(n,o) in enumerate(F):
        a=Image.fromarray(o.a.astype('uint8'),'RGBA')
        b.paste(a,(8+i*56,62-a.height),a); d.append((n,8+i*56))
    b=b.resize((b.width*4,b.height*4),0); t=ImageDraw.Draw(b)
    for n,x in d: t.text((x*4+80,4),n,fill=(60,30,30))
    b.save(sys.argv[1])
