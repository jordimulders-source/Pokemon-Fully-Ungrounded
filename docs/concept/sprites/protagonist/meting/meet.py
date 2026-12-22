import numpy as np
from PIL import Image
D='docs/concept/sprites/protagonist/'; T='graphics/trainers/'
def ref(p):
    im=Image.open(p); rgba=im.convert('RGBA'); a=np.array(im)
    r=np.array(rgba); r[a==0]=(255,255,255,0); return Image.fromarray(r)
refs={}
for n in('brendan','may'):
    refs[n+' front']=ref(f'{T}front_pics/{n}.png'); refs[n+' rug']=ref(f'{T}back_pics/{n}.png').crop((0,0,64,64))
def info(n,r):
    a=np.array(r); m=a[...,3]>0; y,x=np.where(m)
    print(n,'b×h',x.max()-x.min()+1,y.max()-y.min()+1,'kleuren',len(np.unique(a[m][:,:3],axis=0)))
for n,r in refs.items(): info(n,r)
small={}
for n in('v1_front','v1_rug','m2_front','m2_rug'):
    im=Image.open(D+f'r1/{n}.png').convert('RGB'); a=np.array(im).astype(int)
    # raster: kleursprongen per kolom/rij, sterkste periode via Fourier-achtige score
    res=[]
    for ax in(1,0):
        d=np.abs(np.diff(a,axis=ax)).sum(2).sum(1-ax).astype(float); d-=d.mean(); t=np.arange(len(d))
        ps=np.arange(5,20,.02); s=[abs((d*np.exp(2j*np.pi*t/p)).sum())/(np.abs(d).sum()) for p in ps]
        k=int(np.argmax(s)); res.append((round(ps[k],2),round(s[k],2)))
    m=(a.min(2)<235); y,x=np.where(m); w,h=x.max()-x.min()+1,y.max()-y.min()+1
    p=res[0][0]
    print(n,im.size,'pixelmaat x/y',res,'figuur in eigen pixels',round(w/p),round(h/p),'ruwe kleuren',len(np.unique(a[m],axis=0)))
    # vergelijk celkleur met spreiding binnen de cel (8px)
    N=128; c=a[:1024,:1024].reshape(N,8,N,8,3).transpose(0,2,1,3,4)[:,:,2:6,2:6].reshape(N,N,16,3)
    print('   cellen met spreiding >24:',round(100*((c.max(2)-c.min(2)).max(2)>24)[m[4::8,4::8]].mean(),1),'%')
    g=np.median(c,axis=2).astype(np.uint8); gm=g.min(2)<235
    # halveren: meerderheid op 15 kleuren
    q=Image.fromarray(g[gm].reshape(1,-1,3)).quantize(15,Image.MEDIANCUT,dither=0); pal=np.array(q.getpalette()[:45]).reshape(-1,3)
    ix=((g[:,:,None].astype(int)-pal)**2).sum(3).argmin(2); ix[~gm]=99
    out=np.zeros((64,64,4),np.uint8); out[...,:3]=255
    lum=pal.sum(1)
    for yy in range(64):
        for xx in range(64):
            b=ix[yy*2:yy*2+2,xx*2:xx*2+2].ravel(); f=b[b<99]
            if len(f)<2: continue
            v,cn=np.unique(f,return_counts=True); v=v[cn==cn.max()]; v=v[lum[v].argmin()]
            out[yy,xx]=(*pal[v],255)
    small[n]=Image.fromarray(out); info('   op 64×64:',small[n])
def sheet(items,s,fn,cols=None):
    W=len(items)*(64*s+s*4)+s*4; im=Image.new('RGB',(W,64*s+s*8),'white')
    for i,r in enumerate(items):
        r=r.resize((64*s,64*s),0); im.paste(r,(s*4+i*(64*s+s*4),s*4),r)
    im.save(fn)
sheet([small['v1_front'],small['v1_rug'],small['m2_front'],small['m2_rug'],*refs.values()],5,D+'meting/r1_op_64.png')
sheet([refs['brendan front'],refs['may front']],12,D+'meting/bijlage_front.png')
sheet([refs['brendan rug'],refs['may rug']],12,D+'meting/bijlage_rug.png')
