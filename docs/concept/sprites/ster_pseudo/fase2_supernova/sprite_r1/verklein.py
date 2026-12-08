# Stap 3: model -> spritemaat door per spritepixel de modelpixels in zijn cel te tellen (geen tekenen, geen middelen van kleur).
# Schaal S modelpx per spritepixel (figuur 855 modelpx breed -> 54 px). Regels per cel:
#  - silhouet: het licht vervaagde modelmasker (sigma SIG modelpx), gemiddeld over de cel of ('punt') gemeten in het
#    celmidden, >= 0.5 -> figuur. De vervaging haalt de Gemini-trapjes uit de omtrek; meten in het celmidden van een gladde
#    vorm geeft een vloeiende digitale curve die de modelvorm volgt.
#  - losse stukken (scherven): elk stuk van het model dat in de sprite < 2 px zou krijgen, krijgt zijn 2 best gedekte cellen.
#  - groep: gewogen meerderheid van de modelpixels in de cel (dunne gloeiende barsten en lijnen tellen zwaarder, anders
#    verdwijnen ze: W per groep). Ook voor een pixel die alleen door de vervaging figuur werd: dichtstbijzijnde groep.
#  - toon: gemiddelde modelhelderheid van de pixels van de winnende groep in de cel (meting voor kleur.py).
# Gebruik: python3 verklein.py dx dy  (fase-verschuiving in modelpx) -> kaal_<dx>_<dy>_{grp,lum,stuk}.npy + _prev.png
import numpy as np, sys; from PIL import Image; from scipy import ndimage
G=np.load('mgrp.npy'); L=np.load('mlab.npy'); PAL=np.load('natief_pal.npy'); LUMP=PAL@np.array([.299,.587,.114])
lum=np.where(L>=0,LUMP[np.maximum(L,0)],255.)
dx,dy=float(sys.argv[1]),float(sys.argv[2]); T='%g_%g'%(dx,dy)+('_'+'_'.join(sys.argv[3:]) if len(sys.argv)>3 else '')
SIG=float(sys.argv[3]) if len(sys.argv)>3 else 4.0
PUNT=len(sys.argv)>4 and sys.argv[4]=='punt'   # silhouet = vervaagd masker in het celmidden (vloeiende digitale curve)
W_={'Z':1.3,'P':1.0,'R':1.4,'O':1.8,'Y':1.8}
M=G!='.'
ys,xs=np.where(M); X0,X1,Y0,Y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
S=(X1-X0)/54.0
blur=ndimage.gaussian_filter(M.astype(float),SIG)
stuk,ns=ndimage.label(M,structure=np.ones((3,3)))
nw=54; nh=int(np.ceil((Y1-Y0)/S))
ox=X0+dx; oy=Y1-nh*S+dy
grp=np.full((nh,nw),'.',dtype='<U1'); lk=np.zeros((nh,nw)); st=np.zeros((nh,nw),int); cov=np.zeros((nh,nw))
covst=np.zeros((ns+1,nh,nw))
def cel(j,i):
    a0,a1=int(round(oy+j*S)),int(round(oy+(j+1)*S)); b0,b1=int(round(ox+i*S)),int(round(ox+(i+1)*S))
    return slice(max(a0,0),max(min(a1,1024),0)),slice(max(b0,0),max(min(b1,1024),0))
for j in range(nh):
    for i in range(nw):
        sy,sx=cel(j,i); g=G[sy,sx]; 
        if g.size==0: continue
        cy,cx=oy+(j+.5)*S,ox+(i+.5)*S
        cov[j,i]=blur[int(cy),int(cx)] if PUNT else blur[sy,sx].mean()
        s=stuk[sy,sx]; 
        for v,c in zip(*np.unique(s[s>0],return_counts=True)): covst[v,j,i]=c/g.size
fig=cov>=0.5
# losse stukken minstens 2 px
for v in range(1,ns+1):
    c=covst[v]; 
    if c.max()==0: continue
    mine=fig&(c>=np.max(covst,axis=0)-1e-9)&(c>0)
    if mine.sum()<2:
        for k in np.argsort(-c.ravel())[:2]: fig.ravel()[k]=True
for j in range(nh):
    for i in range(nw):
        if not fig[j,i]: continue
        sy,sx=cel(j,i); g=G[sy,sx]; l=lum[sy,sx]
        cnt={k:(g==k).sum()*W_[k] for k in 'ZPROY' if (g==k).sum()>0}
        if not cnt:   # alleen door vervaging figuur: dichtstbijzijnde groep in een ruimere cel
            yy,xx=np.mgrid[sy,sx]; cy,cx=yy.mean(),xx.mean(); R=int(S)
            g=G[int(cy)-R:int(cy)+R,int(cx)-R:int(cx)+R]; l=lum[int(cy)-R:int(cy)+R,int(cx)-R:int(cx)+R]
            cnt={k:(g==k).sum()*W_[k] for k in 'ZPROY' if (g==k).sum()>0}
        b=max(cnt,key=cnt.get); grp[j,i]=b; lk[j,i]=l[g==b].mean()
        st[j,i]=np.argmax(covst[:,j,i]) if covst[:,j,i].max()>0 else 0
# stuk voor pixels zonder eigen dekking: dichtstbijzijnde
if (fig&(st==0)).any():
    idx=ndimage.distance_transform_edt(st==0,return_distances=False,return_indices=True)
    st=np.where(fig&(st==0),st[idx[0],idx[1]],st)
out=lambda a,f: (lambda o:(o.__setitem__((slice(62-nh+1,63),slice(5,59)),a),o)[1])(np.full((64,64),f,dtype=a.dtype))
np.save('kaal_%s_grp.npy'%T,out(grp,'.')); np.save('kaal_%s_lum.npy'%T,out(lk,0.)); np.save('kaal_%s_stuk.npy'%T,out(st,0))
# voorbeeld: elke pixel = gemiddelde modelkleur van de winnende groep (alleen om te kijken)
a=np.asarray(Image.open('../model/model.png').convert('RGB')).astype(float)
img=np.full((nh,nw,3),236,'uint8')
for j in range(nh):
    for i in range(nw):
        if grp[j,i]=='.': continue
        sy,sx=cel(j,i); g=G[sy,sx]; m=g==grp[j,i]
        img[j,i]=a[sy,sx][m].mean(0) if m.any() else (255,0,255)
Image.fromarray(img).resize((nw*8,nh*8),Image.NEAREST).save('kaal_%s_prev.png'%T)
print(T,'S',round(S,2),'maat',nw,'x',nh,'px',fig.sum(),'stukken',len(set(st[fig])))
