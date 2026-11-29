# Palet en toonregels op één plek (index 0 = transparant). Paars heeft 5 vultinten (index 3,14,4,5,6) + binnenlijn 2:
# het model heeft 5 helderheidsniveaus in het paars (lijn/donker ±40, schaduw ±48, midden ±56, licht ±71-100, hooglicht 120+).
PAL=[(255,0,255),
     (16,8,24),                                                    # 1 zwart (buitenlijn schaduwkant)
     (36,18,56),(50,26,74),(80,42,116),(112,62,156),(166,118,206),  # 2 binnenlijn, 3 donker, 4 midden, 5 licht, 6 hooglicht
     (112,22,38),(186,40,46),(234,84,62),                         # 7-9 rood donker -> licht
     (242,130,58),(250,184,100),                                   # 10-11 oranje
     (253,224,156),(255,249,226),                                  # 12-13 witgeel
     (64,33,94)]                                                   # 14 paars schaduw (tussen 3 en 4)
GROEP={1:'Z',2:'L',3:'P',14:'P',4:'P',5:'P',6:'P',7:'R',8:'R',9:'R',10:'O',11:'O',12:'Y',13:'Y'}
LADDER={'P':[3,14,4,5,6],'R':[7,8,9],'O':[10,11],'Y':[12,13]}   # donker -> licht
GRENS={'P':((45,3),(53,14),(62,4),(112,5),(999,6)),   # r2: hooglicht pas vanaf 112 (r1: 95 gaf een 3x3-blok op de koepel)
       'R':((68,7),(85,8),(999,9)),'O':((150,10),(999,11)),'Y':((220,12),(999,13))}
def toon(g,l):
    for t,i in GRENS[g]:
        if l<t: return i
def donkerder(i):   # een tint donkerder binnen de eigen groep (min. de donkerste)
    g=GROEP[i]; L=LADDER.get(g)
    if not L: return i
    return L[max(L.index(i)-1,0)]
def zet_palet(im): im.putpalette([v for c in PAL for v in c]+[0]*(48-3*len(PAL)))   # precies 16 kleuren (GBA)
