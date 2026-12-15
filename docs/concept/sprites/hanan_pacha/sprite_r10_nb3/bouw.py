# r10: klauwen uit het Nano Banana 3-model (alleen de voeten vernieuwd op r7) overnemen in de af-sprite.
# Zelfde geometrie als r3 (natief raster pitch 6,40 fase 5,5 -> exacte 2x fase 1,1 -> schrappen volgens schrap.txt -> plaatsen).
# Alleen spritepixels waarvan het modelvak tussen r7 en NB3 veranderd is worden vervangen; kleur = meerderheid van de
# modelpixels in dat vak, per pixel naar het af-palet (dichtstbijzijnde), lijn wint bij >= 30 %. Niets getekend.
import numpy as np; from PIL import Image
H='/home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites/'
r7=np.asarray(Image.open(H+'hanan_pacha/gemini/r7.png').convert('RGB')).astype(int)
nb=np.asarray(Image.open(H+'nano_banana3_test/kunturay_model_nb3_p1.jpg').convert('RGB')).astype(int)
af=Image.open(H+'hanan_pacha/af/hanan_pacha.png'); A=np.array(af); pal=np.array(af.getpalette()[:48]).reshape(16,3)
half=np.load(H+'hanan_pacha/sprite_r3/half_11.npy'); ys,xs=np.where(half>=0)
fh,fw=ys.max()-ys.min()+1, xs.max()-xs.min()+1
rows=[3,9,16,44,49,52,57,61,66,69]; cols=[6,34,38,54,61,64]
keepr=[r for r in range(fh) if r not in rows]; keepc=[c for c in range(fw) if c not in cols]
h,w=len(keepr),len(keepc); X0=(64-w)//2
P,E=6.4,5.5; g0=E+1-P*np.ceil((E+1)/P)
def vak(Y,X):
    by,bx=Y-(64-h),X-X0
    if not(0<=by<h and 0<=bx<w): return None
    j=keepr[by]+ys.min(); i=keepc[bx]+xs.min()          # half-index
    ny,nx=1+2*j,1+2*i                                     # natief linksboven
    y0,y1=g0+ny*P,g0+(ny+2)*P; x0,x1=g0+nx*P,g0+(nx+2)*P
    return int(round(y0)),int(round(y1)),int(round(x0)),int(round(x1))
diff=np.abs(r7-nb).sum(-1)>90
# achtergrond = wit dat met de rand verbonden is (klauwpunten zijn ook wit, maar liggen binnen de figuur)
from scipy import ndimage
lab,_=ndimage.label(nb.min(-1)>215); rand=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
BG=np.isin(lab,list(rand))
lum=pal@[.299,.587,.114]; LIJN=int(np.argmin(np.where(np.arange(16)==0,999,lum)))
out=A.copy(); n=0
for Y in range(64):
    for X in range(64):
        v=vak(Y,X)
        if v is None: continue
        y0,y1,x0,x1=v; d=diff[y0:y1,x0:x1]
        if d.mean()<0.3: continue
        px=nb[y0:y1,x0:x1].reshape(-1,3)
        wit=BG[y0:y1,x0:x1].ravel()
        if wit.mean()>0.6: k=0
        else:
            q=np.argmin(((px[~wit][:,None,:]-pal[None,1:])**2).sum(2),1)+1
            c=np.bincount(q,minlength=16)
            licht=c[14]+c[7]+c[6]                       # klauwpunt (ivoor/wit): vorm gaat voor vlakkleur
            if licht>=0.2*len(q) and c[8]+c[9]+c[10]>0: k=14
            else: k=LIJN if c[LIJN]>=0.3*len(q) else int(np.argmax(c))
        if out[Y,X]!=k: out[Y,X]=k; n+=1
print('lijnindex',LIJN,'gewijzigd',n)
im=Image.fromarray(out.astype('uint8'),'P'); im.putpalette(af.getpalette()); im.save(H+'hanan_pacha/sprite_r10_nb3/sprite.png',transparency=0)
np.save(H+'hanan_pacha/sprite_r10_nb3/sprite.npy',out)
# vel: af | r10 (8x) + uitsnede klauwen
def rgb(a): 
    r=pal[a].astype('uint8'); r[a==0]=(150,150,145); return Image.fromarray(r)
v=Image.new('RGB',(64*8*2+16,64*8),'white'); v.paste(rgb(A).resize((512,512),Image.NEAREST),(0,0)); v.paste(rgb(out).resize((512,512),Image.NEAREST),(528,0)); v.save(H+'hanan_pacha/sprite_r10_nb3/vel.png')
