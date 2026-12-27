"""Decor van gym 6 (Bug, Rio de Saudade): de werkplaats en opstelplaats van de carnavalsoptocht. Praalwagens met een laadvloer, schotten, een naaihoek en trommels.
Alles wat staat is een volume (V uit binnen.py): bovenvlak, voorkant en schaduw. Een wagen past in n x 2 cellen en steekt hooguit 16 px boven zijn vak uit. Vel: python3 stoet_decor.py uit.png"""
from gyms import *
from binnen import V,rij,tafel,bovenop,naaimachine,raam_
GEEL5=hx('fff8b0','f8e050','e8b030','a87030','402430'); GRN=hx('d8f880','98d848','58a848','307850','201430'); ZW=hx('887898','584868','382c48','281c38','201430'); LIJN=ZW[4]
VLOER_=hx('f8e8c8','f0d8a8','e8c890','d0a878','a88060')
def af(v): return v.af(LIJN)
def oog(v,x,y,z,r):
    v.bol(x,y,z,r,r*.7,r*1.15,KALK,lambda q:(np.where(((q.x-x-1)/(r*.62))**2+((q.z-z)/(r*.8))**2<1,3,0)-(((q.x-x-1+r*.35)/(r*.3))**2+((q.z-z-r*.45)/(r*.3))**2<1)*3.0,[[WIT,WIT,KALK[1],ZWART,ZWART]],np.zeros(len(q.x),int)),schaduw=False)
def spriet(v,P_,r,R,b=0,BR=None):
    v.buis(P_,r,R)
    if b: x,y,z=P_[-1][:3]; v.bol(x,y,z,b,b*.7,b,BR or R)
# ---- praalwagen: wielen, onderstel, laadvloer van planken met een gouden rand, rok en hoekpalen
DEK=11                                                          # hoogte van de laadvloer
def wagen(n,beest,R,R2,d=24,h=30):
    w=n*16-2; v=V(w,d,h); wiel=[7,w-7] if n<6 else [9,w//3,w-w//3,w-9]
    for x in wiel:
        for y in (3,d-1.5): v.zet(lambda a,b,c,x=x,y=y:np.maximum(np.hypot(a-x-1,c-4.5)-4.6,abs(b-y-h-1)-1.5),lambda q,x=x:(np.where(np.hypot(q.x-x-1,q.z-4.5)<1.7,-1,0),[ZW,GEEL5],np.where(np.hypot(q.x-x-1,q.z-4.5)<1.7,1,0)),ZW,x=(x-5,x+7),z=(0,10))
    v.doos(3,w-3,3,d-4,2,6,ZW)
    def dek(q):
        top=q.nz>.6; X,Y=rij(q.x)-1,rij(q.y)-h-1; rand=(X<2)|(X>=w-2)|(Y<2)|(Y>=d-3); naad=(Y%5==1)|((X+(Y//5)*8)%32==5)
        return np.where(top,np.where(rand,0,np.where(naad,1,np.where(((X%16)*3+Y*7)%31<2,.7,.1))),0),[HOUT,GEEL5],np.where(top&~rand,0,1)
    v.doos(0,w,0,d-1,DEK-3,DEK,HOUT,dek)
    def rok(q): u=rij(q.x-1)%8; k=rij(q.x-1)//8%2; return np.where((u==0),.8,np.where(u==1,-.8,0)),[R,R2],k
    v.zet(lambda a,b,c:np.maximum.reduce(np.broadcast_arrays(1.2-a,a-w-.8,d-3+h-b+1,b-(d+h+.6),c-(DEK-2.6),4.2+1.6*np.cos((a-1)/8*2*np.pi)-c)),rok,R,z=(2,DEK))
    beest(v,w,d)
    for x in (1.8,w-1.8): v.cil(x,d-2.4,1.1,1,DEK,DEK+6,GEEL5); v.bol(x,d-2.4,DEK+7,2,1.6,2,R)
    return af(v)
def rups(v,w,d,R=GRN):
    """rups van bollen, het beeld van de hele gym"""
    n=max(3,(w-18)//12+1); z=DEK; y=11.5
    for i in range(n-1,-1,-1):
        x=12+i*12; g=(8.6 if n>3 else 8) if i==0 else 7.2; b=z+g-.8+(2.5 if i==0 else 1.8*(i%2)); Q=[R,GEEL5][i%2] if i else R
        v.bol(x,y+(2 if i==0 else 0),b,g,g*.6,g*.84,Q,lambda q,x=x,b=b:np.where((abs(q.x-x-1)<1.1)&(q.z>b+3),-.7,0)-.1)
        if i: v.bol(x,14,b-g*.84+1,2.2,1.8,2.4,ROOD)
        else: k=(x,y+2,b,g)
    x,y,b,g=k
    for s in (-1,1): oog(v,x+s*3.5,y+g*.56,b+1.6,2.7); spriet(v,[(x+s*2.6,y-1,b+g*.84-1),(x+s*4.6,y-1,b+g*.84+4)],.9,ROOD,1.9,GEEL5)
    v.bol(x,y+g*.62,b-2.8,1.7,1.2,1.4,ROOD,schaduw=False)
def kever(R=ROOD):
    def f(v,w,d):
        """lieveheersbeestje: bol schild met naad en stippen, kop vooraan"""
        cx,cy=w/2+4,11; rx,ry,rz=min(19,w*.34),9.5,14; X,Y=cx+1,cy+v.h+1
        def schild(q):
            i,j,k=(q.x-X)/rx,(q.y-Y)/ry,(q.z-DEK)/rz; o=np.zeros(len(q.x),bool); u=q.x-X; s=(q.y-Y)-(q.z-DEK)          # stippen rond op het scherm: s = hoogte in beeld
            for a,c,e in ((-.40,-9.5,2.7),(.40,-9.5,2.7),(-.62,-1.5,2.8),(.30,-2.5,3),(.80,-3.5,2.4),(-.12,3.5,2.4),(.62,4,2)): o|=np.hypot(u-a*rx,s-c)<e
            naad=(abs(q.x-X)<.8)&(k>.55); return np.where(naad,1.5,np.where(o,1.3,-.1)),[R,ZW],np.where(o&~naad,1,0)
        v.bol(cx,cy,DEK,rx,ry,rz,R,schild); x=cx-rx+.5; v.bol(x,cy+3,DEK+7,7.2,4.6,6,ZW)
        for s in (-1,1): oog(v,x+s*3,cy+6.8,DEK+8,2.5); spriet(v,[(x+s*2.6,cy+2,DEK+13),(x+s*5,cy+2,DEK+18.5)],.9,ZW,1.8,GEEL5)
        for a in (-.1,.35,.8): v.bol(cx+rx*a,cy+ry*.86,DEK+1.4,2.4,1.8,1.6,ZW)
    return f
def vleugel(v,x,y,z,hoek,l,b):
    """doorzichtige vleugel die met zijn punt op het lijf staat; hoek in graden (90 = recht omhoog), donkere rand rondom"""
    a=math.radians(hoek); ca,sa=math.cos(a),math.sin(a); L=lambda X,Z:((X-x-1)*ca+(Z-z)*sa,-(X-x-1)*sa+(Z-z)*ca)
    def e(X,Z): i,j=L(X,Z); t=np.clip(i/l,0,1); return np.hypot((i-l/2)/(l/2),j/(b/2*(.55+.6*t)))
    v.zet(lambda X,Y,Z:np.maximum((e(X,Z)-1)*b/2,abs(Y-y-v.h-1)-1),lambda q:np.where(e(q.x,q.z)>.74,1.6,np.where(abs(L(q.x,q.z)[1])<.6,1,-.2)),GLAS,x=(x-l-2,x+l+4),z=(z-2,z+l+2),schaduw=False)
def bijtje(v,x,y,z,k,lang):
    """bij schuin van voren: kop links vooraan, gestreept lijf erachter, twee vleugels op de rug"""
    X=x+lang*.62; st=lambda q:(np.zeros(len(q.x)),[GEEL5,ZW],np.where((rij(q.x-x+40-k)%(k+1)>=(k+1)//2+(k>7))&(q.x>x+k*.5),1,0))
    v.buis([(X+lang*.5,y-3,z,1.8),(X+lang*.5+4,y-3,z-.5,.5)],1,ZW); v.bol(X,y-3,z+.4,lang*.56,k*.75,k*.95,GEEL5,st)
    vleugel(v,X+1,y-3.5,z+k*.7,56,k*1.65,k*1.05); vleugel(v,X-2,y-2.5,z+k*.7,92,k*1.95,k*1.15)
    v.bol(x,y+2,z,k,k*.62,k*.86,GEEL5)
    for s in (-1,1): oog(v,x+s*k*.42,y+2+k*.55,z+(1.4 if k>8 else 2.8),2.5); spriet(v,[(x+s*k*.3,y+1,z+k*.8),(x+s*k*.6-1,y+1,z+k*.8+4)],.9,ZW,1.5,ZW)
    v.bol(x,y+2+k*.62,z-3,1.6,1,1.2,ROOD,schaduw=False)
def bij(v,w,d): bijtje(v,9.5,12,DEK+6.4,6.8,13.5)
def groteBij(v,w,d):
    bijtje(v,w/2-15,12,DEK+8,8.4,34)
    for a in (-2,7,16): v.bol(w/2+a,14.5,DEK+1.6,2,1.8,2.4,ZW)
def bloemen(v,w,d):
    """bolle papieren bloemen in een perk"""; n=w
    for x in range(5,w-3,6): v.bol(x,13+(x%4),DEK+1,4.2,3.6,4.4,BLAD)
    for x in range(6,w-3,6): v.bol(x,6,DEK+1,4.2,3.6,5,BLAD)
    L=((w*.27,15,DEK+7,4.3,MAGR,GEEL5),(w*.75,15,DEK+6.5,4.3,ROOD,GEEL5),(w*.5,9,DEK+14,4.8,GEEL5,ROOD)) if n<40 else ((8,15,DEK+7,4.3,MAGR,GEEL5),(23,15,DEK+6.5,4.3,ROOD,GEEL5),(38,15,DEK+7,4.3,HERA,GEEL5),(15,9,DEK+14,4.8,GEEL5,ROOD),(31,9,DEK+14,4.8,TURK,GEEL5))
    for x,y,z,r,Q,H_ in L:
        v.cil(x,y,1.2,1,DEK,z,BLAD)
        for i in range(6): a=i*math.pi/3+.5; v.bol(x+math.cos(a)*r,y+.5,z+math.sin(a)*r,r*.62,r*.5,r*.62,Q,schaduw=False)
        v.bol(x,y+2.4,z,r*.55,r*.5,r*.55,H_,schaduw=False)
def vlinder(v,w,d,R=MAGR,k=None,hel=.38):
    """vlinder die op het punt staat op te vliegen: de vleugels lopen als schuine vlakken omhoog naar buiten"""
    k=k or (w-6)/56; cx,cy=w/2,d*.48; X,Y=cx+1,cy+v.h+1; dk=(d-3)/21; b=DEK+5*dk
    def plan(x,y): i=abs(x-X)/k; j=(y-Y)/dk; return np.minimum(np.hypot((i-15.5)/12.5,(j+3)/7.6),np.hypot((i-11.5)/9,(j-5)/5.4))
    def f(x,y,z): return np.maximum((plan(x,y)-1)*6*dk,abs(z-b-hel*abs(x-X))-1.1)
    def st(q):
        a=plan(q.x,q.y); i=abs(q.x-X)/k; j=(q.y-Y)/dk; p1=np.hypot((i-18.5)/4.6,(j+3)/3.3); p2=np.hypot((i-13)/3,(j-6)/2.1); top=q.nz>.3; rand=a>.86; ader=(abs(((np.arctan2(j,i)*4.2)%1)-.5)<.1)&(np.hypot(i,j)>7)&(k>1.3)
        return np.where(~top,.6,np.where(rand,-.2,np.where(p1<1,-.2,np.where(ader,.9,0)))),[R,ZW,GEEL5,TURK],np.where(rand|~top,1,np.where(p1<.5,3,np.where((p1<1)|(p2<1),2,0)))
    v.zet(f,st,R,z=(DEK,DEK+40*k+4),schaduw=False); g=max(1.15,dk*.9)
    v.buis([(cx,cy-8*dk,b+1,2.6*g),(cx,cy+3*dk,b+2,3.4*g),(cx,cy+6*dk,b+3,3.4*g)],3*g,GEEL5,lambda q:(np.zeros(len(q.x)),[GEEL5,ZW],np.where(rij(q.y/g/2)%2==0,1,0)))
    y=cy+8*dk; v.bol(cx,y,b+4*g,5.4*g,3.6*g,4.4*g,ZW)
    for s in (-1,1): oog(v,cx+s*2.6*g,y+3.4*g,b+4.6*g,max(2.5,2.1*g)); spriet(v,[(cx+s*2*g,y,b+8*g),(cx+s*5*g,y,b+13*g)],.9,ZW,1.8*g,GEEL5)
    if k>1: v.cil(cx,cy,5,4,DEK,b,GEEL5)
def koningsvlinder(): return wagen(7,lambda v,w,d:vlinder(v,w,d,HERA,k=1.78,hel=.42),MAGR,KALK,d=40,h=42)
# ---- schotten: de scheiding van de opstelvakken; cellen (x,y) in een kader van w x h cellen
def schot(cel,w,h,R=TURK):
    """laag houten schot met een wit bovenblad; valt binnen zijn cellen, met gouden knoppen op de uiteinden en hoeken"""
    v=V(w*16,h*16,16); C_=set(cel); buur=lambda x,y:[(a,c) for a,c in ((1,0),(-1,0),(0,1),(0,-1)) if (x+a,y+c) in C_]
    def st(q): z=rij(q.z); u=rij(q.x-1)%8; t=q.nz>.6; return np.where(t,0,np.where(z>6,.2,np.where((u==7)|(z==6),1,np.where(u==0,-.7,0)))),[KALK,R],np.where(t|(z>6),0,1)
    for x,y in cel:
        X,Y=x*16,y*16; b=buur(x,y); l,r=(-1,0) in b,(1,0) in b
        if not l and (r or not b):                              # een rij cellen is één plank, anders geeft elke naad een vlekje
            e=x
            while (e+1,y) in C_: e+=1
            hk=lambda a:any((a,y+t) in C_ for t in (-1,1)); v.doos(X+(6 if hk(x) else 2),e*16+(10 if hk(e) else 14),Y+10,Y+14,0,9,R,st)
        if (0,-1) in b: v.doos(X+6,X+10,Y,Y+14,0,9,R,st)
        if (0,1) in b: v.doos(X+6,X+10,Y+10,Y+16,0,9,R,st)
    for x,y in cel:
        b=buur(x,y)
        if len(b)==2 and (b[0][0]+b[1][0],b[0][1]+b[1][1])==(0,0): continue
        px,py=x*16+(4 if b==[(1,0)] else 12 if b==[(-1,0)] else 8),y*16+(12); v.doos(px-2.5,px+2.5,py-2.5,py+2.5,0,10,KALK); v.bol(px,py,11.6,2.4,2,2.2,GEEL5)
    o=af(v); c=C(w*16,o.h); c.at(o,-1,0); return c
def teken(n,i,j):
    """de drie tekens van de trommels: 0 punt, 1 ruit, 2 zigzag"""
    return math.hypot(i,j)<2.6 if n==0 else 1.2<abs(i)+abs(j)<3.8 if n==1 else abs(j-(abs(((i+8)%4)-1.5)*1.6-1.2))<1.0 and abs(i)<4.4
def schijf(R,n):
    """rond trommelvel met een dikke rand: het teken bij een doorgang"""
    c=C(15,17)
    for y in range(17):
        for x in range(15):
            i,j=x-7,y-7; d=math.hypot(i,j); e=math.hypot(i,j-2.4)
            if e<7.3 or d<7.3: c.p(x,y,LIJN)
            if e<6.4: c.p(x,y,R[3] if x%3 else R[2])
            if d<6.4: c.p(x,y,(R[0] if i+j<-2 else R[1]) if d>4.9 else R[3] if teken(n,i,j) else KALK[0] if i+j<3 else KALK[1])
    return c
def poortje(R,n):
    """dicht deurtje in het schot: gestreepte slagboom met het teken van zijn trommels"""
    v=V(18,16,15); v.doos(0,18,10,14,1,9,R,lambda q:(np.zeros(len(q.x)),[R,KALK],np.where(rij(q.x-1+np.where(q.nz>.6,9,q.z))//3%2==0,0,1))); o=af(v); c=C(16,24); c.at(o,-2,c.h-o.h); s=schijf(R,n); c.at(s,1,7); return c
# ---- vloer en doorgangen
def vloertrom(R,n,in_):
    """trommel in de vloer, precies één cel: staat hij, dan zie je de zijkant; ingetrapt ligt het vel gelijk met de vloer en licht het op"""
    c=C(16,16); h=1 if in_ else 5; b=10.4                       # b = midden van de onderrand
    for y in range(16):
        for x in range(16):
            i=(x-7.5)/7.9
            if abs(i)<1 and b-h-5.2*math.sqrt(1-i*i)<=y<=b+5.2*math.sqrt(1-i*i): c.p(x,y,LIJN)
    for y in range(16):
        for x in range(16):
            i=(x-7.5)/6.9
            if abs(i)>=1: continue
            s=4.4*math.sqrt(1-i*i); t=b-h
            if t<y<=b+s: c.p(x,y,R[1] if x<5 else R[2] if x<11 else R[3])
            if not in_ and t+s<y<=b+s and (x+(1 if y>b+s-2 else 0))%4==0: c.p(x,y,KALK[1])
            j=(y-t)/4.4
            if i*i+j*j<=1:
                e=i*i+j*j; k=(R[0] if x+y<13 else R[1]) if e>.62 else (GEEL5[0] if in_ else KALK[0]) if x+y<15 else (GEEL5[1] if in_ else KALK[1])
                if e<.62 and teken(n,(x-7.5)*1.15,(y-t)*1.5): k=R[3]
                c.p(x,y,k)
    return c
def gordijn(R,n,open_,h=28):
    """doorgang in de wand: dikke gouden boog, een doek in plooien en het teken van zijn trommels; open: het doek hangt opzij"""
    c=C(24,h+4); boog=lambda y,k,t:k if y>t+k else int(math.sqrt(max(0,k*k-(t+k-y)**2)))
    for y in range(h+4):
        k=boog(y,12,0); 
        if k: c.r(12-k,y,11+k,y,LIJN)
        k=boog(y,11,1)
        if k: c.r(12-k,y,11+k,y,GOUD[1]); c.p(12-k,y,GOUD[0]); c.p(11+k,y,GOUD[2]); y<5 and c.r(12-k+1,y,10+k,y,GOUD[0])
        k=boog(y,8,4)
        if k: c.r(12-k,y,11+k,y,GOUD[3])
        k=boog(y,7,5)
        for x in range(12-k,12+k):
            u=(x-5)
            if open_:
                p=x<12-k+max(1,3-abs(y-13)//5) or x>=12+k-max(1,3-abs(y-13)//5); q=ZW[4] if y<14 else ZW[3] if y<20 else ZW[2] if y<24 else VLOER_[3] if y<29 else VLOER_[2]; q=(R[1] if x%2 else R[2]) if p and y<h else q
            else: s=u//3%2; q=(R,KALK)[s]; q=q[3 if y<8 else (0,1,2)[u%3]]; q=q if y<h+1 else R[3]
            c.p(x,y,q)
    if not open_: c.at(schijf(R,n),4,9)
    return c
def deurtje(R=TURK):
    """deur achterom: kozijn, verdiepte panelen en een drempel; pijl boven de klink"""
    c=C(18,31); c.r(0,0,17,30,LIJN); c.r(1,1,16,30,HOUT[1]); c.r(1,1,16,1,HOUT[0]); c.r(1,1,1,30,HOUT[0]); c.r(16,2,16,30,HOUT[2]); c.r(3,3,14,29,LIJN); c.r(4,4,13,28,R[1]); c.r(4,4,13,5,R[3]); c.r(4,6,4,28,R[2])
    c.r(5,7,12,14,GEEL5[3]); c.r(5,7,12,13,GEEL5[1]); c.r(5,7,12,7,GEEL5[0]); c.r(6,10,8,10,LIJN); [c.r(9+i,8+i,9+i,12-i,LIJN) for i in range(3)]
    c.r(5,17,12,26,R[2]); c.r(6,18,12,26,R[0]); c.r(6,18,11,25,R[1]); c.r(11,16,12,17,GOUD[0]); c.r(3,29,14,30,HOUT[2]); return c
def bel16():
    """blauw bordje met een rond pijltje op een voet: laat de stoet los en begint de zaal opnieuw"""
    v=V(12,8,11); v.doos(1,11,1,7,0,2,HOUT); v.doos(0,12,3,5.5,2,11,HERA); c=af(v); y=c.h-10; 
    for b,l in enumerate(('..####.#','.#....##','#....###','#.......','#......#','.#....#.','..####..')):
        for a,t in enumerate(l): t=='#' and c.p(3+a,y+b-4,WIT)
    return c
def bloempot(K=GEEL5):
    v=V(12,9,14); v.draai(6,5,lambda z:3.8+z*.2,0,6,TURK,plat=.7); 
    for x,y,z in ((3.4,5,8),(8.6,5,8),(6,6,8.5),(6,3,10)): v.bol(x,y,z,3,2.4,2.8,BLAD)
    for x,y,z in ((3,6.4,9.6),(9,6.4,9.4),(6,5,12)): v.bol(x,y,z,1.7,1.3,1.6,K,schaduw=False)
    return af(v)
def verftafel():
    """werktafel met drie blikken verf en een kwast, naast de wagen die nog nat is"""
    op=[]
    for R in (MAGR,GEEL5,GRN): v=V(7,5,6); v.cil(3.5,2.6,3.2,2.2,0,6,KALK,lambda q,R=R:(np.zeros(len(q.x)),[KALK,R],np.where((q.nz>.6)|(rij(q.z)==4)|((rij(q.z)==3)&(rij(q.x)%3==0)),1,0))); op.append(v.af(LIJN))
    k=C(9,4); k.r(0,1,4,2,HOUT[1]); k.r(5,0,8,3,TURK[1]); k.r(5,0,8,0,TURK[0]); k.outline(LIJN); return bovenop(tafel(2),(op[0],1,12),(op[1],10,9),(op[2],19,12))
def zuil6():
    """zuil met Poké Ball: het motief van de poort buiten, in Bug-groen"""
    v=V(14,10,30); v.doos(0,14,0,10,0,3,KALK); v.cil(7,5,5,3.6,3,16,KALK,lambda q:np.where(q.nz>.6,0,.5+(rij(q.x)%4==0)*.9)); v.doos(1,13,.5,9.5,16,18.5,BLAD,lambda q:np.where(q.nz>.6,0,1)); o=af(v); c=C(16,o.h); c.at(o,0,0); X,Y=8,7
    for y in range(15):
        for x in range(16):
            q=math.hypot(x-7.5,y-6.5); m=math.hypot(x-7.5,y-7)
            if q<7: c.p(x,y,LIJN if q>6 or abs(y-7)<1 or m<2.8 else (ROOD if y<7 else KALK)[0 if x+y<10 else 1 if x+y<17 else 2])
            if m<1.7: c.p(x,y,KALK[0])
    return c
if __name__=='__main__':
    import sys
    L=[wagen(5,rups,MAGR,GEEL5),wagen(4,rups,MAGR,GEEL5),wagen(4,vlinder,HERA,GEEL5),wagen(4,kever(),GEEL5,ROOD),wagen(3,kever(HERA),KALK,HERA),wagen(3,rups,TURK,KALK),wagen(2,bij,TURK,MAGR),wagen(2,bloemen,GRN,KALK),koningsvlinder(),schot([(0,0),(1,0),(2,0),(3,0)],4,1),schot([(0,0),(1,0),(1,1),(1,2)],2,3),poortje(TURK,0),*[vloertrom(R,n,k) for R,n in ((ROOD,0),(HERA,1),(MAGR,2)) for k in (0,1)],gordijn(ROOD,0,0),gordijn(ROOD,0,1),gordijn(HERA,1,0),gordijn(MAGR,2,0),deurtje(),bel16(),bloempot(),zuil6(),naaimachine(),raam_(uit='zee',gord=ROOD)]
    S=C(480,250); S.r(0,0,479,249,VLOER_[1]); x=y=4; rh=0
    for o in L:
        if x+o.w>475: x=4; y+=rh+6; rh=0
        S.at(o,x,y); x+=o.w+6; rh=max(rh,o.h)
    Image.fromarray(S.a).convert('RGB').resize((1440,750),0).save(sys.argv[1])
