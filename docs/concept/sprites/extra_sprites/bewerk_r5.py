#!/usr/bin/env python3
"""Reparaties aan de tien beelden uit de balie van 31 dec (ochtend): Wagogogons wielen, Regiaqua's stippen, Bootoo's stronk, Bibuilders dubbele potloodeind. r5/<naam>.png -> r5/<naam>_c.png + gif."""
import math,numpy as np
from PIL import Image
def lees(n): return np.array(Image.open(f'r5/{n}.png').convert('RGBA'))
def gif(n,F,ms,k=4,bg=(150,150,165)):
    L=[]
    for f in F:
        im=Image.fromarray(f); v=Image.new('RGBA',im.size,bg+(255,)); v.alpha_composite(im); L.append(v.resize((im.width*k,im.height*k),0).convert('RGB'))
    L[0].save(f'r5/{n}.gif',save_all=True,append_images=L[1:],duration=ms,loop=0)
def wit_weg(a,g=228): a[a[...,:3].min(-1)>g]=0; return a
# Wagogogon: geen spaakwielen maar spookgas zoals op zijn front: een golf gas onder de bak met de wielen als krullen erin, uitlopend in een sliert naar achteren (Jordi, 31 dec)
a=wit_weg(lees('wagogogon_wagon_r2')); F=[a[y:y+96,x:x+128].copy() for y in (0,96) for x in (0,128)]
O,D,M,L,T=[c+(255,) for c in ((41,32,24),(70,126,75),(97,172,106),(114,215,121),(156,240,141))]; WX=(40,88); WY=82
def golf(x,k,f=1): return math.sin(2*math.pi*(x/24*f-k/4))
for k,f in enumerate(F):
    f[78:,:][f[78:,:,1].astype(int)-f[78:,:,0]>20]=0                     # oude wielen en druppel onder de bak
    for cx in (39.5,88.7):                                               # resten van de velg voor de bak: chassis
        for y in range(71,82):
            for x in range(int(cx)-12,int(cx)+13):
                if math.hypot(x+.5-cx,y+.5-82.5)<11.2 and (f[y,x,3]==0 or int(f[y,x,1])-int(f[y,x,0])>20): f[y,x]=(54,49,34,255)
    g=np.zeros((96,128),int)
    for x in range(22,124):
        u=(x-22)/103; bo=80-max(0,(33-x)/11)**1.4*5+golf(x,k)*.8+max(0,u-.72)*16; on=92-9*max(0,(38-x)/16)**1.7-max(0,u-.55)**1.2*20+golf(x,k,1.5)*1.1
        for y in range(max(0,round(bo)),min(95,round(on)+1)):
            r=(y-bo)/max(1,on-bo); s=math.sin(2*math.pi*((x-k*8)/32+((y*5)%7)/7)); g[y,x]=3 if (y%3==0 and s>.25) else 1 if (r>.8 and x<74) else 2
    for cx in WX:
        for y in range(WY-10,WY+11):
            for x in range(cx-10,cx+12):
                dx,dy=x+.5-cx,(y+.5-WY); r=math.hypot(dx,dy); h=(math.atan2(-dy,dx)-math.pi/2*k)/(2*math.pi)
                if r>9.6: continue
                v=(r/6.2+h)%1                                          # een arm die naar binnen krult; een kwartslag per beeld
                t=(3 if v<.55 else 1) if r<8.6 else 1
                if dx+dy>5 and r>6: t=2 if v>=.55 or r>8.6 else 3          # rechtsonder lost de krul op in het gas
                g[y,x]=t
                if g[y,x]==3 and r>5.5 and dx+dy<-6: g[y,x]=4
    for x in range(28,104):                                              # kiertjes tussen bak en gas
        t=np.where(g[:,x]>0)[0].min()
        for y in range(t-1,t-9,-1):
            if f[y,x,3] and not (f[y,x,0]>90 and y>79): break
            f[y,x]=O
    for y in range(1,95):
        for x in range(1,127):
            if g[y,x]: f[y,x]=(0,D,M,L,T)[g[y,x]]
            elif f[y,x,3]==0 and g[y-1,x]: f[y,x]=O                    # donkere rand onder het gas, zoals op de front
W=Image.new('RGBA',(512,96))
for i,f in enumerate(F): W.paste(Image.fromarray(f),(i*128,0))
W.save('r5/wagogogon_wagon_r2_c.png'); gif('wagogogon_wagon_r2_c',F,110)
# Bootoo: stronk in de bleke tinten van zijn eigen veren
b=lees('bootoo_tak'); ys,xs=np.where(b[...,3]>0); T=np.array([(36,32,56),(98,94,112),(150,146,150),(190,186,176),(226,220,204)])
p=b[...,:3].astype(int); st=(b[...,3]>0)&(p[...,0]-p[...,2]>12)&(np.arange(b.shape[0])[:,None]>56)&(p.sum(-1)<560)
l=p.sum(-1); q=np.clip(((l-190)/75).astype(int)+1,0,4); b[st,:3]=T[q[st]]; Image.fromarray(b).save('r5/bootoo_tak_c.png')
if __name__=='__main__':
    print('stronkpixels',st.sum())
# Regiaqua: zeven stippen zoals op zijn front (1-4-2) in plaats van zes
r=lees('regiaqua_kolk'); p=r[...,:3].astype(int); c=(p[...,1]>180)&(p[...,0]<120)&(p[...,2]>160)&(np.arange(r.shape[1])>96); ys,xs=np.where(c)
c=(p[...,1]>150)&(abs(np.arange(r.shape[1])-np.median(xs))<8)&(abs(np.arange(r.shape[0])[:,None]-np.median(ys))<7); ys,xs=np.where(c); kl=r[ys[0],xs[0]].copy(); x0,y0=int(round(xs.mean())),int(ys.min()); r[c]=(13,32,46,255)
for dx,dy in ((0,0),(-5,3),(-2,3),(1,3),(4,3),(-2,7),(2,7)): r[y0+dy:y0+dy+2,x0+dx:x0+dx+2]=kl
Image.fromarray(r).save('r5/regiaqua_kolk_c.png')
# Wagogogon, bak recht van opzij (Jordi, 31 dec: "het perspectief van de mijnkart klopt niet"): Gemini nam de schuine bak van de front over (lichte voorkant links, zijkant die wegloopt) boven wielen en haken die recht van opzij staan
RAND=[(18,44),(48,44),(60,47),(75,50),(90,54),(97,57),(110,56)]; TOP=44
rand=np.interp(np.arange(128),*zip(*RAND)); w=np.array(Image.open('r5/wagogogon_wagon_r2_c.png')); w=[w[:,i*128:i*128+128].copy() for i in range(4)]
gr=lambda q:(q[...,3]>0)&(q[...,1].astype(int)-q[...,0]>20)
LB,MB,DB,GB=[np.array(c+(255,)) for c in ((160,132,106),(118,90,67),(54,49,34),(78,74,68))]
def dicht(q,c): return np.abs(q[...,:3].astype(int)-c[:3]).max(-1)<16
bron=w[0]; bak=np.zeros((96,128,4),'uint8'); ONDER=78
for x in range(19,109):
    kol=bron[:,x]; k=[y for y in range(int(rand[x])-3,int(rand[x])+5) if kol[y,3] and not gr(kol[y:y+1])[0]]
    if not k and not 30<=x<=48: continue
    t=44 if 30<=x<=48 else k[0]
    for y in range(TOP,ONDER+1): bak[y,x]=kol[min(ONDER,t+int((y-TOP)*(ONDER-t+1)/(ONDER-TOP+1)))]
hand=np.zeros((96,128),bool)
for y in range(38,51):
    for x in range(30,49): hand[y,x]=gr(bron[y:y+1,x:x+1])[0,0] and y<50
for y in range(TOP,51):                                                     # onder de hand gewoon plaat
    for x in range(30,49):
        if hand[y,x]: bak[y,x]=MB if y>TOP else DB
# de lichte voorkant wordt een gewone zijkant: zelfde roest, met lichte plekken verspreid over de hele lengte
li=dicht(bak,LB)&(bak[...,3]>0); mi=dicht(bak,MB)&(bak[...,3]>0); X=np.arange(128)[None]; Y=np.arange(96)[:,None]
bak[li&~((X>24)&(X<38)&(Y>50)&(Y<56))&~(Y==TOP+1)]=MB
for x0,y0,x1,y1 in ((70,47,82,52),(92,49,103,55),(54,60,62,64)):
    m=mi&(X>=x0+(Y-y0)%2)&(X<=x1-(Y//2)%2)&(Y>=y0)&(Y<=y1); bak[m]=LB
bak[(bak[...,3]>0)&(Y==TOP)]=DB
for x0,x1,h in ((19,23,1),(52,55,1),(66,71,2),(71,74,1),(84,88,1),(93,99,2),(99,102,1)):   # gescheurde rand: happen op beide helften, de rand zelf blijft waterpas
    bak[TOP:TOP+h,x0:x1]=0; bak[TOP+h,x0:x1]=DB
nieuw=[]
for f in w:
    n=np.zeros_like(f); g=gr(f); spook=(f[...,3]>0)&(Y<=rand[None]+(-1))&(Y<60)
    st=(X>76)&(Y>40)&(X<104)&(Y<58)&g; ys,xs=np.where(st&(Y<rand[None]+1))
    spook&=~st; n[spook]=f[spook]                                              # zijn staart zit nu in de bak
    m=bak[...,3]>0; n[m]=bak[m]; h=hand&gr(f); n[h]=f[h]
    laag=(Y>=66)&(f[...,3]>0)&((Y>ONDER)|~m|((g)&(Y>=71)&((abs(X-40)<11)|(abs(X-88)<11)|(Y>=78)))); n[laag]=f[laag]; nieuw.append(n)
W=Image.new('RGBA',(512,96))
for i,f in enumerate(nieuw): W.paste(Image.fromarray(f),(i*128,0))
W.save('r5/wagogogon_wagon_r2_d.png'); gif('wagogogon_wagon_r2_d',nieuw,110)
