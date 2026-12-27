from plan import *
P=Plan('Spoortunnel',98,54,'Spoortunnel, voorstel: links de groeve met het spoor, rechts de oude mijn eronder (zelfde kaart, 98×54)')
OM=dict(N='Z',Z='N',W='O',O='W'); DX=dict(N=(0,-1),Z=(0,1),W=(-1,0),O=(1,0))
P.ZT={1:(214,190,150),2:(196,164,132),3:(226,214,206)}
# zalen en gangen
P.vlek(11,39,7,5,1,z=1); P.gang([(8,53),(8,48),(9,43)],3,z=1); P.gang([(9,48),(18,49)],2,z=1); P.vlek(24,48,6,2.6,2,z=1); P.gang([(29,48),(36,47),(42,48),(50,47),(57,48)],2,z=1)
P.vlek(55,39,6.4,5,3,z=1); P.gang([(56,53),(56,47),(55,42)],3,z=1)
P.vlek(10,13,6,4.4,4,z=1); P.gang([(6,9),(5,5),(12,4),(17,6)],2,z=1)
P.vlek(10,25,5,2.6,5,z=1); P.vlek(54,10,6,4.4,6,z=1); P.vlek(53,24,5,3,7,z=1)
P.gang([(15,39),(17,39)],2,z=1)
# de Put: diepte met wanden eromheen, alleen hier zie je leegte
P.vlek(31,20,11,12.5,8,'D',ruw=.14,op='#')
spoor={}
def leg(*pts):
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        r='O' if x1>x0 else 'W' if x1<x0 else 'Z' if y1>y0 else 'N'
        while (x0,y0)!=(x1,y1): n=(x0+DX[r][0],y0+DX[r][1]); spoor.setdefault((x0,y0),set()).add(r); spoor.setdefault(n,set()).add(OM[r]); x0,y0=n
leg((18,38),(48,38)); leg((27,38),(27,14),(17,14)); leg((27,26),(16,26)); leg((36,38),(36,10),(47,10)); leg((36,23),(47,23)); leg((75,12),(88,12)); leg((82,12),(82,25))
wis={(27,38):(0,'W','N','O'),(36,38):(1,'W','N','O'),(27,26):(2,'Z','N','W'),(82,12):(2,'W','Z','O'),(36,23):(2,'Z','O','N')}
halte=dict(A=((18,38),'W'),B=((48,38),'O'),C=((17,14),'W'),D=((47,10),'O'),E=((16,26),'W'),F=((75,12),'W'),G=((88,12),'O'),H=((82,25),'Z'),K=((47,23),'O')); ends={c:(n,r) for n,(c,r) in halte.items()}
# oude mijn
P.vlek(71,12,3.6,4,9,z=2); P.vlek(92,11,3,4,10,z=2); P.gang([(92,14),(92,20),(89,24),(92,29)],2,z=2)
P.gang([(69,15),(70,20),(68,25),(70,31),(72,36)],2,z=2); P.gang([(70,22),(74,23),(75,20)],2,z=2)
P.vlek(80,42,12,7,11,z=3,ruw=.16); P.vlek(82,28,4,2.6,12,z=2); P.gang([(82,29),(84,33),(81,37)],2,z=2); P.gang([(89,43),(93,40),(93,35)],2,z=2)
for n,((x,y),r) in halte.items():                     # perron: vloer rond het kopstuk, spoor loopt door de rots
    dx,dy=DX[r]
    for a in range(1,4):
        for b in (-1,0,1): P.zet(x+dx*a+(b if dy else 0),y+dy*a+(b if dx else 0),'.',1 if x<64 else 2,'#D')
for (x,y) in spoor: P.g[y][x]='-'
for x,y in spoor:                                       # wand naast het spoor blijft dicht: spoortunnel is 1 cel breed
    for a,b in ((0,1),(0,-1),(1,0),(-1,0)): P.beschermd.add((x+a,y+b))
P.glad()
for n,((x,y),r) in halte.items(): P.g[y][x]='.'      # hier staat de kar
P.trap=[((6,12),(70,9)),((57,8),(93,9))]
print('kristallen',P.blokken(80,42,10,5,9,5))
P.items=[(8,25),(17,6),(55,25),(92,28),(93,35),(75,21)]; P.verb=[(30,49),(56,12),(70,43)]; P.trainers=[(24,47,'O'),(12,15,'W'),(77,37,'Z'),(57,37,'W')]; P.npc=[(6,41),(13,13)]; P.poke=[(52,23)]
P.hendel=[(14,35,'1'),(51,36,'2'),(51,8,'2'),(9,23,'3'),(85,28,'3')]; BIT=[0,1,1,2,2]
for x,y,_ in P.hendel: P.g[y][x]='O'
P.start=(9,52); P.eind=(57,52); PUIN=[(39,47),(39,48),(39,49),(40,47),(40,48),(40,49),(39,46),(40,46)]
OPEN=[(x,y) for x,y in PUIN if P.g[y][x]=='.']
for x,y in OPEN: P.g[y][x]='O'
def rij(n,m):
    c,r=halte[n]; r=OM[r]
    while True:
        c=(c[0]+DX[r][0],c[1]+DX[r][1]); van=OM[r]
        if c in ends: return ends[c][0]
        if c in wis: b,st,n0,n1=wis[c]; r=(n1 if m>>b&1 else n0) if van==st else st
        else: r=next(iter(spoor[c]-{van}))
def acties(z,st):
    for (x,y,_),b in zip(P.hendel,BIT):
        c=next(((x+a,y+q) for a,q in ((0,1),(0,-1),(1,0),(-1,0)) if (x+a,y+q) in z),None)
        if c: yield c,st^1<<b
    for n,(c,r) in halte.items():
        if c in z: yield halte[rij(n,st)][0],st
if __name__=='__main__':
    cel,n,v=toestanden(P,P.start,acties,lambda st:lambda a,b:True); rapport(P,cel,n,v)
    D=P.loop((7,15)); print('  te voet ladder F -> hendel 3 beneden:',P.loop((71,10)).get((84,28)))
    for x,y in PUIN: P.g[y][x]='.' if (x,y) in OPEN else P.g[y][x]
    print('  na de instorting te voet IN->UIT:',P.loop(P.start).get(P.eind)); [P.g[y].__setitem__(x,'O') for x,y in OPEN]
    P.label=[(4.5,49.5,'Altiplano\nTrail'),(24,45,'Schaftlokaal'),(31,20,'DE PUT\nkar rijdt over\nde diepte'),(12,9,'Losplaats'),(11,29,'Oude stal'),(54,5.5,'Wisselhuis'),(54,28.5,'Dood spoor:\nde schroothoop leeft'),(62.5,49.5,'Salterra'),(80,49.6,'ZOUTZAAL (blokken zout, meerdere wegen)'),(40,51,'instorting: na de eerste keer open'),(82,31.6,'')]
    def ex(d,O):
        for (x,y),r in spoor.items():
            X,Y=x*C+C//2,y*C+C//2+O
            for a in r: dx,dy=DX[a]; d.line((X,Y,X+dx*C//2,Y+dy*C//2),fill=(120,84,50),width=9)
            for a in r: dx,dy=DX[a]; d.line((X,Y,X+dx*C//2,Y+dy*C//2),fill=(214,214,226),width=3)
        for c,(b,*_) in wis.items(): X,Y=c[0]*C+C//2,c[1]*C+C//2+O; d.ellipse((X-7,Y-7,X+7,Y+7),fill=(250,210,50),outline=(60,40,0)); d.text((X,Y),str(b+1),font=F(10),fill=(60,30,0),anchor='mm')
        for n,(c,r) in halte.items(): X,Y=c[0]*C+C//2,c[1]*C+C//2+O; d.rectangle((X-8,Y-8,X+8,Y+8),fill=(90,96,120),outline=(255,255,255)); d.text((X,Y),n,font=F(11),fill=(255,255,255),anchor='mm')
    P.legenda=LEG+[((90,96,120),'halte van de kar'),((120,170,200),'blok zout / puin')]
    P.leg([P.teken(scherm=(4,34),extra=ex)],['Gele rondjes zijn wissels, gele vierkanten de hendel met hetzelfde nummer. Het spoor en de drie wissels zijn precies die van nu; alleen de ruimtes eromheen zijn nieuw.','Paars ruitje op het dode spoor: een hoop schroot die een Scrapstack blijkt te zijn. Bruin = rotswand (altijd minstens 3 cellen hoog), zwart = diepte.'],'dungeon_spoortunnel.png')
