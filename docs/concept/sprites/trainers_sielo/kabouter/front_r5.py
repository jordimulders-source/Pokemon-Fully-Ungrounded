"""Kabouter r5 (af): r4 versie A met alleen de ogen uit Jordi's Gemini-model r5; de 12 veranderde pixels liggen allemaal in de ogen. Uit de repo-root."""
import numpy as np
from PIL import Image
K='docs/concept/sprites/trainers_sielo/kabouter/'; i=Image.open(K+'r4/front_a.png'); a=np.array(i); b=a.copy()
OOG={(20,31):2,(21,31):10,(26,31):10,(27,31):2,(20,32):1,(21,32):15,(22,32):9,(25,32):8,(26,32):15,(27,32):1,(28,32):10,(20,33):1,(21,33):10,(26,33):15,(27,33):1,(28,33):10}
for (x,y),v in OOG.items(): b[y,x]=v
n=Image.fromarray(b,'P'); n.putpalette(i.getpalette()); n.save(K+'af/kabouter.png',bits=4); print('gewijzigd',int((a!=b).sum()))
