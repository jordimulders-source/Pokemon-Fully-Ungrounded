"""Tekent de delen van de wolkenschaduw voor WEATHER_SUNNY_CLOUDS: graphics/weather/cloud.png (64x1024: zestien delen van 64x64, van klein naar groot).
De game zet er bij elke wolk een paar willekeurig bij elkaar (src/field_weather_effect.c). Kleur 9 = zwart in gFogPalette, hetzelfde palet als
de schaduw onder personages. AANTAL en KLEIN moeten gelijk zijn aan CLOUD_PARTS en CLOUD_PARTS_SMALL in de code."""
import os, numpy as np
from PIL import Image
R=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
BAYER=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
def ruis(rng,h,w,stap):
    g=rng.random((h//stap+3,w//stap+3)); y=np.arange(h)/stap; x=np.arange(w)/stap; a=y.astype(int); b=x.astype(int); s=lambda t:t*t*(3-2*t); u=s(y-a)[:,None]; v=s(x-b)[None]
    return (g[a][:,b]*(1-v)+g[a][:,b+1]*v)*(1-u)+(g[a+1][:,b]*(1-v)+g[a+1][:,b+1]*v)*u
AANTAL, KLEIN = 16, 5
def deel(k):
    rng=np.random.default_rng(100+k); yy,xx=np.mgrid[0:64,0:64]; klein=k<KLEIN
    rx=rng.uniform(17,23) if klein else rng.uniform(27,31); ry=rx*rng.uniform(.55,.8) if klein else rng.uniform(16,23)
    # bolle randen: een vereniging van cirkels rond een kern, met een beetje ruis en een gerasterde rand
    f=1-np.sqrt(((xx-31.5)/(rx*.72))**2+((yy-31.5)/(ry*.72))**2)
    f=f*min(rx,ry)*.72
    for t in np.linspace(0,2*np.pi,9 if klein else 12,endpoint=False)+rng.uniform(-.25,.25,9 if klein else 12):
        q=rng.uniform(.24,.55)*ry; u=rng.uniform(.72,1.1)
        f=np.maximum(f,q-np.hypot(xx-31.5-np.cos(t)*(rx-q)*u,yy-31.5-np.sin(t)*(ry-q)*u))
    f+=(ruis(rng,64,64,7)-.5)*3+(BAYER[yy%4,xx%4]-.5)*1.6
    m=f>0
    m&=np.hypot(xx-31.5,yy-31.5)<31                     # nooit een rechte snijrand
    return m
if __name__=='__main__':
    a=np.where(np.vstack([deel(k) for k in range(AANTAL)]),9,0).astype(np.uint8)
    im=Image.fromarray(a,'P'); pal=[]
    for l in open(R+'/graphics/weather/fog.pal').read().split('\n')[3:19]: pal+=[int(v) for v in l.split()]
    im.putpalette(pal); im.save(R+'/graphics/weather/cloud.png',bits=4)
