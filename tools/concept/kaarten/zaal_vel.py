"""Controlevel van een gymzaal: elk verschillend voorwerp links zoals getekend, rechts zoals het na de GBA-omzetting in de zaal staat, plus een verschilbeeld van alle standen.
Gebruik: python3 -B zaal_vel.py <zandloper|lont|stoet> <uitmap>   ->  assets_1.png .., assets.txt, verschil.png (getekend | omgezet | afwijking) en de aantallen.
VLEK = tegel waarin minstens 3 pixels zichtbaar (afstand > 30, licht en tint samen) een andere kleur kregen."""
import sys,os,runpy
import numpy as np
from PIL import Image,ImageDraw
import gba,gymzaal
from sielo import C
naam,UIT=sys.argv[1:3]; os.makedirs(UIT,exist_ok=True); sys.argv=[naam+'.py']; hier=os.path.dirname(os.path.abspath(__file__))
Z,L,VANG=[],[],{}; _i=gymzaal.Zaal.__init__; _at=C.at; _c=gba.compileer
def init(s,*a,**k): _i(s,*a,**k); Z.append(s)
def at(s,o,x,y):
    if Z:
        for k in range(Z[0].n):
            if s is Z[0].g[k] or s is Z[0].b[k]: L.append((k,x,y,o,s is Z[0].b[k]))
    _at(s,o,x,y)
def comp(g,b,uit,*a,**k):
    if 'g' not in VANG: g_,b_=getattr(Z[0],'getekend',(g,b)); VANG.update(g=g_.copy(),b=b_.copy())
    VANG['uit']=uit; VANG['r']=r=_c(g,b,uit,*a,**k); return r
_k=getattr(gymzaal,'kleuren_delen',None)
def delen(g,b,*a,**k): VANG.update(g=g.copy(),b=b.copy()); r=_k(g,b,*a,**k); VANG.update(g2=g.copy(),b2=b.copy()); print('  gedeeld:',' '.join(sorted(r))); return r
gymzaal.Zaal.__init__=init; C.at=at; gba.compileer=comp; gymzaal.kleuren_delen=delen; gymzaal.Zaal.bouw.__globals__['kleuren_delen']=delen
runpy.run_path(f'{hier}/{naam}.py',run_name='__main__')
K=Z[0]; HP=K.H*16; g,b=VANG['g'],VANG['b']; op=K.beeld                     # beeld = zoals de hardware het toont
van=np.where(b[...,3:]>0,b[...,:3],g[...,:3])[:op.shape[0]]; 
V=lambda A:np.concatenate([A*gba.W3,(A[...,:1]-A[...,1:2])*.55,(A[...,1:2]-A[...,2:])*.42],-1); x1,x2=(van&0xF8).astype(float),(op&0xF8).astype(float); lm=lambda A:A@np.array([.30,.59,.11])<66
d=np.sqrt(((V(x1)-V(x2))**2).sum(-1)); d[lm(x1)&lm(x2)]*=.75; t=(d>30).reshape(d.shape[0]//8,8,-1,8).sum((1,3)); vl=np.argwhere(t>=3)
print(f'{naam}: tegels {VANG["r"]["tegels"]} (getekend {VANG["r"]["tegels_getekend"]}), samengevoegd {VANG["r"]["samengevoegd"]}, pixels anders {int((d>0).sum())}, zichtbaar anders {int((d>30).sum())}, VLEKKEN {len(vl)}, ergste (n,stand,x,y)',sorted(((int(t[y,x]),int(y*8//HP),int(x//2),int(y*8%HP//16)) for y,x in vl),reverse=True)[:8])
heat=(van*.35).astype(np.uint8); heat[d>0]=np.stack([np.clip(90+d*3,0,255),np.clip(200-d*3,0,255),0*d+40],-1)[d>0].astype(np.uint8)
n=K.n; Image.fromarray(np.hstack([np.vstack([a[k*HP:(k+1)*HP] for k in range(n)]) for a in (van,op,heat)])).save(UIT+'/verschil.png')
zien={}
for k,x,y,o,bv in L: zien.setdefault((o.w,o.h,o.a.tobytes()),(k,x,y,o))
lijst=sorted(zien.values(),key=lambda q:-q[3].h*1000-q[3].w); S=4; B=1600; vel=[]; txt=[]; im=Image.new('RGB',(B,1500),(224,200,120)); dr=ImageDraw.Draw(im); X=Y=8; rij=0
for i,(k,x,y,o) in enumerate(lijst,1):
    s=S if o.w<120 else 2; w=(o.w*2+12)*s+10; h=(o.h+8)*s+16
    if X+w>B: X=8; Y+=rij+8; rij=0
    if Y+h>1500: vel.append(im); im=Image.new('RGB',(B,1500),(224,200,120)); dr=ImageDraw.Draw(im); X=Y=8; rij=0
    y0,x0=max(0,y),max(0,x); q=d[k*HP+y0:k*HP+min(HP,y+o.h),x0:x+o.w]; m=o.a[y0-y:,x0-x:,3][:q.shape[0],:q.shape[1]]>0; z=int(((q>30)&m).sum())
    dr.text((X,Y),f'{i}: {z}',fill=(180,0,0) if z>3 else (0,0,0)); a=Image.fromarray(o.a.astype('uint8'),'RGBA').resize((o.w*s,o.h*s),0); im.paste(a,(X,Y+14),a)
    im.paste(Image.fromarray(op[k*HP:(k+1)*HP]).crop((x-2,y-2,x+o.w+2,y+o.h+2)).resize(((o.w+4)*s,(o.h+4)*s),0),(X+(o.w+4)*s,Y+14)); X+=w+8; rij=max(rij,h); txt.append(f'{i} {o.w}x{o.h} stand {k} op {x//16},{y//16} zichtbaar anders {z}')
vel.append(im); [q.save(f'{UIT}/assets_{i}.png') for i,q in enumerate(vel,1)]; open(UIT+'/assets.txt','w').write('\n'.join(txt)); print(len(lijst),'voorwerpen,',len(vel),'vellen')
