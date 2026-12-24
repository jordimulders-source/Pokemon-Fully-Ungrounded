"""Voeten en pasjes van Emerald (Man 1, frames 0-8) onder het Gemini-lijf. loop.py <48x32> <144x32>. Kleuren: 1 wit, 3 en 4 donker."""
import sys, numpy as np
from PIL import Image
K=dict(wit=1,donker=3,zwart=4)
bron=Image.open(sys.argv[1]); g=np.array(bron); P=bron.getpalette()
E=np.array(Image.open('graphics/object_events/pics/people/man_1.png'))%16
# donkerste twee kleuren en wit uit het palet halen
lum=[(sum(P[3*i:3*i+3]),i) for i in sorted(set(g.flatten())-{0})]; lum.sort(); Z,DK,WT=lum[0][1],lum[1][1],lum[-1][1]
r=lambda s:[{'.':0,'z':Z,'d':DK,'w':WT}[c] for c in s]
uit=np.zeros((32,144),'uint8'); F=[g[:,k*16:k*16+16].copy() for k in range(3)]
# stilstaan: lijf t/m rij 26, daaronder de beenvorm van Man 1 (10 breed)
for f in F[:2]:
    for y,s in zip(range(27,31),('...zddwwwwddz...','...zdwwzzwwdz...','...zdddzzdddz...','....zzz..zzz....')): f[y]=r(s)
for y,s in zip(range(27,31),('.....zdddddz....','.....zwwwwz.....','....zdddddz.....','.....zzzzz......')): F[2][y]=r(s)
for k in range(3): uit[:,k*16:k*16+16]=F[k]
def been(t,y0):
    """beenvorm van Man 1 vanaf rij y0 in onze kleuren"""
    o=np.zeros((32,16),'uint8'); kaart={0xD:Z,9:WT,0xA:DK,3:DK,2:DK,4:DK,0xC:DK}
    for y in range(y0,32):
        for x in range(16):
            v=t[y,x]
            if v: o[y,x]=kaart.get(v,DK)
    return o
for k in range(3,9):
    t=E[:,k*16:k*16+16]; b=F[(k-3)//2]; o=np.zeros((32,16),'uint8'); o[11:28]=b[10:27]      # lijf 1 px lager
    if k<7:
        vormen=('....zdwwwwddz...','....zwwwddz.....','....zdddz.......','.....zzz........')
        for y,s in zip(range(28,32),vormen): o[y]=r(s)
        # armen: links 1 px omhoog, rechts naar binnen en 1 px lager
        arm=o[22:28,1:4].copy(); o[27,1:3]=0; o[22:27,1:3]=np.where(arm[1:,:2]>0,arm[1:,:2],o[22:27,1:3]); o[27,3]=Z
        re=o[23:27,12:15].copy(); o[23:28,13:15]=0; o[24:28,11:14]=re; o[28,11:13]=(DK,Z); 
        o[23,12:14]=(re[0,0],Z)
        if (k-3)%2: o=o[:,::-1].copy(); 
        if (k-3)%2 and k==4: o[11:22]=np.vstack([np.zeros((0,16),'uint8'),b[10:21]])                # hoofd niet spiegelen
        if (k-3)%2 and k==6: o[11:22]=b[10:21]
    else:
        q=been(t,27); o=np.where(o>0,o,q)
    uit[:,k*16:k*16+16]=o
im=Image.fromarray(uit,'P'); im.putpalette(P); im.save(sys.argv[2],transparency=0)
for v,n in enumerate(('voor','achter','opzij')): print(n,[int((uit[y,v*16:v*16+16]>0).sum()) for y in (28,29,30)])
