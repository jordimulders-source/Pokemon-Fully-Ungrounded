"""Front variant B: zelfde pixels, alleen sterkere kleuren (contrast van Emerald, passend bij overworld C). Vanuit de repo-root."""
from PIL import Image
R='docs/concept/sprites/trainers_sielo/hiker/r1/uit/'
N={1:(255,255,255),2:(222,213,197),3:(255,213,74),4:(246,172,123),5:(213,172,90),6:(156,139,115),7:(197,115,82),8:(238,74,57),9:(115,197,82),10:(139,115,57),11:(139,49,41),12:(65,115,49),13:(98,74,41),14:(65,49,32),15:(24,16,24)}
i=Image.open(R+'front.png'); p=i.getpalette()[:48]
for k,c in N.items(): p[3*k:3*k+3]=c
i.putpalette(p); i.save(R+'front_b.png',bits=4)
# C = B met de huid van A (Jordi vroeg om een getinte huid; B maakte hem lichter)
p[12:15]=(219,150,107); p[21:24]=(182,107,77); i.putpalette(p); i.save(R+'front_c.png',bits=4)
