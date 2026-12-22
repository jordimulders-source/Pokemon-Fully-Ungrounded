"""Gemini-model van een trainer (front 64x64 en overworld 14x21 per aanzicht) -> GBA-sprites.
Neemt elke modelpixel over, voegt alleen kleuren samen. gebruik: python3 omzet.py hiker (uit de repo-root)"""
import sys, os, numpy as np
from PIL import Image
D=f'docs/concept/sprites/trainers_sielo/{sys.argv[1]}/r1/'; os.makedirs(D+'uit',exist_ok=True)
T=(115,197,164)
def raster(a,x0,y0,c,w,h):
    o=np.zeros((h,w,3))
    for y in range(h):
        for x in range(w):
            m=c*0.28; o[y,x]=np.median(a[int(y0+y*c+m):int(y0+(y+1)*c-m)+1,int(x0+x*c+m):int(x0+(x+1)*c-m)+1].reshape(-1,3),0)
    return o
def figuur(o):
    """masker: alles behalve wit dat aan de rand vastzit"""
    h,w=o.shape[:2]; wit=o.min(2)>235; bg=np.zeros((h,w),bool); st=[(y,x) for y in range(h) for x in range(w) if y in(0,h-1) or x in(0,w-1)]
    while st:
        y,x=st.pop()
        if not(0<=y<h and 0<=x<w) or bg[y,x] or not wit[y,x]: continue
        bg[y,x]=1; st+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    return ~bg
def palet(px,n=15,vast=()):
    """samenvoegen met zo min mogelijk verlies; vast = kleuren die apart blijven"""
    u,c=np.unique(px.round(),axis=0,return_counts=True); P=u.astype(float); W=c.astype(float)
    for v in vast: W[((P-v)**2).sum(1).argmin()]*=30
    while len(P)>n:
        d=((P[:,None]-P[None])**2).sum(2)*(W[:,None]*W[None]/(W[:,None]+W[None])); np.fill_diagonal(d,1e18)
        i,j=np.unravel_index(d.argmin(),d.shape); P[i]=(P[i]*W[i]+P[j]*W[j])/(W[i]+W[j]); W[i]+=W[j]; P=np.delete(P,j,0); W=np.delete(W,j)
    return P[P.sum(1).argsort()[::-1]].round()
def index(o,m,P):
    ix=((o[:,:,None]-P)**2).sum(3).argmin(2)+1; ix[~m]=0
    e=np.sqrt(((o-P[ix-1])**2).sum(2))[m]; print('kleurfout gem/max',e.mean().round(1),e.max().round(1)); return ix
def bewaar(ix,P,p):
    im=Image.fromarray(ix.astype(np.uint8),'P'); pal=list(T)+[int(v) for v in P.flatten()]; im.putpalette(pal+[0]*(48-len(pal))); im.save(p,bits=4)
def zoek(P,k): return int(((P-np.array(k))**2).sum(1).argmin())+1
def hiker(f,P):
    """alleen technisch: ingesloten wit, huidkleur in de stok, los grijs pixeltje op de rand"""
    huid,hout,wit,grijs=zoek(P,(182,107,77)),zoek(P,(181,146,76)),zoek(P,(254,254,255)),zoek(P,(147,132,114)); n=[]
    for y in range(64):
        for x in range(64):
            v=f[y,x]
            if v==wit and x>40: f[y,x]=0; n.append((x,y,'wit'))
            if v==huid and x<13 and (y>=29 or (y<22 and x>10)): f[y,x]=hout; n.append((x,y,'stok'))
            if v==grijs and y>40: f[y,x]=0; n.append((x,y,'los'))
    print('gerepareerd',n); return f
REPARATIE={'hiker':hiker}
# loopframes: bovenlijf 1 px lager, een voet omhoog (beweging van de oude hiker); e/f enz. = index in het overworldpalet
OP={'hiker':dict(
 voor=["....feeffeef....","....faddffff....",".....fff........"],
 opzij=[["...faeffeeff....","...ffff.faddf...","........ffff...."],["....feeffeeff...","...faddf.ffff...","...ffff........."]])}
# zelfde sprite, kleuren van de battle sprite
FRONTKLEUR={'hiker':[(241,184,58),(197,160,84),(219,150,107),(182,107,77),(158,129,69),(147,120,66),(217,76,64),(129,108,61),(107,163,72),(110,90,52),(143,62,53),(68,100,52),(81,67,45),(120,100,58),(24,20,16)]}
def loop(F,op):
    r=lambda t:np.array([[0 if c=='.' else int(c,16) for c in l] for l in t]); V,A,O=F; uit=[V,A,O]
    for G in(V,A):
        for spiegel in(0,1):
            n=np.zeros((32,16),int); n[11:29]=G[10:28]
            k=slice(12,15) if spiegel else slice(1,4); n[21:28,k]=0; n[21:27,k]=G[21:27,k]   # die hand blijft een pixel hoger
            b=r(op['voor']); n[29:32]=b[:,::-1] if spiegel else b; uit.append(n)
    for b in op['opzij']:
        n=np.zeros((32,16),int); n[11:29]=O[10:28]; n[29:32]=r(b); uit.append(n)
    return np.hstack(uit)
def main():
    a=np.array(Image.open(D+'gemini_front.png').convert('RGB')).astype(float)
    o=raster(a,0,0,16,64,64); m=figuur(o); P=palet(o[m],vast=[(255,255,255),(240,180,50)]); f=index(o,m,P); f=REPARATIE.get(sys.argv[1],lambda f,P:f)(f,P); bewaar(f,P,D+'uit/front.png'); print(P.astype(int).tolist())
    b=np.array(Image.open(D+'gemini_overworld.png').convert('RGB')).astype(float)
    V=[raster(b,x,260,26,14,21) for x in(26,442,858)]; M=[figuur(v) for v in V]
    Q=palet(np.concatenate([v[k] for v,k in zip(V,M)]),vast=[(240,210,50)]); print(Q.astype(int).tolist())
    F=[]
    for v,k in zip(V,M):
        g=np.zeros((32,16),int); g[10:31,1:15]=index(v,k,Q); F.append(g)
    np.set_printoptions(linewidth=200)
    for g in F: print('\n'.join(''.join('.' if v==0 else '%x'%v for v in r) for r in g[10:]))
    S=loop(F,OP[sys.argv[1]]); bewaar(S,Q,D+'uit/overworld_model.png'); bewaar(S,np.array(FRONTKLEUR[sys.argv[1]]),D+'uit/overworld_frontkleur.png')
if __name__=='__main__': main()
