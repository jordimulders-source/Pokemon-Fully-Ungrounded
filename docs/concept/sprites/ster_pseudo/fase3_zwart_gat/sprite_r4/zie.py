# alleen weergave: bol 14x van varianten + model, plus 1x en 2x van de hele sprite op licht
import sys, numpy as np, subprocess; from PIL import Image
out=sys.argv[1]; fs=sys.argv[2:]
subprocess.run(['python3','naast.py','_n.png','14','18,29,41,47']+fs,check=True)
B=Image.open('_n.png'); rows=[B]
def rgba(p,bg):
    im=Image.open(p); a=np.array(im); pal=np.array(im.getpalette()[:48]).reshape(-1,3); r=pal[a].astype('uint8'); r[a==0]=bg; return Image.fromarray(r)
strip=Image.new('RGB',(B.width,140),(255,255,255)); x=0
for f in fs:
    for bg,s in (((240,240,236),1),((240,240,236),2),((40,40,56),2)):
        im=rgba(f,bg).resize((64*s,64*s),Image.NEAREST); strip.paste(im,(x,4)); x+=64*s+6
    x+=20
W=Image.new('RGB',(B.width,B.height+140),(255,255,255)); W.paste(B,(0,0)); W.paste(strip,(0,B.height)); W.save(out)
import os; os.remove('_n.png')
