# Gezicht fase 2: oog en mond uit het model overnemen op ek1. python3 maak.py
import numpy as np; from PIL import Image
src=Image.open('../eindkeuring/ek1.png'); A=np.array(src); PAL=src.getpalette()
# oog (beide varianten gelijk): modelcellen, zie NOTITIES
OOG={(21,29):0xb,(22,29):0xb,(20,30):0xc,(21,30):0xd,(22,30):0xd,(20,31):0xc,(21,31):0xc,
     (15,29):0xb}          # verre oog: model 1x2 (x15, y29.4-30.95); (15,30)=c blijft
MOND_ZWART={(16,34):1,(17,35):1,(18,35):1,(19,35):1,(20,35):1,(21,35):1,(22,35):1}
G={
 'g1':{(17,34):0xa,(18,34):0xb,(19,33):0xa,(20,33):0xa,(21,33):9,(22,33):9,(23,32):7,   # lichte lijn
       (19,34):7,(20,34):7,(21,34):7,(22,34):7,(23,33):7},                               # rode band
 'g2':{(17,34):0xa,(18,34):0xb,(19,34):0xa,(20,34):0xa,(21,33):9,(22,33):9,(23,32):7,
       (21,34):7,(22,34):7,(23,33):7,
       (20,33):0xe},   # ek1-oranje boven de lijn weg, zelfde paars als (19,33)
}
for naam,mond in G.items():
    B=A.copy()
    for d in (OOG,MOND_ZWART,mond):
        for (x,y),v in d.items(): B[y,x]=v
    diff=np.argwhere(B!=A)
    assert ((B==0)==(A==0)).all(), 'silhouet veranderd'
    assert all(14<=x<=29 and 26<=y<=36 for y,x in diff), 'buiten de gezichtszone'
    im=Image.fromarray(B,'P'); im.putpalette(PAL); im.info['transparency']=0
    im.save(naam+'.png',transparency=0)
    im.resize((512,512),Image.NEAREST).save(naam+'_8x.png',transparency=0)
    print(naam,len(diff),'px:',' '.join('(%d,%d)%x>%x'%(x,y,A[y,x],B[y,x]) for y,x in diff))
