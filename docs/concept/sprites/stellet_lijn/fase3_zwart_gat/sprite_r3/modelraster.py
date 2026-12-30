# Hulpje: het model op het spriteraster. Elke spritepixel toont zijn eigen 2x2 natieve modelpixels (exacte bron van de pixel).
# Gebruik: python3 modelraster.py uit.png sprite.png x0,y0,x1,y1 [Z]
import numpy as np, sys, px; from PIL import Image
out,sp=sys.argv[1],sys.argv[2]; x0,y0,x1,y1=map(int,sys.argv[3].split(',')); Z=int(sys.argv[4]) if len(sys.argv)>4 else 16
N=np.load('../sprite_r1/natief_v.npy'); PAL=np.load('../sprite_r1/natief_pal.npy')
im=Image.open(sp); a=np.array(im); pal=np.array(im.getpalette()[:768]).reshape(-1,3)
h,w=y1-y0,x1-x0; M=np.full((h*2,w*2,3),255,'uint8')
for y in range(y0,y1):
    for x in range(x0,x1):
        b=px.blok(y,x)
        if b is None: continue
        blk=N[b[0]:b[0]+2,b[1]:b[1]+2]
        for dy in range(2):
            for dx in range(2):
                if blk[dy,dx]>=0: M[(y-y0)*2+dy,(x-x0)*2+dx]=PAL[blk[dy,dx]]
S=pal[a[y0:y1,x0:x1]].astype('uint8'); S[a[y0:y1,x0:x1]==0]=255
A=Image.fromarray(S).resize((w*Z,h*Z),Image.NEAREST); B=Image.fromarray(M).resize((w*Z,h*Z),Image.NEAREST)
W=Image.new('RGB',(w*Z*2+8,h*Z),(190,190,190)); W.paste(A,(0,0)); W.paste(B,(w*Z+8,0)); W.save(out)
