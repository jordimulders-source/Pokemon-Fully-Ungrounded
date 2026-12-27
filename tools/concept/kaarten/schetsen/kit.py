"""Schetsgereedschap: terrein in cellen, uitgehakt uit een dichte massa met slingers en vlekken; controle met BFS (richels zijn eenrichting)."""
import math,random,heapq,numpy as np
from collections import deque
from PIL import Image,ImageDraw,ImageFont
import os; DOC=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../../../docs/concept/kaarten/vergelijking')+'/'
MASSA,VLOER,PAD,GRAS,WATER,BRUG,TRAP,RZ,RO,RW,RN,BLOK=range(12)
RICH={RZ:(0,1),RO:(1,0),RW:(-1,0),RN:(0,-1)}
def spline(p,n=10):
    q=[p[0]]+list(p)+[p[-1]]; o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=map(np.array,(q[i-1],q[i],q[i+1],q[i+2]))
        for k in range(n):
            t=k/n; o.append(tuple(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3)))
    return o+[tuple(map(float,p[-1]))]
class K:
    def __init__(s,W,H,seed=1): s.W,s.H=W,H; s.t=np.zeros((H,W),int); s.zone=np.zeros((H,W),int); s.r=random.Random(seed); s.tr=[]; s.it=[]; s.uit={}; s.lab=[]; s.nr=np.random.default_rng(seed); z=s.nr.random((H//3+3,W//3+3)); s.ruis=np.array(Image.fromarray((z*255).astype(np.uint8)).resize((W+6,H+6),Image.BICUBIC))[:H,:W]/255.-.5
    def slinger(s,p,w,soort=VLOER,op=None,ruw=1.2,zone=None):
        """strook langs punten; w = breedte (getal of lijst per punt)"""
        q=spline(p); w=[w]*len(p) if not isinstance(w,(list,tuple)) else w; n=len(q); yy,xx=np.mgrid[0:s.H,0:s.W]; m=np.zeros((s.H,s.W),bool)
        for i,(x,y) in enumerate(q):
            u=i/max(1,n-1)*(len(p)-1); j=min(int(u),len(p)-2); R=(w[j]+(w[j+1]-w[j])*(u-j))/2
            m|=np.hypot(xx-x,(yy-y))+s.ruis*ruw<=R
        return s.zet(m,soort,op,zone)
    def vlek(s,cx,cy,a,b,soort=VLOER,op=None,ruw=.5,zone=None):
        yy,xx=np.mgrid[0:s.H,0:s.W]; return s.zet(((xx-cx)/a)**2+((yy-cy)/b)**2+s.ruis*ruw<=1,soort,op,zone)
    def zet(s,m,soort,op=None,zone=None):
        if op is not None: m=m&np.isin(s.t,op)
        s.t[m]=soort
        if zone is not None: s.zone[m]=zone
        return m
    def richel(s,x0,x1,y,d=RZ,vrij=2):
        """horizontale rand (Z/N) van x0..x1 op rij y; grond ervoor en erna wordt vrijgemaakt"""
        dy=RICH[d][1]
        for x in range(x0,x1+1):
            for k in range(-vrij,vrij+1):
                if k and s.t[y+k,x] in(MASSA,BLOK): s.t[y+k,x]=VLOER
            s.t[y,x]=d
    def richelv(s,x,y0,y1,d=RO,vrij=2):
        for y in range(y0,y1+1):
            for k in range(-vrij,vrij+1):
                if k and s.t[y,x+k] in(MASSA,BLOK): s.t[y,x+k]=VLOER
            s.t[y,x]=d
    def rij(s,x0,y0,x1,y1,soort): s.t[y0:y1+1,x0:x1+1]=soort
    def trainer(s,x,y,kant,zicht=4,n=''): s.tr.append((x,y,kant,zicht,n))
    def item(s,x,y,verborgen=False,later=False): s.it.append((x,y,verborgen,later))
    def label(s,x,y,t): s.lab.append((x,y,t))
    # ---- controle
    def buren(s,c,surf=False):
        x,y=c
        for dx,dy in ((0,1),(0,-1),(1,0),(-1,0)):
            a,b=x+dx,y+dy
            if not(0<=a<s.W and 0<=b<s.H): continue
            if s.t[b,a] in RICH:
                if RICH[s.t[b,a]]!=(dx,dy): continue
                a+=dx; b+=dy
                if not(0<=a<s.W and 0<=b<s.H): continue
            if s.t[b,a] in (VLOER,PAD,GRAS,BRUG,TRAP) or surf and s.t[b,a]==WATER:
                if (a,b) not in s._tr: yield a,b
    def dijk(s,st,kost=None,surf=False,terug=False):
        s._tr={(q[0],q[1]) for q in s.tr}; D={}; van={}; q=[(0,0,st,None)]
        N=lambda c:s.buren(c,surf)
        if terug:
            R={}
            for y in range(s.H):
                for x in range(s.W):
                    if s.t[y,x] in(VLOER,PAD,GRAS,BRUG,TRAP) or surf and s.t[y,x]==WATER:
                        for b in s.buren((x,y),surf): R.setdefault(b,[]).append((x,y))
            N=lambda c:R.get(c,())
        while q:
            k,d,c,v=heapq.heappop(q)
            if c in D: continue
            D[c]=(k,d); van[c]=v
            for b in N(c):
                if b not in D: heapq.heappush(q,(k+(int(kost[b[1],b[0]]) if kost is not None else 0),d+1,b,c))
        return D,van
    def zicht(s):
        m=np.zeros((s.H,s.W),int)
        for x,y,k,z,_ in s.tr:
            for d in k:
                dx,dy=dict(N=(0,-1),Z=(0,1),O=(1,0),W=(-1,0))[d]
                for i in range(1,z+1):
                    a,b=x+dx*i,y+dy*i
                    if not(0<=a<s.W and 0<=b<s.H) or s.t[b,a] in(MASSA,BLOK) or s.t[b,a] in RICH: break
                    m[b,a]=1
        return m
    def keur(s,naam):
        U=s.uit; fout=0; print('==',naam,f'{s.W}x{s.H}','mapdata',(s.W+15)*(s.H+14),'trainers',len(s.tr),'items',len(s.it),'open%',round(100*np.mean(~np.isin(s.t,(MASSA,BLOK)))))
        if (s.W+15)*(s.H+14)>10240: print('  FOUT te groot'); fout+=1
        zi=s.zicht(); s._tr={(q[0],q[1]) for q in s.tr}
        for n,c in U.items():
            if s.t[c[1],c[0]] not in(VLOER,PAD,GRAS,BRUG,TRAP): print('  FOUT uitgang dicht',n,c); fout+=1
        for a in U:
            D,_=s.dijk(U[a]); G,_=s.dijk(U[a],s.t==GRAS); Z,_=s.dijk(U[a],zi)
            for b in U:
                if a==b: continue
                if U[b] not in D: print('  FOUT',a,'->',b,'onbereikbaar'); fout+=1; continue
                h=abs(U[a][0]-U[b][0])+abs(U[a][1]-U[b][1]); print(f'  {a}->{b}: {D[U[b]][1]} stappen (bocht {D[U[b]][1]/h:.1f}), minst gras {G[U[b]][0]}, zichtcellen {Z[U[b]][0]}')
        al=set()
        for a in U: al|=set(s.dijk(U[a])[0])
        uitb=set()
        for a in U: uitb|=set(s.dijk(U[a],terug=True)[0])
        vast=al-uitb
        if vast: print('  FOUT vastzitten op',len(vast),sorted(vast)[:4]); fout+=1
        D0=s.dijk(next(iter(U.values())))[0]
        for x,y,v,l in s.it:
            ok=(x,y) in al; print('  item',(x,y),'verborgen' if v else '','later' if l else '',('bereikbaar, %d stappen'%D0[x,y][1] if (x,y) in D0 else 'bereikbaar vanaf andere kant') if ok else 'NIET bereikbaar')
            if ok==l: fout+=1; print('  FOUT item klopt niet')
        for x,y,*_ in s.tr:
            if s.t[y,x] in(MASSA,BLOK,WATER) : print('  FOUT trainer staat dicht',x,y); fout+=1
            elif not any((a,b) in al for a,b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1))): print('  FOUT trainer onbereikbaar',x,y); fout+=1
        los=[(x,y) for y in range(s.H) for x in range(s.W) if s.t[y,x] in(VLOER,PAD,GRAS,BRUG,TRAP) and (x,y) not in al and (x,y) not in s._tr]; print('  losse vloer',len(los),los[:5]); print('  fouten',fout); return fout
    def loopkaart(s,a,b): 
        D,v=s.dijk(s.uit[a]); c=s.uit[b]; o=[]
        while c: o.append(c); c=v[c]
        return o
    # ---- tekenen
    def teken(s,naam,titel,kleur,P=14,loop=()):
        K=kleur; f=lambda n,b=0:ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if b else ""}.ttf',n); X0,Y0=26,44; LH=74; B=max(s.W*P+X0*2,860); im=Image.new('RGB',(B,s.H*P+Y0+LH+8),(250,250,248)); d=ImageDraw.Draw(im); r=random.Random(3)
        for y in range(s.H):
            for x in range(s.W):
                t=s.t[y,x]; z=s.zone[y,x]; q=[X0+x*P,Y0+y*P,X0+x*P+P-1,Y0+y*P+P-1]; vl=K['vloer'][z%len(K['vloer'])]; ma=K['massa'][z%len(K['massa'])] if isinstance(K['massa'],list) else K['massa']
                c={MASSA:ma,VLOER:vl,PAD:K['pad'],GRAS:K['gras'],WATER:K['water'],BRUG:(176,122,70),TRAP:(222,196,150),BLOK:K['blok']}.get(t,vl); d.rectangle(q,fill=c)
                if t==MASSA:
                    n=y+1<s.H and s.t[y+1,x]!=MASSA; n2=y+2<s.H and s.t[y+2,x]!=MASSA
                    if (n or n2) and K.get('wand'): d.rectangle(q,fill=K['wand']); d.line([q[0],q[1]+P//2,q[2],q[1]+P//2],fill=tuple(int(v*.8) for v in K['wand']))
                    elif (x+y)%2==0: d.rectangle([q[0]+4,q[1]+4,q[2]-4,q[3]-4],fill=tuple(max(0,int(v*.93)) for v in ma))
                elif t==GRAS:
                    for i in (2,7): d.line([q[0]+i,q[3]-2,q[0]+i+2,q[1]+3],fill=tuple(int(v*.7) for v in c),width=2)
                elif t==BRUG: d.line([q[0],q[1],q[2],q[1]],fill=(110,70,36))
                elif t==TRAP: d.line([q[0],q[1]+P//3,q[2],q[1]+P//3],fill=(140,110,70)); d.line([q[0],q[1]+2*P//3,q[2],q[1]+2*P//3],fill=(140,110,70))
                elif t in RICH:
                    dx,dy=RICH[t]; e=(150,60,40)
                    if dy: d.rectangle([q[0],q[1]+4,q[2],q[1]+8],fill=e)
                    else: d.rectangle([q[0]+4,q[1],q[0]+8,q[3]],fill=e)
                    if (x+y)%2: m_=(q[0]+P//2,q[1]+P//2); d.line([m_[0]-dx*5,m_[1]-dy*5,m_[0]+dx*6,m_[1]+dy*6],fill=(255,255,255),width=2)
        zi=s.zicht(); ov=Image.new('RGBA',im.size,(0,0,0,0)); do=ImageDraw.Draw(ov)
        for y,x in zip(*np.nonzero(zi)): do.rectangle([X0+x*P,Y0+y*P,X0+x*P+P-1,Y0+y*P+P-1],fill=(220,30,30,75))
        for pad,kl in loop:
            do.line([(X0+x*P+P//2,Y0+y*P+P//2) for x,y in pad],fill=kl,width=3)
        im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'); d=ImageDraw.Draw(im)
        for i in range(0,s.W,10): d.text((X0+i*P,Y0-13),str(i),font=f(10),fill=(90,90,90))
        for i in range(0,s.H,10): d.text((4,Y0+i*P),str(i),font=f(10),fill=(90,90,90))
        for x,y,k,z,n in s.tr: d.rectangle([X0+x*P,Y0+y*P,X0+x*P+P,Y0+y*P+P],fill=(210,20,30),outline=(255,255,255),width=2)
        for x,y,v,l in s.it: c=(255,80,220) if v else (255,225,40) if not l else (150,150,150); d.ellipse([X0+x*P,Y0+y*P,X0+x*P+P,Y0+y*P+P],fill=c,outline=(0,0,0),width=2)
        for n,(x,y) in s.uit.items(): d.rectangle([X0+x*P-2,Y0+y*P-2,X0+x*P+P+1,Y0+y*P+P+1],outline=(0,0,0),width=3)
        for x,y,t in s.lab:
            w=d.textlength(t,font=f(12,1)); a,b=X0+x*P,Y0+y*P; a=min(a,B-w-6); d.rectangle([a-3,b-1,a+w+3,b+15],fill=(255,255,255),outline=(60,60,60)); d.text((a,b),t,font=f(12,1),fill=(20,20,20))
        d.text((X0,8),titel+f'  ({s.W}×{s.H} cellen, scherm = 15×10)',font=f(16,1),fill=(20,20,20)); x=X0; y=s.H*P+Y0+12
        for c,t in ((K['pad'],'pad'),(K['vloer'][0],K.get('n_vloer','open grond')),(K['gras'],K.get('n_gras','wilde Pokémon')),(K['massa'][0] if isinstance(K['massa'],list) else K['massa'],K.get('n_massa','dicht')),(K['blok'],'los obstakel'),(K['water'],'water'),((176,122,70),'brug/plank'),((222,196,150),'trap'),((150,60,40),'richel (pijl = sprong)'),((210,20,30),'trainer + zicht'),((255,225,40),'item'),((255,80,220),'verborgen'),((150,150,150),'item voor later')):
            if t=='water' and not (s.t==WATER).any() or t.startswith('brug') and not (s.t==BRUG).any() or t=='item voor later' and not any(q[3] for q in s.it) or t=='pad' and not(s.t==PAD).any() or t=='los obstakel' and not (s.t==BLOK).any() or t=='trap' and not (s.t==TRAP).any(): continue
            w=d.textlength(t,font=f(12))+32
            if x+w>B-10: x=X0; y+=22
            d.rectangle([x,y,x+14,y+14],fill=c,outline=(60,60,60)); d.text((x+19,y),t,font=f(12),fill=(30,30,30)); x+=w
        im.save(DOC+f'schets_{naam}.png')
        print('  beeld',im.size)
