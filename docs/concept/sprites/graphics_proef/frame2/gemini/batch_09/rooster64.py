# Gemini-beeld van een 8x-bijlage (64 px) terug naar 64x64: vast raster van W/64, mediaan per cel-midden
import sys, numpy as np
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int); H,W,_=a.shape; p=W/64; r=int(p/4)
o=np.zeros((64,64,3),'uint8')
for j in range(64):
    for i in range(64):
        y,x=int((j+.5)*p),int((i+.5)*p); o[j,i]=np.median(a[y-r:y+r+1,x-r:x+r+1].reshape(-1,3),0)
# randscherpte: gemiddelde afwijking binnen de cellen (laag = raster klopt)
sp=np.mean([a[int(j*p)+3:int((j+1)*p)-3,int(i*p)+3:int((i+1)*p)-3].std((0,1)).mean() for j in range(0,64,4) for i in range(0,64,4)])
Image.fromarray(o).save(sys.argv[2]); print('ruis binnen cellen %.1f'%sp)
