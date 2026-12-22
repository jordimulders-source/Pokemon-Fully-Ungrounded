"""Emerald-tegels en oude Hoenn-kaarten (hoenn/, uit de git-geschiedenis vóór v0.0.x 'Hoenn eruit') lezen."""
import json,re,os,struct,numpy as np
from PIL import Image,ImageDraw
D=os.path.dirname(os.path.abspath(__file__))+'/'; R=os.path.normpath(D+'../../..')+'/'; OUT=R+'docs/concept/kaarten/proto1/'
def ts(sym): return re.sub(r'(?<!^)(?=[A-Z])','_',sym.replace('gTileset_','')).lower()
def load(kind,name):
    d=R+f'data/tilesets/{kind}/{name}'
    t=np.array(Image.open(d+'/tiles.png')); t=t.reshape(t.shape[0]//8,8,16,8).transpose(0,2,1,3).reshape(-1,8,8)&15
    m=np.frombuffer(open(d+'/metatiles.bin','rb').read(),'<u2').reshape(-1,8)
    p=np.zeros((16,16,3),np.uint8)
    for i in range(16):
        f=f'{d}/palettes/{i:02}.pal'
        if os.path.exists(f): p[i]=[tuple(map(int,l.split())) for l in open(f).read().split('\n')[3:19]]
    return t,m,p
def rendermts(pt,pm,pp,st,sm,sp):
    pal=np.concatenate([pp[:6],sp[6:13],pp[13:]]); out={}
    def r(m):
        if m in out: return out[m]
        img=np.zeros((16,16,3),np.uint8)
        e8=pm[m] if m<512 else (sm[m-512] if m-512<len(sm) else [0]*8)
        for i,e in enumerate(e8):
            e=int(e);t=e&1023
            tp=pt[t] if t<len(pt) and t<512 else (st[t-512] if 0<=t-512<len(st) else np.zeros((8,8),int))
            if e&1024: tp=tp[:,::-1]
            if e&2048: tp=tp[::-1]
            y,x=(i%4//2)*8,(i%2)*8; b=img[y:y+8,x:x+8]; k=(tp!=0) if i>3 else np.ones((8,8),bool)
            b[k]=pal[e>>12][tp][k]
        out[m]=img; return img
    return r
LAY=None
def layout(name):
    global LAY
    if LAY is None: LAY={l['name']:l for l in json.load(open(D+'hoenn/layouts.json'))}
    L=LAY[name]; g=np.frombuffer(open(D+f'hoenn/{name}.bin','rb').read(),'<u2').reshape(L['height'],L['width'])
    return L,g
def render(name,grid=False):
    L,g=layout(name); r=rendermts(*load('primary',ts(L['primary_tileset'])),*load('secondary',ts(L['secondary_tileset'])))
    h,w=g.shape; im=np.zeros((h*16,w*16,3),np.uint8)
    for y in range(h):
        for x in range(w): im[y*16:y*16+16,x*16:x*16+16]=r(int(g[y,x])&1023)
    im=Image.fromarray(im)
    if grid:
        d=ImageDraw.Draw(im)
        for x in range(0,w,5): d.line((x*16,0,x*16,h*16),fill=(255,0,0)); d.text((x*16+1,0),str(x),fill=(0,0,0))
        for y in range(0,h,5): d.line((0,y*16,w*16,y*16),fill=(255,0,0)); d.text((1,y*16),str(y),fill=(0,0,0))
    return im
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:
        try: im=render(n,True); im.save('ref_'+n+'.png'); print(n,im.size)
        except Exception as e: print(n,'ERR',repr(e))
