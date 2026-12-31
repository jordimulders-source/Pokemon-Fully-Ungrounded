"""Gym 6 (Bug, Rio de Saudade): De Stoet. python3 tools/concept/kaarten/stoet.py   -> docs/concept/kaarten/gyms/zalen/stoet/
Carnavalsloods met drie zalen en de zaal van de leader op één kaart. Wie je aanspreekt, sluit achter je aan; de trommels van een poort moeten allemaal tegelijk bezet zijn.
De zalen staan hieronder als tekst (# dicht, a-f danser, 1/2 trom van poort A/B, s start); controle() bewijst op de getekende cellen dat je nooit vastloopt (stoet_zoek.cpp), overlap() dat geen twee voorwerpen over elkaar vallen.
Nieuwe indeling zoeken: stoet_indeling.cpp. Snel bekijken zonder omzetten: python3 -B stoet.py snel uit.png
Decor: stoet_decor.py. Spelregels in de ROM: src/gym_stoet.c. In de ROM zetten: tools/grounded/maptools/gymzaal_stoet.py."""
import sys,os,subprocess,tempfile
from gymzaal import *
from stoet_decor import *
from binnen import slingers
import gymdelen as gd
import gymzaal; gymzaal.palet_zoeken.__defaults__=(print,None,.01,6)     # met elf Pokémon op de wagens geeft deze loting de schoonste paletten (uit 9 geprobeerd)
UIT=REPO+'docs/concept/kaarten/gyms/zalen/stoet/'
Z1="""######A######
###...1..####
###...1..####
......1......
.a.###.###.b.
...###.###...
.............
......s......"""
Z2="""########A####
.......c.....
.a#####.####.
..#####.####.
..d........1.
####......1..
.........1.b.
....#####....
....#####..##
......s......"""
Z3="""#######B#####
..........###
...b###...###
###.###a#..2.
###.....#.2.2
........#..2.
##A##########
1.1...e......
.1.###c######
...#.f.######
.###.........
.........##d.
......s......"""
# decor per zaal: (naam, cel linksachter, breed, diep, tekening); samen precies de dichte cellen. Een schot is (naam, lijst cellen).
W_=lambda n,b,*k:lambda:wagen(n,b,*k)
P_=lambda s,c,r:(s,c,r,LEVEND[s][0],2,lambda:pronk(s))                                      # praalwagen met een Pokémon
D1=[P_('snom',0,1),P_('combee',9,1),P_('caterpie',3,4),('bloemwagen',7,4,3,2,W_(3,bloemen,TURK,KALK))]
D2=[P_('yanma',2,2),P_('durant',8,2),P_('venipede',4,7),('schot',[(0,5),(1,5),(2,5),(3,5)]),('naaitafel',11,8,2,1,naaimachine)]
D3=[('bloemwagen',10,1,3,2,W_(3,bloemen,TURK,KALK)),P_('paras',4,2),P_('kricketot',0,3),P_('ledyba',7,8),('verftafel',9,11,2,1,verftafel),
    ('schot',[(0,6),(1,6)]),('schot',[(c,6) for c in range(3,13)]+[(8,3),(8,4),(8,5)]),('schot',[(3,8),(4,8),(5,8),(3,9),(3,10),(2,10),(1,10)])]
ZALEN=[dict(t=Z1,x=0,y=21,decor=D1,kleur=[(ROOD,0)]),dict(t=Z2,x=0,y=0,decor=D2,kleur=[(HERA,1)]),dict(t=Z3,x=23,y=0,decor=D3,kleur=[(TURK,0),(MAGR,2)])]
RAMEN=[[],[(40,0),(88,0),(184,0)],[(24,0),(72,0)],[(28,1)]]      # midden van elk raam in px vanaf de linkerwand, en of hij licht op de vloer geeft
SLINGERS=[[(0,4),(9,4)],[],[],[(0,13)]]                         # vlaggetjes (cel, aantal cellen): waar ramen hangen niet, behalve in de hoge zaal van de leader
SPELERS=['bug_catcher woman_1','sailor beauty hiker lass','gentleman woman_5 expert_m hex_maniac youngster picnicker']   # uiterlijk hoort bij de trainer in gymzaal_stoet.py
B=13                                                             # binnenbreedte; (x,y) = hoek van de bovenrand. rij y: dak, y+1 en y+2: wand (tekstrij 0 = y+2), daarna de vloer
for q in ZALEN: q['t']=q['t'].split('\n'); q['h']=len(q['t'])+3   # dak, extra wandrij, tekst, onderrand
HAL=dict(x=23,y=21,h=14); W,H=38,37
VL2=hx('f8d8d8','f0b8c0','e0a0b0','b87890','804868')
def vloertex():
    """brede planken met verspringende naden"""
    t=np.ones((32,32),int)
    for j in range(4):
        y=j*8; t[y+7]=3; t[y]=0; x=(j*12+4)%32; t[y:y+7,x]=3; t[y:y+7,(x+1)%32]=0
        for a,b,n in ((x+6,3,5),(x+15,5,7),(x+23,2,4)): t[y+b,[(a+i)%32 for i in range(n)]]=2
    return t
VT=vloertex(); RUIT=np.array([[0 if (x//8+y//8)%2 else 1 for x in range(16)] for y in range(16)]); RUIT[7::8]=np.where(RUIT[7::8]==0,1,2); 
def wandtex(h):
    """houten wand: balk bovenaan, witte planken, gekleurde lambrisering; twee kleurreeksen"""
    t=np.ones((h,32),int); k=np.zeros((h,32),int); t[:,7::8]=2; t[:,0::8]=0
    t[:5]=1; k[:5]=1; t[0]=0; t[4]=3; t[5:8]=2
    l=h-13; k[l:]=2; t[l]=0; t[l+1]=1; t[l+2]=3; t[l+3:]=1; t[l+3:,7::8]=2; t[l+3:,0::8]=0; t[h-2]=3; t[h-1]=4; return t,k
def teken():
    K=Zaal(W,H,2,'stoet'); K.gelijk=dict(GELIJK); vl=np.zeros((H,W),int); wh=np.zeros((H,W),int); D=dict(levend=[],dansers=[],trommels=[],poorten=[],deuren=[],matten=[],bellen=[],borden=[]); K.los=[]
    for z,q in enumerate(ZALEN):
        x0,y0=q['x'],q['y']; vl[y0+3:y0+q['h']-1,x0+1:x0+B+1]=1; wh[y0+1:y0+3,x0+1:x0+B+1]=2
    x0,y0=HAL['x'],HAL['y']; vl[y0+4:y0+HAL['h']-1,x0+1:x0+B+1]=2; wh[y0+1:y0+4,x0+1:x0+B+1]=3; mats=[(q['x']+1+6,q['y']+q['h']-1) for q in ZALEN]+[(x0+7,y0+HAL['h']-1)]
    for i,(x,y) in enumerate(mats): vl[y,x-1:x+2]=1 if i<3 else 2          # nis van drie cellen: leeg, mat, bordje (bij de leader twee potten)
    vrij=vl>0; px=lambda m:np.kron(m,np.ones((P,P),bool)); licht=np.zeros((H*P,W*P),int)
    wanden=[(q['x']+1,q['y']+1,2) for q in ZALEN]+[(HAL['x']+1,HAL['y']+1,3)]
    m=px(vrij); s=np.zeros_like(m)
    for dy in range(1,6): s|=np.roll(px(wh>0),dy,0)&m               # schaduw onder de wand en langs de linkermuur
    for dx in range(1,4): s|=np.roll(px(~vrij&(wh==0)),dx,1)&m
    licht[s]=1
    for (x0,y0,n),R in zip(wanden,RAMEN):                           # zon door de ramen: twee schuine banen
        for c,z in R:
            for t in range(30):
                if z:
                    for a in (0,11): X=x0*P+c-14+a+t//2; Y=(y0+n)*P+6+t; licht[Y,X:X+9]=np.where(licht[Y,X:X+9]==0,-1,licht[Y,X:X+9])
    for k in (0,1):
        g=K.g[k]; K.dicht[k]=~vrij; g.a[...,:3]=0; g.a[...,3]=255
        for w,R in ((1,VLOER_),(2,VL2)): m=px(vl==w); q=np.clip(VT[K.yy[m]%32,K.xx[m]%32]+licht[m],0,4); g.a[m,:3]=np.array([tuple(c)[:3] for c in R],np.uint8)[q]
        for n in (2,3):                                         # wanden
            t,s=wandtex(n*P); m=px(wh==n); y1=np.zeros(m.shape,int); lv=np.zeros(m.shape[1],int)
            for y in range(m.shape[0]): lv=np.where(m[y],lv+1,0); y1[y]=lv
            for i,R in enumerate((KALK,HERA,TURK if n==2 else MAGR)): w=m&(s[np.clip(y1-1,0,n*P-1),K.xx%32]==i); g.a[w,:3]=np.array(R,np.uint8)[t[np.clip(y1-1,0,n*P-1),K.xx%32]][w]
        bin_=px(vrij|(wh>0)); a=np.pad(bin_,6); d=np.full(bin_.shape,99)       # dikke bovenkant van de muren, zoals in binnen.py
        for j in range(-6,7):
            for i in range(-6,7): q=a[6+j:6+j+H*P,6+i:6+i+W*P]&~bin_; d[q]=np.minimum(d[q],max(abs(i),abs(j)))
        for q,kl in ((1,HERA[4]),(2,HERA[2]),(3,HERA[1]),(4,HERA[1]),(5,HERA[0]),(6,HERA[4])): g.a[d==q,:3]=kl
    K.rand_=(d<=6)&~bin_; [g.a.__setitem__(~bin_&(d>6),0) for g in K.g]          # buiten de kamers niets
    def schaduw(X0,Y0,X1,Y1): [K.g[k].shade(X0,Y0,X1,Y1,[VLOER_,VL2]) for k in (0,1)]
    def grond(naam,o,X,Y,standen=(0,1)):
        for k in standen: K.g[k].at(o if not isinstance(o,list) else o[k],X,Y); K.los.append((naam,k,X,Y,o if not isinstance(o,list) else o[k]))
    def staat(naam,o,x,yb,b,standen=(0,1),dx=0,dy=0):
        """voorwerp met de onderrand op cel-lijn yb, midden op b cellen vanaf x; hoog, dus voor de speler die erachter loopt"""
        X,Y=x*P+b*P//2-o.w//2+dx,yb*P-o.h+dy
        for k in standen: K.ob[k].append((yb*P,X,Y,o)); K.los.append((naam,k,X,Y,o))
    K.grond=grond; K.wanden=wanden; groep=0
    for z,q in enumerate(ZALEN):
        x0,y0=q['x']+1,q['y']+2; T=q['t']; dekt=set(); hek_=[r_ for r_ in range(1,len(T)) if T[r_].count('#')==12]       # tekstcel (c,r) -> kaartcel (x0+c,y0+r)
        for naam,*u in q['decor']:
            if naam=='schot':
                cs=set(u[0]); vast={(c,r_) for r_ in hek_ for c in range(B)}; c0,r0=min(c for c,_ in cs),min(r_ for _,r_ in cs); b,d=max(c for c,_ in cs)-c0+1,max(r_ for _,r_ in cs)-r0+1
                for c,r_ in cs: schaduw((x0+c)*P+(2 if (c-1,r_) not in cs else 0),(y0+r_)*P+(10 if (c-1,r_) in cs or (c+1,r_) in cs else 0),(x0+c)*P+P+(1 if (c+1,r_) not in cs else 0),(y0+r_)*P+P+(1 if (c,r_+1) not in cs else 0))
                staat(naam,schot([(c-c0,r_-r0) for c,r_ in cs],b,d),x0+c0,y0+r0+d,b)
            else: c,r_,b,d,f=u; schaduw((x0+c)*P+3,(y0+r_)*P+6,(x0+c+b)*P+3,(y0+r_+d)*P+1); staat(naam,f(),x0+c,y0+r_+d,b); D['levend']+=[(s_,x0+c+k,y0+r_+d-2) for s_,k in LEVEND.get(naam,(0,()))[1]]; cs={(c+i,r_+j) for i in range(b) for j in range(d)}
            assert not cs&dekt,(z,cs&dekt); dekt|=cs
        for r_ in range(1,len(T)):
            for c,ch in enumerate(T[r_]):
                x,y=x0+c,y0+r_
                if (ch=='#')!=((c,r_) in dekt): raise SystemExit(f'zaal {z+1}: decor klopt niet op {c},{r_}')
                if ch=='#': K.dicht[:,y,x]=True
                if ch in 'abcdef': D['dansers'].append(dict(zaal=z,plek=(x,y),gfx=SPELERS[z].split()[ord(ch)-97],l=ch))
                if ch in '12':
                    g_=groep+int(ch)-1; n=len(D['trommels']); D['trommels'].append(dict(groep=g_,plek=(x,y))); K.eigenaar[y,x]=n; R,t=q['kleur'][int(ch)-1]; grond('trommel',[vloertrom(R,t,k) for k in (0,1)],x*P,y*P)
        for i,(R,t) in enumerate(q['kleur']):
            for r_ in range(len(T)):
                c=T[r_].find('AB'[i])
                if c<0: continue
                x,y=x0+c,y0+r_; e=100+groep+i; K.dicht[0,y,x]=True; K.dicht[1,y,x]=False; K.eigenaar[y-1:y+1,x]=e
                if r_==0: D['poorten'].append(dict(groep=groep+i,zaal=z,plek=(x,y),deur=1)); K.gedrag[y,x]=MBN['MB_NON_ANIMATED_DOOR']; D['deuren'].append((x,y)); grond('doorgang',[gordijn(R,t,k,28) for k in (0,1)],x*P-4,y*P+P-32)
                else: D['poorten'].append(dict(groep=groep+i,zaal=z,plek=(x,y),deur=0)); staat('poortje',poortje(R,t),x,y+1,1,(0,))
        groep+=len(q['kleur']); x,y=mats[z]; D['matten'].append((x,y)); D['bellen'].append((x+1,y)); staat('bordje',bel16(),x+1,y+1,1,dx=1,dy=-2)
    D['dansers'].sort(key=lambda d:(d['zaal'],d['l'])); [d.pop('l') for d in D['dansers']]
    for i,(x,y) in enumerate(mats):
        for a in (x-1,x+1): K.dicht[:,y,a]=True
        for a in (() if i<3 else (x-1,x+1)): schaduw(a*P+3,y*P+9,a*P+15,y*P+15); staat('bloempot',bloempot(),a,y+1,1,dy=-1)
        X,Y=x*P,y*P; K.gedrag[y,x]=MBN['MB_SOUTH_ARROW_WARP']; mat=gd.mat(); grond('mat',mat,X,Y)
    K.poort_uit=groep
    # ---- zaal van de leader: de pronkwagen met Volcarona staat achter het podium, links en rechts nog een wagen
    x0,y0=HAL['x']+1,HAL['y']; cx=x0+6; D['matten'].append(mats[3])
    pod=gd.podium(BLAD,lambda i,j:KALK[1 if i+j<3 else 2]); m_=poke('caterpie',ow=True); pod.at(m_,40-m_.w//2,18-m_.h//2); schaduw((cx-2)*P+4,(y0+8)*P,(cx+3)*P+3,(y0+9)*P+9); grond('podium',pod,(cx-2)*P,(y0+7)*P)
    for naam,c,r_,b,d,f,dx in (('volcarona',3,4,7,3,lambda:pronk('volcarona'),0),('zuil',3,8,1,1,lambda:gd.zuil(BLAD),-2),('zuil',9,8,1,1,lambda:gd.zuil(BLAD),2),('bloemwagen',0,11,3,2,W_(3,bloemen,TURK,KALK),0),('ledian',10,11,3,2,lambda:pronk('ledian'),0)):
        schaduw((x0+c)*P+3+dx,(y0+r_)*P+6,(x0+c+b)*P+3+dx,(y0+r_+d)*P+1); staat(naam,f(),x0+c,y0+r_+d,b,dx=dx); D['levend']+=[(s_,x0+c+k,y0+r_+d-2) for s_,k in LEVEND.get(naam,(0,()))[1]]; K.dicht[:,y0+r_:y0+r_+d,x0+c:x0+c+b]=True
    D['leader']=(cx,y0+8)
    # ---- deuren achterom, ramen en slingers
    x0,y0=ZALEN[0]['x']+1,ZALEN[0]['y']+2; D['ingang']=(x0+4,y0); D['ingang_voor']=(x0+4,y0+1); grond('deur',deurtje(),D['ingang'][0]*P,y0*P+P-31)
    ux,uy=HAL['x']+1+11,HAL['y']+3; D['uitgang']=(ux,uy); D['uitgang_voor']=(ux,uy+1); grond('deur',deurtje(),ux*P-1,uy*P+P-31)
    for (x0,y0,n),R,S in zip(wanden,RAMEN,SLINGERS):
        for c,z in R: o=raam_(22,15,uit='zee',gord=ROOD if n==2 else TURK); grond('raam',o,x0*P+c-o.w//2,y0*P+(3 if n==2 else 19))
        for c,l in S: grond('slinger',slingers(l,K=(ROOD,GEEL5,TURK,MAGR,HERA)),(x0+c)*P,y0*P+4)
    D['start']=[(x,y-1) for x,y in mats]; return K,D
def overlap(K,D):
    """telt per stand de pixels waar twee geplaatste voorwerpen (of een voorwerp en de muurrand) over elkaar vallen; stapelen mag alleen als het in MAG staat"""
    fout=0; m=[(q,o.a[...,3]>0) for *q,o in K.los]
    for i,((na,k,x,y),a) in enumerate(m):
        r=K.rand_[y:y+a.shape[0],x:x+a.shape[1]]&a
        if r.any(): print('OVERLAP',na,'over de muurrand op cel',x//P,y//P,int(r.sum()),'px'); fout+=1
        for (nb,l,u,v),b in m[i+1:]:
            if k!=l: continue
            X0,X1,Y0,Y1=max(x,u),min(x+a.shape[1],u+b.shape[1]),max(y,v),min(y+a.shape[0],v+b.shape[0])
            if X0<X1 and Y0<Y1:
                n=int((a[Y0-y:Y1-y,X0-x:X1-x]&b[Y0-v:Y1-v,X0-u:X1-u]).sum())
                if n and (na,nb) not in MAG: print('OVERLAP',na,nb,'stand',k,'cel',X0//P,Y0//P,n,'px'); fout+=1
    for x,y,g in [(*d['plek'],d['gfx']) for d in D['dansers']]+[(q[1],q[2],q[0]) for q in MENSEN]:          # mensen: van de onderste 20 px mag niets achter een voorwerp verdwijnen
        im=np.array(Image.open(REPO+f'graphics/object_events/pics/people/{g}.png').crop((0,0,16,32)))[12:]>0
        for v,X,Y,o in K.ob[0]:
            if v>(y+1)*P: q=np.zeros((H*P+64,W*P+64),bool); a=o.a[...,3]>0; q[Y:Y+a.shape[0],X:X+a.shape[1]]=a; q[:H*P,:W*P]&=~np.kron(K.dicht[0],np.ones((P,P),bool)); n=int((q[y*P-4:y*P+16,x*P:x*P+16]&im).sum()); n and print('OVERLAP',g,'achter een voorwerp op cel',X//P,Y//P,n,'px'); fout+=n>0
    print('voorwerpen',sum(q[1]==0 for q,_ in m),'overlappingen',fout); return fout
MAG=set()                                                       # paren die elkaar mogen raken
# reeksen die in deze zaal bewust samenvallen, anders verspringen planken, goud en randen per tegel
SAMEN=dict(l201030='202048 181828 301828 402030 283858 281838 283068 283868 482050 502838 183840 282840 581840 382848 404060 403858 582850',l887898='8890a8 9890a0 687088 a0a8b8 b8a0a0',l584868='585878 706880 685070 683838',l48a0a0='387088',lf8f0d8='f8e8c8 f8f8f8',
    lf8f8b0='f8f8c0 f8e8a0',lf8e050='f8d858 f8d848',le8b030='d8a038',la87030='986030 905840',ld8f880='c8f078',l98d848='80d058',l307850='287050 58a848 48a050',lf8c8e8='f8d8d0 f8a8a8',lf080c0='e07890',lc84898='a85078 883078',lb87890='804868',l70c0e8='50b0e8',l6078d0='485090 3880d0 4078b8',lb8f0f8='98e0f8',le0d0b8='d0d8e0')
GELIJK={v:n[1:] for n,l in SAMEN.items() for v in l.split()}
MENSEN=[('gym_guy',ZALEN[0]['x']+1+9,ZALEN[0]['y']+2+6,"Happy carnival! Beat a dancer and they will join your line. Beat them once and they stay beaten.|Every drum of a color has to be stepped on at the same time. The curtain does the rest.|And you cannot walk through your own line. People have tried. There was a lot of apologizing.")]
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
    for n,x,y in sorted(D['levend'],key=lambda t:t[2]): m=Image.fromarray(poke(n.lower(),None,True,False,4 if n in KANT else 0).a); m=m.transpose(0) if KANT.get(n)=='RIGHT' else m; im.paste(m,(x*P-8,y*P-16),m)      # als in de ROM: na de vloer, vóór de wagen
    return im.convert('RGB').resize((W*P*2,H*P*2),0)
if __name__=='__main__':
    K,D=teken(); f=overlap(K,D); pad=controle(K,D); feest(K,D)
    if len(sys.argv)>2 and sys.argv[1]=='snel':                  # alleen kijken, zonder omzetten: stoet.py snel uit.png
        for v,x,y,o in sorted(K.ob[0],key=lambda t:t[0]): K.g[0].at(o,x,y)
        plaatje(Image.fromarray(K.g[0].a),D).save(sys.argv[2]); sys.exit()
    assert not f; U=UIT+'data/'; os.makedirs(U,exist_ok=True); K.bouw(U); D['mensen']=MENSEN; D['kant']=KANT; im=K.klaar(U,**D,pad=pad); m_=np.fromfile(U+'zaal.bin','<u2')
    for _,x,y in D['levend']: m_[y*W+x]=m_[y*W+x]&0xFFF|4<<12               # hoogte 4 in de vloer zelf: een object neemt de hoogte van zijn cel over, met 3 valt de achterrand van de wagen over hem heen
    m_.tofile(U+'zaal.bin'); im.crop((0,0,W*P,H*P)).save(U+'stand0.png'); plaatje(im,D).save(UIT+'zaal.png')
