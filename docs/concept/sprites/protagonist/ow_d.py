"""Overworldproef d (vakken van 16x32): elke modelpixel overnemen, 15 kleuren, loopframes. Uit de repo-root."""
import sys, numpy as np
from PIL import Image
sys.path.insert(0,'docs/concept/sprites/trainers_sielo'); A=sys.argv; sys.argv=['x','hiker']; import omzet as T; sys.argv=A
D='docs/concept/sprites/protagonist/r2/overworld/'; c=22.21
VAST={'v1':[(0,0,0),(255,200,170)],'m2':[(0,0,0),(255,255,255),(0,184,164)]}
def standen(n):
    b=np.array(Image.open(D+n+'d_gemini.png').convert('RGB')).astype(float)
    V=[T.raster(b,x*c,12*c,c,14,21) for x in(3,21,39)]; M=[T.figuur(v) for v in V]
    Q=T.palet(np.concatenate([v[k] for v,k in zip(V,M)]),vast=VAST[n]); F=[]
    for v,k in zip(V,M):
        g=np.zeros((32,16),int); g[10:31,1:15]=T.index(v,k,Q); F.append(g)
    return F,Q
# onderste drie rijen per loopframe (rij 29-31): voor links/rechts, achter links/rechts, opzij 1/2; bij De Koffer niet spiegelen (rood en creme been)
BEEN={'v1':[["....faaffcad....","....dacf.ff.....",".....ff........."],["....dacff22f....",".....ff.fcad....",".........ff....."],
            ["....f22ffcad....","....dacf.fff....","....fff........."],["....dacffaaf....","....fff.fcad....",".........fff...."],
            ["...faacf55f.....","...ffff.faacf...","........ffff...."],["....f55faacf....","...faacf.ffff...","...ffff........."]],
      'm2':[["...94449.9112...","...2119..fff....","....fff........."],["...2119.94449...","....fff..9112...",".........fff...."],
            ["...94449.9332...","...2339..fff....","....fff........."],["...2339.94449...","....fff..9332...",".........fff...."],
            ["...211894649....","...ffff.21189...","........ffff...."],["....94492119....","...21189.ffff...","...ffff........."]]}
def loop(F,B):
    r=lambda t:np.array([[0 if c=='.' else int(c,16) for c in l] for l in t]); uit=list(F)
    for i,b in enumerate(B):
        G=F[i//2]; n=np.zeros((32,16),int); n[11:29]=G[10:28]
        if i<4: k=slice(12,15) if i%2 else slice(1,4); n[21:28,k]=0; n[21:27,k]=G[21:27,k]   # die hand blijft een pixel hoger
        n[29:32]=r(b); uit.append(n)
    return np.hstack(uit)
if __name__=='__main__':
    s=8; W=Image.new('RGB',(168*s,68*s),'white'); C={}
    G='graphics/object_events/pics/people/gym_leaders/'
    for j,(n,e) in enumerate((('v1','flannery'),('m2','norman'))):
        F,Q=standen(n)
        if n=='m2':   # oogjes op het slaapmasker stonden op halve pixels
            for x in(5,6,9,10): F[0][15,x]=14
            F[2][15,3]=14
        S=loop(F,BEEN[n]); T.bewaar(S,Q,D+n+'d_overworld.png')
        P=np.vstack([[255,255,255],Q]).astype(np.uint8); rgb=P[S]; C[n]=rgb
        for k in range(9): W.paste(Image.fromarray(rgb[:,k*16:k*16+16]).resize((16*s,32*s),0),((k*18+(k>2)*3)*s,(j*34)*s))
    W.save(D+'vel_d.png')
    W=Image.new('RGB',(112*s,68*s),'white')
    for j,(n,e) in enumerate((('v1','flannery'),('m2','norman'))):
        im=Image.open(G+e+'.png').crop((0,0,48,32)); m=np.array(im)>0; b=np.array(im.convert('RGB')); b[~m]=255
        for k in range(3):
            W.paste(Image.fromarray(C[n][:,k*16:k*16+16]).resize((16*s,32*s),0),(k*18*s,j*34*s)); W.paste(Image.fromarray(b[:,k*16:k*16+16]).resize((16*s,32*s),0),((58+k*18)*s,j*34*s))
    W.save(D+'vel_d_emerald.png')
    fr=[]
    for t in range(4):
        X=np.full((36,76,3),(136,192,112),np.uint8)
        for j,n in enumerate(('v1','m2')):
            for k,seq in enumerate(((0,3,0,4),(2,7,2,8))):
                q=C[n][:,seq[t]*16:seq[t]*16+16]; S=np.array(Image.open(D+n+'d_overworld.png'))[:,seq[t]*16:seq[t]*16+16]
                y,x=2,3+j*36+k*17; X[y:y+32,x:x+16][S>0]=q[S>0]
        fr.append(Image.fromarray(X).resize((76*8,36*8),0))
    fr[0].save(D+'loop_d.gif',save_all=True,append_images=fr[1:],duration=130,loop=0)
