# Vleugel rechts (V) en links (W): vlak = W1 waar het model licht is (vlaklum >= drempel), W2 waar het donkerder is
# en als sikkel langs de schaduwrand (pixel met zwarte buitenlijn rechts/onder of rechtsonder); aders (r2 'a' binnenin) = W3.
import numpy as np; from PIL import Image
from kleur import W1,W2,W3,ZW
A=np.load('stap2.npy'); R=np.array(Image.open('../r2/langpootmug.png')); G=np.load('groepen.npy'); V=np.load('vlaklum.npy')
import kop  # noqa (stap2 is al gemaakt; alleen voor volgorde)
A=np.load('stap2.npy')
DR={'V':118,'W':165}
for y,x in zip(*np.where(np.isin(G,['V','W']))):
    if A[y,x] not in (W1,W2): continue
    zw=[A[y+dy,x+dx]==ZW for dy,dx in ((0,1),(1,0))]
    sik=any(zw)
    A[y,x]=W1 if (V[y,x]>=DR[G[y,x]] and not sik) else W2
np.save('stap3.npy',A)
