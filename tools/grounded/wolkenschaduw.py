"""Tekent de wolkenschaduw voor WEATHER_SUNNY_CLOUDS: graphics/weather/cloud.png (64x128 = linker- en rechterhelft van één wolk van 128x64).
Kleur 9 = zwart in gFogPalette, hetzelfde palet als de schaduw onder personages (src/field_weather_effect.c)."""
import os, numpy as np
from PIL import Image
R=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
BAYER=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
def ruis(rng,h,w,stap):
    g=rng.random((h//stap+3,w//stap+3)); y=np.arange(h)/stap; x=np.arange(w)/stap; a=y.astype(int); b=x.astype(int); s=lambda t:t*t*(3-2*t); u=s(y-a)[:,None]; v=s(x-b)[None]
    return (g[a][:,b]*(1-v)+g[a][:,b+1]*v)*(1-u)+(g[a+1][:,b]*(1-v)+g[a+1][:,b+1]*v)*u
def wolk(seed=10):
    rng=np.random.default_rng(seed); yy,xx=np.mgrid[0:64,0:128]
    n=ruis(rng,64,128,22)*.6+ruis(rng,64,128,11)*.28+ruis(rng,64,128,5)*.12
    r=np.sqrt(((xx-63.5)/60)**2+((yy-31.5)/28)**2); f=(n-.5)*1.5+(1-r)*1.25
    m=f+(BAYER[yy%4,xx%4]-.5)*.13>.22; m[[0,-1]]=False; m[:,[0,-1]]=False
    return m
if __name__=='__main__':
    m=wolk(); a=np.where(np.vstack([m[:,:64],m[:,64:]]),9,0).astype(np.uint8)
    im=Image.fromarray(a,'P'); pal=[]
    for l in open(R+'/graphics/weather/fog.pal').read().split('\n')[3:19]: pal+=[int(v) for v in l.split()]
    im.putpalette(pal); im.save(R+'/graphics/weather/cloud.png',bits=4)
