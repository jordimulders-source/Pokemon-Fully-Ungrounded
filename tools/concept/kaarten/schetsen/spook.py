from plan import *
P=Plan('Spooktunnel',112,60,'')
P.ZT={1:(168,166,186),2:(132,134,160),3:(188,180,170),4:(112,122,150),5:(146,150,176)}
P.KL=dict(P.KL,**{'#':(36,36,54),'O':(150,96,70),'T':(70,190,180),'t':(24,72,84),'=':(150,150,170),'r':(108,92,96)})
# hallen
P.vlek(11,46.4,7,4.4,1,z=1); P.gang([(8,59),(8,52),(10,47)],3,z=1)                                  # westhal
P.vlek(18,26,8,3.6,2,z=1); P.gang([(17,28),(17,33)],3,z=1)                                        # noordperron
P.vlek(55,34,7.4,6.4,3,z=3,ruw=.1); P.vlek(53,22,6.6,4,4,z=3,ruw=.1); P.gang([(57,38),(58,43),(53,47),(48,47),(44,48)],2,z=1)      # halte
P.vlek(80,36,7,4,5,z=1)                              # seinhuis
P.vlek(81,14,7.4,3.4,6,z=1); P.gang([(87,13),(92,10),(97,11)],2,z=1)                            # noordbocht
P.vlek(103,31,6,4.6,7,z=5); P.gang([(103,34),(105,42),(103,50),(104,59)],3,z=5)                   # oosthal
# spoor: twee rechte stukken, met de halte ertussen
P.recht(4,35,46,38,'=',2); P.recht(47,24,48,38,'#',op='#'); P.recht(60,22,108,25,'=',2)
for i in range(16): x=46+i; y=35-round(13*(i/15)**1.0); P.recht(x,y,x,y+3,'=',2)
P.gang([(15,39),(15,42)],3,z=1); P.gang([(17,31),(17,34)],3,z=1); P.gang([(80,26),(80,33)],3,z=1); P.gang([(80,17),(80,21)],3,z=1); P.gang([(102,26),(102,28)],3,z=5)
# luchtkoker: eigen verdieping bovenin
P.gang([(8,10),(16,7),(24,12),(31,8),(38,12),(44,6),(48,8)],2,z=4); P.gang([(24,13),(25,17),(34,18),(39,13)],2,z=4); P.gang([(31,7),(30,3),(37,3)],2,z=4); P.vlek(9,10,4,2.4,8,z=4); P.vlek(46,8,4,2.6,9,z=4)
# remise
P.vlek(80,51,13,5,10,z=2,ruw=.12); P.vlek(70,51,4,3,11,z=2)
P.glad()
P.trap=[((24,25),(7,9)),((47,7),(50,20)),((85,37),(88,49))]
PUIN=[(30,37),(68,73),(89,95)]                                                                  # ingestorte stukken (x van-tot)
TREIN=[(12,45,35,38),(62,76,22,25),(78,101,22,25)]                                                # treinstellen
DEUR={0:[(18,'N'),(43,'Z')],1:[(64,'N'),(75,'Z')],2:[(81,'N'),(99,'Z')]}
P.recht(41,39,44,41,'.',3,op='#'); P.gang([(43,40),(48,40),(54,38)],2,z=3)                             # perron bij de uitstapdeur
P.recht(62,18,66,21,'.',3,op='#'); P.gang([(56,20),(64,19)],2,z=3)                             # perron noord
P.gang([(74,26),(76,31)],2,z=1); P.gang([(98,26),(101,29)],2,z=5)
nu=[r[:] for r in P.g]; toen=[r[:] for r in P.g]
for a,b in PUIN:
    for x in range(a,b+1):
        for y in range(20,41):
            if nu[y][x]=='=' : nu[y][x]='r'
for i,(x0,x1,y0,y1) in enumerate(TREIN):
    for x in range(x0,x1+1):
        for y in range(y0,y1+1): toen[y][x]='t' if y in(y0,y1) or x in(x0,x1) else 'T'
    for x,r in DEUR[i]: toen[y0 if r=='N' else y1][x]='T'; toen[y0 if r=='N' else y1][x+1]='T'
# in het licht van toen is de sein-overweg dicht: de locomotief van stel 2 staat in de bocht van de halte
for x in range(47,62):
    for y in range(18,40):
        if toen[y][x]=='=' : toen[y][x]='t'
for x,y,o in ((78,50,(9,3)),):                                                                   # de locomotief in de remise
    for a in range(o[0]):
        for b in range(o[1]):
            for g in (nu,toen): g[y+b][x+a]='O'
for g in (nu,toen):
    for x,y in ((52,33),(56,36),(51,22),(56,24)):
        if g[y][x]=='.': g[y][x]='O'
P.items=[(5,37),(37,4),(45,48),(104,24),(97,12),(68,51)]; P.verb=[(35,18),(79,38),(71,54)]
P.trainers=[(28,10,'W'),(38,13,'N'),(26,17,'O')]; P.npc=[(12,48),(53,37)]; P.poke=[(87,51)]
SPOOK=[(26,36,'O'),(37,37,'W'),(70,23,'O')]
P.hendel=[(15,45,'1'),(13,25,'2'),(57,39,'3'),(50,24,'4'),(84,35,'5'),(77,13,'6'),(106,31,'7'),(74,53,'8')]
P.start=(9,58); P.eind=(105,58)
for g in (nu,toen):
    for x,y,_ in P.hendel: g[y][x]='O'
P.vrij=lambda x,y:0<=x<P.W and 0<=y<P.H and (toen if P.st else nu)[y][x] in '.=TS'
def wereld(st):
    P.st=st; P.g=toen if st else nu
    return lambda a,b:True
P.mag=lambda a,b:not({P.g[a[1]][a[0]],P.g[b[1]][b[0]]}=={'T','='})
def acties(z,st):
    for x,y,_ in P.hendel:
        c=next(((x+a,y+q) for a,q in ((0,1),(0,-1),(1,0),(-1,0)) if (x+a,y+q) in z),None)
        if c: yield c,st^1
cel,n,v=toestanden(P,P.start,acties,wereld)
P.g=[[('.' if (a in '.=T' or b in '.=T') else a) for a,b in zip(p,q)] for p,q in zip(nu,toen)]; P.vrij=lambda x,y:0<=x<P.W and 0<=y<P.H and P.g[y][x] in '.S'
P.trainers+=SPOOK; rapport(P,cel,n,v); P.trainers=P.trainers[:-3]
wereld(0); P.vrij=lambda x,y:0<=x<P.W and 0<=y<P.H and P.g[y][x] in '.=TS'; print('  alleen nu:',P.eind in P.loop(P.start)); P.g=toen; print('  alleen toen:',P.eind in P.loop(P.start))
def lopen(dicht=()):
    s=(P.start,0); D={s:(0,0)}; q=deque([s]); T={}
    for a,b in P.trap: T[a]=b; T[b]=a
    while q:
        n=q.popleft(); (x,y),st=n; g=toen if st else nu; bu=[]
        for a,b in ((0,1),(0,-1),(1,0),(-1,0)):
            m=(x+a,y+b)
            if 0<=m[0]<P.W and 0<=m[1]<P.H:
                if g[m[1]][m[0]] in '.=T' and {g[y][x],g[m[1]][m[0]]}!={'T','='} and m not in dicht: bu.append((m,st))
                if any(m==h[:2] for h in P.hendel): bu.append(((x,y),st^1))
        if (x,y) in T and T[x,y] not in dicht: bu.append((T[x,y],st))
        for m in bu:
            if m not in D: D[m]=(D[n][0]+1,D[n][1]+(m[1]!=st)); q.append(m)
    return min((D[P.eind,b] for b in (0,1) if (P.eind,b) in D),default=None)
print('  stappen, lampen: vrij',lopen(),' alleen via trein 1',lopen({(47,7),(7,9)}),' alleen via luchtkoker',lopen({(18,35),(19,35)}))
def ex(licht):
    def f(d,O):
        for y in range(P.H):
            for x in range(P.W):
                if P.g[y][x]=='=': d.line((x*C,y*C+O+C//2,x*C+C,y*C+O+C//2),fill=(92,88,104),width=1); (x%2==0) and d.line((x*C+4,y*C+O+1,x*C+4,y*C+O+C-2),fill=(120,96,84),width=3)
                if P.g[y][x]=='r': d.polygon([(x*C+1,y*C+O+12),(x*C+7,y*C+O+2),(x*C+13,y*C+O+12)],fill=(150,124,120))
        if licht:
            for i,l in DEUR.items():
                for x,r in l: y=TREIN[i][2] if r=='N' else TREIN[i][3]; d.rectangle((x*C,y*C+O,(x+2)*C-1,(y+1)*C+O),fill=(255,236,150))
    return f
P.legenda=LEG+[((255,236,150),'deur van de trein'),((70,190,180),'binnen in de trein'),((150,124,120),'puin')]
L0=[(4.5,55,'Schroothoop'),(15,50.5,'Westhal'),(20,21.6,'Perron'),(33.5,41,'puin'),(71,20.6,'puin'),(92,20.6,'puin'),(63.5,43,'HALTE\nde klok staat stil'),(80,40.8,'Seinhuis'),(81,10,'Bocht'),(108,46,'Waterval'),(24,1.4,'LUCHTKOKER (verdieping erboven): de andere weg, met daglicht'),(80,57.4,'REMISE (verdieping eronder)'),(66,55.6,'')]
P.st=0; P.g=nu; P.titel='Spooktunnel NU (gele lampen): je kunt het spoor oversteken, maar het ligt op drie plaatsen vol puin'; P.label=[q for q in L0 if q[2]]; a=P.teken(nu,scherm=(47,29),extra=ex(0)); 
P.g=toen; P.titel='Spooktunnel TOEN (blauw licht): de laatste trein staat er. Je loopt er doorheen, maar steekt niet meer over'; P.label=[(28,33,'trein 1'),(69,20.4,'trein 2'),(90,20.4,'trein 3'),(83,57.4,'hier wacht Hexpress')]; T=P.trainers; P.trainers=SPOOK; P.items=[(31,36)]; P.verb=[]; P.npc=[(52,38),(60,33),(54,20)]; b=P.teken(toen,extra=ex(1))
P.leg([a,b],['Elke lamp (1-8) zet het licht in de hele dungeon om: dezelfde ene bit als nu in fu_dungeons.c. Twee wegen naar de halte: door trein 1, of de ladder op en door de luchtkoker.','De passagiers in de trein bestaan alleen in het licht van toen. Paars in de remise: overdag een roestige locomotief, in het licht van toen Hexpress.'],'dungeon_spooktunnel.png')
