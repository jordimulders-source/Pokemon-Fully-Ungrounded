"""Ronde 3 van Switi Moksi City (Jordi, 30 dec): boten opnieuw ("vind de boten zwak, lijken links afgekapt"), gym in de juiste kijkhoek,
fornuis met het vuur ónder de pan ("vuur dat voor de pan komt is ook gek"), eigen deuren per huis en meer soorten huizen en kramen.
python3 switi_geb3.py <uit.png> = proefvel"""
import sys,random,math
import switi_geb2 as g2
from switi_geb2 import *
from gyms import gympoort,gymschild,t_blad,KALK as GKALK,GOUD as GGOUD
SCHUIM=hx('f0f8d8','a0e0c0','388880'); HUID=hx('f8d0a8','d89870','b07050','805040','382028'); HUID2=hx('c89068','a06848','784830','583020','281818')
# ---- boten: spitse, oplopende punten aan beide kanten, ruim binnen het beeld, met waterlijn
def romp(c,x0,x1,cy,br,h,neus,K,L,punt=2.4,deel='alles'):
    """holle romp, kolom voor kolom: verre boord, binnenkant, voorste boord en de geschilderde zijkant; voor en achter lopen de lijnen
    omhoog en komen in een punt samen. deel='voor' tekent alleen wat vóór de passagiers zit."""
    xm=(x0+x1)/2; hl=(x1-x0)/2+.5
    for x in range(x0,x1+1):
        u=min(1,abs(x-xm)/hl); half=br*max(0,1-u**punt)**.85; top=h+neus*u**2.6
        ver=round(cy-half-top); na=round(cy+half*.8-top); on=na+round((h+1)*max(0,1-u**5)**.8); li=x<xm-hl*.45; re=x>xm+hl*.55
        if deel=='alles':
            for y in range(ver+2,na): c.p(x,y,HOUT[3] if y<ver+5 else HOUT[2] if (x-x0)%9==0 or re else HOUT[1])
            c.r(x,ver,x,ver+1,L[1]); c.p(x,ver,L[0])
        c.p(x,na,L[0]); on>na and c.p(x,na+1,L[1]); t=0 if li else 2 if re else 1; n_=on-na
        for y in range(na+2,on+1): j=y-na; c.p(x,y,L[1+(t==2)] if n_>6 and j==4 and (x//4)%2 else K[min(3,t+(1 if y>on-2 else 0))])
def waterlijn(c,x0,x1):
    """lichte rand waar de romp het water raakt"""
    for x in range(x0+8,x1-7):
        k=np.flatnonzero(c.a[:,x,3])
        if len(k) and k[-1]+1<c.h: c.p(x,int(k[-1])+1,SCHUIM[0] if (x//5)%3 else SCHUIM[1])
def mens(c,x,y,haar,shirt,huid=HUID,hoed=None):
    """zittend figuur van voren, 10 breed: hoofd met gezicht, schouders en armen"""
    c.r(x-4,y,x+4,y+7,HOUT[4]); c.r(x-3,y-1,x+3,y-1,HOUT[4]); c.r(x-3,y,x+3,y+3,haar[2]); c.r(x-2,y,x+1,y,haar[1]); c.r(x-3,y+4,x+3,y+6,huid[0]); c.r(x+3,y+4,x+3,y+6,huid[1]); c.p(x-2,y+5,HOUT[4]); c.p(x+2,y+5,HOUT[4])
    c.r(x-5,y+8,x+5,y+12,HOUT[4]); c.r(x-4,y+8,x+4,y+12,shirt[1]); c.r(x-4,y+8,x-3,y+12,shirt[0]); c.r(x+3,y+8,x+4,y+12,shirt[2]); c.r(x-1,y+8,x+1,y+8,huid[1])
    if hoed: c.r(x-6,y,x+6,y+2,HOUT[4]); c.r(x-5,y,x+5,y+1,hoed[1]); c.r(x-3,y-2,x+3,y,hoed[0]); c.r(x-3,y-3,x+3,y-3,HOUT[4]); c.r(x-5,y+2,x+5,y+2,hoed[2])
def taxi3(K=ROOD,L=WIT_,D=ROOD,A=GOUD_,B=TUR,links=False):
    """taxiboot: brede romp met spitse opgetrokken punten, bol zonnedak op palen, passagiers op banken"""
    W,H=64,64; c=C(W,H); cy=48; m=(2,61,cy,10,8,5,K,L); romp(c,*m); c.r(14,cy-13,49,cy-9,HOUT[4]); c.r(15,cy-12,48,cy-11,HOUT[0]); c.r(15,cy-10,48,cy-10,HOUT[1]); mens(c,24,cy-21,HOUT,A); mens(c,39,cy-21,g2.LEI,B,HUID2); romp(c,*m,deel='voor')
    for x in(13,49): c.r(x-1,cy-22,x+2,cy-4,HOUT[4]); c.r(x,cy-22,x+1,cy-5,HOUT[1])
    y0=cy-41
    for y in range(17):                                          # doek: nok achteraan, loopt naar voren breder uit, daarna de hangende rand
        ins=max(0,round((12-y)*.45)); a,b=9+ins,54-ins
        for x in range(a,b+1):
            s=(x-9)//6%2; R=WIT_ if s else D; sch=max(0,(x-9)%6-3)
            if y>12 and (y-13)>(3 if (x-9)%6 in(1,2,3,4) else 2): continue
            t=0 if y<4 else 1 if y<12 else 2
            if x-a<4-ins//2 and y<13: t=max(0,t-1)
            if b-x<4 and y<13: t=2
            c.p(x,y0+y,R[t])
    c.r(3,cy-17,8,cy-10,HOUT[4]); c.r(4,cy-16,7,cy-12,g2.LEI[2]); c.r(4,cy-16,7,cy-15,g2.LEI[0]); c.r(7,cy-14,7,cy-11,g2.LEI[3]); c.r(9,cy-14,12,cy-14,HOUT[4])      # buitenboordmotor: achterkant
    c.outline(HOUT[4]); waterlijn(c,2,61)
    if links: c.a=c.a[:,::-1].copy()
    return c
def vracht3(K=GROENL,L=GOUD_):
    """smalle boomstamboot vol manden met fruit"""
    W,H=64,40; c=C(W,H); cy=30; m=(2,61,cy,8,6,5,K,L); romp(c,*m)
    for x,R in((14,GROENL),(25,GOUD_),(36,ROOD),(47,GROENL)):     # manden met een berg fruit
        c.r(x-5,cy-9,x+5,cy-3,HOUT[4]); c.r(x-4,cy-8,x+4,cy-4,STRO_[1]); c.r(x-4,cy-6,x+4,cy-6,STRO_[2]); c.r(x+3,cy-8,x+4,cy-4,STRO_[2])
        for dx,dy in((0,-13),(-4,-10),(0,-9),(4,-10)):         # ronde vruchten
            X,Y=x+dx-2,cy+dy-2; c.r(X+1,Y,X+3,Y+4,R[3]); c.r(X,Y+1,X+4,Y+3,R[3]); c.r(X+1,Y+1,X+3,Y+3,R[1]); c.p(X+1,Y+1,R[0]); c.p(X+3,Y+3,R[2])
    romp(c,*m,deel='voor'); c.outline(HOUT[4]); waterlijn(c,2,61); return c
def roei3(K=TUR,L=WIT_):
    """roeiboot met een roeier (hoed) en een peddel in het water"""
    W,H=64,48; c=C(W,H); cy=36; m=(2,61,cy,8,6,5,K,L); romp(c,*m); mens(c,30,cy-20,HOUT,ROOD,HUID2,STRO_); c.r(34,cy-11,38,cy-10,HOUT[4]); c.r(34,cy-12,38,cy-11,HUID2[0]); romp(c,*m,deel='voor')
    for i in range(20): x,y=37+i*2//5,cy-13+i; c.r(x-1,y,x+2,y,HOUT[4]); c.r(x,y,x+1,y,HOUT[1])      # peddel over de voorste rand
    c.r(43,cy+4,48,cy+9,HOUT[4]); c.r(44,cy+4,47,cy+8,HOUT[1]); c.r(44,cy+4,44,cy+8,HOUT[0])
    c.outline(HOUT[4]); waterlijn(c,2,42); return c
# ---- keuken: gemetseld fornuis, vuur in het stookgat, pan erbovenop
def keuken3():
    W,H=96,116; T=Toneel(W,H,90); P_=hx('b0a8c0','807890','585070','403858','281c38'); SO=hx('f8d878','f0a848','d87838','a85030','582828')
    for x in(5,91): T.zet(doos(x-2,x+2,62,66,0,50),None,HOUT,x=(x-3,x+3),z=(0,50)); T.zet(doos(x-2,x+2,101,105,0,63),None,HOUT,x=(x-3,x+3),z=(0,58))
    cx,cy=27,100
    def oven(q):
        v=q.ny>.6; i=abs(q.x-cx); gat=v&(i<9)&(q.z<14-np.maximum(0,i-4)**2/5); d,k=baksteen()(q),np.zeros(len(q.x),int); d=np.where(q.nz>.7,0,d); k[q.nz>.7]=1
        rand=v&(i<11)&(q.z<16-np.maximum(0,i-5)**2/5)&~gat; k[rand]=1; d=np.where(rand,.3,d); f_=np.abs((q.x-cx+1.5)%6-3); vl=10-f_*2.2-(I((q.x-cx+1.5)//6)%2)*2.5; k[gat]=2; d=np.where(gat,np.where(q.z<vl-4,0,np.where(q.z<vl,0,4)),d)
        k[gat&(q.z<vl-4)]=3; return d,[BAKST,STEEN,ROOD,GOUD_],k
    T.zet(doos(cx-15,cx+15,cy-8,cy+6,0,19),oven,BAKST,x=(cx-16,cx+16),z=(0,19))
    T.zet(draai(cx,cy-2,lambda z:11.5*np.sqrt(np.clip(1-((z-26)/11)**2,0,1)),19,31,.55),None,P_,x=(cx-15,cx+15),z=(19,31)); T.zet(min_(cil(cx,cy-2,12,6.6,30,33),cil(cx,cy-2,9.8,5,29,40)),None,P_,x=(cx-15,cx+15),z=(30,33)); T.zet(cil(cx,cy-2,10,5.2,30,32),None,SO,x=(cx-15,cx+15),z=(30,33),schaduw=False)
    T.zet(doos(46,88,92,106,0,12),lambda q:np.where((q.ny>.6)&(I(q.x)%8==0),1,0),HOUT,x=(46,89),z=(0,12))
    c=T.teken()
    for y in range(42):                                          # zeil met een nok: achtervlak, voorvlak dat breder uitloopt, donkere zijvlakken, geschulpte rand
        ins=max(0,round((22-y)*.4)) if y>7 else 6+(8-y)//3; a,b=2+ins,93-ins; Y=y+3
        for x in range(a,b+1):
            s=x//8; R=(TUR,WIT_)[s%2]
            if y>34 and (y-35)>(6 if 1<x%8<6 else 4): continue
            c.p(x,Y,R[2 if y<7 or y>34 else 0 if y<11 else 1] if R is not WIT_ else R[2 if y<7 or y>34 else 0 if y<22 else 1])
    c.outline(HOUT[4])
    for x,y,R in((22,67,GROENL),(27,65,ROOD),(31,68,GROENL)): c.r(x,y,x+1,y+1,R[1])
    for i,x in enumerate(range(48,82,8)): R=(ROOD,TUR,GOUD_,WIT_,GROENL)[i]; c.r(x-1,84,x+5,89,HOUT[4]); c.r(x,85,x+4,88,R[1]); c.r(x,85,x+4,86,(SO[1],WIT_[0])[i%2])
    return c
# ---- gym: hogere muren, dak met zichtbare hoeken en nok, kruin kleiner en los boven de stam
KRUIN=72
def g_blad3():
    W,H=176,240; T=Toneel(W,H,220); cx=88; yb=232; y0,y1=164,216; WH=48; NOK=hx('f8d8a0','e8b070','c08048','885838','482838')
    basis=houtwand([(34,17,15,18),(142,17,15,18)],GROENL)
    T.zet(doos(14,162,y0,y1,0,WH),basis,WIT_,z=(0,WH)); T.zet(doos(12,164,y0,y1+2,0,11),baksteen(),BAKST,z=(0,11))
    dx0,dx1,dy0,dy1,zt,ins=5,171,y0-8,y1+9,WH+48,34; ym=(dy0+dy1)/2
    def pannen(q):                                               # rijen evenwijdig aan de goot; zijvlakken een toon donkerder of lichter, hoekbalken licht
        zij=abs(q.nx)>.4; u=I(np.where(zij,q.y,q.x)); r=I(q.y-q.z); d=np.where(r%8==0,1,np.where(r%8==1,-.4,0))+np.where((u%16==0)&(r%16<8)|(u%16==8)&(r%16>=8),.7,0); d=np.where(zij,np.where(I(q.x)%8==0,.9,0),d)
        a=(q.z-WH)/(zt-WH); hx_=np.minimum(q.x-dx0-ins*a,dx1-q.x-ins*a); hy_=(dy1-ym)*(1-a)-abs(q.y-ym); hoek=(abs(hx_)<1.6)&(abs(hy_)<1.6); d=np.where(zij,d+np.where(q.x<cx,-.3,.5),d); k=hoek.astype(int); return np.where(hoek,-.6,d),[HOUT,NOK],k
    T.zet(schilddak(dx0,dx1,dy0,dy1,WH,zt,ins),pannen,HOUT,z=(WH,zt)); T.zet(doos(dx0-1,dx1+1,dy0-1,dy1+1,WH-3,WH),None,WIT_,z=(WH-3,WH)); T.zet(doos(dx0+ins-2,dx1-ins+2,ym-2.5,ym+2.5,zt-2,zt+2),None,NOK,z=(zt-2,zt+2))
    bast=lambda q:np.where(I(np.arctan2(q.x-cx,(q.y-ym)*1.6)*8)%3==0,1,0)
    T.zet(draai(cx,ym,lambda z:14+9*np.clip((zt+16-z)/22,0,1)**1.6-4*np.clip((zt-8-z)/20,0,1),zt-40,zt+44,.6),bast,HOUT,x=(50,126),z=(zt-40,zt+44)); st=len(T.d)-1; g=dy1+3
    for s in(-1,1):                                              # wortels: van de stamvoet over het dak naar de goot, langs de muur, en in tenen de grond in
        for P in([(10,ym+5,zt+7,7.5),(26,ym+15,zt-9,6.4),(41,g-8,WH+10,5.4),(47,g+1,WH-2,5),(46,g+1,WH-18,4.8),(49,g+1,13,5),(57,g+2,4,3.8),(66,g+3,1,2)],[(49,g+1,13,4),(44,g+3,4,3),(38,g+5,1,1.8)],[(49,g+1,13,4),(51,g+4,3,3),(53,g+8,1,1.8)]):
            f,X,Z=kabel([(cx+s*a,b,z,q) for a,b,z,q in P],4); T.zet(f,lambda q:np.where((I(q.z)*2+I(q.x))%11==0,.8,0),HOUT,x=X,z=Z)
    c=T.teken(); m=(T.id==st)&(np.roll(T.id,-1,0)!=st)&(np.roll(T.id,-1,0)<st); c.a[m,:3]=HOUT[4][:3]; m=np.roll(m,-1,0)&(T.id==st); c.a[m,:3]=HOUT[3][:3]; c.outline(HOUT[4]); r=random.Random(4); b=C(W,H); ky,kx,by=43,62,36; pl=[]
    for y in range(H):                                           # slagschaduw van de kruin op het dak
        for x in range(8,168):
            if ((x-cx-6)/58)**2+((y-ym+zt-4)/13)**2<1: c.shade(x,y,x,y,[HOUT])
    k=g2.kapok(); k.a[:,48:]=k.a[:,:48][:,::-1]; kr=KRUIN; blad=C(96,kr); blad.a=k.a[:kr].copy(); m=blad.a[...,3]>0; bl=np.zeros(m.shape,bool)
    for q in BLAD: bl|=(blad.a[...,:3]==np.array(q[:3])).all(-1)
    blad.a[~bl]=0                                                # zelfde bladerdek als de reuzenbomen (zelfde tegels), drie keer: links, rechts en midden bovenop
    for x,y in((8,14),(72,14),(40,6)): c.at(blad,x,y)      # op het tegelraster van de kaart
    gympoort(c,cx,yb-7,GKALK,BLAD,t_blad,diep=16,dak_=BLAD,h=60)
    return c
for n_ in('klok','koepel'): g2.GEB2.setdefault(n_+'_',g2.GEB2[n_])
# ---- deuren: elk soort huis zijn eigen deur, het deurblad altijd één cel breed
def kozijn(c,cx,yb,h,R,b=10): c.r(cx-b-1,yb-h-3,cx+b,yb,R[4]); c.r(cx-b,yb-h-2,cx+b-1,yb,R[1]); c.r(cx-b,yb-h-2,cx+b-1,yb-h-2,R[0]); c.r(cx+b-2,yb-h,cx+b-1,yb,R[2]); c.r(cx-9,yb-h,cx+8,yb,R[4])
def d_hout(c,cx,yb,L):
    """witte lijst, bovenlicht en dubbele paneeldeur"""
    kozijn(c,cx,yb,26,WIT_); c.r(cx-8,yb-25,cx+7,yb-21,RUIT[1]); c.r(cx-8,yb-25,cx-1,yb-24,RUIT[0]); c.r(cx-1,yb-25,cx,yb-21,WIT_[1]); c.r(cx-8,yb-20,cx+7,yb-20,WIT_[4])
    for x0 in(cx-8,cx): c.r(x0,yb-19,x0+7,yb,L[1]); c.r(x0,yb-19,x0,yb,L[0]); c.r(x0+7,yb-19,x0+7,yb,L[3]); [(c.r(x0+2,yb-t,x0+5,yb-t+6,L[2]),c.r(x0+2,yb-t,x0+5,yb-t,L[3])) for t in(17,8)]
    c.p(cx-2,yb-9,GOUD_[0]); c.p(cx+1,yb-9,GOUD_[0])
def d_steen(c,cx,yb,L):
    """natuurstenen omlijsting met kroonlijst, donkere deur"""
    kozijn(c,cx,yb,23,STEEN); c.r(cx-13,yb-29,cx+12,yb-25,STEEN[4]); c.r(cx-12,yb-28,cx+11,yb-26,STEEN[0]); c.r(cx-12,yb-26,cx+11,yb-26,STEEN[2]); c.r(cx-8,yb-22,cx+7,yb,L[2]); c.r(cx-8,yb-22,cx-7,yb,L[1]); c.r(cx+7,yb-22,cx+7,yb,L[3])
    for x0 in(cx-5,cx+1): [(c.r(x0,yb-t,x0+4,yb-t+7,L[3]),c.r(x0,yb-t+7,x0+4,yb-t+7,L[1])) for t in(20,10)]
    c.r(cx+5,yb-11,cx+6,yb-10,GOUD_[1])
def d_schuif(c,cx,yb,L):
    """brede schuifdeur met papieren ruitjes en een gouden bord erboven"""
    kozijn(c,cx,yb,22,L); c.r(cx-13,yb-31,cx+12,yb-24,L[4]); c.r(cx-12,yb-30,cx+11,yb-25,GOUD_[1]); c.r(cx-12,yb-30,cx+11,yb-30,GOUD_[0])
    for x in(cx-9,cx-2,cx+5): c.r(x,yb-28,x+3,yb-28,L[3]); c.r(x+1,yb-29,x+2,yb-26,L[3])
    c.r(cx-8,yb-21,cx+7,yb,L[2])
    for x in(cx-7,cx-4,cx+1,cx+4):
        for t in(20,15,10): c.r(x,yb-t,x+1,yb-t+3,GOUD_[0])
    c.r(cx-1,yb-21,cx,yb,L[4])
def d_bamboe(c,cx,yb,L):
    """gevlochten deur tussen bamboestijlen"""
    kozijn(c,cx,yb,22,BAMB); c.r(cx-8,yb-21,cx+7,yb,HOUT[2])
    for y in range(yb-20,yb,3):
        for x in range(cx-7,cx+7,4): c.r(x+(y%2)*2,y,min(cx+6,x+(y%2)*2+1),y+1,HOUT[0])
    c.r(cx-8,yb-11,cx+7,yb-10,HOUT[3]); c.p(cx+5,yb-8,GOUD_[0])
def d_kerf(c,cx,yb,L):
    """deur onder een houtgesneden boogje met geschilderde driehoeken"""
    kozijn(c,cx,yb,21,HOUT); c.r(cx-8,yb-20,cx+7,yb,L[1]); c.r(cx-8,yb-20,cx-8,yb,L[0]); c.r(cx+7,yb-20,cx+7,yb,L[3])
    for y0,R in((yb-17,WIT_),(yb-9,GOUD_)):
        for x in(cx-6,cx+1):
            for j in range(5): c.r(x+j//2,y0+j,x+5-j//2,y0+j,R[1])
    c.r(cx-11,yb-24,cx+10,yb-24,HOUT[4])
def met(d,f):
    """gebouw f, maar met deur d"""
    oud=g2.deur; sg_=sys.modules['switi_geb']; oud1=sg_.deur; g2.deur=sg_.deur=d
    try: return f()
    finally: g2.deur=oud; sg_.deur=oud1
def galerij(L=ROOD,D=hx('f0a888','d07058','a84c44','783038','401828')):
    """breed laag houten huis hoog op bakstenen neuten: rode zinken kap, open galerij, trap in het midden"""
    W,H=112,128; T=Toneel(W,H,110); cx=56; y1=112; y0=y1-34; B=14
    T.zet(doos(8,104,y0,y1-8,0,46),houtwand([(24,B+9,10,14),(88,B+9,10,14)],L),WIT_,z=(0,46)); T.zet(doos(7,105,y0,y1+1,B-3,B),lambda q:np.where((q.nz<.6)&(I(q.x)%8==0),1,0),HOUT,z=(B-3,B))
    for x in(9,33,79,103): T.zet(doos(x-4,x+4,y1-6,y1,0,B-2),baksteen(),BAKST,x=(x-5,x+5),z=(0,B-2)); T.zet(doos(x-1.5,x+1.5,y1-3,y1,B,46),None,WIT_,x=(x-2,x+2),z=(B,46))
    for a,b in((9,33),(79,103)): T.zet(lambda x,y,z,a=a,b=b:np.maximum(doos(a,b,y1-2.4,y1-.6,B,B+10)(x,y,z),np.where(z>B+8,-9,1.2-abs((x%5)-2.5))),None,WIT_,x=(a,b),z=(B,B+10))
    zink=lambda q:np.where(q.nz<.2,1,np.where(I(np.where(abs(q.nx)>.4,q.y,q.x))%8==0,1,np.where(I(np.where(abs(q.nx)>.4,q.y,q.x))%8==1,-.6,0)))
    T.zet(schilddak(2,110,y0-5,y1+6,46,80,24),zink,D,z=(46,80)); T.zet(doos(1,111,y0-6,y1+7,43,46),None,WIT_,z=(43,46)); T.zet(doos(25,87,(y0+y1)/2-1,(y0+y1)/2+2,79,82),None,WIT_,z=(79,82))
    for i in range(4): T.zet(doos(cx-12,cx+12,y1-2,y1+3+i*3,0,B-i*3.5),None,STEEN,x=(cx-13,cx+13),z=(0,B))
    c=T.teken(); c.outline(WIT_[4]); d_hout(c,cx,y1-B-3,L); return c
def blauw(o):
    a=o.a.copy(); [a.__setitem__((np.s_[:56],slice(None),slice(0,3)),np.where((o.a[:56,:,:3]==np.array(u[:3])).all(-1)[...,None],np.array(v[:3]),a[:56,:,:3])) for u,v in zip(ROOD[:4],BLW)]; o.a=a; return o
def rood_dak(f):
    """zelfde huis, maar met een rode zinken kap: zelfde tegels, ander palet"""
    o=f(); a=o.a.copy(); N=hx('f0a888','d07058','a84c44','783038')
    for u,v in zip(LEI[:4],N): o.a[(a[...,:3]==np.array(u[:3])).all(-1),:3]=v[:3]
    return o
def bus3():
    o=bus(); c=C(o.w,o.h+3); K_=hx('c89478')[0]
    c.r(5,o.h-5,o.w-4,o.h,K_); c.r(9,o.h+1,o.w-9,o.h+1,K_); c.at(o,0,0); return c
GEB3=dict(klok=lambda:met(d_steen,g2.GEB2['klok_']),koepel=lambda:met(lambda c,cx,yb,L:d_steen(c,cx,yb,GROENL),g2.GEB2['koepel_']),galerijg=lambda:galerij(GROENL,LEI),g_blad=g_blad3,balkon2=lambda:met(d_hout,balkon),balkonr=lambda:met(d_hout,lambda:rood_dak(lambda:balkon(2))),trapgevel=lambda:met(d_steen,trapgevel),terras_geel=terrashuis,terras_roze=lambda:blauw(terrashuis(ROZ,BLW)),winkel=lambda:met(d_schuif,winkel),bamboe=lambda:met(d_bamboe,bamboehuis),punt=lambda:met(d_kerf,puntdak),galerij=galerij)
SPUL3=dict(bus=bus3,taxi=taxi3,taxi2=lambda:taxi3(BLW,GOUD_,BLW,ROOD,WIT_,True),korjaal=vracht3,korjaalr=lambda:vracht3(ROOD,WIT_),korjaal2=roei3,keuken=keuken3)
if __name__=='__main__':
    b=Image.new('RGB',(640,640),(168,208,112)); x=y=6; hh=0
    for o in [f() for f in {n:q for n,q in {**GEB3,**SPUL3}.items() if n not in('galerijg','trapgevel','korjaalr')}.values()]:
        if x+o.w>634: x=6; y+=hh+6; hh=0
        i=Image.fromarray(o.a.astype('uint8'),'RGBA'); b.paste(i,(x,y),i); x+=o.w+6; hh=max(hh,o.h)
    b.resize((b.width*3,b.height*3),0).save(sys.argv[1])
