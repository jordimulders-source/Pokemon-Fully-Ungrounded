# r3 = r2 + alleen de benoemde keurpunten (keuring_r2), per zone. Geen andere pixel verandert (bewijs onderaan).
# Uit: sprite_r3.png (geindexeerd, index 0 transparant), sprite_r3_8x.png, diff.txt
import numpy as np; from PIL import Image
r2=Image.open('../sprite_r2/sprite_r2.png'); A=np.array(r2).copy(); B=A.copy()
pal=list(r2.getpalette()[:48])
PUNT={}
def zet(lst,p):
    for x,y,v in lst:
        B[y,x]=v; PUNT[(x,y)]=p
# zones (x0,y0,x1,y1) inclusief; buiten deze rechthoeken moet de indexdiff 0 zijn
ZONES={
 '1 rood vlies linkervleugel':  (8,25,15,34),
 '2 paarse spies linkervleugel':(9,22,14,30),
 '3 scheiding kop/vleugel':     (15,25,18,28),
 '4 snuitpunt':                 (15,29,15,29),
 '5 oog':                       (19,29,22,31),
 '6 barstuiteinden':            (19,44,33,51),
 '7 rode scherven vleugelpunt R':(49,24,55,33),
}
# 1. vlies: buitenrand 7 (donkerrood), daarbinnen 9 (lichtoranje) langs de bovenrand, rest 8; zwarte onderlijn (12-13,34) bleef
zet([(8,25,7),
     (8,26,7),(9,26,8),
     (8,27,7),(9,27,9),(10,27,8),
     (9,28,7),(10,28,9),(11,28,8),
     (9,29,7),(10,29,9),(11,29,8),
     (10,30,7),(11,30,8),
     (10,31,7),(11,31,9),(12,31,7),
     (10,32,7),(11,32,9),(12,32,8),
     (11,33,7),(12,33,9),(13,33,8),(14,33,8)],1)
# 2. spies: lila hooglichtstreep 1 px binnen de rechter-/bovenrand (model: streep vlak onder de zwarte lijn), rand zelf donker
zet([(11,24,5),(12,25,5),(13,26,5),(11,23,3),(12,24,3)],2)
# 3. zwarte kopomlijning tegen de donkere vleugel: diagonaal (17,26)-(16,27)-(15,28)
zet([(17,26,1),(16,27,1),(15,28,1)],3)
# 4. snuitpunt: (15,29) kopkleur, alleen (15,30) licht
zet([(15,29,5)],4)
# 5. oog: amandel rij 30 x20-22 + rij 31 x20-21; rij 29 kop/ooglid; (19,31) kop
zet([(21,29,5),(22,29,4),(19,31,4),(20,31,12),(21,31,11)],5)
# 6. barstuiteinden: doorlopende lijnen, tint loopt af van de gloed naar buiten; plaatpunt (V) onder de gloed uit het model
zet([(23,48,11),            # linker gloedrand c-b-b-b-a i.p.v. b-9-b
     (22,50,10),            # barst A (linksonder) a-a-a i.p.v. a-b-a
     (26,48,9),(27,48,8),   # rand + punt van de plaat die in de gloed steekt (model: donkerrode V)
     (26,49,14),(27,49,14), # plaat (paars) onder die punt
     (28,49,9),             # rechterrand van die plaat
     (30,49,10),(30,50,10)],6)# barst C (midden-rechts) d-c-a-a-a-a-a i.p.v. a-9-b-a
# 7. scherven rechtervleugelpunt: donkerrode bovenrand
zet([(53,25,7),(54,25,7),(55,25,7),(53,30,7),(54,30,7)],7)
# 9. palet: donkere paarsen uit elkaar (alleen waarden), lichte hue shift (donker blauwer, licht roziger)
NIEUW={2:(28,14,50),3:(44,24,80),14:(70,36,108),4:(98,52,138),5:(134,76,174),6:(190,134,222)}
for i,c in NIEUW.items(): pal[3*i:3*i+3]=c
# --- bewijs
binnen=np.zeros(A.shape,bool)
for (x0,y0,x1,y1) in ZONES.values(): binnen[y0:y1+1,x0:x1+1]=True
d=A!=B
assert not (d&~binnen).any(), np.argwhere(d&~binnen)
assert ((A==0)==(B==0)).all(), 'silhouet veranderd'
out=['indexdiff r2 -> r3: %d px; buiten de zones: %d px; silhouet (index 0) gelijk: %s'%(d.sum(),(d&~binnen).sum(),((A==0)==(B==0)).all())]
for n,(x0,y0,x1,y1) in ZONES.items():
    p=n.split()[0]; pts=[(x,y) for (x,y),q in PUNT.items() if str(q)==p and A[y,x]!=B[y,x]]
    assert all(x0<=x<=x1 and y0<=y<=y1 for x,y in pts), n
    out.append('punt %-32s zone x%d-%d y%d-%d: %2d px  %s'%(n,x0,x1,y0,y1,len(pts),' '.join('(%d,%d)%x>%x'%(x,y,A[y,x],B[y,x]) for x,y in pts)))
out.append('palet: '+', '.join('%d %s->%s (helderheid %d->%d)'%(i,tuple(r2.getpalette()[3*i:3*i+3]),c,round(np.dot(r2.getpalette()[3*i:3*i+3],[.299,.587,.114])),round(np.dot(c,[.299,.587,.114]))) for i,c in NIEUW.items()))
open('diff.txt','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
im=Image.fromarray(B.astype('uint8'),'P'); im.putpalette(pal+[0]*(768-48)); im.save('sprite_r3.png',transparency=0)
rgb=np.array(im.convert('RGB')); rgb[B==0]=255
Image.fromarray(rgb).resize((512,512),Image.NEAREST).save('sprite_r3_8x.png')
