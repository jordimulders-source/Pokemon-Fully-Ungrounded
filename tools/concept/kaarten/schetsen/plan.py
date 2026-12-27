"""Plattegronden in cellen + bereikbaarheid (voorstel Claude). python3 plan.py <spoortunnel|spooktunnel|zwammenrijk>
Cellen: '#' rots, '.' vloer, '^' hoge vloer, 'S' trap, 'v' richel (alleen naar het zuiden), 'O' los blok (kristal, zwam, zuil), 'D' diepte/water, '-' spoor, 'k' klif"""
import math,random,sys
from collections import deque
from PIL import Image,ImageDraw,ImageFont
F=lambda n,b=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),n)
C=14
class Plan:
    def __init__(s,naam,W,H,titel): s.naam,s.W,s.H,s.titel=naam,W,H,titel; s.g=[['#']*W for _ in range(H)]; s.zone=[[0]*W for _ in range(H)]; s.trap=[]; s.items=[]; s.verb=[]; s.trainers=[]; s.npc=[]; s.poke=[]; s.label=[]; s.hendel=[]; s.start=s.eind=None; s.beschermd=set(); s.richel=False; assert (W+15)*(H+14)<=10240,(W+15)*(H+14)
    def zet(s,x,y,c,z=None,op=None):
        if 1<=x<s.W-1 and 0<=y<s.H and (op is None or s.g[y][x] in op): s.g[y][x]=c; (z is not None) and s.zone[y].__setitem__(x,z)
    def vlek(s,cx,cy,rx,ry,seed=0,c='.',z=None,ruw=.2,op=None):
        r=random.Random(seed*7+int(cx)*31+int(cy)); f=[(r.uniform(.4,1)*ruw/(k**.6),k,r.uniform(0,6.3)) for k in (2,3,4,5,7)]
        for y in range(int(cy-ry*1.6),int(cy+ry*1.6)+1):
            for x in range(int(cx-rx*1.6),int(cx+rx*1.6)+1):
                dx,dy=(x-cx)/rx,(y-cy)/ry; a=math.atan2(dy,dx); q=1+sum(h*math.sin(k*a+p) for h,k,p in f)
                if math.hypot(dx,dy)<=q and 2<=y<s.H-2 and 2<=x<s.W-2: s.zet(x,y,c,z,op)
    def gang(s,pts,b=2,c='.',z=None,op='#',seed=1):
        r=random.Random(seed)
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
            n=max(abs(x1-x0),abs(y1-y0),1)
            for i in range(n+1):
                x=round(x0+(x1-x0)*i/n); y=round(y0+(y1-y0)*i/n); w=b+(r.random()<.22)
                for a in range(w):
                    for q in range(w): s.zet(x+a,y+q,c,z,op)
    def recht(s,x0,y0,x1,y1,c,z=None,op=None): [s.zet(x,y,c,z,op) for y in range(y0,y1+1) for x in range(x0,x1+1)]
    def glad(s,grens=()):
        """wand is minstens 3 cellen hoog (kruin + 2 rijen wand): dunnere stukken worden vloer; losse rotspuntjes ook"""
        for _ in range(6):
            n=0
            for x in range(s.W):
                y=0
                while y<s.H:
                    if s.g[y][x]!='#': y+=1; continue
                    y0=y
                    while y<s.H and s.g[y][x]=='#': y+=1
                    if y0>0 and y<s.H and y-y0<3 and s.g[y0-1][x] in '.' and s.g[y][x] in '.' and not any((x,q) in s.beschermd for q in range(y0,y)):
                        for q in range(y0,y): s.g[q][x]='.'; s.zone[q][x]=s.zone[y0-1][x]
                        n+=1
            for y in range(1,s.H-1):
                for x in range(1,s.W-1):
                    if s.g[y][x]=='#' and s.g[y][x-1]=='.' and s.g[y][x+1]=='.' and (x,y) not in s.beschermd: s.g[y][x]='.'; s.zone[y][x]=s.zone[y][x-1]; n+=1
            if not n: return
    def kliffen(s):
        for y in range(1,s.H):
            for x in range(s.W):
                if s.g[y-1][x]=='^' and s.g[y][x]=='.': s.g[y][x]='k'
    def blokken(s,cx,cy,rx,ry,n,seed,mid=(),dicht=False):
        """losse blokken (kristal/zwam) waar je omheen kunt; dicht = grillige bosjes die een doolhof maken"""
        r=random.Random(seed); pl=[]
        if dicht:
            for _ in range(4000):
                if len(pl)>=n: break
                x,y=int(cx+r.uniform(-rx,rx)),int(cy+r.uniform(-ry,ry)); vorm={(x+i,y+j) for i in range(2) for j in range(2)}
                for _ in range(r.randint(1,4)):
                    a,b=r.choice(sorted(vorm)); a+=r.choice((-2,-1,1,2)); b+=r.choice((-1,0,1)); vorm|={(a+i,b+j) for i in range(2) for j in range(2)}
                rand={(a+i,b+j) for a,b in vorm for i in (-2,-1,0,1,2) for j in (-2,-1,0,1,2)}
                if any(not(0<=a<s.W and 0<=b<s.H and s.g[b][a]=='.') for a,b in rand): continue
                if any(abs(a-c)<3 and abs(b-d)<3 for a,b in vorm for c,d in mid): continue
                pl.append(vorm)
                for a,b in vorm: s.g[b][a]='O'
            return len(pl)
        for _ in range(3000):
            if len(pl)>=n: break
            b,h=r.choice([(3,2),(2,2),(4,2),(2,3),(3,3),(5,2)]); x=int(cx+r.uniform(-rx,rx)); y=int(cy+r.uniform(-ry,ry))
            if any(not(0<=x+i<s.W and 0<=y+j<s.H and s.g[y+j][x+i]=='.') for i in range(-2,b+2) for j in range(-2,h+2)): continue
            if any(abs(x-a)<b+5 and abs(y-q)<h+4 for a,q in list(s.trap_pl())+list(mid)): continue
            pl.append((x,y))
            for i in range(b):
                for j in range(h):
                    if not(b>3 and i in(0,b-1) and j==0 and r.random()<.5): s.g[y+j][x+i]='O'
        return len(pl)
    def trap_pl(s): return [p for t in s.trap for p in t[:2]]
    # ---- lopen
    def vrij(s,x,y): return 0<=x<s.W and 0<=y<s.H and s.g[y][x] in '.^Sv='
    def mag(s,a,b):
        A,B=s.g[a[1]][a[0]],s.g[b[1]][b[0]]
        if B=='v': return b[1]>a[1]
        if A=='v': return b[1]>a[1]
        return not(A!=B and set((A,B))=={'.','^'})
    def loop(s,st,open_=lambda a,b:True,extra=()):
        st=[st] if isinstance(st,tuple) else st; D={p:0 for p in st if s.vrij(*p)}; q=deque(D); T={}
        for a,b,*_ in s.trap: T.setdefault(a,[]).append(b); T.setdefault(b,[]).append(a)
        while q:
            p=q.popleft(); x,y=p; bu=[(x+a,y+b) for a,b in ((0,1),(0,-1),(1,0),(-1,0))]
            for n in bu:
                if n not in D and s.vrij(*n) and s.mag(p,n) and open_(p,n): D[n]=D[p]+1; q.append(n)
            for n in T.get(p,[]):
                if n not in D: D[n]=D[p]+1; q.append(n)
        return D
    # ---- tekenen
    KL={'#':(58,50,60),'.':(214,190,150),'^':(238,222,190),'S':(170,120,70),'v':(196,160,110),'O':(120,170,200),'D':(22,18,34),'-':(22,18,34),'k':(140,104,76)}
    ZT={}
    def teken(s,g=None,kop=None,scherm=None,extra=None):
        g=g or s.g; W,H=s.W,s.H; im=Image.new('RGB',(W*C,H*C+26),(250,248,244)); d=ImageDraw.Draw(im); O=26; d.text((6,4),kop or s.titel,font=F(15),fill=(30,20,40))
        for y in range(H):
            for x in range(W):
                c=g[y][x]; k=s.KL[c]; R=(x*C,y*C+O,x*C+C-1,y*C+O+C-1)
                if c in '.^' and s.zone[y][x] in s.ZT: t=s.ZT[s.zone[y][x]]; k=t if c=='.' else tuple(min(255,q+34) for q in t)
                if c=='#' and ((y+1<H and g[y+1][x] in '.Sv^=T') or (y+2<H and g[y+2][x] in '.Sv^=T')): k=(122,100,92) if g[min(H-1,y+1)][x] in '.Sv^=T' else (150,126,112)      # wand (2 rijen)
                d.rectangle(R,fill=k)
                if c in '.^': d.point((R[0]+(x*5+y*3)%C,R[1]+(x*3+y*7)%C),fill=tuple(int(q*.8) for q in k))
                if c=='S': [d.line((R[0]+1,R[1]+i,R[2]-1,R[1]+i),fill=(235,205,160)) for i in (2,6,10)]
                if c=='v': d.line((R[0],R[3]-3,R[2],R[3]-3),fill=(90,60,40),width=3)
                if c=='O': d.rectangle((R[0],R[1]+C//2,R[2],R[3]),fill=tuple(int(q*.7) for q in k))
                if c=='D' and (x*3+y*5)%7==0: d.point((R[0]+6,R[1]+6),fill=(80,70,110))
        if extra: extra(d,O)
        ic=lambda x,y:(x*C+C//2,y*C+C//2+O)
        for n,t in enumerate(s.trap):
            for j,p in enumerate(t[:2]):
                X,Y=ic(*p); d.ellipse((X-9,Y-9,X+9,Y+9),fill=(30,20,20),outline=(255,200,90),width=2); d.text((X,Y),chr(97+n),font=F(12),fill=(255,220,130),anchor='mm')
        for x,y in s.items: X,Y=ic(x,y); d.ellipse((X-6,Y-6,X+6,Y+6),fill=(255,255,255),outline=(20,20,20),width=1); d.pieslice((X-6,Y-6,X+6,Y+6),180,360,fill=(214,50,50),outline=(20,20,20))
        for x,y in s.verb: X,Y=ic(x,y); d.line((X-5,Y-5,X+5,Y+5),fill=(200,30,140),width=3); d.line((X-5,Y+5,X+5,Y-5),fill=(200,30,140),width=3)
        for x,y,r in s.trainers:
            X,Y=ic(x,y); dx,dy=dict(N=(0,-1),Z=(0,1),W=(-1,0),O=(1,0))[r]; d.line((X,Y,X+dx*3*C,Y+dy*3*C),fill=(220,60,40),width=2); d.ellipse((X-7,Y-7,X+7,Y+7),fill=(220,60,40),outline=(255,255,255),width=2)
        for x,y in s.npc: X,Y=ic(x,y); d.ellipse((X-7,Y-7,X+7,Y+7),fill=(40,120,210),outline=(255,255,255),width=2)
        for x,y in s.poke: X,Y=ic(x,y); d.polygon([(X,Y-11),(X+11,Y),(X,Y+11),(X-11,Y)],fill=(130,60,190),outline=(255,255,255))
        for x,y,t in s.hendel: X,Y=ic(x,y); d.rectangle((X-7,Y-7,X+7,Y+7),fill=(250,210,50),outline=(60,40,0),width=2); d.text((X,Y),t,font=F(11),fill=(60,30,0),anchor='mm')
        for p,t in ((s.start,'IN'),(s.eind,'UIT')):
            X,Y=ic(*p); d.rectangle((X-17,Y-9,X+17,Y+9),fill=(30,130,60)); d.text((X,Y),t,font=F(12),fill=(255,255,255),anchor='mm')
        if scherm: x,y=scherm; d.rectangle((x*C,y*C+O,(x+15)*C,(y+10)*C+O),outline=(255,255,255),width=3); d.text((x*C+5,y*C+O+3),'1 scherm (15×10)',font=F(11),fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0))
        for x,y,t in s.label: d.multiline_text((x*C,y*C+O),t,font=F(13),fill=(255,255,255),stroke_width=3,stroke_fill=(40,26,50),anchor='mm',align='center')
        return im
    def leg(s,ims,regels,uit):
        W=max(i.width for i in ims); h=sum(i.height for i in ims)+30+18*len(regels); im=Image.new('RGB',(W,h),(250,248,244)); y=0
        for i in ims: im.paste(i,(0,y)); y+=i.height
        d=ImageDraw.Draw(im); x=8; Y=y+8
        def vak(k,t,f=None):
            nonlocal x; d.rectangle((x,Y,x+12,Y+12),fill=k,outline=(0,0,0)); d.text((x+17,Y-1),t,font=F(12,False),fill=(20,20,20)); x+=26+d.textlength(t,font=F(12,False))
        for k,t in s.legenda: vak(k,t)
        for i,r in enumerate(regels): d.text((8,Y+20+18*i),r,font=F(12,False),fill=(20,20,20))
        im.save(uit)
LEG=[((220,60,40),'trainer (streep = kijkrichting)'),((40,120,210),'mens'),((130,60,190),'Pokémon op de kaart'),((255,255,255),'bal = item'),((200,30,140),'kruis = verborgen item'),((30,20,20),'a-a, b-b = ladder'),((250,210,50),'hendel/lamp')]
def toestanden(P,start,acties,wereld):
    """alle (gebied, stand); wereld(st) -> open_-functie; geeft bereikbare cellen, kortste aantal handelingen per cel en of uitgang altijd haalbaar blijft"""
    cache={}
    def geb(p,st):
        if (p,st) not in cache:
            z=frozenset(P.loop(p,wereld(st))); 
            if not P.richel:                                       # zonder richels is een gebied vanaf elke cel gelijk
                for q in z: cache[q,st]=z
            cache[p,st]=z
        return cache[p,st]
    van={(start,st0(P)):0}; q=deque(van); terug={}; cel={}
    while q:
        n=q.popleft(); z=geb(*n); 
        for c in z: cel.setdefault(c,van[n])
        for p,st in acties(z,n[1]):
            m=(p,st); terug.setdefault(m,set()).add(n)
            if m not in van: van[m]=van[n]+1; q.append(m)
    goed={n for n in van if P.eind in geb(*n)}; st=list(goed)
    while st:
        for a in terug.get(st.pop(),()):
            if a not in goed: goed.add(a); st.append(a)
    return cel,len(van),len(van)-len(goed)
st0=lambda P:getattr(P,'st0',0)
def rapport(P,cel,n,vast):
    print(f'{P.naam}: {P.W}x{P.H}, {n} standen, vastlopers {vast}, uitgang na {cel.get(P.eind)} handelingen')
    lp=sum(P.vrij(x,y) for y in range(P.H) for x in range(P.W)); print('  beloopbaar',lp,'bereikbaar',len(cel),'onbereikbaar',[(x,y) for y in range(P.H) for x in range(P.W) if P.vrij(x,y) and (x,y) not in cel][:12])
    nb=lambda x,y:any((x+a,y+b) in cel for a,b in ((0,0),(0,1),(0,-1),(1,0),(-1,0)))
    for soort,l in (('items',P.items),('verborgen',P.verb),('trainers',P.trainers),('mensen',P.npc),('pokemon',P.poke),('hendels',P.hendel)):
        f=[q for q in l if not nb(*q[:2])]; los=[q for q in l if P.g[q[1]][q[0]] in '#Dk-O' and soort!='hendels']; print('  ',soort,len(l),'handelingen',[min(cel.get((q[0]+a,q[1]+b),99) for a,b in ((0,0),(0,1),(0,-1),(1,0),(-1,0))) for q in l],'ONBEREIKBAAR '+str(f) if f else '','IN DE ROTS '+str(los) if los else '')
    dun=[(x,y) for x in range(P.W) for y in range(1,P.H-3) if P.g[y-1][x] in '.' and P.g[y][x]=='#' and (P.g[y+1][x]=='.' or P.g[y+2][x]=='.')]; print('   te dunne wand:',dun[:10])
