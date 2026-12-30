# Meet bij Gen 3-sprites met een verre (links) en nabije (rechts) vleugel: oppervlakteverhouding,
# lineaire schaal en waar de wortel van de verre vleugel ligt t.o.v. de nabije.
import numpy as np, colorsys
from PIL import Image
from collections import deque
REF={'charizard':lambda h,s,v:0.48<h<0.62 and s>0.6,
     'aerodactyl':lambda h,s,v:0.74<h<0.84 and s>0.3,
     'skarmory':lambda h,s,v:(h<0.06 or h>0.95) and s>0.5}
def comps(m):
    H,W=m.shape; seen=np.zeros_like(m); out=[]
    for y in range(H):
        for x in range(W):
            if m[y,x] and not seen[y,x]:
                q=deque([(y,x)]); seen[y,x]=1; p=[]
                while q:
                    a,b=q.popleft(); p.append((a,b))
                    for da in (-1,0,1):
                        for db in (-1,0,1):
                            c,d=a+da,b+db
                            if 0<=c<H and 0<=d<W and m[c,d] and not seen[c,d]: seen[c,d]=1; q.append((c,d))
                out.append(p)
    return sorted(out,key=len,reverse=True)
for n,f in REF.items():
    a=np.asarray(Image.open(f'graphics/pokemon/{n}/anim_front_gba.png').convert('RGBA').crop((0,0,64,64))).astype(int)
    m=np.zeros((64,64),bool)
    for y in range(64):
        for x in range(64):
            if a[y,x,3]: m[y,x]=f(*colorsys.rgb_to_hsv(*(a[y,x,:3]/255)))
    c=comps(m)[:2]
    c=sorted(c,key=lambda p:np.mean([q[1] for q in p]))  # links = ver
    ver,nab=c
    body=(a[...,3]>0)&~m&(a[...,:3].sum(2)>80)   # lijf, zonder omlijning
    def wortel(p):
        pts=[(y,x) for y,x in p if any(body[min(63,max(0,y+dy)),min(63,max(0,x+dx))] for dy in (-2,0,2) for dx in (-2,0,2))]
        ys,xs=zip(*pts); return np.mean(xs),np.mean(ys)
    vx,vy=wortel(ver); nx,ny=wortel(nab)
    print(f'{n:11s} opp ver/nabij {len(ver)}/{len(nab)} = {len(ver)/len(nab):.2f}  lineair {np.sqrt(len(ver)/len(nab)):.2f}  '
          f'wortel ver ({vx:.0f},{vy:.0f}) nabij ({nx:.0f},{ny:.0f})  dx={vx-nx:+.0f} dy={vy-ny:+.0f}  hoogte ver/nabij {(max(q[0] for q in ver)-min(q[0] for q in ver)+1)/(max(q[0] for q in nab)-min(q[0] for q in nab)+1):.2f}')
