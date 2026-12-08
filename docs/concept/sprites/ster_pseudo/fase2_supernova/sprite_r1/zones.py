# Zones in modelcoordinaten (gemeten op het model met een raster van 25 modelpx, grid.png). Alleen indeling, geen pixels.
import numpy as np
from geo import BOL, s2m
HOOFD=[(250,240),(475,240),(475,385),(445,418),(400,428),(300,428),(250,428)]           # (x,y): kop + kin
LVLEUGEL=[(240,380),(300,395),(410,425),(418,470),(385,482),(300,475),(240,470)]       # rode onderrand linkervleugel achter de kin
RVLEUGEL=[(530,280),(820,280),(820,470),(690,482),(640,472),(590,458),(555,442),(532,400)]
def in_poly(P,y,x):   # even-odd puntin-veelhoek
    c=False; n=len(P)
    for k in range(n):
        (x1,y1),(x2,y2)=P[k],P[(k+1)%n]
        if (y1>y)!=(y2>y) and x<x1+(y-y1)*(x2-x1)/(y2-y1): c=not c
    return c
def poot(y,x):   # voorste dij (ellips) + scheen/voet eronder
    return ((y-703)/70)**2+((x-614)/54)**2<=1 or (y>740 and 590<=x<=700)
def bolzone(y,x,extra=5):
    cy,cx,r=BOL
    if np.hypot(y-cy,x-cx)>r+extra: return False
    return not(in_poly(HOOFD,y,x) or in_poly(LVLEUGEL,y,x) or in_poly(RVLEUGEL,y,x) or poot(y,x))
def sprite_bolzone():
    Z=np.zeros((64,64),bool)
    for j in range(64):
        for i in range(64):
            my,mx=s2m(j+.5,i+.5); Z[j,i]=bolzone(my,mx)
    return Z

# ---- delen (gemeten op gh.png/gw.png/grid.png, raster 20 modelpx) ----
KOP=[(280,290),(300,262),(340,246),(395,244),(425,260),(445,285),(455,320),(458,370),(440,398),(400,416),(380,421),
     (330,423),(300,419),(285,402),(272,370),(270,330),(275,300)]
RV=[(600,400),(640,365),(670,320),(700,280),(760,230),(815,198),(835,205),(915,235),(915,350),(860,400),(760,445),
    (680,472),(622,484),(598,470)]
VOLGORDE=['staart','verre poot','bol','linkervleugel','rechtervleugel','scheen','dij','kop']   # achter -> voor
def model_delen():
    """deel per modelpixel (0 = geen; 1.. = index in VOLGORDE +1; 99 = losse scherf). Poten/staart uit de segmentatie
    langs de zwarte modellijnen, kop/vleugels uit de veelhoeken, bol = de rest binnen de cirkel, linkervleugel = de rest."""
    from scipy import ndimage
    L=np.load('mlab.npy'); G=np.load('mgrp.npy'); fig=G!='.'
    st,n=ndimage.label(fig,structure=np.ones((3,3))); hoofd=np.bincount(st[fig]).argmax()
    D=np.zeros(G.shape,int); D[fig&(st!=hoofd)]=99
    dark=np.isin(L,[8,14,25,5]); m=ndimage.binary_opening(fig&~dark,iterations=1); lab,_=ndimage.label(m)
    yy,xx=np.mgrid[0:1024,0:1024]
    for naam,(y,x) in (('dij',(704,613)),('scheen',(799,669)),('verre poot',(757,457)),('staart',(654,758))):
        c=ndimage.binary_dilation(lab==lab[y,x],iterations=7)&fig&(st==hoofd); D[c&(D==0)]=VOLGORDE.index(naam)+1
    def poly(P):
        out=np.zeros(G.shape,bool); xs=[p[0] for p in P]; ys=[p[1] for p in P]
        for y in range(min(ys),max(ys)+1):
            for x in range(min(xs),max(xs)+1): out[y,x]=in_poly(P,y,x)
        return out
    cy,cx,r=BOL; inb=np.hypot(yy-cy,xx-cx)<=r+5
    kop=poly(KOP)&fig&(st==hoofd); D[kop]=VOLGORDE.index('kop')+1
    rv=poly(RV)&fig&(st==hoofd)&(D==0); D[rv]=VOLGORDE.index('rechtervleugel')+1
    lv=poly(LVLEUGEL)&fig&(st==hoofd)&(D==0); D[lv]=VOLGORDE.index('linkervleugel')+1
    rest=fig&(st==hoofd)&(D==0)
    D[rest&inb]=VOLGORDE.index('bol')+1
    D[rest&~inb&(xx<480)&(yy<470)]=VOLGORDE.index('linkervleugel')+1
    D[rest&~inb&(xx>=480)&(yy<520)]=VOLGORDE.index('rechtervleugel')+1
    rest=fig&(st==hoofd)&(D==0)   # rand buiten de cirkel: dichtstbijzijnde deel
    idx=ndimage.distance_transform_edt(D==0,return_distances=False,return_indices=True)
    D[rest]=D[idx[0],idx[1]][rest]
    return D
