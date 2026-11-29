# laatste hand: consistente schenkelrand + voettinten uit de modelhelderheid (59-61: 44-47 = licht)
import numpy as np; from PIL import Image
im=Image.open('ek5_lijn.png'); pal=im.getpalette(); a=np.array(im)
FIX={(56,28):1,(57,28):1,(51,44):2,      # staartbovenrand: selout zoals de rest van de bovenrand
                           # voorste scheen: linkerrand overal zwart (onder de dij, geen 1/2 om en om)
     (57,44):2,(58,44):2,(58,45):2,(59,44):2,   # achterste scheen: model 24-34
     (59,45):3,(60,45):3,(60,46):3,(61,45):3}   # achterste voet: model 44-47
for p,v in FIX.items(): a[p]=v
im2=Image.fromarray(a.astype(np.uint8),'P'); im2.putpalette(pal); im2.save('ek5.png',transparency=0)
Image.open('ek5.png').convert('RGBA').resize((512,512),Image.NEAREST).save('ek5_8x.png')
