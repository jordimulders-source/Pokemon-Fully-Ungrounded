"""Rugmodel van Gemini met vakken -> 4 frames van 64x64 (gamevolgorde: laag, hoog, los, stil) in het palet van het front.
Leest pixels alleen uit, geen rijen/kolommen weg. Vakken van 80x80 worden gemeld en alleen getoond.
gebruik (map protagonist): python3 rug/rug64.py m1 r3_1 r3_2 ..."""
import sys,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
G='/home/user/Pokemon-Fully-Ungrounded/graphics/trainers/back_pics/'
BG=(200,216,200)
def raster(a):
    'kiest het raster (134 = vakken van 64, 168 = vakken van 80) op de scherpste celgrenzen, met vrije beginplaats'
    e=(np.abs(np.diff(a,axis=1)).sum(2).sum(0)); s={}
    for N in (134,168):
        c=a.shape[0]/N; w=round(.03*len(e)),round(.47*len(e)); s[N]=max(np.mean([e[int(round(o+k*c))] for k in range(int((w[1]-w[0])/c)-1)])/e[w[0]:w[1]].mean() for o in np.arange(w[0],w[0]+c,.5))
    return max(s,key=s.get),s
def lees(n,v):
    if (n,v) in (('v4','r1'),('v1','r2')):   # raster van 128 (16 px), vakken van 61: onderaan en gecentreerd in 64x64, zonder krimpen
        a=np.array(Image.open(f'rug/{n}_rug_{v}.jpg').convert('RGB')).astype(float).reshape(128,16,128,16,3)[:,4:12,:,4:12]
        o=np.median(a.transpose(0,2,1,3,4).reshape(128,128,64,3),2); F=[]
        for y,x in ((2,2),(2,65),(65,2),(65,65)):
            f=np.full((64,64,3),255.); f[3:,1:62]=o[y:y+61,x:x+61]; F.append(f)
        print(v,'raster 128, vak 61 -> 64'); return 64,F
    a=np.array(Image.open(f'rug/{n}_rug_{v}.jpg').convert('RGB')).astype(float); N,s=raster(a); c=a.shape[0]/N; B=N//2-3
    o=np.zeros((N,N,3))
    for y in range(N):
        for x in range(N):
            m=.27*c; o[y,x]=np.median(a[round(y*c+m):round((y+1)*c-m),round(x*c+m):round((x+1)*c-m)].reshape(-1,3),0)
    q=[(2,2),(2,B+4),(B+4,2),(B+4,B+4)]; print(v,a.shape[:2],'vak',B,{k:round(float(z),2) for k,z in s.items()})
    return B,[o[y:y+B,x:x+B] for y,x in q]
def palet(n):
    i=Image.open(f'af/{n}_front.png'); return np.array(i.getpalette()[:48]).reshape(-1,3),sorted(set(np.array(i).ravel())-{0})
def index(f,P,U,extra=None):
    r=np.array(U)[((f[:,:,None]-P[U][None,None])**2).sum(-1).argmin(-1)]
    if extra: r=extra(f,r,P,U)
    w=f.min(2)>232; l,_=nd.label(w); rand=(set(l[0])|set(l[:-3,0])|set(l[:-3,-1]))-{0}; r[np.isin(l,list(rand))]=0
    l,k=nd.label(r>0,np.ones((3,3)))
    for i in range(1,k+1):
        if (l==i).sum()<12: r[l==i]=0
    return r
def m1(f,r,P,U):
    c=lambda *t:[i for i in U if tuple(P[i])==t][0]
    v=f[:,:,0]-f[:,:,2]; b=[c(106,49,49),c(230,156,123),c(255,205,180)]
    m=(np.isin(r,[c(213,82,57)])&(v<115))|(np.isin(r,[c(197,148,57)])&(f[:,:,1]-f[:,:,2]<45))   # tussentinten van de huid
    d=np.stack([((f-P[x])**2).sum(-1) for x in b]); r=np.where(m,np.array(b)[d.argmin(0)],r)
    h=np.isin(r,b[1:])&(f[:,:,1]-f[:,:,2]>55); r=np.where(h,np.where(f[:,:,1]>195,c(255,213,98),c(197,148,57)),r)   # haar wordt geen huid
    r=np.where((r==c(82,82,98))&(v>12),b[0],r)   # bruine lijn in het gezicht blijft bruin
    g=(v<22)&(f.max(2)-f.min(2)<45)&(f.min(2)>140); r=np.where(g,np.where(f.mean(2)>228,c(255,255,255),c(197,205,222)),r)   # grijs en wit worden nooit huid
    nh=[i for i in U if i not in (b[1],b[2],c(255,213,98))]; k=np.isin(r,b[1:])&(v<22); r=np.where(k,np.array(nh)[((f[:,:,None]-P[nh][None,None])**2).sum(-1).argmin(-1)],r)
    r[(f[:,:,2]-f[:,:,0]>60)&(f[:,:,2]-f[:,:,1]>30)&(f[:,:,2]>120)]=c(32,82,106)   # blauwe iris als op het front
    return r
def m3(f,r,P,U):
    r[(r==2)&(f[:,:,0]-f[:,:,2]>12)]=4   # donkerbruine lijn blijft bruin, niet haargrijs
    q=(r==15)&(np.arange(64)[:,None]<34); q[:,1:-1]&=np.isin(r[:,:-2],[9,10])&(f[:,2:].sum(2)<190); q[:,[0,-1]]=0; y,x=np.where(q); oy,ox=y[0],x[0]; g=r[oy-3:oy+9,ox-9:ox+5]; g[g==9]=10   # gezicht krijgt geen jaskleur
    h=np.ones_like(r,bool); h[:,ox-18:ox+5]=0; r[h&(r==2)]=4   # buiten het hoofd geen haargrijs
    r[y,x+1]=np.where(f[y,x+1].sum(1)<40,1,2)   # pupil naast het oogwit
    return r
EXTRA={'m1':m1,'m3':m3}
def rgb(a,P): q=P[a].astype('uint8'); q[a==0]=BG; return q
GAT={('m3','r1',1):[(46,52),(25,56)],('m3','r1',3):'arm',('m3','r1',4):[(28,55),(48,55)],
 ('m1','r3_1',1):[(32,71),(58,66)],('m1','r3_1',2):[(22,44)],('m1','r3_1',4):[(59,69)],
 ('m1','r3_2',1):[(25,56),(46,52)],('m1','r3_2',4):[(47,54),(27,56)],('m1','r3_3',1):[(22,59),(41,58)],
 ('m1','r3_4',1):[(29,73),(52,74)],('m1','r3_5',1):[(22,57),(41,57)]}   # opening tussen arm en romp: {(naam,versie,vak): [(x,y),...]}
if __name__=='__main__':
    n=sys.argv[1]; P,U=palet(n); rijen=[]
    for t in ('brendan','may'):
        i=Image.open(G+t+'.png'); a=np.array(i); rijen.append((t,rgb(a,np.array(i.getpalette()).reshape(-1,3)).reshape(4,64,64,3)))
    for v in sys.argv[2:]:
        B,F=lees(n,v); I=[index(f,P,U,EXTRA.get(n)) for f in F]
        for k,f in enumerate(I):
            wit=F[k].min(2)>232; l,m=nd.label(wit&(f>0))
            print('   vak',k+1,'witte vlakken',[(int(np.where(l==q)[1][0]),int(np.where(l==q)[0][0]),int((l==q).sum())) for q in range(1,m+1) if (l==q).sum()>5])
            if GAT.get((n,v,k+1))=='arm':   # gaatje in de elleboog van M3
                g=wit.copy(); g[:55]=0; g[:,16:]=0; f[g]=0; continue
            for x,y in GAT.get((n,v,k+1),[]):
                if l[y,x]: f[l==l[y,x]]=0
                else: print('GAT klopt niet',v,k+1,x,y)
        if B==64:
            im=Image.fromarray(np.vstack(I).astype('uint8'),'P'); im.putpalette(P.astype('uint8').ravel().tolist()); im.save(f'rug/{n}_rug_64_{v}.png')
        for k,f in enumerate(I):
            y,x=np.where(f>0); print('   vak',k+1,'breed',x.max()-x.min()+1,'hoog',y.max()-y.min()+1,'top',y.min(),'kleuren',len(set(f.ravel()))-1)
        rijen.append((f'{v} ({B}x{B})',[rgb(f,P) for f in I]))
    S=320; W=Image.new('RGB',(100+4*(S+4),len(rijen)*(S+6)),(230,230,230)); d=ImageDraw.Draw(W)
    for i,(t,F) in enumerate(rijen):
        d.text((4,i*(S+6)+150),t,fill=(0,0,0))
        for j,f in enumerate(F): W.paste(Image.fromarray(np.asarray(f)).resize((S,S),0),(100+j*(S+4),i*(S+6)))
    fr=[];du=[]
    for f,t in ((3,60),(0,16),(1,6),(2,16),(0,6),(3,50)):   # sBackAnims_Hoenn
        z=np.full((192,len(rijen)*198,3),230,'uint8')
        for i,(_,F) in enumerate(rijen): z[:,i*198:i*198+192]=np.asarray(Image.fromarray(np.asarray(F[f])).resize((192,192),0))
        fr.append(Image.fromarray(z)); du.append(round(t/6)*100)
    fr[0].save(f'rug/worp_{n}_{sys.argv[-1].split('_')[0]}.gif',save_all=True,append_images=fr[1:],duration=du,loop=0)
    W.save(f'rug/vel_{n}_{sys.argv[-1].split('_')[0]}.png'); print(W.size)
