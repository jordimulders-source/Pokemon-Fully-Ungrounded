"""Het gras dat om de voeten van de speler beweegt, uit dezelfde graspol als de kaarten (sielo.PLUK, GRASR). 28 dec.
python3 tools/concept/kaarten/graseffect.py  -> graphics/field_effects/pics/{tall_grass,jump_tall_grass}.png + palettes/sielo_grass_*.pal
Kleurnummers 1-5 zijn groen in het algemene palet, dus zonder vrij paletvak blijft het gras gewoon groen."""
from sielo import *
G_=REPO+'graphics/field_effects/'; NAAM=('green','yellow','snow','fairy','mist')
IDX=[(i,i,i) for i in range(1,6)]                             # licht .. donker = kleur 1..5
def blad(c,pts):
    for x,y in pts: c.p(x,y,IDX[0]); c.p(x+1,y,IDX[1]); c.p(x+1,y+1,IDX[2])
def beelden():
    rust=C(16,16); pluk(rust,8,15,IDX); L=[rust]
    op=C(16,16)                                                # opzij geduwd: linkerhelft naar links, rechterhelft naar rechts, hoger
    li=[q[:8]+'.'*7 for q in PLUK]; re=['.'*8+q[8:] for q in PLUK]; pluk(op,5,11,IDX,0,li); pluk(op,11,11,IDX,0,re); pluk(op,8,15,IDX,2); L.append(op)
    for pts in (((1,1),(6,4),(12,2),(9,0)),((2,4),(13,5),(8,2)),((0,7),(14,8))):
        c=C(16,16); pluk(c,8,15,IDX); blad(c,pts); L.append(c)
    return L
def schrijf(naam,L,b,h):
    oud=Image.open(G_+'pics/'+naam); a=np.zeros((h,b*len(L)),np.uint8)
    for i,c in enumerate(L): q=c.a; a[:,i*b:i*b+b]=np.where(q[...,3]>0,q[...,0],0)
    assert oud.size==a.shape[::-1],(oud.size,a.shape); im=Image.fromarray(a,'P'); im.putpalette(oud.getpalette()); im.save(G_+'pics/'+naam)
if __name__=='__main__':
    schrijf('tall_grass.png',beelden(),16,16)
    J=[]
    for pts in (((6,3),(9,2)),((3,1),(7,2),(11,1)),((1,2),(6,0),(13,2)),((0,4),(14,4))):
        c=C(16,8); blad(c,pts); J.append(c)
    schrijf('jump_tall_grass.png',J,16,8)
    for n,R in zip(NAAM,GRASR):
        q=[(0,0,0),*R]+[(0,0,0)]*10; open(G_+f'palettes/sielo_grass_{n}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(map(int,c)) for c in q))
