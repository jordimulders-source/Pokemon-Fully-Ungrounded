# Gemini frame 2 (in/<soort>.jpg) -> 64x64 in het palet van de front in de ROM. Uit: out/<soort>_anim_front.png, vel.png
import os,sys,numpy as np
from PIL import Image,ImageDraw
import scipy.ndimage as nd
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(H+'/../../../../../../..'); os.makedirs(H+'/out',exist_ok=True)
N=sys.argv[1:] or [f[:-4] for f in sorted(os.listdir(H+'/in'))]
A=(0,63,0,63)   # wit lijf: niets doorzichtig maken binnenin
HOUD=dict(lanymph=[A],bootoo=[A],hummlet=[A],picaraio=[(9,13,25,29)])
REP={}
vel=Image.new('RGB',(4*400+20,len(N)*410+20),(120,170,120)); D=ImageDraw.Draw(vel)
def rgb(x,pal,bg=(255,255,255)):
    p=np.array(pal[:48]).reshape(-1,3).copy(); p[0]=bg; return Image.fromarray(p[x].astype('uint8')).resize((384,384),0)
for k,n in enumerate(N):
    im=Image.open(f'{R}/graphics/pokemon/{n}/anim_front.png'); a=np.array(im); pal=im.getpalette(); pal=(pal+[0]*48)[:48]
    f1,old=a[:64],a[64:]; used=[i for i in np.unique(f1) if i]; P=np.array(pal).reshape(16,3)[used].astype(int)
    g0=np.asarray(Image.open(f'{H}/in/{n}.jpg').convert('RGB')).astype(int); p=g0.shape[0]/64; r=int(p/4); g=np.zeros((64,64,3),int)
    for j in range(64):
        for i in range(64):
            y,x=int((j+.5)*p),int((i+.5)*p); g[j,i]=np.median(g0[y-r:y+r+1,x-r:x+r+1].reshape(-1,3),0)
    wit=g.min(2)>=247; lab,c=nd.label(wit); rand=set(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]])-{0}
    d=((g[:,:,None]-P)**2).sum(-1); f2=np.array(used)[d.argmin(-1)].astype('uint8'); f2[np.isin(lab,list(rand))]=0
    gat=[(int((lab==l).sum()),)+tuple(int(v[0]) for v in np.where(lab==l)) for l in range(1,c+1) if l not in rand]
    m=f2>0; b=nd.convolve(m.astype(int),np.ones((3,3)),mode='constant')-1; f2[m&(b==0)]=0
    best=min(((np.roll(f1,(dy,dx),(0,1))!=f2).sum(),dy,dx) for dy in range(-8,9) for dx in range(-8,9))
    kl=np.sqrt(d.min(-1))[f2>0]
    print(n,'anders na verschuiven %d%%'%(100*best[0]/(f1>0).sum()),best[1:],'| oud',int(100*min((np.roll(f1,(dy,dx),(0,1))!=old).sum() for dy in range(-8,9) for dx in range(-8,9))/(f1>0).sum()),'| opp',(f1>0).sum(),(f2>0).sum(),'| kleurafstand gem %.0f >45: %d'%(kl.mean(),(kl>45).sum()),'| ingesloten wit (n,y,x)',gat)
    # dichte gaten (tussen poten, in de staartkrul) zijn ook achtergrond; HOUD = echt wit (oog, voorhoofd, snuit)
    l2,c2=nd.label(g.min(2)>=240)
    for l in range(1,c2+1):
        z=l2==l; ys,xs=np.where(z)
        if not any(y0<=ys.min() and ys.max()<=y1 and x0<=xs.min() and xs.max()<=x1 for y0,y1,x0,x1 in HOUD.get(n,[])): f2[z]=0
    var={'':f2}
    if n in REP: var=REP[n](f1,f2,g,pal)
    for v,x in var.items():
        o=Image.fromarray(np.vstack([f1,x]),'P'); o.putpalette(pal); o.save(f'{H}/out/{n}{v}_anim_front.png',transparency=0)
    f2=list(var.values())[-1]
    o=Image.fromarray(np.vstack([f1,f2]),'P')
    for q,(im2,t) in enumerate([(rgb(f1,pal),'frame 1'),(rgb(old,pal),'frame 2 nu'),(Image.fromarray(g.astype('uint8')).resize((384,384),0),'Gemini'),(rgb(f2,pal,(200,225,200)),'omgezet')]):
        vel.paste(im2,(20+q*400,20+k*410)); D.text((22+q*400,6+k*410),n+' '+t,fill=(0,0,0))
vel.save(H+'/vel.png')
