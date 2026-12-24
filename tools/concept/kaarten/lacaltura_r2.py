"""La Caltura r2 (24 dec): kloof met doorlopende contouren, naar Sootopolis/Mt. Chimney/Mt. Pyre (r1 = lacaltura_r1.py).
python3 lacaltura.py <uitmap> [rom] [rand|midden|bodem]   rom = echte GBA-tegels + budget + schermbeelden"""
import proef7, landschap, bouwer, veld
from proef7 import *
from PIL import Image
KL2=hx('e8b090','c07858','985040','683038','381c28')
BIO['bodem']=b_(MOS,MOSP,KL2,MEERW,T2(BLAD,BLAD,PAB),BLAD,0,lambda:[jungle.varen(),bush(1),bush(2,MAG),kei(KLEI)],KLEI,.8,pad='keienvol',n=(8,3))
BIO['caltura']=b_(PUNA,KEI,KLEI,MEERW,T2(QUE),ICHU,1,lambda:[bush(1),bush(1,MAG),kei(KLEI)],KLEI,.3,pad='keienvol',n=(6,3))
bouwer.GEB.update(b1=lambda:bergwoning(BAKS,TURK),b2=lambda:bergwoning(BAKS,TURK,2,dak_='was'),o1=lambda:bergwoning(OKER,TURK),o2=lambda:bergwoning(OKER,TURK,2,dak_='was'),r1=lambda:bergwoning(ROZE,TURK),r2=lambda:bergwoning(ROZE,TURK,2,dak_='was'),
 kabel=lambda:kabelstation(),kabel2=lambda:kabelstation(BLW),cholet=lambda:cholet())
# ---- wanden met zijkanten
_klif=veld.Kaart.klif; ZB=13
def klif(s,k,R,tex,G,h=32,**kw):
    u,top=_klif(s,k,R,tex,G,h=h,**kw)
    if not getattr(s,'zijwand',False): return u,top
    klaar_=u.copy()
    for d in range(1,ZB+1):
        for z in (1,-1):
            m=sh(top,0,z*d).copy()
            for j in range(4,int(h*(1-d/ZB))+1,4): m|=sh(top,j,z*d)
            m&=~klaar_; klaar_|=m; t=tex[(s.yy//2+d*2)%tex.shape[0],(s.xx+s.yy)%tex.shape[1]]*0+(1 if z<0 else 2)
            gr=((s.yy+(d*3)//2)%16); t=np.where(gr==0,3,np.where(gr==1,1 if z<0 else 1,t)); t=np.where((d>=ZB-3),3,t); t=np.where(d<=2,2,t)
            for i in range(5): s.zet(m&(t==i),R[i])
            if d==ZB: s.zet(m,R[4])
    return u,top
veld.Kaart.klif=klif
# ---- vloeiende paden: liever de schuine lijn dan een haakse bocht
_zoek=landschap.zoekpad
def zoek(L,vrij,wand,a,b,WH,ruis,glad):
    yy,xx=np.mgrid[0:L.shape[0],0:L.shape[1]]; dx,dy=b[0]-a[0],b[1]-a[1]; n=math.hypot(dx,dy) or 1; t=((xx-a[0])*dx+(yy-a[1])*dy)/n; af=((xx-a[0])*dy-(yy-a[1])*dx)/n
    wand=wand&~S['verbod']                                      # rand, midden en bodem zijn alleen met de kabelkar verbonden
    return _zoek(L,vrij,wand,a,b,WH,ruis+np.abs(af-np.sin(np.clip(t/n,0,1)*np.pi)*n*.12*(1 if (a[0]+b[1])%2 else -1))*.12,glad)
landschap.zoekpad=zoek
def lucht(k,soort,seed=3): k.zet(np.ones((k.ph,k.pw),bool),hx(*['70b8f8']*5)[0])           # als Mt. Pyre Summit: effen, alleen boven de top
landschap.achtergrond=lucht
# ---- hoogtes: rand n van een terras = kromme over de volle breedte, aan de zijkanten lager op de kaart (de kloofwanden)
KROM={6:(17,0,0,3,.9),5:(38,5,9,2.4,.4),4:(56,8,5,2.6,2.1),3:(73,5,8,2.4,4.0),2:(92,4,6,2.6,1.2),1:(111,8,6,2.4,3.3)}
def hf(W,H):
    x=np.arange(W); y=np.arange(H)[:,None]; L=np.zeros((H,W),int); s=(x-29)/30
    for n in range(1,7):
        Y,l,r,g,f=KROM[n]; c=Y+np.where(s<0,l,r)*np.abs(s)**1.7+g*np.sin(x/7.5+f)+g*.55*np.sin(x/3.1+f*2.3)
        if n==6: c=np.where(x>31,c-np.maximum(0,35-x)*3,-9)
        L=np.where(y<=c[None],n,L)
    # kloofwanden: aan beide zijkanten twee treden rots omhoog, met een gat voor de westuitgang van het midden
    yy=np.arange(H); ex=np.zeros((H,W),int)
    for br,f in ((6.5,0),(3.2,1.7)):
        li=br+2*np.sin(yy/6+f); re=br+2*np.sin(yy/7+f+2); li=np.where((yy>86)&(yy<108)|(yy>112)&(yy<134),-1,li); re=np.where((yy>107)&(yy<134),-1,re); ex+=(x[None]<li[:,None]).astype(int)+(x[None]>W-1-re[:,None])
    L=np.where(L>=5,L,np.minimum(5,L+ex*np.where(y>126,1,1)))
    top=np.where(x<30,15+2.5*np.sin(x/4.3)-np.maximum(0,x-24)*1.5,3.2+1.3*np.sin(x/3.6)); return np.where(y<top[None],-1,L)
IJ=hx('f8f8f8','c8c8d8','8888a0','585870','282840')
def kabel(k,pts,cab=(),bak=False):
    """draagkabels langs masttoppen en stationswielen (pixels); cab = (lengte langs de lijn 0..1, kleur)"""
    lens=[math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(pts,pts[1:])]; tot=sum(lens)
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        n=max(abs(x1-x0),abs(y1-y0))
        for i in range(n+1):
            x,y=x0+(x1-x0)*i//n,y0+(y1-y0)*i//n; st=abs(y1-y0)>=abs(x1-x0)
            for d in ((0,) if bak else (-7,7)):
                a,b=(x+d,y) if st else (x,y+(d>0)*5); k.b.p(a,b,IJZER[4]); k.b.p(a+(1 if st else 0),b+(0 if st else 1),IJZER[1]); bak and k.b.p(a,b+2,IJZER[4])
    for q,K in cab:
        r=q*tot
        for (a,b),l in zip(zip(pts,pts[1:]),lens):
            if r<=l: x,y=int(a[0]+(b[0]-a[0])*r/l),int(a[1]+(b[1]-a[1])*r/l); break
            r-=l
        o=bakje(K) if bak else cabine(K); k.ob.append((9999,x-16,y-1,bescherm(o),None))
def bakje(K):
    """open ertsbakje van een goederenlijn: geen deur, geen ramen, vol stenen"""
    c=C(32,32); c.r(15,0,16,9,IJZER[4])
    for q in range(8): c.r(8+q,16-q,9+q,16-q,IJZER[4]); c.r(22-q,16-q,23-q,16-q,IJZER[4])
    for x,y,r in ((12,17,4),(19,16,5),(15,15,4)):
        for j in range(-r,r+1):
            for i in range(-r,r+1):
                if i*i+j*j<=r*r: c.p(x+i,y+j,STEEN[0 if i+j<-2 else 1 if i+j<2 else 3])
    for y in range(17,29): b=9-(y-17)//4; c.r(16-b,y,15+b,y,K[4 if y==28 else 1 if y<20 else 2]); c.r(16-b,y,16-b,y,K[4]); c.r(15+b,y,15+b,y,K[4])
    c.r(6,17,25,18,K[4]); return c
KR=lambda K,n:(lambda:kraam(K,n))
# ---- wensplekken; zet() zoekt de dichtstbijzijnde plek op dat terras die vlak en vrij is
HUIS=[('kabel',17,29,5),('cholet',47,34,5),('o2',6,25,5),('b2',27,22,5),('r1',39,27,5),('chalet',36,10,6),('chalet',50,8,6),
 ('b2',14,53,4),('o1',22,48,4),('r1',30,51,4),('b2',34,46,4),('o1',46,55,4),
 ('kabel',12,71,3),('b2',26,63,3),('r1',34,67,3),('o2',43,72,3),
 ('pc_missie',16,84,2),('mart',35,82,2),('kabel2',44,90,2),('r1',10,86,2),('b2',25,78,2),
 ('kabel2',37,109,1),('b2',24,101,1),('r2',46,120,0),('o1',13,100,1),
 ('b1',17,119,0),('r1',28,116,0),('o1',40,119,0)]
KRAAM=[(KR(ROOD,0),23,33),(KR(BLW,1),33,31),(KR(OKER,2),25,37),(KR(ROOD,0),35,36),(KR(BLW,1),29,29),(KR(OKER,2),30,39)]
LOK=(43,41)                                                        # kraam op de lip van de rand: zichtbaar vanaf het midden
S=dict(deel=[(0,51),(40,93),(89,138)],m=(60,140),buiten='lucht',zij=True,hf=hf,seed=5,
 bio=['bodem','bodem','caltura','caltura','caltura','caltura','sneeuw'],wh=[2,3,3,3,3,3,3],slinger=3,dicht=.5,gras=800,strooi=.022,brug=True,vlak=[],
 bed=[([(0,129),(12,125),(25,127),(40,127),(48,126),(60,128)],3)],plein=[(29,33,7,2.6),(28,88,8,4)])
GROT=(20,100,1)
VIA=[[(0,33,5),(10,31,5),(20,32,5),(29,35,5),(41,36,5),(44,30,5)],[(41,30,5),(42,15,6),(48,11,6),(59,9,6)],[(0,96,2),(10,93,2),(22,90,2),(29,89,2),(41,93,2),(51,91,2)],
 [(29,89,2),(32,72,3),(22,69,3),(13,74,3)],[(32,72,3),(43,76,3)],[(22,69,3),(26,56,4),(38,54,4),(47,59,4)],[(26,56,4),(12,57,4)],
 [(36,113,1),(28,106,1),(18,110,1)],[(28,106,1),GROT],[(28,106,1),(26,121,0),(35,122,0),(31,131,0),(33,139,0)]]
ITEM=[(47,42,5),(9,31,5),(50,109,1),(10,133,0)]
def plan():
    L,T,w=hoogtes(S); H,W=L.shape; N=len(T); WH=wanden(S,N); land=(L>=0)&~np.any([neer(T[n],WH[n])&~T[n]&(L<n) for n in range(1,N)],0)
    for n in range(1,N): E=neer(T[n],WH[n]); land&=~((sh(T[n],0,1)|sh(T[n],0,-1))&~E)
    S['verbod']=np.any([neer(T[n],WH[n])&~T[n] for n in (2,5)],0)
    S['zijc']=land; bez=np.zeros((H,W),bool)
    def zoekplek(x,y,n,w,h,ex=1):
        for r in range(0,14):
            for dy in range(-r,r+1):
                for dx in (range(-r,r+1) if abs(dy)==r else (-r,r)):
                    X,Y=x+dx,y+dy
                    if X<1 or X+w>=W or Y-h<1 or Y+3>=H: continue
                    v=(slice(Y-1,Y+3),slice(max(0,X-1),X+w+1))
                    if land[v].all() and (L[v]==n).all() and not bez[Y-h:Y+3,max(0,X-ex):X+w+ex].any(): return X,Y
        print('geen plek',x,y,n)
    uit=[]
    k_=[]
    for f,x,y in KRAAM:
        q=zoekplek(x,y,5,3,2,0)
        if q: bez[q[1]-2:q[1]+2,q[0]:q[0]+3]=True; k_.append((f,*q,(3,2)))
    bez[LOK[1]-2:LOK[1]+1,LOK[0]-1:LOK[0]+3]=True; k_.append((KR(BLW,1),*LOK,(3,2)))
    q=zoekplek(26,87,2,4,3); k_.append((fontein,*q,(4,2))); bez[q[1]-3:q[1]+2,q[0]:q[0]+4]=True; S['plein'][1]=(q[0]+2,q[1],8,4)
    for n,x,y,l in HUIS:
        o=geb(n); w,h=(o.w+15)//16,(o.h+7)//16; q=zoekplek(x,y,l,w,min(h,4))
        if q: uit.append((n,*q)); bez[q[1]-h+1:q[1]+2,q[0]:q[0]+w]=True
    S['h']=uit; S['o']=k_; huis=np.zeros((H,W),bool)
    for n,x,y in uit: o=geb(n); huis[y-(o.h+7)//16+1:y+1,x:x+(o.w+15)//16]=True
    for f,x,y,d in k_: huis[y-d[1]:y+1,x:x+d[0]]=True
    b=neer(T[2],WH[2])&~T[2]; g=[(abs(X-21),X,Y) for X in range(10,34) for Y in range(80,112) if b[Y,X-2:X+3].all() and land[Y+1,X-2:X+3].all() and (L[Y+1,X-2:X+3]==1).all() and not bez[Y+1:Y+4,X-2:X+3].any()]
    print('grot',sorted(g)[:3]); S['grot']=min(g)[1:]; bez[S['grot'][1]-1:S['grot'][1]+3,S['grot'][0]-1:S['grot'][0]+2]=True
    S['goed']=[(zoekplek(34,56,4,2,3),-40,-72,((.2,OKER),(.47,OKER),(.8,OKER))),(zoekplek(30,118,0,2,3),-64,-40,((.24,OKER),(.7,OKER)))]
    def punt(x,y,n):
        b=[(abs(x-X)+abs(y-Y),X,Y) for Y in range(max(0,y-12),min(H-1,y+13)) for X in ([x] if x in(0,59) else range(max(0,x-12),min(W-1,x+13))) for X in [min(X,W-2)] if land[Y:Y+2,X:X+2].all() and (L[Y:Y+2,X:X+2]==n).all() and not huis[Y:Y+2,X:X+2].any()]
        if not b: print('geen punt',x,y,n); return (x,y)
        return min(b)[1:]
    S['w']=[[punt(*(p if p is not GROT else (S['grot'][0],S['grot'][1]+1,1))) for p in w] for w in VIA]; S['it']=[punt(*p) for p in ITEM]; S['L']=L
    return L,uit
def na(k):
    P_={n:[(x,y) for m,x,y in S['h'] if m==n] for n in('kabel','kabel2')}; wiel=lambda q:(q[0]*P+56,(q[1]+1)*P-104+22)
    def m(x,y):
        o=mast(); Y=(y+1)*P; k.ob=[q for q in k.ob if not(q[4]=='rond' and q[1]<x*P+34 and q[1]+q[3].w>x*P-2 and q[2]<Y+8 and q[2]+q[3].h>Y-o.h)]; k.zetob(o,x,y,'rond',(2,1)); return (x*P+16,(y+1)*P-o.h+5)
    (ra,rb),(ba,bb)=P_['kabel'],P_['kabel2']
    m1=m(ra[0]-4,ra[1]+4); m2=m(rb[0]-3,rb[1]-2); kabel(k,[wiel(ra),m1,m2,wiel(rb)],((.36,ROOD),(.68,ROOD)))
    m3=m(ba[0]+8,ba[1]+1); m4=m(bb[0]+8,bb[1]-1); kabel(k,[wiel(ba),m3,m4,wiel(bb)],((.5,BLW),))
    for (x,y),l,r,c in S['goed']: t=m(x,y); kabel(k,[(0,t[1]+l),t,(60*P-1,t[1]+r)],c,bak=True)      # goederenlijnen: van kaartrand naar kaartrand, geen station
    x,y=S['grot']; k.zetob(grotmond(BIO['regenw']['K']),x-1,y,None,(3,2)); k.dicht[y,x]=False; k.mond=(x,y)
S['na']=na
SCH=[('rand','mall',28,33),('rand','sneeuw',42,14),('midden','rand_in_zicht',43,45),('midden','plein',26,88),('rand','station',14,34),('bodem','grot',25,95)]
MENS=[('old_woman',24,87),('little_boy',30,87),('gaucho',26,34),('girl_1',30,33),('expert_m',33,34),('girl_2',42,41)]
def poppen(im,y0,wie):
    for n,x,y in wie:
        q=Image.open(REPO+f'graphics/object_events/pics/people/{n}.png'); a=np.array(q); pal=np.array(q.getpalette()[:48]).reshape(-1,3); f=a[:32,:16]
        im.paste(Image.fromarray(pal[f].astype('uint8')),(x*P,(y-y0)*P-16),Image.fromarray(((f>0)*255).astype('uint8')))
    return im
if __name__=='__main__':
    U=sys.argv[1]; os.makedirs(U,exist_ok=True); L,h=plan(); _i=veld.Kaart.__init__
    def init(s,*a,**k): _i(s,*a,**k); s.zijwand=True
    veld.Kaart.__init__=init; k=gebied(S,'lacaltura')
    if 'rom' not in sys.argv: klaar(k,f'{U}/geheel.png'); print(h)
    else:
        k.leg()
        for nm,(a,b) in zip(('rand','midden','bodem'),S['deel']):
            if len(sys.argv)>3 and nm not in sys.argv[3:]: continue
            q=gba.compileer(k.g.a[a*P:b*P],k.b.a[a*P:b*P],f'{U}/{nm}_rom',nm,k.over[a:b],lambda *a:None); v,_=gba.render(f'{U}/{nm}_rom')
            o=k.g.a[a*P:b*P].copy(); m=k.b.a[a*P:b*P,:,3]>0; o[m]=k.b.a[a*P:b*P][m]; e=np.abs(v.astype(int)-(o[...,:3]&0xF8)).sum(2); Image.fromarray(v).save(f'{U}/{nm}.png')
            for d,t,x,y in SCH:                                 # schermbeelden vanaf een cel waar de speler kan staan
                if d==nm: print('  scherm',t,'speler staat vrij:',not k.dicht[y,x]); poppen(Image.fromarray(v),a,[('brendan/walking',x,y)]+MENS).crop((x*P-112,(y-a)*P-80,x*P+128,(y-a)*P+80)).resize((720,480),0).save(f'{U}/scherm_{t}.png')
            print(nm,'tegels',q['tegels_getekend'],'metatiles',q['metatiles'],'paletten',q['paletten'],f"anders {(e>40).mean()*100:.2f}%",'PAST' if q['past'] and q['metatiles']<=960 else 'PAST NIET',flush=True)
