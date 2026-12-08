# ek1 = eindkeuring Dragonfly Cave op sprite_r3: belijning (DC r. 80-170, 340-470), schaduw en kleurtinten.
# Geen vorm veranderd: silhouet (index 0) identiek (assert). Uit: ek1.png, ek1_8x.png, ek1_donker.png (= zelfde pixels, r3-palet), diff.txt
import numpy as np; from PIL import Image
r3=Image.open('../sprite_r3/sprite_r3.png'); A=np.array(r3); B=A.copy(); pal=list(r3.getpalette()[:48])
WIJZ=[]
def zet(zone,lst):
    for x,y,v in lst:
        WIJZ.append((zone,x,y,A[y,x],v)); B[y,x]=v
# --- BELIJNING
# kop linksboven: lichtkant -> selout 3 (donkerste eigen tint), zoals (18,25)/(19,25); zwart blijft de boog links/linksonder (16,27),(15,28)
zet('B1 kop linksboven',[(17,26,3)])
# rood vlies linkervleugel: licht (8) op de bovenrand -> outline base rood 7; de lichte streep blijft 1 px binnen de lijn (9,27)
zet('B2 vlies bovenrand',[(9,26,7),(10,27,7)])
# rode vleugelpunt rechts: 8/9 op de bovenrand -> 7; hooglicht a (51,25),(50,26) blijft binnen de lijn
zet('B3 rode punt rechts bovenrand',[(51,24,7),(50,25,7),(49,26,7)])
# bolrand linksboven waar het vlies de bol raakt: 8 op de buitenrand (lichtkant) -> 7 (model: lijn, 19/5)
zet('B4 bolrand links (vlies)',[(18,37,7),(19,38,7)])
# verre voet: licht 5 op de onderrand (schaduwkant) -> zwart
zet('B5 verre voet onderrand',[(41,61,1)])
# --- SCHADUW / TINTEN (per pixel naar het model)
# staart: rode onderkant loopt in het model door (x40-50, onder); in r3 drie paarse onderbrekingen
zet('T1 staart rode onderkant',[(42,53,8),(45,52,8),(47,51,8)])
# vleugel rechts: lichte voorrandstreep dooft in het model naar de vleugelbasis uit (lila boven, middenpaars onder)
zet('T2 voorrandstreep vleugel',[(40,31,5),(40,32,5),(39,33,5),(38,34,5),(37,35,5)])
# vleugel rechts: donkere band onder de lichte voorrand (model 39-43 tegen veld 54) en schaduw in de vleugelwortel achter de bol (model 40-41)
zet('T3 vleugel: band onder voorrand',[(43,27,14),(42,28,14),(42,29,14),(42,30,14),(41,31,14)])
zet('T4 vleugelwortel',[(36,36,14),(37,36,14),(36,37,14),(36,38,14)])
# --- PALET (alleen waarden): paarsen lichter en verder uit elkaar, korst blijft donker; zwart 1 ongewijzigd
NIEUW={2:(40,20,66),3:(60,32,100),14:(84,44,128),4:(112,60,156),5:(146,86,188),6:(198,142,228)}
pal2=list(pal)
for i,c in NIEUW.items(): pal2[3*i:3*i+3]=c
# --- bewijs
assert ((A==0)==(B==0)).all(), 'silhouet veranderd'
def save(arr,p,naam,k=1):
    im=Image.fromarray(arr.astype(np.uint8),'P'); im.putpalette(p+[0]*(768-len(p)))
    if k>1: im=im.resize((64*k,64*k),Image.NEAREST)
    im.save(naam,transparency=0)
save(B,pal2,'ek1.png'); save(B,pal2,'ek1_8x.png',8); save(B,pal,'ek1_donker.png'); save(B,pal,'ek1_donker_8x.png',8)
L=lambda c:.299*c[0]+.587*c[1]+.114*c[2]
out=['indexdiff r3 -> ek1: %d px; silhouet (index 0) identiek'%(A!=B).sum()]
for z in dict.fromkeys(w[0] for w in WIJZ): out.append('%s: %s'%(z,' '.join('(%d,%d) %x->%x'%(x,y,o,n) for zz,x,y,o,n in WIJZ if zz==z)))
out.append('palet (index: r3 -> ek1, helderheid):')
for i,c in NIEUW.items(): out.append('  %x: %s L%d -> %s L%d'%(i,tuple(pal[3*i:3*i+3]),L(pal[3*i:3*i+3]),c,L(c)))
open('diff.txt','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
