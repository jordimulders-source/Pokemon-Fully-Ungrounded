"""Switi Moksi City, ronde 4 (Jordi, 31 dec): alle gebouwen, kramen, bomen, struiken en boten opnieuw in de stijl van La Caltura (lijn van 1 pixel, schone vlakken).
Echte overworldsprites in de boten en achter de kramen. Bouwt voort op de indeling van switimoksi3.py.
python3 switimoksi4.py <uitmap> [snel]"""
import sys,os
import switimoksi3 as m3, switimoksi2 as z, switi_geb2 as g2, switi_bouw4 as b4, switi_natuur4 as n4
from switimoksi2 import *
B=b4
_g={tuple(q[:3]) for q in sg.GROENL[:4]}; _n={a:b for a,b in zip(*z.TINT[0]) if tuple(a) not in _g}; z.TINT[:]=[(list(_n),list(_n.values()))]      # donkergroen blijft donkergroen
g2.GEB2.update(balkon2=B.koloniaal,balkonr=lambda:B.koloniaal(B.PAN),galerij=B.galerij,winkel=B.chinees,terras_geel=B.winkelhuis,terras_roze=lambda:B.winkelhuis(B.ROZE,B.GROENL,B.BLW),
  bamboe=B.javaans,punt=B.marron,ovaal=B.hut4,zuilen=B.zuilen4,klok=B.klok4,koepel=B.koepel4,markthal=B.markthal4,g_blad=B.gym4)
z.SPIEGEL.clear(); z.SPIEGEL.update({n:0 for n in('mart','pc_missie','balkon2','balkonr','galerij','winkel','bamboe','punt','ovaal','zuilen','klok','g_blad','koepel')})
@lru_cache(None)
def geb4(n):
    """rechterhelft is het spiegelbeeld van de linker (halveert de tegels); de deur, het bord en de wijzers houden hun eigen tekening"""
    if n not in z.SPIEGEL or n in('mart','pc_missie'): return m3._geb(n)
    y=z.SPIEGEL.pop(n); m3._geb.cache_clear(); o=m3._geb(n); z.SPIEGEL[n]=y; m=o.w//2; oud=o.a.copy(); o.a[:,m:]=o.a[:,:m][:,::-1]
    if n!='ovaal': o.a[-32:,m:m+8]=oud[-32:,m:m+8]
    if n=='klok': o.a[-144:-120,m:m+8]=oud[-144:-120,m:m+8]
    if n=='g_blad': o.a[-76:-32,m:m+24]=oud[-76:-32,m:m+24]
    return o
z.geb_=geb4
boot=n4.boot4
for K_ in(z.NOORD,z.ZUID):
    L=[]
    for d in K_['dingen']:
        if d[0]=='palm':
            if d[1:3] in((24,45),(14,45)): continue
            if K_ is z.NOORD and d[1] in(36,37) and d[2] in(19,20): L.append(('bougain',38,20,'-')); continue
            d=None if d[1:3]==(42,45) else ('palm',d[1]-1,d[2],'-')
            if not d: continue
        if d[0]=='banaan': d=('palm',d[1],d[2],'-')
        if d[0]=='palm' and d[1:3] in((21,21),(34,21)): continue
        if d[:3] in(('bank',19,36),('bank',35,45)): continue
        if d[0]=='reus': d=('reus',20,36,'-')
        if d[1:3] in((10,28),(22,28)) and d[0]=='bougain': continue
        if d[0]=='palm' and d[1:3] in((6,17),(4,27),(32,20),(44,45),(43,45)): continue
        if d[:3]==('bougain',52,16): d=('bougain',50,16,'-')
        if K_ is z.NOORD and d[0][:3]=='bes': d=(d[0],d[1],44,'-')
        L.append(d)
    K_['dingen']=L
z.NOORD['groen']=tuple(g for g in z.NOORD['groen'] if g[0]!='struik' or g[2]<10)
VERZET={('fat_man',38,28):(33,29),('woman_2',42,28):(51,29)}; z.NOORD['volk']=tuple((v[0],*VERZET.get(v[:3],v[1:3]),v[3]) for v in z.NOORD['volk'])
z.ZUID['mon']=tuple(('ducklett',52,6,3) if m[0]=='ducklett' else m for m in z.ZUID['mon'])
z.ZUID['erf']+=((42.,33.,4.,2.5),)
z.MAAT.update(reus=(9,2))
z.ROND|={'reus','struik','ter','kop'}; z.HALDICHT=True
N_,Z_=z.NOORD,z.ZUID
N_['mon']=tuple(('squawkabilly',25,41,0) if m[0]=='squawkabilly' else m for m in N_['mon'])
N_['volk']=tuple((n,x,45,r) if y==46 and r==1 else (n,x,y,r) for n,x,y,r in N_['volk']); N_['varen']=tuple(('bus',35,16) if v[0]=='bus' else v for v in N_['varen'])
N_['straat']=tuple(s for s in N_['straat'] if s[1:]!=((5,27),(5,33),(5,39))); N_['huizen']=tuple(('koepel',47,26) if h[0]=='koepel' else h for h in N_['huizen'])
N_['groen']=tuple(('struik',5,2,41,5,6,3) if g[:3]==('struik',5,2) else g for g in N_['groen'])
Z_['steiger']=((36,3,37,7),(18,3,19,7)); Z_['dingen']+=[('kop',36,3,'-'),('kop',18,3,'-')]; Z_['vloer']+=((31,19,43,23),)
Z_['mon']=tuple(('ducklett',53,3,3) if m[0]=='ducklett' else ('slaking',26,16,0) if m[0]=='slaking' else m for m in Z_['mon']); Z_['varen']=tuple(('taxi',12,5) if v[0]=='taxi' else v for v in Z_['varen'])
Z_['groen']=tuple(('struik',5,14,39,20,7,4) if g[0]=='struik' else g for g in Z_['groen'])
def kade(k,m):
    """kademuur met voegen; geen losse grasrandjes waar de straat de kade raakt"""
    a=k.g.a[...,:3]; muur=m&(a==np.array(RIV[4][:3])).all(-1); d=np.cumsum(muur,0)
    voeg=muur&((d==1)|(d==5)|((k.xx+(d>5)*8)%16==0)); k.zet(voeg,RIV[3]); k.zet(muur&(d==1),KLINK[3])
    nabij=np.zeros_like(m); 
    for y in range(-14,15): nabij|=sh(m,y,0)
    pc=np.kron(k.padcel,np.ones((P,P),bool)); g_=np.isin((a[...,0].astype(int)<<16)|(a[...,1].astype(int)<<8)|a[...,2],[q[0]<<16|q[1]<<8|q[2] for q in GRAS]); k.zet(nabij&pc&g_&~m,KLINK[1])
z.KADE=kade
import veld
def aarde4():
    t=np.ones((16,16),int)
    for x,y,b in((3,4,2),(11,11,2)): t[y,x:x+b]=2; t[y-1,x]=0
    return t
veld.aarde=aarde4
VERK=('man_3','woman_5','old_woman','boy_2','man_1','girl_1','old_man','woman_2')
for K_ in(z.NOORD,z.ZUID):                                      # achter elke kraam een verkoper, achter de pan de kok
    st=[d for d in K_['dingen'] if d[0][:3]=='bes']; K_['volk']=tuple(v for v in K_['volk'] if v[0]!='cook')+tuple((VERK[i%8],x+1,y-1,0) for i,(n,x,y,*_) in enumerate(st))
    K_['volk']+=tuple(('cook',x+3,y-1,0) for n,x,y,*_ in K_['dingen'] if n=='keuken')
z.ZUID['volk']+=tuple((VERK[(i+3)%8],x+q,y-1,0) for n,x,y in z.ZUID['huizen'] if n=='markthal' for i,q in enumerate((2,5,8)))
NIEUW=dict(boom=n4.boom4,boom2=lambda:n4.boom4(n4.DIEP,1),boom3=n4.boom4,reus=lambda:spiegel4(B.reus4()),bloeiboom=n4.boom4,struik=n4.struik4,bougain=lambda:n4.struik4(n4.ROZE_),bougain2=lambda:n4.struik4(n4.GEELB),palm=n4.palm4,
  bes=lambda:B.kraam4(ROOD,('cheri','pinap')),bes2=lambda:B.kraam4(BLW,('oran','watmel')),bes3=lambda:B.kraam4(B.GROENL,('watmel','cheri')),bes4=lambda:B.kraam4(B.GOUD_,('cheri','pinap')),keuken=B.pot4,krat=B.krat4,ter=B.terras4,bus=B.bus4,riet=B.riet4,lelie=B.lelie4,lelieb=B.lelie4,kop=B.meerpalen,
  taxi=lambda:boot('rood',[('woman_2',24,0),('man_3',40,0)],True),taxi2=lambda:boot('blauw',[('girl_3',24,0),('old_man',40,3)],True),korjaal2=lambda:boot('groen',[('fisherman',32,3)]),korjaal=lambda:boot('rood',[('woman_5',20,3)],lading=lading))
def spiegel4(o): m=o.w//2; o.a[:,m:]=o.a[:,:m][:,::-1]; return o
def lading(c,cy):
    """twee kratten met bessen op de vloer van de boot"""
    for x,n in((29,'pinap'),(43,'oran')): c.r(x,cy-6,x+13,cy+4,HOUT[4]); c.r(x+1,cy-5,x+12,cy+4,HOUT[2]); B.vul(c,x-1,16,n,cy-6)
_sp=z.spul
@lru_cache(None)
def spul4(n): return bescherm(NIEUW[n]()) if n in NIEUW else _sp(n)
z.spul=spul4; z.roeier=lambda *a:None
z.MAAT.update(palm=(4,1),bougain=(2,1),bougain2=(2,1),struik=(2,1),keuken=(5,1),kop=(2,1),bes=(3,1),bes2=(3,1),bes3=(3,1),bes4=(3,1))
if __name__=='__main__':
    U=sys.argv[1]; os.makedirs(U,exist_ok=True); kind=[]
    for nm,d in (('noord',z.NOORD),('zuid',z.ZUID)):
        q=os.fork()
        if not q: z.bouw(nm,d,U); sys.stdout.flush(); os._exit(0)
        kind.append(q)
    [os.waitpid(q,0) for q in kind]; a,b=(Image.open(f'{U}/{n}.png') for n in('noord','zuid')); v=Image.new('RGB',(a.width,a.height+b.height)); v.paste(a,(0,0)); v.paste(b,(0,a.height)); v.save(f'{U}/geheel.png')
    if len(sys.argv)<3: z.film(U)
