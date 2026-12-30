"""De ijsblokken van gym 2 (De Ontdooiers): de echte overworldsprite van een persoon of Pokémon in een doorzichtig blok, plus de beelden van het ontdooien.
python3 tools/concept/kaarten/ontdooiers_ijs.py [vel.png]   -> graphics/gym_ontdooiers/ (blokken.png en zijn palet; stoom, ketel en slee)
Het ijs is versie B van het keuzevel (ijs_varianten.png), in acht vormen (BROK, per figuur in VORM). Alle blokken delen twee paletten (mensen, Pokémon), zodat er kleurplaatsen overblijven voor de figuren zelf."""
import sys,os
from gyms import *
BW,BH=32,64; X0,X1=4,27; Y1=BH-1; TOPH=8                       # frame, zijkanten, onderkant, diepte van het bovenvlak
YS=hx('f8fcff','d8f4fc','b0e0f8','80c0ec','5898d8','385898')     # ijs: glinstering en ribben, bovenvlak, voorkant, zijkant, diepste zijkant, buitenlijn
G=REPO+'graphics/gym_ontdooiers/'
def figuur(pad,kijk):
    """eerste beeld van een overworldsprite, kijkrichting DOWN/UP/LEFT/RIGHT; geeft rgba, uitgesneden op de getekende pixels"""
    mens='people/' in pad; im=Image.open(REPO+pad); w=16 if mens else im.height; k=dict(DOWN=0,UP=1,LEFT=2,RIGHT=2)[kijk]*(1 if mens else 2); a=np.array(im)[:,k*w:k*w+w]; pal=np.array(im.getpalette()).reshape(-1,3)
    o=np.zeros((*a.shape,4),np.uint8); o[...,:3]=pal[a]; o[...,3]=(a>0)*255
    if kijk=='RIGHT': o=o[:,::-1]
    yy=np.flatnonzero(o[...,3].any(1)); return o[yy[0]:yy[-1]+1]
# Brokken (Jordi, 30 dec: "B is met afstand het beste, maar beetje variatie in de vorm nog"). Zelfde vlakken en licht, andere hoekpunten:
# omtrek linksmidden, linkerschouder, top, rechterschouder, rechtsmidden, rechtsonder, linksonder, links laag; dan het voorvlak linksboven, rechtsboven, rechtsonder, linksonder; dan een los brok ervoor (of niets)
BROK=dict(spits=(((3,42),(6,32),(18,25),(27,30),(29,46),(26,62),(7,62),(3,55)),((8,39),(21,35),(23,55),(9,57)),()),
          links=(((3,40),(5,29),(11,24),(25,34),(29,45),(28,57),(24,62),(5,62)),((9,35),(20,41),(22,56),(8,58)),()),
          laag=(((2,46),(5,36),(12,32),(25,33),(29,43),(29,56),(25,62),(5,62)),((8,41),(22,39),(24,55),(9,58)),()),
          dubbel=(((3,43),(7,31),(16,26),(25,32),(28,45),(26,62),(6,62),(3,56)),((9,38),(21,37),(22,55),(9,57)),((19,62),(20,57),(25,51),(30,56),(31,62))),
          kort=(((3,46),(6,37),(18,32),(26,36),(29,48),(27,62),(6,62),(3,56)),((8,42),(21,40),(23,56),(9,57)),()),
          schots=(((2,48),(5,38),(10,32),(23,35),(28,46),(27,62),(5,62),(2,57)),((8,40),(20,41),(22,55),(9,58)),((1,62),(2,58),(6,54),(12,58),(13,62))),
          scheef=(((2,49),(4,42),(20,31),(27,37),(29,50),(26,62),(8,62),(3,57)),((8,45),(22,40),(23,56),(10,58)),()),
          smal=(((4,44),(7,30),(14,22),(23,25),(28,40),(27,58),(23,62),(6,62)),((9,36),(20,33),(22,55),(9,58)),()))
def veel(p): im=Image.new('1',(BW,BH)); ImageDraw.Draw(im).polygon([tuple(q) for q in p],fill=1); return np.array(im)
def lijn(p): im=Image.new('1',(BW,BH)); ImageDraw.Draw(im).line([tuple(q) for q in p],fill=1); return np.array(im)
def buur(m): p=np.pad(m,1); return p[:-2,1:-1],p[2:,1:-1],p[1:-1,:-2],p[1:-1,2:]
def randm(m): a,b,c,d=buur(m); return m&~(a&b&c&d)
def groei(m): a,b,c,d=buur(m); return m|a|b|c|d
def verf(a,m,k): a[m,:3]=YS[k][:3]; a[m,3]=255
def brok(vorm,s=1.):
    """leeg brok ijs; s = hoogte tijdens het smelten. Geeft beeld, masker en de bovenrand van het voorvlak"""
    k=lambda P:[(x,round(62-(62-y)*s)) for x,y in P]; O,F,V=map(k,BROK[vorm]); l,ls,t,rs,r,ro,lo,ll=O; a_,b,c,d=F; A=np.zeros((BH,BW,4),float); m=veel(O)
    mid=lambda p,q,f:(round(p[0]+(q[0]-p[0])*f),round(p[1]+(q[1]-p[1])*f)); W=lambda P,q:verf(A,veel(P)&m,q)
    bv=mid(a_,b,.54); rv=mid(b,c,.6); lv=mid(a_,d,.5); ov=mid(d,c,.5); od=mid(lo,ro,.4)
    verf(A,m,2); W([ls,t,rs,b,a_],1); W([ls,t,bv,a_],0); W([l,ls,a_,d,lo,ll],1); W([l,a_,lv,ll],0); W([b,rs,r,rv],3); W([rv,r,ro,c],4); W([d,c,ro,lo],3); W([d,ov,od,lo],2)
    verf(A,np.any([lijn(q) for q in ([a_,b,c,d,a_],[ls,a_,l],[b,rs],[rv,r],[c,ro],[d,lo],[ov,od])],0)&m,0)
    vm=np.zeros_like(m)
    if V: vm=veel(V)
    return A,m,min(a_[1],b[1]),(V,vm)
def blok(fig,vorm='spits',bal=None,bars=False,s=1.):
    """fig in een brok ijs. bal: kant waar de Poké Ball omhoog wordt gehouden (-1 links, 1 rechts). s<1: al deels gesmolten, wat boven het ijs uitsteekt is vrij"""
    a,m,yv,(V,vm)=brok(vorm,s); fh,fw=fig.shape[:2]; y0=BH-5-fh; x0=BW//2-fw//2-(bal or 0)*2; v=np.zeros((BH,BW),bool); v[y0:y0+fh,x0:x0+fw]=fig[...,3]>0; kern=m&~randm(m)
    verf(a,groei(v)&~v&kern,1)
    for y,x in zip(*np.nonzero(v&kern)): a[y,x,:3]=(fig[y-y0,x-x0,:3]*.86+np.array(YS[2][:3])*.14).round()
    if bal:
        bx=x0+fw-2 if bal>0 else x0-5; by=y0+1; mm=bx+3
        for j,r in enumerate(('..ooo..','.orrro.','owrrrro','ooowooo','owwwwwo','.owwwo.','..ooo..')):
            for i,c in enumerate(r):
                if c!='.' and 0<=bx+i<BW and kern[by+j,bx+i]: a[by+j,bx+i,:3]=dict(o=(56,40,64),r=(232,64,64),w=(255,255,255))[c]
        for y in range(by+7,y0+fh-7):
            for q,c in ((-1,(96,56,56)),(0,(240,176,136)),(1,(208,136,104)),(2,(96,56,56))):
                if 0<=mm+q<BW and kern[y,mm+q] and not v[y,mm+q]: a[y,mm+q,:3]=c
    for x,b,t in ((8,3,.4),(14,1,.4)):                           # schuine glansbanen over ijs én figuur: hij zit erachter
        for i in range(round(18*s)):
            for d in range(b):
                X,Y=x+(i+1)//2+d,56-i
                if kern[Y,X]: k=t*(.62 if v[Y,X] else 1.35); a[Y,X,:3]=(a[Y,X,:3]*(1-k)+np.array(YS[0][:3])*k).round()
    if bars:                                                     # barsten: takkend door het ijs, niet door de figuur, wit met een diepblauwe rand
        for P_ in (((12,yv-5),(14,yv+2),(11,yv+8),(15,yv+13),(12,yv+20)),((11,yv+8),(5,yv+11)),((15,yv+13),(21,yv+9),(26,yv+14)),((21,yv+9),(23,yv+1))):
            q=lijn(P_)&kern&~v; verf(a,np.roll(q,1,1)&kern&~q&~v,4); verf(a,q,0)
    verf(a,randm(m),5)
    if V: verf(a,vm,2); t=V[2]; verf(a,veel([V[0],V[1],t,(t[0],62)])&vm,0); verf(a,veel([t,V[3],V[4],(t[0],62)])&vm,3); verf(a,randm(vm),5)
    if s<1:                                                      # het vrije deel, in zijn eigen kleuren
        for y,x in zip(*np.nonzero(v)):
            if y<yv: a[y,x]=fig[y-y0,x-x0]
    return a.round().astype(np.uint8)
def smelt(fig,k,vorm='spits'):
    """ontdooien: 0 heel, 1 barsten, 2 half (hoofd en schouders vrij), 3 alleen nog een schots om de voeten"""
    return blok(fig,vorm,bars=k==1,s=(1.,1.,.55,.2)[k])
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
GROEP=(('hiker','camper','picnicker'),('delibird','snover','sneasel'),('teddiursa','girl_3','woman_5'),('mudbray','old_man_1','expert_m','man_4'))
def groepen(rij,namen):
    """vier paletten, elk met de zes ijskleuren vooraan. GROEP is met een zoektocht bepaald (30 dec): willekeurig verdelen gaf iemand soms een verkeerde huidskleur"""
    g=[next(p for p,q in enumerate(GROEP) if n in q) for n in namen]; PS=[delen(sum([rij[i] for i in range(len(rij)) if g[i]==p],[]),15,YS) for p in range(4)]
    print('kleurfout',round(sum(fout(L,PS[p]) for L,p in zip(rij,g)))); return g,PS
def indexeer(a,PAL):
    W=np.array([.55,.77,.4]); d=(((a[...,None,:3].astype(float)-PAL[None,None])*W)**2).sum(-1); return np.where(a[...,3]>0,d.argmin(-1)+1,0).astype(np.uint8)
def bewaar(ix,PAL,naam):
    im=Image.fromarray(ix); q=[248,0,248]+[int(v) for v in PAL.ravel()]; im.putpalette(q+[0]*(48-len(q))); os.makedirs(G,exist_ok=True); im.save(G+naam,bits=4)
VORM=dict(hiker='links',delibird='kort',camper='spits',picnicker='schots',teddiursa='laag',snover='scheef',old_man_1='kort',man_4='links',sneasel='laag',girl_3='smal',expert_m='scheef',mudbray='spits',woman_5='dubbel')
def blok_van(soort,naam,kijk): return blok(figuur((MON if soort=='M' else MENS)%naam,kijk),VORM[naam],bal=BALKANT.get(kijk,1) if soort=='T' else None)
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
    import json, ontdooiers_volume as od
    rij=[];wie=[];zw=[];zi=[]
    for z,q in enumerate(ZALEN):
        for i,(so,x,y,k,n) in enumerate(q['wie']):
            if so=='Z': zi.append((z,i,len(zw))); zw+=zwem(n,k); continue
            f=figuur((MON if so=='M' else MENS)%n,k); b=BALKANT.get(k,1) if so=='T' else None; w=VORM[n]; rij.append([blok(f,w,b),blok(f,w,b,True),smelt(f,2,w),smelt(f,3,w)]); wie.append((z,i))
    GR,PS=groepen(rij,[ZALEN[z]['wie'][i][4] for z,i in wie]); tel=[0]*4; uit={}
    for p in range(4):
        L=[]
        for (z,i),g,r in zip(wie,GR,rij):
            if g==p: uit[f'{z},{i}']=(p,tel[p]*4); tel[p]+=1; L+=[indexeer(a,PS[p]) for a in r]
        bewaar(np.vstack(L),PS[p],f'blok{p}.png')
    P1=delen(zw,15); bewaar(np.vstack([indexeer(a,P1) for a in zw]),P1,'zwem.png')
    def vak(o,w,h): c=np.zeros((h,w,4),np.uint8); y=max(0,h-o.h-1) if h>16 else h-o.h; x=(w-o.w)//2; c[y:y+o.h,x:x+o.w]=o.a; return c
    k=vak(od.ketel(),16,16); sl=vak(od.slee(),16,32); st=[bol(2.2,0),bol(3.4,0),bol(4.2,0),bol(4.6,1)]; P2=delen([k,sl]+st,15,YS[:3]); bewaar(np.vstack([indexeer(a,P2) for a in [k]+st]),P2,'dingen.png'); bewaar(indexeer(sl,P2),P2,'slee.png')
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
