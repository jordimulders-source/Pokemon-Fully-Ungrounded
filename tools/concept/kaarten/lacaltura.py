"""La Caltura r3 (24 dec): kloof met doorlopende contouren, naar Sootopolis/Mt. Chimney/Mt. Pyre (eerdere rondes: lacaltura_r1.py, lacaltura_r2.py).
python3 lacaltura.py <uitmap> alles   (of: <uitmap> [rom] [rand|midden|bodem])   rom = echte GBA-tegels + budget + schermbeelden"""
import proef7, landschap, bouwer, veld, markt, huizen, sielo
from proef7 import *
from PIL import Image
from markt import spiegel,paleis,woning,stal,kleed,kar,parasol,lantaarn,bak,bank,kratten,slinger,waslijn,vlagmast,banier,bloempot,perk,vaten
from spullen import kraam,parasol,slinger,vlagmast,perk,mast
from spullen9 import hooggras,bloemen,bessentuin
from spullen10 import kraam10 as kraam9,was,cactus,zitbank
from parasol import terras2 as _terras
parasol9=lambda:_terras('kruk')      # hoek van Emerald (Route 109), krukken als in onze interieurs
import centers2; centers2.P9=8
markt.deuren_aan()
def zacht_(f): return lambda *a,**k:(lambda o:(setattr(o,'merk','zacht'),o)[1])(f(*a,**k))
DONKBL,DONKBR=hx('403858','482838')
PADK=hx('f0cca0','e0b488','c49068','98603c','60382c')
KL2=hx('e8b090','c07858','985040','683038','381c28')
BIO['bodem']=b_(MOS,MOSP,KL2,MEERW,T2(BLAD,BLAD,PAB),BLAD,0,lambda:[jungle.varen(),bush(1),bush(2,MAG),kei(KLEI)],KLEI,.8,pad='aarde',n=(4,2))
BIO['caltura']=b_(PUNA,PADK,KLEI,MEERW,T2(QUE),ICHU,1,lambda:[bush(1),bush(1,MAG),kei(KLEI)],KLEI,.3,pad='aarde',n=(4,2))
BIO['kloof']=dict(BIO['caltura'],bm=lambda:[bush(1)])                 # midden: struiken in plaats van bomen, de tegels gaan naar de stad
chalet_=bouwer.GEB['chalet']; missie_,mart_=bouwer.GEB['pc_missie'],bouwer.GEB['mart']
bouwer.GEB.update(b1=lambda:huizen.jaen(OKER,TURK,0,1),b2=lambda:stapelhuis(OKER,TURK),o1=lambda:huizen.leem(huizen.WARM,TURK),o2=lambda:huizen.jaen(OKER,TURK),j2=lambda:huizen.jaen(OKER,ROOD),j3=lambda:huizen.jaen(ROZE,ROOD),r1=lambda:huizen.jaen(ROZE,TURK,0,1),r2=lambda:stapelhuis(ROZE,BLW),
 kabel=lambda:station(),kabel2=lambda:station(BLW),kabel3=lambda:station(OKER),cholet=lambda:cholet_(),chalet=lambda:hut(),pc_missie=lambda:vast_(kleurset.pertegel(huizen.center(),('50b0e8 80d058','80d058>f8c868 48a050>e8b070 f06050>e0a048'))),mart=lambda:mart2(),paleis=lambda:paleis_())
import kleurset
_lant=lantaarn
def lantaarn(): return kleurset.zet(_lant(),'d8d0d8>f8f0d8 98a0b8>b8b0c0 888098>b8b0c0 585880>482838')
def paleis_():
    """ramen met witte roeden: glas, okermuur en kozijn passen dan samen in één palet"""
    o=kleurset.pertegel(kleurset.zet(paleis(),'183840>403858 585880>403858'),kleurset.LINT); a=o.a
    for y in range(0,o.h,8):
        for x in range(0,o.w,8):
            t=a[y:y+8,x:x+8]; v=(t[...,0].astype(int)<<16)|(t[...,1].astype(int)<<8)|t[...,2]
            if (v==0x98e0f8).any():
                for u,w in ((0xb07048,0x905840),(0x48a0a0,0xf8f8f8),(0x3058a0,0x3880d0),(0x387088,0x3880d0)): t[v==u,:3]=(w>>16,w>>8&255,w&255)
    return o
def mart2(): o=huizen.mart(); o.merk='fruit'; return o
def station(K=ROOD,stand=0):
    """drie stations, één onderbouw: alleen het dak heeft de kleur van de lijn (deelt zijn tegels)"""
    o=kabelstation(); a=o.a; kl=lambda c:int(c[0])<<16|int(c[1])<<8|int(c[2]); v=(a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2]; rij=np.arange(a.shape[0])[:,None]
    for i in range(5):
        m=v==kl(ROOD[i])
        if K is not ROOD: a[m&(rij<55),:3]=K[i][:3]
        a[m&(rij>=65),:3]=IJZER[3][:3]
    dak_kast(o,K); spiegel(o,8); huizen.voetvoor(o,97,6,105,17,(40,72)); huizen.schuifpui(o,56,97,stand); kleurset.pertegel(o,kleurset.LINT); o.merk='zacht'; return o
KASTK=hx('f8f8f8','b8b0c0','b8b0c0','403858','281838')               # grijzen die in elk dakpalet zitten: dan delen de drie stations hun kast
def dak_kast(o,K):
    """kast van het kabelwiel: bovenkant, zijkant, voorkant en schaduw op het dak, met een voet waar hij op het dak staat"""
    o.shade(30,34,84,41,[K]); o.r(31,0,80,37,KASTK[4]); o.r(32,1,79,8,KASTK[0]); o.r(32,7,79,8,KASTK[1]); o.r(32,9,79,36,KASTK[2]); o.r(36,11,75,34,KASTK[4])
    for y in range(-11,12):
        for x in range(-17,18):
            d=math.hypot(x/16.5,y/11)
            if d<=1: o.p(int(55.5+x),23+y,KASTK[0 if x+y<-4 else 1] if d>.76 else KASTK[1] if abs(x)<2 or abs(y)<1 or d<.25 else KASTK[3])
    o.r(29,37,82,40,KASTK[4]); o.r(30,38,81,38,KASTK[0]); o.r(30,39,81,39,KASTK[2])
def hut(stand=0): o=spiegel(chalet_(),8); huizen.hutdeur(o,o.w//2,80,TURK,stand); kleurset.zet(o,'683838>482838 387088>403858 183840>482838'); return kleurset.pertegel(o,('70d0b8','c0d8f0>f8f8f8 585880>482838 f8c868>e8b070 403858>482838 d8d0d8>f8f8f8'),('48a0a0','c0d8f0>f8f8f8 585880>482838 f8c868>e8b070 403858>482838'))
def cholet_(stand=0):
    o=spiegel(cholet(),8); huizen.schuifpui(o,48,129,stand,22); deel=lambda t,y0,y1,x0,x1: kleurset.zet(type('V',(),dict(a=o.a[y0:y1]))(),t,0,x0,x1)
    for a,b in ((0,29),(67,96)): deel('f8f0d8>f8f8f8 f0d8b0>b8b0c0',22,52,a,b); deel('f0d8b0>b8b0c0 d8d0d8>b8b0c0',88,136,a+(a>0)*-2,b+(a==0)*3)      # dakterras, vensterbanken en plint in één stel grijzen
    deel('f8c8e8>b8b0c0',40,54,0,96); kleurset.zet(o,'585880>403858 183840>482838 387088>48a0a0 68b8e0>50b0e8 3058a0>3880d0 e0a048>f8c868 b07048>905840 f8e8a0>f8f0d8'); return kleurset.pertegel(o,('d8d0d8 f8f0d8','d8d0d8>b8b0c0'),('d8d0d8 f0d8b0','f0d8b0>b8b0c0'),('c84898','982848>482838 905840>482838 888098>b8b0c0 d8d0d8>f8f0d8'),('70d0b8','387088>48a0a0 183840>482838'),kleurset.LINT)
def stapelhuis(M,L):
    o=huizen.gestapeld(M,L); y=o.h-6-72      # doek en rand op het dakterras: kleuren die samen in één palet passen
    kleurset.zet(o,'f8c868>f8a088 e0a048>f06050 d8d0d8>f8f0d8 585880>403858',y,0,32); return kleurset.zet(o,'d8d0d8>f8f0d8 982848>905840',y,32)
def vast_(o): o.merk='fruit'; return o      # letters, ballen, gezichten: nooit samenvoegen
def font_():
    """fontein in twee schalen, alles in dezelfde kijkhoek (ellipsen 0,6 hoog); water met diepte, lichtlijnen, rimpels en schuim waar de stralen neerkomen"""
    c=C(64,64); V=.6; X=32; Y=38
    def el(cy,r,f):
        for y in range(-int(r*V)-1,int(r*V)+2):
            for x in range(-r-1,r+1):
                d=math.hypot((x+.5)/r,y/(r*V))
                if d<=1: f(X+x,cy+y,d,x,y)
    el(Y,30,lambda x,y,d,i,j: c.r(x,y,x,y+6,KEI[2]))
    def wand(x,y,d,i,j):                                        # buitenwand: blokken met voegen
        if j>4 and d>.93:
            for q in range(1,7): c.p(x,y+q,KEI[3] if q==6 or q==3 or (x+(q>3)*5)%10==0 else KEI[1] if q in(1,4) and i<6 else KEI[2])
    el(Y,30,wand); el(Y,30,lambda x,y,d,i,j: c.p(x,y,KEI[2] if abs(i)%9==4 and d>.86 else KEI[0] if j<8 else KEI[1]))
    bin=set(); el(Y,25,lambda x,y,d,i,j: (bin.add((x,y)),c.p(x,y,KEI[4] if d>.95 and j<0 else KEI[3])))
    val=((13,8),(22,1),(6,12))                                  # waar de stralen in het bekken vallen (dx,dy)
    def water(x,y,d,i,j):
        if (x,y) not in bin: return
        i=abs(i+.5); t=3 if j<-7 or d>.93 and j<4 else 2        # diep en in de schaduw achteraan, helder vooraan
        n=math.sin(i*.62+math.sin(j*.8)*1.5)+math.sin(j*1.25+i*.33)
        if t==2 and n>1.35: t=1                                 # lichtlijnen op de bodem
        if t==3 and n>1.5: t=2
        for a,b in val:
            r=math.hypot(i-a,(j-b)/V)
            if r<1.6: t=-1
            elif 2.6<r<3.6: t=0 if (x+y)%3 else 1
            elif 3.6<=r<4.5: t=3 if t>1 else t
            elif 5.4<r<6.2 and t==2: t=1
        c.p(x,y,WIT if t<0 else WV[t])
    el(Y+4,25,water)
    for q in range(20,43):                                      # zuil, taps, met voet
        w=3 if q<37 else 4 if q<40 else 5; c.r(X-w-1,q,X+w,q,KEI[4]); c.r(X-w,q,X+w-1,q,KEI[2]); c.r(X-w,q,X-1,q,KEI[0]); c.r(X-w+1,q,X-w+1,q,KEI[1])
    for i in range(-8,8): c.p(X+i,43,WIT if i%3 else WV[0]); abs(i)<7 and c.p(X+i,44,WV[1])
    el(17,15,lambda x,y,d,i,j: c.r(x,y,x,y+4,KEI[3])); el(17,15,lambda x,y,d,i,j: c.p(x,y+1,KEI[2]) if j>5 else None)                       # bovenste schaal
    el(17,15,lambda x,y,d,i,j: c.p(x,y,KEI[0] if j<5 else KEI[1])); el(17,12,lambda x,y,d,i,j: c.p(x,y,KEI[3] if j<-5 else WV[3] if j<-3 else WV[1] if .5<d<.66 else WV[2] if d>.8 else WV[1] if (abs(i)+j)%5==0 else WV[2]))
    def straal(a,y0,b,y1,uit):                                  # boogstraal: loopt over de rand en valt steeds steiler
        n=y1-y0
        for q in range(n+1):
            p=a+(b-a)*math.sqrt(q/n)*uit+(b-a)*(1-uit)*q/n
            for z in (-1,1): x=int(X-.5+z*(p+.5)+.5); c.p(x,y0+q,WIT if q%5 in(0,1,2) else WV[0]); c.p(x+z,y0+q,WV[1] if q%4 else WV[0])
    straal(5,25,6,Y+4+11,.6); straal(10,23,13,Y+4+7,.8); straal(14,19,22,Y+4,.9)
    for a,b in val:                                             # opspattend schuim
        for dx,dy in ((-3,-2),(3,-3),(-2,-4),(2,-1),(4,-1),(-4,0)):
            for z in (-1,1): x=int(X-.5+z*(a+dx+.5)+.5); (x,Y+4+b+dy) in bin and c.p(x,Y+4+b+dy,WIT if dy<-2 else WV[0])
    for q in range(3,18): w=0 if q<6 else 1; c.r(X-1-w,q,X+w,q,WV[1]); c.r(X-1,q,X,q,WIT if q%4 else WV[0])                                 # spuiter
    for x,y in ((4,6),(6,9),(3,3),(8,13),(5,13)): c.p(X+x,y,WIT); c.p(X-1-x,y,WIT)
    for i in range(-5,5): c.p(X+i,18,WIT if i%2 else WV[0])
    k=C(64,64); k.a=c.a.copy(); k.outline(KEI[4]); k.a[:12]=c.a[:12]      # geen donkere rand om losse druppels
    o=spiegel(k,0); o.merk='fruit'; return o
_zetob=veld.Kaart.zetob; _hv={}
# één gedeelde set donkere randen, grijzen en houttinten voor alle spullen: anders raken de 13 paletten vol en verkleuren fruit en Poké Balls
GELIJK={}
for A_,B_ in ((TEJA,BAKS),(GRAS,BLAD),(STEEN,KEI),(PLANK,HOUT),(markt.GEELR,OKER),(IJZER,IJZER)): GELIJK.update({A_[i]:B_[i] for i in range(4)})
for A_ in (STEEN,KEI,KALK,BLW,TURK,IJZER,GLAS): GELIJK[A_[4]]=DONKBL
for A_ in (HOUT,PLANK,ROOD,OKER,TEJA,MAGR,ROZE,BAKS,markt.GEELR): GELIJK[A_[4]]=DONKBR
GELIJK.update({markt.DONK[0]:DONKBL,markt.DONK[1]:DONKBL,markt.DONK[2]:hx('281c38')[0]})
def gelijk(o):
    a=o.a; k=(a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2]; n=k.copy()
    for v,w in GELIJK.items(): n[k==(v[0]<<16|v[1]<<8|v[2])]=w[0]<<16|w[1]<<8|w[2]
    a=a.copy(); a[...,0],a[...,1],a[...,2]=n>>16,(n>>8)&255,n&255; op=-o.h%8; zp=(-o.w%16)//2 if o.w>80 and o.w%2==0 else 0; q=C(o.w+2*zp,o.h+op); q.a=np.pad(a,((op,0),(zp,zp),(0,0)));      # hoogte op veelvoud van 8, zodat bescherm() de echte tegels herkent
    q.__dict__.update({x:y for x,y in o.__dict__.items() if x not in('a','w','h')}); return q
def zetob(s,o,cx,cy,schaduw='gebouw',dicht=None,dx=0,dy=0,deur=None,voor=None):
    """deur altijd midden op één cel, zodat het pad er recht op uitkomt"""
    if getattr(o,'soort','')=='item': s.items.append((cx,cy)); s.bezet[cy,cx]=True; return      # items zijn in de game losse objecten: echte Poké Ball, zie poppen()
    o=gelijk(o)
    if o.w<=32 and o.h<=32 and np.isin(o.a[...,0][o.a[...,3]>0],[int(q[0]) for q in BIO['sneeuw']['ro']]).mean()>.95: o=bescherm(o)      # grijze keien blijven grijs
    if o.w in(96,176) and o.h>70 and getattr(o,'merk','')!='gym' or 'fruit' in str(getattr(o,'merk','')): o=bescherm(o)      # grote gebouwen en fruit niet laten verkleuren
    if getattr(o,'merk','')=='zacht':
        q=o.a.copy(); q[...,:3]&=0xF8; q[q[...,3]==0]=0
        for y in range(0,o.h//8*8,8):
            for x in range(0,o.w//8*8,8): gba.ZACHT[q[y:y+8,x:x+8].tobytes()]=float(os.environ.get('ZACHT',5))
    if deur is not None:
        dx=round(((deur-cx)*P+8-o.w/2)/8)*8
        if dx and dicht: dicht=(dicht[0]+1,dicht[1])
    return _zetob(s,o,cx,cy,schaduw,dicht,dx,dy,deur,voor)
veld.Kaart.zetob=zetob
# ---- wanden met zijkanten
_klif=veld.Kaart.klif; ZB=13
def klif(s,k,R,tex,G,h=32,**kw):
    u,top=_klif(s,k,R,tex,G,h=h,**kw); s.rots|=(u&~top)|(top&veld.edge(top,2))|((sh(u,0,1)|sh(u,0,-1))&~u)      # rots en rand per pixel: hier geen hoog gras
    if not getattr(s,'zijwand',False): return u,top
    klaar_=u.copy()
    for d in range(1,ZB+1):
        for z in (1,-1):
            m=sh(top,0,z*d).copy()
            for j in range(4,int(h*(1-d/ZB))+1,4): m|=sh(top,j,z*d)
            m&=~klaar_; klaar_|=m; s.rots|=m; t=tex[(s.yy//2+d*2)%tex.shape[0],(s.xx+s.yy)%tex.shape[1]]*0+(1 if z<0 else 2)
            gr=((s.yy+(d*3)//2)%8); t=np.where(gr==0,3,np.where(gr==1,1 if z<0 else 1,t)); t=np.where((d>=ZB-3),3,t); t=np.where(d<=2,2,t)
            for i in range(5): s.zet(m&(t==i),R[i])
            if d==ZB: s.zet(m,R[4])
    return u,top
veld.Kaart.klif=klif
# ---- uitgesleten zandpaden: schuin waar het kan, wisselende breedte, rafelrand; stenen alleen op de pleinen
_zoek=landschap.zoekpad; _pad=veld.Kaart.pad
def zoek(L,vrij,wand,a,b,WH,ruis,glad):
    wand=wand&~S['verbod']                                      # rand, midden en bodem zijn alleen met de kabelkar verbonden
    yy,xx=np.mgrid[0:L.shape[0],0:L.shape[1]]; dx,dy=b[0]-a[0],b[1]-a[1]; n=math.hypot(dx,dy) or 1; t=((xx-a[0])*dx+(yy-a[1])*dy)/n; af=((xx-a[0])*dy-(yy-a[1])*dx)/n
    boog=np.sin(np.clip(t/n,0,1)*np.pi*(2 if n>16 else 1))*n*.1*(1 if (a[0]+b[1])%2 else -1)
    return _zoek(L,vrij,wand,a,b,WH,np.minimum(ruis,.7)+np.abs(af-boog)*.45,glad*.3)
def pad(s,cel,R=PAD,G=GRAS,soort='keien',r=7):
    if soort!='aarde': return _pad(s,cel,R,G,soort,r)
    c=[sh(cel,a,b_) for a,b_ in ((1,0),(-1,0),(0,1),(0,-1))]; x=s.xx%P; y=s.yy%P; g=lambda m:np.kron(m,np.ones((P,P),bool)); B_,O_,L_,R_=map(g,c)
    # rand hangt alleen van de vier buurcellen af (weinig tegels): inspringende rafelrand en ruime bochten, eigen golf per zijde
    gx=gy=np.array([3,3,2,1,1,2,3,4,4,3,2,1,1,2,3,3])      # spiegelbeeld per cel: links en rechts, boven en onder zijn dezelfde tegels
    pm=g(cel)
    pm&=~(~B_&(y<gx[x]))&~(~O_&(y>15-gy[x]+1))&~(~L_&(x<gy[y]))&~(~R_&(x>15-gx[y]+1))
    r_=9
    for v,h,X,Y in ((B_,L_,x,y),(B_,R_,15-x,y),(O_,L_,x,15-y),(O_,R_,15-x,15-y)): pm&=~(~v&~h&(X<r_)&(Y<r_)&((X-r_)**2+(Y-r_)**2>(r_-1)**2))
    s.padcel|=cel
    s.textuur(pm,veld.aarde(),R); rf=pm&edge(pm,2)&(np.minimum(x,15-x)//2%2==np.minimum(y,15-y)//2%2); s.zet(pm&edge(pm,1),R[2]); s.zet(rf,R[2])
    if S.get('pm') is None: S['pm']=np.any([vlek(s.W,s.H,*q,5,.12) for q in S['plein']],0)
    st=cel&S['pm']
    if st.any(): _pad(s,st,KEI,G,'keienvol',r)
    return pm
veld.Kaart.pad=pad
landschap.zoekpad=zoek
def stapel():
    """rotswand van 16x16: vier ongelijke afgeronde brokken in twee verspringende lagen (de rand van de wand kost dan nog de helft van de tegels)"""
    t=np.full((16,16),4); 
    for x0,y0,w,h in ((1,0,8,7),(10,1,6,6),(-3,8,6,7),(4,7,9,8)):
        for j in range(h):
            for i in range(w):
                hoek=min(i,w-1-i)+min(j,h-1-j)
                if hoek<(2 if w>7 else 1): continue
                t[(y0+j)%16,(x0+i)%16]=0 if j==0 and i<w-2 or i==0 and j<h-2 else 2 if j>=h-2 or i>=w-1 else 1
    return t
landschap.ROTS=stapel()                                # stenen herhalen om de cel: elke bocht van de wand kost de helft van de tegels
def lucht(k,soort,seed=3): k.zet(np.ones((k.ph,k.pw),bool),hx(*['70b8f8']*5)[0])           # als Mt. Pyre Summit: effen, alleen boven de top
landschap.achtergrond=lucht
# ---- hoogtes, met de hand uitgezet: (x,y) van de zuidrand van elk terras; bewust ongelijk (landtongen, inhammen, dubbele wanden)
KROM={5:[(0,43),(6,48),(12,47),(17,41),(26,40),(33,45),(38,42),(44,47),(51,43),(59,49)],
 4:[(0,58),(7,62),(13,54),(20,55),(26,61),(32,58),(37,53),(43,59),(50,65),(59,60)],
 3:[(0,79),(8,83),(14,78),(20,74),(27,75),(34,81),(39,77),(45,71),(52,78),(59,87)],
 2:[(0,108),(9,107),(16,100),(25,99),(31,99),(36,103),(42,108),(48,105),(54,110),(59,112)],
 1:[(0,127),(8,128),(14,120),(21,123),(27,119),(34,120),(40,123),(46,127),(52,123),(59,129)]}
# zijwanden: (y,breedte) van elke trede; links en rechts verschillend
LINKS=[[(34,0),(44,2),(51,8),(58,5),(67,9),(74,3),(85,6)],[(117,0),(119,5),(124,9),(128,2),(134,0)]]
RECHTS=[[(38,0),(43,3),(50,9),(57,5),(66,12),(74,6),(82,4),(99,8),(107,5),(116,9),(121,3),(122,0),(142,0),(149,12)],[(103,0),(110,4),(116,0)]]
ZAK={6:0,5:0,4:3,3:6,2:6,1:6,0:6}; zak=lambda y,l:y+ZAK[l]            # terrassen onder de rand zijn dieper gemaakt: alles schuift mee
TREE={5:(28,34),4:(25,30),3:(31,36),1:(25,31)}                                  # rechte stukken rand waar een trap past
landschap.steen_=lambda b:[kei(BIO[b]['ro'])]                 # één grote kei per gebied is genoeg
def hf(W,H):
    x=np.arange(W); y=np.arange(H); L=np.zeros((H,W),int); r=np.random.default_rng(4); ruw=lambda n,s: np.interp(np.arange(n),np.arange(0,n+s,s),r.uniform(-1,1,n//s+2)[:len(np.arange(0,n+s,s))])
    for n in range(1,6):
        q=np.interp(x,*zip(*KROM[n]))+1.1*ruw(W,5)+ZAK[n]
        if n in TREE: a,b=TREE[n]; q[a:b+1]=round(q[a:b+1].mean())+.2
        L=np.where(y[:,None]<=q[None],n,L)
    ex=np.zeros((H,W),int)
    for T_,links in ((LINKS,1),(RECHTS,0)):
        for q in T_:
            q=[(Y+6 if Y>=66 else Y,B_) for Y,B_ in q]; b=np.interp(y,*zip(*q),left=0,right=0); b=np.where(b>.5,b+1.0*ruw(H,4),-1); b=np.where((y>92)&(y<123)&(links==1),-1,b); ex+=(x[None]<b[:,None]) if links else (x[None]>W-1-b[:,None])
    L=np.where(L>=5,L,np.minimum(5,L+ex))
    sneeuw=np.interp(x,[31,34,38,43,49,54,59],[3,12,18,17,21,18,23])+.8*ruw(W,4); sneeuw[51:58]=20.2; L=np.where((x>30)[None]&(y[:,None]<=sneeuw[None]),6,L)
    # geen lucht: een besneeuwde bergketen sluit de noordkant af, bergruggen de zijkanten (naar Mt. Pyre / Mt. Chimney)
    n6=np.interp(x,[0,6,12,18,24,29,32],[9,8,11,7,9,6,5])+.6*ruw(W,4); L=np.where((x<=32)[None]&(y[:,None]<=n6[None]),6,L)
    for T_,links in ((RUGL,1),(RUGR,0)):
        b=np.interp(y,*zip(*T_),left=0,right=0); b=np.where(b>.5,b+.7*ruw(H,3),-1); L=np.where((x[None]<b[:,None]) if links else (x[None]>W-1-b[:,None]),6,L)
    n7=np.interp(x,[0,6,12,18,24,29,33,39,42,46,48,53,55,59],[4,3,6,2,4,1,2,1,3.3,3.3,1,1,3.3,3.3]); return np.where(y[:,None]<=n7[None],7,L)
RUGL=[(20,0),(22,3),(26,2),(27,0),(37,0),(39,3),(44,4),(50,3),(53,0)]; RUGR=[(27,0),(29,3),(34,2),(40,4),(46,3),(50,2),(53,0)]
IJ=hx('f8f8f8','c8c8d8','8888a0','585870','282840')
_gras=sielo.grasveld
landschap.bomen_=lambda *a,**k:None                              # niets meer los in het veld strooien: struiken staan in groepjes tegen een wand
def grasveld(k,m,*a,**q): pass                              # het hoge gras wordt per terras met een reden gelegd, zie aankleden()
for m_ in list(sys.modules.values()):
    if getattr(m_,'grasveld',None) is _gras: m_.grasveld=grasveld
gba.TINT=.8; gba.ZOEK=18
import kleurset; gba.VASTPAL=dict(rand=kleurset.vaste('stad','plein','sneeuw','rood','oker','blauw','turk','tuin','m_roze','m_oker','cholet'),midden=kleurset.vaste('stad','plein','rood','oker','blauw','turk','tuin','m_roze','m_oker'),bodem=kleurset.vaste('stad','plein','mos','rood','oker','blauw','turk','tuin','m_roze'))
_leg=veld.Kaart.leg
def leg(s):
    leg_(s); import kleurset; og=np.kron(s.onder,np.ones((8,8),bool)); vg=s.g.a.copy(); kleurset.vast(vg,True); kleurset.pertegel(type('V',(),dict(a=vg,h=s.ph,w=s.pw))(),('a0d070 c08050','c08050>c09068 e8b070>e0b088')) if og.any() else 0; s.g.a[og]=vg[og]      # een muur onder een kabel houdt zijn muurkleuren
    kleurset.vast(s.g.a); gq=s.g.a; gq[(gq[...,:3]==(0xf0,0xd8,0xb0)).all(2)&~og,:3]=(0xf8,0xc8,0xa0); kleurset.vast(s.b.a,True); donkergras(s.b.a); gd=s.g.a; gd[(gd[...,:3]==(0x18,0x38,0x40)).all(2)&~s.nat,:3]=(0x40,0x38,0x58); bewaak(s);
def donkergras(a):
    """de donkere rand van hoog gras op aarde: dezelfde tint als de aarde eromheen"""
    t=a.reshape(a.shape[0]//8,8,-1,8,4).transpose(0,2,1,3,4).copy(); v=(t[...,0].astype(int)<<16)|(t[...,1].astype(int)<<8)|t[...,2]; m=(v==0x183840)&(v==0x687838).any((2,3))[...,None,None]; t[m,:3]=(0x40,0x38,0x58); a[:]=t.transpose(0,2,1,3,4).reshape(a.shape)
def bewaak(s):
    """alles wat een voorwerp of kabel is mag nooit met een andere tegel samengaan; alleen randjes van grond en rots mogen dat, en alleen als je het niet ziet"""
    t=lambda A: A.reshape(s.H*2,8,s.W*2,8,4).transpose(0,2,1,3,4)
    b=s.b.a.copy(); b[...,:3]&=0xF8; b[b[...,3]==0]=0
    for A,m in ((t(b),t(b)[...,3].any((2,3))),(t(np.dstack([s.g.a[...,:3]&0xF8,np.full((s.ph,s.pw),255,np.uint8)])),s.onder)):
        for y,x in zip(*np.nonzero(m)): gba.BESCHERM.add(A[y,x].tobytes())
def leg_(s):
    s.onder=np.zeros((s.H*2,s.W*2),bool)
    """kabels en cabines hangen boven alles: op die cellen gaat wat eronder staat (gebouw, mast) naar de onderste laag, de kabel naar de laag over de speler"""
    _leg(s); K_=C(s.pw,s.ph); K_.a=s.kab.a.copy()
    for q in s.ob:                                              # kabels eindigen op de balken van de mast en lopen achter de poten langs
        if q[3].w==32 and q[3].h==96: K_.a[q[2]+2:q[2]+96,max(0,q[1]):q[1]+32]=0
    top={(q[1]//P,Y):q[2] for q in s.ob if q[3].w==32 and q[3].h==96 for Y in range(q[2]//P,(q[2]+95)//P+1)}
    for a,b in getattr(s,'lood',()):                            # wat naar beneden gaat hangt vóór de mast, van de balk tot over de voet
        t=top.get((a//P,b//P),top.get((a//P-1,b//P)))
        if t is not None and b>=t+18: K_.p(a,b,IJZER[4]); K_.p(a+1,b,KEI[2])
    for (a,b),q in getattr(s,'goed',{}).items(): K_.p(a,b,q)      # de goederenlijn hangt vóór de masten van de andere lijn langs
    for x,y,o in s.kabien: K_.at(o,x,y)
    al=K_.a[...,3]>0
    for Y in range(s.H):
        for X in range(s.W):
            z=(slice(Y*P,Y*P+P),slice(X*P,X*P+P)); m=al[z]
            if not m.any(): continue
            if not s.over[Y,X]: b=s.b.a[z]; q=b[...,3]>0; s.g.a[z][q]=b[q]; b[...]=0; s.onder[Y*2:Y*2+2,X*2:X*2+2]|=q.reshape(2,8,2,8).any((1,3))
            s.b.a[z][m]=K_.a[z][m]; s.over[Y,X]=True; t=s.b.a[z].copy(); t[...,:3]&=0xF8; t[t[...,3]==0]=0
            for j in (0,8):
                for i in (0,8):
                    if m[j:j+8,i:i+8].any(): gba.ZACHT[t[j:j+8,i:i+8].tobytes()]=12.          # een kabel met gaten valt meteen op
veld.Kaart.leg=leg
def doorhang(p,q,zak=6):
    """kabel die doorhangt, als keten van stukjes van 8 px. De helling loopt steeds dezelfde kant op (gesorteerd), dus nergens een knik of golf; even stapjes, zodat stukjes
    dezelfde tegel delen. Steil (van je af of naar je toe): eerst recht naar beneden en dan steeds schuiner; liggend: een boog naar beneden."""
    (x0,y0),(x1,y1)=p,q
    if abs(y1-y0)>=abs(x1-x0):
        if y0>y1: return doorhang(q,p,zak)[::-1]
        n=max(1,(y1-y0)//8); d=x1-x0; w=[round(d*i/n) for i in range(n+1)]; r=sorted((b-a for a,b in zip(w,w[1:])),key=abs); u=[]; x=x0
        for i,s_ in enumerate(r):
            for j in range(8): u.append((x+int(s_*j/8),y0+i*8+j,True))
            x+=s_
        return u+[(x1,y,True) for y in range(y0+n*8,y1)]
    if x0>x1: return doorhang(q,p,zak)[::-1]
    A=x0//8; n=max(1,x1//8-A); d=y1-y0; e=1 if zak>6 else 2; w=[e*round((d*(t:=i/n)+zak*4*t*(1-t))/e) for i in range(n+1)]; r=sorted((b-a for a,b in zip(w,w[1:])),reverse=True); u=[]; y=y0
    for i,s_ in enumerate(r):
        for j in range(8): u.append(((A+i)*8+j,y+int(s_*j/8),False))
        y+=s_
    return u
def kabel(k,pts,cab=(),bak=False,zak=6):
    """draagkabels langs masttoppen en stationswielen (pixels); cab = (lengte langs de lijn 0..1, kleur)"""
    pts=[(a//1,b//1) for a,b in pts]; lijn=[]; k.goed=getattr(k,'goed',{})
    M=getattr(k,'mastp',set())
    for p,q in zip(pts,pts[1:]):
        if abs(q[0]-p[0])>abs(q[1]-p[1]): z=16 if q[0]>p[0] else -16; p,q=((p[0]+z,p[1]) if p in M else p),((q[0]-z,q[1]) if q in M else q)      # de kabel begint aan de zijkant van de mast, precies op zijn balk
        lijn+=doorhang(p,q,zak)
    for x,y,st in lijn:
        for d in ((0,) if bak else (-8,8) if st else (-8,8)):
            if st and any(abs(x+d-cx)<16 and cy-3<=y<=cy+4 for cx,cy in M): continue      # niet over de balk zelf: de kabel begint aan de rand ervan
            if st: k.lood=getattr(k,'lood',set())|{(x+d,y)} if not isinstance(getattr(k,'lood',None),set) else (k.lood.add((x+d,y)) or k.lood)
            a,b=(x+d,y) if st else (x,y+(d>0)*8); k.kab.p(a,b,IJZER[4]); bak and k.goed.update({(a,b):IJZER[4],(a,b+1):KEI[2],(a,b+2):IJZER[4]}); k.kab.p(a+(1 if st else 0),b+(0 if st else 1),KEI[2]); bak and k.kab.p(a,b+2,IJZER[4])
    for q,K in cab:
        w=int(q*(len(lijn)-1)); x,y,st=lijn[w]; x,y=min((abs(i-w),t[0],t[1]//8*8+4) for i,t in enumerate(lijn) if t[2] and t[0]%8==0)[1:] if st else (min((t for t in lijn if t[0]%8==0),key=lambda t:abs(t[0]-x)+99*t[2])[:2])      # cabine op het raster: dan is elke cabine dezelfde tegels
        o=spiegel(kleurset.zet(bakje(K),'d8d0d8>f8f0d8 98a0b8>b8b0c0 888098>b8b0c0 585880>403858') if bak else cabine(K) if K is BLW else kleurset.zet(cabine(K),'98e0f8>f8f8f8 50b0e8>b8b0c0 3880d0>b8b0c0 98a0b8>b8b0c0 d8d0d8>f8f8f8 888098>b8b0c0'),0); k.kabien.append((x-16+(8 if st and not bak else 0),y-1,bescherm(o)))      # de klem zit op een van de twee kabels
def cabine(K=ROOD):
    """gondel van sielo.py met een dak waar je van boven op kijkt"""
    o=sielo.cabine(K); k=[tuple(q) for q in K]
    for y in range(9,16):
        for x in range(32):
            if o.a[y,x,3] and tuple(o.a[y,x,:3]) in k[:4]: o.p(x,y,K[0] if y<14 else K[2])
    return o
def bakje(K):
    """open ertsbakje van een goederenlijn: geen deur, geen ramen, vol stenen"""
    c=C(32,32); I=IJZER; c.r(15,0,16,5,I[4]); c.r(4,5,27,7,I[4]); c.r(5,6,26,6,I[1])      # ophangbeugel
    for x in (4,26): c.r(x,8,x+1,18,I[4])
    for x,y,w in ((7,13,7),(17,13,7),(11,10,8)):                 # drie flinke brokken erts
        c.r(x+1,y-1,x+w-2,y-1,K[4]); c.r(x,y,x+w-1,18,K[4]); c.r(x+1,y,x+w-2,18,K[2]); c.r(x+1,y,x+w-3,y+3,K[1]); c.r(x+2,y,x+3,y+1,K[0])
    for q in range(12):                                         # stalen kiepbak, naar onder smaller
        z=q//3; a,b=3+z,28-z; c.r(a,17+q,b,17+q,I[4]); c.r(a+1,17+q,b-1,17+q,I[0] if q in(1,2) else I[4] if q in(3,11) else I[1] if q<8 else I[2])
    return c
# ---- wensplekken; zoekplek() zoekt de dichtstbijzijnde plek op dat terras die vlak en vrij is
HUIS=[('paleis',19,88,2),('kabel',12,29,5),('cholet',48,34,5),('j2',4,22,5),('j3',40,26,5),('j3',24,20,5),('chalet',36,10,6),('chalet',50,8,6),
 ('r1',14,54,4),('b1',23,54,4),('r1',31,55,4),('r1',38,53,4),('b1',46,55,4),
 ('kabel',12,71,3),('r1',17,63,3),('b1',34,65,3),('kabel3',40,73,3),
 ('pc_missie',12,89,2),('mart',39,88,2),('kabel2',46,99,2),('b1',8,90,2),('r1',47,87,2),
 ('kabel2',37,118,1),('r2',30,110,1),('r2',46,130,0),('o1',12,109,1),
 ('o1',17,128,0),('r2',33,126,0),('o1',40,128,0)]      # elke kaart eigen huistypes: rand = Calle Jaén met balkon, midden = laag met pannendak, bodem = leem en gestapeld
ST=lambda K,s,W=48,v='luifel',n=0:(lambda:kraam9(K,s,W,v,n))      # rood = bessen, geel = geweven doeken, blauw = drankjes en (bodem) evolutiestenen
# markten: (tekening,x,y,terras,(breed,diep))
MARKT=[(ST(ROOD,'bes',64),20,30,5,(4,3)),(ST(ROOD,'bes',48,'punt',1),25,30,5,(3,3)),(ST(OKER,'deken',48,'punt'),30,30,5,(3,3)),(ST(OKER,'deken',48,'punt',1),34,30,5,(3,3)),
 (ST(ROOD,'bes',64),20,37,5,(4,3)),(ST(BLW,'drank',48,'punt'),29,37,5,(3,3)),(ST(BLW,'drank',48,'punt',1),33,37,5,(3,3)),
 (ST(ROOD,'bes',48,'punt'),18,95,2,(3,3)),(ST(OKER,'deken',48,'punt'),14,95,2,(3,3)),(ST(ROOD,'bes',48,'punt'),27,95,2,(3,3)),(ST(OKER,'deken',48,'punt'),31,95,2,(3,3)),
 (ST(BLW,'steen',64),30,133,0,(4,3)),(ST(BLW,'steen',48,'punt',2),25,133,0,(3,3)),(ST(BLW,'steen',48,'punt'),35,133,0,(3,3))]
# losse spullen, elk met een reden: terras bij de markt, banken en bakken op de pleinen
SPUL=[(parasol9,43,36,5,(3,2)),(parasol9,42,41,5,(3,2)),(zitbank,25,39,5,(2,1)),(zitbank,31,40,5,(2,1)),(zitbank,24,138,0,(2,1)),(zitbank,36,138,0,(2,1))]
LAMP=[(18,37,5),(36,37,5)]
SLING=[]
VLAG=[(ROOD,18,96,2,0),(ROOD,37,98,2,0),(ROOD,17,33,5,0),(ROOD,40,34,5,0),(ROOD,23,140,0,0),(ROOD,39,140,0,0),(ROOD,42,12,6,0)]
SLING2=[]      # vlaggetjes alleen boven de markten
LOK=[43,41]                                                        # terrasje op de lip van de rand: zichtbaar vanaf het midden
S=dict(deel=[(0,49),(43,109),(106,154)],breed=[(0,60),(5,55),(0,60)],m=(60,155),buiten='lucht',zij=True,hf=hf,seed=5,erf=True,
 bio=['bodem','bodem','kloof','kloof','kloof','caltura','sneeuw','sneeuw'],wh=[2,3,4,2,3,3,3,3],slinger=.8,dicht=.7,padtrap=True,gras=9999,strooi=0,brug=True,vlak=[(1,'v',7,139,3,1.6)],
 bed=[([(0,147),(12,144),(25,148),(40,147),(48,143),(60,145)],3)],plein=[(28,34,12.6,6.3),(25,99,11,5),(31,138,9,4.8)])
GROT=(20,109,1)
VIA=[[(0,31,5),(11,31,5),(20,33,5),(29,33,5),(41,35,5),(44,30,5)],[(41,30,5),(42,15,6),(48,11,6),(59,9,6)],[(0,97,2),(10,95,2),(20,93,2),(31,94,2),(41,96,2),(51,99,2)],
 [(33,90,2),(33,72,3),(22,69,3),(13,74,3)],[(22,69,3),(26,56,4),(38,54,4),(47,59,4)],[(26,56,4),(12,57,4)],
 [(36,121,1),(28,115,1),(18,119,1)],[(28,115,1),GROT],[(28,115,1),(26,130,0),(35,131,0),(31,136,0),(33,147,0)]]
ITEM=[(47,42,5),(14,43,5),(50,118,1),(10,146,0)]
HUIS=[(n,x,zak(y,l),l) for n,x,y,l in HUIS]; MARKT,SPUL=[[(f,x,zak(y,l),l,d) for f,x,y,l,d in q] for q in (MARKT,SPUL)]; LAMP,ITEM=[[(x,zak(y,l),l) for x,y,l in q] for q in (LAMP,ITEM)]
VIA=[[p if p is GROT else (p[0],zak(p[1],p[2]),p[2]) for p in w] for w in VIA]; SLING=[(x,y+6*(y>60),w) for x,y,w in SLING]
def plan():
    L,T,w=hoogtes(S); H,W=L.shape; N=len(T); WH=wanden(S,N); land=(L>=0)&~np.any([neer(T[n],WH[n])&~T[n]&(L<n) for n in range(1,N)],0)
    for n in range(1,N): E=neer(T[n],WH[n]); land&=~((sh(T[n],0,1)|sh(T[n],0,-1))&~E)
    S['verbod']=np.any([neer(T[n],WH[n])&~T[n] for n in (2,5)],0)
    S['zijc']=land; bez=np.zeros((H,W),bool)
    def zoekplek(x,y,n,w,h,ex=1,ver=14):
        for r in range(0,ver):
            for dy in range(-r,r+1):
                for dx in (range(-r,r+1) if abs(dy)==r else (-r,r)):
                    X,Y=x+dx,y+dy
                    if X<1 or X+w>=W or Y-h<1 or Y+3>=H: continue
                    v=(slice(Y-1,Y+3),slice(max(0,X-1),X+w+1))
                    if land[v].all() and (L[v]==n).all() and not bez[Y-h:Y+3,max(0,X-ex):X+w+ex].any(): return X,Y
        print('geen plek',x,y,n)
    kan=[(abs(X-33)-3*Y,X,Y) for X in range(27,56) for Y in range(36,56) if land[Y-1:Y+1,X-1:X+4].all() and (L[Y-1:Y+1,X-1:X+4]==5).all() and not (L[Y+1,X:X+3]==5).all() and land[Y+4:Y+6,X+1].all() and (L[Y+4:Y+6,X+1]==4).all()]
    LOK[:]=min(kan)[1:]; uit=[]; k_=[]; bez[LOK[1]-2:LOK[1]+1,LOK[0]-1:LOK[0]+4]=True; pass      # de lip van de rand blijft vrij: daar staat iemand naar beneden te kijken
    pl=[]; HU=[]
    for n,x,y,l in HUIS[:1]:                                    # het paleis eerst, dan de fontein er recht voor
        q=zoekplek(x,y,l,11,4); HU.append((n,*q)); bez[q[1]-8:q[1]+2,q[0]:q[0]+11]=True; f=zoekplek(q[0]+3,q[1]+6,2,5,3); k_.append((font_,f[0],f[1],(4,3))); bez[f[1]-3:f[1]+2,f[0]-1:f[0]+5]=True; S['plein'][1]=(f[0]+2,f[1]-1,12,5.5)
        bez[q[1]+1:f[1]-2,q[0]+3:q[0]+8]=True
    uit+=HU
    for n,x,y,l in HUIS[1:]:
        o=geb(n); w,h=(o.w+15)//16,(o.h+7)//16; w+=w%2==0; q=zoekplek(x,y,l,w,min(h,4))
        if q: uit.append((n,*q)); bez[q[1]-h+1:q[1]+2,q[0]:q[0]+w]=True
    S['klant']=[]
    def zet(lijst,markt_):
        for f,x,y,l,d in lijst:
            q=zoekplek(x,y,l,d[0],d[1],0,14 if markt_ else 6)
            if q:
                bez[q[1]-d[1]+1:q[1]+1,q[0]:q[0]+d[0]]=True; k_.append((f,*q,(d[0],max(1,d[1]-1))))
                if markt_: S['klant'].append((q[0]+d[0]//2,q[1]+1,q[0],d[0]))
    b=neer(T[2],WH[2])&~T[2]; g=[(abs(X-21),X,Y) for X in range(10,34) for Y in range(94,127) if b[Y-1:Y+1,X-1:X+2].all() and land[Y+1:Y+3,X-1:X+2].all() and (L[Y+1:Y+3,X-1:X+2]==1).all() and not bez[Y+1:Y+4,X-1:X+2].any()]
    S['grot']=min(g)[1:]; bez[S['grot'][1]-1:S['grot'][1]+3,S['grot'][0]-1:S['grot'][0]+2]=True
    res=np.zeros((H,W),bool)                                    # deurstroken en looproutes blijven vrij
    for n,x,y in uit: d=x+(geb(n).w+15)//32; res[y+1:y+3,d-1:d+2]=True
    for n,x,y in uit:
        if n=='kabel2': bez[y-5:y+1,x+7:x+12]=True             # tussen station en mast hangen de kabels laag
    bez[30:49,8:10]=True                                        # kolom van de kabelbaan boven: mast en kabels blijven vrij
    bez|=res; zet(MARKT,True); bez&=~res
    S['route']=lambda: S['w']
    S['goed']=[(zoekplek(44,8,6,2,3),-40,-72,((.2,OKER),(.47,OKER),(.8,OKER)))]      # alleen boven in de sneeuw; de lijn over de rivier is weg (Jordi, 30 dec: 'die onderste lijkt namelijk wat gek')
    for q in S['goed']: bez[q[0][1]-1:q[0][1]+1,q[0][0]:q[0][0]+2]=True; bez[q[0][1]-6:q[0][1]-4]=True      # onder de goederenkabel geen spullen
    huis=bez.copy()
    def punt(x,y,n):
        b=[(abs(x-X)+abs(y-Y),X,Y) for Y in range(max(0,y-12),min(H-1,y+13)) for X in ([x] if x in(0,59) else range(max(0,x-12),min(W-1,x+13))) for X in [min(X,W-2)] if land[Y:Y+2,X:X+2].all() and (L[Y:Y+2,X:X+2]==n).all() and not huis[Y:Y+2,X:X+2].any()]
        if not b: print('geen punt',x,y,n); return (x,y)
        return min(b)[1:]
    S['w']=[[(punt(*p) if p is not GROT else (S['grot'][0],S['grot'][1]+1)) for p in w] for w in VIA]
    lijf=np.zeros((H,W),bool)                                   # alleen de gebouwen zelf, niet de strook ervoor
    for n,x,y in uit: o=geb(n); w_=(o.w+15)//16; lijf[y-(o.h+7)//16+1:y+1,x:x+w_+(w_%2==0)]=True
    for f,x,y,d in k_: lijf[y-d[1]:y+1,x:x+d[0]]=True
    lijf[27:34,7:11]=True                                       # mast van de rode lijn: het pad gaat erlangs
    for q in S['goed']: lijf[q[0][1],q[0][0]:q[0][0]+2]=True
    vr=land&~lijf; wd=(L>=0)&~land; nul=np.zeros((H,W)); p=np.zeros((H,W),bool)
    def leg(a,b):
        q=zoek(L,vr,wd,a,b,WH,np.where(p,.1,.7),np.where(p,0,.5))
        if not q: print('  geen route',a,b,L[a[1],a[0]],L[b[1],b[0]]); return
        for x,y in q[0]: p[y:y+2,x:x+2]=True
    leg(S['w'][2][3],S['w'][3][0])
    for w in S['w']:
        for a,b in zip(w,w[1:]): leg(a,b)
    for n,x,y in uit:
        d=x+(geb(n).w+15)//32; c=min((abs(int(a)-d)+abs(int(b)-y-1),int(a),int(b)) for b,a in zip(*np.nonzero(p&(L==L[y+1,d]))) if vr[b:b+2,a:a+2].all())
        leg((d,y+1) if vr[y+1:y+3,d:d+2].all() else (d-1,y+1),c[1:])
    S['w'].append([S['w'][2][3],S['w'][3][0]]); S['res']=res|p; bez|=res|p; zet(SPUL,False)
    for x,y,l in LAMP:
        q=zoekplek(x,y,l,1,1,0)
        if q: bez[q[1],q[0]]=True; k_.append((lantaarn,*q,(1,1)))
    S['sl']=[]; vk=np.zeros((H,W),bool); rand_=S['res']|sh(S['res'],0,1)|sh(S['res'],0,-1)|sh(S['res'],1,0)|sh(S['res'],-1,0)
    for f,x,y,d in k_:                                          # ook wat boven de voet uitsteekt telt mee: half over iets heen hangen kost losse tegels
        o=f(); vk[y-(o.h+15)//16+1:y+1,x:x+d[0]]=True
    for n,x,y in uit: o=geb(n); vk[y-(o.h+15)//16+1:y+2,x:x+(o.w+15)//16]=True
    for _,y,a,b in S['klant']: vk[y:y+2,a:a+b]=True             # ruimte voor de klanten
    bez|=vk; vrijl=lambda x,y,w,h,l:land[y-h+1:y+2,x-1:x+w+1].all() and (L[y-h+1:y+2,x-1:x+w+1]==l).all()   # helemaal op eigen, vlakke grond
    for x,y,l,w in SLING2:                                      # palen op vrije cellen, het touw mag over een pad maar niet over spullen of gebouwen
        vol=bez&~S['res']; b=[(abs(X-x)+abs(Y-y)+3*int(rand_[Y-3:Y-1,X:X+w].sum()),X,Y) for X in range(max(2,x-12),min(W-w-2,x+13)) for Y in range(y-9,min(H-3,y+10)) if all(land[Y-1:Y+3,q].all() and (L[Y-1:Y+3,q]==l).all() and not bez[Y,q] for q in (X,X+w-1)) and (L[Y-3:Y+1,X:X+w]==l).all() and land[Y-3:Y+1,X:X+w].all() and not vol[Y-3:Y+1,X:X+w].any()]
        if not b: print('geen slinger',x,y,l); continue
        X,Y=min(b)[1:]; S['sl'].append((X,Y,w)); bez[Y-3:Y+1,X:X+w]=True
    for R,x,y,l,_ in VLAG:
        R=ROOD if l<5 or R is TURK else R                          # het midden heeft geen kleuren over
        b=[(abs(X-x)+abs(Y-y),X,Y) for X in range(max(1,x-12),min(W-3,x+13)) for Y in range(max(5,y-9),min(H-3,y+10)) if not(l==0 and Y>140) and vrijl(X,Y,2,4,l) and not bez[Y,X] and not bez[Y-4:Y+1,X:X+2].any() and not rand_[Y-4:Y-2,X:X+2].any()]
        if not b: print('geen vlag',x,y,l); continue
        X,Y=min(b)[1:]; bez[Y-4:Y+1,X:X+2]=True; k_.append(((lambda R=R:vlagmast(R)),X,Y,(1,1)))
    res=S['res']; vrijv=lambda a,b,w,h,l: 1<=a and a+w<W and b-h>=2 and b+1<H and land[b-h+1:b+1,a:a+w].all() and (L[b-h+1:b+1,a:a+w]==l).all() and not bez[b-h+1:b+1,a:a+w].any() and not res[b-h+1:b+1,a:a+w].any()
    lv=np.zeros((H,W),bool)
    for f_,a,b,d_ in k_: lv[b-d_[1]:b+1,a:a+d_[0]]=True
    S['bl']=[]; tuin_=[0]*8; was_=[0]*8
    for i,(n,x,y) in enumerate(uit):                            # rond elk huis: bloemen langs de gevel, en een tuintje of was ernaast
        w=(geb(n).w+15)//16; d=x+w//2; l=L[y,x]
        if l>5 or n in('kabel','kabel2','kabel3','paleis'): continue
        eerder=list(S['bl'])
        for X in range(x-1,x+w+1):
            if abs(X-d)>=2 and not any(((X-c)/(a_+1))**2+((y+1-e)/(b_+1))**2<1 for c,e,a_,b_ in S['plein']) and land[y+1,X] and L[y+1,X]==l and not res[y+1,X] and not lv[y+1,X] and not any(abs(X-a)<=2 and abs(y+1-b)==1 for a,b,_ in eerder): S['bl'].append((X,y+1,i%2)); bez[y+1,X]=True
        if n in('pc_missie','mart','cholet'): continue
        g=0 if l==5 else 1 if l>1 else 2
        opt=[('t',5,4),('w',5,2)] if tuin_[g]<=was_[g] else [('w',5,2),('t',5,4)]
        for s_,b_,h_ in opt:
            pl_=[(abs(dy)+(0 if a>x else 1)+3*(a in(x+w,x-b_)),a,y+dy) for a in (x+w,x+w+1,x-b_,x-b_-1) for dy in (0,1,2,-1,3,-2) if vrijv(a,y+dy+1,b_+1,h_+2,l)]
            if not pl_ or (tuin_ if s_=='t' else was_)[g]>=(3 if s_=='t' else 0 if g==1 else 2): continue      # de middelste kaart zit het dichtst op het tegelmaximum: daar geen was
            _,a,b=min(pl_); bez[b-h_:b+1,a:a+b_]=True; (tuin_ if s_=='t' else was_)[g]+=1
            k_.append(((bessentuin if s_=='t' else was),a,b,(b_,h_ if s_=='t' else 1))); break
    print('tuinen',tuin_[:3],'was',was_[:3],'bloemen',len(S['bl']))
    for n,x,y in uit:                                           # een vlag naast elk station
        if not n.startswith('kabel'): continue
        for X in ((x+8,) if n=='kabel' else (x-2,x+8)):
            if vrijv(X,y,2,2,L[y,x]): bez[y-4:y+1,X:X+2]=True; k_.append(((lambda:vlagmast(ROOD)),X,y,(1,1))); break
    plein_=lambda x,y: any(((x-c)/(a+2))**2+((y-d)/(b+2))**2<1 for c,d,a,b in S['plein'])
    langs=(sh(res,0,1)|sh(res,0,-1)|sh(res,1,0))&~res; st=[(a,b) for f,a,b,d in k_ if f is lantaarn]
    for y in range(4,H-4):                                      # lantaarns langs de paden, op vaste afstand
        for x in range(2,W-2):
            if langs[y,x] and not(7<=x<=10 and 28<y<78) and not(48<=x<=53 and 99<y<128) and not(L[y,x]==0 and y>141) and not any(m_.startswith('kabel') and a+6<x<a+14 and b-4<y<b+8 or m_=='kabel' and a-6<x<a and b-4<y<b+5 for m_,a,b in uit) and not plein_(x,y) and not any(abs(x-a)<=1 and 0<y-b<=4 for a,b,_ in S['bl']) and vrijv(x,y,1,3,L[y,x]) and all(abs(x-a)+abs(y-b)>=9 for a,b in st): st.append((x,y)); bez[y-2:y+1,x]=True; k_.append((lantaarn,x,y,(1,1)))
    sl=[]; b_=[x for f,*x in k_ if getattr(f,'__closure__',None) and f.__code__.co_names[:1]==('kraam9',)]
    rij=sorted((y,x,d[0]) for x,y,d in b_)                      # vlaggetjes: tussen twee kramen op dezelfde rij, en over de straat
    for (y,x,w),(y2,x2,w2) in zip(rij,rij[1:]):
        g=x2-x-w
        if y==y2 and 7<=g<=8 and not bez[y,x+w:x2].any(): sl.append((x+w,y,g))
    vast_vol=bez&~res
    for a,b in S['deel']:
        n_=0
        for y in range(a+6,b-4):
            for x in range(3,W-9):
                w=5
                if n_<(0 if 40<a<100 else 3) and L[y,x]<6 and (L[y-3:y+2,x:x+w]==L[y,x]).all() and land[y-3:y+2,x:x+w].all() and res[y-1:y+1,x+1:x+4].sum()>=4 and not res[y-1:y+2,x].any() and not res[y-1:y+2,x+w-1].any() and not vast_vol[y-3:y+1,x-1:x+w+1].any() and not lv[y-3:y+1,x:x+w].any() and all(abs(x-c)+abs(y-d)>=15 for c,d,_ in sl): sl.append((x,y,w)); n_+=1
    S['sl']+=sl; print('slingers',sl)
    for x,y,w in sl: bez[y,x]=bez[y,x+w-1]=True
    S['h']=uit; S['o']=k_; huis=np.zeros((H,W),bool)
    for n,x,y in uit: o=geb(n); w_=(o.w+15)//16; huis[y-(o.h+7)//16+1:y+1,x:x+w_+(w_%2==0)]=True
    for f,x,y,d in k_: huis[y-d[1]:y+1,x:x+d[0]]=True
    S['w']=[[(punt(*p) if p is not GROT else (S['grot'][0],S['grot'][1]+1)) for p in w] for w in VIA]; S['it']=[punt(*p) for p in ITEM]; S['L']=L
    return L,uit
def weg(k,x0,y0,x1,y1):
    """losse stenen, struiken en bomen in dit vlak weghalen, met hun botsing; geplaatste spullen blijven staan"""
    eigen={(x,y) for f,x,y,d in S['o']}; blijf=[]
    for q in k.ob:
        cx,cy=(q[1]+4)//P,(q[2]+q[3].h-1)//P
        if q[4]=='rond' and (cx,cy) not in eigen and q[3].h<=64 and q[1]<x1 and q[1]+q[3].w>x0 and q[2]<y1 and q[2]+q[3].h>y0: k.dicht[cy,cx:cx+max(1,q[3].w//P)]=False; k.bezet[cy,cx:cx+max(1,q[3].w//P)]=False
        else: blijf.append(q)
    k.ob=blijf
def na(k):
    eigen={(x,y) for f,x,y,d in S['o']}
    for q in list(k.ob):                                        # grote keien in het midden: daar zijn geen tegels voor
        cx,cy=(q[1]+4)//P,(q[2]+q[3].h-1)//P
        if q[4]=='rond' and q[3].w>=28 and 44<cy<112 and (cx,cy) not in eigen and S['L'][cy,cx]>=2: weg(k,q[1]+8,q[2]+8,q[1]+q[3].w-8,q[2]+q[3].h-4)
    for x,y,w in S['sl']: weg(k,x*P,(y-3)*P,(x+w)*P,(y+1)*P)
    for f,x,y,d in S['o']:
        o=f(); weg(k,x*P,(y+1)*P-o.h,x*P+o.w+8,(y+1)*P)
    k.ob[:]=[(q[0],q[1],q[2],q[3],'rond') if getattr(q[3],'merk','')=='parasol' else q for q in k.ob]      # ronde schaduw onder een rond terrasje
    k.ramps=list(k.ramps)+[KEI] if KEI not in k.ramps else k.ramps      # ook op het plein valt schaduw
    P_={n:[(x,y) for m,x,y in S['h'] if m==n] for n in('kabel','kabel2')}; wiel=lambda q:(q[0]*P+56,(q[1]+1)*P-104+22)
    vrij_=lambda X,Y: 0<X<57 and not k.dicht[Y,X:X+2].any() and S['zijc'][Y,X:X+2].all() and not k.p[Y,X:X+2].any()
    def lood(q0,q1,xs):                                         # twee masten recht boven elkaar: dezelfde kolom
        b=[(abs(X-q0[0])+abs(X-q1[0])+abs(Y0-q0[1])+abs(Y1-q1[1]),X,Y0,Y1) for X in xs for Y0 in range(q0[1]-4,q0[1]+5) for Y1 in range(q1[1]-5,q1[1]+5) if vrij_(X,Y0) and vrij_(X,Y1) and S['L'][Y0,X]==S['L'][q0[1],q0[0]] and S['L'][Y1,X]==S['L'][q1[1],q1[0]]]
        print('  masten',sorted(b)[:1]); _,X,a,c=min(b); return (X,a),(X,c)
    def m(x,y,vast=False):
        if not vast: x,y=min((abs(X-x)+abs(Y-y),X,Y) for X in range(max(1,x-6),min(57,x+7)) for Y in range(y-6,min(k.H-2,y+7)) if not k.dicht[Y,X:X+2].any() and S['zijc'][Y,X:X+2].all() and not k.p[Y,X:X+2].any())[1:]
        o=mast(); Y=(y+1)*P; weg(k,x*P-2,Y-o.h,x*P+34,Y+8); k.zetob(o,x,y,'rond',(2,1)); k.mastp=getattr(k,'mastp',set())|{(x*P+16,(y+1)*P-o.h+5)}; return (x*P+16,(y+1)*P-o.h+5)
    def tussen(a,b,kant,mik=.5):                                      # mast halverwege, opzij van de rechte lijn: de baan maakt daar een bocht en loopt niet over huizen of kramen
        G=[(q[1],q[2],q[1]+q[3].w,q[2]+q[3].h) for q in k.ob if q[3].w>=40 and q[3].h>=40 and not any(q[1]-16<x<q[1]+q[3].w+16 and q[2]-16<y<q[2]+q[3].h+16 for x,y in (a,b))]; b_=[]      # het station waar de lijn begint telt niet mee
        def vrij(p,q): return not any(x-14<X1 and x+13>X0 and Y0<y<Y1 for x,y,_ in doorhang(p,q)[::6] for X0,Y0,X1,Y1 in G)
        for X in range(1,57):
            for Y in range(a[1]//P+10,b[1]//P-2):
                c=(X*P+16,(Y+1)*P-96+5); u=c[0]-a[0]
                if not 48<=abs(u)<=112 or not S['zijc'][Y,X:X+2].all() or k.p[Y,X:X+2].any() or k.dicht[Y,X:X+2].any(): continue
                if abs(u)*2>min(c[1]-a[1],b[1]-c[1]) or not vrij(a,c) or not vrij(c,b): continue
                b_.append((abs(c[1]-a[1]-mik*(b[1]-a[1]))/16-abs(u)/12-(3 if u*kant>0 else 0),X,Y))
        print('  tussenmast',len(b_),sorted(b_)[:3]); return m(*min(b_)[1:],True)
    (ra,rb),(ba,bb)=P_['kabel'],P_['kabel2']; g=[(x,y) for m_,x,y in S['h'] if m_=='kabel3'][0]
    q=lood((ra[0]-3,ra[1]),(rb[0]-3,rb[1]),range(5,11)); m1=m(*q[0],True); m2=m(*q[1],True); kabel(k,[wiel(ra),m1,tussen(m1,m2,-1,.66),m2,wiel(rb)],((.2,ROOD),(.72,ROOD)))
    q=lood((ba[0]+7,ba[1]),(bb[0]+8,bb[1]),range(50,55)); m3=m(*q[0],True); m4=m(*q[1],True); kabel(k,[wiel(ba),m3,tussen(m3,m4,1),m4,wiel(bb)],((.27,BLW),))
    m5=m(min(55,g[0]+8),g[1]-1); kabel(k,[wiel(g),m5,(60*P,m5[1]+16)],((.62,OKER),))                     # gele lijn: sluiproute, verdwijnt de kaart uit
    for x,y,w in SLING+S['sl']: k.zetob(slinger(w*P),x,y,'palen'); k.dicht[y,x]=k.dicht[y,x+w-1]=True
    for (x,y),l,r,c in S['goed']: t=m(x,y); kabel(k,[(0,t[1]-16),t,(60*P,t[1]-(44 if y<60 else 24))],c,bak=True,zak=20)      # goederenlijnen: van kaartrand naar kaartrand, geen station
    x,y=S['grot']; o=grotmond(BIO['regenw']['K']); o.merk='fruit'; k.zetob(o,x-1,y,None,(3,2)); k.dicht[y,x]=False; k.mond=(x,y)
    for f,x,y,d in S['o']: k.dicht[y-d[1]+1:y+1,x:x+d[0]]=True   # niemand loopt door de spullen heen
def effen_grond(k):
    """onder en vlak naast objecten overal dezelfde grondcel (losse grassprieten daar weg): dan delen gelijke spullen hun metatiles"""
    H,W=k.H,k.W; a=k.g.a.reshape(H,P,W,P,4).transpose(0,2,1,3,4); b=k.b.a.reshape(H,P,W,P,4).transpose(0,2,1,3,4)[...,3].any((2,3))|k.bezet|k.kab.a.reshape(H,P,W,P,4).transpose(0,2,1,3,4)[...,3].any((2,3)); b|=sh(b,0,1)      # schaduw valt naar rechts
    from collections import Counter
    for n in ('caltura','bodem','sneeuw'):
        kl=[int(q[0])<<16|int(q[1])<<8|int(q[2]) for q in BIO[n]['G']]; v=np.isin((a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2],kl).all((2,3)); t=Counter(a[y,x].tobytes() for y,x in zip(*np.nonzero(v)))
        if not t: continue
        vaak={q for q,c in t.items() if c>=12}; basis=np.frombuffer(t.most_common(1)[0][0],np.uint8).reshape(P,P,4)
        for y,x in zip(*np.nonzero(v&b)):
            if a[y,x].tobytes() in vaak and not ((a[y,x,:3]==a[y,x,0,0]).all() and (a[y,x,0,0]!=basis[0,0]).any()): a[y,x]=basis      # de schaduwband onder een rotswand blijft doorlopen
    k.g.a[:]=a.transpose(0,2,1,3,4).reshape(H*P,W*P,4)
def bergrug(k):
    """de lage ruggen aan de zijkant liggen op de hoogte van de sneeuw, maar zijn van dezelfde aarde en rots als de stad"""
    a=k.g.a; v=(a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2]; m=(k.yy>=19*P)&(k.yy<60*P)&((k.xx<8*P)|(k.xx>=50*P)&(k.yy>=26*P))
    for A_,B_ in ((BIO['sneeuw']['G'],BIO['caltura']['G']),(BIO['sneeuw']['K'],BIO['caltura']['K'])):
        for q,w in zip(A_,B_): a[m&(v==(int(q[0])<<16|int(q[1])<<8|int(q[2]))),:3]=w[:3]
    for i,q in enumerate(k.ob):                                 # ook het gras en de keien die daar al staan
        x,y=min(k.pw-1,max(0,q[1]+4)),min(k.ph-1,q[2]+q[3].h-2)
        if not m[y,x] or q[4]=='gebouw' or q[3].h>32: continue      # alleen gras en keien, geen spullen of gebouwen
        o=C(q[3].w,q[3].h); o.a=q[3].a.copy(); o.__dict__.update({p:w for p,w in q[3].__dict__.items() if p not in('a','w','h')})
        for A_,B_ in ((BIO['sneeuw']['ro'],BIO['caltura']['ro']),(SGR,ICHU)):
            for c,w in zip(A_,B_): o.a[(q[3].a[...,:3]==np.array(c[:3])).all(2)&(q[3].a[...,3]>0),:3]=w[:3]
        k.ob[i]=(*q[:3],o,*q[4:])
def grens(k):
    """dicht zoals Emerald: rotsblokken op elke kaartrand (behalve waar een pad de kaart uit gaat) en op de terrassen waar je niet kunt komen"""
    H,W=k.H,k.W; L=S['L']; land=S['zijc']&(L>=0); uit=(L==5)&(np.arange(H)[:,None]>=48)|(L>=7)|(L==6)&(np.arange(H)[:,None]>=26)
    ber=k.p&~uit; vrij=~k.dicht&~uit
    while True:
        n=(ber|sh(ber,1,0)|sh(ber,-1,0)|sh(ber,0,1)|sh(ber,0,-1))&(vrij|ber)
        if (n==ber).all(): break
        ber=n
    rand_=np.zeros((H,W),bool); g=np.random.default_rng(6); golf=[np.interp(np.arange(H),np.arange(0,H+4,4),g.uniform(1.2,4.4,H//4+2)[:len(np.arange(0,H+4,4))]) for _ in (0,1)]; xx=np.arange(W)
    for (a,b),(c,d_) in zip(S['deel'],S['breed']):                # wisselend brede strook langs de rand van elke kaart
        for y in range(a,b): rand_[y]|=(xx>=c)&(xx<c+golf[0][y])|(xx<d_)&(xx>=d_-golf[1][y])
    pd=k.p.copy()
    for d in (1,2): pd|=sh(k.p,d,0)|sh(k.p,-d,0)
    dood=land&~ber&~k.nat[::P,::P] if k.nat.shape!=(H,W) else land&~ber&~k.nat; S['ber']=ber; zone=(dood|rand_&land)&~pd
    for q in [q for q in k.ob if q[4]=='rond' and q[3].h<=64]:      # struiken en losse stenen daar weg, dan passen de blokken
        cx,cy=(q[1]+4)//P,(q[2]+q[3].h-1)//P
        if 0<=cy<H and dood[cy,cx] and (cx,cy) not in {(x,y) for f,x,y,d in S['o']}: weg(k,q[1]+4,q[2]+q[3].h-8,q[1]+8,q[2]+q[3].h-2)
    vol=k.dicht|k.bezet|~land
    for q in k.ob: 
        if q[0]!=9999: vol[max(0,q[2]//P):(q[2]+q[3].h-1)//P+1,max(0,q[1]//P):(q[1]+q[3].w-1)//P+1]=True
    r=random.Random(8); n_=0; los=[]; gezet=np.zeros((H,W),bool)
    for y in range(1,H-1):
        for x in range(0,W-1):
            if not zone[y,x] or vol[y,x] or not rand_[y,x]: continue
            R=BIO['sneeuw' if L[y,x]>5 and y<26 and not(x<8 and y>18) else 'caltura' if L[y,x]>1 else 'bodem']['ro']
            rnd=rand_[y,x]
            def heel(w): z=(slice(y-w+1,y+2),slice(x,x+w+1)); return x+w<W and (land[z]&(L[z]==L[y,x])|gezet[z]).all() and not k.grascel[z].any() and not k.kab.a[y*P-P:y*P+2*P,x*P:(x+w)*P,3].any()   # blok én schaduw op vlakke grond, anders kost het losse tegels
            if R is not BIO['sneeuw']['ro'] and heel(2) and not vol[y-1:y+1,x:x+2].any() and zone[y-1:y+1,x:x+2].all() and r.random()<.9: o,w=kei(R,0,32,32),2
            elif heel(1): o,w=kei(R),1
            else: continue
            if w==1: los.append((x,y,R)); continue
            k.zetob(vast_(o),x,y,None,(w,1)); vol[y-(w-1):y+1,x:x+w]=True; gezet[y-(w-1):y+1,x:x+w]=True; k.dicht[y,x:x+w]=True; n_+=1
    for y in sorted({b for a,b,_ in los}):                      # losse keien per rij aaneen; om en om een halve cel verschoven, zodat het een rotspartij wordt en geen raster
        rij=sorted((a,id(R),R) for a,b,R in los if b==y); i=0
        while i<len(rij):
            j=i
            while j+1<len(rij) and rij[j+1][0]==rij[j][0]+1 and rij[j+1][1]==rij[i][1]: j+=1
            a,n,R=rij[i][0],j-i+1,rij[i][2]; i=j+1
            naast=lambda q: any(0<=y+j<H and 0<=q+i<W and gezet[y+j,q+i] for j,i in ((0,-1),(0,1)))
            if not(naast(a) or naast(a+n-1)) or gezet[min(H-1,y+1),a:a+n].any() or n>2: continue
            hv=0
            for q in range(n-1 if hv else n): k.zetob(vast_(kei(R)),a+q,y,None,(1,1),dx=8 if hv else 0); n_+=1
            vol[y,a:a+n]=True; k.dicht[y,a:a+n]=True
    aankleden(k,land,L,vol,pd,ber)
    print('  rotsblokken op de grens',n_); print('  onbereikbaar:',[(n,x,y) for n,x,y in S['h'] if not ber[y+1,x+(geb(n).w+15)//32]],[q for q in S['it'] if not ber[q[1]-1:q[1]+2,q[0]-1:q[0]+2].any()])
def aankleden(k,land,L,vol,pd,ber):
    """bloemen langs de gevels, struiken in groepjes tegen een rotswand, en per terras een paar aaneengesloten velden hoog gras, ver van huizen"""
    H,W=k.H,k.W; g=np.random.default_rng(4); r=random.Random(4)
    for x,y,q in S['bl']:
        if not k.dicht[y,x]: k.zetob(bloemen(OKER if q else ROOD),x,y,None); vol[y,x]=True
    bouw=np.zeros((H,W),bool)
    for n,x,y in S['h']: o=geb(n); bouw[max(0,y-(o.h+15)//16):y+3,max(0,x-1):x+(o.w+15)//16+2]=True
    for f,x,y,d in S['o']: o=f(); bouw[max(0,y-(o.h+15)//16):y+2,max(0,x-1):x+(o.w+15)//16+1]=True
    for x,y,w in S['sl']: bouw[y-4:y+2,x-1:x+w+1]=True
    rots=k.rots.reshape(H,P,W,P).any((1,3)); kb=(k.kab.a[...,3]>0).reshape(H,P,W,P).any((1,3)); vrij=land&~vol&~pd&~bouw&~rots&~kb&~k.dicht&~k.nat[::P,::P]&(L<6); nw=k.nat[::P,::P]; vrij&=~(nw|sh(nw,1,0)|sh(nw,-1,0)|sh(nw,2,0)|sh(nw,-2,0)|sh(nw,0,1)|sh(nw,0,-1)); gx_,gy_=S['grot']; vrij[gy_-1:gy_+4,gx_-4:gx_+5]=False
    for x,y in k.items: vrij[y-1:y+2,x-1:x+2]=False
    def heelblok(m):                                            # alleen stukken van minstens 3x2
        n=np.zeros_like(m)
        for y in range(H-1):
            for x in range(W-2):
                if m[y:y+2,x:x+3].all() and (L[y:y+2,x:x+3]==L[y,x]).all(): n[y:y+2,x:x+3]=True
        return n
    gras=np.zeros((H,W),bool); yy,xx=np.mgrid[:H,:W]
    for (a,b),n_ in zip(S['deel'],(3,3,4)):
        kand=[]
        for y in [y for y in range(a+4,b-3) if a>50 or not 104<y<113]:
            for x in range(4,W-4):
                if vrij[y,x]: m=vrij&(L==L[y,x])&(((xx-x)/4.2)**2+((yy-y)/2.6)**2<1); kand.append((m.sum()+r.random(),x,y))
        gek=[]
        for q,x,y in sorted(kand,reverse=True):
            if len(gek)>=n_ or q<14: break
            if any(abs(x-c)+abs(y-d)<14 for c,d in gek): continue
            gek.append((x,y)); gras|=vrij&(L==L[y,x])&(((xx-x)/4.2)**2+((yy-y)/2.6)**2<1)
        print('  grasvelden',gek)
    gras=heelblok(gras); k.grascel|=gras
    for y,x in zip(*np.nonzero(gras)): k.zetob(hooggras(L[y,x]<2),x,y,None); vol[y,x]=True
    voet_=vrij&~gras&(sh(k.wand,1,0)|sh(rots,1,0)); st=[]
    open_=vrij&~gras&sh(vrij&~gras,1,0)&sh(vrij&~gras,-1,0)&sh(vrij&~gras,0,1)&sh(vrij&~gras,0,-1)&(L>=2); wv=open_&(sh(k.wand,2,0)|sh(k.wand,3,0)|sh(rots,2,0)|sh(k.wand,-2,0)|sh(k.wand,-3,0))      # cactus op open grond bij een wand, nergens overheen
    pts=[(int(x),int(y)) for y,x in zip(*np.nonzero(voet_&(L<2)|wv))]; r.shuffle(pts)
    for x,y in pts:                                             # groepjes van drie aan de voet van een wand
        if L[y,x]>=2: c=[(x,y)]+([(x+2,y+1)] if r.random()<.4 else [])      # op de hoogte een cactus of twee, beneden struiken
        else: c=[(x+q,y) for q in range(r.choice((2,3)))]
        if any(k.grascel[max(0,b-1):b+2,max(0,a-1):a+2].any() for a,b in c): continue
        if L[y,x]>=2: c=[q for q in c if 2<=q[0]<W-3 and open_[q[1],q[0]]]
        if not c or any(abs(x-a)+abs(y-b)<(9 if L[y,x]>=2 else 7) for a,b in st) or not all(0<=a<W and b<H and vrij[b,a] and not gras[b,a] and not vol[b,a] for a,b in c): continue
        st.append((x,y))
        for a,b in c: k.zetob(vast_(sielo.bush(1)) if L[b,a]<2 else cactus(len(st)%3),a,b,None if L[b,a]<2 else 'rond',(1,1)); k.dicht[b,a]=True; vol[b,a]=True
    print('  struikgroepjes',len(st))
def ruim(k):
    """hoog gras, struiken en losse stenen achter een groter voorwerp weg: niets steekt er half achter uit"""
    vol=np.zeros((k.H*2+1,k.W*2+1),bool); klein=lambda q: q[4] in(None,'rond') and q[3].w<=32 and q[3].h<=32 and ((q[1]+4)//P,(q[2]+q[3].h-1)//P) not in eigen; eigen={(x,y) for f,x,y,d in S['o']}|set(k.items)
    vak=lambda q:[(j,i) for j in range(q[2]//8,(q[2]+q[3].h+7)//8) for i in range(q[1]//8,(q[1]+q[3].w+7)//8) if 0<=j<k.H*2 and 0<=i<k.W*2 and q[3].a[max(0,j*8-q[2]):max(0,j*8-q[2]+8),max(0,i*8-q[1]):max(0,i*8-q[1]+8),3].any()]
    vol[:-1,:-1]|=(k.kab.a[...,3]>0).reshape(k.H*2,8,k.W*2,8).any((1,3))      # ook niets kleins vlak onder een kabel
    for q in k.ob:
        if not klein(q):
            for z in vak(q): vol[z]=True
    blijf=[]; n=0
    for q in k.ob:
        cx,cy=(q[1]+4)//P,min(k.H-1,(q[2]+q[3].h-1)//P)
        if klein(q) and any(vol[z] for z in vak(q)): n+=1; k.grascel[cy,cx]=False; k.dicht[cy,cx:cx+q[3].w//P]&=k.wand[cy,cx:cx+q[3].w//P]
        else: blijf.append(q)
    k.ob=blijf; print('  opgeruimd achter voorwerpen',n)
def na_(k): bergrug(k); na(k); grens(k); ruim(k); effen_grond(k)
S['na']=na_
SCH=[('rand','markt',26,33),('rand','sneeuw',42,14),('midden','rand_in_zicht',0,0),('midden','plein',0,0),('midden','grot_in_zicht',0,0),('midden','sluiproute',47,76),('bodem','stenenmarkt',31,143)]
VOLK=['woman_1','man_3','girl_1','old_man','boy_1','fat_man','woman_2','gaucho','little_girl','woman_4','man_1','twin','expert_f','boy_2','girl_3','man_5','little_boy','woman_5']
def bevolking():
    """klanten en verkopers bij elke kraam, wandelaars op de paden (in de game zijn dit losse figuren)"""
    r=random.Random(3); u=[]; dicht=S['k'].dicht; vol=set()
    def bij(n,x,y,ri):
        if 0<=x<60 and 0<=y<dicht.shape[0] and not dicht[y,x] and (x,y) not in vol and not (S['k'].over[y,x] and (S['k'].b.a[y*P:y*P+P,x*P:x*P+P,3]>0).mean()>.15): u.append((n,x,y,ri)); vol.add((x,y))
    for i,(x,y,a,w) in enumerate(S['klant']):
        for q in r.sample(range(a,a+w),2 if i%3 else 1): bij(VOLK[len(u)%len(VOLK)],q,y,1)
    p=[(int(x),int(y)) for y,x in zip(*np.nonzero(S['k'].p))]; r.shuffle(p)
    for x,y in p:
        if len(u)>62: break
        if all(abs(x-a)+abs(y-b)>4 for a,b in vol): bij(VOLK[len(u)%len(VOLK)],x,y,r.choice((0,0,1,2)))
    return u
def poppen(im,y0,wie,x0=0,boven=None):
    """boven = pixels die in de game over de speler heen liggen (daken, zeilen, vlaggen)"""
    kaal=im.copy()
    for n,x,y,ri in sorted(wie,key=lambda q:q[2]):
        q=Image.open(REPO+(f'graphics/object_events/pics/misc/{n}.png' if n=='ball_poke' else f'graphics/object_events/pics/people/{n}.png')); a=np.array(q); pal=np.array(q.getpalette()[:48]).reshape(-1,3); h=a.shape[0]; b=16; f=a[:h,ri*b:ri*b+b]
        im.paste(Image.fromarray(pal[f].astype('uint8')),((x-x0)*P,(y-y0)*P+P-h),Image.fromarray(((f>0)*255).astype('uint8')))
    if boven is not None: im.paste(kaal,(0,0),Image.fromarray((np.asarray(boven)>0).astype('uint8')*255))
    return im
if __name__=='__main__':
    U=sys.argv[1]; os.makedirs(U,exist_ok=True); L,h=plan(); _i=veld.Kaart.__init__
    def init(s,*a,**k): _i(s,*a,**k); s.zijwand=s.vastrots=True; s.voet=8; s.kab=C(s.pw,s.ph); s.kabien=[]; s.rots=np.zeros((s.ph,s.pw),bool)
    veld.Kaart.__init__=init; S['vastrots']=True; k=gebied(S,'lacaltura'); S['k']=k; k.leg(); MENS=bevolking()+[('ball_poke',x,y,0) for x,y in k.items]; print('  items',k.items)
    if 'alles' in sys.argv:                                     # één keer tekenen, dan alle kaarten tegelijk omzetten
        kind=[]; sys.argv=[sys.argv[0],U]
        for nm in ('geheel','rand','midden','bodem'):
            q=os.fork()
            if not q: sys.argv=sys.argv[:2]+(['rom',nm] if nm!='geheel' else []); break
            kind.append(q)
        else: [os.waitpid(q,0) for q in kind]; sys.exit()
    if 'rom' not in sys.argv: np.savez(f'{U}/lagen.npz',b=k.b.a,g=k.g.a,p=k.p,w=k.wand,z=k.bezet); poppen(klaar(k,f'{U}/geheel.png'),0,MENS,0,(k.b.a[...,3]>0)&np.repeat(np.repeat(k.over,P,0),P,1)).save(f'{U}/geheel.png'); print(h)
    else:
        for nm,(a,b),(c,d_) in zip(('rand','midden','bodem'),S['deel'],S['breed']):
            if len(sys.argv)>3 and nm not in sys.argv[3:]: continue
            q=gba.compileer(k.g.a[a*P:b*P,c*P:d_*P],k.b.a[a*P:b*P,c*P:d_*P],f'{U}/{nm}_rom',nm,k.over[a:b,c:d_],lambda *a:None); v,bo=gba.render(f'{U}/{nm}_rom')
            o=k.g.a[a*P:b*P,c*P:d_*P].copy(); B=k.b.a[a*P:b*P,c*P:d_*P]; m=B[...,3]>0; o[m]=B[m]; e=np.abs(v.astype(int)-(o[...,:3]&0xF8)).sum(2); Image.fromarray(v).save(f'{U}/kaal_{nm}.png'); poppen(Image.fromarray(v),a,[q for q in MENS if a<=q[2]<b],c,bo).save(f'{U}/{nm}.png')
            vl=(e>60).reshape(e.shape[0]//8,8,-1,8).sum((1,3)); plek=np.argwhere(vl>=4); vk=np.dstack([v//2+60,v//2+60,v//2+60]) if v.ndim==2 else v//2+100      # vlekken: tegels waar je 4 of meer pixels anders ziet dan getekend
            for Y_,X_ in plek: vk[Y_*8:Y_*8+8,X_*8:X_*8+8]=v[Y_*8:Y_*8+8,X_*8:X_*8+8]; vk[Y_*8,X_*8:X_*8+8]=vk[Y_*8+7,X_*8:X_*8+8]=(255,0,0)
            Image.fromarray(vk.astype(np.uint8)).save(f'{U}/vlek_{nm}.png'); print(nm,'VLEKKEN',len(plek),'ergste',sorted(((int(vl[y_,x_]),int(x_),int(y_)) for y_,x_ in plek),reverse=True)[:6])
            for d,t,x,y in SCH:                                 # schermbeelden vanaf een cel waar de speler kan staan
                if t=='rand_in_zicht': x,y=LOK[0]+1,LOK[1]+4
                if t=='grot_in_zicht': x,y=S['grot'][0]+3,max(Y for Y in range(100,112) if S['L'][Y,S['grot'][0]+3]==2 and not k.dicht[Y,S['grot'][0]+3])
                if t=='plein': x,y=min((abs(X-24)+abs(Y-103),X,Y) for X in range(18,32) for Y in range(94,105) if not k.dicht[Y,X])[1:]
                if d==nm: print('  scherm',t,'speler staat vrij:',not k.dicht[y,x]); poppen(Image.fromarray(v),a,[('brendan/walking',x,y,0),('girl_2',LOK[0]-1,LOK[1],0)]+[q for q in MENS if q[1:3]!=(x,y)],c,bo).crop(((x-c)*P-112,(y-a)*P-80,(x-c)*P+128,(y-a)*P+80)).resize((720,480),0).save(f'{U}/scherm_{t}.png')
            print(nm,'tegels',q['tegels_getekend'],'metatiles',q['metatiles'],'paletten',q['paletten'],f"anders {(e>40).mean()*100:.2f}%",f"samengevoegd {q['samengevoegd']}",'PAST' if q['past'] and q['metatiles']<=1010 else 'PAST NIET',flush=True)
