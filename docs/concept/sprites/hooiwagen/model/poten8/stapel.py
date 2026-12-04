# Hooiwagen: 8 poten door de eigen donkere achterpoten van r5b te kopiëren (blobfish-methode, niets getekend).
# Kopie alleen op witte pixels geplakt (= achter alles); verschuiving in hele natieve cellen (pitch 5,12).
import numpy as np; from PIL import Image; from scipy import ndimage
a=np.asarray(Image.open('../../gemini/r5b_bijstuur.png').convert('RGB')).astype(int)
white=a.min(2)>235
Y0=405
def poot(seed):
    m=~white.copy(); m[:Y0]=False
    lab,_=ndimage.label(m); return lab==lab[seed]
C=poot((650,420)); E=poot((650,772))
P=5.12
def plak(img,mask,dx,dy):
    out=img.copy(); dx=round(dx*P); dy=round(dy*P)
    ys,xs=np.where(mask); ty,tx=ys+dy,xs+dx
    ok=(ty>=0)&(ty<1024)&(tx>=0)&(tx<1024)
    ys,xs,ty,tx=ys[ok],xs[ok],ty[ok],tx[ok]
    w=white[ty,tx] & (out[ty,tx].min(1)>235) & (ty>=430)  # niet naast het lijf uitsteken
    out[ty[w],tx[w]]=a[ys[w],xs[w]]; return out
var={'V1_midden':[(C,16,0),(E,-36,0)],
     'V2_midden_hoger':[(C,16,-8),(E,-36,-8)],
     'V3_tussen':[(C,-16,-6),(E,17,-6)]}
res={}
for k,ops in var.items():
    o=a.copy()
    for m,dx,dy in ops: o=plak(o,m,dx,dy)
    Image.fromarray(o.astype('uint8')).save(k+'.png'); res[k]=o
# vel: 3 varianten op 400 px + ruwe 64-px proef (nearest op natieve celmiddens, alleen ter indruk)
tiles=[]
for k,o in res.items():
    big=Image.fromarray(o.astype('uint8')).resize((400,400),Image.LANCZOS)
    idx=(np.arange(64)*16+8).clip(0,1023)
    small=Image.fromarray(o[np.ix_(idx,idx)].astype('uint8')).resize((256,256),Image.NEAREST)
    t=Image.new('RGB',(400,660),'white'); t.paste(big,(0,0)); t.paste(small,(72,404)); tiles.append(t)
vel=Image.new('RGB',(1240,660),'white')
for i,t in enumerate(tiles): vel.paste(t,(i*420,0))
vel.save('vel_varianten.png')
