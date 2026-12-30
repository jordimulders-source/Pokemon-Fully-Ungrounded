"""Proef voor de Dragon-gym van Las Ruincas (Jordi, 30 dec: "grote standbeelden van pseudo's die je dan met knoppen bestuurt en je dan geheel moet maken",
"maak voor de dragon maar eerst een standbeeld"): Dragonite recht van voren, in losse stukken. dragonbeeld.py <map>"""
import sys,os
from pokegebouwen2 import *
TI=(.90,.68,.46,.27,.1)
LICHT=hx('f8f4e0 ece0c0 d4c4a0 b09c7c 7c6854 342c30'); GROEN=hx('a8d8c0 78b8a4 508c84 38686c 284854 201c30'); WARM=hx('f8dca0 ecc080 d8a060 b07c4c 785038 342430')
def veelhoek(pts,z0,dik,hol=0):
    """dunne plaat in de vorm van een veelhoek (x,y); hol buigt hem naar achteren in het midden"""
    Q=[V(*p) for p in pts]
    def f(p):
        q=p[:,:2]; d=np.full(len(p),1e9); s=np.ones(len(p))
        for i in range(len(Q)):
            a,b=Q[i],Q[i-1]; e=b-a; w=q-a; t=np.clip((w@e)/(e@e),0,1); d=np.minimum(d,((w-t[:,None]*e)**2).sum(1)); c1=q[:,1]>=a[1]; c2=q[:,1]<b[1]; c3=e[0]*w[:,1]>e[1]*w[:,0]; s=np.where((c1&c2&c3)|(~c1&~c2&~c3),-s,s)
        return np.maximum(s*np.sqrt(d),np.abs(p[:,2]-z0)-dik)
    return f
def vloei(P,n=5):
    """vloeiende lijn door de punten (Catmull-Rom)"""
    Q=[V(*p) for p in P]; Q=[2*Q[0]-Q[1]]+Q+[2*Q[-1]-Q[-2]]; o=[]
    for a,b,c,d in zip(Q,Q[1:],Q[2:],Q[3:]):
        for t in np.arange(n)/n: o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[Q[-2]]
Y0=17                                                            # bovenkant van het voetstuk
B=lambda *p:(p[0],Y0+p[1],p[2])
def klauwen(P,richt,r=3.4,l=8): return [buis([B(*p),B(*(V(*p)+V(*richt)*l))],[r,.7]) for p in P]
def delen(kleur=False):
    """naam -> [Deel]; elk stuk is los te tekenen"""
    R=WARM if kleur else S2; BU=LICHT if kleur else hx('f4ecd8 e4dcc0 c8bca0 a89c88 7c7060 342c30'); VL=GROEN if kleur else hx('d4cab0 b8ae98 988f7e 786e60 544a44 342c30'); KL=LICHT
    d=lambda f,R=R,**k:Deel(f,R,k.pop('tex',None),dr=TI,**k); s=lambda f,x:(lambda p:f(p*V(x,1,1))); O={}
    O['voet']=[Deel(doos((0,Y0/2+2,0),(58,Y0/2-2,34),1),S2,plint(58,0),dr=TS),Deel(doos((0,3,0),(66,3,42),1),S2,plint(66,99),dr=TS)]
    romp=samen(ell(B(0,48,0),(37,43,29)),ell(B(0,86,0),(23,30,19)),k=16)
    O['romp']=[d(romp,tex=None),*[d(s(ell(B(29,20,6),(18,23,20)),x)) for x in (1,-1)],*[d(s(ell(B(33,6,20),(15,8.5,17)),x)) for x in (1,-1)],
        *[d(q,KL) for x in (1,-1) for q in (s(samen(*klauwen([(23,5,32),(33,5,35),(43,5,32)],(0,-.25,1),4.2,8)),x),)]]
    O['staart']=[d(buis(vloei([B(16,14,-18),B(44,10,-22),B(66,15,-14),B(80,29,-8),B(88,48,-6)]),np.linspace(1,0,21)**.75*14.5+1.2,1.5))]
    for n,x in (('arm_r',1),('arm_l',-1)):
        O[n]=[d(s(buis([B(21,84,4),B(38,72,10),B(51,60,20)],[11,10.5,10],5),x)),d(s(samen(*klauwen([(45,54,27),(52,53,28),(59,55,25)],(.12,-.75,.5),3.4,9)),x),KL)]
    for n,x in (('vleugel_r',1),('vleugel_l',-1)):
        vl=[(20,86),(34,112),(52,138),(74,134),(94,116),(104,88),(92,95),(84,82),(73,92),(62,76),(52,88),(38,74)]
        O[n]=[d(s(buis([B(18,84,-16),B(34,112,-18),B(52,139,-20),B(76,135,-20),B(95,117,-20),B(104,87,-20)],[6,5.5,5,4.2,3.4,1]),x)),
              d(s(samen(buis([B(52,137,-19),B(70,112,-19),B(84,83,-19)],[4,2.6,.9]),buis([B(50,135,-19),B(56,106,-19),B(62,77,-19)],[4,2.6,.9])),x)),d(s(veelhoek([(a,Y0+b) for a,b in vl],-22,1.6),x),VL)]
    kop=samen(ell(B(0,132,4),(25,25,23)),ell(B(0,121,21),(20,13,18)),k=10)
    O['kop']=[d(kop),d(samen(cil(B(0,151,0),7.5,15,.6,.8))),*[d(s(buis(vloei([B(9,151,8),B(24,162,8),B(41,161,9),B(56,165,9),B(63,175,8),B(57,184,6),B(48,181,6)]),np.linspace(3.7,1.7,31)),x),LICHT if kleur else BU) for x in (1,-1)]]
    O['_buik']=BU; O['_R']=R; return O
STUK=('voet','romp','staart','arm_l','arm_r','vleugel_l','vleugel_r','kop')
def verf(r,naam,i0,O,aan,u=1):
    """buikplaten, ogen, neusgaten en mond: op het oppervlak zelf"""
    P=r['P']/u; x,y,z=P[...,0],P[...,1]-Y0,P[...,2]; ax=np.abs(x); R,BU=O['_R'],O['_buik']
    if naam=='romp':
        m=ergens(r,i0)&(z>0); b=np.interp(y,[4,20,45,72,95,112],[16,25,25,18,13,12]); v=m&(ax<b); T=r['tint']; c=np.array([q+(255,) for q in BU],np.uint8); T2=np.maximum(np.clip(T,0,4)-1,0); r['img'][v&~r['rand']]=c[T2][v&~r['rand']]
        X,Y=naar(r); st_=round(10*u); g=(np.floor(Y+(X/u)**2*.004*u)+4)%st_; doe(r,v&~r['rand']&(g==0),BU[4]); doe(r,v&~r['rand']&(g==st_-1),BU[0]); rn=v&~krimp(v)&~r['rand']; doe(r,rn,R[4])
    if naam=='kop':
        m=ergens(r,i0)&~r['rand']
        for s in (-1,1):
            X,Y=naar(r); X,Y=X/u,Y/u; cx,cy=scherm(s*14.5,Y0+137,22); ex,ey=(X-cx),(Y-cy); e=m&((ex/5.6)**2+(ey/7.6)**2<1); 
            doe(r,m&((ex/6.8)**2+(ey/8.8)**2<1),R[4]); doe(r,e,hx('f8f8e8')[0]); q=m&(((ex+s*1.2)/3.6)**2+((ey+.4)/5.6)**2<1); doe(r,q&e,hx('48c8e8' if aan else '342c30')[0])
            if aan: doe(r,e,hx('48c8e8')[0]); doe(r,e&((ex/4)**2+(ey/5.8)**2<1),hx('a0f0f8')[0]); doe(r,e&((ex/2.4)**2+(ey/3.8)**2<1),hx('f8f8f8')[0])
            else: doe(r,q&e&(np.hypot(ex+s*1.2+1,ey-2)<1.5),hx('f8f8e8')[0])
            nx,ny=scherm(s*5.5,Y0+126,38); doe(r,m&(((X-nx)/1.8)**2+((Y-ny)/1.2)**2<1),R[4])
        l=m&(z>8)&(np.abs(y-(114.5+ax*ax*.016))<.9/u)&(ax<19); doe(r,l,R[5]); doe(r,np.roll(l,1,0)&m&~l,R[1])
def teken(namen=STUK,W=240,H=224,aan=False,kleur=False,grond=26,u=1):
    O=delen(kleur); D=[]; I={}
    for n in namen: I[n]=len(D); D+=O[n]
    if u!=1:
        for q in D: q.f=(lambda p,f=q.f:f(p/u)*u)
    r=beeld(W,H,D,grond=grond,fijn='rond')
    for n in namen: verf(r,n,I[n],O,aan,u)
    if 'voet' in namen and u==1: fries(r,I['voet'],Y0-4,0)
    elif 'voet' in namen: P=r['P']; m=ergens(r,I['voet'])&~r['rand']&(r['N'][...,2]>.6); l=m&trapband(P[...,1]-9*u,P[...,0],3,2); doe(r,l,S2[4]); doe(r,np.roll(l,1,0)&m&~l,S2[1])
    a=r['img']; dicht(a); a[...,:3]&=0xF8; a[a[...,3]==0]=0; return a,r
KIJK=dict(W=208,H=176,grond=22,u=.8)                              # past op één scherm van 240x160
def bijsnijden(a): y,x=np.nonzero(a[...,3]); return a[y.min():y.max()+1,x.min():x.max()+1],int(x.min()),int(y.min())
def zaal(W=320,H=304):
    """eenvoudige hal van dezelfde steen als het gymgebouw: wand met pilaren, plavuizen, een verhoging voor het beeld en rails in de vloer"""
    from terras import IN,C
    c=C(W,H); R=hx('d8d0bc c8bea8 b4a890 988c78 786c60 504650'); w=80
    c.a[...,3]=255; c.a[...,:3]=R[1]
    yy,xx=np.mgrid[0:H,0:W]; a=c.a[...,:3]; v=yy>=w; rij=(yy-w)//32; X=xx
    a[v&((yy-w)%32==31)]=R[3]; a[v&(X%32==31)]=R[3]; a[v&((yy-w)%32==0)&(X%32!=31)]=R[0]; a[v&(X%32==0)&((yy-w)%32!=31)]=R[0]; s=np.sin((X//32)*12.9+rij*78.2)*43758%1; q=v&(s<.2)&((yy-w)%32>0)&((yy-w)%32<31)&(X%32<31)&(X%32>0); a[q]=hx('c0b0a0')[0]
    m=~v; r2=yy//12; X=xx+r2%2*12; a[m]=R[3]; a[m&(yy%12==11)]=R[4]; a[m&(X%24==23)]=R[4]; a[m&(yy%12==0)&(X%24<23)]=R[2]; a[m&(yy>=w-8)]=R[2]; a[m&(yy==w-8)]=R[1]; a[m&(yy==w-1)]=R[5]; a[yy<4]=R[5]
    a[v&(yy<w+5)]=np.array([tuple(int(k*.82) for k in p) for p in a[v&(yy<w+5)]])
    for x in range(12,W,74):                                     # pilaren
        c.r(x-2,0,x+19,w+5,R[5]); c.r(x,0,x+17,w+3,R[2]); c.r(x+2,0,x+6,w+3,R[0]); c.r(x+13,0,x+17,w+3,R[3]); c.r(x-1,w-6,x+18,w+4,R[2]); c.r(x-1,w-6,x+18,w-5,R[0]); c.r(x-1,w+3,x+18,w+4,R[4]); c.r(x-1,6,x+18,12,R[1]); c.r(x-1,12,x+18,12,R[4])
    return c,R
def rail(c,R,x0,y0,x1,y1):
    """gleuf in de vloer waar een stuk over schuift"""
    for d,k in ((-3,3),(-2,5),(-1,4),(0,4),(1,5),(2,0)):
        if y0==y1: c.r(x0,y0+d,x1,y0+d,R[k])
        else: c.r(x0+d,y0,x0+d,y1,R[k])
def knop(c,R,x,y,in_=0):
    A=hx('f8b0a0 e06858 a83840 501c30'); c.r(x-8,y-7,x+7,y+7,R[5]); c.r(x-7,y-6,x+6,y+6,R[3]); c.r(x-7,y-6,x+6,y-6,R[1]); h=0 if in_ else 3
    c.r(x-5,y-4-h,x+4,y+4,A[3]); c.r(x-4,y-3-h,x+3,y+3-h,A[1]); c.r(x-4,y-3-h,x+3,y-3-h,A[0])
    if h: c.r(x-4,y+1,x+3,y+3,A[2])
LAAG=('voet','vleugel_l','vleugel_r','staart','romp','arm_l','arm_r','kop')
def film(uit,k,nk):
    """twee drukken op de knop: eerst schuiven de stukken over de rails naar hun kant, dan gaan ze omhoog en is hij heel"""
    from sielo import C
    W,H=320,400; X0,Y0_=56,60; c,R=zaal(W,H)
    for i in range(14):                                          # slagschaduw van het voetstuk op de vloer, naar rechts achter
        q=c.a[Y0_+126-i:Y0_+164-i,X0+56+i:X0+158+i,:3]; vl_=np.zeros(q.shape[:2],bool)
        for t in (R[0],R[1],hx('c0b0a0')[0]): vl_|=(q==np.array(t)).all(-1)
        q[vl_]=hx('a89484')[0]
    st={n:teken((n,),kleur=k,**KIJK)[0] for n in LAAG}; heel=teken(kleur=k,**KIJK)[0]; licht=teken(kleur=k,aan=True,**KIJK)[0]
    basis=teken(('voet','romp'),kleur=k,**KIJK)[0]; mat={n:bijsnijden(st[n]) for n in LAAG}
    yr=(280,352); rail(c,R,14,yr[0],W-15,yr[0]); rail(c,R,14,yr[1],W-15,yr[1])
    # plek op de vloer: midden x en onderkant, eerst in de war, dan recht onder de eigen plaats
    eind={n:(X0+x+a.shape[1]//2,Y0_+y+a.shape[0]) for n,(a,x,y) in mat.items()}
    vloer={'arm_l':(40,yr[0]),'arm_r':(96,yr[0]),'staart':(180,yr[0]),'vleugel_l':(94,yr[1]),'kop':(188,yr[1]),'vleugel_r':(280,yr[1])}   # op één rail kan niets elkaar passeren
    recht={'arm_l':(108,yr[0]),'arm_r':(212,yr[0]),'staart':(276,yr[0]),'vleugel_l':(54,yr[1]),'kop':(160,yr[1]),'vleugel_r':(268,yr[1])}
    kn=(160,380); sp=Image.open('../../../graphics/object_events/pics/people/brendan/walking.png'); pal=sp.getpalette()
    def held(f):
        q=np.array(sp.crop((f*16,0,f*16+16,32))); o=np.zeros((32,16,4),np.uint8); o[...,:3]=np.array(pal[:48]).reshape(-1,3)[q%16]; o[...,3]=(q>0)*255; return Image.fromarray(o)
    def beeld_(plek,druk=0,af=None,flits=0):
        d=C(W,H); d.a[:]=c.a; knop(d,R,*kn,druk); im=Image.fromarray(d.a).convert('RGBA')
        if af is not None: q=Image.fromarray(af); im.paste(q,(X0,Y0_),q)
        else:
            q=Image.fromarray(basis); boven=[n for n in LAAG if n in plek and plek[n][1]<yr[0]-1]; ach=[n for n in boven if n in ('vleugel_l','vleugel_r','staart')]
            zet=lambda n:im.paste(Image.fromarray(mat[n][0]),(int(plek[n][0]-mat[n][0].shape[1]//2),int(plek[n][1]-mat[n][0].shape[0])),Image.fromarray(mat[n][0]))
            v_=Image.fromarray(st['voet']); im.paste(v_,(X0,Y0_),v_)
            for n in ach: zet(n)
            r_=Image.fromarray(st['romp']); im.paste(r_,(X0,Y0_),r_) if ach else im.paste(q,(X0,Y0_),q)
            for n in boven:
                if n not in ach: zet(n)
            for n in sorted([n for n in plek if n not in boven],key=lambda n:plek[n][1]):
                x,y=map(int,plek[n]); w=mat[n][0].shape[1]//2; z=C(W,H); z.r(x-min(w,26),y-3,x+min(w,26),y+5,R[5]); z.r(x-min(w,26)+1,y-2,x+min(w,26)-1,y+1,hx('b88848')[0]); z.r(x-min(w,26)+1,y-2,x+min(w,26)-1,y-2,hx('e8c078')[0]); z.r(x-min(w,26)+1,y+2,x+min(w,26)-1,y+4,hx('885830')[0]); z=Image.fromarray(z.a); im.paste(z,(0,0),z); zet(n)
        if flits: im=Image.blend(im,Image.new('RGBA',im.size,(255,255,255,255)),flits)
        h=held(1); im.paste(h,(kn[0]-8,kn[1]-26+(0 if druk else 0)),h); return im.convert('RGB')
    ts=lambda A,B_,t:{n:(A[n][0]+(B_[n][0]-A[n][0])*t,A[n][1]+(B_[n][1]-A[n][1])*t) for n in A}; g=lambda t:t*t*(3-2*t); F=[]
    F+=[(beeld_(vloer),9)]+[(beeld_(vloer,1),2)]
    F+=[(beeld_(ts(vloer,recht,g(i/20)),1),1) for i in range(21)]+[(beeld_(recht),5),(beeld_(recht,1),2)]
    for groep in (('vleugel_l','vleugel_r'),('staart','arm_l','arm_r'),('kop',)):          # stuk voor stuk omhoog
        A=dict(recht) if groep[0]=='vleugel_l' else L_
        for i in range(1,13): q=dict(A); q.update({n:(A[n][0]+(eind[n][0]-A[n][0])*g(i/12),A[n][1]+(eind[n][1]-A[n][1])*g(i/12)) for n in groep}); F.append((beeld_(q,1),1))
        L_=q; F.append((beeld_(q,1),2))
    F+=[(beeld_(None,1,heel),4)]+[(beeld_(None,1,licht,f),1) for f in (.75,.45,.2)]+[(beeld_(None,1,licht),16)]
    L_=[f.crop((0,56,320,400)).resize((640,688),0) for f,_ in F]; pal_=Image.new('RGB',(640,688*4)); [pal_.paste(L_[i],(0,688*j)) for j,i in enumerate((0,30,-1,-4))]; pal_=pal_.quantize(256,dither=0)
    Q=[x.quantize(palette=pal_,dither=0) for x in L_]; Q[0].save(f'{uit}/dragonite_{nk}.gif',save_all=True,append_images=Q[1:],duration=[80*d for _,d in F],loop=0); return F[0][0],F[-1][0]
if __name__=='__main__':
    uit=sys.argv[1]; os.makedirs(uit,exist_ok=True); PL=[]
    for k,nk in ((0,'steen'),(1,'verf')):
        PL+=film(uit,k,nk)
        for f,kw in (('groot',{}),('klein',KIJK)): a=teken(kleur=k,**kw)[0]; Image.fromarray(a).save(f'{uit}/dragonite_{nk}_{f}.png')
    v=Image.new('RGB',(1300,1396),(40,38,46))
    for i,p in enumerate(PL): v.paste(p.crop((0,56,320,400)).resize((640,688),0),(5+i%2*650,5+i//2*693))
    v.save(uit+'/dragonite_vel.png')
