"""Rugmodel van Gemini -> natief raster, vier frames in gamevolgorde. Pixels alleen uitgelezen (mediaan), niets hertekend.
gebruik (in de map protagonist): python3 rug/natief.py m1 v1"""
import sys,numpy as np
from PIL import Image
n,v=sys.argv[1:3]; a=np.array(Image.open(f'rug/{n}_rug_{v}.jpg').convert('RGB')).astype(float)
N=168; c=a.shape[0]/N; o=np.zeros((N,N,3)); afw=[]
for y in range(N):
    for x in range(N):
        b=a[round(y*c+3):round((y+1)*c-3),round(x*c+3):round((x+1)*c-3)].reshape(-1,3); o[y,x]=np.median(b,0); afw.append(b.std(0).mean())
print(a.shape,'cel',round(c,2),'onrust in cel: mediaan',np.median(afw),'p99',np.percentile(afw,99))
np.save(f'rug/{n}_rug_{v}_168.npy',o); Image.fromarray(o.astype('uint8')).resize((1344,1344),0).save(f'rug/{n}_rug_{v}_natief.png')
