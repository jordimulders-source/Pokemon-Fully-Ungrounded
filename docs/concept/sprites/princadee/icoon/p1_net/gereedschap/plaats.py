import numpy as np,sys,subprocess
from PIL import Image
R='/home/user/Pokemon-Fully-Ungrounded/'
a=np.load(sys.argv[1]); ys,xs=np.nonzero(a); c=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; h,w=c.shape
f1=np.zeros((32,32),np.uint8); oy=30-h; ox=16-(w+1)//2; f1[oy:oy+h,ox:ox+w]=c
top,bot=oy,oy+h-1; f2=np.zeros_like(f1); f2[top+1:bot]=f1[top:bot-1]; f2[bot]=f1[bot]
pal=[int(v) for l in open(R+'graphics/pokemon/icon_palettes/pal5.pal').read().split('\n')[3:19] for v in l.split()]
im=Image.fromarray(np.vstack([f1,f2]),'P'); im.putpalette(pal+[0]*720); im.save(sys.argv[2],transparency=0)
for cmd in (['python3',R+'docs/concept/sprites/rug_icoon_studie/icoon_check.py',sys.argv[2],R+'docs/concept/sprites/princadee/af/princadee.png'],['python3',R+'docs/concept/sprites/rug_icoon_studie/hoekig_meet.py',sys.argv[2]]):
    print(subprocess.run(cmd,cwd=R,capture_output=True,text=True).stdout)
