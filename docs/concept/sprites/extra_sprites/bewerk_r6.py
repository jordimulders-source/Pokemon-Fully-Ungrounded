#!/usr/bin/env python3
"""Beweging en kleine reparaties voor de tweede lading van 31 dec. r6/<naam>.png -> r6/<naam>_c.png + gif."""
import math,numpy as np
from PIL import Image
def knip(p,g=228):
    a=np.array(Image.open(p).convert('RGBA')); a[a[...,:3].min(-1)>g]=0; ys,xs=np.where(a[...,3]>0); return a[ys.min():ys.max()+1,xs.min():xs.max()+1]
def groen(a): return (a[...,3]>0)&(a[...,1].astype(int)-a[...,0]>20)
def strook(n,F):
    h,w=F[0].shape[:2]; W=Image.new('RGBA',(w*len(F),h)); [W.paste(Image.fromarray(f),(i*w,0)) for i,f in enumerate(F)]; W.save(f'r6/{n}_c.png')
def hexpress():
    a=knip('r6/hexpress_trein_r3.png'); a=np.pad(a,((3,0),(0,3),(0,0))); H,B=a.shape[:2]; g=groen(a); X=np.arange(B)[None]; Y=np.arange(H)[:,None]
    los=a[...,:3].min(-1)>200; los&=~g; F=[]                               # losse lichte randpixels van de jpg
    for y,x in zip(*np.where(los&(a[...,3]>0))):
        b=a[max(0,y-1):y+2,max(0,x-1):x+2,3]
        if (b==0).sum()>=3 and x>42: a[y,x]=0
    p=a[...,:3].astype(int); beige=(a[...,3]>0)&(p[...,0]>150)&(p[...,0]>=p[...,1])&(p.sum(-1)>430)&(((X>150)&(Y<100))|(Y<27)); a[beige]=0
    g=groen(a); vuur=g&(X>150)&(Y<100); rook=g&(Y<31); W=((64.5,109,14.6),(116.3,109.2,14.6),(165.2,111,12.6))
    for k in range(4):
        f=a.copy(); laag=vuur|rook; diep=laag.copy()
        for _ in range(3): diep&=np.roll(diep,1,0)&np.roll(diep,-1,0)&np.roll(diep,1,1)&np.roll(diep,-1,1)
        f[laag&~diep]=0
        for y in range(H):
            for x in range(B):
                if x>150 and y<103: s=round(2.4*min(1,(x-150)/45)*math.sin(2*math.pi*(x/38-k/4))); sy,sx=y-s,x; bron=vuur
                elif y<31: s=round(2.6*min(1,(31-y)/16)*math.sin(2*math.pi*(y/22+k/4))); sy,sx=y,x-s; bron=rook
                else: continue
                if 0<=sy<H and 0<=sx<B and bron[sy,sx] and (g[y,x] or f[y,x,3]==0): f[y,x]=a[sy,sx]
        dicht=(f[...,3]==0)&(a[...,3]>0)&(Y>=95)&(Y<=107); f[dicht]=a[dicht]                      # kiertje tussen het bewegende en het stilstaande vuur
        for cx,cy,r in W:                                                    # acht spaken, 11,25 graden per beeld tegen de klok in: beeld 4 loopt door in beeld 1
            for y in range(int(cy-r),int(cy+r)+2):
                for x in range(int(cx-r),int(cx+r)+2):
                    dx,dy=x-cx,y-cy; q=math.hypot(dx,dy)
                    if q>r-1.6: continue
                    h=(math.atan2(-dy,dx)-math.radians(11.25*k))%(math.pi/4); s=min(h,math.pi/4-h)*q
                    f[y,x]=(62,133,95,255) if q<2.4 else (134,214,146,255) if s<.85 else (62,133,95,255) if s<1.7 else (96,150,116,255)
        F.append(f)
    strook('hexpress_trein_r3',F); return F
def skinguin():
    a=knip('r6/skinguin_skiet_r2.png',256); H=a.shape[0]; b=a.copy(); s=H-7; b[1:s]=a[:s-1]; b[0]=0; strook('skinguin_skiet_r2',[a,b])   # lijf een pixel lager, ski's blijven staan
def bibuilder():
    a=np.array(Image.open('r6/bibuilder_bouwt_r2.png').convert('RGBA')); p=a[...,:3].astype(int)
    licht=(p.min(-1)>150)&(p[...,0]-p[...,2]>35); Y,X=np.mgrid[:a.shape[0],:a.shape[1]]; m=licht&(X>=24)&(X<=33)&(Y>=12)&(Y<=18)          # bovenste deel van het potlood: donkere schors, alleen de punt licht
    a[m]=(80,62,56,255); Image.fromarray(a).save('r6/bibuilder_bouwt_r2_c.png')
if __name__=='__main__':
    F=hexpress(); skinguin(); bibuilder()
