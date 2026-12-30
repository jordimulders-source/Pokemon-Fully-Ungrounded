"""Armen volgens Brendan en May (Jordi, 30 dec: "desnoods gewoon pixel copypasten van armen en benen en dan herkleuren").
lopen(): herstelt hoe de handen zitten; rennen(): run.png uit de eigen loopframes met de armstand van Brendans renframes.
Regel uit Brendan: de lage vuist zit altijd tegenover de voet die staat; de andere hand is hoog en achter."""
from PIL import Image
# huid licht/donker, mouw, rand van de hand, kleuren van de tas (blijven staan), hoed zo breed als het vak
K=dict(mads='357d-',eduardo='5a8d239',juninho='9b3d-',carlos='368b9c',kylie='363f7a',donna='64ac-',selena='6a2d5',ophelie='248e-',xzoyc='259a-')
VAST={'eduardo','carlos'}
h=lambda c:int(c,16)
def frame(im,k): return im.crop((k*16,0,k*16+16,32))
def zet(f,x,y,v,achter=False):
    if 0<=x<16 and 0<=y<32 and (not achter or not f.getpixel((x,y))): f.putpixel((x,y),v)
def rijen(f,y0,rr,spiegel=False):
    for i,r in enumerate(rr):
        for x,c in enumerate(r[::-1] if spiegel else r): f.putpixel((x,y0+i),0 if c=='.' else h(c))
def lopen(naam,im):
    if naam=='ophelie':  # zwaaide niet: rok bleef, handen op de plek van Brendans loopframes
        voor=['...e886ca688e19.','..e8c88a888c29..','..e81ecacccce...','..911f7777777d..','..929bbbbbbbd...','....fdddd31f....']
        achter=['.91e8dddddd8e...','..92c8cccacc8e..','...ecccccace18e.','..d777777777119.','...dbbbbbbbd929.','....f13ddddf....']
        for k,rr,s in ((3,voor,True),(4,voor,False),(5,achter,False),(6,achter,True)):
            f=frame(im,k); rijen(f,24,rr,s); im.paste(f,(k*16,0))
    if naam in('donna','selena'):  # hand stak als lijntje van 1 pixel uit
        rand=h(K[naam][3])
        for k in (0,1):
            f=frame(im,k)
            for x,b in ((0,1),(15,14)):
                f.putpixel((x,25),0); f.putpixel((b,25),rand); f.putpixel((b,26),0)
            im.paste(f,(k*16,0))
    return im
def vuistje(naam,f,x,y,zijde=0):  # voor de 32 brede standen
    l,d,m,rand=map(h,K[naam][:4])
    for a in range(-1,3):
        for b in range(-1,3):
            q=(x+a,y+b)
            if not(0<=q[0]<32 and 0<=q[1]<32): continue
            if 0<=a<2 and 0<=b<2: f.putpixel(q,d if b else l)
            elif (0<=a<2 or 0<=b<2) and not f.getpixel(q): f.putpixel(q,rand)
def zonder_arm(naam,f,opzij,links=True,rechts=False):
    """staand frame (16 breed) zonder de eigen hand(en), voor standen waarin de hand ergens anders is"""
    l,d,mouw,rand=map(h,K[naam][:4]); f=f.copy(); tas={h(c) for c in K[naam][4:] if c!='-'}
    if opzij:
        for y in range(24,28):
            for x in range(4,12):
                if f.getpixel((x,y)) in (l,d) and naam!='kylie': f.putpixel((x,y),mouw)
        return f
    for y in range(24,29):
        for aan,weg,rand_x in ((links,(0,1,2),3),(rechts,(13,14,15),12)):
            if aan:
                for x in weg:
                    if f.getpixel((x,y)) not in tas: f.putpixel((x,y),0)
                if f.getpixel((rand_x,y)) and f.getpixel((rand_x,y)) not in tas: f.putpixel((rand_x,y),15)
    return f
def rennen(naam,im):
    l,d,mouw,rand=map(h,K[naam][:4]); tas={h(c) for c in K[naam][4:] if c!='-'}; uit=Image.new('P',im.size,0); uit.putpalette(im.getpalette())
    def vuist(f,x,y,zijde):  # 2x2 huid met rand, zoals Brendans handschoen
        for a,b in ((0,-1),(1,-1),(0,2),(1,2),(2 if zijde>0 else -1,0),(2 if zijde>0 else -1,1)): zet(f,x+a,y+b,rand)
        for a in (0,1): zet(f,x+a,y,l); zet(f,x+a,y+1,d)
    for k in range(9):
        o=frame(im,k); f=o.copy()
        if k in (0,1,3,4,5,6):
            stil=k<2
            if not stil:  # hoofd een pixel lager, zoals bij Brendan
                kop=o.crop((0,0,16,23)); f.paste(0,(0,0,16,23))
                for y in range(23):
                    for x in range(16):
                        if kop.getpixel((x,y)): f.putpixel((x,y+1),kop.getpixel((x,y)))
            for y in range(24,29):          # eigen armen weg
                for x in (0,1,2,13,14,15):
                    if f.getpixel((x,y)) not in tas: f.putpixel((x,y),0)
                xs=[x for x in range(16) if f.getpixel((x,y))]
                for x in ((xs[0],xs[-1])):
                    if f.getpixel((x,y)) not in tas and x in(3,4,11,12): f.putpixel((x,y),15)
            if stil:                        # vuisten op borsthoogte
                for x,z in ((2,-1),(12,1)): vuist(f,x,24,z)
            else:
                onder=[x for x in range(16) if o.getpixel((x,31))]; links=sum(onder)/len(onder)>7.5   # voet rechts = vuist links
                voorkant=k<5
                vuist(f,(5 if voorkant else 3) if links else (9 if voorkant else 11),26 if voorkant else 25,-1 if links else 1)
                y=18 if voorkant else 23    # andere hand hoog, achter het hoofd of de schouder
                r=[x for x in range(16) if f.getpixel((x,y if voorkant else 24))]
                x=(max(r)+1) if links else (min(r)-1); z=1 if links else -1
                zet(f,x,y,l,True); zet(f,x,y+1,d,True)
                for a,b in ((0,-1),(z,0),(z,1),(0,2)): zet(f,x+a,y+b,rand,True)
        elif k>6:
            for y in range(24,28):          # eigen hand uit het lijf
                for x in range(4,12):
                    v=f.getpixel((x,y))
                    if v in (l,d) and naam!='kylie': f.putpixel((x,y),mouw)
            onder=[x for x in range(16) if o.getpixel((x,31))]; rechts=sum(onder)/len(onder)>7.5
            if rechts: vuist(f,2,25,-1); zet(f,4,25,mouw); zet(f,4,26,mouw)
            else:
                vuist(f,11,25,1); zet(f,10,25,mouw)
                zet(f,3,24,l); zet(f,3,25,d)
                for a,b in ((2,24),(2,25),(3,23),(3,26)): zet(f,a,b,rand,True)
        if k in (2,7,8) and naam not in VAST:  # hoofd een pixel naar voren
            kop=f.crop((0,0,16,23)); f.paste(0,(0,0,16,23))
            for y in range(23):
                for x in range(16):
                    if kop.getpixel((x,y)) and x: f.putpixel((x-1,y),kop.getpixel((x,y)))
        uit.paste(f,(k*16,0))
    return uit
