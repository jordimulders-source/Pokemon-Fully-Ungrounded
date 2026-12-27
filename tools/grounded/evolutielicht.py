"""Tekent het licht achter een evoluerende Pokémon: graphics/evolution_scene/fu_licht.png (240x112, 16 kleuren = betekenis, geen kleur).
Kleur 1-12: stralen, 4 fasen (draaien via paletwissels) x 3 sterktes (binnen, midden, buiten); 13-14: gloed op het platform.
De kleuren zelf maakt src/fu_evolution_light.c uit het type van de Pokémon."""
import os, numpy as np
from PIL import Image
R=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
CX,CY,N=120,44,10                                             # midden van de Pokémon op het platform; aantal stralen
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
yy,xx=np.mgrid[0:112,0:240]; d=np.hypot(xx-CX,(yy-CY)*1.1)
fase=np.floor(((np.arctan2(yy-CY,xx-CX)/(2*np.pi))%1)*N*4).astype(int)%4
sterk=np.clip(np.floor((d-22)/42+(B[yy%4,xx%4]-.5)*.9),0,3).astype(int)   # met een stippelrand tussen de sterktes
a=np.where(sterk<3,1+fase*3+sterk,0)
e=((xx-CX)/60)**2+((yy-66)/12)**2                             # het platform van de tegenstander, in het midden gezet
a[e<1]=13; a[(e<1)&(e>.78)]=14
if __name__=='__main__':
    im=Image.fromarray(a.astype(np.uint8),'P'); im.putpalette([v for i in range(16) for v in (i*17,)*3]); im.save(R+'/graphics/evolution_scene/fu_licht.png',bits=4)
