"""Gymleaders: Gemini-front (64x64 raster) -> GBA-front, vorm 1:1, hooguit 15 kleuren. Vanuit de repo-root: python3 docs/concept/sprites/gymleaders/omzet_r1.py [ronde]"""
import sys; R=sys.argv[1] if len(sys.argv)>1 else 'r1'; sys.argv=['x','hiker']; sys.path.insert(0,'docs/concept/sprites/trainers_sielo')
import os, glob, numpy as np, omzet as z
from PIL import Image
G='docs/concept/sprites/gymleaders/'
# ingesloten wit dat achtergrond is (x,y van een pixel in het gat), met de hand aangewezen
GAT={'r1':{'nieves':[(36,30)],'ignacio':[(31,23),(21,49)],'amara':[(41,46)],'joaninha':[(37,16)],'ray':[(42,31)]},
 'r2':{'nieves':[(36,30)],'ignacio':[(49,23),(40,34),(48,34),(50,35),(21,49)],'amara':[(41,46)],'siouxsie':[(38,25)],'joaninha':[(37,16)],'ray':[(42,31)]},
 'r3':{'salvador':[(32,2)],'amara':[(45,23)],'siouxsie':[(39,23)],'joaninha':[(46,46),(44,58)],'cosmo':[(25,38)]}}
VAST=[(255,255,255),(245,55,45),(12,12,14)]
def vul(m,o,x,y):
    st=[(y,x)]; assert o[y,x].min()>235,(x,y,o[y,x])
    while st:
        y,x=st.pop()
        if m[y,x] and o[y,x].min()>235: m[y,x]=0; st+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
def palet(px,n=15):
    """als omzet.palet, maar verzadigde kleuren (mond, pepers, bal) wegen zwaarder, zodat een klein rood vlakje niet in bruin opgaat"""
    u,c=np.unique((px/6).round()*6,axis=0,return_counts=True); P=u.clip(0,255); W=c*(1+(P.max(1)-P.min(1))/40)
    while len(P)>n:
        d=((P[:,None]-P[None])**2).sum(2)*(W[:,None]*W[None]/(W[:,None]+W[None])); np.fill_diagonal(d,1e18)
        i,j=np.unravel_index(d.argmin(),d.shape); P[i]=(P[i]*W[i]+P[j]*W[j])/(W[i]+W[j]); W[i]+=W[j]; P=np.delete(P,j,0); W=np.delete(W,j)
    return P[P.sum(1).argsort()[::-1]].round()
def maten(f,P):
    """verzadiging, aandeel donkere pixels, losse pixels (geen buur in dezelfde kleur), gebruikte kleuren"""
    m=f>0; Q=np.vstack([[0,0,0],P]); L=Q@[.3,.59,.11]; v=np.pad(f,1)
    los=((v[1:-1,1:-1]!=v[:-2,1:-1])&(v[1:-1,1:-1]!=v[2:,1:-1])&(v[1:-1,1:-1]!=v[1:-1,:-2])&(v[1:-1,1:-1]!=v[1:-1,2:]))&m
    ys,xs=np.where(m); return dict(hoog=int(np.ptp(ys)+1),breed=int(np.ptp(xs)+1),px=int(m.sum()),kleuren=len(set(f[m])),donker=round(100*(L[f][m]<60).mean(),1),los=round(100*los.sum()/m.sum(),1))
if __name__=='__main__':
    for p in sorted(glob.glob(G+f'*/{R}/gemini_front.jpg')):
        n=p.split('/')[-3]; a=np.array(Image.open(p).convert('RGB')).astype(float); c=a.shape[0]/64
        o=z.raster(a,0,0,c,64,64); m=z.figuur(o)
        for g in GAT.get(R,{}).get(n,[]): vul(m,o,*g)
        # raster zuiver? spreiding binnen de cellen
        s=np.mean([a[int(y*c+4):int((y+1)*c-4),int(x*c+4):int((x+1)*c-4)].reshape(-1,3).std(0).mean() for y in range(64) for x in range(64) if m[y,x]])
        P=palet(o[m]) if R=='r3' else z.palet(o[m],vast=VAST); print(n,'celspreiding',round(s,1),end=' '); f=z.index(o,m,P); z.bewaar(f,P,p.replace('gemini_front.jpg','front.png')); print('  ',maten(f,P))
    print('Emerald:')
    for t in ['sailor','lady','leader_brawly','elite_four_drake','pike_queen_lucy','pokemon_ranger_f','pokemon_breeder_m','school_kid_m','leader_flannery','leader_winona','leader_norman']:
        i=Image.open(f'graphics/trainers/front_pics/{t}.png').crop((0,0,64,64)); print(t,maten(np.array(i).astype(int)%16,np.array(i.getpalette()[3:48]).reshape(-1,3)))
