"""Cholucha-icoon volgens de Zapacha-methode (onderdelen met eigen factoren, omtrek per vakje gemeten, oog 1-op-1).
python3 bouw.py naam fk fl fpy pal"""
import sys,numpy as np; from PIL import Image
R='/home/user/Pokemon-Fully-Ungrounded/'
fr=Image.open(R+'docs/concept/sprites/llamauler_lijn/fase3/af/cholucha.png'); A=np.array(fr)[:64]; FP=np.array(fr.getpalette()[:48]).reshape(16,3)
naam=sys.argv[1]; fk,fl,fpy=map(float,sys.argv[2:5]); PAL=int(sys.argv[5])
IP=np.array([[int(v) for v in l.split()[:3]] for l in open(R+f'graphics/pokemon/icon_palettes/pal{PAL}.pal').read().split('\n')[3:19]])
NEAR={0:0}|{k:int(((IP[1:]-FP[k])**2).sum(1).argmin()+1) for k in range(1,16)}
if PAL==3: NEAR.update({2:3,3:11,4:12,5:9})          # crème -> lichtgeel/kaki zoals Sandygast/Whimsicott (Game Freak)
LIJN={1}                                               # front-omlijning
def reduceer(y0,y1,x0,x1,fy,fx):
    """per doelvakje: binnen als >=50% gevuld; kleur = meest voorkomende niet-lijnkleur, lijn alleen als die >=50%"""
    H=int(round((y1-y0)*fy)); W=int(round((x1-x0)*fx)); out=np.zeros((H,W),np.uint8)
    for j in range(H):
        for i in range(W):
            ya,yb=y0+j/fy,y0+(j+1)/fy; xa,xb=x0+i/fx,x0+(i+1)/fx
            blk=A[int(ya):max(int(ya)+1,int(np.ceil(yb))),int(xa):max(int(xa)+1,int(np.ceil(xb)))].ravel()
            if (blk>0).mean()<0.5: continue
            nz=blk[blk>0]; lijn=np.isin(nz,list(LIJN))
            if lijn.mean()>=0.5: out[j,i]=15; continue
            v,c=np.unique(nz[~lijn],return_counts=True); out[j,i]=NEAR[int(v[c.argmax()])]
    return out
kop=reduceer(1,24,14,32,fk,fk)          # kop + oren + hoed + hals-top
lijf=reduceer(24,46,14,52,fl,fl)        # poncho/romp
poot=reduceer(46,64,14,52,fpy,fl)       # poten: korter (meetstudie: poten verkleind), zelfde breedtefactor
# samenstellen: lijf onder de kop; kop rond de nek (front x 20) op de lijfbovenkant
NX=20
lx=lambda x:(x-14)*fl
canvas=np.zeros((60,60),np.uint8); oy=2; ox=10
kh,kw=kop.shape; lh,lw=lijf.shape; ph,pw=poot.shape
kx=int(round(ox+lx(NX)-(NX-14)*fk))
def plak(c,y,x):
    for j in range(c.shape[0]):
        for i in range(c.shape[1]):
            if c[j,i] and canvas[y+j,x+i]==0: canvas[y+j,x+i]=c[j,i]
plak(kop,oy,kx); plak(lijf,oy+kh-1,ox); plak(poot,oy+kh-1+lh,ox)
# oog 1-op-1 (uitzondering): front rijen 15-16, x 23-25 ("111"/"122": donker + witte glans)
ey=oy+int(round((15-1)*fk)); ex=kx+int(round((23-14)*fk))
for dy in range(2):
    for dx in range(3):
        v=int(A[15+dy,23+dx]); canvas[ey+dy,ex+dx]={1:15,2:3}.get(v,NEAR[v])
c=canvas; ys,xs=np.nonzero(c); c=c[ys.min():ys.max()+1,xs.min():xs.max()+1]
# omlijning dicht (lichte randpixels), los weg
m=c>0; p=np.pad(m,1); edge=m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
for y,x in zip(*np.nonzero(edge)):
    if IP[c[y,x]].mean()>=110: c[y,x]=15
h,w=c.shape; f1=np.zeros((32,32),np.uint8); f1[29-h+1:30,15-w//2:15-w//2+w]=c
yy,_=np.nonzero(f1); top,bot=yy.min(),yy.max(); f2=np.zeros_like(f1); f2[top+1:bot]=f1[top:bot-1]; f2[bot]=f1[bot]
out=np.zeros((64,32),np.uint8); out[:32]=f1; out[32:]=f2
im=Image.fromarray(out,'P'); im.putpalette(IP.flatten().tolist()+[0]*(768-48)); im.save(naam+'.png',transparency=0)
G=(110,190,160,255); v=Image.new('RGBA',(256+20+2*270,272),G)
rgb=np.zeros((64,64,4),np.uint8); rgb[...,:3]=FP[A]; rgb[...,3]=(A>0)*255
v.alpha_composite(Image.fromarray(rgb).resize((256,256),0),(0,8))
for i in range(2): v.alpha_composite(im.convert('RGBA').crop((0,32*i,32,32*i+32)).resize((256,256),0),(276+i*270,8))
v.save(naam+'_8x.png'); print('maat',w,'x',h)
