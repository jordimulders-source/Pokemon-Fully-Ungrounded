# Stap 5d: losse scherven als schone vliegers (methode fase 3 ek3/kite.py): per modelscherf de lengteas (PCA), de twee
# punten en het breedste punt aan elke kant -> 4 hoekpunten op spritemaat. Gerasterd met pixelmidden-in-vlieger; omdat de
# scherven hier maar 3-11 px zijn, worden kleine verschuivingen (+-0,3 px), schalen (0,8-1,2) en marges geprobeerd en wint
# de rastering die (1) een schone diagonaal is: elke rij één aaneengesloten stuk, de rijen schuiven steeds in dezelfde
# richting (geen zigzag, geen rechte kolom van > 2 rijen), (2) het modeloppervlak het best benadert, (3) het zwaartepunt
# het dichtst bij het model ligt. Minstens 2 px. Tinten komen in afwerk/bouw uit de modelhelderheid.
# Uit: scherven.json
import json, numpy as np; from scipy import ndimage; from geo import *
fig=G!='.'; st,n=ndimage.label(fig,structure=np.ones((3,3))); hoofd=np.bincount(st[fig]).argmax()
def kite(m):
    ys,xs=np.where(m); P=np.c_[ys,xs].astype(float); c=P.mean(0)
    w,v=np.linalg.eigh(np.cov((P-c).T)); u=v[:,1]; p=v[:,0]; t=(P-c)@u; q=(P-c)@p
    A=P[t.argmin()]; B=P[t.argmax()]; tm=(t[q.argmax()]+t[q.argmin()])/2; Pm=c+tm*u
    return [np.array(m2s(*X)) for X in (A,Pm+q.max()*p,B,Pm+q.min()*p)]
def inkite(V,y,x,d):
    c=V.mean(0); p=np.array([y,x])
    for k in range(4):
        a=V[k]; b=V[(k+1)%4]; e=b-a; nr=np.array([e[1],-e[0]]); nr/=np.linalg.norm(nr)
        if np.dot(c-a,nr)<0: nr=-nr
        if np.dot(p-a,nr)<-d: return False
    return True
def schoon(px,slant):
    rows={}
    for y,x in px: rows.setdefault(y,[]).append(x)
    ys=sorted(rows); 
    if ys!=list(range(ys[0],ys[-1]+1)): return False
    sp=[]
    for y in ys:
        xs=sorted(rows[y])
        if xs!=list(range(xs[0],xs[-1]+1)) or len(xs)>3: return False
        sp.append((xs[0],xs[-1]))
    # slant '/' : naar beneden schuift alles naar links (x0 en x1 niet-stijgend); '\' : niet-dalend
    for (a0,a1),(b0,b1) in zip(sp,sp[1:]):
        if slant=='/' and (b0>a0 or b1>a1 or (a0==b0 and a1==b1)): return False
        if slant=='\\' and (b0<a0 or b1<a1 or (a0==b0 and a1==b1)): return False
        if not(b0<=a1+1 and a0<=b1+1): return False
    return True
out={}
for v in range(1,n+1):
    if v==hoofd or (st==v).sum()<200: continue
    m=st==v; V0=np.array(kite(m)); area=m.sum()/S**2; cm=np.array(m2s(*ndimage.center_of_mass(m)))
    A,B=V0[0],V0[2]; slant='/' if (B[0]-A[0])*(B[1]-A[1])<0 else '\\'
    best=None
    for f in (0.8,0.9,1.0,1.1,1.2):
        for dy in (-0.3,-0.15,0,0.15,0.3):
            for dx in (-0.3,-0.15,0,0.15,0.3):
                for d in (-0.1,0,0.1,0.2):
                    V=cm+(V0-cm)*f+[dy,dx]
                    px=[(y,x) for y in range(int(V[:,0].min())-1,int(V[:,0].max())+2) for x in range(int(V[:,1].min())-1,int(V[:,1].max())+2) if inkite(V,y+.5,x+.5,d)]
                    if len(px)<2 or not schoon(px,slant): continue
                    c=np.array(px).mean(0)+.5
                    sc=(abs(len(px)-area)/area, np.hypot(*(c-cm)), abs(f-1), abs(dy)+abs(dx))
                    if best is None or sc<best[0]: best=(sc,px,dict(f=f,dy=dy,dx=dx,d=d))
    sc,px,par=best
    out[str(v)]=dict(px=[list(p) for p in px],par=par,slant=slant,oppervlak=round(area,1),midden=[round(float(a),2) for a in cm])
    print(v,slant,'oppervlak %.1f'%area,'px',len(px),par,'zwaartepunt-afstand %.2f'%sc[1])
    ys=[p[0] for p in px]; xs=[p[1] for p in px]
    for y in range(min(ys),max(ys)+1): print('   %2d '%y+''.join(('#' if (y,x) in px else '.') for x in range(min(xs),max(xs)+1)),' x0=%d'%min(xs))
# Handmatig (gemeten): scherf 8 (kleinste, links) raakte na het rasteren scherf 6 en de rode vleugelrand en hield 1 px over.
# Model: tussen 6 en 8 en tussen 8 en de rand ligt telkens < 1 px. Twee pixels op de modeldiagonaal '\' die vrij liggen:
# (x7,y30) en (x8,y31) (zwaartepunt 8,0/31,0 tegen model 7,6/30,4).
out['8']['px']=[[30,7],[31,8]]; out['8']['hand']='zie commentaar scherven.py'
json.dump(out,open('scherven.json','w'),indent=0)
