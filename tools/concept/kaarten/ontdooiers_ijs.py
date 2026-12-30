"""De ijsblokken van gym 2 (De Ontdooiers): de echte overworldsprite van een persoon of Pokémon in een doorzichtig blok, plus de beelden van het ontdooien.
python3 tools/concept/kaarten/ontdooiers_ijs.py [vel.png]   -> graphics/gym_ontdooiers/ (blokken.png en zijn palet; stoom, ketel en slee)
Het blok is 24 breed en 30 hoog: een bovenvlak van 8 px, een voorkant, en vaag de achterste ribben erdoorheen. Alle blokken delen twee paletten (mensen, Pokémon), zodat er kleurplaatsen overblijven voor de figuren zelf."""
import sys,os
from gyms import *
BW,BH=32,64; X0,X1=4,27; Y1=BH-1; TOPH=8                       # frame, zijkanten, onderkant, diepte van het bovenvlak
YS=hx('ffffff','d8f4ff','a8dcf4','78b8e4','4c88c4','304c88')     # ijs: glinstering, bovenvlak, voorkant, zijkant, ribben, buitenlijn
G=REPO+'graphics/gym_ontdooiers/'
def figuur(pad,kijk):
    """eerste beeld van een overworldsprite, kijkrichting DOWN/UP/LEFT/RIGHT; geeft rgba, uitgesneden op de getekende pixels"""
    mens='people/' in pad; im=Image.open(REPO+pad); w=16 if mens else im.height; k=dict(DOWN=0,UP=1,LEFT=2,RIGHT=2)[kijk]*(1 if mens else 2); a=np.array(im)[:,k*w:k*w+w]; pal=np.array(im.getpalette()).reshape(-1,3)
    o=np.zeros((*a.shape,4),np.uint8); o[...,:3]=pal[a]; o[...,3]=(a>0)*255
    if kijk=='RIGHT': o=o[:,::-1]
    yy=np.flatnonzero(o[...,3].any(1)); return o[yy[0]:yy[-1]+1]
def blok(fig,h=22,bal=None,bars=False):
    """fig in een blok ijs, voorkant h hoog. bal: kant waar de Poké Ball omhoog wordt gehouden (-1 links, 1 rechts)"""
    a=np.zeros((BH,BW,4),float); yv=Y1-h+1; yt=yv-TOPH; q=lambda y,x,c,t=1.: a.__setitem__((y,x),[*(a[y,x,:3]*(1-t)+np.array(c[:3],float)*t),255])
    for y in range(yt,Y1+1):
        for x in range(X0,X1+1):
            if y<yv: q(y,x,YS[1]); continue                      # bovenvlak
            q(y,x,YS[2])
            if x>X1-4 or y>Y1-4: q(y,x,YS[3])                    # rechterkant en voet liggen in de schaduw
            if x<X0+3 and y<Y1-3 or y<yv+4 and x<X1-3-(y-yv): q(y,x,YS[1])      # links en bovenaan valt het licht erin
    for y in range(yv,Y1-6): q(y,X0+5,YS[1],.55); q(y,X1-6,YS[4],.22)      # achterste ribben, door het ijs heen
    for x in range(X0+5,X1-5): q(Y1-6,x,YS[4],.25); q(Y1-5,x,YS[1],.35)
    # eerst het licht op het ijs, dan de figuur: strepen of een ijsrand over een gezicht maken hem onleesbaar
    for k,(x,l) in enumerate(((X0+4,12),(X0+7,15),(X1-9,9))):    # strepen licht over de voorkant, zoals op de kristallen buiten
        for i in range(l):
            y=yv+4+i+(10 if k==2 else 0); xx=x+(l-i)//2
            if y<Y1-2: q(y,xx,YS[0],(.75,.5,.55)[k])
    for x in range(X0,X1+1):                                     # rand tussen bovenvlak en voorkant, en rijp onderaan
        q(yv,x,YS[0],.95); q(yv+1,x,YS[0],.25)
        if (x*7)%5<3: q(Y1-1,x,YS[0],.55)
    f=fig; fh,fw=f.shape[:2]; fy=Y1-3-fh+1; fx=BW//2-fw//2-(bal or 0)*3
    for y in range(fh):
        for x in range(fw):
            if f[y,x,3] and X0<fx+x<X1 and fy+y>yt: q(fy+y,fx+x,np.array([170,205,235])*.2+f[y,x,:3]*.8)
    if bal:                                                      # hand met Poké Ball boven het hoofd uit
        bx=X0+2 if bal<0 else X1-8; by=yv+2; m=bx+3; sch=fy+fh-7
        for y in range(by+7,sch): q(y,m,hx('f0b088')[0],.9); q(y,m+1,hx('d08868')[0],.9); q(y,m-1,hx('704038')[0],.8); q(y,m+2,hx('704038')[0],.8)
        for x in range(min(m,m-bal*4),max(m+1,m-bal*4)+1): q(sch,x,hx('d08868')[0],.9)
        for j,r in enumerate(('..ooo..','.orrro.','owrrrro','ooowooo','owwwwwo','.owwwo.','..ooo..')):
            for i,c in enumerate(r):
                if c!='.': q(by+j,bx+i,dict(o=(56,40,64),r=(232,64,64),w=(255,255,255))[c])
    for x,y in ((X0+4,yt+3),(X0+5,yt+3),(X0+6,yt+3),(X0+7,yt+2),(X1-9,yt+5),(X1-8,yt+5),(X1-7,yt+4)): q(y,x,YS[0])
    for x,y in ((X0+13,yt+4),(X0+14,yt+4),(X0+15,yt+3)): q(y,x,YS[2])
    weg=[(x,yt+j) for j in range(TOPH-2) for n in [2-j//2] for x in [*range(X0,X0+n),*range(X1-n+1,X1+1)]]+[(X0,Y1),(X1,Y1)]      # het bovenvlak loopt naar achteren iets toe
    for x,y in weg: a[y,x]=0
    if bars:                                                     # barsten: takkend van de hoek naar het midden
        for pad in (((X0+9,yv-5),(X0+11,yv),(X0+8,yv+6),(X0+12,yv+11),(X0+10,yv+17),(X0+13,yv+23)),((X0+8,yv+6),(X0+3,yv+10)),((X0+12,yv+11),(X1-6,yv+8),(X1-2,yv+13)),((X0+10,yv+17),(X0+4,yv+21)),((X1-6,yv+8),(X1-8,yv+1))):
            for (xa,ya),(xb,yb) in zip(pad,pad[1:]):
                n=max(abs(xb-xa),abs(yb-ya))
                for i in range(n+1): x,y=round(xa+(xb-xa)*i/n),round(ya+(yb-ya)*i/n); y<=Y1 and (q(y,x,YS[0]),x+1<X1 and q(y,x+1,YS[4],.75))
    al=a[...,3]>0; p=np.pad(al,1); rand=al&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]); a[rand,:3]=YS[5][:3]; return a.round().astype(np.uint8)
def smelt(fig,k):
    """ontdooien: 0 heel, 1 barsten, 2 half (hoofd en schouders vrij), 3 alleen nog een schotsje om de voeten"""
    if k<2: return blok(fig,bars=k==1)
    h=(15,6)[k-2]; b=blok(fig,h); fh,fw=fig.shape[:2]; fy=Y1-3-fh+1; fx=BW//2-fw//2; yv=Y1-h+1; o=b.copy()
    if k==3: o[:yv-TOPH+4]=0                                     # laag schotsje: minder diep
    for y in range(fh):                                          # wat boven het ijs uitsteekt, in zijn eigen kleuren
        for x in range(fw):
            if fig[y,x,3] and fy+y<yv-2: o[fy+y,fx+x]=fig[y,x]
    al=o[...,3]>0; yb=np.flatnonzero(al[:,X0+4])[:1] if k==3 else ()
    for y in yb:
        for x in range(X0+2,X1-1): o[y,x,:3]=YS[5][:3] if not (y>0 and al[y-1,x]) else o[y,x,:3]
    return o
def delen(L,n,vast=()):
    """gezamenlijk palet van n kleuren voor alle beelden (k-means met vaste kleuren vooraf)"""
    P_=np.concatenate([a[a[...,3]>0][:,:3] for a in L]).astype(float); u,c=np.unique(P_,axis=0,return_counts=True); W=np.array([.55,.77,.4]); r=np.random.RandomState(1); V=np.array([list(v[:3]) for v in vast],float).reshape(-1,3); m=n-len(V)
    K=[u[c.argmax()]]
    for _ in range(m-1): d=(((u[:,None]-np.array(K+list(V))[None])*W)**2).sum(-1).min(1); K.append(u[(d*c**.5).argmax()])
    K=np.array(K)
    for _ in range(60):
        A=np.vstack([V,K]); i=(((u[:,None]-A[None])*W)**2).sum(-1).argmin(1)
        for j in range(m):
            s=i==j+len(V)
            if s.any(): K[j]=(u[s]*(c[s]**.6)[:,None]).sum(0)/(c[s]**.6).sum()
    return (np.vstack([V,K]).round().astype(int)&0xF8)
def fout(L,PAL):
    W=np.array([.55,.77,.4]); return sum(float((((a[a[...,3]>0][:,None,:3].astype(float)-PAL[None])*W)**2).sum(-1).min(1).sum()) for a in L)
def groepen(rij,n):
    """verdeelt de figuren over n paletten zodat de kleuren zo goed mogelijk blijven; elk palet begint met de zes ijskleuren"""
    r=random.Random(2); beste=(1e18,)
    for _ in range(14):
        z=r.sample(range(len(rij)),n); PS=[delen(rij[i],15,YS) for i in z]
        for _ in range(6):
            g=[min(range(n),key=lambda p:fout(L,PS[p])) for L in rij]; PS=[delen(sum([rij[i] for i in range(len(rij)) if g[i]==p],[]) or rij[0],15,YS) for p in range(n)]
        e=sum(fout(L,PS[p]) for L,p in zip(rij,g))
        if e<beste[0]: beste=(e,g,PS)
    print('kleurfout',round(beste[0])); return beste[1:]
def indexeer(a,PAL):
    W=np.array([.55,.77,.4]); d=(((a[...,None,:3].astype(float)-PAL[None,None])*W)**2).sum(-1); return np.where(a[...,3]>0,d.argmin(-1)+1,0).astype(np.uint8)
def bewaar(ix,PAL,naam):
    im=Image.fromarray(ix); q=[248,0,248]+[int(v) for v in PAL.ravel()]; im.putpalette(q+[0]*(48-len(q))); os.makedirs(G,exist_ok=True); im.save(G+naam,bits=4)
def blok_van(soort,naam,kijk): return blok(figuur((MON if soort=='M' else MENS)%naam,kijk),bal=BALKANT.get(kijk,1) if soort=='T' else None)
BALKANT=dict(RIGHT=1,LEFT=-1,UP=1,DOWN=1)
MENS='graphics/object_events/pics/people/%s.png'; MON='graphics/pokemon/%s/overworld.png'
def bol(r,t):
    """stoomwolkje: 16x16, een groot en een klein bolletje; t = al bijna opgelost (alleen nog een kruimelige rand)"""
    a=np.zeros((16,16,4),np.uint8)
    for x,y,q in ((6.5,9.5,r),(12.5,4,min(r*.5,2))):
        for j in range(16):
            for i in range(16):
                d=math.hypot(i-x,j-y)/max(q,.1)
                if d>1 or t and (d<.6 or (i+j)%2): continue
                a[j,i]=(*(YS[2] if (i-x)+(j-y)>q*.75 else YS[1] if (i-x)+(j-y)>q*.1 else YS[0])[:3],255)
    return a
def zwem(naam,kijk):
    """twee beelden van een zwemmer: de onderste rijen liggen onder water, met een schuimrand"""
    im=Image.open(REPO+MON%naam); w=im.height; a=np.array(im); pal=np.array(im.getpalette()).reshape(-1,3); r=[]
    for n in (0,1):
        k=dict(DOWN=0,UP=2,LEFT=4,RIGHT=4)[kijk]+n; q=a[:,k*w:k*w+w]; o=np.zeros((w,w,4),np.uint8); o[...,:3]=pal[q]; o[...,3]=(q>0)*255; o=o[:,::-1] if kijk=='RIGHT' else o; yy=np.flatnonzero(o[...,3].any(1)); g=o[yy[0]:yy[-1]-2]; f=np.zeros((32,32,4),np.uint8); y=27-len(g); f[y:27,(32-w)//2:(32-w)//2+w]=g
        for x in range(32):
            if f[26,x,3] or f[25,x,3]: f[26+(x+n)%2,x]=(*YS[0][:3],255); f[27,x]=(*YS[1][:3],255)
        r.append(f)
    return r
def uitvoer(ZALEN,data):
    """graphics/gym_ontdooiers/: blok0..3.png (per palet; per figuur vier beelden van 32x64 onder elkaar), zwem.png, dingen (ketel, slee, stoom). blokken.json zegt per figuur welk palet en welk eerste beeld."""
    import json, ontdooiers_decor as od
    rij=[];wie=[];zw=[];zi=[]
    for z,q in enumerate(ZALEN):
        for i,(so,x,y,k,n) in enumerate(q['wie']):
            if so=='Z': zi.append((z,i,len(zw))); zw+=zwem(n,k); continue
            f=figuur((MON if so=='M' else MENS)%n,k); b=BALKANT.get(k,1) if so=='T' else None; rij.append([blok(f,bal=b),blok(f,bal=b,bars=True),smelt(f,2),smelt(f,3)]); wie.append((z,i))
    GR,PS=groepen(rij,4); tel=[0]*4; uit={}
    for p in range(4):
        L=[]
        for (z,i),g,r in zip(wie,GR,rij):
            if g==p: uit[f'{z},{i}']=(p,tel[p]*4); tel[p]+=1; L+=[indexeer(a,PS[p]) for a in r]
        bewaar(np.vstack(L),PS[p],f'blok{p}.png')
    P1=delen(zw,15); bewaar(np.vstack([indexeer(a,P1) for a in zw]),P1,'zwem.png')
    def vak(o,w,h): c=np.zeros((h,w,4),np.uint8); y=h-o.h-1 if h>16 else h-o.h; x=(w-o.w)//2; c[y:y+o.h,x:x+o.w]=o.a; return c
    k=vak(od.een_lijn(od.ketel()),16,16); sl=vak(od.een_lijn(od.slee()),16,32); st=[bol(2.2,0),bol(3.4,0),bol(4.2,0),bol(4.6,1)]; P2=delen([k,sl]+st,15,YS[:3]); bewaar(np.vstack([indexeer(a,P2) for a in [k]+st]),P2,'dingen.png'); bewaar(indexeer(sl,P2),P2,'slee.png')
    json.dump(dict(blok=uit,zwem={f'{z},{i}':n for z,i,n in zi},n=tel),open(data+'blokken.json','w'))
if __name__=='__main__':
    from ontdooiers import ZALEN,UIT
    uitvoer(ZALEN,UIT+'data/'); L=[Image.open(G+f'blok{p}.png').convert('RGB') for p in range(4)]; c=Image.new('RGB',(sum(len(range(0,i.height,256)) for i in L)*34+120,256),(200,150,100)); x=0
    def plak(im,x,y,m): c.paste(im.convert('RGB'),(x,y),Image.fromarray(((np.array(m)>0)*255).astype(np.uint8)))
    for p in range(4):
        im=Image.open(G+f'blok{p}.png')
        for y in range(0,im.height,256): v=im.crop((0,y,32,y+256)); plak(v,x,0,v); x+=34
    for n in ('zwem','dingen','slee'): im=Image.open(G+n+'.png'); plak(im,x,0,im); x+=34
    len(sys.argv)>1 and c.resize((c.width*3,768),0).save(sys.argv[1])
