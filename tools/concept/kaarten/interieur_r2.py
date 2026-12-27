"""Proefronde 2 van de interieurs (27 dec): dezelfde zes plekken, nu op echte Game Freak-meubels en -vloeren. python3 -B interieur_r2.py <uitmap> [snel] [naam ...]"""
from interieur import *
def center():
    k=Kamer('center',['..............']*7+['      mm      '],(vloer('P',(2,0)),hx('fff8e0','f8ecc8','e8d4a8','c8ac80')),('glad','teja'),'room',titel='La Caltura: Pokémon Center')
    k.aan(raam('bergen'),1.6,3); k.aan(raam('bergen'),8.0,3); k.aan(st('kaart'),10.9,3)
    k.zet(st('heler2',h='room',p='wit',b='wit'),5,0,2); k.zet(kist(94,9,17,'room','rood',vak=15,bal=True),4,2,6); k.dicht[3:5,5:11]=True; k.op_(bel(),142,24)
    k.zet(st('plantC'),0,0); k.zet(st('plantC'),13,0); k.zet(st('rek'),11,0,2); k.zet(st('automaat',b='turk',r='rood'),10,0,dx=2)
    k.leg(embleem(k.vl[1],48),5,3,dx=8,dy=11); k.leg(kleed(78,46,'room','turk','rood',ruit=False),0,3,dx=5,dy=8); k.zet(st('sofa',h='rood'),1,3,2,dx=4); k.zet(st('glastafel',g='blauw',b='blauw',h='hout'),1,5,2,2,dy=-2,dx=4); k.zet(st('krukR',r='rood',h='rood',b='rood',g='rood'),0,5,dx=5,dy=-5); k.zet(st('krukR',r='rood',h='rood',b='rood',g='rood'),3,5,dx=3,dy=-5)
    k.zet(st('rond',h='hout',n='donker'),11,5,2,2,dy=-2); k.zet(st('krukR',r='turk',h='turk',b='turk',g='turk'),10,5,dy=-6); k.zet(st('krukR',r='turk',h='turk',b='turk',g='turk'),13,5,dy=-6); k.op_(mok('rood'),198,71); k.op_(bordje(),183,73);
    k.achter=[(7,1),(8,1)]; k.npc=[('nurse',7,1,0),('old_man_1',5,4,2),('hiker',9,3,0),('girl_1',11,3,0)]; return k
def wever():
    k=Kamer('wever',['.........   ','.........   ','............','............','............','............','    mm      '],(vloer('F',(1,17)),hx('f4dcb0','e8c898','d4ac78','ac8058')),('glad','room'),'turk',titel='La Caltura: huis van de wever')
    k.aan(raam('bergen',gord='oker'),4.9,3); k.aan(doek('rood','turk','oker'),9.8,3); k.aan(plank(28,(bol_('rood'),2),(bol_('oker'),15)),.1,4)
    k.zet(weefgetouw(),2,0,2,dx=3); k.zet(st('krukY',h='warm'),2,1,dx=10,dy=2); k.zet(st('boekV',g='hout',r='rood',b='turk',h='oker'),0,0,2); k.zet(oven(),7,0,2); k.zet(hout_(1),5,0,2,dx=1) 
    k.leg(kleed(88,48,'room','rood','turk',ruit=False),3,2,dx=4,dy=8); k.zet(st('laag',h='hout'),5,4,2,2,dy=-3); k.zet(st('stoelL',r='turk',h='turk'),4,4,dy=-5,dx=2); k.zet(st('stoelR',r='turk',h='turk'),7,4,dy=-5,dx=-2); k.op_(bordje('oker'),84,51); k.op_(mok('turk'),99,49)
    k.zet(mandje('rood','turk','oker'),0,2,dx=3); k.zet(st('potten',h='teja'),0,5); k.zet(st('potten',h='turk'),1,5)
    k.zet(st('bed1',b='rood',p='rood',h='warm'),10,3,2,2,dx=2); k.zet(st('plantC'),11,5)
    k.npc=[('old_woman',2,2,1),('little_girl',8,2,2)]; return k
def samba():
    k=Kamer('samba',['.............']*7+['     mm      '],(vloer('F',(1,17)),hx('fcecc4','f4dcac','e0bc88','b89068')),('behang','room'),'turk',titel='Rio de Saudade: sambaschool')
    k.aan(raam('zee',gord='roze'),3.9,6); k.aan(raam('zee',gord='roze'),7.2,6); k.aan(slinger(10,('roze','oker','turk')),1.5,0)
    k.zet(kostuum('roze','turk','oker'),0,0,2,dx=8); k.zet(kostuum('turk','roze','oker'),11,0,2,dx=-8)
    k.leg(kleed(120,62,'room','turk','roze'),3,2,dx=-6,dy=6)
    k.zet(trom(20,24,'rood','oker'),0,3,dx=3); k.zet(trom(15,17,'turk','oker'),1,3,dx=5,dy=3); k.zet(trom(20,24,'oker','rood'),0,5,dx=3); k.zet(trom(15,17,'rood','oker'),1,5,dx=5,dy=3)
    k.zet(st('boekV',g='warm',r='roze',b='turk',h='oker'),4,0,2,dx=0); k.zet(st('schooltafel',h='hout'),11,3,2); k.op_(bol_('roze'),180,42); k.op_(bol_('turk'),192,42); k.zet(st('krukY',h='warm'),11,4,dx=8,dy=-2); k.zet(st('sofaV',g='roze'),7,0,3,dx=-4); k.zet(st('plantC'),12,6); k.zet(mandje('roze','oker','turk'),10,6,dx=4)
    k.npc=[('beauty',6,3,0),('girl_3',4,4,3),('little_boy',7,5,1)]; return k
def zout():
    k=Kamer('zout',['   ......   ','   ......   ','............','............','............','............','     mm     '],(vloer('K',(1,0)),hx('f8ecec','ecd8dc','d8bcc8','b49cb0')),('blok','wit'),'wit',licht='wit',titel='Salterra: huis van zout')
    k.aan(raam('zout'),4,3); k.aan(raam('zout'),6.1,3); k.aan(doek('roze','blauw','oker'),.8,3);
    k.zet(kristal('roze'),3,0,dx=3); k.zet(kristal('roze'),8,0,dx=-3); k.zet(kristal('paars'),11,5,dx=-3); k.matk=('blauw','roze')
    k.leg(kleed2(96,50,'blauw','roze','wit'),3,2,dx=0,dy=6); k.zet(kist(34,20,9,'wit'),5,4,2,2,dy=-6); k.zet(kist(15,11,6,'roze','wit'),4,4,dy=-9,dx=-4); k.zet(kist(15,11,6,'roze','wit'),7,4,dy=-9,dx=4); k.op_(bordje('roze'),84,47); k.op_(mok('blauw'),100,49)
    k.zet(st('bed1',b='roze',p='roze',h='wit'),0,3,2,2,dy=-4); k.zet(st('bed1',b='blauw',p='blauw',h='wit'),0,5,2,2); k.zet(st('boekV',g='bleek',r='roze',b='blauw',h='oker'),5,0,2); k.zet(oven('wit'),10,2,2); k.zet(pot('roze','wit'),9,2); k.zet(st('potten',h='roze'),9,5,dx=0)
    k.npc=[('old_man_1',7,2,0),('girl_2',2,4,3)]; return k
def boom():
    k=Kamer('boom',['.............','.............','.............','.............','.............','.............','      mm     '],(vloer('B',(1,0)),hx('ecc898','dcb080','bc8c5c','946844')),('latten','donker'),'warm',licht='warm',buiten=bladeren,titel='Astrazonas: boomhut')
    k.aan(raam('jungle'),2.15,3); k.aan(raam('jungle'),8.95,3); k.zet(stam(h=62),5,0,3,dy=9); k.ob.append((9999,(k.W*P-84)//2,0,kruin(84,36),False))
    k.aan(plank(26,(st('plantC2',n='teja'),0),(pot('oker','teja'),14)),.15,3); k.aan(plank(26,(pot('teja'),0),(st('plantC2',n='teja'),11)),11.2,3); k.zet(st('boekV',g='warm',r='oker',b='turk',h='oker'),0,0,2); k.zet(st('laden',h='hout'),10,0,2,dx=1); k.zet(st('plantC',n='teja'),12,0); k.zet(st('plantC',n='teja'),4,0,dy=2); k.zet(st('plantC',n='teja'),8,0,dy=2)
    k.leg(kleed(76,48,'room','blad','teja',ruit=False),8,2,dx=-6,dy=11); k.zet(st('laag',h='hout'),9,4,2,2,dy=-1,dx=0); k.zet(st('krukW',h='hout',r='teja'),8,4,dy=-6,dx=2); k.zet(st('krukW',h='hout',r='teja'),11,4,dy=-6,dx=-2); k.op_(bordje('teja'),148,55); k.op_(mok('blad'),163,51)
    k.zet(st('bed1',b='blad',p='blad',h='hout'),0,3,2,2,dx=1); k.zet(st('potten',h='teja'),0,5); k.zet(st('potten',h='oker'),1,5)
    k.npc=[('hex_maniac',4,2,0),('little_boy',6,4,0)]; return k
def bladeren(s,m):
    """dicht bladerdak rond de hut (echte Emerald-kruinen uit Fortree)"""
    t=bladtextuur(); H,Q=m.shape; yy,xx=np.mgrid[0:H,0:Q]; R=np.array(hx('4c9058','387850','286048','1c4840')); s.g.a[m,:3]=R[t[(yy+(xx//16%2)*8)%16,xx%16][m]]; s.g.a[m,3]=255
def berghut():
    k=Kamer('berghut',['.............']*6+['     mm      '],(vloer('F',(1,17)),hx('dcac7c','cc9868','ac7850','7c5440')),('stam','warm'),'donker',titel='Helado Heights: berghut')
    k.aan(raam('sneeuw',gord='rood'),2.3,4); k.aan(raam('sneeuw',gord='rood'),9,4); k.zet(haard(),5,0,3); k.zet(hout_(2),8,0,2,dx=-1); k.zet(skis(),0,0,dx=3,dy=-2); k.zet(st('plantC'),12,0)
    k.leg(kleed2(84,50,'rood','teja','room'),4,1,dx=-2,dy=12);k.zet(kist(26,14,7,'hout'),6,2,1,dy=4); k.op_(mok('blauw'),94,31); k.op_(mok('turk'),105,31)
    k.zet(st('stoelL',r='oker',h='oker'),4,2,dx=6,dy=2); k.zet(st('stoelR',r='oker',h='oker'),8,2,dx=-6,dy=2)
    k.zet(st('bed1',b='blauw',p='blauw',h='warm'),0,3,2,2,dx=1,dy=-5); k.zet(st('bed1',b='rood',p='rood',h='warm'),0,5,2,2,dx=1,dy=0)
    k.zet(st('geruit',b='rood',h='hout'),10,4,2,2,dy=-2); k.zet(st('stoelL',r='blauw',h='blauw'),9,4,dy=-6); k.zet(st('stoelR',r='blauw',h='blauw'),12,4,dy=-6); k.op_(bordje(),164,50); k.op_(mok('blauw'),179,46)
    k.npc=[('hiker',7,1,0),('old_man_1',10,2,0)]; return k
KAMERS=[center,wever,samba,zout,boom,berghut]
def poppen(k,im,bo):
    from PIL import Image
    for n,x,y,r in k.npc:
        q=Image.open(echt.REPO+f'graphics/object_events/pics/people/{n}.png'); ix=np.array(q); pal=np.array(q.getpalette()).reshape(-1,3); h=q.height; b=16 if h==32 else h; f=ix[:,min(r,2)*b:min(r,2)*b+b]; f=f[:,::-1] if r==3 else f; X,Y=(x+1)*P+8-b//2,(y+4)*P-h; m=(f>0)&~bo[Y:Y+h,X:X+b]; im[Y:Y+h,X:X+b][m]=pal[f[m]]
    return im
if __name__=='__main__':
    from PIL import Image
    from binnen import bereik
    uit=sys.argv[1]; os.makedirs(uit,exist_ok=True); snel='snel' in sys.argv; nm=[a for a in sys.argv[2:] if a!='snel']
    for f in KAMERS:
        if nm and f.__name__ not in nm: continue
        k=f()
        if snel: k.teken(); im=k.g.a[...,:3].copy(); m=k.b.a[...,3]>0; im[m]=k.b.a[m][:,:3]; ov=np.repeat(np.repeat(k.over,P,0),P,1)&m; im=poppen(k,im,ov); z=bereik(k); print(k.naam,'los',[(int(x-1),int(y-3)) for y,x in zip(*np.nonzero(~k.dicht)) if (x,y) not in z]); Image.fromarray(im).resize((im.shape[1]*3,im.shape[0]*3),0).save(f'{uit}/{k.naam}.png')
    if not snel:                                                  # echte omzetting naar GBA-tegels, per twee kamers één set; beeld teruggelezen
        from binnen import set_maken
        for naam,fs in (('caltura',(center,wever)),('kust',(samba,zout)),('hoog',(boom,berghut))):
            ks=[f() for f in fs]; print(naam,set_maken(naam,ks,f'{uit}/{naam}'))
            for k in ks: im=poppen(k,k.beeld.copy(),k.boven); Image.fromarray(im).resize((im.shape[1]*3,im.shape[0]*3),0).save(f'{uit}/{k.naam}.png')
