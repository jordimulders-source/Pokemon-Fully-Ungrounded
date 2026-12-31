#!/usr/bin/env python3
"""Losse beelden op echte pixels en als proef in de werkplaats. De ruimte: per cel de meest voorkomende kleur, dus scherp in plaats van gemiddeld. python3 r10/zet.py"""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'.')
import numpy as np, raster
from PIL import Image
from collections import Counter
PL={'ledinaut':(2,86),'whirlipede':(192,86),'combee':(186,None)}   # x links, y onderkant (None = hangt aan de bovenrand)
def scherp(im,W,H,n):
    q=np.asarray(im.quantize(n,method=2,dither=0).convert('RGB')); h,w,_=q.shape; o=np.zeros((H,W,3),np.uint8)
    for y in range(H):
        for x in range(W):
            c=q[y*h//H:max((y+1)*h//H,y*h//H+1),x*w//W:max((x+1)*w//W,x*w//W+1)].reshape(-1,3); t=Counter(map(tuple,c)).most_common(2)
            k=t[0][0]
            if len(t)>1 and t[1][1]>.38*len(c) and sum(map(int,t[1][0]))<sum(map(int,k)): k=t[1][0]   # donkere lijn wint bij bijna gelijk
            o[y,x]=k
    return Image.fromarray(o)
s=Image.open('r10_bron/stoet.jpg').convert('RGB'); z=Image.open('r10_bron/zaal_r2.jpg').convert('RGB').crop((722,100,1125,428))
R=scherp(s,240,112,64); d=scherp(z,68,55,16); R.paste(d,(52,17)); R.paste(d,(120,17)); R.save('r10/ruimte_scherp.png'); L=R.copy()
for n,(x,y) in PL.items():
    g,i=raster.lees(f'r10_bron/beeld_{n}.jpg',k=20); g=g.crop(g.getbbox()); g.save(f'r10/beeld_{n}.png'); print(n,[float(v) for v in i],g.size)
    if y is None: g=g.crop((0,14,g.width,g.height)); y=g.height
    L.paste(g,(x,y-g.height),g)
L.save('r10/proef.png'); v=Image.new('RGB',(1200,1130),'white'); v.paste(R.resize((1200,560),0),(0,0)); v.paste(L.resize((1200,560),0),(0,570)); v.save('r10/proef_vel.png')
