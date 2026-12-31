"""Gym 5, De Veelvraat (Poison, Malos Aires): een oude stokerij waar per zaal een tamme Gulpin met je meeloopt en alles heel doorslikt.
Leeg past hij door een kier, met iets erin is hij zwaar genoeg voor een drukplaat, met twee dingen erin stopt hij een gat in de vloer. Regels en bewijs (nooit vast): veelvraat_zoek.cpp; in de game: src/gym_veelvraat.c.
python3 -B tools/concept/kaarten/veelvraat.py [snel uit.png]   -> docs/concept/kaarten/gyms/zalen/veelvraat/ (zaal.png, data/) en graphics/gym_veelvraat/"""
import sys,os,subprocess,tempfile
from gymzaal import *
import gymdelen as gd, veelvraat_volume as vv, veelvraat_sprites as vs, ontdooiers_ijs as oi
from volume import UIT as LIJN
UIT=REPO+'docs/concept/kaarten/gyms/zalen/veelvraat/'; GFX=REPO+'graphics/gym_veelvraat/'
# . vloer  # muurtje  D aankleding (even dicht als een muurtje)  K kier  A-B poort  a-b drukplaat  G gat  V vat  T trainer (past ook in Gulpin)
ZALEN=[dict(kleur=0,trainers=(('sailor','LEFT'),),g=('.DD#.....#...','.DD#.....#.V.','...#.....#...','K####G######A','.............','.............','.........T...','...........DD','...a.......DD')),
       dict(kleur=1,trainers=(('hiker','DOWN'),),g=('DD...........','DD...........','############G','DDDDD#.....V.','DDDDD#.....a.','######A####K#','...........T.','DD...........','DD...........')),
       dict(kleur=0,trainers=(('beauty','DOWN'),('scientist_1','RIGHT')),g=('DD.....#DDDDD','DD.....#DDDDD','####A########','........KVab.','........#....','#######B###G#','.............','.....T.....DD','.T.........DD'))]
DECOR=[[('drup',1,1,'golf1',26),('drup',11,8,'golf2',20)],[('stapel',0,1),('drup',0,4,'limoen',2.4),('drup',2,4,'golf2',2.4),('stapel',0,8)],[('drup',0,1,'golf1',28),('drup',8,1,'golf2',24),('drup',10,1,'limoen',30),('stapel',11,8)]]
B,HZ=13,9; W=B+2; OX=1; MX=OX+6; LY=3; OY=[LY+8+3+2*(HZ+3),LY+8+3+HZ+3,LY+8+3]; FY=OY[0]+HZ+3; H=FY+5
PLASSEN=[[(4,5),(9,7),(6,1)],[(3,6),(7,3),(8,7)],[(4,3),(9,6),(3,7)]]
LEIDING=[[(40,50,14,(38,)),(120,84,30,(8,))],[(42,48,24,(8,)),(124,78,20,(60,))],[(40,50,24,(36,))]]
MENSEN=[('gym_guy',MX+2,FY+1,'')]; GULPIN=(5,8)                  # waar hij in elke zaal op je wacht
PANELEN=[('golf3',32),('golf1',16),('golf2',32),('golf3',16),('golf1',32),('golf2',16),('golf1',16),('golf3',32),('golf2',32)]
def dingen(z): return [(x,y,c) for y,r in enumerate(ZALEN[z]['g']) for x,c in enumerate(r) if c in 'VT']
def bewijs():
    """elke zaal door de zoeker: op te lossen, nergens vast, en elk vat en elke trainer is nodig"""
    d=tempfile.mkdtemp(); subprocess.run(['g++','-O2','-w','-o',d+'/z',os.path.dirname(os.path.abspath(__file__))+'/veelvraat_zoek.cpp'],check=True)
    def loop(g):
        q='\n'.join(g).replace('D','#').replace('T','V')+'\n'; o=subprocess.run([d+'/z','test','vol'],input=q,capture_output=True,text=True).stdout; assert 'TE DICHTBIJ' not in o,o; w=o.split('handelingen')[1].split(); return int(w[0]),int(w[2]),float(w[4]),w[6] if len(w)>6 else ''
    uit=[]
    for z,q in enumerate(ZALEN):
        n,st,vast,weg=loop(q['g']); assert n>0 and vast==0,('zaal',z+1,n,vast)
        for x,y,c in dingen(z): r=[list(t) for t in q['g']]; r[y][x]='.'; assert loop([''.join(t) for t in r])[0]<0,('niet nodig',z+1,x,y)
        print(f'zaal {z+1}: minstens {n} handelingen, {st} standen, nergens vast, alles nodig ({weg})'); uit.append(n)
    return uit
def teken():
    N=2; K=Zaal(W,H,N,'veelvraat'); D=dict(zalen=[]); vl=np.zeros((H,W),bool); vl[LY:LY+8,OX:OX+B]=True
    for z in range(3): vl[OY[z]:OY[z]+HZ,OX:OX+B]=True
    vl[FY:FY+3,OX+2:OX+11]=True; vl[FY+3,MX]=True; deur=np.zeros((H,W),bool)
    for y in (*OY,FY): deur[y-3:y,MX]=True
    binnen=vl|deur; px=lambda q:np.repeat(np.repeat(q,P,0),P,1); m=px(binnen); face=np.zeros((H,W),bool)
    for y in range(H-2):
        for x in range(W): face[y,x]=not binnen[y,x] and bool(vl[y+1,x] or vl[y+2,x] and not binnen[y+1,x])
    fm=px(face); top=~m&~fm; K.los=[]; VT=[vv.VL,vv.VL2,vv.VL3]
    pan=[]
    for n,b in PANELEN: pan+=[(n,i,b) for i in range(b)]
    for k in range(N):
        c=K.g[k]; a=c.a; a[m,:3]=vv.VL; a[m,3]=255
        q=m&((K.yy%16==0)|(K.xx%16==0)); a[q,:3]=vv.VL2
        for y,x in zip(*np.nonzero(binnen)):                     # hier en daar een gebarsten tegel of een spat
            if (x*7+y*13)%11==0:
                X,Y=x*P,y*P
                for i in range(5): c.p(X+4+i,Y+5+(i*i)//4,vv.VL2); c.p(X+9-i//2,Y+6+i,vv.VL2)
        for y,x in zip(*np.nonzero(face)):                       # wand: gelapte golfplaat op een voet van baksteen
            X,Y=x*P,y*P; boven=not face[y-1,x]
            for j in range(16):
                v=j if boven else j+16
                for i in range(16):
                    n,u,b=pan[(X+i-16+(y//12)*48)%len(pan)]; R=vv.W[n]
                    kl=R[(0,1,1,2)[u%4]]
                    if u==0: kl=LIJN
                    if v in(12,): kl=R[3]
                    if v==11 and u%4==1: kl=R[2]
                    if v<4: kl=(vv.KAP[0],vv.KAP[1],vv.KAP[2],LIJN)[v]
                    if v>=22:
                        w=v-22; kl=vv.BAK[1]
                        if w==0 or w==9: kl=LIJN
                        elif w==1: kl=vv.BAK[0]
                        elif w==4: kl=vv.BAK[3]
                        elif w in(2,3) and (X+i)%8==0 or w>4 and (X+i)%8==4: kl=vv.BAK[3]
                        elif w==8: kl=vv.BAK[2]
                    c.p(X+i,Y+j,kl)
        a[top]=0; d=np.full(top.shape,9); nt=~top
        for n in range(6,0,-1):
            q=nt.copy()
            for _ in range(n): q=q|np.roll(q,1,0)|np.roll(q,-1,0)|np.roll(q,1,1)|np.roll(q,-1,1)
            d[top&q]=n
        a[top&(d<9)]=(0,0,0,255)
        for n,kl in ((1,LIJN),(6,LIJN),(2,vv.KAP[2]),(3,vv.KAP[1]),(4,vv.KAP[0]),(5,vv.KAP[1])): a[d==n,:3]=kl
        K.dicht[k]=~binnen
    VA=[np.array(v,np.uint8) for v in VT]
    def schaduw(k,q):
        a=K.g[k].a; o=a[...,:3].copy(); a[q&(o==VA[1]).all(-1),:3]=VA[2]; a[q&(o==VA[0]).all(-1),:3]=VA[1]
    def slag(k,o,X,Y,d):
        q=np.flatnonzero((o.a[-6:,:,3]>0).any(0)); s=np.zeros((H*P,W*P),bool); s[max(0,Y-d+2):Y+2,X+q[0]+2:X+q[-1]+4]=True; schaduw(k,s&m)
    def neer(k,o,x,y,dx=0,dy=0,d=10,naam='',sch=True):
        o.naam=naam; K.ding(k,o,x,y,dx,dy); sch and slag(k,o,x*P+8-o.w//2+dx,y*P+P+dy,d)
    def staat(o,x,y,w=1,h=1,dy=0,dx=0,naam=''):
        for k in range(N): neer(k,o,x,y,dx=(w-1)*8+dx,dy=dy,naam=naam); K.dicht[k][y-h+1:y+1,x:x+w]=True
    def hang(o,x,y,naam):
        o.naam=naam
        for k in range(N): K.g[k].at(o,x,y); K.los.append((k,o,x,y))
    for k in range(N):
        w=fm|top; s=np.zeros_like(w)
        for i in range(1,6): s|=np.roll(fm,i,0)
        for i in range(1,4): s|=np.roll(w,i,1)
        schaduw(k,s&m)
        for y in (OY[2]-3,OY[1]-3,OY[0]-3,FY-3):                # doorgang met stalen stijlen
            c=K.g[k]; X,Y=MX*P,y*P
            for x_ in (X-3,X+16): c.r(x_-1,Y+2,x_+3,Y+47,LIJN); c.r(x_,Y+2,x_+2,Y+46,vv.KAP[1]); c.r(x_,Y+2,x_,Y+46,vv.KAP[0]); c.r(x_+2,Y+2,x_+2,Y+46,vv.KAP[2])
    for z,l in enumerate(PLASSEN):
        for n,(x,y) in enumerate(l):
            for k in range(N): K.g[k].at(vv.plas(n+z),(OX+x)*P+3,(OY[z]+y)*P+2)
    for z,l in enumerate(LEIDING):
        for x,w,mt,af in l: hang(vv.leiding(w,mt,af),OX*P+x,OY[z]*P-28,'leiding')
    hang(vv.leiding(76,60,(6,)),OX*P+4,LY*P-28,'leiding')
    grp=0
    for z,q in enumerate(ZALEN):
        o=OY[z]; g=q['g']; zij=lambda x,y:cel(x,y)=='K' and cel(x,y-1)=='#'; cel=lambda x,y:g[y][x] if 0<=x<B and 0<=y<HZ else '#'; wand=lambda x,y:cel(x,y) in '#K'
        info=dict(y0=o,g=''.join(g),kleur=q['kleur'],trainers=[list(t) for t in q['trainers']],groep={})
        for y in range(HZ):
            for x in range(B):
                t=g[y][x]; X,Y=OX+x,o+y
                if t in 'ABabG':
                    info['groep'][t]=grp
                    for k in range(N): K.eigenaar[Y-(t in 'ABG'):Y+1,X]=grp
                    grp+=1
        for k in range(N):
            c=K.g[k]
            for y in range(HZ):
                for x in range(B):
                    t=g[y][x]; X,Y=OX+x,o+y; p=q['kleur']+'AB'.find(t.upper())
                    if t in '#K':
                        K.dicht[k][Y,X]=True; bu=[y>0 and wand(x,y-1),y<HZ-1 and wand(x,y+1) and not zij(x,y+1),x==0 or wand(x-1,y),x==B-1 or wand(x+1,y)]; hor=cel(x-1,y) in '#' and cel(x+1,y) in '#' and not wand(x,y-1)
                        neer(k,vv.muurtje(*bu,kier=None if t=='#' else 'v' if hor else 'h'),X,Y,naam='muurtje',d=5)
                    if t in 'AB': K.dicht[k][Y,X]=not k; b=vv.poort(p,not k); neer(k,b,X,Y,naam='poort',d=8) if not k else c.at(b,X*P+8-b.w//2,Y*P+16-b.h)
                    if t in 'ab': b=vv.plaat(p,bool(k)); c.at(b,X*P+8-b.w//2,Y*P+16-b.h)
                    if t=='G': K.dicht[k][Y,X]=not k; b=vv.gat(k); c.at(b,X*P,Y*P-4)
                    if t=='D': K.dicht[k][Y,X]=True
        for s in DECOR[z]:
            b=vv.vaatjes() if s[0]=='stapel' else vv.grootvat(s[3],s[4],14.5,(s[1]+z)%2 if s[4]>9 else -1)
            for k in range(N): neer(k,b,OX+s[1],o+s[2],dx=8,dy=(-9 if s[0]=='stapel' or s[4]>9 else -8) if cel(s[1],s[2]+1) in '#K' else -1,naam=s[0])
        info['dingen']=[[x,y,c_] for x,y,c_ in dingen(z)]; D['zalen'].append(info)
    # leaderzaal: de grote stookketel
    gr=vv.distilleer(); PY=LY+4
    for k in range(N): neer(k,gr,MX,LY+2,dx=4,naam='stookketel')
    K.dicht[:,LY:LY+3,MX-2:MX+3]=True
    for k in range(N):
        s=np.zeros((H*P,W*P),bool); s[PY*P+4:PY*P+43,(MX-2)*P+3:(MX+3)*P+4]=True; schaduw(k,s); K.g[k].at(gd.podium(PAARS,t_gif),(MX-2)*P,PY*P); K.g[k].at(gd.mat(),MX*P,(FY+2)*P+16)
    for x in (MX-3,MX+3): staat(gd.zuil(PAARS),x,PY+1,naam='zuil')
    staat(vv.grootvat('golf1',28,14.5,1),OX,LY+2,2,2,naam='vat'); staat(vv.grootvat('limoen',22,14.5,0),OX,LY+7,2,2,naam='vat',dy=-2); staat(vv.vaatjes(),OX+11,LY+7,2,2,naam='stapel',dy=-2)
    staat(vv.vaatjes(),OX+2,FY+1,2,2,naam='stapel',dy=-2); staat(vv.grootvat('golf2',24,14.5,1),OX+9,FY+2,2,2,naam='vat',dy=-2)
    D['leader']=(MX,PY+1); D['mat']=(MX,FY+3); K.gedrag[FY+3,MX]=MBN['MB_SOUTH_ARROW_WARP']
    L=vv.lift(False); hang(L,(OX+8)*P+8-L.w//2,(FY-2)*P+32-L.h,'lift'); D['lift_in']=(OX+8,FY-1); L=vv.lift(True); hang(L,(OX+10)*P+8-L.w//2,(LY-2)*P+32-L.h,'lift'); D['lift_uit']=(OX+10,LY-1)
    D['podium']=((MX-2)*P,PY*P,80,40); D['mensen']=[list(m_) for m_ in MENSEN]; D['gulpin']=list(GULPIN); return K,D
def pop(naam): im=Image.open(REPO+oi.MENS%naam); return np.array(im.crop((0,0,16,32)).convert('RGBA'))*(np.array(im.crop((0,0,16,32)))>0)[...,None]
def vatje(): o=np.zeros((16,16,4),np.uint8); o[1:15,2:14]=vs.vat(); o[(o[...,3]>0)&(o[...,:3].sum(-1)<60),:3]=LIJN; return o
def poppen(K,D):
    L=[]
    for z,q in enumerate(ZALEN):
        n=0
        for x,y,c in dingen(z):
            if c=='V': L.append(('vat',vatje(),(OX+x)*P,(OY[z]+y)*P))
            else: L.append(('trainer',pop(q['trainers'][n][0]),(OX+x)*P,(OY[z]+y)*P-16)); n+=1
        L.append(('gulpin',vs.echt('gulpin',0),(OX+GULPIN[0])*P-8,(OY[z]+GULPIN[1])*P-16))
    for n,x,y,_ in MENSEN: L.append((n,pop(n),x*P,y*P-16))
    return L
def controle(K,D):
    """de tegels moeten precies de regels van de zoeker volgen"""
    for z,q in enumerate(ZALEN):
        for y in range(HZ):
            for x in range(B):
                t=q['g'][y][x]
                for k in (0,1): assert bool(K.dicht[k][OY[z]+y,OX+x])==(t in '#DK' or t in 'ABG' and not k),('tegel en regel verschillen',z,x,y,t,k)
def overlap(K,D):
    """bewijst op getekende pixels dat voorwerpen en figuren elkaar niet raken; muurtjes, kieren en poorten horen aan elkaar vast"""
    fout=[]; X,Y,w,h=D['podium']; MU={'muurtje','poort'}
    T=[(o.naam,o.a,x,y) for _,x,y,o in K.ob[0]]+[(o.naam,o.a,x,y) for q,o,x,y in K.los if q==0]+poppen(K,D)+[('podium',np.full((h,w,4),255,np.uint8),X,Y)]; M=[]
    for n,a,x,y in T: m=np.zeros((H*P,W*P),bool); q=a[...,3]>0; m[y:y+len(q),x:x+a.shape[1]]=q; M.append(m)
    for i in range(len(T)):
        for j in range(i):
            n=int((M[i]&M[j]).sum())
            if n and not {T[i][0],T[j][0]}<=MU and {T[i][0],T[j][0]}!={'trainer','muurtje'}: fout.append((T[i][0],T[j][0],T[i][2]//P,T[i][3]//P,n))
    print('overlap:',len(fout),*fout,sep='\n  ' if fout else ' '); return fout
def randcellen(K,D):
    """voorwerpen steken over hun cel heen: buurcellen die mee veranderen horen bij dezelfde groep"""
    B_=[C(W*P,H*P) for _ in range(2)]; oud=K.eigenaar.copy()
    for k in (0,1): [B_[k].at(o,x,y) for v,x,y,o in sorted(K.ob[k],key=lambda t:t[0])]
    d=((K.g[0].a!=K.g[1].a)|(B_[0].a!=B_[1].a)).any(-1).reshape(H,P,W,P).any((1,3))
    for y,x in zip(*np.nonzero(d&(oud<0))):
        e=[int(oud[y+j,x+i]) for i,j in ((0,1),(0,2),(-1,0),(-1,1),(0,-1),(-1,-1)) if 0<=y+j<H and 0<=x+i<W and oud[y+j,x+i]>=0]; assert e,('welke groep?',x,y); K.eigenaar[y,x]=e[0]
def plaat(K,D,a):
    im=Image.fromarray(a[:H*P]).convert('RGBA')
    for n,b,x,y in sorted(poppen(K,D),key=lambda t:t[3]+len(t[1])): v=Image.fromarray(b.astype(np.uint8)); im.paste(v,(x,y),v)
    return im.convert('RGB')
def sprites():
    """graphics/gym_veelvraat/gulpin.png: per maat (leeg, 1, 2) zes beelden zoals een gewone meeloper, daarna vijf beelden van het happen; vat.png"""
    os.makedirs(GFX,exist_ok=True); E=[vs.echt('gulpin',k) for k in range(6)]; voet=max(np.flatnonzero(e[...,3].any(1))[-1] for e in E); L=list(E)
    def in32(o):
        ys=np.flatnonzero(o[...,3].any(1)); xs=np.flatnonzero(o[...,3].any(0)); u=np.zeros((32,32,4),np.uint8); dy=voet-ys[-1]; q=o[ys[0]:ys[-1]+1]; b=xs[-1]-xs[0]+1; dx=max(-xs[0],min(32-xs[-1]-1,16-20)); assert len(q)<=voet+1 and b<=32,(len(q),b)
        u[voet+1-len(q):voet+1,xs[0]+dx:xs[-1]+1+dx]=q[:,xs[0]:xs[-1]+1]; return u
    for w,h in (vs.M1,vs.M2):
        for kant in ('voor','achter','zij'): L+=[in32(vs.lijf(w,h,kant)),in32(vs.lijf(min(w+2,30),h-1,kant,wip=1))]
    L+=[in32(vs.lijf(20,18,mond=.5)),in32(vs.lijf(26,24,mond=1)),in32(vs.lijf(27,25)),in32(vs.lijf(28,16)),in32(vs.lijf(22,20))]
    def bewaar(beeld,naam):
        a=np.hstack(beeld); kl=sorted({tuple(int(v) for v in p[:3]) for p in a[a[...,3]>0]}); assert len(kl)<16,len(kl); t=np.zeros(a.shape[:2],np.uint8)
        for i,q in enumerate(kl): t[(a[...,3]>0)&(a[...,:3]==q).all(-1)]=i+1
        im=Image.fromarray(t,'P'); im.putpalette(sum(([*q] for q in [(0,176,232)]+kl),[])+[0]*(48-3*len(kl)-3)); im.save(GFX+naam)
    bewaar(L,'gulpin.png'); bewaar([vatje()],'vat.png'); return len(L)
if __name__=='__main__':
    U=UIT+'data/'; os.makedirs(U,exist_ok=True); K,D=teken(); randcellen(K,D); controle(K,D); overlap(K,D)
    if sys.argv[1:2]==['snel']:
        for k in range(K.n): [K.g[k].at(o,x,y) for v,x,y,o in sorted(K.ob[k],key=lambda t:t[0])]
        Image.fromarray(np.hstack([np.array(plaat(K,D,K.g[0].a[...,:3])),K.g[1].a[...,:3]])).save(sys.argv[2]); sys.exit()
    D['minst']=bewijs(); print(sprites(),'beelden'); K.bouw(U); K.klaar(U,**D); a=K.beeld; plaat(K,D,a[...,:3]).resize((W*P*2,H*P*2),0).save(UIT+'zaal.png')
