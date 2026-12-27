from plan import *
P=Plan('Zwammenrijk',84,88,'Zwammenrijk, voorstel: de weg naar de overkant kost geen spoor; de sporen openen de vijf geheime plekken (84×88)')
P.richel=True
P.ZT={1:(150,84,104),2:(78,110,168),3:(176,170,190),4:(172,132,84),5:(96,142,104),6:(112,78,150),7:(74,66,104)}
P.KL=dict(P.KL,**{'#':(34,26,54),'O':(214,96,120),'D':(26,64,74),'k':(98,72,62)})
P.vlek(20,72,15,9,1,z=1); P.gang([(11,87),(12,82),(14,78)],3,z=1)                                                  # koraalbos
P.vlek(63,70,14,9,2,z=2); P.gang([(34,74),(42,77),(50,74)],2,z=7)                                                  # blauwe poel
P.vlek(15,42,10,8,3,z=3); P.gang([(10,64),(6,58),(9,53),(12,49)],2,z=7)                                              # bleke hal
P.vlek(44,44,13,11,4,z=4,ruw=.12); P.gang([(24,42),(29,44),(33,44)],2,z=7); P.gang([(58,62),(57,57),(51,53)],2,z=7)       # de oude hoed
P.vlek(63,20,14,7,5,z=5); P.gang([(46,34),(47,29),(53,24)],2,z=7); P.gang([(67,14),(68,8),(67,0)],3,z=5)                  # parasectgrond
P.gang([(75,64),(78,58),(76,50),(79,42),(77,33),(73,26)],2,z=7); P.gang([(77,50),(70,48),(66,45)],2,z=7); P.gang([(26,64),(30,59),(38,60),(42,54)],2,z=7)
P.vlek(17,16,9,5,6,z=6); P.gang([(26,17),(31,22),(30,29),(22,34)],2,z=6)                                             # heksenkring
# nissen achter een kloof
NIS=[((34,64),(36,64),(37,66,3,2)),]
P.glad()
# de oude hoed: hoed als hoge vloer met trap van elfenbankjes en richels
P.vlek(44,42,7,4.4,7,'^',z=4,ruw=.08,op='.')
P.kliffen()
for x in (40,41): 
    y=max(q for q in range(88) if P.g[q][x]=='k' and 36<q<56); P.g[y][x]='S'
r=[(x,y) for y in range(36,56) for x in (47,48,49) if P.g[y][x]=='k']
for x,y in r: P.g[y][x]='v'
# water: poel met eiland
P.vlek(63,71,8,5,9,'D',ruw=.15,op='.'); P.vlek(63,71,2.6,1.8,3,'.',z=2,op='D')
P.recht(27,25,34,27,'D',op='.')                                                                                    # kloof in de gang naar de heksenkring
def nis(cx,cy,rx,ry,kloof,z): P.vlek(cx,cy,rx,ry,5,z=z,op='#'); P.recht(*kloof,'D',op='.#')
nis(41,68,4,2.4,(35,67,38,68),1); nis(76,9,4,2.6,(70,9,73,10),5); nis(57,37.5,3.4,2.2,(53,38,55,39),4); P.gang([(50,39),(52,39)],2,z=4)
for x,y in ((28,68),(29,68),(30,68),(31,68),(32,68),(33,68),(34,68),(28,67),(29,67),(30,67),(31,67),(32,67),(33,67),(34,67)): P.zet(x,y,'.',1,'#')
P.trap=[]
MID=[(63,71),(12,80),(67,12)]
MID+=[(31,75),(8,72),(20,47),(56,17),(60,24),(72,22),(23,40),(33,75),(66,60),(33,68),(34,69),(62,80),(8,36),(24,14)]
print('zwammen',P.blokken(20,71,15,9,16,3,MID,True),P.blokken(15,42,10,8,9,4,MID,True),P.blokken(63,20,14,7,10,6,MID,True),P.blokken(63,70,13,9,8,6,MID,True),P.blokken(44,48,12,6,3,2,MID+[(41,48),(48,48)],True))
for i in range(12):                                                                                               # de heksenkring zelf, met een opening
    x,y=round(16+5.4*math.cos(i*math.pi/6)),round(16+3.1*math.sin(i*math.pi/6)); (i not in(2,3)) and P.g[y][x]=='.' and P.zet(x,y,'O')
# zaaiplekken: (cel waar je zaait, kloofcellen die beloopbaar worden)
def brug(x0,y0,x1,y1): return {(x,y) for y in range(y0,y1+1) for x in range(x0,x1+1) if P.g[y][x]=='D'}
ZAAI=[((34,69),brug(34,67,39,68)),((62,80),brug(62,72,63,79)),((31,30),brug(27,24,34,28)),((69,12),brug(69,9,74,10)),((52,41),brug(52,38,56,39))]
SPOOR=[(8,36),(24,14)]                                                                                              # twee sporen te vinden
for p,_ in ZAAI: P.g[p[1]][p[0]]='O'
for x,y in SPOOR: P.g[y][x]='O'
P.items=[(42,69),(63,71),(77,8),(58,38),(16,16),(44,41),(79,46),(67,46),(31,75)]; P.verb=[(8,72),(20,47),(56,17),(26,34)]; P.trainers=[(60,24,'W')]; P.npc=[(14,83)]; P.poke=[(37,60),(72,22),(23,40),(33,75)]
P.start=(12,86); P.eind=(68,1)
B=dict((c,i) for i,(_,q) in enumerate(ZAAI) for c in q)
basis=P.vrij
P.st=0
def vrij(x,y): return basis(x,y) or ((x,y) in B and P.st>>B[x,y]&1)
P.vrij=vrij; oud=P.mag
P.mag=lambda a,b:True if a in B or b in B else oud(a,b)
def wereld(st): P.st=st; return lambda a,b:True
def acties(z,st):
    over=2+bin(st>>8).count('1')-bin(st&255).count('1')
    for i,(p,_) in enumerate(ZAAI):
        c=next(((p[0]+a,p[1]+b) for a,b in ((0,1),(0,-1),(1,0),(-1,0)) if (p[0]+a,p[1]+b) in z and (p[0]+a,p[1]+b) not in B),None)
        if c and (st>>i&1 or over>0): yield c,st^1<<i
    for i,(x,y) in enumerate(SPOOR):
        c=next(((x+a,y+b) for a,b in ((0,1),(0,-1),(1,0),(-1,0)) if (x+a,y+b) in z),None)
        if c and not st>>8+i&1: yield c,st|1<<8+i
if __name__=='__main__':
    cel,n,v=toestanden(P,P.start,acties,wereld); P.st=0xff; rapport(P,cel,n,v); P.st=0
    D=P.loop(P.start); print('  zonder spoor: uitgang',D.get(P.eind),'stappen; terug',P.loop(P.eind).get(P.start))
    sl=lambda *dicht:(P.__dict__.update(vrij=lambda x,y:vrij(x,y) and not any(a<=x<=c and b<=y<=d for a,b,c,d in dicht)),P.loop(P.start).get(P.eind),P.__dict__.update(vrij=vrij))[1]
    print('  via bleke hal',sl((40,74,46,80),(28,57,40,62)),' via poel en zwarte gang',sl((4,54,12,62),(28,57,40,62),(53,52,60,60)),' via sluipweg naar de hoed',sl((4,54,12,62),(40,74,46,80)))
    def ex(d,O):
        for x,y in B:
            d.rectangle((x*C+1,y*C+O+1,x*C+C-2,y*C+O+C-2),outline=(120,240,200))
        for i,(p,_) in enumerate(ZAAI): X,Y=p[0]*C+C//2,p[1]*C+C//2+O; d.ellipse((X-8,Y-8,X+8,Y+8),fill=(30,20,40),outline=(120,240,200),width=3); d.text((X,Y),str(i+1),font=F(11),fill=(200,255,230),anchor='mm')
        for x,y in SPOOR: X,Y=x*C+C//2,y*C+C//2+O; d.ellipse((X-7,Y-7,X+7,Y+7),fill=(120,240,200),outline=(20,60,50),width=2)
    P.label=[(20,61,'KORAALBOS (rood licht)'),(63,59.5,'DE POEL (blauw licht)'),(14,33.4,'BLEKE HAL (wit licht)'),(46,54.6,'DE OUDE HOED\nje klimt op de hoed'),(62,29,'PARASECTGROND (groen licht)'),(17,9.4,'HEKSENKRING (geheim)'),(81,54,'zwarte\ngang'),(18.5,85,'Jungle-afdaling'),(75.5,2,'Verdronken woud'),(33,56.4,'sluipweg')]
    P.legenda=[((220,60,40),'trainer (de enige)'),((40,120,210),'mens'),((130,60,190),'Amoonguss vermomd als Poké Ball / Morelull'),((200,30,140),'verborgen item'),((214,96,120),'zwammen'),((120,240,200),'spoor / zaaiplek met brug'),((26,64,74),'water, kloof')]
    P.leg([P.teken(scherm=(12,65),extra=ex)],['Groene omlijning: hier groeit een brug als je op het zaaiplekje met dat nummer een spoor plant. Vier sporen (twee op zak, twee te vinden), vijf geheime plekken; plukken geeft het spoor terug.','Elke zaal heeft een eigen kleur licht: je oriënteert je op kleur, want één scherm laat nooit een hele zaal zien.'],'dungeon_zwammenrijk.png')
