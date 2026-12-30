"""Switi Moksi City, ronde 3: boten, gym, fornuis en deuren uit switi_geb3.py, minder herhaling, vollere zandwijk. Bouwt voort op switimoksi2.py.
python3 switimoksi3.py <uitmap>"""
import sys,os
import switimoksi2 as z, switi_geb2 as g2, switi_geb3 as g3
from switimoksi2 import *
g2.GEB2.update(g3.GEB3); g2.SPUL2.update(g3.SPUL3); z.SPIEGEL.update(galerij=0,galerijg=0,balkonr=0,g_blad=0); z.roeier=lambda *a:None
_geb=z.geb_
@lru_cache(None)
def geb3(n):
    """de deur zelf niet spiegelen: anders is de klink weg"""
    o=_geb(n)
    if n in('trapgevel','bamboe','klok','koepel'):
        q=z.SPIEGEL.pop(n); _geb.cache_clear(); p=_geb(n); z.SPIEGEL[n]=q; m=o.w//2; o.a[-32:,m:m+8]=p.a[-32:,m:m+8]
    return o
z.geb_=geb3
_spul=z.spul
@lru_cache(None)
def spul3(n):
    if n!='bes4': return _spul(n)
    o=_spul('bes'); q=C(o.w,o.h); q.__dict__.update({a:b for a,b in o.__dict__.items() if a!='a'}); q.a=o.a.copy(); return z.wissel(q,ROOD,OKER)
z.spul=spul3; z.MAAT['bes4']=(3,2)
def zonder(L,*weg): return [d for d in L if d[:3] not in weg]
N=dict(z.NOORD); N['huizen']=(('terras_roze',4,12),('winkel',9,12),('balkon2',14,11),('klok',23,12),('balkonr',31,12),('galerij',37,12),('terras_geel',45,12),
  ('pc_missie',5,25),('mart',13,25),('zuilen',39,25),('koepel',46,26),
  ('galerij',4,39),('terras_geel',12,39),('balkonr',17,39),('winkel',22,39),('balkon2',34,39),('terras_roze',39,39),('galerij',44,39))
N['dingen']=zonder(z.NOORD['dingen'],('palm',25,33),('bes',7,45),('bes',21,45),('bes',39,45),('palm',11,31))+[('bes4',7,45,'-'),('bes4',21,45,'-'),('bes',39,45,'-'),('palm',9,31,'-')]
N['dingen']=[d for d in N['dingen'] if d[0]!='reus']+[('palm',x,y,'-') for x,y in((16,19),(19,20),(22,21),(33,20),(36,19),(35,21))]
N['dingen']=[(('lelie',)+d[1:] if d[0]=='lelieb' else d) for d in N['dingen']]
Z_=dict(z.ZUID); Z_['huizen']=(('g_blad',11,23),('markthal',32,23),('punt',47,23),('punt',5,38),('ovaal',12,37),('bamboe',17,44),('galerij',29,42),('ovaal',36,38),('punt',43,39),('bamboe',49,43))
Z_['dingen']=zonder(z.ZUID['dingen'],('krat',23,36),('krat',25,40),('banaan',25,45),('bes2',42,30),('vanen',24,24),('vanen',8,24),('banaan',53,34),('bougain',40,35),('bougain',15,11))+[('reus',22,36,'-'),('bank',19,36,'-'),('was',10,41,'-'),('krat',37,42,'-'),('bes4',42,30,'-'),('banaan',54,36,'-'),('was',42,46,'-'),('krat',26,45,'-'),('bank',35,45,'-'),('banaan',14,46,'-'),('bougain',26,40,'-')]
Z_['erf']=((29.,41.,26.,7.5),(12.,37.,9.,5.),(48.,39.,10.,6.5)); Z_['steiger']=((36,3,37,8),(18,3,19,7)); Z_['volk']=tuple(v for v in z.ZUID['volk'] if v[0] not in('twin','gaucho','boy_1'))+(('boy_1',9,10,3),('twin',24,39,0),('little_boy',26,38,2),('gaucho',41,42,0),('old_woman',21,37,3),('boy_3',12,43,1))
N['mon']=tuple(('slaking',20,23,0) if m[0]=='slaking' else m for m in z.NOORD['mon']); z.MAAT.update(kano=(4,1)); z.NOORD.clear(); z.NOORD.update(N); z.ZUID.clear(); z.ZUID.update(Z_)
if __name__=='__main__':
    U=sys.argv[1]; os.makedirs(U,exist_ok=True); kind=[]
    for nm,d in (('noord',z.NOORD),('zuid',z.ZUID)):
        q=os.fork()
        if not q: z.bouw(nm,d,U); sys.stdout.flush(); os._exit(0)
        kind.append(q)
    [os.waitpid(q,0) for q in kind]; a,b=(Image.open(f'{U}/{n}.png') for n in('noord','zuid')); v=Image.new('RGB',(a.width,a.height+b.height)); v.paste(a,(0,0)); v.paste(b,(0,a.height)); v.save(f'{U}/geheel.png')
    if len(sys.argv)<3: z.film(U)
