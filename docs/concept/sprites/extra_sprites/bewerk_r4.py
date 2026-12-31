#!/usr/bin/env python3
"""Van r4/ naar bruikbare stukken: witte gaten doorzichtig, gifs, trein, Kunturay met de kop van zijn eigen front, Blasphlamous in de kleuren van zijn front."""
import numpy as np
from PIL import Image
from overnemen_r4 import H,U,G,frames,front
from repareer_r2 import kunturay
def gaten(im,n=3,wit=246):
    a=np.array(im);w=(a[...,3]>0)&(a[...,:3].min(-1)>=wit);z=np.zeros(w.shape,bool)
    for j,i in zip(*np.where(w)):
        if z[j,i]: continue
        st=[(j,i)];C=[]
        while st:
            v,u=st.pop()
            if not(0<=v<w.shape[0] and 0<=u<w.shape[1]) or z[v,u] or not w[v,u]: continue
            z[v,u]=1;C.append((v,u));st+=[(v+1,u),(v-1,u),(v,u+1),(v,u-1)]
        if len(C)>=n:
            for c in C: a[c]=0
    return Image.fromarray(a)
def rij(F):
    W=Image.new('RGBA',(sum(f.width for f in F),max(f.height for f in F)));x=0
    for f in F: W.paste(f,(x,W.height-f.height));x+=f.width
    return W
def gif(F,p,ms,z=4,bg=(120,130,175)):
    O=[]
    for f in F: b=Image.new('RGB',f.size,bg);b.paste(f,(0,0),f);O.append(b.resize((f.width*z,f.height*z),0))
    O[0].save(p,save_all=True,append_images=O[1:],duration=ms,loop=0)
def pas(im,pal):
    a=np.array(im);P=np.array(pal);a[...,:3]=P[((a[...,None,:3].astype(int)-P)**2*[3,4,2]).sum(-1).argmin(-1)];a[a[...,3]==0]=0;return Image.fromarray(a.astype('uint8'))
def pal(n): return [tuple(map(int,r.split())) for r in open(G+n+'/normal.pal').read().split('\n')[4:19]]
if __name__=='__main__':
    D={n:[gaten(f) for f in frames(n)] for n in('hydreigon_finale','altaria_vliegt','swablu_vliegt','hexpress_trein','wagogogon_wagon','singulord_verte','blasphlamous_voor_r2')}
    R=[gaten(f) for f in frames('picapau_roffelt')];R=[f.crop((1,0,65,97)) if i==0 else f.crop((0,0,64,97)) for i,f in enumerate(R)];D['picapau_roffelt']=R
    for n,F in D.items(): rij(F).save(U+n+'.png')
    a,b,c=D['altaria_vliegt'];gif([a,b,c,b],U+'altaria.gif',170);a,b,c=D['swablu_vliegt'];gif([a,b,c,b],U+'swablu.gif',110);gif(D['picapau_roffelt']*4+[D['picapau_roffelt'][0]],U+'picapau.gif',[90]*8+[700],4,(152,200,128));gif(D['hydreigon_finale'],U+'hydreigon.gif',[1300,1300],3,(70,60,80))
    q=[pas(D['blasphlamous_voor_r2'][0],pal('blasphlamous'))];q[0].save(U+'blasphlamous_kleuren_front.png')
    # Kunturay: lijf van ronde 2 (past in 64), kop en hals pixel voor pixel van de front
    V,P=kunturay();v=V[0].copy();f=np.asarray(Image.open(G+'kunturay/anim_front.png'))[:64]
    M={3:(7,9),4:(6,10),5:(5,11),6:(4,13),7:(3,13),8:(4,14),9:(3,14),10:(4,14),11:(3,14),12:(3,14),13:(4,13),14:(10,13),15:(9,13),16:(9,13),17:(10,13)}
    v=np.pad(v,((3,0),(0,0)));v[:18,19:34][np.isin(v[:18,19:34],(1,8,9,10,14,7,6))&(np.arange(18)[:,None]<16)]=0
    for r,(x0,x1) in M.items():
        for x in range(x0,x1+1):
            y=r+14;c=f[y,x+12]
            if c in(1,7,8,9,10,14): v[r+0,x+14]=c
    for r in range(3,14):                                    # linkerrand donker: op de front zit daar de vleugel achter
        x=min(k for k in range(17,29) if v[r,k]) if any(v[r,17:29]) else 0
        if x and v[r,x] in(9,10): v[r,x]=8
    T=np.vstack([P if isinstance(P,np.ndarray) else np.array(P)]).reshape(-1,3)
    def rgb(g): o=np.zeros(g.shape+(4,),'uint8');o[...,:3]=T[g];o[g>0,3]=255;return Image.fromarray(o)
    B=[rgb(v),rgb(V[1]),rgb(V[2])];rij([Image.new('RGBA',(1,1))]+B).save(U+'kunturay_kopfront.png');print([b.size for b in B])
    for nm,Q,s,m in(('kunturay',B,64,3),('picapau',frames('picapau_ow_r3'),32,2)):
        E=Image.new('RGBA',(3*s,s));[E.paste(g,(k*s+(s-g.width)//2,s-m-g.height)) for k,g in enumerate(Q)];E.save(U+nm+'_ow_vakken.png')
    A=[rgb(k) for k in V];C=[f for f in frames('kunturay_ow_r3')];Z=7;W=Image.new('RGB',(3*75*Z,3*60*Z),(150,205,125))
    for y,L in enumerate((A,B,C)):
        for x,g in enumerate(L): g=g.resize((g.width*Z,g.height*Z),0);W.paste(g,(x*75*Z+(75*Z-g.width)//2,(y+1)*60*Z-10-g.height),g)
    W.save(H+'vel_kunturay.png')
