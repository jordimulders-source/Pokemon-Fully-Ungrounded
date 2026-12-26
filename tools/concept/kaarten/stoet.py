"""Gym 6 (Bug, Rio de Saudade): De Stoet. python3 tools/concept/kaarten/stoet.py   -> docs/concept/kaarten/gyms/zalen/stoet/
Carnavalsloods met drie zalen en de zaal van de leader op één kaart. Wie je aanspreekt, sluit achter je aan; de trommels van een poort moeten allemaal tegelijk bezet zijn.
De zalen staan hieronder als tekst (# dicht, a-f danser, 1/2 trom van poort A/B, s start); controle() bewijst op de getekende cellen dat je nooit vastloopt (stoet_zoek.cpp).
Decor: stoet_decor.py. Spelregels in de ROM: src/gym_stoet.c. In de ROM zetten: tools/grounded/maptools/gymzaal_stoet.py."""
import sys,os,subprocess,tempfile
from gymzaal import *
from stoet_decor import *
UIT=REPO+'docs/concept/kaarten/gyms/zalen/stoet/'
Z1="""######A######
####..1..####
####..1..####
......1......
.a..##.##..b.
....##.##....
.............
......s......"""
Z2="""########A####
..#####c.....
#a#####..####
#..##....####
..d##..##..1.
#.###..##.1..
..###....1.b.
.###..###....
.###..##.....
......s......"""
Z3="""#######B#####
..#.b.......a
..#..###..#..
#.#.....##.2.
#.....###.2.2
#..##.###..2.
##A##########
1.1.###.#...#
.1.####d.....
##.#..#.ef##.
#....c####...
#...######...
......s......"""
# decor per zaal: (cel linksachter, breed, diep, tekening); samen precies de dichte cellen
D1=[(0,1,4,2,lambda:vlinderwagen(64)),(9,1,4,2,lambda:rupswagen(64)),(4,4,2,2,bijwagen),(7,4,2,2,bloemwagen)]
D2=[(2,1,5,2,lambda:rupswagen(80)),(3,3,2,2,bijwagen),(9,2,4,2,lambda:lieveheers(64,32,34,HERA,GEEL5)),(7,4,2,2,bloemwagen),(2,5,3,2,lieveheers),(1,7,3,2,lambda:rupswagen(48)),(6,7,2,2,lambda:lieveheers(32,32,30,OKER,ROOD)),
    (8,7,1,1,surdo),(0,2,1,1,drums),(0,3,1,1,lambda:surdo(MAGR)),(0,5,1,1,confettiton)]
D3=[(2,1,1,1,drums),(2,2,1,1,confettiton),(2,3,1,1,lambda:surdo(TURK)),(5,2,3,1,lambda:drumrij(48)),(10,2,1,1,lambda:drums(GEEL5,MAGR)),(8,3,2,1,kledingrek),(6,4,3,2,lieveheers),(3,5,2,1,lambda:drumrij(32)),(0,3,1,1,box),(0,4,1,1,lambda:drums(HERA,GEEL5)),(0,5,1,1,kistje),
    (4,7,3,2,lambda:lieveheers(48,32,30,GEEL5,HERA)),(3,8,1,1,confettiton),(3,9,1,1,lambda:surdo(ROOD)),(8,7,1,1,lambda:drums(TURK,ROOD)),(12,7,1,1,box),(0,9,1,1,kistje),(1,9,1,1,lambda:kistje(TURK,7)),(0,10,1,1,lambda:drums(MAGR,TURK)),(0,11,1,1,kistje),(6,9,1,1,confettiton),(6,10,4,2,lambda:rupswagen(64)),(4,11,2,1,lambda:drumrij(32)),(10,9,2,1,kledingrek)]
ZALEN=[dict(t=Z1,x=0,y=21,decor=D1,kleur=[(ROOD,0)]),dict(t=Z2,x=0,y=0,decor=D2,kleur=[(HERA,1)]),dict(t=Z3,x=23,y=0,decor=D3,kleur=[(TURK,0),(MAGR,2)])]
SPELERS=['bug_catcher twin','sailor beauty fat_man lass','artist woman_5 expert_m tuber_f boy_1 picnicker']
B=13                                                             # binnenbreedte; (x,y) = hoek van de bovenrand. rij y: dak, y+1 en y+2: wand (tekstrij 0 = y+2), daarna de vloer
for q in ZALEN: q['t']=q['t'].split('\n'); q['h']=len(q['t'])+3   # dak, extra wandrij, tekst, onderrand
HAL=dict(x=23,y=21,h=14); W,H=38,36
VL2=hx('f8d8d8','f0b8c0','e0a0b0','b87890','804868')
def vloertex():
    """brede planken met verspringende naden"""
    t=np.ones((32,32),int)
    for j in range(4):
        y=j*8; t[y+7]=3; t[y]=0; x=(j*12+4)%32; t[y:y+7,x]=3; t[y:y+7,(x+1)%32]=0
        for a,b,n in ((x+6,3,5),(x+15,5,7),(x+23,2,4)): t[y+b,[(a+i)%32 for i in range(n)]]=2
    return t
VT=vloertex(); RUIT=np.array([[0 if (x//8+y//8)%2 else 1 for x in range(16)] for y in range(16)]); RUIT[7::8]=np.where(RUIT[7::8]==0,1,2); 
def daktex():
    t=np.ones((16,16),int); t[0]=0; t[7]=2; t[8]=0; t[15]=2; t[1:7,3]=2; t[9:15,11]=2; return t
def wandtex(h):
    """houten wand: balk bovenaan, witte planken, gekleurde lambrisering; twee kleurreeksen"""
    t=np.ones((h,32),int); k=np.zeros((h,32),int); t[:,7::8]=2; t[:,0::8]=0
    t[:5]=1; k[:5]=1; t[0]=0; t[4]=3; t[5:8]=2
    l=h-13; k[l:]=2; t[l]=0; t[l+1]=1; t[l+2]=3; t[l+3:]=1; t[l+3:,7::8]=2; t[l+3:,0::8]=0; t[h-2]=3; t[h-1]=4; return t,k
def teken():
    K=Zaal(W,H,2,'stoet'); vl=np.zeros((H,W),int); rand=np.zeros((H,W),bool); wh=np.zeros((H,W),int); D=dict(dansers=[],trommels=[],poorten=[],deuren=[],matten=[],bellen=[],borden=[]); r=random.Random(5)
    for z,q in enumerate(ZALEN):
        x0,y0=q['x'],q['y']; rand[y0:y0+q['h'],x0:x0+B+2]=True; vl[y0+3:y0+q['h']-1,x0+1:x0+B+1]=1; wh[y0+1:y0+3,x0+1:x0+B+1]=2
    x0,y0=HAL['x'],HAL['y']; rand[y0:y0+HAL['h'],x0:x0+B+2]=True; vl[y0+4:y0+HAL['h']-1,x0+1:x0+B+1]=2; wh[y0+1:y0+4,x0+1:x0+B+1]=3; mats=[(q['x']+1+6,q['y']+q['h']-1) for q in ZALEN]+[(x0+7,y0+HAL['h']-1)]
    for x,y in mats: vl[y,x]=1
    dak=rand&(vl==0)&(wh==0)
    vrij=vl>0; px=lambda m:np.kron(m,np.ones((P,P),bool))
    for k in (0,1):
        g=K.g[k]; K.dicht[k]=~vrij; K.tex(k,px(vl==1),VT,VLOER_); K.tex(k,px(vl==2),VT,VL2); K.tex(k,px(dak),daktex(),HERA)
        for n in (2,3):                                         # wanden
            t,s=wandtex(n*P); m=px(wh==n); y1=np.zeros(m.shape,int); lv=np.zeros(m.shape[1],int)
            for y in range(m.shape[0]): lv=np.where(m[y],lv+1,0); y1[y]=lv
            for i,R in enumerate((KALK,HERA,TURK if n==2 else MAGR)): w=m&(s[np.clip(y1-1,0,n*P-1),K.xx%32]==i); g.a[w,:3]=np.array(R,np.uint8)[t[np.clip(y1-1,0,n*P-1),K.xx%32]][w]; g.a[w,3]=255
        d=px(dak); u=~(np.roll(d,1,0)&np.roll(d,-1,0)&np.roll(d,1,1)&np.roll(d,-1,1)); g.a[d&u,:3]=ZW[4]
        m=px(vrij); s=np.zeros_like(m)                          # schaduw onder de wanden
        for dy in range(1,6): s|=np.roll(px(wh>0),dy,0)&m
        for R in (VLOER_,VL2):
            for i in (0,1,2): w=s&(g.a[...,:3]==np.array(R[i],np.uint8)).all(-1); g.a[w,:3]=R[min(3,i+1)]
    def schaduw(x,y,b,d,h=3):
        for k in (0,1): K.g[k].shade(x*P+2,y*P+4,(x+b)*P+h,(y+d)*P+1,[VLOER_,VL2])
    def alle(o,x,y,dx=0,dy=0): [K.ding(k,o,x,y,dx,dy) for k in (0,1)]
    def grond(o,X,Y): [K.g[k].at(o,X,Y) for k in (0,1)]
    groep=0
    for z,q in enumerate(ZALEN):
        x0,y0=q['x']+1,q['y']+2; T=q['t']; dekt=set()           # tekstcel (c,r) -> kaartcel (x0+c,y0+r)
        for c,rr,b,d,f in q['decor']:
            schaduw(x0+c,y0+rr,b,d); o=f(); [K.ob[k].append(((y0+rr+d)*P,(x0+c)*P+b*P//2-o.w//2,(y0+rr+d)*P-o.h,o)) for k in (0,1)]; cs={(c+i,rr+j) for i in range(b) for j in range(d)}; assert not cs&dekt,(z,cs&dekt); dekt|=cs
        hek_=[r_ for r_ in range(1,len(T)) if T[r_].count('#')==12]; dekt|={(c,r_) for r_ in hek_ for c in range(B)}
        for r_ in range(1,len(T)):
            for c,ch in enumerate(T[r_]):
                x,y=x0+c,y0+r_
                if (ch=='#')!=((c,r_) in dekt) and not(r_ in hek_): raise SystemExit(f'zaal {z+1}: decor klopt niet op {c},{r_}')
                if ch=='#': K.dicht[:,y,x]=True
                if ch in 'abcdef': D['dansers'].append(dict(zaal=z,plek=(x,y),gfx=SPELERS[z].split()[ord(ch)-97]))
                if ch in '12':
                    g_=groep+int(ch)-1; n=len(D['trommels']); D['trommels'].append(dict(groep=g_,plek=(x,y))); K.eigenaar[y,x]=n; R,t=q['kleur'][int(ch)-1]; [K.g[k].at(vloertrom(R,t,k),x*P,y*P) for k in (0,1)]
                if ch=='s': assert (x,y+1)==mats[z]
        for i,(R,t) in enumerate(q['kleur']):
            for r_ in range(len(T)):
                c=T[r_].find('AB'[i])
                if c<0: continue
                x,y=x0+c,y0+r_; e=100+groep+i
                if r_==0:                                       # doek in de wand
                    D['poorten'].append(dict(groep=groep+i,zaal=z,plek=(x,y),deur=1)); K.dicht[0,y,x]=True; K.dicht[1,y,x]=False; K.eigenaar[y-1:y+1,x]=e; K.gedrag[y,x]=MBN['MB_NON_ANIMATED_DOOR']; D['deuren'].append((x,y)); [K.g[k].at(gordijn(R,t,k,30),x*P-4,y*P+P-34) for k in (0,1)]
                else:                                           # doorgang in het hek
                    D['poorten'].append(dict(groep=groep+i,zaal=z,plek=(x,y),deur=0)); K.dicht[0,y,x]=True; K.dicht[1,y,x]=False; K.eigenaar[y-1:y+1,x]=e
                    for a,b in ((0,c),(c+1,B)): o=hek((b-a)*P,a); alle(o,x0+a,y,(b-a-1)*8,-2); schaduw(x0+a,y,b-a,1,0)
                    K.ding(0,poortje(R,t),x,y,0,-2)
        groep+=len(q['kleur']); x,y=mats[z]; D['matten'].append((x,y)); D['bellen'].append((x+1,y)); K.dicht[:,y,x+1]=True; alle(bel16(),x+1,y,0,-3)
    K.poort_uit=groep
    # ---- zaal van de leader
    x0,y0=HAL['x']+1,HAL['y']; cx=x0+6; x,y=mats[3]; D['matten'].append((x,y))
    X,Y=(cx-2)*P,(y0+7)*P
    for k in (0,1):
        c=K.g[k]; c.r(X-5,Y,X+84,Y+39,ZW[4]); c.r(X-4,Y+1,X+83,Y+31,KALK[1]); c.r(X-4,Y+1,X+83,Y+2,KALK[0]); c.r(X-4,Y+32,X+83,Y+38,KALK[3])
        for i in range(0,88,8): c.r(X-4+i,Y+33,X-4+i+3,Y+37,MAGR[1])
        c.r(X-4,Y+32,X+83,Y+32,GOUD[1]); c.r(X+2,Y+5,X+77,Y+28,ROOD[4]); c.r(X+3,Y+6,X+76,Y+27,BLAD[1]); weave(c,X+4,Y+6,72,ROOD); weave(c,X+4,Y+22,72,ROOD); gymschild(c,X+40,Y+17,BLAD,t_kever,12)
        for a in range(cx-3,cx+4): K.dicht[k][y0+4:y0+7,a]=True
        for a in (cx-3,cx+3): K.dicht[k][y0+7,a]=True
    alle(vlinderdoek(),cx,y0+6,0,6)
    for a in (cx-3,cx+3): alle(zuil6(),a,y0+7)
    for c,rr,b,d,f in ((0,9,3,2,lambda:rupswagen(48)),(10,9,3,2,lieveheers),(0,4,1,1,box),(12,4,1,1,box),(1,4,1,1,drums),(0,5,1,1,lambda:drums(GEEL5,TURK)),(12,5,1,1,lambda:drums(TURK,GEEL5)),(0,11,2,1,lambda:drumrij(32)),(11,11,2,1,lambda:drumrij(32,(GEEL5,HERA,ROOD))),(0,12,1,1,confettiton),(12,12,1,1,confettiton)):
        o=f(); schaduw(x0+c,y0+rr,b,d); [K.ob[k].append(((y0+rr+d)*P,(x0+c)*P+b*P//2-o.w//2,(y0+rr+d)*P-o.h,o)) for k in (0,1)]; K.dicht[:,y0+rr:y0+rr+d,x0+c:x0+c+b]=True
    D['leader']=(cx,y0+8)
    # ---- matten, ingang en deur achterom
    for i,(x,y) in enumerate(mats):
        X,Y=x*P,y*P; K.gedrag[y,x]=MBN['MB_SOUTH_ARROW_WARP']
        for k in (0,1): c=K.g[k]; c.r(X,Y,X+15,Y+15,ROOD[4]); c.r(X+1,Y,X+14,Y+14,ROOD[1]); weave(c,X,Y+4,16,ROOD)
    x0,y0=ZALEN[0]['x']+1,ZALEN[0]['y']+2; D['ingang']=(x0+4,y0); D['ingang_voor']=(x0+4,y0+1); grond(bordkast(),D['ingang'][0]*P,y0*P+P-31)
    ux,uy=HAL['x']+1+10,HAL['y']+3; D['uitgang']=(ux,uy); D['uitgang_voor']=(ux,uy+1); grond(bordkast(),ux*P,uy*P+P-31)
    D['start']=[(x,y-1) for x,y in mats]; return K,D
def poortje(R,n):
    c=C(16,21); c.at(hek(16),0,0)
    for x in range(1,15):
        for y in range(4,18): c.p(x,y,(R if (x+y)//4%2 else KALK)[1])
    for y in range(-6,7):
        for x in range(-6,6):
            i,j=x+.5,y; d=math.hypot(i,j)
            if d<6.4: c.p(8+x,10+y,ZW[4] if d>5.4 else R[2] if (d<2.3 if n==0 else 1<abs(i)+abs(j)<3.4) else KALK[0])
    return c
def bel16():
    c=C(16,18); c.r(1,1,14,14,HOUT[4]); c.r(2,2,13,13,ROOD[1]); c.r(2,2,13,3,ROOD[0]); c.r(2,12,13,13,ROOD[2]); c.r(5,15,10,17,HOUT[4]); c.r(6,14,9,16,HOUT[1])
    for y in range(-5,6):
        for x in range(-5,6):
            d=math.hypot(x,y)
            if 2.4<d<4.6 and not(x>0 and -3<y<1): c.p(7+x,8+y,WIT)
    c.r(9,3,12,3,WIT); c.r(12,3,12,6,WIT); c.r(9,6,12,6,WIT); c.r(10,4,11,5,WIT); return c
def zuil6():
    """zuil met Poké Ball: het motief van de poort buiten, in Bug-groen"""
    c=C(16,34); c.r(2,14,13,32,STEEN[4]); c.r(3,15,12,31,STEEN[1]); c.r(3,15,4,31,STEEN[0]); c.r(10,15,12,31,STEEN[2]); c.r(1,12,14,17,STEEN[4]); c.r(2,13,13,16,STEEN[0]); c.r(1,29,14,33,STEEN[4]); c.r(2,30,13,32,STEEN[1]); c.r(3,22,12,24,BLAD[2]); c.r(3,22,12,22,BLAD[1]); kogel(c,8,12,6); return c
MENSEN=[('gym_guy',ZALEN[0]['x']+1+9,ZALEN[0]['y']+2+6,"Happy carnival! Talk to a dancer and they will join your line.|Every drum of a color has to be stepped on at the same time. The curtain does the rest.|And you cannot walk through your own line. People have tried. There was a lot of apologizing.")]
def wandversiering(K,D):
    """slingers over de hele wand, daaronder ramen, maskers en rozetten waar geen doek of deur is"""
    for z,(q,n) in enumerate([(q,2) for q in ZALEN]+[(HAL,3)]):
        x0,y0=(q['x']+1)*P,(q['y']+1)*P; bezet=[(a*P-12,a*P+28) for a,b in D['deuren']+[D['ingang'],D['uitgang']] if q['x']<a<q['x']+B+1 and q['y']<b<q['y']+5]
        if n==3: bezet.append(((q['x']+7)*P-52,(q['x']+7)*P+68))
        gat=sorted((max(0,a-x0+6),min(B*P,b-x0-6)) for a,b in bezet); vrij=[]; v=0
        for a,b in gat: vrij.append((v,a)); v=max(v,b)
        s=slinger(B*P,z,vrij=vrij+[(v,B*P)]); y1=y0+(8 if n==2 else 14)
        achter=lambda o,X:sum(int((q.a[max(0,y1-Y):max(0,y1+o.h-Y),max(0,X-x):max(0,X+o.w-x),3]>0).sum()) for _,x,Y,q in K.ob[0] if x<X+o.w and X<x+q.w and Y<y1+o.h and y1<Y+q.h)>o.w*o.h*.06
        L=[raam,lambda:masker(MAGR),raam,lambda:waaier(TURK),raam,lambda:masker(HERA,ROOD),raam,lambda:affiche()]; X=x0+6; i=z*3
        while X<x0+B*P-24:                                      # wat half achter een wagen zou verdwijnen, hangt er niet
            v=[b for a,b in bezet if a<X+24 and X<b]
            if v: X=max(v)+2; continue
            o=L[i%len(L)]()
            if achter(o,X): X+=2; continue
            i+=1; [K.g[k].at(o,X,y1) for k in (0,1)]; X+=34
        [K.g[k].at(s,x0,y0+(0 if n==2 else 3)) for k in (0,1)]
def strooisel(K,D):
    """confetti alleen naast de tonnen waar hij uit komt; overal strooien leest als vlekjes en kost een tegel per snipper"""
    tr={tuple(t['plek']) for t in D['trommels']}; ton=confettiton().a.tobytes(); V=confetti(2,7)
    for _,X,Y,o in list(K.ob[0]):
        if o.a.tobytes()!=ton: continue
        x,y=X//P,(Y+o.h)//P-1
        for a in (x+1,x-1):
            if K.dicht[1,y,a] or K.gedrag[y,a] or (a,y) in tr: continue
            [K.g[k].at(V,a*P,y*P) for k in (0,1)]; break
def feest(K,D):
    """zaal gehaald: de dansers vieren het op een plek waar alles bereikbaar blijft (weg terug voor de speler)"""
    for z in (0,1):
        q=ZALEN[z]; vrij={(x,y) for y in range(q['y']+3,q['y']+q['h']) for x in range(q['x']+1,q['x']+B+1) if not K.dicht[1,y,x]}|{D['deuren'][z]}; vrij-={(m[1],m[2]) for m in MENSEN}
        def heel(v): s=[tuple(D['matten'][z])]; g={s[0]}; [(g.add(n),s.append(n)) for x,y in s for n in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)) if n in v and n not in g]; return len(g)==len(v)
        dx,dy=D['deuren'][z]; weg=set(); 
        for d in [d for d in D['dansers'] if d['zaal']==z]:
            c=min((c for c in vrij if c[0] not in (dx,D['matten'][z][0]) and heel(vrij-{c}) and all(abs(c[0]-a)+abs(c[1]-b)>1 for a,b in weg)),key=lambda c:abs(c[0]-dx)+1.2*abs(c[1]-dy)); vrij-={c}; weg.add(c); d['feest']=c
def controle(K,D):
    """zet de getekende cellen terug in tekst en laat stoet_zoek.cpp alle standen aflopen"""
    T=[]; mens={(m[1],m[2]) for m in MENSEN}
    for z,q in enumerate(ZALEN):
        R=[]
        for y in range(q['y']+1,q['y']+q['h']):
            r=''
            for x in range(q['x'],q['x']+B+2):
                c='#' if K.dicht[1,y,x] or (x,y) in mens else '.'
                for i,d in enumerate([d for d in D['dansers'] if d['zaal']==z]):
                    if tuple(d['plek'])==(x,y): c='abcdef'[i]
                g0=min(p['groep'] for p in D['poorten'] if p['zaal']==z)
                for t in D['trommels']:
                    if tuple(t['plek'])==(x,y): c='12'[t['groep']-g0]
                for p in D['poorten']:
                    if tuple(p['plek'])==(x,y): c='AB'[p['groep']-g0]
                if (x,y)==tuple(D['matten'][z]): c='s'
                r+=c
            R.append(r)
        dx=D['deuren'][z][0]-q['x']; R[0]=R[0][:dx]+'X'+R[0][dx+1:]; T.append('\n'.join(R))
    exe=tempfile.mkdtemp()+'/zoek'; subprocess.run(['g++','-O2','-o',exe,os.path.dirname(os.path.abspath(__file__))+'/stoet_zoek.cpp'],check=True); p=subprocess.run([exe],input='\n\n'.join(T)+'\n',capture_output=True,text=True); print('\n'.join(l for l in p.stdout.split('\n') if l[:4]=='ZAAL')); assert p.returncode==0,'\n\n'.join(T)
    pad=[]
    for z,l in enumerate(l for l in p.stdout.split('\n') if l[:3]=='PAD'):
        q=ZALEN[z]; w=[tuple(map(int,s.split(','))) for s in l.split()[1:]]; pad.append([(x+q['x'],y+q['y']+1,n) for x,y,n in w][:-1]); print('zaal',z+1,'stappen',len(w)-2)
    return pad
def plaatje(im,D):
    """zaal.png: de zaal met de mensen erin, op 2x"""
    im=im.crop((0,0,W*P,H*P)).convert('RGBA'); L=[(*d['plek'],d['gfx']) for d in D['dansers']]+[(m[1],m[2],m[0]) for m in MENSEN]
    for x,y,n in sorted(L,key=lambda t:t[1]):
        s=Image.open(REPO+f'graphics/object_events/pics/people/{n}.png'); w=16; a=np.array(s.crop((0,0,w,s.height))); q=np.array(s.getpalette()[:48]).reshape(-1,3).astype(np.uint8); o=np.zeros((*a.shape,4),np.uint8); o[...,:3]=q[a%16]; o[...,3]=(a>0)*255; o=Image.fromarray(o); im.paste(o,(x*P,y*P+P-s.height),o)
    return im.convert('RGB').resize((W*P*2,H*P*2),0)
if __name__=='__main__':
    U=UIT+'data/'; os.makedirs(U,exist_ok=True); K,D=teken(); wandversiering(K,D); strooisel(K,D); pad=controle(K,D); feest(K,D); K.bouw(U); D['mensen']=MENSEN; im=K.klaar(U,**D,pad=pad); im.crop((0,0,W*P,H*P)).save(U+'stand0.png'); plaatje(im,D).save(UIT+'zaal.png')
