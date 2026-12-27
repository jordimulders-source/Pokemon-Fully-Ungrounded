"""Beelden om alle kaarten uit de ROM-data te keuren: per kaart het hele beeld (1x) en uitsneden van 40x30 cellen (2x) met celnummers langs de rand.
Gebruik: python3 keurbeelden.py <uitmap> [layoutnaam ...]; sneller: layoutnamen via xargs -P4 -n5   (leest data/layouts, data/tilesets en data/maps; bouwt niets)
Figuren (object_events) staan erop met hun eigen sprite; stand en kleur volgens event_object-tabellen."""
import sys,os,json,re,struct
import numpy as np
from PIL import Image,ImageDraw
R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'
UIT=sys.argv[1]; WIL=sys.argv[2:]; rd=lambda p:open(R+p,encoding='utf-8',errors='replace').read()
HD=rd('src/data/tilesets/headers.h')+rd('src/data/tilesets/sielo.h'); GR=rd('src/data/tilesets/graphics.h')+rd('src/data/tilesets/metatiles.h')+rd('src/data/tilesets/sielo.h')+rd('src/graphics.c')
OE='src/data/object_events/'; OI,OG,OT,OP=[rd(OE+f) for f in('object_event_graphics_info_pointers.h','object_event_graphics_info.h','object_event_pic_tables.h','object_event_graphics.h')]
def veld(b,n): m=re.search(r'\.'+n+r'\s*=\s*(?:\([^=]*?\)\s*)?&?(\w+)',b); return m and m.group(1)
def pad(sym): return re.search(sym+r'(?:\[\w*\])+\s*=\s*INC\w+\("([^"]+)"',GR).group(1)
def palr(b): c=np.frombuffer(b,'<u2'); return np.stack([(c&31)*255//31,(c>>5&31)*255//31,(c>>10&31)*255//31],-1).reshape(-1,16,3).astype(np.uint8)
def jasc(p): q=np.array([list(map(int,l.split()[:3])) for l in rd(p).split('\n')[3:19]],np.uint8); return q
def tileset(sym):
    b=re.search(r'const struct Tileset '+sym+r'\s*=\s*\{(.*?)\};',HD,re.S).group(1)
    tp=re.sub(r'\.4bpp.*','.png',pad(veld(b,'tiles'))); im=Image.open(R+tp); a=np.array(im); assert im.mode in('P','L'),(tp,im.mode)
    if im.mode=='L': a=15-a//17
    a=(a&15); h,w=a.shape; T=a[:h//8*8].reshape(h//8,8,w//8,8).swapaxes(1,2).reshape(-1,8,8)
    mt=np.fromfile(R+pad(veld(b,'metatiles')),'<u2').reshape(-1,8)
    ps=veld(b,'palettes'); m=re.search(ps+r'\[\]\s*=\s*INCBIN_U16\("([^"]+)"',GR)
    if m: P=palr(open(R+m.group(1),'rb').read())
    else: P=np.stack([jasc(re.sub(r'\.gbapal$','.pal',p)) for p in re.findall(r'"([^"]+\.(?:gbapal|pal))"',re.search(ps+r'\[\]\[16\]\s*=\s*\{(.*?)\};',GR,re.S).group(1))])
    return T,mt,P,np.fromfile(R+pad(veld(b,'metatileAttributes')),'<u2')
def kaart(l):
    t0,m0,p0,a0=tileset(l['primary_tileset']); t1,m1,p1,a1=tileset(l['secondary_tileset'])
    T=np.zeros((1024,8,8),np.uint8); T[:min(512,len(t0))]=t0[:512]; T[512:512+min(512,len(t1))]=t1[:512]
    M=np.zeros((1024,8),np.uint16); M[:min(512,len(m0))]=m0[:512]; M[512:512+min(512,len(m1))]=m1[:512]
    A=np.zeros(1024,np.uint16); A[:len(a0[:512])]=a0[:512]; A[512:512+len(a1[:512])]=a1[:512]
    P=np.zeros((16,16,3),np.uint8); P[:6]=p0[:6]; P[6:13]=p1[6:13]
    w,h=l['width'],l['height']; v=np.fromfile(R+l['blockdata_filepath'],'<u2')[:w*h].reshape(h,w)&1023
    im=np.zeros((h*16,w*16,3),np.uint8); im[:]=P[0,0]; bov=np.zeros((h*16,w*16,4),np.uint8)
    for y in range(h):
        for x in range(w):
            for k,e in enumerate(M[v[y,x]]):
                t=T[e&1023]; t=t[:,::-1] if e>>10&1 else t; t=t[::-1] if e>>11&1 else t; oy,ox=y*16+(k%4)//2*8,x*16+k%2*8; q=t>0; im[oy:oy+8,ox:ox+8][q]=P[e>>12][t][q]
                if k>3 and A[v[y,x]]>>12!=1: bov[oy:oy+8,ox:ox+8][q]=np.dstack([P[e>>12][t],np.full((8,8),255,np.uint8)])[q]
    return im,bov
def figuur(gfx,mv):
    m=re.match(r'OBJ_EVENT_GFX_SPECIES\((\w+)\)',gfx)
    if m:
        d=m.group(1).lower(); q=[x for x in('graphics/pokemon/'+d,'graphics/pokemon/'+'/'.join(d.split('_',1))) if os.path.exists(R+x+'/overworld.png')]
        if not q: return None
        f=q[0]+'/overworld.png'; im=Image.open(R+f); w=h=im.height
    else:
        i=re.search(r'\['+gfx+r'\]\s*=\s*&(\w+)',OI); b=i and re.search(i.group(1)+r'\s*=\s*\{(.*?)\};',OG,re.S); t=b and re.search(veld(b.group(1),'images')+r'\[\]\s*=\s*\{(.*?)\};',OT,re.S); g=t and re.search(r'gObjectEventPic_\w+',t.group(1)); f=g and re.search(g.group(0)+r'\[\]\s*=\s*INC\w+\("([^"]+)"',OP)
        if not f: return None
        f=re.sub(r'\.4bpp.*','.png',f.group(1)); im=Image.open(R+f); w,h=int(veld(b.group(1),'width')),int(veld(b.group(1),'height'))
    a=np.array(im); p=np.array(im.getpalette()).reshape(-1,3); n=im.width//w; fr=0 if n<3 else 1 if 'FACE_UP' in mv else 2 if 'FACE_LEFT' in mv or 'FACE_RIGHT' in mv else 0
    a=a[:h,fr*w:(fr+1)*w]; a=a[:,::-1] if 'FACE_RIGHT' in mv else a
    return np.dstack([p[a],np.where(a>0,255,0)]).astype(np.uint8)
def met_figuren(im,bov,m):
    H,W=im.shape[:2]; mis=set()
    for o in sorted(m.get('object_events') or [],key=lambda o:o['y']):
        if 'graphics_id' not in o: continue
        f=figuur(o['graphics_id'],o['movement_type'])
        if f is None: mis.add(o['graphics_id']); continue
        h,w=f.shape[:2]; x,y=o['x']*16+8-w//2,o['y']*16+16-h
        for j in range(max(0,-y),min(h,H-y)):
            for i in range(max(0,-x),min(w,W-x)):
                if f[j,i,3] and not bov[y+j,x+i,3]: im[y+j,x+i]=f[j,i,:3]
    return mis
if __name__=='__main__':
    os.makedirs(UIT,exist_ok=True); L=[l for l in json.load(open(R+'data/layouts/layouts.json'))['layouts'] if l]; maps={}
    for d in sorted(os.listdir(R+'data/maps')):
        f=R+'data/maps/'+d+'/map.json'
        if os.path.exists(f): m=json.load(open(f)); maps.setdefault(m['layout'],m)
    for l in L:
        n=l['name'][:-7]
        if WIL and n not in WIL: continue
        im,bov=kaart(l); mis=met_figuren(im,bov,maps.get(l['id'],{})); W,H=l['width'],l['height']; Image.fromarray(im).save(f'{UIT}/{n}_heel.png'); B,HH=40,30; c=0
        vak=lambda n,b:[0] if n<=b else [round(q*(n-b)/k) for k in [-(-(n-2)//(b-2))-1] for q in range(k+1)]; xs,ys=vak(W,B),vak(H,HH)
        for y in ys:
            for x in xs:
                s=Image.fromarray(im[y*16:(y+HH)*16,x*16:(x+B)*16]); s=s.resize((s.width*2,s.height*2),0); o=Image.new('RGB',(s.width+24,s.height+14),(20,20,20)); o.paste(s,(24,14)); d=ImageDraw.Draw(o)
                for i in range(0,s.width//32,2): d.text((28+i*32,1),str(x+i),fill=(255,230,90))
                for i in range(0,s.height//32,2): d.text((2,18+i*32),str(y+i),fill=(255,230,90))
                o.save(f'{UIT}/{n}_x{x:03}_y{y:03}.png'); c+=1
        print(n,W,H,c,*mis)
