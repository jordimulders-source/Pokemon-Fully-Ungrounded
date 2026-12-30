"""Watervalstad ronde 2: zelfde plattegrond als proto2 (watervalstad.py), nu met gebouwen met volume en binnen het GBA-budget."""
from terras import *
import watervalstad as V
WV=hx('d8fff8','88e8e8','40c0d8','2890c0','285898'); JB=hx('e0f088','a8d850','68b048','388048','204838')
def letters(c,x,y):
    F={'M':['10001','11011','10101','10001','10001','10001','10001'],'A':['01110','10001','10001','11111','10001','10001','10001'],'R':['11110','10001','10001','11110','10100','10010','10001'],'T':['11111','00100','00100','00100','00100','00100','00100']}
    for k,l in enumerate('MART'):
        for j,r in enumerate(F[l]):
            for i,b in enumerate(r): (b=='1') and c.p(x+k*7+i,y+j,BLW[3])
def koloniaal(R,M,L,balkon=False,mart=False):
    """gekleurd pannenhuis: dak van boven, nok, voorvlak, schuine zijmuren"""
    W=80 if balkon or mart else 64; H=80; c=C(W,H); m=W//2; y=dak(c,4,3 if balkon or mart else 8,W-8,12,18 if balkon or mart else 16,R,8); romp(c,6,y,W-12,75-y,M)
    if mart:
        c.r(m-19,13,m+19,29,HOUT[4]); c.r(m-18,14,m+18,28,HOUT[1]); c.r(m-18,14,m+18,15,HOUT[0]); c.r(m-16,16,m+16,26,KALK[1]); letters(c,m-13,18); slag(c,m-17,30,m+21,32)
        ingang(c,m,74,10,20)
        for a in (9,W-21):
            c.r(a-1,60,a+12,74,HOUT[4]); c.r(a,65,a+11,73,PLANK[1]); c.r(a,69,a+11,69,HOUT[4]); c.r(a,65,a+11,65,PLANK[0])
            for i in range(a+1,a+11,4): q=[ROOD,OKER,TURK][(i//4)%3]; c.r(i,61,i+2,64,q[1]); c.p(i,61,WIT); c.p(i+2,64,q[3])
        for j in range(12):
            for x in range(6-j//3,W-6+j//3): q=(x//8)%2; f=j>8; c.p(x,43+j,(BLW[2] if f else BLW[1] if j>1 else BLW[0]) if q else (KALK[2] if f else WIT))
        c.r(6,42,W-7,42,BLW[4]); c.r(2,55,W-3,55,BLW[4]); slag(c,7,56,W-8,58); return c
    huisdeur(c,m,74,L,20); c.r(m-9,75,m+9,76,STEEN[0]); c.r(m-9,77,m+9,77,STEEN[2]); c.r(m-10,78,m+10,78,STEEN[4])
    for x in ((15,W-24) if balkon else (13,W-22)): venster(c,x,55,9,9,L)
    if balkon:                                              # houten galerij onder de dakrand
        c.r(8,y+3,W-9,y+7,HOUT[1]); c.r(8,y+3,W-9,y+3,HOUT[0]); c.r(8,y+7,W-9,y+7,HOUT[4])
        for x in range(9,W-9,4): c.r(x,y+4,x,y+6,HOUT[3])
    return c
def zongym():
    """gym: brede hal met uitstekende tempelgevel, zuilen en een zonneschild"""
    W=112; H=80; c=C(W,H); cx=56; y=dak(c,4,4,W-8,12,16,TURK,8); romp(c,6,y,W-12,74-y,OKER)
    for x in (18,W-27): venster(c,x,50,9,12,TURK,False)
    for x in (10,30,W-36,W-16): c.r(x-1,y+1,x+6,73,KALK[4]); c.r(x,y+2,x+5,72,KALK[1]); c.r(x,y+2,x+1,72,KALK[0]); c.r(x+4,y+2,x+5,72,KALK[2]); c.r(x-2,y+1,x+7,y+4,KALK[4]); c.r(x-1,y+2,x+6,y+3,KALK[0]); c.r(x-2,69,x+7,73,KALK[4]); c.r(x-1,70,x+6,72,KALK[1])
    gevel(c,cx,[7,11,14,16,17,18,19,19,20,20,21],12,74,10,KALK,TURK,OKER)
    for j in range(-13,14):
        for i in range(-13,14):
            d=math.hypot(i,j); t=(math.atan2(j,i)/math.pi*8)%2
            if d<8.6 or (d<12.6 and t<(13-d)/4.6): c.p(cx+i,29+j,OKER[4] if 7.6<d<8.6 else OKER[0] if i+j<-4 and d<8 else OKER[1] if d<8 else GEEL if t>.25 else OKER[3])
    for i,j in ((-3,-2),(-3,-1),(3,-2),(3,-1),(-2,3),(-1,4),(0,4),(1,4),(2,3)): c.p(cx+i,29+j,OKER[4])
    weave(c,cx-18,43,37); c.r(cx-11,50,cx+11,74,HOUT[4]); c.r(cx-10,51,cx-1,73,HOUT[1]); c.r(cx+1,51,cx+10,73,HOUT[1]); c.r(cx-10,51,cx+10,53,HOUT[3])
    for x in (-7,-4,4,7): c.r(cx+x,54,cx+x,73,HOUT[2])
    ball(c,cx,63,5); c.r(cx-15,74,cx+15,75,STEEN[0]); c.r(cx-15,76,cx+15,77,STEEN[2]); c.r(cx-16,78,cx+16,78,STEEN[4]); return c
def touwbrug(k,xa,xb,y):
    """hangbrug: planken op een 8px-raster, touw op vaste hoogte (scheelt tegels), palen aan de oevers"""
    X0,X1,Y=xa*P,(xb+1)*P,y*P; g=k.g
    for x in range(X0,X1):
        q=x%8; t=4 if q==7 else 0 if q==0 else 1 if q<5 else 2; g.r(x,Y+3,x,Y+3,HOUT[4]); g.r(x,Y+4,x,Y+4,HOUT[0 if q!=7 else 4]); g.r(x,Y+5,x,Y+26,HOUT[t]); g.r(x,Y+27,x,Y+29,HOUT[3]); g.r(x,Y+30,x,Y+30,HOUT[4]); g.r(x,Y+31,x,Y+31,WV[4])
        if q in (2,3): g.p(x,Y+7,HOUT[4]); g.p(x,Y+24,HOUT[4])
        for b in (-6,16):
            for i,kl in enumerate((HOUT[4],KALK[1 if (x//2)%2 else 2],HOUT[4])): (k.b if b>0 else g).p(x,Y+b+i,kl)
            if x%16==8: [(k.b if b>0 else g).p(x,Y+b+i,KALK[3]) for i in range(3,10)]
    for X in (X0-4,X1-4):
        for b in (-8,14):
            c=k.b if b>0 else g; c.r(X,Y+b-2,X+7,Y+b+17,HOUT[4]); c.r(X+1,Y+b-1,X+6,Y+b+16,HOUT[2]); c.r(X+1,Y+b-1,X+2,Y+b+16,HOUT[1]); c.r(X+1,Y+b-1,X+6,Y+b+1,HOUT[0]); c.r(X+1,Y+b+6,X+6,Y+b+8,ROOD[2])
    k.dicht[y:y+2,xa:xb+1]=False; k.bezet[y-1:y+3,xa-1:xb+2]=True
# oevers per rij (links, rechts): grillig, niet als rechthoek (Jordi, 22 dec: te geometrisch is een aandachtspunt)
OEVER={11:(19,26),12:(19,26),13:(18,26),14:(18,27),15:(18,27),16:(18,26),17:(19,26),18:(19,25),21:(17,28),22:(17,28),23:(16,28),24:(16,29),25:(16,29),26:(17,29),27:(17,28),28:(18,28),29:(18,27),
 32:(14,31),33:(14,31),34:(14,31),35:(14,31),36:(14,32),37:(12,32),38:(12,32),39:(11,31),40:(11,30),41:(11,29),42:(12,29),43:(13,29),44:(13,29),45:(12,30),46:(12,31),47:(12,32),48:(12,32),49:(13,31)}
EILAND={40:(20,22),41:(19,24),42:(19,25),43:(20,25),44:(21,24),45:(22,23)}
def rijen(t):
    m=np.zeros((V.H,V.W),bool)
    for y,(a,b) in t.items(): m[y,a:b+1]=True
    return m
def bouw():
    W,H=V.W,V.H; k=Kaart(W,H,'Watervalstad'); k.ramps=[GRAS,PAD,WV]; k.gras(np.ones((k.ph,k.pw),bool),GRAS,7,4)
    pad=V.PATH.copy(); pad[21:23,44:]=pad[36:38,44:]=pad[26:28,0]=pad[37:39,0]=pad[45:47,32]=pad[48:,36:38]=False      # doodlopende einden ronden af in plaats van recht tegen het bos te stoppen (30 dec)
    k.pad(pad,PAD,GRAS,'keienvol'); pm=rond(pad)
    nat=rijen(OEVER)|k.m((21,0,24,8))|V.FALL; wm=rond(nat); k.water(wm,WV,True,9); k._vrij=wm|pm; k.dicht|=nat
    # eiland van zand
    e=rijen(EILAND); I=rond(e); k.zet((sh(I,3,0)|sh(I,0,3)|sh(I,0,-3)|sh(I,-3,0))&~I,WV[1]); k.zet((sh(I,1,0)|sh(I,0,1)|sh(I,0,-1)|sh(I,-1,0))&~I,WV[0]); k.zet(I,PAD[1]); k.zet(I&edge(I,2),PAD[2]); J=erod(I,9); k.zet(J,GRAS[1]); k.zet(J&edge(J,1),GRAS[3])
    for h_ in V.M: k.klif(h_,KLEI,ROTS,GRAS)
    for a,b,y in ((21,24,9),(20,25,19),(18,27,30)):
        val(k,a*P,(b+1)*P,y*P,34,WV)
        for q in range(1,4):                                # kringen onder de val, op een 16px-herhaling
            for x in range(a*P+q*8-8,(b+1)*P+8-q*8): ((x+q*8+(3,0,5)[q-1])%16<(9,6,4)[q-1]) and k.g.p(x,(y+2)*P+6+q*4,WV[0])
    for x,y in V.STAIRS: k.stairs(x,y,2,KLEI)
    for a,y,b in V.BRIDGES: touwbrug(k,a,b,y)
    for x in range(11*P,17*P):                              # steiger
        q=x%8; Y=47*P; t=4 if q==7 else 0 if q==0 else 1; k.g.r(x,Y+2,x,Y+2,HOUT[4]); k.g.r(x,Y+3,x,Y+25,HOUT[t]); k.g.r(x,Y+26,x,Y+28,HOUT[3]); k.g.r(x,Y+29,x,Y+29,HOUT[4]); wm[Y+30,x] and k.g.r(x,Y+30,x,Y+31,WV[4])
    k.g.r(17*P-1,47*P+2,17*P-1,47*P+29,HOUT[4]); k.dicht[47:49,11:17]=False; k.bezet[46:50,10:18]=True
    KL={'a':[(TEJA,KALK,BLW),(ROOD,OKER,TURK),(TEJA,ROZE,BLW)],'b':[(TEJA,ROZE,TURK),(TEJA,TURK,ROOD),(BLW,KALK,ROOD)],'c':[(ROOD,OKER,TURK),(BLW,OKER,TURK)],'d':[(BLW,KALK,ROOD),(TURK,OKER,ROOD),(TEJA,KALK,TURK)]}; n={}
    for s,x,y,w in V.HUIZEN:
        if s=='gym': k.zetob(koloniaal(TEJA,KALK,ROOD,True),3,y,'gebouw',(5,4),deur=5); continue
        if s=='pc': k.zetob(missie(),0,y,'gebouw',(6,4),dx=0,deur=3); continue
        if s=='mart': k.zetob(koloniaal(BLW,KALK,BLW,mart=True),x,y,'gebouw',(5,4),deur=x+2); continue
        q=n.get(s,0); n[s]=q+1; k.zetob(koloniaal(*KL[s][q],balkon=s=='a'),x,y,'gebouw',(w,4),deur=x+(2 if w==5 else 1))
    boom=[tree(1,None),tree(1,None,R=JB)]; bes=tree(1,MAG); pa=palm(1)
    k.zetob(pa,19,42,'rond',(3,1)); k.zetob(pa,21,43,'rond',(3,1)); k.zetob(bush(1),23,42,None); 
    k.zetob(boot(),26,41,None); k.zetob(boot(),14,40,None)
    for x,y in ((16,17),(28,17),(16,28),(35,38),(35,48),(9,35)): 
        l=C(8,40); lamp(l,0,1); (not k.bezet[y,x]) and k.zetob(l,x,y,None,(1,1))
    # bos bovenop de berg op een vast raster, losse bomen in de stad
    vr=~(pad|nat|k.dicht|k.bezet|k.trap); bos=np.zeros((H,W),bool)
    for y in range(H):
        for x in range(W): bos[y,x]=y<=V.B3[x]-3 and vr[max(0,y-2):y+3,max(0,x-1):x+3].all()
    bosrand(k,bos,boom)
    for x,y,s in ((13,3,0),(16,8,1),(25,8,0),(27,5,1),(17,12,0),(27,12,0),(15,22,1),(26+4,22,0),(41,26,2),(42,30,2),(33,37,2),(0,33,2) if 0 else (9,37,0),(38,42,0),(9,34,1),(33,33,1),(43,32,2) if 0 else (30,21,0),(9,45,0) if 0 else (1,41,2),(3,8,2),(8,9,2),(1,11,0),(5,11,1),(9,45,1),(43,48,0),(33,48,0) if 0 else (39,25,0),(18+13,48,1)):
        o=pa if s==2 else bes if (x+y)%5==0 else boom[s]; b=2 if s<2 else 3
        if y<H and x+b<=W and not k.bezet[max(0,y-1):y+1,x:x+b].any() and not k.dicht[max(0,y-1):y+1,x:x+b].any() and not pad[max(0,y-1):y+1,x:x+b].any(): k.zetob(o,x,y,'rond',(1,1) if s==2 else (2,1),); (s==2) and (k.dicht.__setitem__((y,x),False),k.dicht.__setitem__((y,x+1),True))
    r=random.Random(4); BU=[bush(1),bush(1,MAG),bush(1,GEEL)]; bl=C(16,16); flowers(bl,1,3); plek=[]
    for y in range(1,H):
        for x in range(W):
            if k.bezet[y,x] or k.dicht[y,x] or pad[y,x] or nat[y,x] or k.trap[max(0,y-1):y+2,x].any() or any(abs(x-a)<2 and 0<=y-b<2 for a,b in k.deuren): continue
            q=r.random()
            if q<.07: k.zetob(BU[r.randrange(3)],x,y,None); k.dicht[y,x]=True
            elif q<.17: plek.append((x*P,y*P))
    k.motief.append((GRAS[1],bl,plek))
    for q in (('fisherman',15,47),('girl_1',10,22),('hiker',37,20),('old_woman',4,38),('little_boy',22,25),('man_2',34,46),('brendan/walking',7,48)): k.mensen(*q)
    return k
EXTRA=((45,21),(45,36),(0,26),(36,49),(22,25),(22,14),(16,47))
if __name__=='__main__': toon(bouw(),'watervalstad',(7,48),EXTRA)
