# r5: vier reparaties uit ../keuring_r4/KEURING.md op ../r4/langpootmug.png (vorm bevroren).
import numpy as np; from PIL import Image; from scipy import ndimage as nd
R=np.array(Image.open('../r4/langpootmug.png')); A=R.copy(); L=np.load('m_lum.npy'); G=np.load('../r3/groepen.npy')
ZW,W3,H0,H1,H2,H3,W1,W2,B1,B2,B4=1,2,6,7,8,9,10,11,12,13,15
log={}
def zet(n,y,x,v):
    if A[y,x]!=v: A[y,x]=v; log[n]=log.get(n,0)+1
# 1. aders onderste vleugel: oude rechte lopen (idx 2, rij 23/25/26) -> W1 (vlak eromheen); nieuwe aders W2 in trapjes van 3-4 px
for y,x0,x1 in ((23,28,35),(25,36,42),(26,29,35)):
    for x in range(x0,x1+1):
        if A[y,x]==W3: zet('1 aders',y,x,W1)
for y,x0,x1 in ((25,28,30),(24,31,34),(23,35,38),   # ader 1: (28,25) -> (38,23), modelband rij 24 x30-37 lum 122-125
                (26,31,34),(25,35,38),(24,39,42)):   # ader 2: (31,26) -> (42,24)
    for x in range(x0,x1+1):
        if A[y,x] in (W1,W2): zet('1 aders',y,x,W2)
# 2. voorrand nabije vleugel rij 8-13, x30-50: binnenste rij idx 2 (niet aan transparant) -> W1/W2 naar model
for y in range(8,14):
    for x in range(30,51):
        if G[y,x]=='V' and A[y,x]==W3 and not any(A[y+dy,x+dx]==0 for dy,dx in((0,1),(1,0),(0,-1),(-1,0),(-1,-1),(-1,1))):
            zet('2 voorrand',y,x,W1)   # model hier 120-150, vlak eronder W1: W1 voorkomt losse W2-pixels
# 3. linker voelspriet (r3-groep W): buitenrand aan de lichtkant -> H3; binnenin tint naar modelhelderheid
for y,x in zip(*np.where(G=='W')):
    v=A[y,x]
    if v in (ZW,0): continue
    rand=any(A[y+dy,x+dx]==0 for dy,dx in((0,1),(1,0),(0,-1),(-1,0)))
    if rand: zet('3 voelspriet',y,x,H3); continue
    l=L[y,x]; zet('3 voelspriet',y,x,H0 if l>=165 else H1 if l>=118 else H2 if l>=95 else H3)
# ontkorrel alleen in de voelspriet (H-tinten, vlakjes < 3 px naar buurtint)
for rnd in range(3):
  for k in (H0,H1,H2,H3):
    lab,n=nd.label((A==k)&(G=='W'),structure=np.ones((3,3)))
    for i in range(1,n+1):
        ys,xs=np.where(lab==i)
        if len(ys)>=3: continue
        if k==H3 and all(any(A[y+dy,x+dx]==0 for dy,dx in((0,1),(1,0),(0,-1),(-1,0))) for y,x in zip(ys,xs)): continue  # selout
        nb=[A[y+dy,x+dx] for y,x in zip(ys,xs) for dy in(-1,0,1) for dx in(-1,0,1) if A[y+dy,x+dx] in (H0,H1,H2,H3) and A[y+dy,x+dx]!=k and G[y+dy,x+dx]=='W']
        if nb:
            for y,x in zip(ys,xs): zet('3 voelspriet',y,x,max(set(nb),key=nb.count))
# 4. meest rechtse nabije poot bovenstuk x37-43, y39-46: B1 links, B2 erachter, zwart alleen rechts
for y in range(39,47):
    xs=[x for x in range(37,44) if A[y,x] not in (0,) and x>=38+(y-39)*5/7-0.5]   # alleen de rechtse poot, niet de verre poot
    fill=[x for x in xs if A[y,x]!=ZW]
    for i,x in enumerate(fill): zet('4 poot',y,x,B1 if i==0 else B2)
np.save('stap.npy',A)
im=Image.fromarray(A,'P'); im.putpalette(Image.open('../r4/langpootmug.png').getpalette()); im.save('langpootmug.png',transparency=0)
import shutil; shutil.copy('../r4/normal.pal','normal.pal')
zones=np.zeros((64,64),bool); zones[21:28,26:46]=True; zones[8:14,30:51]=True; zones|=(G=='W'); zones[39:47,37:44]=True
d=A!=R
print(log); print('silhouet-diff t.o.v. r4:',int(((A>0)!=(R>0)).sum()),' buiten de zones:',int((d&~zones).sum()),' kleuren',len(set(A.ravel())))
print('   '+''.join(str(x%10) for x in range(8,50)))
for y in list(range(7,28))+list(range(38,48)): print('%2d '%y+''.join('.' if v==0 else '%x'%v for v in A[y,8:50]))
