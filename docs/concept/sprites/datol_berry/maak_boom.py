# Datol-boom: Gemini-beelden -> 96x32 strook (6 frames 16x32) in het gedeelde boompalet.
import sys
from PIL import Image
D='docs/concept/sprites/datol_berry/'
ref=Image.open('graphics/object_events/pics/berry_trees/roseli.png'); PAL=ref.getpalette()[:48]
cols=[tuple(PAL[i:i+3]) for i in range(0,48,3)]
def comps(path):
    im=Image.open(path).convert('RGB'); w,h=im.size; a=im.load()
    fg=[[sum(a[x,y])<660 and max(a[x,y])-min(a[x,y])>25 or sum(a[x,y])<300 for x in range(w)] for y in range(h)]
    colhas=[any(fg[y][x] for y in range(h)) for x in range(w)]
    runs=[];s=None
    for x in range(w+1):
        c=x<w and colhas[x]
        if c and s is None:s=x
        if not c and s is not None:
            if x-s>20:runs.append((s,x))
            s=None
    out=[]
    for x0,x1 in runs:
        ys=[y for y in range(h) if any(fg[y][x] for x in range(x0,x1))]
        out.append((im,fg,x0,x1,min(ys),max(ys)+1))
    return out
def near(c):
    return min(range(1,16),key=lambda i:sum((c[k]-cols[i][k])**2 for k in range(3)) if i not in(5,6,7,14,15) else 1e9)
DARK={10,13,4}
def shrink(c,scale):
    im,fg,x0,x1,y0,y1=c; a=im.load()
    W=max(1,round((x1-x0)/scale)); H=max(1,round((y1-y0)/scale))
    out=[[0]*W for _ in range(H)]
    for ty in range(H):
        for tx in range(W):
            bx0=x0+int(tx*scale);bx1=x0+int((tx+1)*scale);by0=y0+int(ty*scale);by1=y0+int((ty+1)*scale)
            px=[(x,y) for y in range(by0,min(by1,y1)) for x in range(bx0,min(bx1,x1))]
            f=[p for p in px if fg[p[1]][p[0]]]
            if len(f)<0.4*len(px):continue
            idx=[near(a[p]) for p in f]
            cnt={i:idx.count(i) for i in set(idx)}
            dk=[i for i in cnt if i in DARK and cnt[i]>=0.2*len(f)]
            out[ty][tx]=max(dk,key=cnt.get) if dk else max(cnt,key=cnt.get)
    return out
big=comps(D+'boom_gemini_v2.jpg'); young=comps(D+'boom_jong_gemini_b.png')
assert len(big)==6 and len(young)==3,(len(big),len(young))
wmax=max(c[3]-c[2] for c in big); sc=wmax/16.0
hb=sum(c[5]-c[4] for c in big)/6; hy=young[2][5]-young[2][4]
scy=sc*hy/hb  # zelfde verhouding als de volgroeide palm in het jonge beeld
frames=[shrink(young[0],scy),shrink(young[1],scy)]+[shrink(c,sc) for c in big[2:]]
sheet=Image.new('P',(96,32),0); sheet.putpalette(PAL)
for i,f in enumerate(frames):
    H=len(f);W=len(f[0]); ox=i*16+(16-W)//2; oy=32-H
    for y in range(H):
        for x in range(W):
            if f[y][x] and 0<=x+(16-W)//2<16: sheet.putpixel((ox+x,oy+y),f[y][x])
# bloemen (frames 3-4): creme -> wit/grijs zoals de bloemen van de Gen 3-bomen
FL={1:14,2:5,3:6}
for y in range(32):
    for x in range(32,64):
        p=sheet.getpixel((x,y))
        if p in FL: sheet.putpixel((x,y),FL[p])
sheet.save('graphics/object_events/pics/berry_trees/datol.png')
sheet.save(D+'boom_r1.png')


print([ (len(f[0]),len(f)) for f in frames])
