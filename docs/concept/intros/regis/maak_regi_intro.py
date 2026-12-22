"""Stippenpatronen voor de Regi-transitie (Regiaqua, Regicosmo): graphics/battle_transitions/<naam>.bin/.pal.
Zelfde opbouw als regirock/regice/registeel: elke stip = 4x4 tiles uit regis.png, palet 15. De plekken zijn gemeten uit de
frontsprite (af/<naam>.png): 1 spritepixel = 2 tiles in de breedte. r2: de sprite staat schuin, het patroon is recht van voren:
elke rij gespiegeld rond kolom 13 (midden van het scherm), rijen op gelijke afstand. Draaien vanuit de repo; maakt ook voorbeeld.png."""
import numpy as np
from PIL import Image
G='graphics/battle_transitions/'
STIP=[[r*16+c+1 for c in range(4)] for r in range(4)]
# (rij, kolom) van de linkerbovenhoek van elke stip
PLEK={'regiaqua':[(2,13),(8,4),(8,10),(8,16),(8,22),(14,8),(14,18)],
      # vier rijen passen net (0-18); de transitie schuift de laag 4 px omlaag zodat hij in het midden staat
      'regicosmo':[(0,6),(0,20),(5,13),(10,3),(10,23),(15,9),(15,17)]}
PAL={'regiaqua':[(24,206,186),(0,54,58),(8,78,70),(16,157,140),(24,236,210),(24,236,210),(100,246,224),(176,255,236),(255,255,255)],
     'regicosmo':[(104,184,204),(20,48,72),(40,72,71),(80,144,141),(120,216,212),(120,216,212),(166,228,232),(214,238,246),(255,255,255)]}
def lees_pal(n): return [tuple(map(int,l.split())) for l in open(G+n+'.pal').read().split('\n')[3:19]]
def beeld(n):
    im=np.array(Image.open(G+'regis.png')); p=lees_pal(n); m=np.fromfile(G+n+'.bin','<u2').reshape(32,32)
    o=np.zeros((160,240,3),'u1')+np.array([90,140,90],'u1')
    for y in range(20):
        for x in range(30):
            t=int(m[y,x])&1023; ty,tx=divmod(t,16)
            for j in range(8):
                for i in range(8):
                    v=im[ty*8+j,tx*8+i]
                    if v&15: o[y*8+j,x*8+i]=p[v&15]
    return Image.fromarray(o)
for n in PLEK:
    m=np.zeros((32,32),'<u2'); ref=np.fromfile(G+'regirock.bin','<u2').reshape(32,32)
    blok=ref[2:6,6:10]                      # echte stip van Regirock
    m[:]=ref[0,0]
    for r,k in PLEK[n]: m[r:r+4,k:k+4]=blok
    m.tofile(G+n+'.bin')
    # indeling (8 = rand-tint .. 15 wit) als bij de andere Regi's
    open(G+n+'.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in [(0,0,0)]*7+PAL[n]))
W=Image.new('RGB',(240*5,160))
for i,n in enumerate(('regirock','regice','registeel','regiaqua','regicosmo')): W.paste(beeld(n),(240*i,4 if n=='regicosmo' else 0))
W.save('docs/concept/intros/regis/voorbeeld.png')
