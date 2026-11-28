# r12 = r11 N2 met de neusschaduwlijn in een stap (rij 19-21 kol 27, rij 22-23 kol 28; kol 27 daar neuszijde 4).
# r12b = r11 N2 met gebogen bovenrand van de wangvlakken onder de ogen. Rest pixel-gelijk aan N2.
import numpy as np
from PIL import Image
D='docs/concept/sprites/pachamama/'; R=D+'sprite_r7model/'
pal=Image.open(R+'r4/pachamama_r4.png').getpalette()
n2=np.load(R+'r11/pachamama_r11_N2.npy').astype(np.uint8); m=np.load(R+'r10/masker_k1.npy')
A={(22,27):4,(23,27):4,(22,28):2,(23,28):2}
B={(21,28):4,(21,29):13,(21,30):13,(21,31):4,(22,28):13,(22,29):13,(22,30):13,(22,31):13,(22,32):4,(23,28):4,(23,29):13,(23,30):13,(23,31):4,
   (21,23):4,(21,24):13,(22,23):13,(22,24):13,(23,23):4,(23,24):13}
uit={}
for naam,E in (('r12',A),('r12b',B)):
  o=n2.copy()
  for c,v in E.items(): assert m[c]; o[c]=v
  print(naam,'pixels anders dan N2:',int((o!=n2).sum()),'buiten gezicht:',int(((o!=n2)&~m).sum()))
  Image.fromarray(o,'P').save(R+'r12/pachamama_%s.png'%naam,transparency=0) if False else None
  im=Image.fromarray(o,'P'); im.putpalette(pal); im.save(R+'r12/pachamama_%s.png'%naam,transparency=0); np.save(R+'r12/pachamama_%s.npy'%naam,o); uit[naam]=o
def rgb(a,k):
  i=Image.fromarray(a,'P'); i.putpalette(pal); x=np.array(i.convert('RGB')); x[a==0]=255
  return Image.fromarray(x).resize((64*k,64*k),Image.NEAREST)
k=12; X0,X1,Y0,Y1=17,40,9,32; w=(X1-X0)*k; h=(Y1-Y0)*k
hd=lambda a: rgb(a,k).crop((X0*k,Y0*k,X1*k,Y1*k))
L=[n2,uit['r12'],uit['r12b']]
V=Image.new('RGB',(3*(w+12),h+64*3+30),'white')
for i,a in enumerate(L): V.paste(hd(a),(i*(w+12),0)); V.paste(rgb(a,3),(i*(w+12),h+20))
V.save(R+'r12/vel.png')
