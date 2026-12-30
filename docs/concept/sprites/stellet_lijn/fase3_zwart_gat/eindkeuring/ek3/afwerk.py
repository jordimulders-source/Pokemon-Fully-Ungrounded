# afwerk: DC-omlijning (zoals ek1/ek2) op de nieuwe scherven en de kopzone; daarna handreparaties uit fix.json; schrijft ek3.png
import json, numpy as np; from PIL import Image; from scipy import ndimage
src=Image.open('../ek2b.png'); e2=np.array(src); pal=src.getpalette()
a=np.load('ek3_raw.npy'); ZONE=np.load('zone.npy'); SH=np.load('scherf_lab.npy')
try: FIX=json.load(open('fix.json'))
except FileNotFoundError: FIX={}
# vormreparaties (alpha) vóór de omlijning: "zet":[[y,x,tint],..], "weg":[[y,x],..]
for y,x,t in FIX.get('zet',[]): a[y,x]=t
for y,x in FIX.get('weg',[]): a[y,x]=0
WERK=ZONE|(SH>0)
for y,x,t in FIX.get('zet',[]): WERK[y,x]=True
def T(y,x): return not(0<=y<64 and 0<=x<64) or a[y,x]==0
G=ndimage.gaussian_filter((a>0).astype(float),1.2); GY,GX=np.gradient(G)
b=a.copy()
E={(y,x) for y in range(64) for x in range(64) if a[y,x] and any(T(y+dy,x+dx) for dy,dx in((-1,0),(1,0),(0,-1),(0,1)))}
for (y,x) in E:
    if not WERK[y,x]: continue
    gn=np.hypot(GX[y,x],GY[y,x])+1e-9; nny=-GY[y,x]/gn
    if T(y+1,x) or T(y,x+1) or nny>0.35: b[y,x]=1; continue
    ny=sum(dy for dy in(-1,0,1) for dx in(-1,0,1) if (dy or dx) and T(y+dy,x+dx))
    nx=sum(dx for dy in(-1,0,1) for dx in(-1,0,1) if (dy or dx) and T(y+dy,x+dx))
    qy,qx=y-int(np.sign(ny)),x-int(np.sign(nx)); t=int(a[y,x])
    qok=0<=qy<64 and 0<=qx<64 and a[qy,qx] in (2,3,4,5) and (qy,qx) not in E
    if qok and t>=4 and a[qy,qx]<t: b[qy,qx]=t
    b[y,x]=3 if (qok and b[qy,qx]>=4) else 2
a=b
# kleur-reparaties na de omlijning: "tint":[[y,x,t],..]
for y,x,t in FIX.get('tint',[]): a[y,x]=t
np.save('ek3.npy',a)
out=Image.fromarray(a.astype('uint8'),'P'); out.putpalette(pal); out.save('ek3.png',transparency=0)
out.convert('RGBA').resize((512,512),Image.NEAREST).save('ek3_8x.png')
def show(a,y0=0,y1=64,x0=0,x1=64):
    print('    '+''.join(str(x%10) for x in range(x0,x1)))
    for y in range(y0,y1): print('%2d  '%y+''.join('.' if v==0 else '%x'%v for v in a[y,x0:x1]))
import sys
if len(sys.argv)>1: show(a,*map(int,sys.argv[1:]))
print('stukken',ndimage.label(a>0,structure=np.ones((3,3)))[1],'kleuren',len(set(a[a>0].tolist())))
