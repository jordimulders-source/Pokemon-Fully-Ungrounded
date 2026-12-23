"""Overworlds protagonisten, ronde 1: elke modelpixel overnemen (raster 22,2 beeldpixels per halve cel), 15 kleuren. Uit de repo-root."""
import sys, numpy as np
from PIL import Image
D='docs/concept/sprites/protagonist/ow/'; CEL=44.43
sys.path.insert(0,'docs/concept/sprites/trainers_sielo'); A=sys.argv; sys.argv=['x','hiker']; import omzet as T; sys.argv=A
NAMEN='m1 m2 m3 m4 v1 v2 v3 v4 alien'.split()
# kleuren die apart moeten blijven
VAST={'m1':[(28,178,196),(250,212,90),(255,255,255)],'m2':[(60,186,180),(255,230,175)],'m3':[(255,255,255),(125,30,42)],'m4':[(160,105,165),(245,130,30)],'v1':[(65,95,150),(247,105,160),(255,255,255)],'v2':[(255,198,72),(255,255,255)],'v3':[(235,165,55),(255,255,255)],'v4':[(220,165,65),(255,215,195)],'alien':[(255,255,255),(250,175,45),(110,75,140)]}
def lees(n,ronde='r1'):
    b=np.array(Image.open(f'{D}gemini/{n}_{ronde}.jpg').convert('RGB')).astype(float); H=[]
    for x0 in(2,20,38):
        h=np.zeros((64,32,3))
        for y in range(64):
            for x in range(32):
                Y=(2+y/2)*CEL-1; X=(x0+x/2)*CEL-1; h[y,x]=np.median(b[int(Y+6):int(Y+17),int(X+6):int(X+17)].reshape(-1,3),0)
        h[-1]=h[-2]; h[:2]=255   # vakrand
        H.append(h)
    if n=='v2': H=[np.concatenate([h[2:],np.full((2,32,3),255.)]) for h in H]   # stond een pixel te laag
    vol=np.concatenate([h.reshape(-1,3) for h in H]); vol=vol[vol.min(1)<232]
    P=T.palet(np.concatenate([vol[::2],np.full((40,3),255.)]),vast=VAST[n]); F=[]; tie=[]
    for k,h in enumerate(H):
        ix=((h[:,:,None]-P)**2).sum(3).argmin(2)+1; g=np.zeros((32,16),int); W=np.array([[(h[2*y:2*y+2,2*x:2*x+2].min(2)>232).sum()>2 for x in range(16)] for y in range(32)])
        for y in range(32):
            for x in range(16):
                q=np.bincount(ix[2*y:2*y+2,2*x:2*x+2].ravel(),minlength=16)
                if n=='alien' and q[1]<3: q[1]=0   # wit naast de rand is achtergrond
                g[y,x]=q.argmax()
                if n=='alien' and q[15]==q.max(): g[y,x]=15   # omlijning (halve pixels) houden
                if q.max()==2: tie.append((k,y,x,'/'.join('%x'%i for i in np.where(q==2)[0])))
        o=np.where(W[:,:,None],255.,0.)*np.ones(3); m=T.figuur(o); g[~m]=0; F.append(g)
        wit=[(y,x) for y in range(32) for x in range(16) if W[y,x] and m[y,x]]; print(n,k,'ingesloten wit',wit)
    print(n,'gelijkspel',tie); return F,P
LEEG={('v1',0):[(21,4),(21,11)],('v1',1):[(21,4),(21,11)],('v2',2):[(18,10)],('v3',0):[(20,4),(20,11),(21,3),(21,12)],('v3',1):[(20,4),(20,11),(21,3),(21,12),(22,2),(22,13)],('v3',2):[(21,10)]}
def schoon(n,F):
    for k,g in enumerate(F):
        for y,x in LEEG.get((n,k),()): g[y,x]=0            # achtergrond tussen haar en schouder
    if n=='v2': F[2][15,4]=F[0][15,6]                      # opzij had het oog geen pupil
    if n=='alien':                                         # oogring van 5x6 halve pixels wordt 3x3
        for k,x0 in((0,4),(0,9),(2,3)): F[k][14:17,x0:x0+3]=1; F[k][15,x0+1]=10
    return F
def loop(n,F,schoen,been,zool=15):
    """zes loopframes: lijf 1 px lager, een voet omhoog; opzij twee passen. schoen = teen..hiel"""
    uit=list(F)
    for i in range(4):
        G=F[i//2]; m=np.zeros((32,16),int); m[1:29]=G[:28]; op,neer=(slice(8,16),slice(0,8)) if i%2==0 else (slice(0,8),slice(8,16))
        m[29:32,neer]=G[28:31,neer]; m[29:31,op]=G[29:31,op]
        koffer=n=='m3' and (i//2==0)==(op.start==8)      # hand met de tas beweegt niet los
        k=slice(1,4) if i%2==0 else slice(12,15)
        if not koffer: m[21:28,k]=0; m[21:27,k]=G[21:27,k]
        if n=='m3': c=slice(1,3) if i<2 else slice(13,15); m[27:32,c]=0; m[27:31,c]=G[26:30,c]
        uit.append(m)
    G=F[2]; s=list(schoen); b=been; f=15; z=[zool]*4
    for r in(([(3,[f]+s+[f,b,b,f])],[(3,z),(8,[f]+s+[f])],[(8,z)]),([(4,[f,b,b,f]+s+[f])],[(3,[f]+s+[f]),(9,z)],[(3,z)])):
        m=np.zeros((32,16),int); m[1:29]=G[:28]
        for y,l in enumerate(r):
            for x,v in l: m[29+y,x:x+len(v)]=v
        uit.append(m)
    return np.hstack(uit)
STAP={'m1':([1,6,1],14),'m2':([5,6,10],4),'m3':([13]*3,12),'m4':([13,4,13],2),'v1':([1,7,7],9),'v2':([1,3,1],9),'v3':([12,12,13],5),'v4':([13]*3,2,13),'alien':([2,2,4],2)}
NAAM=['Blonde man','Man, sombrero','Man, gele muts','Man, vissershoedje','Blonde vrouw','Vrouw, rugzak','Vrouw, vlechten','Vrouw, baret','Alien']
if __name__=='__main__':
    from PIL import ImageDraw, ImageFont
    s=6; f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); W=Image.new('RGB',(1330,9*170),(150,200,140)); d=ImageDraw.Draw(W); C={}
    for j,n in enumerate(NAMEN):
        F,P=lees(n); F=schoon(n,F); S=loop(n,F,*STAP[n]); T.bewaar(S,P,D+n+'_overworld_r1.png'); C[n]=S,P
        R=np.vstack([[150,200,140],P]).astype(np.uint8); d.text((8,j*170+75),NAAM[j],font=f,fill=(20,20,20))
        for k in range(9): W.paste(Image.fromarray(R[S[6:32,k*16:k*16+16]]).resize((96,156),0),(230+k*118+(k>2)*24,j*170+8))
    W.save(D+'vel_r1.png'); fr=[]
    for t in range(4):
        X=np.full((3*36+2,3*56+2,3),(136,192,112),np.uint8)
        for j,n in enumerate(NAMEN):
            S,P=C[n]
            for k,q in enumerate(((0,3,0,4),(1,5,1,6),(2,7,2,8))):
                a=S[:,q[t]*16:q[t]*16+16]; m=a>0; y=2+j//3*36; x=3+j%3*56+k*17; X[y:y+32,x:x+16][m]=P[a[m]-1]
        fr.append(Image.fromarray(X).resize((X.shape[1]*6,X.shape[0]*6),0))
    fr[0].save(D+'loop_r1.gif',save_all=True,append_images=fr[1:],duration=130,loop=0)
