#!/usr/bin/env python3
"""Verkleint de vijf beelden van ronde 7 tot de maat van de kaart: elk nieuw pixel krijgt de tint die het grootste deel van zijn vakje vult; omlijning en ogen tellen zwaarder, anders vallen ze weg. Niets wordt hertekend."""
import sys; sys.dont_write_bytecode=True
import numpy as np
from PIL import Image
import raster
def lees(n,pitch=None): g,_=raster.lees(f'r7_bron/{n}.jpg',pitch=pitch); return g.crop(g.getbbox())
def klein(g,w,donker=1.35,accent=()):
    a=np.array(g); H,W=a.shape[:2]; h=round(H*w/W); K=[tuple(c) for c in np.unique(a[a[...,3]>0][:,:3],axis=0)]; beste=None
    lum=lambda c:c[0]*.3+c[1]*.59+c[2]*.11
    M=np.stack([(a[...,3]==0)*1.]+[((a[...,:3]==c).all(-1)&(a[...,3]>0))*(donker if lum(c)<60 else 1.)*dict(accent).get(c,1.) for c in K])
    def weeg(n,N,o):
        R=np.zeros((n,N))
        for i in range(n):
            p,q=i*N/n+o,(i+1)*N/n+o
            for j in range(max(0,int(p)),min(N,int(np.ceil(q)))): R[i,j]=max(0,min(q,j+1)-max(p,j))
        return R
    for ox in (-.3,0,.3):                                                    # het rooster een fractie schuiven en de stand kiezen die het dichtst bij het origineel blijft
        for oy in (-.3,0,.3):
            S=np.einsum('yj,cjk,xk->cyx',weeg(h,H,oy),M,weeg(w,W,ox)); k=S.argmax(0); score=(S.max(0)/np.maximum(S.sum(0),1e-6)).mean()
            if beste is None or score>beste[0]: beste=(score,k)
    k=beste[1]; u=np.zeros((h,w,4),'uint8')
    for i,c in enumerate(K): u[k==i+1]=c+(255,)
    im=Image.fromarray(u); return im.crop(im.getbbox())
def gaten(g,minst=5):
    """wit dat tussen de poten of onder de staart is achtergebleven, hoort doorzichtig te zijn"""
    a=np.array(g); wit=(a[...,:3].min(-1)>=250)&(a[...,3]>0); H,W=wit.shape; gezien=np.zeros_like(wit)
    for y,x in zip(*np.nonzero(wit)):
        if gezien[y,x]: continue
        st,L=[(y,x)],[]; gezien[y,x]=1
        while st:
            v,w=st.pop(); L.append((v,w))
            for b,c in((v+1,w),(v-1,w),(v,w+1),(v,w-1)):
                if 0<=b<H and 0<=c<W and wit[b,c] and not gezien[b,c]: gezien[b,c]=1; st.append((b,c))
        if len(L)>=minst: print('  gat van',len(L)); [a.__setitem__((v,w),0) for v,w in L]
    return Image.fromarray(a)
# de Flamigo met de vleugels omlaag krijgt de tinten van die met de vleugels omhoog
KLEUR={(83,19,41):(45,31,41),(232,86,125):(246,125,153),(214,61,105):(208,87,122),(161,37,74):(172,42,90),(246,208,216):(249,227,234),(43,37,41):(45,31,41),(242,134,163):(250,173,189),(254,241,243):(249,227,234),(75,63,70):(76,64,67),(218,164,178):(170,138,151),(254,219,53):(228,190,65)}
def _verf(g):
    a=np.array(g); b=a.copy()
    for o,n in KLEUR.items(): b[(a[...,:3]==o).all(-1)&(a[...,3]>0),:3]=n
    return Image.fromarray(b)
def bewaar(im,n): im.save(f'r7/{n}_c.png'); print(n,im.size); return im
if __name__=='__main__':
    # Smeargle: het gat van 5 is de glans op zijn kop, dat blijft
    bewaar(klein(lees('batango_hangt_r3'),14,accent={(213,159,61):1.9,(244,201,89):1.9}),'batango_hangt_r3'); bewaar(klein(gaten(lees('slakoth_hangt_r2',24.53)),28),'slakoth_hangt_r2'); bewaar(klein(gaten(lees('smeargle_schildert_r2'),10),22,accent={(65,181,59):.8,(51,165,49):.8,(36,125,31):.8}),'smeargle_schildert_r2')
    oog={(228,190,65):2.2}; a=bewaar(klein(gaten(lees('flamigo_hoog_r2'),2),40,accent=oog),'flamigo_hoog_r2'); b=bewaar(klein(_verf(lees('flamigo_laag_r2')),40,accent={**oog,(249,227,234):1.8}),'flamigo_laag_r2')
    # vliegen: de kop en de poten van beide beelden op dezelfde hoogte, het lijf veert mee
    F=[]
    for im,y in ((a,2),(b,11),): f=Image.new('RGBA',(48,36)); f.paste(im,(3,y),im); F.append(f)
    s=Image.new('RGBA',(96,36)); s.paste(F[0],(0,0)); s.paste(F[1],(48,0)); s.save('r7/flamigo_vliegt_c.png')
    G=[]
    for f in F: q=Image.new('RGB',(48,36),(120,190,230)); q.paste(f,(0,0),f); G.append(q.resize((288,216),0))
    G[0].save('r7/flamigo_vliegt_c.gif',save_all=True,append_images=G[1:],duration=180,loop=0)
