"""Per front: welk icoonpalet (pal0-5) benadert de frontkleuren het best (gewogen naar aantal pixels,
omlijningzwart telt niet). python3 route1_palet.py front.png"""
import sys
from PIL import Image
from collections import Counter
R='/home/user/Pokemon-Fully-Ungrounded/'
def pal(k):
    L=open(R+'graphics/pokemon/icon_palettes/pal%d.pal'%k).read().split('\n'); return [tuple(int(v) for v in L[3+i].split()[:3]) for i in range(16)]
im=Image.open(sys.argv[1]); P=im.getpalette(); c=Counter(im.getdata())
cols=[(tuple(P[3*i:3*i+3]),n) for i,n in c.items() if i!=0 and sum(P[3*i:3*i+3])>90]
for k in range(6):
    pl=pal(k); tot=0; ks=[]
    for col,n in cols:
        d,j=min((sum((a-b)**2 for a,b in zip(col,pl[j]))**.5,j) for j in range(1,14))
        tot+=d*n; ks.append('%s->%d(%.0f)'%(col,j,d))
    print('pal%d gem.afstand %.1f'%(k,tot/sum(n for _,n in cols)))
    if '-v' in sys.argv: print('   '+' '.join(ks))
