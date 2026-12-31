"""Ronde 7: proefplekken in de nieuwe opzet (landschap.py). python3 proef7.py <uitmap> [naam ...]  (snelle schets)"""
from landschap import *
import gba
import landschap
# ---- kleuren: echte bloeiende bomen en gekleurde grond
RZB=hx('ffe0f0','f8a0c8','e06098','983868','481838'); PAB=hx('e8d8ff','b898f0','8860c8','583890','281848'); GDB=hx('fff8a0','f8d838','d89820','905818','483010'); RDB=hx('ffc8a0','f07050','c03838','782038','380c28')
MOS=hx('d8f0a0','a0d070','60a050','387048','1c3c38'); MOSP=hx('f0e0c8','d8bca0','b09080','786068','483848')
PRA=hx('e0f0b8','b8d888','88b068','587c58','304840'); PRP=hx('f8e8e0','e8ccc8','c8a0a8','906878','583c50')
RTS=hx('e0d8f0','b0a8d0','8078a8','504878','281c48'); ROTG=hx('c8c8d8','a8a8c0','8080a0','585878','303050'); ROTP=hx('e8e0f0','d0c8e0','a8a0c0','746c90','443c60')
MAAN=hx('d0c8f0','a098d0','7068a8','443c78','1c1440'); MAANP=hx('e8f0ff','b8c8f8','8090d8','5058a0','281c60'); NEON=hx('e0ffff','80f0f8','30b0e8','2860b8','181c60')
BED=hx('b8f0e8','78c8d0','50a0b8','307090','1c3860'); BEDP=hx('f0f8d8','c8e0c0','90b8b0','588898','284870'); KOR=hx('ffd0c8','f87888','c83870','781c60','300c38'); KOR2=hx('fff0a8','f8b048','d87030','883838','381830'); KELP=hx('c8f088','78c860','389060','1c5858','0c2840')
BAAI=hx('f0f0c8','d0dca0','a0b878','6c8460','3c5048')
ZST=hx('f0e8ff','c8b8e8','9080c0','584888','201040'); GLW=hx('f8ffd0','b8ff90','50e8a0','2090a0','103060')
T2=lambda *R:(lambda:[tree(1+i,None,R=q) for i,q in enumerate(R)])
BIO.update(
 lapacho=b_(PRA,PRP,KLEI,WV,T2(RZB,RZB,GDB,RZB),BLAD,0,lambda:[bush(1),bush(2,MAG),bush(3,GEEL),bloesem(RZB)],KLEI,.9,n=(8,5)),
 jacaranda=b_(MOS,MOSP,hx('e8c8e0','b890b8','886090','583c68','301c40'),MEERW,T2(PAB,PAB,RZB),MOS,0,lambda:[bloesem(PAB),bush(4,WIT),jungle.varen(),bloesem(PAB)],RTS,1.1,n=(8,3)),
 ceibo=b_(GROEN,GPAD,KLEI,JW_,T2(RDB,BLAD,BLAD),BLAD,0,lambda:[bush(1),bush(2,MAG),jungle.varen(),bloesem(RDB)],KLEI,1.1,n=(8,3)),
 regenw=b_(hx('d0f0a0','90d068','58a850','2c7048','143c34'),MOSP,hx('d8a890','a87068','785058','503848','281c30'),hx('ffffff','c8f8f0','70d8e0','38a0c8','206898'),T2(BLAD,JB,RDB,PAB),BLAD,0,lambda:[jungle.varen(),bush(2,MAG),bush(1),jungle.paddo(),bloesem(RDB)],hx('d8a890','a87068','785058','503848','281c30'),1.3,n=(8,3)),
 zwam=b_(hx('8870c8','6048a8','443488','2c2060','140c30'),hx('a8f0d0','70c8b8','4898a0','305c80','201848'),hx('a088d8','7058b0','4c3c88','302460','140c30'),GLW,lambda:[zwam(KOR,48,56),zwam(NEON,48,56),zwam(PAB,32,40)],NEON,0,lambda:[zwam(KOR,16,16),zwam(NEON,16,16),kei(hx('a088d8','7058b0','4c3c88','302460','140c30')),kristal(GLW,16)],hx('a088d8','7058b0','4c3c88','302460','140c30'),1.0,n=(6,7)),
 rotsig=b_(ROTG,ROTP,RTS,MEERW,lambda:[kei(RTS,0,32,32),kei(RTS,1,32,32)],SGR,2,lambda:[kei(RTS),kei(RTS,1)],RTS,.3,n=(5,6)),
 ruimte=b_(MAAN,MAANP,hx('c0b8f0','8078c0','584c98','342868','140c30'),NEON,lambda:[kristal(NEON),kristal(KOR)],None,0,lambda:[kei(MAAN),kei(MAAN,1),kratertje(),kristal(NEON,16),kratertje()],MAAN,.45,n=(4,7),pad='keien'),
 diepzee=b_(BED,BEDP,hx('90d0d0','508cb0','305c90','203c70','101c40'),DIEPZ,lambda:[koraal(KOR),koraal(KOR2),koraal(PAB)],KELP,0,lambda:[koraal(KOR,16),koraal(KOR2,16),kelp(),kei(BED),kelp(),schelp()],BED,1.0,n=(7,5)),
 baai=b_(BAAI,PRP,KLEI,WV,T2(RZB,BLAD),BLAD,0,lambda:[bush(1),bush(2,MAG),bush(3,GEEL)],KLEI,.4,n=(5,4),pad='keienvol'))
BIO['stad'].update(gr=None); BIO['gletsjer'].update(bm=lambda:[ijspegel(1),kristal(IJS),kristal(hx('f8e8ff','d8b8f8','a080e0','6050b0','302868'))],gr=None)
BIO['wolk'].update(bm=lambda:[pluis(0),pluis(1)],st=lambda:[pluis(2,16)],gr=None,dicht=.25,ro=WOLKR,W=NEON)
def bloesem(R):
    """gevallen bloesem"""
    c=C(16,16)
    for x,y,i in ((3,4,1),(9,2,0),(12,8,1),(5,10,0),(10,13,2),(2,13,1),(7,7,2)): c.r(x,y,x+1,y,R[i]); c.p(x,y+1,R[2])
    return c
def pluis(s=0,g=32):
    """wolkenpluim om omheen te lopen"""
    c=C(g,g); f=g/32
    for X,Y,q in (((8,21,7),(18,15,10),(25,22,6)),((10,17,9),(21,21,8),(15,24,6)),((10,18,9),(20,20,9),(15,14,8)))[s]:
        for j in range(-q,q+1):
            for i in range(-q,q+1):
                if i*i+j*j<=q*q: c.p(int((X+i)*f),int((Y+j)*f),WOLKR[0 if i+j<0 else 1 if j<q*.4 else 2])
    c.outline(WOLKR[4]); return c
def kristal(R,g=32):
    c=C(g,g*3//2 if g>16 else g); H=c.h
    for x,h,b in ((.32,.62,.13),(.55,.95,.16),(.78,.5,.11)):
        X,B,T_=x*g,b*g,H-2-h*(H-4)
        for y in range(int(T_),H-2):
            k=min(B,(y-T_)*.6)
            for i in range(int(-k),int(k)+1): c.p(int(X+i),y,R[0 if i<-k*.3 else 1 if i<k*.35 else 2 if y%7 else 1])
    c.outline(R[4]); return c
def kratertje():
    c=C(16,16)
    for y in range(-5,6):
        for x in range(-7,8):
            d=(x/7)**2+(y/5)**2
            if d<=1: c.p(8+x,9+y,MAAN[0] if d>.7 and y>0 else MAAN[2] if d>.7 else MAAN[3] if y<1 else MAAN[2])
    return c
def koraal(R,g=32):
    c=C(g,g); m=g/2; r=random.Random(g+R[1][0])
    def tak(x,y,a,l,d):
        for i in range(int(l)):
            x+=math.cos(a); y+=math.sin(a); b=max(1,d)
            for q in range(-b,b+1): c.p(int(x+q),int(y),R[0 if q<0 else 1 if q<b else 2])
        if d>0 and l>3: tak(x,y,a-.55,l*.7,d-1); tak(x,y,a+.5,l*.7,d-1)
        else: c.p(int(x),int(y)-1,R[0])
    for a in (-2.2,-1.57,-.95): tak(m,g-3,a,g*.3,2 if g>16 else 1)
    c.outline(R[4]); return c
def kelp():
    c=C(16,16)
    for x0,h in ((4,13),(8,15),(12,11)):
        for j in range(h): x=x0+[0,1,1,0,-1,-1][j%6]; c.p(x,15-j,KELP[2]); c.p(x+1,15-j,KELP[1 if j%3 else 0]); c.p(x+2,15-j,KELP[3])
    return c
def schelp():
    c=C(16,16)
    for y in range(-4,5):
        for x in range(-5,6):
            if (x/5)**2+(y/4)**2<=1: c.p(8+x,10+y,KALK[0 if (x+9)%3 else 2] if y<2 else ROZE[1])
    c.outline(KALK[4]); return c
def planeet(R,g=96,ring=None):
    c=C(g+(40 if ring else 0),g); X,Y=c.w/2,g/2; q=g/2-3
    for y in range(g):
        for x in range(c.w):
            dx,dy=(x-X)/q,(y-Y)/q; d=dx*dx+dy*dy
            if d<=1: l=dx*.6+dy*.7+.16*math.sin(dy*13+math.sin(dx*5)*1.4); c.p(x,y,R[0 if l<-.55 else 1 if l<-.05 else 2 if l<.5 else 3])
            if ring:
                a=(dx*.95+dy*.3)/1.4; b=(-dx*.3+dy*.95)/.3; e=a*a+b*b
                if .62<e<=1 and (d>1 or b>0): c.p(x,y,ring[0 if e<.75 else 2 if e<.82 else 1])
    return c
def module(W=96,R=IJZER,L=NEON):
    """stuk ruimtestation"""
    c=C(W,88); romp(c,6,34,W-12,44,KALK)
    for x in range(4,W-4):
        for y in range(8,40): u=(y-8)/32; c.p(x,y,R[0 if u<.25 else 1 if u<.55 else 2 if u<.85 else 3] if (x-4)%24 not in(0,1) else R[3])
    for x in range(12,W-20,20):
        if abs(x+5-W/2)>14: c.r(x,48,x+11,59,R[4]); c.r(x+1,49,x+10,58,L[2]); c.r(x+1,49,x+6,53,L[0])
    c.r(4,42,W-5,44,L[1]); c.r(W//2-10,52,W//2+9,79,R[4]); c.r(W//2-8,54,W//2+7,79,L[3]); c.r(W//2-1,54,W//2,79,L[1]); c.outline(R[4]); return c
def koepel(W=96,L=NEON):
    """glazen koepel van een ruimtestation met tuin erin"""
    H=W*3//4; c=C(W,H); cx=W/2; R=W/2-5; yb=H-18
    for y in range(4,yb):
        for x in range(W):
            d=math.hypot(x-cx+.5,(y-yb)*1.18)
            if d<=R: u=(x-cx+(yb-y)*.6)/R; c.p(x,y,L[4] if d>R-1.5 else L[0] if d>R-4 and x<cx else BLAD[1 if (x//5+y//4)%3 else 2] if y>yb-12+4*math.sin(x*.4) else L[1] if u<-.1 and (x+y)%9<3 else L[2] if u<.5 else L[3])
    for q in (-.5,0,.5):
        for y in range(6,yb): x=int(cx+q*R*2*math.sqrt(max(0,1-((yb-y)*1.18/R)**2))*.98); c.p(x,y,IJZER[1]); c.p(x+1,y,IJZER[3])
    c.r(3,yb,W-4,H-4,IJZER[4]); c.r(4,yb+1,W-5,H-5,IJZER[1]); c.r(4,yb+1,W-5,yb+2,IJZER[0]); c.r(4,yb+8,W-5,yb+9,L[1]); c.r(W//2-10,yb-8,W//2+9,H-4,IJZER[4]); c.r(W//2-8,yb-6,W//2+7,H-4,L[3]); c.r(W//2-1,yb-6,W//2,H-4,L[1]); c.r(W//2,0,W//2+1,6,ROOD[1]); c.outline(IJZER[4]); return c
def paneel():
    """zonnepaneel"""
    c=C(64,48); c.r(30,28,33,46,IJZER[4]); c.r(31,28,32,45,IJZER[1])
    for x0 in (2,34):
        c.r(x0,4,x0+27,30,IJZER[4])
        for i in range(3):
            for j in range(3): c.r(x0+1+i*9,5+j*9,x0+8+i*9,11+j*9,NEON[3]); c.r(x0+1+i*9,5+j*9,x0+4+i*9,7+j*9,NEON[2])
    return c
def regenboog(W=160,H=72,K=None):
    c=C(W,H); K=K or [ROOD[1],OKER[1],GEEL,BLAD[1],GLAS[1],PAB[1]]
    for y in range(H):
        for x in range(W):
            d=math.hypot((x-W/2)/(W/2-1),(y-H)/(H-1)); i=int((1-d)*28)
            if 0<=i<6 and d<=1: c.p(x,y,K[i])
    return c
def wrak():
    """scheepswrak, half in het zand"""
    c=C(128,80)
    for y in range(24,74):
        k=int(58-((y-40)/36)**2*22) if y>=40 else 58-(40-y)//3
        for x in range(-k,k+1):
            if (x+60)%23<3 and y<50 or (x*3+y*5)%71<4: continue
            c.p(64+x,y,HOUT[(1 if y%7<4 else 2) if y>34 else 1 if x%9 else 3])
    c.r(58,2,63,40,HOUT[4]); c.r(59,3,62,40,HOUT[2]); c.r(36,10,84,13,HOUT[4]); c.r(37,11,83,12,HOUT[1]); c.r(82,34,94,48,ZWART); c.outline(HOUT[4]); return c
def container(R=ROOD):
    c=C(64,40)
    for y in range(4,37):
        for x in range(1,63): c.p(x,y,R[(0 if x%6<2 else 1) if y<16 else (1 if x%6<3 else 2)] if y not in(16,) else R[3])
    c.outline(R[4]); return c
def kraan():
    """havenkraan"""
    c=C(96,128); I=OKER
    for x in (20,60): c.r(x-1,30,x+6,124,I[4]); c.r(x,30,x+2,123,I[0]); c.r(x+3,30,x+5,123,I[2])
    for y in (52,86): c.r(20,y,66,y+5,I[4]); c.r(20,y+1,66,y+3,I[1])
    c.r(2,20,94,30,I[4]); c.r(3,21,93,24,I[0]); c.r(3,25,93,29,I[2]); [c.r(x,22,x+1,28,I[3]) for x in range(6,92,8)]
    c.r(34,6,58,22,I[4]); c.r(35,7,57,21,I[1]); c.r(38,10,50,17,GLAS[1]); c.r(84,30,85,70,HOUT[4]); c.r(80,70,89,76,IJZER[2]); c.outline(I[4]); return c
def zwam(R,g=96,h=112):
    """reuzenzwam met lichtgevende stippen"""
    c=C(g,h); cx=g/2; hy=h*.42
    for y in range(int(hy)-4,h-2):
        b=g*.09+(y-hy)**2/h*.09
        for x in range(int(cx-b),int(cx+b)+1): c.p(x,y,ZST[0 if x<cx-b*.4 else 1 if x<cx+b*.3 else 2])
    for y in range(3,int(hy)+7):
        for x in range(g):
            u=(x-cx+.5)/(g/2-3); v=(y-hy)/(hy-4) if y<hy else (y-hy)/7
            if u*u+v*v<=1: q=u*.5+v*.6 if y<hy else 2; c.p(x,y,ZST[2 if x%5 else 3] if y>hy+1 else R[0 if q<-.62 else 1 if q<-.1 else 2 if q<.4 else 3])
    for i,(u,v,z) in enumerate(((-.5,-.4,.07),(-.1,-.7,.06),(.25,-.35,.09),(.62,-.2,.05),(-.15,-.15,.05),(-.75,-.1,.04))):
        X,Y,q=cx+u*g/2,hy+v*hy,z*g
        for y in range(int(-q),int(q)+1):
            for x in range(int(-q),int(q)+1): x*x+y*y*1.5<=q*q and c.p(int(X+x),int(Y+y),GLW[0 if x+y<0 else 1])
    c.outline(R[4]); return c
def vuurtoren():
    c=C(48,128)
    for y in range(26,122):
        b=11+(y-26)*.08
        for x in range(int(24-b),int(24+b)+1): K=ROOD if (y//16)%2 else KALK; c.p(x,y,K[0 if x<24-b*.5 else 1 if x<24+b*.3 else 2])
    c.r(8,22,39,26,IJZER[4]); c.r(9,23,38,24,IJZER[1]); c.r(15,8,32,21,HOUT[4]); c.r(16,9,31,21,GEEL); c.r(17,10,22,19,WIT); c.r(12,4,35,8,ROOD[3]); c.r(15,1,32,4,ROOD[1]); c.r(19,104,28,121,HOUT[4]); c.r(20,106,27,121,HOUT[1]); c.outline(IJZER[4]); return c
def vrachtschip():
    c=C(176,80)
    for y in range(40,76):
        for x in range(4+(y-40)//2,172-(y-40)): c.p(x,y,TURK[0] if y<43 else TURK[1] if y<58 else ROOD[1] if y<62 else ROOD[2])
    for i,R in enumerate((ROOD,OKER,TURK,ROOD,OKER)):
        X=48+i*21; Y=24 if i%2 else 12
        for y in range(Y,41): 
            for x in range(X,X+19): c.p(x,y,R[(0 if x%5<2 else 1) if y%14>2 else 3])
    c.r(12,8,40,40,KALK[1]); c.r(12,8,18,40,KALK[0]); [c.r(x,14,x+5,19,GLAS[2]) for x in (16,24,32)]; [c.r(x,26,x+5,31,GLAS[2]) for x in (16,24,32)]; c.r(20,1,28,8,ROOD[1]); c.outline(ZWART); return c
def rotsboog(R=BROTS):
    """natuurlijke rotspoort in zee"""
    c=C(112,88)
    for y in range(4,84):
        for x in range(3,109):
            u=(x-56)/52; v=(y-84)/78; a=u*u+v*v*(1+.1*math.sin(x*.5)); b=((x-58)/27)**2+((y-84)/50)**2
            if a<=1 and b>1: q=(x*.7+y+6*math.sin(x*.3)+5*math.sin(y*.35))%26; c.p(x,y,BLAD[1 if (x+y)%5 else 0] if a>.87 and v<-.55 else R[0 if q<3 else 1 if u<-.2 else 2 if b>1.25 or x>70 else 3])
    c.outline(R[4]); return c
def draaikolk():
    c=C(48,40)
    for y in range(40):
        for x in range(48):
            dx,dy=(x-24)/23,(y-20)/19; d=math.hypot(dx,dy)
            if d<=1: t=(math.atan2(dy,dx)/6.283*3+d*3.2)%1; c.p(x,y,WV[4] if d<.2 else WIT if t<.16 else WV[0] if t<.32 else WV[2] if d>.6 else WV[3])
    return c
def blokkade(k=0):
    """wat pas later weg kan: doorns, ijswand, energieveld"""
    c=C(32,32)
    if k==0:
        for i in range(7): x=3+i*4; c.r(x,6+(i%3)*4,x+2,29,PAB[3]); c.p(x-1,12+i*2,PAB[1]); c.p(x+3,9+i*2,PAB[1]); c.r(x,6+(i%3)*4,x,29,PAB[2])
        for y in (12,20,26): c.r(1,y,30,y+1,PAB[3]); [c.p(x,y-1,KOR[1]) for x in range(3,30,6)]
        c.outline(PAB[4])
    if k==1: return kei(IJS,0,32,32)
    if k==2:
        for y in range(4,30):
            for x in range(3,29): (x+y)%3==0 and c.p(x,y,NEON[1]); (x+y)%6==0 and c.p(x,y,NEON[0])
        c.r(1,2,4,31,IJZER[2]); c.r(27,2,30,31,IJZER[2]); c.outline(IJZER[4])
    return c
def val_mist(k,x0,x1,y,f=1):
    """opspattende nevel onder een grote val"""
    B=[(X+4,(15,9,19,12,16,8,13,18)[i%8]*f*1.15,y*P+(i*5%9)) for i,X in enumerate(range(x0*P,x1*P,8))]; vol=np.zeros((k.ph,k.pw),bool)
    for X,R,Y in B: vol|=(k.xx-X)**2+((k.yy-Y)*1.2)**2<=R*R
    k.zet(sh(vol,3,0)&~vol,MIST[2])
    for X,R,Y in sorted(B,key=lambda b:b[2]):                   # elke bol zijn eigen licht en schaduw, geen effen worst
        d=(k.xx-X)**2+((k.yy-Y)*1.2)**2<=R*R; l=(k.xx-X)+(k.yy-Y)*1.6; k.zet(d,MIST[1]); k.zet(d&(l>R*.75),MIST[2]); k.zet(d&(l<-R*.15),MIST[0])
# ---- de plekken
bouwer_boot=lambda:jungle.kano()
G7={}
G7['inkaklim']=dict(deel=[(86,150),(54,110),(0,79)],m=(58,150),buiten='mist',seed=4,bio=['ceibo','jacaranda','groen','rotsig','rotsig','sneeuw','sneeuw'],wh=[4,3,4,3,5,3,4],slinger=3,recht=[(17,3,42,62)],
 vlak=[(0,'v',26,136,17,10),(0,'v',38,128,11,9),(1,'v',36,118,14,10),(1,'v',18,112,9,8),(2,'v',22,99,13,10),(2,'v',40,96,9,7),(3,'v',36,82,13,8),(3,'v',17,79,8,7),(4,'v',20,64,11,8),(4,'v',38,62,11,7),(5,'v',33,46,14,9),(5,'v',16,45,8,7),(6,'v',29,21,19,13),(0,'s',[(0,139),(24,139)],7),(3,'s',[(44,81),(58,81)],6)],
 w=[[(0,139),(24,139),(36,128),(20,112),(36,116),(20,98),(40,94),(18,78),(38,80),(40,62),(18,62),(18,46),(36,46),(28,26),(28,18)],[(20,98),(12,97)],[(38,80),(56,81)],[(18,62),(26,68)]],
 o=[(leaguepoort,24,17,(10,6)),(ruine.poort,33,48,(0,0)),(apacheta,43,60,(2,1)),(chullpa,42,92,(3,2)),(lambda:regenboog(144,56),4,72,(0,0),None),(lambda:ruine.ruinehuis(1),12,117,(4,3)),(lambda:ruine.ruinehuis(2),43,112,(4,3)),(lambda:blokkade(0),45,97,(2,1)),(lambda:blokkade(1),24,40,(2,1)),(lambda:ruine.monoliet(0),17,24,(2,1)),(lambda:ruine.monoliet(1),40,24,(2,1))],
 z=[(40,117,4,2.4),(24,133,4,2),(30,60,2.6,1.6)],it=[(11,98),(47,80),(27,69),(11,44),(13,113),(43,44)])
REGEN=[hx(*q.split()) for q in ('ffc0c8 f88890 d86888','ffd8b0 f8b078 d89068','fff8c8 f8e080 d8b868','d0f8c0 98e098 70b888','c8f0ff 90c8f8 6898d8','e8d0ff b898f0 9070c8')]   # licht, vlak, schaduw per band
def regenbrug(k,x,y,w,h):
    """regenboog om overheen te lopen (Jordi, 31 dec: de rechte waren "niet mooi"): bol als een boog, zachte banden, en aan elk eind rust hij in een wolk"""
    X0,Y0,X1,Y1=x*P,y*P,(x+w)*P,(y+h)*P; hor=w>h; LA,BR=(X1-X0,Y1-Y0) if hor else (Y1-Y0,X1-X0)
    for a in range(LA):
        s=(a//8*8+4)/LA; bol=math.sin(math.pi*s)                                                                   # 0 aan de einden, 1 bovenop
        op=round(7*bol) if hor else 0; smal=0 if hor else round(3*bol)
        for b in range(smal,BR-smal):
            n=BR-2*smal; q=b-smal; u=(q-1)*6/(n-2); c=WOLKR[0] if q in(0,n-1) else REGEN[max(0,min(5,int(u)))][0 if u%1<.2 else 1]     # elke band met een smal lichtrandje
            X,Y=(X0+a,Y0+b-op) if hor else (X0+b,Y0+a); k.g.p(X,Y,c)
        if hor:
            for e in range(5): k.g.p(X0+a,Y1-op+e,REGEN[5][2] if e<3 else WOLKR[4])                             # dikte van de boog
    def eind(cx,cy,r):
        for dy in range(-r,r+1):
            for dx in range(-r-3,r+4):
                d=math.hypot(dx/1.25,dy)
                if d<=r: k.g.p(cx+dx,cy+dy,WOLKR[3] if d>r-1 and dy>1 else WOLKR[2] if dy>r*.45 else WOLKR[1] if dy>-r*.2 and d<r-2 else WOLKR[0])
    for f in (0,1):                                                                                             # wolkenpluimen waar hij landt; naast het looppad laag gehouden
        if hor:
            X=X0-1 if f==0 else X1; [eind(X+u,Y,r) for u,Y,r in ((0,Y0-1,6),(4 if f==0 else -5,Y1+3,7),(-6 if f==0 else 5,Y1+1,5),(-1,Y0+9,5),(0 if f else -1,Y0+17,6),(-1,Y0+25,5))]
        else:
            Y=Y0+1 if f==0 else Y1-1; [eind(X,Y+v,r) for X,v,r in ((X0-1,0,6),(X1,1,6),(X0+4,5 if f else -4,4),(X1-5,5 if f else -4,4),(X0+10,1 if f else 0,5),(X0+17,2 if f else -1,5),(X0+23,1 if f else 0,5))]
    k.dicht[y:y+h,x:x+w]=False; k.bezet[y:y+h,x:x+w]=True; k.niv[y:y+h,x:x+w]=0
def pluimen(k,n,seed=3):
    """grote wolkjes en wolkrotsen op rustige, lege stukken van 2x2 vakken naast de looproute; nooit over een wolkje in de vloer heen"""
    r=random.Random(seed); a=k.a[...,:3]; H,W=k.H,k.W; pts=[(x,y) for y in range(1,H-1) for x in range(W-1) if k.L[y,x]>=0]; r.shuffle(pts); al=[]; O=[pluis(0),pluis(1),*steen_('wolk')]
    for x,y in pts:
        if len(al)>=n: break
        z=slice(y-1,y+1),slice(x,x+2); q=a[(y-1)*P:(y+1)*P,x*P:(x+2)*P]
        if (k.L[z]!=k.L[y,x]).any() or k.p[z].any() or k.dicht[z].any() or k.bezet[z].any() or not (q==q[0,0]).all() or any(abs(x-u)+abs(y-v)<9 for u,v in al): continue
        k.zetob(O[len(al)%len(O)],x,y,'rond',(2,1)); al.append((x,y))
def wolk_na(k):
    for q in ((27,37,7,2),(39,18,7,2),(17,45,2,6),(33,71,2,9)): regenbrug(k,*q)
    k.dicht[:4,72:]=True                                       # de wolkgrot grenst aan de bovenrand (Jordi, 31 dec); niet erachter langs
    p=k.p.copy()
    for x,y,w,h in ((27,37,7,2),(39,18,7,2),(17,45,2,6),(33,71,2,9)): k.p[max(0,y-2):y+h+2,max(0,x-3):x+w+3]=True      # opritten van de bruggen vrij
    pluimen(k,16); k.p=p
from wolkgrot import wolkgrot,wolkgrotje
G7['wolken']=dict(m=(92,80),buiten='lucht',seed=6,bio=['wolk']*5,wh=[2,2,2,2,2],slinger=2,gras=1e9,strooi=.02,na=wolk_na,
 vlak=[(0,'v',36,66,13,7),(1,'v',33,62,7,4),(2,'v',33,60,4,2.2),(0,'v',18,56,9,6),(0,'v',62,58,12,7),(1,'v',65,55,7,4),(2,'v',66,53,4,2.4),(0,'v',18,36,9,8),(1,'v',16,34,6,5),(2,'v',16,32,4,2.8),(0,'v',44,40,12,7),(1,'v',45,37,7,5),(2,'v',45,35,4,2.6),(0,'v',72,36,11,9),(1,'v',74,33,7,5.4),(2,'v',74,31,4.4,2.8),(0,'v',30,18,9,6),(1,'v',29,16,6,3.4),(0,'v',60,19,16,12.6),(1,'v',61,15,12,11),(2,'v',61,14,10,6.6),(3,'v',61,11,8,5),(4,'v',61,8.5,5.6,3.4),(0,'v',82,18,5,4),(0,'v',82,5,5.4,8),(0,'v',84,12,6,4.4),(0,'s',[(82,18),(82,6)],5),(0,'s',[(77,34),(83,20)],5),(0,'s',[(24,60),(32,64)],4),(0,'s',[(54,40),(66,36)],3),(0,'s',[(70,32),(62,22)],4),(0,'v',10,14,4,3),(0,'v',84,68,4,3)],
 recht=[(59,4,10,30),(73,4,28,44),(15,4,30,42),(44,4,34,44),(65,4,50,62),(32,4,58,72),(29,4,14,22)],
 w=[[(80,6),(80,10)],[(82,5),(82,16),(78,32)],[(61,29),(61,24),(61,19),(61,15),(61,9)],[(74,42),(74,37),(74,31)],[(16,42),(16,37),(16,32)],[(45,44),(45,39),(45,35)],[(66,63),(66,57),(66,53)],[(33,70),(33,69),(33,64),(33,60)],[(30,22),(30,16)]],
 o=[(wolkgrotje,59,8,(5,3)),(lambda:wolkgrot(True,rand=True),78,4,(9,5)),(lambda:regenboog(160,64,[q[1] for q in REGEN]),70,76,(0,0),None),(lambda:regenboog(96,44,[q[1] for q in REGEN]),7,28,(0,0),None)],it=[(10,14),(38,42),(29,16),(84,68),(66,53)])
def tunnelmond(k,x,y0):
    y=next(b for b in range(y0,k.H) if k.wand[b,x-1:x+2].all() and not k.wand[b+1,x-1:x+2].any()); k.zetob(grotmond(BIO['regenw']['K']),x-1,y,None,(3,2)); k.dicht[y,x]=False; k.mond=(x,y)
def iguazu_na(k):
    tunnelmond(k,87,14)
    for x0,x1,y in ((12,22,41),(24,38,38),(41,63,34),(66,79,40)): val_mist(k,x0,x1,y)
    for x0,x1,y in ((12,22,24),(24,38,21),(41,63,17),(66,79,23)): val_mist(k,x0,x1,y,.6)
    for x,y in ((26,48),(52,58)): q=regenboog(208,88); q.licht=True; k.zetob(q,x,y,None)
G7['waterval']=dict(m=(92,81),buiten='bos',seed=8,bio=['regenw']*4,wh=[2,2,7,9],slinger=1.2,brug=True,dicht=1.2,na=iguazu_na,
 vlak=[(0,'r',0,20,91,89),(1,'r',0,20,11,56),(1,'v',4,54,7,9),(1,'r',80,20,91,56),(1,'v',88,54,8,9),(2,'r',0,0,22,30),(2,'r',23,0,39,27),(2,'r',40,0,64,23),(2,'r',65,0,91,29),(3,'r',0,0,22,14),(3,'r',23,0,39,11),(3,'r',40,0,64,7),(3,'r',65,0,91,13)],
 stroom=[(12,11,0,41),(24,15,0,41),(41,23,0,41),(66,14,0,41)],bed=[([(x,y) for x,y in ((12,40),(58,40))],22),([(46,50),(46,89)],10)],
 bos=[(6,80,14,9),(86,80,14,9),(25,84,12,7),(70,84,12,7),(2,44,4,14),(90,44,4,14)],
 w=[[(0,76),(8,76),(34,75),(62,75),(82,76)],[(8,76),(8,52),(8,27),(82,26)],[(82,26),(82,9),(8,9)],[(82,79),(82,76),(82,52)],[(82,26),(87,25)],[(34,75),(34,56)]],
 it=[(10,12),(6,27),(88,26),(88,6),(60,72),(11,45)])
G7['zwammenrijk']=dict(m=(84,78),buiten='rots',seed=6,bio=['zwam']*4,wh=[2,3,3,3],wandk=hx('8068b8','584090','3c2c70','241850','100828'),dak=hx('281c50','201440','181038','100828','080418'),slinger=3,recht=[(40,4,8,30)],gras=200,strooi=.05,
 vlak=[(0,'v',40,64,24,10),(0,'s',[(40,64),(40,78)],5),(0,'v',16,46,10,12),(0,'v',66,46,12,12),(0,'s',[(16,50),(66,52)],8),(1,'v',40,44,13,7),(1,'v',18,24,12,8),(0,'s',[(16,46),(18,30)],9),(1,'v',62,24,14,8),(0,'s',[(66,46),(64,30)],10),(1,'s',[(18,24),(62,24)],5),(2,'v',42,16,16,8),(1,'s',[(42,24),(42,20)],16),(3,'v',42,10,9,4.4)],
 z=[(40,62,10,3.4),(66,48,5,3.4),(16,46,3.6,4)],
 w=[[(40,76),(40,68),(20,64),(20,54),(38,54),(62,54)],[(38,54),(40,43)],[(20,54),(22,40),(18,24)],[(41,30),(48,27),(62,24),(64,40),(60,54)],[(41,30),(41,27),(41,18),(41,11)]],
 o=[(lambda:zwam(KOR,160,176),39,62,(0,0)),(lambda:zwam(NEON,112,128),7,40,(7,2)),(lambda:zwam(PAB,128,144),68,44,(8,2)),(lambda:zwam(GDB,96,112),50,14,(6,2)),(lambda:zwam(NEON,80,96),29,17,(5,2)),(lambda:blokkade(0),52,25,(2,1)),(lambda:blokkade(2),42,72,(2,1))],
 it=[(12,20),(68,20),(46,42),(42,8),(70,56),(22,68)])
def holleboom():
    """reuzenboom met een opening in de stam"""
    c=jungle.reus()
    for y in range(92,117):
        b=7 if y>100 else int(math.sqrt(max(0,49-(100-y)**2)))
        for x in range(-b-1,b+1): c.p(56+x,y,HOUT[4] if abs(x+.5)>b-1 else ZWART)
    return c
G7['jungleafdaling']=dict(deel=[(0,52),(38,86),(75,130),(107,166)],m=(56,166),buiten='bos',seed=12,bio=['jungle','ceibo','lapacho','jacaranda','jacaranda','groen','rotsig','sneeuw'],wh=[2,3,3,4,3,4,3,4],slinger=4,dicht=.9,
 vlak=[(0,'v',26,146,19,14),(0,'s',[(28,140),(30,166)],8),(0,'v',42,138,7,10),(1,'v',30,122,18,11),(1,'v',14,130,6,6),(2,'v',22,103,15,10),(2,'v',42,108,6,8),(3,'v',34,86,15,9),(3,'v',14,88,5,8),(4,'v',22,69,14,9),(4,'v',40,72,6,6),(5,'v',32,52,16,8),(6,'v',22,36,14,7),(6,'v',42,38,6,8),(7,'v',29,18,16,11),(7,'s',[(28,0),(28,18)],8),(6,'s',[(44,38),(56,38)],6),(1,'s',[(44,120),(56,120)],6)],
 stroom=[(38,4,24,68),(12,4,70,104),(36,4,106,150)],bed=[([(38,72),(12,72)],4),([(12,106),(38,108)],4),([(38,146),(24,152),(12,150)],4)],brug=True,
 w=[[(28,0),(28,18),(20,34),(26,52),(20,68),(28,85),(16,101),(24,121),(26,140),(30,164)],[(26,140),(17,149)],[(20,34),(44,38),(54,38)],[(20,68),(13,66)],[(28,85),(14,90)],[(24,121),(44,120),(54,120)],[(16,101),(28,106)]],
 o=[(lambda:reuzenbloem(ROZE),9,142,(4,1)),(lambda:blokkade(0),34,122,(2,1)),(lambda:blokkade(1),33,37,(2,1)),(holleboom,14,148,(6,2))],it=[(45,37),(11,66),(30,88),(45,119),(43,137),(44,107)])
G7['gletsjergrot']=dict(strooi=.022,m=(92,81),buiten='rots',seed=3,bio=['gletsjer','gletsjer','gletsjer','gletsjer'],wh=[2,2,3,2],wandk=IJS,dak=hx('5070a0','405890','304078','203060','101c40'),slinger=3,dicht=.6,gras=1e9,
 vlak=[(0,'v',18,66,10,7),(0,'v',44,62,14,9),(0,'v',74,68,10,7),(0,'s',[(18,66),(44,64)],4),(0,'s',[(44,62),(74,68)],4),(0,'s',[(12,66),(12,81)],4),(0,'s',[(78,68),(78,81)],4),(0,'v',14,40,7,9),(0,'s',[(16,64),(14,40)],4),(0,'v',76,46,9,8),(0,'s',[(76,66),(76,46)],4),(1,'v',44,38,15,8),(0,'s',[(44,58),(44,46)],20),(0,'s',[(14,42),(34,48)],5),(0,'s',[(76,48),(54,50)],5),(1,'v',26,18,11,7),(1,'s',[(34,34),(26,20)],6),(2,'v',58,17,13,7),(1,'s',[(52,34),(58,26)],14),(1,'s',[(30,18),(48,22)],5),(3,'v',58,12,7,3.6),(2,'v',80,20,6,6),(2,'s',[(66,18),(80,20)],4),(1,'v',9,14,5,5),(1,'s',[(9,14),(26,16)],4)],
 z=[(46,63,8,3.6),(42,36,7,2.6),(76,46,4,3),(14,38,3.4,3)],
 w=[[(12,79),(18,68),(28,66),(34,63),(36,58),(44,56),(60,66),(78,70),(78,79)],[(18,66),(18,44),(36,48),(44,54)],[(74,66),(70,48),(56,50),(44,54)],[(44,54),(34,40),(26,20),(9,14)],[(34,40),(54,34),(58,20),(78,21)],[(58,20),(58,12)],[(26,20),(38,22)]],
 o=[(lambda:blokkade(1),68,20,(2,1)),(lambda:blokkade(1),16,16,(2,1)),(lambda:kristal(hx('f8f0ff','d8b8f8','a080e0','6050b0','302868'),112),40,45,(7,3))],it=[(8,13),(81,18),(58,11),(80,52),(10,34),(30,15),(72,72)])
G7['zeeroute']=dict(m=(128,56),buiten='zee',strand=True,seed=9,bio=['strand','lapacho'],wh=[2,2],slinger=2,brug=False,
 vlak=[(0,'v',10,28,11,12),(1,'v',8,24,6,6),(0,'v',42,14,8,5),(0,'v',58,40,10,6),(1,'v',57,37,5,2.6),(0,'v',84,18,7,5),(0,'v',100,40,6,4),(0,'v',119,26,10,13),(1,'v',121,21,6,6),(0,'v',30,46,4,3),(0,'v',72,8,4,3)],
 w=[[(17,30),(10,31)],[(112,28),(118,31)],[(54,43),(62,42)]],it=[(42,13),(84,17),(30,46),(72,8),(101,40),(64,41)],
 diep=[(26,26,7,5),(66,24,9,6),(92,30,6,5),(48,28,5,3.4)],rif=[(35,8,30,60,1),(76,30,28,50,2),(104,14,22,44,3)])
def zee_na(k):
    S=G7['zeeroute']; W,H=k.W,k.H; zee=(k.L<0)
    for x,y,a,b in S['diep']:
        m=vlek(W,H,x,y,a,b,x,.25)&zee; k.diep=getattr(k,'diep',m)|m; q=rond(m); k.zet(q,WV[3]); k.zet(q&~edge(q,5),WV[4]); k.zet(q&edge(q,2),WV[2]); 
        for i in range(5): X,Y=int((x-a*.5+i*a*.25)*P),int((y+(i%3-1)*b*.4)*P); k.g.r(X,Y,X+3,Y+1,WV[2]); k.g.p(X+1,Y-4,WV[1]); k.g.r(X+5,Y-8,X+6,Y-7,WV[1])
    for cx,cy,a,b in ((36,24,8,4),(76,44,8,5),(100,18,8,5),(48,48,7,4)):   # ondiep koraal: licht water met kleur
        m=vlek(W,H,cx,cy,a,b,cx,.3)&zee&~k.bezet; q=rond(m); k.zet(q,WV[1]); k.zet(q&~edge(q,3),hx(*['a0f0e0']*5)[0])
        for i,(y,x) in enumerate(zip(*np.nonzero(m))):
            if (x*7+y*5)%9==0: k.zetob(koraal((KOR,KOR2,PAB)[i%3],16),int(x),int(y),None)
    r=random.Random(4); O=[zeerots(BROTS,WV,0),zeerots(BROTS,WV,1)]
    for x0,_,y0,y1,s in S['rif']:                               # riffen: gaten waar je doorheen moet
        for y in range(3,H-2,2):
            X=int(x0+4*math.sin(y*.35+s))
            if y%14 not in (6,8) and zee[max(0,y-2):y+2,X-1:X+3].all() and not k.bezet[y-1:y+1,X:X+2].any() and not any(abs(X-a)<c+1 and abs(y-b)<d+1 for a,b,c,d in S['diep']): k.zetob(O[r.randrange(2)],X,y,None); k.dicht[y,X:X+2]=True
G7['zeeroute']['na']=zee_na
G7['zeeroute']['o']=[(rotsboog,68,31,(0,0)),(wrak,20,46,(0,0)),(draaikolk,53,26,(0,0),None),(draaikolk,90,8,(0,0),None),(draaikolk,86,46,(0,0),None),(vuurtoren,121,20,(3,2))]
G7['zeeroute']['w'][:2]=[[(0,31),(17,30)],[(126,31),(112,30)]]
G7['onderwater']=dict(m=(92,70),buiten='diep',seed=7,bio=['diepzee','diepzee','diepzee'],wh=[3,2,3],slinger=3,dicht=1,gras=60,strooi=.07,
 vlak=[(0,'v',22,50,15,12),(0,'v',52,54,14,9),(0,'v',74,44,11,14),(0,'s',[(22,50),(74,46)],6),(1,'v',20,28,12,9),(1,'v',46,34,11,7),(0,'s',[(46,38),(50,54)],8),(1,'s',[(20,28),(46,33)],5),(2,'v',66,17,15,8),(1,'s',[(50,30),(66,26)],7),(2,'v',28,12,8,5),(1,'s',[(24,24),(28,18)],8),(0,'s',[(74,44),(74,30)],7)],
 w=[[(16,52),(36,54),(50,56),(72,48)],[(36,54),(18,34),(28,14)],[(36,54),(46,34),(62,19)]],
 o=[(wrak,46,56,(8,2)),(lambda:tempel(BEDP,KOR),61,16,(10,6)),(lambda:ruine.monoliet(0),58,22,(2,1)),(lambda:ruine.monoliet(1),73,22,(2,1))],it=[(29,11),(12,56),(80,36),(58,58),(14,27)])
BOVEN=[(18,52),(37,54),(50,60),(74,50)]                       # hier kun je boven komen (zelfde volgorde als de duikplekken, west naar oost)
def zee_boven(k):
    k.boven=np.zeros((k.H,k.W),bool)
    for x,y in BOVEN: m=rechthoek(k.W,k.H,x-1,y-1,x+1,y)&(k.L>=0)&~k.dicht; k.boven|=m; q=rond(m); k.zet(q,BED[0]); k.zet(edge(q,2),WIT); k.zet(q&~edge(q,6)&((k.xx+k.yy)%4==0),WIT)
G7['onderwater']['na']=zee_boven
G7['ruimte']=dict(m=(92,78),buiten='sterren',seed=5,bio=['ruimte','ruimte','ruimte'],wh=[3,3,3],slinger=2.5,gras=1e9,
 vlak=[(0,'v',44,64,12,7),(0,'v',20,54,9,7),(0,'v',70,56,10,7),(0,'s',[(44,64),(20,54)],4),(0,'s',[(44,64),(70,56)],4),(0,'v',16,30,7,8),(0,'s',[(18,52),(16,30)],4),(0,'v',46,38,13,8),(0,'s',[(16,32),(46,40)],4),(1,'v',46,34,7,4),(0,'v',76,30,8,8),(0,'s',[(72,54),(76,30)],4),(0,'v',56,14,14,6),(0,'s',[(76,28),(58,14)],4),(1,'v',56,11,8,3),(0,'v',26,12,5,4),(0,'v',88 if 0 else 84,68,3,2.4)],
 w=[[(44,66),(20,54),(16,32),(46,42),(46,34)],[(44,66),(70,57),(76,32),(69,24)],[(60,18),(56,17),(56,12)]],
 o=[(lambda:planeet(KOR2,96,GDB),0,14,(0,0),None),(lambda:planeet(DIEPZ,64),58,74,(0,0),None),(lambda:planeet(KOR,48),84,48,(0,0),None),(lambda:planeet(PAB,64),30,30,(0,0),None),(koepel,43,33,(6,3)),(lambda:koepel(128,NEON),52,11,(8,3)),(paneel,37,38,(4,1)),(paneel,64,16,(4,1)),(schotel,74,28,(5,2)),(bol_,16,54,(4,2))],it=[(26,12),(12,28),(75,58),(84,68),(52,39)])
G7['havenstad']=dict(deel=[(28,72),(0,46)],m=(92,72),buiten='zee',seed=2,strand=False,bio=['stad','baai','baai','baai'],wh=[2,2,3,3],slinger=.6,dicht=.5,gras=400,strooi=.03,
 vlak=[(0,'v',20,44,18,12),(0,'v',44,52,14,8),(0,'v',70,44,17,11),(0,'s',[(58,54),(60,64)],6),(0,'s',[(16,50),(16,64)],5),(0,'s',[(20,40),(70,40)],20),(1,'v',22,28,18,8),(1,'v',68,30,20,8),(1,'r',14,23,80,34),(2,'v',26,16,15,6),(2,'v',66,17,16,6),(3,'v',68,6,14,5),(0,'s',[(0,43),(10,43)],7),(0,'s',[(82,44),(92,44)],7)],
 w=[[(0,42),(5,43),(14,45),(30,50),(44,51),(60,47),(82,43),(90,43)],[(16,50),(16,62)],[(60,47),(60,66)],[(30,50),(30,30),(12,29)],[(30,30),(60,31),(82,31)],[(60,47),(60,31)],[(30,30),(24,18),(14,17)],[(60,31),(66,19),(78,18)],[(66,19),(66,8)]],
 h=[('pc_stad',34,45),('mart',46,45),('g_gif',68,43),('w_gif',6,40),('w_gif2',12,40),('w_gif',20,42),('w_gif2',8,27),('w_gif',14,27),('w_gif2',20,27),('w_gif2',36,28),('w_gif',56,28),('w_gif2',44,28),('w_gif2',66,28),('w_gif',72,28),('w_gif2',78,28),('flat',16,15),('flat',28,15),('flat',34,15),('w_gif',58,16),('flat',70,16),('w_gif2',76,16)],
 o=[(container,72,48,(4,2)),(lambda:container(BLW),76,50,(4,2)),(lambda:container(OKER),70,51,(4,2)),(kraan,76,56,(0,0)),(kraan,66,57,(0,0)),(vuurtoren,16,66,(3,2)),(vrachtschip,70,65,(0,0),None),(bouwer_boot,22,62,(0,0),None),(bouwer_boot,8,64,(0,0),None),(bouwer_boot,48,66,(0,0),None),(fontein,40,54,(4,2))],it=[(20,64),(61,65),(74,7)])
if __name__=='__main__':
    import kruinwoud; G7.update(kruinwoud.G7)
    U=sys.argv[1]; os.makedirs(U,exist_ok=True)
    for n in [a for a in sys.argv[2:] if a!='rom'] or G7:
        k=gebied(G7[n],n)
        if 'rom' in sys.argv:
            k.leg(); D=G7[n].get('deel',[(0,k.H)]); 
            for i,(a,b) in enumerate(D):                        # elk deel is een eigen kaart met eigen tegels; delen overlappen, je wisselt op dezelfde plek
                nm=n+(str(i+1) if len(D)>1 else ''); q=gba.compileer(k.g.a[a*P:b*P],k.b.a[a*P:b*P],f'{U}/{nm}_rom',nm,k.over[a:b],lambda *a:None); v,_=gba.render(f'{U}/{nm}_rom')
                o=k.g.a[a*P:b*P].copy(); m=k.b.a[a*P:b*P,:,3]>0; o[m]=k.b.a[a*P:b*P][m]; e=np.abs(v.astype(int)-(o[...,:3]&0xF8)).sum(2)
                Image.fromarray(v).save(f'{U}/{nm}.png'); print(f"{nm:16}{q['cellen']:8} tegels {q['tegels_getekend']:5} metatiles {q['metatiles']:5} paletten {q['paletten']:3} zichtbaar anders {(e>40).mean()*100:5.2f}% map {q['mapdata']:6} {'PAST' if q['past'] and q['metatiles']<=960 else 'PAST NIET'}",flush=True)
        else: klaar(k,f'{U}/{n}.png'); print(n,k.pw//16,k.ph//16,(k.W+15)*(k.H+14),flush=True)
