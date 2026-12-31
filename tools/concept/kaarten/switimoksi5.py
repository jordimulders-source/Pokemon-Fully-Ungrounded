"""Switi Moksi City, ronde 5 (Jordi, 31 dec, over ronde 4): de huizen van ronde 3 terug met een heel dak en kloppende schaduw (switi_bouw5.py), kronen, struiken
en drie soorten palmen met herkenbare blaadjes, donker bos, strooien parasol in de hoek van La Caltura (switi_natuur5.py). Indeling, boten en kramen van ronde 4.
python3 switimoksi5.py <uitmap>"""
import sys,os
import switimoksi4 as m4, switimoksi2 as z, switi_geb2 as g2, switi_bouw4 as b4, switi_bouw5 as b5, switi_natuur5 as n5
from switimoksi4 import *
b4.kruin=lambda c:n5.kruin5(c)
g2.GEB2.update(b5.GEB5,g_blad=b5.gym); z.SPIEGEL.clear(); z.SPIEGEL.update(mart=0,pc_missie=0,g_blad=0)
_g4=z.geb_; EIGEN=dict(klok=[(-136,-120,8),(-48,-30,12)],markthal=[(-54,None,88)],zuilen=[(-128,-48,56)])     # stukken die niet gespiegeld worden: wijzers, waar op de toonbank
@lru_cache(None)
def geb5(n):
    """rechterhelft = spiegelbeeld van de linker, behalve de deur"""
    if n not in b5.GEB5: return _g4(n)
    o=m4.m3._geb(n); m=o.w//2; oud=o.a.copy(); o.a[:,m:]=o.a[:,:m][:,::-1]
    if n!='ovaal': o.a[-32:,m:m+8]=oud[-32:,m:m+8]
    for a,b,w in EIGEN.get(n,()): o.a[a:b,m:m+w]=oud[a:b,m:m+w]
    return o
z.geb_=geb5
for K_ in(z.NOORD,z.ZUID):
    i=0; L=[]; P_=('palm','palm2') if K_ is z.NOORD else ('palm','palm3')
    for d in K_['dingen']:
        if d[0]=='palm': d=(P_[i%len(P_)],)+d[1:]; i+=1
        if d[:3]==('bougain',38,20): continue
        L.append(d)
    K_['dingen']=L; K_['groen']=tuple(g for g in K_['groen'])
z.MAAT.update(palm2=(4,1),palm3=(3,1)); z.ROND|={'palm2','palm3'}
m4.NIEUW.update(boom=n5.boom5,boom2=n5.boom5,boom3=n5.boom5,bloeiboom=n5.boom5,struik=n5.struik5,bougain=lambda:n5.struik5(n4.ROZE_),bougain2=lambda:n5.struik5(n4.GEELB),palm=n5.palmA,palm2=n5.palmB,palm3=n5.palmC,ter=n5.parasol5,bes2=lambda:b4.kraam4(BLW,('cheri','pinap')))
def bescherm():
    """deuren niet samenvoegen: een klink op de verkeerde tegel valt meteen op"""
    import gba
    for n in(*b5.GEB5,'g_blad'):
        a=z.geb_(n).a; h,w=a.shape[:2]; a=np.where(a[...,3:]>0,a,0)
        for y in range(h-40,h,8):
            for x in range(w//2-8,w//2+8,8): gba.BESCHERM.add(a[y:y+8,x:x+8].tobytes())
        if n=='zuilen': [gba.BESCHERM.add(a[y:y+8,x:x+8].tobytes()) for y in range(16,56,8) for x in(0,8,96,104)]
        if n.startswith('terras'):                                # roze en geel huis: anders neemt de een hoekjes van de ander over
            for y in range(0,h,8):
                for x in range(0,w,8): gba.ZACHT[a[y:y+8,x:x+8].tobytes()]=8.
if __name__=='__main__':
    bescherm()
    U=sys.argv[1]; os.makedirs(U,exist_ok=True); kind=[]
    for nm,d in (('noord',z.NOORD),('zuid',z.ZUID)):
        q=os.fork()
        if not q: z.bouw(nm,d,U); sys.stdout.flush(); os._exit(0)
        kind.append(q)
    [os.waitpid(q,0) for q in kind]; a,b=(Image.open(f'{U}/{n}.png') for n in('noord','zuid')); v=Image.new('RGB',(a.width,a.height+b.height)); v.paste(a,(0,0)); v.paste(b,(0,a.height)); v.save(f'{U}/geheel.png')
