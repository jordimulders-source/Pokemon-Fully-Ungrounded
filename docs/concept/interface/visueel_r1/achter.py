"""Gevechtsachtergronden uit de landschappen van de opening: 256x112, 3 paletten van 15, max 640 tegels."""
import sys,os; sys.path.insert(0,'tools/grounded')
import numpy as np, opening as o
from PIL import Image
S=os.environ['SC']
def flat(layers,pal,top,h=112):
    a=np.zeros((h,256,3),np.uint8)
    for img,p in zip(layers,pal):
        pp=np.array([(0,0,0)]+[tuple(int(v) for v in c) for c in p]+[(255,0,255)]*16,np.uint8)
        im=img[top:top+h,:256] if img.shape[1]==256 else img[top:top+h,128:384]
        a=np.where((im>0)[...,None],pp[im],a)
    return a
def hoogvlakte():
    H=46
    sky=o.sky_grad(160,256,6,H,3)
    o.clouds(sky,256,[(78,14,30),(140,26,18),(210,10,26)],7,4,25); sky[H:]=6
    y,x,b=o.grid(160)
    m,s,a,z=o.relief(256,40,[(36,14,40,40),(112,24,26,34),(178,12,34,46),(232,26,26,32)],40,H,tilt=.05,rough=7)
    far=np.zeros((160,256),int); sn=a>22+(o.wn(160,256,8,44)-.5)*9
    far[m]=np.where(sn,1+o.tone(s,3,b,.2,.95),4+o.tone(s,4,b,.1,.95))[m]; far[H:]=0
    # de vlakte: banen gras in perspectief, zandplekken, pollen ichu die naar voren groter worden
    yy,xx=np.mgrid[0:160,0:256].astype(float); d=np.maximum(yy-H+3,1); Z=900/d
    big=o.noise((420,1200),34,80); sm=o.noise((420,1200),8,77)
    P=lambda t,sx,sz:t[(np.clip(Z*4*sz,0,1e6).astype(int))%420,(np.clip((xx-128)*Z/90*sx+500,0,1e6).astype(int))%1200]
    v=P(big,2.2,1.6)*.7+P(sm,3,3)*.3; bb=o.BAYER[yy.astype(int)%4,xx.astype(int)%4]
    g=1+np.clip(np.floor((v-.28)*9+(bb-.5)*.7),0,3).astype(int)
    g=np.where(P(big,1.4,1.1)>.66,5+(P(sm,3,3)>.5),g); g[:H]=0
    front=np.zeros((160,256),int); r=np.random.default_rng(4)
    for by in sorted(r.uniform(H+3,122,150)):
        k=(by-H)/66; cx=r.uniform(0,256); n=int(3+k*13); ln=1.5+k*10
        for i in range(n):
            a0=-np.pi/2+r.normal(0,.5); X,Y=cx+r.uniform(-1,1)*k*3,by; c=1+int(r.integers(0,3)); L=ln*r.uniform(.6,1.1)
            for j in range(int(L)):
                if 0<=int(Y)<160: front[int(Y),int(X)%256]=c if j<L*.7 else max(c-1,1)
                X+=np.cos(a0); Y+=np.sin(a0)
        for X in range(int(cx-k*5),int(cx+k*7)): front[min(int(by),159),X%256]=4
    pal=[o.grad([(48,110,204),(98,166,232),(178,220,244),(234,244,246)],6)+[(255,255,255),(238,244,252),(206,222,242),(170,194,228)],
         [(255,255,255),(222,228,246),(180,190,226),(176,128,132),(148,104,124),(118,84,116),(88,68,104)],
         [(226,206,120),(206,180,94),(180,158,80),(148,138,72),(222,188,142),(198,158,120)],
         [(250,226,130),(222,180,86),(168,124,62),(120,104,58)]]
    return [sky,far,g,front],pal,0
def fit(rgb,seed=0):
    """3 paletten van 15 kleuren, per tegel de best passende (k-means op tegels)"""
    T=(rgb>>3)<<3; h,w=T.shape[:2]
    tl=[T[y:y+8,x:x+8].reshape(-1,3).astype(int) for y in range(0,h,8) for x in range(0,w,8)]
    from collections import Counter
    def pal15(px):
        im=Image.fromarray(np.array(px,np.uint8).reshape(1,-1,3)); q=im.quantize(15,method=Image.MEDIANCUT,kmeans=3,dither=0)
        p=np.array(q.getpalette()[:45]).reshape(-1,3); return (p[:len(set(q.getdata()))]>>3)<<3
    lab=np.array([int(3*(i//(w//8))/(h//8)) for i in range(len(tl))])
    err=lambda t,p:((t[:,None]-p[None])**2).sum(2).min(1).sum()
    for _ in range(14):
        ps=[pal15(np.concatenate([t for t,l in zip(tl,lab) if l==k])) for k in range(3)]
        lab=np.array([np.argmin([err(t,p) for p in ps]) for t in tl])
    seen={}; tiles=[np.zeros((8,8),np.uint8)]; mp=np.zeros((32,64),'<u2')
    for i,(t,l) in enumerate(zip(tl,lab)):
        ix=((t[:,None]-ps[l][None])**2).sum(2).argmin(1).reshape(8,8).astype(np.uint8)+1
        for fl,v in ((0,ix),(1,ix[:,::-1]),(2,ix[::-1]),(3,ix[::-1,::-1])):
            if v.tobytes() in seen: n=seen[v.tobytes()]; break
        else: fl=0; n=len(tiles); seen[ix.tobytes()]=n; tiles.append(ix)
        y,x=divmod(i,w//8); mp[y,x]=mp[y,x+32]=n|fl<<10|(l+2)<<12
    out=np.zeros_like(rgb)
    for i,(t,l) in enumerate(zip(tl,lab)):
        y,x=divmod(i,w//8); out[y*8:y*8+8,x*8:x*8+8]=ps[l][((t[:,None]-ps[l][None])**2).sum(2).argmin(1)].reshape(8,8,3)
    return out,ps,tiles,mp
def bewaar(d,ps,tiles,mp):
    while len(tiles)%16: tiles.append(np.zeros((8,8),np.uint8))
    a=np.zeros((len(tiles)//16*8,128),np.uint8)
    for i,t in enumerate(tiles): a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
    im=Image.fromarray(a,'P'); im.putpalette(sum([[k*17]*3 for k in range(16)],[])); im.save(d+'/tiles.png',bits=4)
    np.concatenate([mp[:,:32].ravel(),mp[:,32:].ravel()]).astype('<u2').tofile(d+'/map.bin')
    L=['JASC-PAL','0100','48']
    for p in ps:
        L+=['0 0 0']+['%d %d %d'%tuple(c) for c in p]+['0 0 0']*(15-len(p))
    open(d+'/palette.pal','w',newline='').write('\r\n'.join(L)+'\r\n')
def maak(n):
    if n=='hoogvlakte': L,P,t=hoogvlakte()
    else: L,P=getattr(o,n)()[:2]; L=[np.delete(np.roll(l,-56,1),range(90,106),0) for l in L] if n=='jungle' else L; t={'salt':34,'jungle':32,'lagoon':42}[n]
    return fit(flat(L,P,t))
if __name__=='__main__':
    os.makedirs(S+'/bg',exist_ok=True); im=Image.new('RGB',(256*2+8,112*2+8))
    for i,n in enumerate(['hoogvlakte','salt','jungle','lagoon']):
        r=maak(n); print(n,len(r[2]),'tegels'); Image.fromarray(r[0]).save(f'{S}/bg/{n}.png'); im.paste(Image.fromarray(r[0]),(i%2*264,i//2*120))
        os.makedirs(f'{S}/bg/{n}',exist_ok=True); bewaar(f'{S}/bg/{n}',*r[1:])
    im.resize((im.width*2,im.height*2),0).save(S+'/bg.png')
