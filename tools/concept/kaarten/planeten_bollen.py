"""De planeten van gym 8 als rollende bollen: src/gym_planeten.c tekent ze zelf uit een textuur (64x64, naadloos) met deze tabellen, dus je ziet het oppervlak onder je voeten doorlopen.
Maakt graphics/gym_planeten/: <gezicht>.bin (textuur), .pal per gezicht, plek.bin + licht.bin (bol), ring.png en pijl.png. python3 -B planeten_bollen.py [vel.png]"""
from planeten_decor import *
UIT_=REPO+'graphics/gym_planeten/'
# kleurindeling: 0 doorzichtig, 1 rand, 2-13 drie stoffen x vier tinten, 14 en 15 geven zelf licht
def T_(s,n=64):
    """naadloze golvende ruis 0..1"""
    yy,xx=np.mgrid[0:n,0:n]*2*np.pi/n; r=np.random.RandomState(s); o=np.zeros((n,n))
    for k in range(18): a,b=r.randint(-4,5,2); w=1/(1+math.hypot(a,b))**.9 if a or b else 0; o+=w*np.sin(a*xx+b*yy+r.rand()*6.28)
    return (o-o.min())/(o.max()-o.min())
def krater(t,s,n,k,rand,r0=2.5,r1=6):
    r=np.random.RandomState(s); yy,xx=np.mgrid[0:64,0:64]; q=[]
    for _ in range(4000):
        x,y,R=r.randint(64),r.randint(64),r.uniform(r0,r1)
        if len(q)<n and all(math.hypot((x-a+32)%64-32,(y-b+32)%64-32)>R+c+2 for a,b,c in q): q.append((x,y,R))
    for x,y,R in q: d=np.hypot((xx-x+32)%64-32,(yy-y+32)%64-32); t[d<R]=rand; t[d<R-1.4]=k
def tegels(n=9,s=1):
    yy,xx=np.mgrid[0:64,0:64]; r=np.random.RandomState(s); p=r.rand(n,2)*64; D=np.stack([np.hypot((xx-a+32)%64-32,(yy-b+32)%64-32) for a,b in p]); S=np.sort(D,0); return S[1]-S[0],D.argmin(0)
def aarde(): t=np.zeros((64,64),int); q=T_(3); t[q>.56]=1; w=T_(11); t[w>.80]=2; return t
def zand(): t=np.zeros((64,64),int); q=T_(5); t[q>.62]=1; krater(t,2,9,2,1); return t
def ijs(): e,_=tegels(13,4); t=np.zeros((64,64),int); t[T_(8)>.62]=1; t[e<1.5]=2; return t
def gas(): yy,xx=np.mgrid[0:64,0:64]; q=np.sin(yy*2*np.pi/64*4+1.6*np.sin(xx*2*np.pi/64+1)+.5*np.sin(xx*2*np.pi/64*3)); t=np.where(q>.35,0,np.where(q>-.45,1,2)); d=np.hypot((xx-20)/1.7,yy-37); t[d<5]=2; t[d<3]=0; return t
def lava(): e,_=tegels(12,7); t=np.zeros((64,64),int); t[T_(9)>.6]=1; t[e<2.6]=3; t[e<1.1]=4; return t
def goud_(): e,k=tegels(16,9); t=(k%2).astype(int); t[e<1.4]=2; krater(t,4,4,4,2,2.2,3); return t
def snoep(): yy,xx=np.mgrid[0:64,0:64]; q=(xx+yy+3*np.sin(xx*2*np.pi/32))%32; t=np.where(q<12,0,np.where(q<16,2,np.where(q<28,1,2))); return t
def jungle(): t=np.zeros((64,64),int); q=T_(14); t[q>.5]=1; t[abs(q-.5)<.035]=2; krater(t,6,7,4,1,1.4,2.2); return t
def stad():
    r=np.random.RandomState(3); t=np.zeros((64,64),int)
    for y in range(0,64,8):
        for x in range(0,64,8):
            k=r.randint(3); t[y:y+7,x:x+7]=(0,1,0)[k]
            for j in range(1,6,2):
                for i in range(1,6,2):
                    if r.rand()<.45: t[y+j,x+i]=3 if r.rand()<.75 else 4
            t[y+7,x:x+8]=2; t[y:y+8,x+7]=2
    return t
GEZICHT=dict(aarde=(aarde,[BLW,GRAS,hx('fffff8','e8f0f8','b0c8e8','7088c0','384878')],(255,255,255),(255,255,255)),
 zand=(zand,[hx('ffd8a0','e8a870','c07850','885040','482838'),hx('fff0c8','f8c890','d89868','a06850','583040'),hx('d89868','b87050','905040','603838','381c28')],WIT,WIT),
 ijs=(ijs,[hx('fffff8','d8f0f8','a8d0f0','78a0d8','405088'),hx('e8f8f8','b8e0f8','88b8e8','6088c0','384878'),hx('98d0f0','68a8e0','4880c0','385898','203060')],WIT,WIT),
 gas=(gas,[hx('fff8d8','f8e0a8','e0b878','a88058','503838'),hx('f8d0a0','e8a070','c07858','885048','482c38'),hx('e89880','d06858','a04850','703448','381c30')],WIT,WIT),
 lava=(lava,[hx('907888','685068','483850','30243c','180c24'),hx('a88890','785870','584058','382840','200c28'),hx('907888','685068','483850','30243c','180c24')],(248,96,40),(248,216,88)),
 goud=(goud_,[GOUD,hx('f8e8a0','e8c050','c08830','805028','402030'),hx('d8a840','b07830','805028','583828','302030')],WIT,(255,248,216)),
 snoep=(snoep,[MAGR,hx('fff8f8','f8e0f0','e0b0d8','a878b0','583868'),PAARS],WIT,WIT),
 jungle=(jungle,[BLAD,GRAS,hx('c8f0d8','78c8a8','489880','306860','183840')],WIT,(224,248,184)),
 stad=(stad,[IJZ,hx('b8c0e0','8088b8','585c90','383c68','1c1c40'),hx('6070a0','485088','343868','24264c','141430')],(248,216,88),(120,232,240)))
NAAM=list(GEZICHT)
def tabel():
    """plek: verschuiving in de textuur; licht: 0 buiten, 1 rand, anders 1 + tint"""
    pl=np.zeros((32,32),np.uint16); li=np.zeros((32,32),np.uint8)
    for y in range(32):
        for x in range(32):
            i,j=(x-15.5)/15.6,(y-15.5)/15.6; d=math.hypot(i,j)
            if d>=1: continue
            z=math.sqrt(1-d*d); th=math.acos(z); f=th/d*15.5 if d else 0; pl[y,x]=(round(j*f)&63)<<6|round(i*f)&63; l=-.46*i-.52*j+.72*z; li[y,x]=1 if d>.945 else 2+(0 if l>.86 else 1 if l>.52 else 2 if l>.14 else 3)
    return pl,li
PLEK,LICHT_=tabel()
def bol_(n,u=0,v=0):
    """dezelfde berekening als in C, met kleurnummers als uitvoer"""
    t=GEZICHT[n][0](); u_=(PLEK&63)+u&63; v_=(PLEK>>6)+v&63; m=t[v_,u_]; o=np.where(m<3,m*4+LICHT_,11+m); o=np.where(LICHT_==1,1,o); return np.where(LICHT_==0,0,o)
def kleur(n):
    _,R,a,b=GEZICHT[n]; K=[(255,0,255),(20,12,48)]+[tuple(c[:3]) for r in R for c in r[:4]]+[tuple(a[:3]),tuple(b[:3])]; return np.array([[v&0xF8 for v in c] for c in K],np.uint8)
def ring():
    """voorste helft van de ring en wat er links en rechts achter de bol uitsteekt, 64x32"""
    a=np.zeros((32,64),int)
    for y in range(32):
        for x in range(64):
            i=x-31.5; j=(y-15.5)+i*.16; e=math.hypot(i,j*3.7)/24.5; bol__=math.hypot(i,y-15.5)<15.4
            if .74<e<1.06 and not(bol__ and j<0): a[y,x]=1 if e>.99 or e<.79 else 2 if e<.84 else 4 if .89<e<.92 else 3
    return a
def pijltje():
    """pijl omhoog en pijl naar rechts, elk 16x16"""
    o=[]
    A=['.......aa.......','......abba......','.....abccba.....','....abccccba....','...abccddccba...','..abccdaadccba..','..acdda..addca..','..aaaa....aaaa..']
    a=np.zeros((16,16),int)
    for j,r in enumerate(A):
        for i,q in enumerate(r): a[4+j,i]={'.':0,'a':1,'b':2,'c':3,'d':4}[q]
    return np.vstack([a,np.rot90(a,-1)])
RK=[(255,0,255),(20,12,48),(255,248,192),(248,216,88),(216,160,56)]
def png(a,K,naam): im=Image.fromarray(a.astype(np.uint8)); im.putpalette(sum([[v&0xF8 for v in c[:3]] for c in list(K)+[(0,0,0)]*(16-len(K))],[])); im.save(UIT_+naam,bits=4)
def schrijf():
    os.makedirs(UIT_,exist_ok=True); te=lambda a:a.reshape(4,8,4,8).transpose(0,2,1,3); te(PLEK).astype('<u2').tofile(UIT_+'plek.bin'); te(LICHT_).tofile(UIT_+'licht.bin'); png(ring(),RK,'ring.png'); png(pijltje(),RK,'pijl.png')
    for n in NAAM: GEZICHT[n][0]().astype(np.uint8).tofile(UIT_+n+'.bin'); K=kleur(n).astype(int)>>3; (K[:,0]|K[:,1]<<5|K[:,2]<<10).astype('<u2').tofile(UIT_+n+'.gbapal.bin')
def beeld(n,u=0,v=0): b=bol_(n,u,v); a=np.zeros((32,32,4),np.uint8); a[...,:3]=kleur(n)[b]; a[...,3]=np.where(b>0,255,0); c=C(32,32); c.a=a; return c
def ringbeeld(): a=ring(); c=C(64,32); c.a[...,:3]=np.array(RK,np.uint8)[a]; c.a[...,3]=np.where(a>0,255,0); return c
if __name__=='__main__':
    schrijf()
    if len(sys.argv)>1:
        S=C(9*40+8,6*40); S.r(0,0,S.w-1,S.h-1,RUIMTE[4])
        for i,n in enumerate(NAAM):
            for k in range(6): S.at(beeld(n,k*8 if k<3 else 0,(k-3)*8 if k>2 else 0),6+i*40,4+k*40)
            if n=='gas': [S.at(ringbeeld(),6+i*40-16,4+k*40) for k in range(6)]
        Image.fromarray(S.a[...,:3]).resize((S.w*3,S.h*3),0).save(sys.argv[1])
