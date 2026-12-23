"""Maatbijlage voor Gemini: versie A in vier vakken van 64x64 (stil, laag, hoog, los). gebruik (map protagonist): python3 rug/bijlage_maat.py m1 v1a"""
import sys,numpy as np
from PIL import Image,ImageDraw
n,v=sys.argv[1:3]; S=15; g=2
i=Image.open(f'rug/{n}_rug_64_{v}.png'); a=np.array(i); q=np.array(i.getpalette()[:48]).reshape(-1,3)[a].astype('uint8'); q[a==0]=255
W=Image.new('RGB',((2*(64+g)+g)*S,)*2,'white'); d=ImageDraw.Draw(W)
for k,f in enumerate((3,0,1,2)):
    x=(g+k%2*(64+g))*S; y=(g+k//2*(64+g))*S
    W.paste(Image.fromarray(q[64*f:64*f+64]).resize((64*S,64*S),0),(x,y)); d.rectangle((x-4,y-4,x+64*S+3,y+64*S+3),outline=(200,200,200),width=3)
W.save(f'rug/bijlage_maat_{n}.png'); print(W.size)
