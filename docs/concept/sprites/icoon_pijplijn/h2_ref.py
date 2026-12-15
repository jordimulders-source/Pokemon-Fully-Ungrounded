"""Test H2: referentievel per soort: eigen front (4x) + per vergelijkingssoort front (4x) en icoon (8x), 1x-strook eronder.
python3 docs/concept/sprites/icoon_pijplijn/h2_ref.py <uit.png> <eigen front> <soort> [<soort> ...]  (paden vanaf de repo-root)"""
import sys,os,numpy as np
from PIL import Image,ImageDraw
def laad(p,c):
    im=Image.open(p); a=np.array(im.convert('RGBA').crop((0,0,c,c)))
    if im.mode=='P': a[np.array(im)[:c,:c]==0,3]=0
    elif a[...,3].min()==255: a[(a[...,:3]==a[0,0,:3]).all(-1),3]=0
    return Image.fromarray(a)
def fr(s):
    for n in ['anim_front_gba.png','anim_front.png','front.png']:
        if os.path.exists(f'graphics/pokemon/{s}/{n}'): return laad(f'graphics/pokemon/{s}/{n}',64)
uit,eigen,soorten=sys.argv[1],sys.argv[2],sys.argv[3:]
n=1+len(soorten); W=Image.new('RGBA',(n*270,256+8+256+40+40),(255,255,255,255)); d=ImageDraw.Draw(W)
f=laad(eigen,64); W.alpha_composite(f.resize((256,256),0),(0,0)); W.alpha_composite(f,(5,530)); d.text((5,515),'eigen front',fill='black')
for i,s in enumerate(soorten,1):
    x=i*270; W.alpha_composite(fr(s).resize((256,256),0),(x,0)); ic=laad(f'graphics/pokemon/{s}/icon.png',32)
    W.alpha_composite(ic.resize((256,256),0),(x,264)); W.alpha_composite(fr(s),(x+5,530)); W.alpha_composite(ic,(x+80,546)); d.text((x+5,515),s,fill='black')
W.convert('RGB').save(uit)
