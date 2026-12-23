"""Gaucho-overworld: Gemini r3 (cel 26, 14x21) -> 16x32, 15 kleuren. Halve cellen: de kleur die het grootste deel van de cel vult.
Hoed (Jordi: "Hoed is een beetje afgekapt in allemaal he", "Nee de onderkant", "De bovenkant is juist gord"): bovenkant blijft het model.
Onderkant: A = model, B = onderste randrij donker, C = donkere rij onder de rand, over de bovenste gezichtsrij (zoals de Hiker), D = zelfde donkere rij, maar hoed 1 rij omhoog zodat het gezicht heel blijft.
Jordi: "C maar de onderste rand moet niet zo breed. Kijk naar de andere sprites": E = C met 8 breed (Hiker, Fisherman), F = C met 6 breed (Gentleman, Camper). E gebruikt."""
import sys; sys.argv=['x','gaucho']; sys.path.insert(0,'docs/concept/sprites/trainers_sielo')
import numpy as np, omzet as z
from PIL import Image
R='docs/concept/sprites/trainers_sielo/gaucho/r3/'
Q=np.array([(255,255,255),(212,220,232),(135,153,172),(170,171,178),(246,199,158),(210,144,113),(124,70,69),(206,183,133),(137,98,79),(179,37,49),(113,27,41),(105,118,134),(75,84,105),(41,48,61),(15,15,23)],float)
b=np.array(Image.open(R+'gemini_overworld.jpg').convert('RGB')).astype(float)
F=[]
for v in range(3):
    g=np.zeros((32,16),int)
    for y in range(32):
        for x in range(16):
            p=b[y*26+3:y*26+23,(v*16+x)*26+3:(v*16+x)*26+23].reshape(-1,3)
            g[y,x]=np.bincount(((p[:,None]-Q)**2).sum(2).argmin(1)+1,minlength=16).argmax()
    # wit buiten het figuur = doorzichtig (vullen vanaf de rand)
    st=[(y,x) for y in range(32) for x in range(16) if y in(0,31) or x in(0,15)]; gez=set()
    while st:
        y,x=st.pop()
        if (y,x) in gez or not(0<=y<32 and 0<=x<16) or g[y,x]!=1: continue
        gez.add((y,x)); g[y,x]=0; st+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    F.append(g)
def hoed(g,k):
    g=g.copy(); rij=lambda y,t: g.__setitem__(y,[0 if c=='.' else int(c,16) for c in t])
    if k=='b': rij(16,'..ffeeeeeeeeff..')
    if k=='c': g[17,3:13]=15
    if k=='e': g[17,4:12]=14   # donkerblauw van de hoed: lichter dan de ogen, zoals bij Hiker en Fisherman
    if k=='f': g[17,5:11]=14
    if k=='d': g[9:16]=g[10:17].copy(); rij(16,'...ffffffffff...')
    return g
def beeld(g): return Image.fromarray(np.vstack([[(232,240,232)],Q])[g].astype('uint8'))
if __name__=='__main__':
    for g in F: print('\n'.join('%2d '%i+''.join('.' if v==0 else '%x'%v for v in r) for i,r in enumerate(g) if i>8)); print()
    V=Image.new('RGB',(4*400,560),(232,240,232))
    from PIL import ImageDraw; d=ImageDraw.Draw(V)
    for n,k in enumerate('acef'):
        d.text((n*400+10,6),k.upper(),fill=(0,0,0))
        for v in range(3): V.paste(beeld(hoed(F[v],k)[7:]).resize((128,200),0),(n*400+v*130+4,24))
    P='graphics/object_events/pics/people/'
    L=[beeld(hoed(F[0],k)) for k in 'acef']
    for q in ('hiker','fisherman','gentleman','expert_m','old_man','sailor'):
        import os
        if not os.path.exists(P+q+'.png'): continue
        i=Image.open(P+q+'.png'); c=i.getpalette(); c[:3]=[232,240,232]; i.putpalette(c); L.append(i.crop((0,0,16,32)).convert('RGB'))
    for n,i in enumerate(L): V.paste(i.resize((144,288),0),(n*158+6,250))
    V.save(R+'hoed.png')
    G=[hoed(f,'e') for f in F]
    OP=dict(voor=["....fdeffeef....","...ffeefffff....","...fff.........."],
     opzij=[["....fdeffeef....","...ffff.feef....","........ffff...."],["....feeffdef....","...feef.ffff....","...ffff........."]])
    S=z.loop(G,OP); z.bewaar(S,Q,R+'uit/overworld.png')
    c=[np.vstack([[(232,240,232)],Q])[S].astype('uint8')]; Image.fromarray(c[0]).resize((1440,320),0).save(R+'loopframes.png')
