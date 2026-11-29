# Stap 4: losse tintvlakjes < 3 px opgelost + wegschrijven (langpootmug.png, normal.pal, langpootmug_8x.png).
import numpy as np; from PIL import Image
A=np.load('stap3.npy'); P=A.copy(); log={}
def zet(n,y,x,v):
    if A[y,x]!=v: A[y,x]=v; log[n]=log.get(n,0)+1
zet('enkele W3 naast zwart (dubbele rand) -> W2',12,51,11)
zet('losse H1 op de grens kop/verre vleugel -> W2 (model 160 = W2)',22,16,11)
zet('segmentlijn achterlijf (2 px H2) -> H3, sluit aan op de bovenrand',31,35,9); zet('segmentlijn achterlijf (2 px H2) -> H3, sluit aan op de bovenrand',32,35,9)
zet('schaduwkant buitenrand -> zwart (model donker)',11,15,1)   # rechterrand verre vleugel, sluit aan op de zwarte rand rij 12-18
zet('schaduwkant buitenrand -> zwart (model donker)',37,39,1)   # onderkant achterlijf (model zwart 40 %)
np.save('eind.npy',A); print(log,' silhouet-diff:',int(((A>0)!=(P>0)).sum()))
ref=Image.open('../r5/langpootmug.png'); pal=ref.getpalette()[:48]
im=Image.fromarray(A.astype('uint8'),'P'); im.putpalette(pal+[0]*(768-48)); im.save('langpootmug.png',transparency=0)
open('normal.pal','w').write(open('../r5/normal.pal').read())
r=np.array(im.convert('RGB')); r[A==0]=(240,240,236); Image.fromarray(r).resize((512,512),Image.NEAREST).save('langpootmug_8x.png')
chk=np.array(Image.open('langpootmug.png')); print('png = eind:',bool((chk==A).all()), Image.open('langpootmug.png').mode, Image.open('langpootmug.png').size)
