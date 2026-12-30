"""Vier soorten ijs voor De Ontdooiers naast de huidige (Jordi, 30 dec: "de ijsblokken zijn nog niet mooi"). python3 -B ijs_varianten.py <map>
Voorbeeld uit de game: graphics/battle_anims/sprites/ice_cube_0.png (Freeze): grote onregelmatige vlakken met witte ribben, geen donkere binnenlijnen."""
import sys,math
import numpy as np
from PIL import Image,ImageDraw
import ontdooiers_ijs as oi
from gyms import hx,REPO
BW,BH=32,64; WIT,L1,L2,L3,L4,RAND=hx('f8fcff','d8f4fc','b0e0f8','80c0ec','5898d8','385898')
def veel(p): im=Image.new('1',(BW,BH)); ImageDraw.Draw(im).polygon(p,fill=1); return np.array(im)
def lijn(p): im=Image.new('1',(BW,BH)); ImageDraw.Draw(im).line(p,fill=1); return np.array(im)
def randm(m): p=np.pad(m,1); return m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
def groei(m,vier=True):
    p=np.pad(m,1); q=p[1:-1,1:-1]|p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]
    return q if vier else q|p[:-2,:-2]|p[:-2,2:]|p[2:,:-2]|p[2:,2:]
def zet(a,m,k): a[m,:3]=k[:3]; a[m,3]=255
def fig_(a,kern,fig,bal,dy=4,mix=.14):
    """de figuur in het ijs: bijna zijn eigen kleuren, met een zachte lichte gloed eromheen"""
    fh,fw=fig.shape[:2]; y0=BH-dy-fh; x0=BW//2-fw//2-(bal or 0)*2; v=np.zeros((BH,BW),bool); v[y0:y0+fh,x0:x0+fw]=fig[...,3]>0; g=groei(v)&~v&kern; zet(a,g,L1)
    for y,x in zip(*np.nonzero(v&kern)): a[y,x,:3]=(fig[y-y0,x-x0,:3]*(1-mix)+np.array(L2[:3])*mix).round()
    if bal:
        bx=x0+fw-2 if bal>0 else x0-5; by=y0+1
        for j,r in enumerate(('..ooo..','.orrro.','owrrrro','ooowooo','owwwwwo','.owwwo.','..ooo..')):
            for i,c in enumerate(r):
                if c!='.' and 0<=bx+i<BW and kern[by+j,bx+i]: a[by+j,bx+i,:3]=dict(o=(56,40,64),r=(232,64,64),w=(255,255,255))[c]
        m=bx+3; ys=y0+fh-8                                      # mouw en hand: van de schouder schuin omhoog naar de bal
        for y in range(by+7,ys+1):
            for q,c in ((-1,(96,56,56)),(0,(240,176,136)),(1,(208,136,104)),(2,(96,56,56))):
                if 0<=m+q<BW and kern[y,m+q] and not v[y,m+q]: a[y,m+q,:3]=c
    return v
def glans(a,kern,v,L):
    """schuine glansbanen die over ijs én figuur lopen: dan zit de figuur erachter. L: (x onderaan, y onderaan, lengte, breedte, sterkte)"""
    for x,y,n,b,t in L:
        for i in range(n):
            for d in range(b):
                X,Y=x+(i+1)//2+d,y-i
                if 0<=X<BW and kern[Y,X]: k=t*(.62 if v[Y,X] else 1.35); a[Y,X,:3]=(a[Y,X,:3]*(1-k)+np.array(WIT[:3])*k).round()
def af(a,m,kl=RAND): zet(a,randm(m),kl); return a.astype(np.uint8)
def nieuw(): return np.zeros((BH,BW,4),float)
def b_vries(fig,bal):
    """B: brok zoals de Freeze-animatie van de game: schuine kap, grote vlakken, witte ribben"""
    a=nieuw(); S=[(3,42),(6,32),(18,25),(27,30),(29,46),(26,62),(7,62),(3,55)]; F=[(8,39),(21,35),(23,55),(9,57)]; m=veel(S); zet(a,m,L2)
    zet(a,veel([(6,32),(18,25),(27,30),(21,35),(8,39)])&m,L1); zet(a,veel([(6,32),(18,25),(15,37),(8,39)])&m,WIT)
    zet(a,veel([(3,42),(6,32),(8,39),(9,57),(7,62),(3,55)])&m,L1); zet(a,veel([(3,42),(8,39),(9,48),(3,55)])&m,WIT)
    zet(a,veel([(21,35),(27,30),(29,46),(22,47)])&m,L3); zet(a,veel([(22,47),(29,46),(26,62),(23,55)])&m,L4); zet(a,veel([(9,57),(23,55),(26,62),(7,62)])&m,L3); zet(a,veel([(9,57),(16,56),(14,62),(7,62)])&m,L2)
    rib=[*F,F[0]],[(6,32),(8,39),(3,42)],[(21,35),(27,30)],[(22,47),(29,46)],[(23,55),(26,62)],[(9,57),(7,62)],[(16,56),(14,62)]
    zet(a,np.any([lijn(q) for q in rib],0)&m,WIT); v=fig_(a,m,fig,bal,5); glans(a,m,v,((8,56,18,3,.4),(14,56,18,1,.4))); return af(a,m)
def c_kristal(fig,bal):
    """C: groep gletsjerkristallen, dezelfde familie als het grote ijs achter de leader"""
    a=nieuw(); delen=[([(1,46),(4,40),(8,44),(9,63),(3,63)],3),([(24,43),(28,37),(31,42),(29,63),(23,63)],20)]
    m=np.zeros((BH,BW),bool)
    for p,s in delen:
        q=veel(p); m|=q; zet(a,q,L2); top=p[1]; zet(a,veel([p[0],top,(top[0],63),p[-1]])&q,L1); zet(a,veel([top,p[2],p[3],(top[0],63)])&q,L3); zet(a,randm(q),RAND)
    H=veel([(5,36),(13,22),(21,27),(27,36),(26,60),(23,63),(8,63),(5,60)]); m|=H; zet(a,H,L2); zet(a,veel([(5,36),(13,22),(9,38),(9,63),(5,60)])&H,WIT); zet(a,veel([(5,48),(9,44),(9,63),(5,60)])&H,L1); zet(a,veel([(13,22),(9,38),(22,38),(21,27)])&H,L1); zet(a,veel([(21,27),(27,36),(26,60),(23,63),(22,38)])&H,L3); zet(a,veel([(22,48),(27,44),(26,60),(23,63)])&H,L4); zet(a,veel([(9,58),(15,60),(22,55),(23,63),(8,63)])&H,L3); zet(a,(lijn([(9,57),(15,60),(22,55)])|lijn([(13,22),(9,38),(22,38),(21,27)])|lijn([(9,38),(9,62)])|lijn([(22,38),(22,62)]))&H,WIT)
    v=fig_(a,H,fig,bal,5); glans(a,H,v,((8,60,24,3,.42),(14,60,24,1,.42))); zet(a,randm(H),RAND)
    for cx,rx,ry in ((4,4,2.6),(15,5,2.2),(27,4.4,2.8)): yy,xx=np.mgrid[0:BH,0:BW]; s=((xx-cx)/rx)**2+((yy-61)/ry)**2<=1; zet(a,s,L1); zet(a,s&(yy<61)&(xx<cx+1),WIT); zet(a,randm(s),RAND); m|=s
    return af(a,m)
def d_vorm(fig,bal):
    """D: ijs dat om de figuur heen is gegroeid: je ziet zijn vorm, met een bevroren plas aan de voet en pegels"""
    a=nieuw(); fh,fw=fig.shape[:2]; y0=BH-5-fh; x0=BW//2-fw//2-(bal or 0)*2; m=np.zeros((BH,BW),bool); m[y0:y0+fh,x0:x0+fw]=fig[...,3]>0
    if bal: bx=x0+fw-2 if bal>0 else x0-5; m[y0+1:y0+8,max(0,bx):bx+7]=True
    for i in range(4): m=groei(m,i%2==0)
    yy,xx=np.mgrid[0:BH,0:BW]; voet=((xx-15.5)/14.5)**2+((yy-59.5)/4)**2<=1; m|=voet; m[:, :1]=m[:, -1:]=False; m[63]=False
    for x in range(1,31):
        k=np.flatnonzero(m[:,x])
        if len(k): m[k[0]:min(k[-1]+1,62),x]=True
    d=np.zeros((BH,BW)); q=m.copy()
    while q.any(): d+=q; p=np.pad(q,1); q=q&p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]
    h=np.sqrt(np.minimum(d,6)*2); gy,gx=np.gradient(np.pad(h,1)); l=(gx*.7+gy*.75)[1:-1,1:-1]; zet(a,m,L2); zet(a,m&(l>.25),L1); zet(a,m&(l>.62),WIT); zet(a,m&(l<-.25),L3); zet(a,m&(l<-.6),L4)
    v=fig_(a,m,fig,bal,5); zet(a,m&voet&(yy>58)&~v,L1); zet(a,m&voet&(yy>61),L3); glans(a,m,v,((6,58,26,3,.42),(12,58,26,1,.42))); return af(a,m)
def e_kap(fig,bal):
    """E: hoge ronde zuil ijs met een dikke kap sneeuw en pegels, en een hoop sneeuw aan de voet"""
    a=nieuw(); yy,xx=np.mgrid[0:BH,0:BW]; m=(np.abs(xx-15.5)<11.5)&(yy>=32)&(yy<=57)|(((xx-15.5)/11.5)**2+((yy-57)/5)**2<=1)|(((xx-15.5)/11.5)**2+((yy-32)/6)**2<=1); zet(a,m,L2)
    u=(xx-15.5)/11.5; zet(a,m&(u<-.62),L1); zet(a,m&(u<-.72)&(u>-.86),WIT); zet(a,m&(u>.6),L3); zet(a,m&(u>.84),L4); v=fig_(a,m,fig,bal); glans(a,m,v,((6,59,24,3,.42),(12,59,24,1,.42))); m0=m.copy(); af(a,m0)
    kap=((u*.93)**2+((yy-30)/6.5)**2<=1)|(np.abs(xx-15.5)<11.6)&(yy>=30)&(yy<=33+np.array([0,1,3,4,2,1,0,2,3,1,0,0,1,2,5,3,1,0,0,2,4,3,1,0,1,3,2,1,0,2,1,0])[xx]); zet(a,kap,L1); zet(a,kap&(yy<32)&(((xx-13)/9)**2+((yy-28.5)/4)**2<=1),WIT); zet(a,kap&(u>.5),L2); zet(a,randm(kap),RAND)
    for cx,cy,rx,ry in ((6,60,5.5,3.2),(25,60.5,5,2.7)): s=((xx-cx)/rx)**2+((yy-cy)/ry)**2<=1; zet(a,s,L1); zet(a,s&(yy<cy),WIT); zet(a,randm(s),RAND); m|=s
    return a.astype(np.uint8)
def f_brok(fig,bal):
    """F: B na de blinde keuring: lager en smaller, omtrek in de lijnkleur van de zaal, geen witte halo, bal in de hand, brokjes ijs voor de voeten"""
    a=nieuw(); DK=(72,72,104); S=[(4,44),(7,34),(17,29),(25,33),(27,47),(25,62),(7,62),(4,55)]; F=[(9,41),(20,38),(22,56),(10,58)]; m=veel(S); zet(a,m,L2)
    zet(a,veel([(7,34),(17,29),(25,33),(20,38),(9,41)])&m,L1); zet(a,veel([(7,34),(17,29),(15,39),(9,41)])&m,WIT)
    zet(a,veel([(4,44),(7,34),(9,41),(10,58),(7,62),(4,55)])&m,L1); zet(a,veel([(4,44),(9,41),(9,50),(4,55)])&m,WIT)
    zet(a,veel([(20,38),(25,33),(27,47),(21,48)])&m,L3); zet(a,veel([(21,48),(27,47),(25,62),(22,56)])&m,L4); zet(a,veel([(10,58),(22,56),(25,62),(7,62)])&m,L3)
    zet(a,np.any([lijn(q) for q in ([*F,F[0]],[(7,34),(9,41),(4,44)],[(20,38),(25,33)],[(21,48),(27,47)],[(22,56),(25,62)])],0)&m,WIT)
    kern=m&~randm(m); fh,fw=fig.shape[:2]; y0=BH-5-fh; x0=BW//2-fw//2-(2 if bal else 0); v=np.zeros((BH,BW),bool); v[y0:y0+fh,x0:x0+fw]=fig[...,3]>0; v&=kern
    for y,x in zip(*np.nonzero(v)): t=.12+.010*(y-y0); a[y,x,:3]=(fig[y-y0,x-x0,:3]*(1-t)+np.array(L2[:3])*t).round()
    zet(a,groei(v)&~v&kern&(a[...,0]>200),L2)                     # ijs vlak om hem heen iets dieper blauw
    if bal:                                                      # onderarm opzij uit de mouw, bal in de hand op schouderhoogte
        bx=x0+fw-4; by=y0+fh-14
        for j,r in enumerate(('..ooo..','.orrro.','owrrrro','ooowooo','owwwwwo','.owwwo.','.hooohh','..hhhh.')):
            for i,c in enumerate(r):
                if c!='.' and 0<=bx+i<BW and kern[by+j,bx+i]: a[by+j,bx+i,:3]=dict(o=(56,40,64),r=(232,64,64),w=(255,255,255),h=(232,168,128))[c]; v[by+j,bx+i]=True
    glans(a,kern,v,((7,57,17,3,.4),(13,57,17,1,.4))); zet(a,randm(m),DK)
    for p in ([(3,63),(4,59),(7,58),(10,60),(11,63)],[(14,63),(15,60),(18,60),(19,63)],[(21,63),(22,59),(25,58),(28,61),(28,63)]):
        q=veel(p); m|=q; zet(a,q,L2); zet(a,veel([p[0],p[1],p[2],(p[2][0],63)])&q,WIT); zet(a,randm(q),DK)
    return a.astype(np.uint8)
FIG=[('P','hiker','RIGHT'),('T','camper','RIGHT'),('M','delibird','UP'),('M','snover','DOWN'),('M','mudbray','RIGHT'),('T','woman_5','UP')]
def fig(so,n,k): return oi.figuur((oi.MON if so=='M' else oi.MENS)%n,k),(1 if so=='T' else None)
VAR=dict(A=None,B=b_vries,C=c_kristal,D=d_vorm,E=e_kap,F=f_brok)
if __name__=='__main__':
    uit=sys.argv[1]; Z=np.array(Image.open(REPO+'docs/concept/kaarten/gyms/zalen/ontdooiers/zaal.png').convert('RGB').resize((240,880),0)); vl=Z[304:336,20:68]; im=Image.new('RGB',(36*len(FIG)+14,68*len(VAR)))
    for y in range(0,im.height,32):
        for x in range(0,im.width,48): im.paste(Image.fromarray(vl),(x,y))
    d=ImageDraw.Draw(im)
    for j,(k,f) in enumerate(VAR.items()):
        d.text((2,j*68+38),k,fill=(255,255,255))
        for i,q in enumerate(FIG): F,b=fig(*q); a=f(F,b) if f else oi.blok_van(*q); v=Image.fromarray(a); w=np.array(im); q_=np.pad(a[...,3]>0,((0,4),(0,4)))[:-4,:-4]; q_[:52]=False; sh=np.zeros((BH,BW+4),bool); sh[:,4:]=a[...,3]>0; sh[:54]=False; X,Y=12+i*36,j*68; g=w[Y:Y+BH,X:X+BW+4]; g[sh[:, :g.shape[1]]]=(g[sh[:, :g.shape[1]]]*.78).astype(np.uint8); im.paste(Image.fromarray(w),(0,0)); im.paste(v,(X,Y),v)
    im.resize((im.width*5,im.height*5),0).save(uit+'/ijs_varianten.png'); print(im.size)
