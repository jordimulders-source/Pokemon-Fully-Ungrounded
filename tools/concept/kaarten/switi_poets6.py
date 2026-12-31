"""Poetsronde (Jordi, 31 dec: "bevries alle assets nu, het enige wat je gaat doen is bij poetsen"): de voorwerpen staan vast in docs/concept/kaarten/switimoksi/bevroren/.
Hier worden alleen pixels herkleurd (schaduw, belijning, kleur, vlekjes); poets() stopt als het silhouet verandert."""
import os,numpy as np
from PIL import Image
MAP=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../docs/concept/kaarten/switimoksi/bevroren')
def h(s): return np.array([int(s[i:i+2],16) for i in(0,2,4)],np.uint8)
class A:
    def __init__(s,n):
        s.a=np.array(Image.open(f'{MAP}/{n}.png').convert('RGBA')); s.oud=s.a.copy(); s.H,s.W=s.a.shape[:2]; s.y,s.x=np.mgrid[0:s.H,0:s.W]; s.vol=s.a[...,3]>0; s.cx=(s.W-1)/2
    def is_(s,*k): return s.vol&np.any([(s.a[...,:3]==h(q)).all(-1) for q in k],0)
    def vak(s,x0,y0,x1,y1): return (s.x>=x0)&(s.x<=x1)&(s.y>=y0)&(s.y<=y1)
    def zet(s,m,k): s.a[...,:3][m&s.vol]=h(k)
def buur(m): p=np.pad(m,1); return p[2:,1:-1],p[:-2,1:-1],p[1:-1,2:],p[1:-1,:-2]
def eiland(m,n):
    """pixels van aaneengesloten stukjes kleiner dan n"""
    uit=np.zeros_like(m); z=np.zeros_like(m)
    for y,x in np.argwhere(m):
        if z[y,x]: continue
        st=[(y,x)]; z[y,x]=True; q=[]
        while st:
            a,b=st.pop(); q.append((a,b))
            for i,j in((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                if 0<=i<m.shape[0] and 0<=j<m.shape[1] and m[i,j] and not z[i,j]: z[i,j]=True; st.append((i,j))
        if len(q)<n:
            for p in q: uit[p]=True
    return uit
def glad(o,K,m=True,keer=2):
    """rafelige toongrenzen gladstrijken: elke pixel krijgt de meest voorkomende toon van zijn 3x3 buren (alleen binnen de tonen K)"""
    for _ in range(keer):
        T=np.stack([o.is_(k) for k in K]); P=np.pad(T.astype(int),((0,0),(1,1),(1,1))); n=sum(P[:,1+i:P.shape[1]-1+i,1+j:P.shape[2]-1+j] for i in(-1,0,1) for j in(-1,0,1))+T*1; b=n.argmax(0); w=T.any(0)&m
        for i,k in enumerate(K): o.zet(w&(b==i),k)
def bol(o,m,cx,cy,rx,ry,K,hl=(.86,.30,.80)):
    """rond vlak in drie schone tonen: licht bovenin, middentoon, smalle donkere sikkel onderin"""
    u=(o.x-cx)/rx; v=(o.y-cy)/ry; o.zet(m,K[1]); o.zet(m&((u/hl[0])**2+((v+hl[1])/hl[2])**2<1),K[0]); o.zet(m&(u*u+((v+.16)/1.02)**2>1)&(v>.1),K[2])
LOOF=('80d058','48a050','c8f078','287050'); BOSL=None
def loof(o,m,lijn='183840',keer=2):
    glad(o,('80d058','c8f078'),m,keer); k=eiland(o.is_('80d058'),6)&m; o.zet(k,'48a050')
    r=o.is_(*LOOF)&m&~np.logical_and.reduce(buur(o.vol)); o.zet(r,lijn)
STAP={'f8f8f8':'c0c0d0','e8e8e8':'c0c0d0','c0c0d0':'8888a0','f0a880':'c86850','c86850':'a04840','a04840':'703040','c8f0f8':'88c8e8','88c8e8':'5890c8','a8e0c8':'68b8a8','68b8a8':'409088','80d058':'48a050','48a050':'287050','287050':'205048',
  'f8d050':'d8a038','f0a0a0':'c87080','b8c0d0':'8890a8','8890a8':'606880','606880':'404860','e8b070':'c08050','c08050':'905840','905840':'683838','50b0e8':'3880d0','3880d0':'3058a0','f06050':'d03848','d03848':'982848','f8f0d8':'d8b080','f8e8a0':'e0c070'}
def donker(o,m,niet=()):
    """slagschaduw: elke kleur één stap donkerder"""
    M=[(o.is_(k)&m,v) for k,v in STAP.items() if k not in niet]
    for q,v in M: o.zet(q,v)
WITTEN=('f8f8f8','e8e8e8','c0c0d0')
def koepel(o):
    T=('a8e0c8','68b8a8','409088','306870'); t=o.is_(*T); W=('e8e8e8','f8f8f8','c0c0d0','8888a0'); w=o.is_(*W)
    bol(o,t&o.vak(28,46,83,101)&(((o.x-55.5)/28.5)**2+((o.y-74)/28.5)**2<1.08),55.5,74,27.5,27.5,T)
    for c in(10.5,100.5): bol(o,t&(abs(o.x-c)<9.5)&(o.y<79),c,67,9,11.5,T)
    v=w&o.vak(20,74,91,107); o.zet(v,'f8f8f8')                       # dakterras: één vlak
    r=((o.x-55.5)/25)**2+((o.y-88.5)/16.5)**2; o.zet(v&(r<1),'e8e8e8'); o.zet(v&(((o.x-55.5)/27.5)**2+((o.y-76)/28.5)**2<1),'c0c0d0')     # trommel met schaduw van de koepel
    b=r<1; o.zet(v&b&~np.logical_and.reduce(buur(b)),'8888a0')
    s=((o.x-55.5)/27)**2+((o.y-90)/17.5)**2<1; o.zet(v&s&~b,'c0c0d0')
    for x0,x1 in((5,6),(105,106)): o.zet(o.is_('e8e8e8')&o.vak(x0,97,x1,155),'f8f8f8')
    donker(o,o.vak(17,115,94,116)&o.is_('f8f8f8','e8e8e8')); donker(o,o.vak(43,139,68,140)&o.is_('f8f8f8','e8e8e8'))
    donker(o,o.vak(23,125,32,127)|o.vak(79,125,88,127)); o.zet(o.is_('e8e8e8')&(o.vak(13,97,14,157)|o.vak(97,97,98,157)),'c0c0d0')      # ramen liggen dieper, torens rond
    o.zet(o.is_('8888a0')&(o.vak(15,97,16,155)|o.vak(95,97,96,155)),'c0c0d0')
def klok(o):
    o.zet(o.is_('f0a880')&(o.y>=119),'c86850'); T=('b8c0d0','8890a8','606880'); bol(o,o.is_(*T)&o.vak(38,30,73,54),55.5,50,14.5,19,T,(.72,.35,.74)); o.zet(o.vak(40,56,71,57),'f8f8f8'); o.zet(o.vak(40,58,71,58),'e8e8e8'); o.zet(o.vak(40,59,71,59),'c0c0d0')
    for y in range(61,80): o.a[y,43:69]=o.oud[y,44]                 # planken achter de klok, daarna één zuivere cirkel
    r=np.hypot(o.x-55.5,o.y-69.5); o.zet(r<8.4,'403858'); o.zet(r<7.4,'f8d050'); o.zet(r<6.4,'f8f8f8')
    o.zet((r<6.4)&(o.y>=73),'e8e8e8'); o.zet(o.vak(55,65,55,70),'403858'); o.zet(o.vak(55,70,59,70),'403858'); o.zet(o.vak(55,70,55,70),'8888a0')
    toren=o.vak(43,61,68,79)|o.vak(43,86,68,95); o.zet(toren&(o.x>=66)&o.is_('f8f8f8','e8e8e8'),'c0c0d0'); donker(o,o.vak(43,61,68,62)|o.vak(43,86,68,87)&o.is_('f8f8f8','e8e8e8'))
    donker(o,o.vak(70,86,74,99)|o.vak(46,98,74,100))                # schaduw van de toren op het dak
    o.zet(o.is_('c86850')&o.vak(8,153,103,175),'a04840'); o.zet(o.is_(*WITTEN)&o.vak(6,142,105,147),'f8f8f8'); o.zet(o.vak(6,148,105,148)&o.is_(*WITTEN),'8888a0'); o.zet(o.vak(6,149,105,151)&o.is_(*WITTEN),'e8e8e8')
    donker(o,(o.vak(7,154,42,156)|o.vak(69,154,104,156))); donker(o,o.vak(8,137,103,137))
def zuilen(o):
    for x0,x1 in((9,16),(34,41),(70,77),(95,102)): o.zet(o.vak(x0,118,x1,118),'8888a0')
    donker(o,o.is_('98e0f8','50b0e8','3880d0')&(o.vak(10,40,13,75)|o.vak(98,40,101,75)))
    v=o.is_('e8e8e8','f8f8f8','c0c0d0')&(o.vak(18,104,33,117)|o.vak(78,104,93,117)); o.zet(v,'e8e8e8'); o.zet(v&(o.y>=110)&(o.y<=111),'c0c0d0'); o.zet(v&(o.y>111),'f8f8f8')
    dak=o.is_('98e0f8','50b0e8','3880d0'); g=o.is_('f8f8f8','e8e8e8')&o.vak(16,54,95,74); o.zet(g&(np.roll(dak,1,0)|np.roll(dak,2,0)),'c0c0d0')
    donker(o,o.vak(17,81,33,84)|o.vak(78,81,94,84)|o.vak(42,81,69,83))
def huis(y0,y1,wit=False):
    def f(o): donker(o,o.vak(6,y0,o.W-7,y1),() if wit else WITTEN)
    return f
def terras(o,s):
    donker(o,o.vak(12,58,67,60)|o.vak(6,92,73,94),WITTEN)           # schaduw van dakrand en balkon op de gevel
    donker(o,o.vak(21,63,30,65)|o.vak(49,63,58,65)); m=o.is_('f8d050','f0a0a0'); o.zet(m&(o.vak(19,76,32,77)|o.vak(47,76,60,77)|o.vak(10,115,27,116)|o.vak(52,115,69,116)),s)     # diepte en vensterbank van de ramen
def ovaal(o):
    K=('f8e8a0','e0c070'); m=o.is_(*K,'b89048')&(o.y<56); src=o.oud.copy()
    for y,x in np.argwhere(m&(abs(o.x-o.cx)<17)&(o.y>24)):
        d=abs(x-o.cx); yy=y-int(round((1-(d/17)**2)*(2.2 if y<42 else 1.3))); q=src[yy,int(o.cx+(18 if x>o.cx else -17))]
        if q[3] and any((q[:3]==h(k)).all() for k in K): o.a[y,x]=q
    v=o.is_('f0c090','d89860','a86848')&(o.y>=60); o.zet(v,'f0c090'); o.zet(v&(o.y<70),'d89860'); o.zet(v&(((o.x-o.cx)/25)**2+((o.y-88)/7)**2<1),'d89860')
def punt(o):
    K=('f8e8a0','e0c070'); m=o.is_(*K)&(o.y<100); m|=eiland(o.is_('b89048'),8)&(o.y<96); d=o.is_('e0c070')&m
    for x in range(o.W):
        c=m[:,x]; vol=c.sum(); o.zet(m&(o.x==x),'e0c070' if vol>8 and int(abs(x-o.cx))%7==6 else 'f8e8a0')
    donker(o,(o.vak(10,95,28,97)|o.vak(51,95,69,97)))
    o.zet(m&(abs(o.x-o.cx)<1.2)&(o.y%1==0)&(o.y<44),'e0c070')
def markthal(o):
    a=o.is_('d03848'); b=buur(a); lijn=a&~(b[0]&b[1])&(o.y<62); f=o.is_('f06050'); z=(o.vak(43,0,54,66)|o.vak(120,0,133,66)); o.zet(f&z,'f8a088'); o.zet(lijn&z,'f06050')
def bamboe(o):
    o.zet(o.is_('806030'),'b89048'); v=o.is_('e8e8e8','f8f8f8','c0c0d0')&(o.vak(13,102,42,110)|o.vak(68,102,98,110)); o.zet(v,'f8f8f8'); o.zet(v&(o.y<=104),'e8e8e8')
def stam_reus(o):
    m=o.is_('905840')&(o.y<88)&(o.y>=74); o.zet(m&(o.y>84-((o.x-o.cx)/9.)**2*4),'c08050')
def reus(o): loof(o,o.y<84); stam_reus(o)
def gym(o):
    o.zet(eiland(o.is_('905840'),4)&o.vak(56,86,88,112),'c08050')
    """boom gladgestreken; gebouw met meer diepte: dak loopt naar achteren smaller toe, schaduw onder dakrand en wortels, treden voor de deur"""
    loof(o,o.y<90); H_=('e8b070','c08050','905840','683838','482838','402030')
    o.zet(o.is_('482838','402030')&(o.vak(55,102,57,102)|o.vak(86,102,88,102)),'e8b070')
    hout=o.is_(*H_)&(o.y>=100)&(o.vak(0,100,60,207)|o.vak(83,100,143,207)|o.vak(54,100,89,118)); dakv=o.is_('80d058','48a050','287050','205048')&o.vak(4,108,139,156)
    sch=np.zeros_like(hout)
    for i in range(1,5): sch|=np.roll(hout,i,0)
    donker(o,sch&dakv&~hout); donker(o,(o.vak(23,161,50,164)|o.vak(93,161,120,164))&~hout)
    m=o.is_('c08050')&o.vak(54,108,89,118); u=((o.x-71.5)/18)**2+((o.y-106)/12)**2; o.zet(m&(u>.72),'905840')          # stamvoet rond
    o.zet(o.vak(56,200,87,201)&o.is_(*WITTEN,'8888a0'),'f8f8f8'); o.zet(o.vak(56,202,87,202),'c0c0d0'); o.zet(o.vak(56,203,87,204),'f8f8f8'); o.zet(o.vak(56,205,87,205),'8888a0')
    b=o.a.copy(); T=o.is_('183838')
    for y in range(108,156):                                         # zijkanten van het dak: 6 pixels smaller aan de achterkant
        k=round((156-y)/48*6)
        if not k: continue
        for s in(0,1):
            rij=b[y] if not s else b[y,::-1]; n=rij.copy(); L=22; vrij=[x for x in range(4,L) ]
            q=[int(round(4+(x-4-k)*(L-4)/(L-4-k))) for x in range(4+k,L)]
            if hout[y,4:L].any() if not s else hout[y,::-1][4:L].any(): e=int(np.argmax(hout[y] if not s else hout[y,::-1])); L=max(4+k+2,e); q=[min(L-1,int(4+(x-4-k)*(L-4)/max(1,L-4-k))) for x in range(4+k,L)]
            n[4:4+k]=0; n[4+k:L]=rij[q]; n[4+k]=(*h('183838'),255); 
            if s: o.a[y,::-1][:L]=n[:L]
            else: o.a[y,:L]=n[:L]
    for s in(0,1): r=o.a if not s else o.a[:,::-1]; r[106:109,:12]=0; r[108:112,:11]=0
    o.a[...,3]=np.minimum(o.a[...,3],o.oud[...,3]); o.a[o.a[...,3]==0]=0; o.vol=o.a[...,3]>0
    o.zet(o.is_('80d058','48a050','287050','205048')&(o.vak(0,106,20,156)|o.vak(123,106,143,156))&~np.logical_and.reduce(buur(o.vol)),'183838')
def tuin(o):
    for y in(15,16,31,32,47,48): o.zet(o.is_('c08050','e8b070')&o.vak(6,y,73,y),'905840')
    o.zet(eiland(o.is_('e8b070'),5)&o.vak(6,10,73,52),'c08050')
DOE=dict(g_koepel=koepel,g_klok=klok,g_zuilen=zuilen,g_terras_geel=lambda o:(terras(o,'d8a038'),o.zet(o.is_('d8b080'),'d8a038')),g_terras_roze=lambda o:terras(o,'c87080'),g_ovaal=ovaal,g_punt=punt,g_markthal=markthal,g_bamboe=bamboe,s_reus=reus,g_g_blad=gym,s_tuin=tuin,g_mart=lambda o:o.zet(o.is_('e8b070'),'c08050'),g_pc_missie=lambda o:[o.zet(o.is_(a)&(o.y>60),b) for a,b in(('e84088','d03848'),('f8d848','f8d050'),('b8f0f8','88c8e8'),('b8a0a0','e0d0b8'))],
  s_struik=lambda o:loof(o,True,keer=1),s_bougain=lambda o:loof(o,True,keer=1),g_balkon2=huis(91,93),g_balkonr=huis(91,93),g_galerij=huis(67,69,True))
GELIJK=dict(zip('402030 183838 182830 204838 281838 483858 685070 604048 884860 f8d848 f8d048 f8e060 f8f8b0 f8c868 f8f0a0 f0c890 d09860 b07048 387088 4078b8 385888 283868 283068 581840 b8f0f8 70c0e8 704030 483020 b8b0c0 306870 a0e0c0 c04888'.split(),
                '482838 183840 183840 205048 403858 403858 403858 482838 a04840 f8d050 f8d050 f8d050 f8e8a0 f8d050 f8e8a0 e8b070 c08050 c08050 409088 3880d0 3058a0 403858 3058a0 482838 c8f0f8 88c8e8 683838 482838 c0c0d0 205048 a8e0c8 e84088'.split()))
L,W1,W2,W3,T1,T2,T3,G1,GD,R1,R2,Y1,Y2,GR,SCH='403858 f8f8f8 c0c0d0 8888a0 a8e0c8 68b8a8 409088 88c8e8 287050 f06050 d03848 f8d050 d8a038 48a050 c88878'.split()
def bus(o):
    """nieuw getekend (Jordi: "duidelijk wat vakken aan elkaar geplakt ipv een geheel"): één romp met ronde hoeken en schuine voorruit, dak dat in de zijkant overloopt,
    ramen in één band, streep van achter tot neus, wielen onder de romp. 15 kleuren, zelfde maat"""
    x,y=o.x,o.y; o.a[:]=0; o.vol=np.zeros_like(o.vol)
    def v(m,k): o.a[m]=(*h(k),255); o.vol|=m
    B=o.vak; rand=lambda m:m&~np.logical_and.reduce(buur(m))
    # grondschaduw
    v(B(6,48,62,51)&~(B(6,51,7,51)|B(62,51,62,51)),SCH)
    # romp: linker- en rechterrand per rij
    xl=np.full(o.H,3.); xr=np.full(o.H,61.)
    for q in range(o.H):
        if q<15: xl[q]=3+6-np.sqrt(max(0,36-(15-q)**2))
        if q>=46: xl[q]=3+(q-45)
        if q<13: xr[q]=48+np.sqrt(max(0,49-(16-q)**2)) if q>=9 else 0
        elif q<34: xr[q]=54.5+(q-13)*5.5/21
        elif q<37: xr[q]=60.5
        if q>=46: xr[q]=61-(q-45)
    R=(x>=np.round(xl[y]))&(x<=np.round(xr[y]))&(y>=9)&(y<=47); bin=R&~rand(R)
    v(R,T2)
    # dak: licht bovenvlak, loopt via een zachte bocht over in de zijkant
    kant=20
    v(bin&(y<kant),W1); v(bin&(y>=kant-3)&(y<kant),W2); v(bin&(y==kant),W3); v(bin&(y==kant+1),T1)
    v(bin&(y<kant)&(x>=xr[y]-2),W2)
    v(bin&(y>=43),T3); v(bin&(y>kant+1)&(x<=4),T3)
    # ramen: één band met dunne stijlen; voorruit loopt schuin mee met de neus
    band=B(7,24,52,34)&~(B(7,24,7,24)|B(7,34,7,34)); v(band,L); glas=B(8,25,51,33)&~B(8,25,8,25)
    for s in(18,29,40): glas&=x!=s
    voor=bin&(y>=24)&(y<=34)&(x>=54); v(voor,L); vg=voor&(y>=25)&(y<=33)&(x>=55); glas|=vg
    v(glas,G1); v(glas&(y==25),T3)
    d=x+y; v(glas&(((d>=44)&(d<=46))|((d>=74)&(d<=76))|(d==88))&~((x>18)&(x<29))&(y>25),W1)
    # deur tussen de wielen: alleen een lijn in de rompkleur
    v((B(29,35,29,46)|B(40,35,40,46)),T3)
    # streep van achter tot neus
    g=np.round(38.6-1.3*np.cos((x-15)*2*np.pi/16.)).astype(int); s=bin&(x>=4)&(x<=56); v(s&(y>=g)&(y<=g+1),Y1); v(s&(y>=g+2)&(y<43),R1); v(s&(y==42)&(y>=g+2),R2)
    # neus: koplamp en bumper lopen mee
    v(bin&B(57,37,60,42),T3); v(bin&B(57,37,60,41),L); v(bin&B(58,38,60,40),Y1); v(bin&B(58,38,59,38),W1); [v(bin&((x>=55)|(x<=7))&(y==q),k) for q,k in((42,L),(43,W2),(44,W3),(45,L))]
    v((B(29,38,29,42)|B(40,38,40,42))&(y>=g+2),R2); v((B(29,37,29,42)|B(40,37,40,42))&(y>=g)&(y<=g+1),Y2); v(B(36,36,38,36),L)      # deurlijnen lopen door de streep, met klink
    v(rand(R),L)
    # wielen: de romp valt eroverheen (wielkast)
    for cx in(15,47):
        d=(x-cx)**2+(y-47)**2; v(((x-cx)**2+(y-46)**2<=44)&R&(y>=40),L)
        v((d<=34)&(y>=42),L); v((d<=11)&(y>=43),W3); v((d<=11)&(y>=43)&(y<=46)&(x<=cx),W2); v(d==0,L)
    # bagage: drie verschillende stukken, tegen elkaar aan, achter de dakrail
    def stuk(m,licht,mid,top): v(m,mid); v(m&(y<=top),licht); v(rand(m),L)
    groen=B(31,5,46,15)&~(B(31,5,31,5)|B(46,5,46,5)); rood=B(9,4,19,15)&~B(9,4,9,4)
    zak=((x-26)/7.4)**2+((y-9.5)/7.4)**2<1; zak&=y<=15
    v(B(8,15,48,17)&bin,W3)
    stuk(groen,GR,GD,8); v(B(38,6,39,14),Y2); v(B(38,6,39,8),Y1)
    stuk(rood,R1,R2,8); v(B(13,10,16,10),L)
    stuk(zak,Y1,Y2,9); v(B(24,2,28,3),L); v(B(25,2,27,2),Y1); v(B(24,4,28,4),R2)
    v(B(7,14,49,14),W2); v(B(7,15,49,15),L); v(B(7,13,7,17)|B(49,13,49,17)|B(21,15,21,17)|B(35,15,35,17),L)
    assert len({tuple(q) for q in o.a[o.vol][:,:3]})<=15
FIGUUR=('s_bus','s_taxi','s_taxi2','s_korjaal','s_korjaal2')
def poets(n):
    o=A(n)
    if n=='s_bus': bus(o)
    if n in DOE: DOE[n](o); assert (o.a[...,3]==o.oud[...,3]).all() or n=='g_g_blad' and (o.a[...,3]<=o.oud[...,3]).all(),n
    if n not in FIGUUR:                                          # bijna gelijke kleuren gelijktrekken: minder paletten per tegel, dus geen verkleurde pixels
        if n.startswith('g_terras'): [o.zet(o.is_(a),b) for a,b in(('d8b080','c0c0d0'),('f0d8b0','e8e8e8'),('f8f0d8','f8f8f8'))]
        for a,b in GELIJK.items(): o.zet(o.is_(a),b)
    return o.a
if __name__=='__main__':
    import sys
    for f in sorted(os.listdir(MAP)): n=f[:-4]; Image.fromarray(poets(n)).save(f'{sys.argv[1]}/{f}')
