"""Lengte, schaduw, tinten en belijning van de gymleaders tegen alle mensen van 16x32 uit Emerald (en FRLG). Uit de repo-root."""
import glob, sys, os, numpy as np
from PIL import Image
P='graphics/object_events/pics/people/'
NIET='colress ghetsis n_ rood zinzolin shadow_triad neo_plasma petrel cynthia mustard zinnia quinty floyl klunp slunk ooump teala gaucho hiker. fisherman. bike running surfing underwater field_move fishing decorating watering lying swim sitting'.split()
def maat(p):
    i=Image.open(p); a=np.array(i)
    if i.mode!='P' or i.height!=32 or i.width<48 or i.width%16 or (i.width//16) not in (3,9,10,12): return
    q=np.array((i.getpalette()+[0]*48)[:48]).reshape(-1,3).astype(float); L=q@[.299,.587,.114]; r={}
    for k,n in enumerate(('voor','achter','opzij')):
        g=a[:,k*16:k*16+16]; m=g>0
        if m.sum()<120: return
        ys=np.nonzero(m.any(1))[0]; xs=np.nonzero(m.any(0))[0]; n8=np.pad(m,1); rand=m&~(n8[:-2,1:-1]&n8[2:,1:-1]&n8[1:-1,:-2]&n8[1:-1,2:])
        l=L[g]; z=np.pad(g,1); los=m&~((z[:-2,1:-1]==g)|(z[2:,1:-1]==g)|(z[1:-1,:-2]==g)|(z[1:-1,2:]==g))
        r[n]=dict(hoog=np.ptp(ys)+1,breed=np.ptp(xs)+1,spreiding=l[m].std(),rand=l[rand].mean(),licht=np.percentile(l[m],97),donker=(l[m]<45).mean()*100,los=los.sum()/m.sum()*100,tinten=len(np.unique(g[m])))
    return r
if __name__=='__main__':
    E={}
    for p in sorted(glob.glob(P+'*.png')+glob.glob(P+'gym_leaders/*.png')+glob.glob(P+'elite_four/*.png')+glob.glob(P+'team_*/*.png')+glob.glob(P+'frontier_brains/*.png')+glob.glob(P+'*/walking.png')):
        if any(x in p.split('people/')[1] or x==os.path.basename(p) for x in NIET+['n.png']): continue
        m=maat(p)
        if m: E[p.split('people/')[1][:-4]]=m
    print(len(E),'Emerald/FRLG-mensen'); h=[m['voor']['hoog'] for m in E.values()]; print('hoogte',{int(v):h.count(v) for v in sorted(set(h))},'langste',sorted(((int(m['voor']['hoog']),n) for n,m in E.items()),reverse=True)[:8])
    V='salvador nieves ignacio amara siouxsie joaninha ray cosmo'.split(); r=sys.argv[1] if len(sys.argv)>1 else 'r1'
    for z in ('voor','achter','opzij'):
        print('\n'+z+' '*8+''.join('%10s'%k for k in E['norman' if 0 else next(iter(E))][z]))
        A={k:np.percentile([m[z][k] for m in E.values()],[10,50,90]) for k in next(iter(E.values()))[z]}
        for i,n in enumerate(('p10','mediaan','p90')): print('%-12s'%n+''.join('%10.0f'%A[k][i] for k in A))
        for n in V:
            m=maat(f'docs/concept/sprites/gymleaders/ow/{r}/{n}.png')[z]; print('%-12s'%n+''.join('%9.0f'%m[k]+('*' if m[k]<A[k][0]-.5 or m[k]>A[k][2]+.5 else ' ') for k in A))
