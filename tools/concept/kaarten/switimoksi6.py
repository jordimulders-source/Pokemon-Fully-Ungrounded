"""Switi Moksi City, ronde 6 (Jordi, 31 dec): de voorwerpen van ronde 5 staan vast (docs/concept/kaarten/switimoksi/bevroren/); alleen gepoetst en platte gebouwen meer diepte
(switi_poets6.py). Zelfde plekken en maten. python3 switimoksi6.py <uitmap>"""
import sys,os,copy
import switimoksi5 as m5, switi_poets6 as p6
from switimoksi5 import *
_s,_g=z.spul,z.geb_
def _ruil(o,n):
    if not os.path.exists(f'{p6.MAP}/{n}.png'): return o
    a=p6.poets(n)
    assert a.shape==o.a.shape,n
    o=copy.copy(o); o.a=a.astype(o.a.dtype); return o
@lru_cache(None)
def spul6(n): return _ruil(_s(n),'s_'+n)
@lru_cache(None)
def geb6(n): return _ruil(_g(n),'g_'+n)
z.spul,z.geb_=spul6,geb6
import veld
_zo=veld.Kaart.zetob
def zetob6(s,o,cx,cy,schaduw='gebouw',*a,**k):
    if o is spul6('bank') or o is spul6('ter'): schaduw='gebouw'      # schaduw over de volle breedte tegen de poten, geen los blokje
    return _zo(s,o,cx,cy,schaduw,*a,**k)
veld.Kaart.zetob=zetob6
def bescherm6():
    m5.bescherm(); import gba
    def zet(o,x0,y0,x1,y1,g=None):
        a=np.where(o.a[...,3:]>0,o.a,0)
        for y in range(y0//8*8,min(y1,o.h),8):
            for x in range(x0//8*8,min(x1,o.w),8):
                k=a[y:y+8,x:x+8].tobytes(); gba.BESCHERM.add(k) if g is None else gba.ZACHT.__setitem__(k,g)
    zet(z.geb_('klok'),40,16,80,104); zet(z.geb_('koepel'),24,40,88,112,6.); zet(z.geb_('koepel'),16,112,96,128); zet(z.spul('keuken'),0,40,80,72); zet(z.spul('struik'),0,0,32,24); zet(z.spul('bougain'),0,0,32,24)
    for nm,vak in(('noord',((512,760,1,1),(64,744,1,1),(624,760,2,1))),('zuid',((320,560,17,8),(880,560,10,5),(688,264,9,5),(552,656,8,3),(584,608,7,3),(616,800,7,3),(288,592,3,3),(624,496,3,3)))):      # ronde schaduwen en kadehoeken
        r=f'{p6.MAP}/../r6/tekening_{nm}.png'
        if not os.path.exists(r): continue
        q=np.array(Image.open(r).convert('RGBA')); q[...,:3]&=0xF8
        for x0,y0,a,b in vak:
            for y in range(y0,y0+b*8,8):
                for x in range(x0,x0+a*8,8): gba.BESCHERM.add(q[y:y+8,x:x+8].tobytes())
    for n in('terras_geel','terras_roze'): zet(z.geb_(n),0,56,80,128)
if __name__=='__main__':
    bescherm6()
    U=sys.argv[1]; os.makedirs(U,exist_ok=True); kind=[]
    for nm,d in (('noord',z.NOORD),('zuid',z.ZUID)):
        q=os.fork()
        if not q: z.bouw(nm,d,U); sys.stdout.flush(); os._exit(0)
        kind.append(q)
    [os.waitpid(q,0) for q in kind]; a,b=(Image.open(f'{U}/{n}.png') for n in('noord','zuid')); v=Image.new('RGB',(a.width,a.height+b.height)); v.paste(a,(0,0)); v.paste(b,(0,a.height)); v.save(f'{U}/geheel.png')
