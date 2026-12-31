"""Pumakay, Kunturay, Yakuray ronde 2 (31 dec): rooster van 9 px (Pumakay 8,67) pixel voor pixel overnemen; kleuren = dichtstbijzijnde kleur uit het eigen palet van de front."""
import os,sys
import numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));B=H+'/../';R=H+'/../../../../graphics/pokemon/'
def pal(n): return np.array([[int(v) for v in r.split()] for r in open(R+n+'/normal.pal').read().split('\n')[3:19]])
CS={'pumakay':8.67}
def lees(n):
    cs=CS.get(n,9.02)
    a=np.asarray(Image.open(B+n+'/overworld/gemini_r2.png').convert('RGB')).astype(int);P=pal(n);V=[]
    for x0 in(13,585,1156):
        b=a[14:562,x0+1:x0+558];best=None
        for ax in(1,0):                                                     # fase van het rooster per vak
            e=np.abs(np.diff(b,axis=ax)).sum(2).sum(1-ax).astype(float);o=max(np.arange(0,9,.5),key=lambda o:sum(e[max(0,min(len(e)-1,int(round(o+k*cs))-1))] for k in range(61)))
            if ax: ox=o
            else: oy=o
        G=np.zeros((66,66),int);bg=np.median(b[:10].reshape(-1,3),0)
        for j in range(65):
            for i in range(65):
                q=b[max(0,int(oy+(j-1)*cs+2)):max(0,int(oy+j*cs-2)),max(0,int(ox+(i-1)*cs+2)):max(0,int(ox+i*cs-2))].reshape(-1,3)
                if len(q):
                    c=np.median(q,0)
                    if np.abs(c-bg).max()>14 and c.min()<246: G[j,i]=1+((P[1:]-c)**2).sum(1).argmin()
                    elif c.min()>244 or (c.max()-c.min()>12): G[j,i]=1+((P[1:]-c)**2).sum(1).argmin() if 3<i<60 and 3<j<60 else 0
        V.append(G)
    return V,P
def knip(G):
    y,x=np.where(G);return G[y.min():y.max()+1,x.min():x.max()+1]
def beeld(G,P): return Image.fromarray(np.dstack([P[G],(G>0)*255]).astype('uint8'),'RGBA')
def tekst(G): print('    '+''.join('%x'%(i%16) for i in range(G.shape[1])));[print('%2d  '%j+''.join('.' if v==0 else '%x'%v for v in r)) for j,r in enumerate(G)]
if __name__=='__main__':
    W=Image.new('RGB',(1500,1300),(152,208,128));y=5
    for n in('pumakay','kunturay','yakuray'):
        V,P=lees(n);x=5
        for G in V:
            K=knip(G);print(n,K.shape[::-1],len(np.unique(K))-1);g=beeld(K,P);g=g.resize((g.width*8,g.height*8),0);W.paste(g,(x,y),g);x+=g.width+30
        y+=430
    W.save('/tmp/trio2.png')
    for n,k in(('pumakay',1),('kunturay',0),('kunturay',2)):
        V,P=lees(n);print(n,k,{i:tuple(map(int,c)) for i,c in enumerate(P)});tekst(knip(V[k])[:34 if n=='pumakay' else 26])
