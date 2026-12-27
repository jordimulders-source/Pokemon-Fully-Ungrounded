"""Spullen voor La Caltura r9 (27 dec), na Jordi: 'er zijn nog steeds allerlei assets die uit de toon vallen, die dingen in het gras, geen idee wat het zijn,
opgestapelde dingen, bloempotten, dingen die in de markt verkocht worden lijken erg willekeurig'. Regels: je ziet in één oogopslag wat het is, het heeft een reden
om daar te staan, en waar Emerald er zelf een tekening voor heeft is dat de basis (manden, kruiken, bloemen, hoog gras), alleen in onze kleuren.
python3 spullen9.py <uit.png> = proefvel"""
import spullen,kleurset
from spullen import *
_k=lambda s:{p[0]:hx(p[2:])[0] for p in s.split()}
def plak(c,x,y,rijen,kl):
    for j,r in enumerate(rijen):
        for i,q in enumerate(r):
            if q in kl: c.p(x+i,y+j,kl[q])
# uit de tilesets van Emerald (general en slateport), letter = kleur
GRAS_E='abbaababacaababd abebabbebababbeb bbedbbbeebbdbeeb bbbedbbefbbbdebd bebeebbddbebeebd bdbdedbdbeebddbb bbdbedbdbebbbbbb bbdbdbbbeebbbbdb bdbbbebbddbebdba abdfbdebdbeebdba abdbfbebdbedbfbb bbbbfbeefeebfbeb bbbebbdebeebfeef abbdebddbddbbebf ffbbeebbdddbedba fdbfeebbddbbddbf'.split()
BLOEM_E='aaaaaaaaaaaaaaaa aaaaaaaaaaaaaaaa aaaaaccddcaaaaaa aaaacddeeddcaaaa aacffddeeddfccca acgggffddffcgggc acggcccffcddcggf aacddfccddeeddfh hddeeddfddeeddfh hddeeddfffddffha ahfddffchfffffha accffcfhgfcccgca afggcfhffhfcggfa hfgcfhhhhhhfgcfa ahffhhaaahhhffha aahhaaaaaaaahhaa'.split()
KRUIK_E='....ccccc....... ...cdddecc...... ..cdcccceccc.... .ccdcccccecc.... .cfcdccccccgc... .cfgceccccgcf... cfgggceeegcffffc cfgddgccccfffffc cfgddgggfffffffc cfggggggfffffffc .cfgggggffffffc. .cffggffffffffc. ..cffffffffffc.. ...ccffffffcc... .....cccccc..... ................'.split()
KRUIK_E[4]='.cfcdccccccgcfc.'; KRUIK_E[5]='.cfgceccccgcffc.'; KRUIK_E[3]='.ccdcccccecccc..'
MAND_E='.....ccccc...... ...ccddddecc.... ..cddfffffdec... .ceffghghhffdc.. .cdjghghhhhjfc.. cefhhghghhhjjec. cdjhhhhhhhjjjdc. cdjhhhhjhjhjjdc. cfdjhhjhjhjjefc. cfdjjjhjhjjjdfc. cfcddjjjjjddcfc. .cfccdddddccfc.. .cfffcccccfffc.. ..cfffffffffc... ...ccfffffcc.... .....ccccc......'.split()
GR=_k('b=80d058 d=48a050 e=c8f078 f=287050 a=80d058 c=48a050'); GEEL=_k('b=e0c878 d=98a048 e=687838 f=98a048 a=e0c878 c=e0c878')
def hooggras(groen=False):
    """het hoge gras van Emerald, een hele cel vol sprieten; geel op de hoogte, groen op de bodem"""
    c=C(16,16); plak(c,0,0,GRAS_E,dict(b=hx('48a050')[0],d=hx('a0d070')[0],e=hx('c8f078')[0],f=hx('287050')[0],a=hx('48a050')[0],c=hx('48a050')[0]) if groen else GEEL); return c
def bloemen(R=ROOD):
    """bloemen in de grond, uit Emerald"""
    c=C(16,16); plak(c,0,0,BLOEM_E,{**_k('c=48a050 f=287050 g=80d058 h=287050'),'d':R[0],'e':R[2]}); return kleurset.tuin(c)
def mand(c,x,y,W_):
    """mand met bessen, van schuin boven; W_ = (licht, vol, donker)"""
    plak(c,x,y-15,MAND_E,{**_k('c=482838 d=f8e8a0 e=e8b070 f=905840'),'g':W_[0],'h':W_[1],'j':W_[2]}); c.r(x+3,y-2,x+10,y-2,hx('c08050')[0])
def kruik(c,x,y,B=None):
    plak(c,x,y-14,KRUIK_E,_k('c=482838 d=f8e8a0 e=e8b070 f=c08050 g=f8e8a0'))
    for j in (8,9,10,11,12):                                     # schaduwkant van de buik
        for i in range(9+(j>10),15): q=KRUIK_E[j][i]; q=='f' and i>=(13 if j<9 else 12 if j<10 else 10) and c.p(x+i,y-14+j,hx('905840')[0])
    if B is not None:
        for j in (8,9):
            for i in range(16): KRUIK_E[j][i] in 'fg' and c.p(x+i,y-14+j,B[1] if i<11 else B[2])
BES_E=('..xx..','.xabx.','xaabbx','xabbbx','xbbbcx','.xccx.')
def fruitmand(c,x,y,W_):
    """platte rieten mand vol losse ronde bessen: elke bes is apart te zien, met een steeltje"""
    c.r(x+1,y-8,x+14,y,RAND); c.r(x+2,y-7,x+13,y-1,hx('c08050')[0]); c.r(x+2,y-7,x+13,y-7,hx('e8b070')[0])
    for q in range(x+3,x+13,3): c.r(q,y-5,q,y-2,hx('905840')[0])
    for dx,dy in ((3,-11),(8,-11),(0,-7),(5,-7),(10,-7)):
        plak(c,x+dx,y+dy-5,BES_E,dict(x=RAND,a=W_[0],b=W_[1],c=W_[2]))
        c.r(x+dx+2,y+dy-6,x+dx+3,y+dy-5,hx('48a050')[0])
FLES_E=('....xxxx....','....xkkx....','....xxxx....','.....gg.....','....xwgx....','...xwggsx...','..xwggggsx..','.xwaaaaabsx.','.xwaabbbbcx.','.xwaabbbbcx.','.xwabbbbbcx.','.xwabbbbccx.','.xsbbbbcccx.','..xssccccx..','...xxxxxx...')
def fles(c,x,y,W_):
    """buikig flesje met een kurk, zoals een drankje"""
    plak(c,x+2,y-14,FLES_E,dict(x=RAND,k=hx('e8b070')[0],g=hx('f8f8f8')[0],w=hx('f8f8f8')[0],s=hx('b8b0c0')[0],a=W_[0],b=W_[1],c=W_[2]))
STEEN_E=('..xxxxxxxx..','.xaaaabbbbx.','xaaaabbbbccx','xxxxxxxxxxxx','xaaxbbbbxccx','.xaaxbbxccx.','..xaxbbxcx..','...xaxxcx...','....xaxx....','.....xx.....')
def evosteen(c,x,y,W_):
    """geslepen steen op een kussen: platte bovenkant, facetten en een punt"""
    c.r(x+1,y-4,x+14,y,RAND); c.r(x+2,y-3,x+13,y-3,hx('f8f8f8')[0]); c.r(x+2,y-2,x+13,y-1,hx('e8b070')[0])
    plak(c,x+2,y-13,[q.replace('x','x') for q in STEEN_E],dict(x=RAND,a=W_[0],b=W_[1],c=W_[2]))
VUUR=hx('f8a088','f06050','d03848'); WATER=hx('98e0f8','50b0e8','3880d0'); BLAD2=hx('c8f078','80d058','48a050'); DONDER=hx('f8e8a0','f8c868','e8b070')
def deken(c,x,y0,y1,A):
    """geweven doek dat aan de balk hangt: brede banen, een ruitjesrand en franje; plooi aan de rechterkant"""
    b=[A[0]]*3+[A[1]]+[A[2]]*2+['ruit']*3+[A[2]]*2+[A[1]]+[A[0]]*3; n=y1-y0
    for j in range(n):
        for i in range(14):
            q=b[j*len(b)//n]; R=q if not isinstance(q,str) else (A[3] if (i+(j-n//2)*(1 if j>n//2 else -1))%4<2 else A[1]); t=0 if i<2 else 1 if i<6 else 2 if i<8 else 1 if i<12 else 2
            c.p(x+1+i,y0+j,R[t])
        c.p(x,y0+j,RAND); c.p(x+15,y0+j,RAND)
    for i in range(14): c.p(x+1+i,y1,RAND if i%2 else A[1][1]); i%2 and c.p(x+1+i,y1+1,RAND)
KA=hx('f8f8f8','f8e8a0','e8b070','c08050','482838')
WAAR9=dict(bes=lambda c,x,i: fruitmand(c,x,57,(hx('f8a088','f06050','d03848'),hx('f8e8a0','f8c868','e8b070'),hx('c8f078','80d058','48a050'))[i%3]),
 drank=lambda c,x,i: c.r(x,56,x+15,56,PLANK[0]) or c.r(x,57,x+15,57,RAND) or fles(c,x,56,(hx('f8a088','f06050','d03848'),hx('98e0f8','50b0e8','3880d0'),hx('f8e8a0','f8c868','e8b070'))[i%3]),
 steen=lambda c,x,i: evosteen(c,x,57,(VUUR,WATER,DONDER,BLAD2)[i%4]),
 deken=lambda c,x,i: deken(c,x,40,55,((ROOD,KA,ROOD,KA),(BLAD_,KA,BLAD_,KA))[i%2]))
def kraam9(K=ROOD,s='bes',W=48,vorm='luifel',n=0):
    """het zeil van r8, maar met een diepe tafel waar je van boven op kijkt; elke kraam verkoopt één soort waar"""
    WAAR['leeg']=lambda *a:None; o=spullen.kraam(K,'leeg',W,vorm); c=o
    boven=c.a[:38].copy(); c.r(5,37,W-6,61,RAND); c.r(5,37,W-6,41,DONK[1])
    if s=='deken': c.r(5,37,W-6,55,DONK[1])
    else: c.r(5,42,W-6,57,PLANK[1]); c.r(5,42,W-6,42,PLANK[0]); [c.r(5,y,W-6,y,PLANK[2]) for y in (47,52)]
    c.r(4,57,W-5,57,PLANK[0]); c.r(4,58,W-5,61,HOUT[2]); c.r(4,61,W-5,61,HOUT[3])
    for i,x in enumerate(range(8,W-15,16)): WAAR9[s](c,x,i+n)
    for x in (2,W-6): c.r(x-1,33,x+4,62,RAND); c.r(x,33,x+3,61,HOUT[1]); c.r(x,33,x,61,HOUT[0]); c.r(x+3,33,x+3,61,HOUT[2])
    m=boven[...,3]>0; m[:, :]&=True; q=c.a[:38]; z=boven[:37]; k=(np.arange(37)[:,None]<=36)&(z[...,3]>0)&~((z[...,:3]==np.array(DONK[1][:3])).all(2)|(z[...,:3]==np.array(DONK[2][:3])).all(2)); q[:37][k]=z[k]
    kleurset.tuin(c,38) if s!='steen' else kleurset.vast(c.a)
    if s=='steen':                                              # elke steen die niet blauw is past met zijn kussen in één palet
        for i,x in enumerate(range(8,W-15,16)):
            if (i+n)%4!=1: q=C(16,24); q.a=c.a[40:64,x:x+16].copy(); kleurset.tuin(q); c.a[40:64,x:x+16]=q.a
    c.merk=s; return c
from PIL import Image as _I
_R=__file__.split('tools/')[0]+'graphics/object_events/pics/berry_trees/'
PALN=dict(occa='npc_3',tamato='npc_3')      # groene plant met rode of gele bessen
def bessenboom(c,x,y,n='sitrus'):
    """volgroeide bessenplant uit de game (laatste stadium), 16x32; y = onderrand"""
    a=np.array(_I.open(_R+n+'.png'))[:32,80:96]; p=[tuple(map(int,l.split())) for l in open(_R.replace('pics/berry_trees/','palettes/')+PALN[n]+'.pal').read().split('\n')[3:19]]
    B_=hx('f06050','905840') if n=='occa' else hx('f8c868','c08050')
    for j,i in zip(*np.nonzero(a)):
        q=p[a[j,i]]; bes=i in(*range(2,7),*range(9,15)) and 12<j<20 and (q[0]>q[1]+20 if n=='occa' else q[2]>q[1]); c.p(x+int(i),y-31+int(j),B_[0 if sum(q)>200 else 1] if bes else q)
def bessentuin(n=('occa','tamato','occa'),B=5):
    """omheind bessentuintje: laag houten hek, losse aarde met bessenplanten"""
    W,H=B*16,64; c=C(W,H); A=hx('c08050','905840','e8b070')
    for y in range(12,H-6):
        for x in range(6,W-6):
            q=(x*7+(y//4)*3)%16; c.p(x,y,A[1] if y%8 in(2,3) and q<11 or y<15 else A[2] if y%8==5 and q in(2,3,9) else A[0])
    def lat(x0,x1,y):
        for d in (0,5): c.r(x0,y-9+d,x1,y-7+d,RAND); c.r(x0,y-9+d,x1,y-8+d,PLANK[1] if d else PLANK[0])
    def pa(x,y): c.r(x,y-12,x+4,y,RAND); c.r(x+1,y-11,x+3,y-1,PLANK[1]); c.r(x+1,y-11,x+3,y-10,PLANK[0]); c.r(x+3,y-9,x+3,y-1,HOUT[2])
    def zij(x,y0,y1): c.r(x,y0,x+4,y1,RAND); c.r(x+1,y0,x+2,y1,PLANK[0]); c.r(x+3,y0,x+3,y1,PLANK[2])
    lat(5,W-6,15); [zij(x,10,H-4) for x in (1,W-6)]
    for x in list(range(1,W-15,16))+[W-6]: pa(x,15)
    from eigen import bush
    for rij,(y,R) in enumerate(((31,ROOD),(48,OKER))):              # twee rijen bessenstruiken, elke rij een eigen bes
        for q in range((W-12)//16):
            o=bush(1); x=8+q*16; c.r(x+2,y-1,x+13,y,A[1])
            for b,h in ((3,5),(9,3),(11,9),(5,10)): o.r(x0:=b,h,b+2,h+2,R[2]); o.r(b,h,b+1,h+1,R[1]); o.p(b,h,R[0])
            m=o.a[...,3]>0; c.a[y-15:y+1,x:x+16][m]=o.a[m]
    for y in (31,47): pa(1,y); pa(W-6,y)
    lat(5,W-6,H-1)
    for x in list(range(1,W-15,16))+[W-6]: pa(x,H-1)
    c.a[:,W-8:]=c.a[:,:8][:,::-1]                               # rechts is het spiegelbeeld van links: halve prijs in tegels
    c.merk='tuin'; return kleurset.tuin(c)
SHIRT='.xxxx..xxxx. xabbcxxabbcx xabbbccbbbcx xabbbbbbbbcx xbbbbbbbbbcx xccbbbbbbccx .xxabbbbcxx. ..xabbbbcx.. ..xabbbbcx.. ..xabbbbcx.. ..xabbbbcx.. ..xbbbbccx.. ..xccccccx.. ..xxxxxxxx..'.split()
BROEK='..xxxxxxxx.. ..xabbbbcx.. ..xaabbbcx.. ..xabbbbcx.. ..xabbcbcx.. ..xabxxbcx.. ..xabxxbcx.. ..xabxxbcx.. ..xabxxbcx.. ..xabxxbcx.. ..xabxxbcx.. ..xabxxbcx.. ..xccxxccx.. ..xxxxxxxx..'.split()
LAKEN='xxxxxxxxxxxx xabbcabbbcbx xabbcabbbcbx xabbcabbbcbx xabbcabbbcbx xabbcabbbcbx xabbcabbbcbx xabbcabbbcbx xabbcabbbcbx xabbcabbbcbx xabbcabbbcbx xabbcabbbcbx xbbcxabbccbx .xxx.xxxxxx.'.split()
def was(W=80):
    """was aan de lijn: trui, broek, laken, truitje; elk met twee knijpers"""
    c=C(W,48)
    for x in (0,W-8): voet(c,x,46); paal(c,x,6,41,HOUT)
    c.r(7,11,W-8,11,RAND)
    for i,(v,R) in enumerate(((SHIRT,ROOD),(LAKEN,hx('f8f8f8','f8f8f8','b8b0c0')),(BROEK,hx('f8e8a0','f8c868','e8b070')),(SHIRT,BLAD_))[:(W-16)//16]):
        x=10+i*16; plak(c,x,12,v,dict(x=RAND,a=R[0],b=R[1],c=R[2]))
        for q in (2,9): c.r(x+q,9,x+q,13,PLANK[0]); c.r(x+q+1,9,x+q+1,13,RAND)
    return kleurset.tuin(c)
def parasol9(K=ROOD):
    """terrastafel onder een parasol die je schuin van boven ziet: een bol doek met een punt, vijf banen en een geschulpte rand"""
    o=spullen.parasol(K); c=C(48,48); c.a[36:]=o.a[36:]; c.r(21,40,26,46,RAND); c.r(22,40,23,45,HOUT[1]); c.r(24,40,25,45,HOUT[2])
    spullen.ell(c,23.5,38,12,5.6,lambda d,i,j: RAND); spullen.ell(c,23.5,36,12,5.6,lambda d,i,j: RAND if d>.86 else PLANK[0] if j<0 else PLANK[1])
    c.r(22,20,25,37,RAND); c.r(23,20,23,36,HOUT[0]); c.r(24,20,24,36,HOUT[2])
    vorm=np.zeros((48,48),int)
    for i in range(-22,23):
        t=i/22.5; y0=16-int(round(13*math.sqrt(max(0,1-t*t))**.9)); ys=20+int(round(5*math.sqrt(max(0,1-t*t)))); b=(math.asin(max(-1,min(1,t)))/math.pi+.5)*5; f=b%1; ys-=2 if f<.12 or f>.88 else 0
        for y in range(y0,ys+1):
            r=max(.12,min(1,(y-1)/16)) if y<17 else 1; u=max(-1,min(1,t/max(abs(t),math.sin(r*math.pi/2)))); q=min(4,int((math.asin(u)/math.pi+.5)*5)); z=0 if q==1 or q==0 and y<12 else 1 if q<3 else 2; z=min(2,z+(y>ys-3))
            c.p(24+i,y,(K if q%2==0 else KALK)[z]); vorm[y,24+i]=q+1
    for y,x in zip(*np.nonzero(vorm)):
        if any(not(0<=y+j<48 and 0<=x+i<48) or vorm[y+j,x+i]==0 for j,i in ((0,1),(0,-1),(1,0),(-1,0))): c.p(int(x),int(y),K[4])
        elif vorm[y,x]!=vorm[y,x-1] and vorm[y,x-1]: c.p(int(x),int(y),K[3])
    c.r(23,0,25,3,K[4]); c.p(24,1,HOUT[0]); return kleurset.tuin(spullen.spiegel(c,0))
def cactus(n=0):
    """zuilcactus van de hoogvlakte (zoals op de eilanden in de zoutvlakte): recht, ribbels, twee armen, een bloem bovenop"""
    c=C(16,32); G=hx('80d058','48a050','287050'); X=hx('183840')[0]
    def zuil(x,y0,y1,w):
        c.r(x+1,y0,x+w-2,y1,X); c.r(x,y0+1,x+w-1,y1,X)
        for q in range(1,w-1):
            for y in range(y0+1+(q in(1,w-2)),y1+1): c.p(x+q,y,G[0 if q==1 else 2 if q==w-2 or w>5 and q==3 else 1])
    zuil(5,3,30,7)
    if n!=1: zuil(0,11,18,5); c.r(1,18,5,20,X); c.r(2,17,5,19,G[1]); c.r(2,19,5,19,G[2])
    if n!=2: zuil(11,8,15,5); c.r(11,15,14,17,X); c.r(11,14,13,16,G[1]); c.r(11,16,13,16,G[2])
    c.r(5,30,11,30,X); c.r(7,1,9,3,ROOD[3]); c.r(7,1,8,2,ROOD[1]); return kleurset.tuin(c)
def dorstruik(seed=1):
    """dezelfde struik als eerst, in de dorre tinten van de hoogte"""
    from eigen import bush
    c=bush(seed); van=hx('c8f078','80d058','48a050','287050','183840'); a=c.a; kleurset.vast(a); naar=hx('f8e8a0','e0c878','98a048','687838','403858'); o=a.copy()
    for v,n in zip(van,naar): o[(a[...,:3]==np.array(v[:3])).all(2)&(a[...,3]>0),:3]=n[:3]
    c.a[:]=o; return c
def zitbank():
    """houten bank, van schuin boven: leuning, diepe zitting, poten"""
    c=C(32,24)
    for x in (2,25): c.r(x,14,x+4,22,RAND); c.r(x+1,15,x+3,21,HOUT[2])
    c.r(0,2,31,9,RAND); c.r(1,3,30,3,PLANK[0]); c.r(1,4,30,5,PLANK[1]); c.r(1,6,30,6,HOUT[3]); c.r(1,7,30,8,PLANK[1])
    c.r(0,10,31,18,RAND); c.a[9,6:26]=0; c.r(1,10,30,10,RAND); c.r(1,11,30,12,PLANK[0]); c.r(1,13,30,13,PLANK[2]); c.r(1,14,30,15,PLANK[0]); c.r(1,16,30,17,HOUT[2]); return c
if __name__=='__main__':
    import sys
    from PIL import Image
    im=Image.new('RGB',(300,230),(224,200,120)); x=y=4; r=0
    def veldje(f,w,h):
        c=C(w*16,h*16)
        for j in range(h):
            for i in range(w): o=f(); c.a[j*16:j*16+16,i*16:i*16+16]=o.a
        return c
    for o in (kraam9(ROOD,'bes',64),kraam9(OKER,'deken',48,'punt'),kraam9(BLW,'drank',64),kraam9(BLW,'steen',64),veldje(hooggras,3,2),veldje(lambda:hooggras(True),3,2),veldje(bloemen,2,2),veldje(lambda:bloemen(OKER),2,1),bessentuin(),was(),cactus(),cactus(1),cactus(2),zitbank(),parasol9()):
        if x+o.w>296: x=4; y+=r+6; r=0
        q=Image.fromarray(o.a.astype('uint8'),'RGBA'); im.paste(q,(x,y),q); x+=o.w+8; r=max(r,o.h)
    im.resize((im.width*5,im.height*5),0).save(sys.argv[1])
