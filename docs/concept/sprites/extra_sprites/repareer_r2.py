"""Ronde 2, kleine reparaties op de overgenomen beelden (Jordi, 31 dec: Pumakay "achterzijde heeft hallucinatie", Kunturay "Gemini verknalt altijd de kop"). Schrijft <soort>/overworld/r2/overworld.png (3 vakken, geen loopframes)."""
import os,numpy as np
from PIL import Image
from overnemen_trio import lees,knip,pal,B,tekst
def zet(G,x,y,rijen):
    for j,r in enumerate(rijen):
        for i,c in enumerate(r):
            if c!='_': G[y+j,x+i]=0 if c=='.' else int(c,16)
def pumakay():
    V,P=lees('pumakay');V=[knip(v) for v in V];a=V[1]
    for y,x0,x1 in((7,19,22),(8,18,22),(9,18,22),(10,20,22),(11,20,21)): a[y,x0:x1]=0          # groen stukje rechts
    a[7,18]=a[8,18]=a[9,18]=5
    for y in range(7,28):                                                                   # linkerhelft = rechterhelft gespiegeld: derde rank weg
        for x in range(7 if y<16 else 0,14): a[y,x]=a[y,28-x]
    V[0][4,19:22]=0
    V[2][V[2]==4]=np.where((np.arange(V[2].shape[0])[:,None]<14)&(np.arange(V[2].shape[1])<9),14,4)[V[2]==4]   # oogwit, geen groen
    V[2][11,6]=14
    return V,P
def kunturay():
    V,P=lees('kunturay');V=[knip(v) for v in V]
    zet(V[0],21,2,['....8.8....','...888988..','..8a998998.','..8a989998.','.8a99989998','.8999999998','.8889998881','.8171991718','.899eee9981','..88e7e881.','...1e7e1...','..81161188.'])
    V[0][14,25:28]=(1,1,1)
    for y in(25,26): V[0][y,30]=V[0][y,30] or 7
    zet(V[2],0,8,['......88.88....','.....8a98998...','....8a9999998..','....8a99998991.','...8aa999989981','..eee9119999981','.e77ee971998981','.e7eeee99999981','.eee61188999881','.1e1..118899991','..1....111_____'])
    h=V[1];y0=[y for y in range(12) if (h[y,20:32]==8).sum()>2][0];xs=np.where(h[y0,18:34]==8)[0]+18;m=(xs[0]+xs[-1])//2
    h[y0-1,[m-2,m-1,m+1,m+2]]=8
    for dy,dx in((3,-1),(3,1),(4,0),(6,-2),(6,2),(7,-1),(7,1)): h[y0+dy,m+dx]=8               # rimpels zoals op de front
    for G in V:                                                                             # losse gaatjes van 1 pixel dicht
        for y in range(1,G.shape[0]-1):
            for x in range(1,G.shape[1]-1):
                n=[G[y-1,x],G[y+1,x],G[y,x-1],G[y,x+1]]
                if not G[y,x] and all(n): G[y,x]=7 if 7 in n else n[0]
    return V,P
def naarpalet(n):
    P=pal(n);i=Image.open(B+n+'/overworld/r2/%s_ow_stil.png'%n).convert('RGBA');a=np.asarray(i).astype(int)
    G=np.where(a[...,3]>0,1+((P[1:]-a[...,None,:3])**2).sum(-1).argmin(-1),0);return [knip(G[:,k*64:k*64+64]) for k in range(3)],P
def picapau():
    V,P=naarpalet('picapau');zet(V[2],0,8,['..bba311','.1aab314','.1bb4335','..11_335']);V[2]=knip(V[2]);return V,P
def scrapstack(): return naarpalet('scrapstack')
def yakuray():
    V,P=lees('yakuray');return [knip(v) for v in V],P
DOE={f.__name__:f for f in(picapau,scrapstack,pumakay,kunturay,yakuray)}
def bewaar(n,V,P):
    s=32 if max(max(v.shape) for v in V)<=32 else 64;W=Image.new('P',(3*s,s),0);W.putpalette([int(v) for c in P for v in c])
    for k,v in enumerate(V): W.paste(Image.fromarray(v.astype('uint8')),(k*s+(s-v.shape[1])//2,s-(2 if s==32 else 3)-v.shape[0]))
    os.makedirs(B+n+'/overworld/r2',exist_ok=True);W.save(B+n+'/overworld/r2/overworld.png')
if __name__=='__main__':
    for n,f in DOE.items(): V,P=f();bewaar(n,V,P);print(n,[v.shape[::-1] for v in V])
