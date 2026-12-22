from nat import *
from watervalstad import *
import watervalstad as V, sys
GG=[(200,232,136),(152,208,112),(104,176,96),(64,136,88)]
W4={14:(64,176,208),13:(120,216,232),10:(40,96,136),9:(48,128,168),8:(56,152,192),12:(152,224,240),11:(200,240,248),2:(240,248,248)}
def jr(p,c):
    q=[tuple(map(int,v)) for v in c]; q=[GG[1] if v==(115,197,164) else GG[2] if v==(65,180,131) else GG[0] if v==(164,213,197) else v for v in q]
    if p==3: q=ramp(q,{6:GG[2],7:GG[0],9:CLAY[0],10:CLAY[1],11:CLAY[2],12:CLAY[3],13:CLAY[4],14:CLAY[5]})
    if p==2: q=ramp(q,{12:GG[0],13:GG[1],14:GG[2],15:GG[3]})
    if p==4: q=ramp(q,W4)
    if p==5: q=ramp(q,{11:ROAD[0],12:ROAD[1],13:ROAD[2],14:ROAD[3]})
    return q
def jl(ms): return liftg('general','fortree_jungle',[[int(m,16) for m in r.split()] for r in ms.split('/')],jr)
def fo(ms): return liftg('general','fortree',[[int(m,16) for m in r.split()] for r in ms.split('/')],jr,keep=True)
BOOM=jl('248 249 24a/250 251 252/001 241 001'); 
def build():
    m=Map(H,W); m.fill(g1(1,jr,keep=True))
    for i,k in enumerate(M): cliffs(m,k,2,rec=jr)
    path(m,PATH,rec=jr)
    m.auto(WATER,lambda n,x,y: g1((0x180 if not n[1,0] else 0x181 if not n[1,2] else 0x189) if not n[0,1] else 0x190 if not n[1,0] else 0x192 if not n[1,2] else 0x198 if not n[0,0] else 0x19a if not n[0,2] else 0x170,jr,keep=True),clear=True)
    for y in range(H):
        for x in range(W):
            if FALL[y,x]: m.c[y][x]=list(g1(0xb3 if not FALL[y-1,x] else 0xb9,jr,keep=True).c[0][0])
    for x,y in STAIRS: stairs(m,x,y,2,2,jr)
    for a,y,b in BRIDGES:
        for x in range(a,b+1): 
            m.c[y][x]+=fo('210').c[0][0]; m.c[y+1][x]+=fo('218').c[0][0]
            if WATER[y+2,x] and WATER[y+2,x-1] and WATER[y+2,x+1]: m.c[y+2][x]=list(g1(0x171,jr,keep=True).c[0][0])
    b=lambda k:{'a':[pan(5,TERRA,WIT,BLAUW),pan(5,ROOD,OKERM,GROEN),pan(5,TERRA,ROZE,BLAUW)],'b':[pan(4,ROOD,ROZE,BLAUW),pan(4,TERRA,LICHTBL,ROOD),pan(4,BLAUW,WIT,ROOD)],'c':[pan(4,GROEN,OKERM,ROOD),pan(4,BLAUW,OKERM,TERRA)],'d':[pan(5,BLAUW,WIT,ROOD),pan(4,TERRA,OKERM,GROEN),pan(4,GROEN,WIT,ROOD)]}[k]
    n={}
    for k,x,y,w in HUIZEN:
        if k=='gym': s=gym()
        elif k=='pc': s=pc()
        elif k=='mart': s=mart_()
        else: i=n.get(k,0); n[k]=i+1; l=b(k); s=l[i%len(l)]
        m.put(s,x,y-s.h+1)
    B=bezet(); r=random.Random(5)
    free=lambda x,y,w,h: 0<=x and x+w<=W and y>=0 and y+h<=H and not B[y:y+h,x:x+w].any()
    # dicht oerwoud boven rechts en links, met woudreuzen erin
    for x0,x1,f in ((28,45,lambda x:[7,6,7,8,8,7,8,9,9,8,8,9,10,10,11,11,10,11][x-28]),(15,19,lambda x:[4,5,6,6,5][x-15]),(0,2,lambda x:[14,13,11][x])):
        for x in range(x0,x1+1):
            b=f(x)
            for y in range(b+1):
                if not B[y,x]: m.put(g1(0x0c6 if y<b else 0x016,jr),x,y); B[y,x]=True
    for x,y in ((29,2),(33,4),(37,1),(40,5),(42,1),(34,0) if 0 else (43,7)): m.put(BOOM,x,y)
    x0,y0,x1,y1=EILAND
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            t=[[0x11b,0x11c,0x11d],[0x123,0x121,0x125],[0x12b,0x12c,0x12d]][0 if y==y0 else 2 if y==y1 else 1][0 if x==x0 else 2 if x==x1 else 1]; m.c[y][x]=list(g1(t,jr,keep=True).c[0][0])
    tree(m,20,41,jr); tree(m,22,42,jr); m.put(jl('350'),21,43)
    for x,y in ((15,41),(27,39),(26,46)):
        m.put(liftg('general','petalburg',[[0x150,0x151],[0x158,0x159]],jr,keep=True),x,y,True)
    for x in range(12,17): m.c[47][x]+=fo('210').c[0][0]; m.c[48][x]+=fo('218').c[0][0]
    # schuim onder de watervallen
    a=np.zeros((H*16,W*16,4),np.uint8); FP=[(255,0,255),W4[2],W4[11],W4[12]]+[(0,0,0)]*12
    for x0,x1,y0 in ((21,24,11),(20,25,21),(18,27,32)):
        for px in range(x0*16-3,x1*16+19):
            for q,(d,am) in enumerate(((0,2),(5,1.5),(10,1))):
                h=[1,2,3,3,2,1,0,0][(px+q*3)%8]
                for j in range(-h if q==0 else 0,h+(5 if q==0 else 0)):
                    a[y0*16+d+j,px]=FP[1 if q==0 and j<3 else 2 if q<2 else 3]+(255,)
    m.put(frompix(a,palette=FP),0,0)
    for y in range(1,H-1):
        for x in range(W-1):
            top=y<=B3[x]-2
            if free(x,y-1,2,3) and r.random()<(.75 if top else .3): tree(m,x,y,jr); B[y:y+2,x:x+2]=True
    for y in range(H):
        for x in range(W):
            if not B[y,x]:
                q=r.random()
                if q<.13: m.put(jl(r.choice(['350','353','354','357','34f'])),x,y)
                elif q<.22: m.put(g1(4,jr),x,y)
                elif q<.4: m.put(g1(0xd,jr),x,y)
    return m
def mart_(): return mart()
if __name__=='__main__':
    m=build(); m.img(2).save(R+'docs/concept/kaarten/proto2/watervalstad_emerald.png'); print(m.budget())
