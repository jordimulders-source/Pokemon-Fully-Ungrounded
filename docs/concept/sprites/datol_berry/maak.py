# Datol Berry: Gemini r1 -> natief raster -> 48x48 (overnemen, niet hertekenen)
import numpy as np; from PIL import Image
a=np.asarray(Image.open('gemini_r1.png').convert('RGB')).astype(int); g=a.mean(2)
dx=np.abs(np.diff(g,axis=1)).sum(0); dy=np.abs(np.diff(g,axis=0)).sum(1)
def fit(e):
    best=(0,0,0)
    for p in np.arange(9.6,10.6,0.01):
        for ph in np.arange(0,p,0.1):
            idx=np.round(np.arange(ph,len(e),p)).astype(int); idx=idx[idx<len(e)]
            s=e[idx].mean()
            if s>best[0]: best=(s,p,ph)
    return best
_,px,phx=fit(dx); _,py,phy=fit(dy); print('pitch',px,py)
xs=np.arange(phx+0.5+px/2,1024,px); ys=np.arange(phy+0.5+py/2,1024,py)
nat=np.zeros((len(ys),len(xs),3),'uint8')
for j,y in enumerate(ys):
    for i,x in enumerate(xs):
        y0,y1=int(max(0,y-2)),int(min(1024,y+3)); x0,x1=int(max(0,x-2)),int(min(1024,x+3))
        nat[j,i]=np.median(a[y0:y1,x0:x1].reshape(-1,3),axis=0)
def fill(b):
    # buiten = wit dat met de rand verbonden is; de rest is figuur (gaten zoals de glans horen erbij)
    H,W=b.shape; out=np.zeros_like(b); st=[(0,0)]; seen=np.zeros_like(b)
    for y in range(H):
        for x in (0,W-1): st.append((y,x))
    for x in range(W):
        for y in (0,H-1): st.append((y,x))
    while st:
        y,x=st.pop()
        if y<0 or x<0 or y>=H or x>=W or seen[y,x] or b[y,x]: continue
        seen[y,x]=True; out[y,x]=True; st+= [(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    return ~out
m=fill(nat.min(2)<235); yy,xx=np.where(m)
crop=nat[yy.min():yy.max()+1, xx.min():xx.max()+1]; mk=m[yy.min():yy.max()+1, xx.min():xx.max()+1]
Image.fromarray(crop).save('natief.png'); print('natief',crop.shape)
# palet: 15 kleuren uit de vrucht
fr=crop[mk]; bright=fr[fr.sum(1)>480]; rest=fr[fr.sum(1)<=480]
def kq(px,n):
    im=Image.fromarray(px.reshape(1,-1,3).astype('uint8')).quantize(n,method=Image.MEDIANCUT)
    return np.array(im.getpalette()[:n*3]).reshape(n,3)
pal=np.vstack([kq(rest,11),kq(bright,4)]); print('helder',len(bright))
s=38/max(crop.shape[:2]); W,H=round(crop.shape[1]*s),round(crop.shape[0]*s)
small=np.asarray(Image.fromarray(crop).resize((W,H),Image.BOX)).astype(int)
msk=np.asarray(Image.fromarray((mk*255).astype('uint8')).resize((W,H),Image.BOX))>110
# kleur per pixel: dichtstbijzijnde paletkleur; randpixels van het masker -> donkerste lijnkleur
# donkere binnenlijnen (rimpels) laten winnen als ze een flink deel van het bronvak vullen
Hn,Wn=crop.shape[:2]
for j in range(H):
    for i in range(W):
        y0,y1=int(j/s),max(int(j/s)+1,int((j+1)/s)); x0,x1=int(i/s),max(int(i/s)+1,int((i+1)/s))
        blk=crop[y0:y1,x0:x1].reshape(-1,3).astype(int); mb=mk[y0:y1,x0:x1].reshape(-1)
        dk=blk[(blk.sum(1)<200)&mb]
        if len(dk)>=0.3*len(blk): small[j,i]=dk.mean(0)
d=((small[:,:,None,:]-pal[None,None])**2).sum(3); idx=d.argmin(2)
dark=pal.sum(1).argmin()
edge=msk & ~(np.roll(msk,1,0)&np.roll(msk,-1,0)&np.roll(msk,1,1)&np.roll(msk,-1,1))
out=np.full((48,48,3),255,'uint8'); ox,oy=(48-W)//2,(48-H)//2
col=pal[idx].astype('uint8'); col[edge]=pal[dark]
reg=out[oy:oy+H,ox:ox+W]; reg[msk]=col[msk]
Image.fromarray(out).save('sprite_r1.png')
Image.fromarray(out).resize((384,384),Image.NEAREST).save('sprite_r1_8x.png')
ic=np.full((24,24,3),255,'uint8')
s2=20/max(crop.shape[:2]); W2,H2=round(crop.shape[1]*s2),round(crop.shape[0]*s2)
sm2=np.asarray(Image.fromarray(crop).resize((W2,H2),Image.BOX)).astype(int)
mk2=np.asarray(Image.fromarray((mk*255).astype('uint8')).resize((W2,H2),Image.BOX))>110
i2=((sm2[:,:,None,:]-pal[None,None])**2).sum(3).argmin(2); c2=pal[i2].astype('uint8')
e2=mk2 & ~(np.roll(mk2,1,0)&np.roll(mk2,-1,0)&np.roll(mk2,1,1)&np.roll(mk2,-1,1)); c2[e2]=pal[dark]
r2=ic[(24-H2)//2:(24-H2)//2+H2,(24-W2)//2:(24-W2)//2+W2]; r2[mk2]=c2[mk2]
Image.fromarray(ic).save('icoon_r1.png'); Image.fromarray(ic).resize((192,192),Image.NEAREST).save('icoon_r1_8x.png')
# vel: model verkleind, sprite, icoon, naast bestaande berries
ref=Image.open('referentie_berries.png').convert('RGB')
V=Image.new('RGB',(384*3+40, 384+ref.height//2*0+10),(255,255,255))
V.paste(Image.open('gemini_r1.png').convert('RGB').resize((384,384)),(0,0)); V.paste(Image.open('sprite_r1_8x.png'),(394,0)); V.paste(Image.open('icoon_r1_8x.png'),(788,0))
V.save('vel_r1.png')
