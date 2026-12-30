"""Switi Moksi City (gym 7), eerste schets: het centrum en de waterkant, twee kaarten die midden op de brede rivier naadloos op elkaar aansluiten.
python3 switimoksi.py <uitmap> -> geheel.png, noord.png, zuid.png, scherm_*.png (teruggelezen uit de GBA-bestanden)"""
import sys,os
from bouwer import *
import veld,gba,jungle,spullen,markt,spullen10 as s10,switi_geb as sg
from parasol import terras2
from functools import lru_cache
KLINK=hx('f8e8c8','f0d8b0','e8c8a0','d0a880','684840'); RIV=hx('e0f8f8','a0e0e8','60b8d0','4088b0','285078')
W=60
@lru_cache(None)
def spul(n):
    K=dict(lamp=markt.lantaarn,vlag=lambda:spullen.vlagmast(ROOD),bank=s10.zitbank,bak=s10.bak10,bakr=lambda:s10.bak10(s10.B3),bes=lambda:s10.kraam10(ROOD,'bes'),drank=lambda:s10.kraam10(BLW,'drank'),kar=s10.kar10,ter=lambda:terras2('kruk',ROOD),
        vaten=spullen.vaten,krat=s10.kratten10,kano=jungle.kano,lelie=jungle.lelie,boom=lambda:tree(1,None,R=BLAD),boom2=lambda:tree(2,None,R=BLAD),was=s10.was,struik=lambda:bush(1),bloem=lambda:__import__('spullen9').bloemen(ROOD),palm=lambda:sg.palm(),slinger=spullen.slinger)
    return bescherm(K[n]()) if n in('lamp','bank','bak','bakr','bes','drank','krat') else K[n]()
@lru_cache(None)
def leuning(rechts):
    """stuk brugleuning van een cel: ligger met bovenkant en een paal"""
    c=C(16,16); x=10 if rechts else 0; c.r(x,0,x+5,15,HOUT[4]); c.r(x+1,0,x+3,15,HOUT[1]); c.r(x+1,0,x+1,15,HOUT[0]); c.r(x+4,0,x+4,15,HOUT[2]); c.r(x,5,x+5,10,HOUT[4]); c.r(x+1,6,x+4,8,HOUT[0]); c.r(x+1,9,x+4,9,HOUT[2]); return c
@lru_cache(None)
def geb_(n):
    o=sg.GEBS[n]() if n in sg.GEBS else GEB[n](); on=np.flatnonzero(o.a[...,3].any(1))[-1]+1; q=C(o.w,on); q.a=o.a[:on].copy(); o=q; w=(o.w+15)//16      # geen lege rijen onderaan: de deur staat op de stoep
    if w%2==0: w+=1
    h=(o.h+7)//8*8; c=C(w*16,h); d=(c.w-o.w)//2; c.a[h-o.h:,d:d+o.w]=o.a; m=c.w//2
    if n in SPIEGEL: y0=SPIEGEL[n]; c.a[y0:,m:]=c.a[y0:,:m][:,::-1]      # rechterhelft = linkerhelft gespiegeld: scheelt de helft van de tegels
    return bescherm(c) if n in('laag','laag_groen','markthal','puntdak','mart','pc_missie','kookpot') else c
SPIEGEL=dict(koepel=0,zuilen=0,joglo=0,laag=0,laag_groen=0,puntdak=0,g_blad=104,toko=0)
MAAT=dict(lamp=(1,1),vlag=(1,1),bank=(2,1),bak=(2,1),bakr=(2,1),bes=(3,2),drank=(3,2),kar=(3,2),ter=(3,2),vaten=(2,1),krat=(2,1),was=(5,1),struik=(1,1))
def boven_(p,x0,x1,h):
    """onderste rij voor iets dat met zijn voorkant aan de straat bij rij h staat"""
    y=[min((q for q in range(max(0,h-5),min(p.shape[0],h+6)) if p[q,x]),default=99) for x in range(x0,x1)]; return min(y)-1
def onder_(p,x0,x1,h):
    y=[max((q for q in range(max(0,h-5),min(p.shape[0],h+6)) if p[q,x]),default=0) for x in range(x0,x1)]; return max(y)
def kaart(naam,H,straat,rond_,water,brug,huizen,dingen,bos,volk,varen,groen,steiger=(),vloer=(),grijs=None):
    k=Kaart(W,H,naam); G=GRAS; k.ramps=[G,KLINK,RIV]; k.zuinig=k.vastrots=True; k.padramp=[KLINK]; k.gras(np.ones((k.ph,k.pw),bool),G,6,5)
    p=np.zeros((H,W),bool)
    for b,*pts in straat: p|=weg(W,H,pts,b=b)
    for cx,cy,a,b in rond_: yy,xx=np.mgrid[0:H,0:W]; p|=((xx-cx)/a)**2+((yy-cy)/b)**2<=1
    kant,pts=water; l=lijn(W,pts); yy=np.arange(H)[:,None]; nat=yy>l[None] if kant=='Z' else yy<l[None]; br=k.m(*brug); basis=schoon(p&~nat); p|=k.m(*vloer); p&=~nat; p=schoon(p)
    for q in jungle.stukken(~p&~nat):                           # geen losse graspollen midden in de straat
        if q.sum()<14: p|=q
    for n,x,y in huizen:                                       # stoep van de deur tot de straat
        w=geb_(n).w//16; q=y+1
        if n!='kookpot':
            while q<H and not basis[q,x+w//2-1:x+w//2+2].all() and q<y+6: p[q,x+w//2-1:x+w//2+2]=True; q+=1
    p&=~nat; k.pad(p,KLINK,G,'keienvol',4)
    if grijs:                                                  # plein rond de pot: grijze steen in een kring
        cx,cy,a,b=grijs; gm=((k.xx-cx)/a)**2+((k.yy-cy)/b)**2; tg=lambda m,f:np.kron(f(m.reshape(k.H*2,8,k.W*2,8),(1,3)),np.ones((8,8),bool)); k.zet(tg(gm<=1,np.any)&~tg(gm<=.965,np.all),KLINK[1]); k.zet(gm<=1,KLINK[3]); k.zet(gm<=.965,STEEN[1]); X_,Y_=k.xx,k.yy; bin=tg(gm<=.965,np.all); k.zet(bin&((Y_%16==15)|((X_+Y_//16%2*8)%16==15)),STEEN[2]); k.zet(bin&((Y_%16==0)|((X_+Y_//16%2*8)%16==0)),STEEN[0])
    kade=(sh(np.kron(nat,np.ones((P,P),bool)),0,0))
    kade=rond(nat,6); k.water(kade,RIV,True,9); k.dicht|=nat; k._vrij=kade; k.nat|=kade
    jungle.vlonder(k,br|k.m(*steiger)); k.nat[np.kron(br,np.ones((P,P),bool))]=False; br=br|k.m(*steiger); k.nat[np.kron(br,np.ones((P,P),bool))]=False; k.dicht[br]=False; k.bezet|=br
    vast=k.m(*brug); rand=0 if kant=='N' else H-1; bron=2 if kant=='N' else H-3      # over de kaartgrens heen lopen de planken gewoon door
    for x in np.flatnonzero(vast[rand]):
        for y in ((0,1) if kant=='N' else (H-1,H-2)): k.g.a[y*P:y*P+P,x*P:x*P+P]=k.g.a[bron*P+(y%2)*0:bron*P+P,x*P:x*P+P]
    xs=np.flatnonzero(vast[rand]); sm=np.zeros((k.ph,k.pw),bool); sm[:,(xs[-1]+1)*P:(xs[-1]+1)*P+6]=True; k.zet(sm&kade&(k.g.a[...,:3]!=np.array(RIV[4][:3])).any(-1)&(k.g.a[...,:3]!=np.array(RIV[3][:3])).any(-1),RIV[3])
    for A,B in zip(jungle.JW,RIV):                             # water rond de steigerpalen in de kleur van deze rivier
        k.g.a[(k.g.a[...,:3]==np.array(A[:3])).all(-1)&np.kron(sh(k.m(*steiger),1,0),np.ones((P,P),bool)),:3]=B[:3]
    for y in np.flatnonzero(vast.any(1)):
        for x,o in ((xs[0],leuning(0)),(xs[-1],leuning(1))): k.zetob(o,x,y,None)
    k.p=p|br; k.bezet|=br; k.p=p|br
    for n,x,y in huizen:
        o=geb_(n); w=o.w//16
        if n=='kookpot': k.zetob(o,x,y,None,(5,3))
        elif n=='markthal': k.zetob(o,x,y,'gebouw',(11,4)); k.dicht[y-1:y+1,x+4:x+7]=False
        else: k.zetob(o,x,y,'gebouw',(w,6 if n=='g_blad' else 5 if o.h>120 else 4),deur=x+w//2)
    k.fout=[]
    def ding(n,x,y):
        a,b=MAAT[n]; vol=k.dicht[y-b+1:y+1,x:x+a].any() or k.bezet[y,x:x+a].any()
        if vol: k.fout.append((n,x,y))
        o=spul(n); k.zetob(o,x,y,None if n=='vlag' else 'rond' if n in('lamp','struik','bank') else 'gebouw',(a,b)); 
    for n,x,y,z in dingen: a,b=MAAT[n]; ding(n,x,y if z=='-' else boven_(basis,x,x+a,y) if z=='b' else onder_(basis,x,x+a,y)+b)
    for n,x,y in varen: k.zetob(spul(n),x,y,None)
    bm=np.zeros((H,W),bool)
    for q in bos: bm|=vlek(W,H,*q,seed=int(q[0]),ruw=.3) if isinstance(q[0],float) else k.m(q)
    vrij_=~(k.p|nat|k.bezet); vrij_&=~sh(k.p,-1,0); vol_=k.p|k.bezet; vol_|=sh(vol_,0,-1); vrij_&=~sh(vol_,1,0)&~sh(vol_,2,0); jungle.bosrand(k,bm&vrij_,[spul('boom'),spul('boom2')])
    r=random.Random(4)
    for n,x0,y0,x1,y1,dx,dy in groen:                          # rijen palmen, struiken of bloemen, alleen waar het vrij is
        for j,y in enumerate(range(y0,y1+1,dy)):
            for x in range(x0+(j%2)*(dx//2),x1+1,dx):
                o=spul(n); b=(o.w+15)//16
                if x+b<=W and leeg(k,k.p|nat)[y,x:x+b].all() and not(o.h>32 and k.bezet[y-3:y+1,max(0,x-1):x+b+1].any()): k.zetob(o,x,y,'rond' if o.h>32 else None); k.dicht[y,x:x+b]=n!='bloem'
    k.volk=volk; return k
# ---- het centrum: rotonde met de grote pot, twee straten, kade
NH=47
NOORD=dict(H=NH,straat=((3,(4,14),(10,12),(20,11),(30,13),(42,12),(49,14),(52,18),(53,23),(51,26)),(3,(0,25),(10,26),(20,25),(30,24),(40,26),(51,26)),(3,(19,0),(21,4),(18,8),(20,11)),(4,(28,13),(27,16),(28,20)),(4,(28,27),(28,40)),(3,(4,14),(3,19),(4,25)),(3,(4,26),(4,31),(5,35),(14,37),(28,36),(40,37),(50,35),(53,36)),(3,(51,26),(54,30),(53,36))),
 rond_=((29.5,24.5,8.6,6.2),),grijs=(480,400,116,84),vloer=((5,22,24,26),(35,22,54,27),(6,28,54,38),(24,16,34,20),(8,38,52,41),(4,9,18,13),(23,9,52,14),(51,20,54,26)),water=('Z',[(0,38),(6,39),(14,40),(26,39),(34,39),(42,40),(52,38),(59,38)]),brug=((28,39,31,NH),),steiger=((14,39,15,43),(43,39,44,42)),
 huizen=(('heren',4,12),('laag',9,11),('toko',14,10),('heren_blauw',24,10),('laag_groen',32,11),('heren',37,11),('toko',42,11),('laag',47,12),
  ('pc_missie',6,24),('mart',14,24),('zuilen',38,23),('koepel',45,25),('kookpot',27,26),
  ('laag',7,33),('heren_blauw',12,35),('laag_groen',17,35),('laag_groen',34,35),('heren',39,35),('toko',44,34),('laag',49,35)),
 dingen=[('lamp',x,16,'-') for x in(10,20,36)]+[('lamp',x,26,'-') for x in(5,13,20,37)]+[('ter',22,31,'-'),('bank',22,20,'-'),('bank',35,20,'-'),('bak',24,18,'-'),('bakr',33,18,'-'),('vlag',25,16,'-'),('vlag',34,16,'-'),('krat',22,35,'-'),('krat',32,35,'-'),('lamp',26,33,'-'),('lamp',32,33,'-'),
  ('bak',22,38,'-'),('krat',16,39,'-'),('bakr',46,38,'-'),('krat',41,39,'-'),('lamp',26,38,'-'),('lamp',33,38,'-')],
 bos=((0,0,17,2),(23,0,W-1,2),(0,0,2,24),(0,30,2,37),(W-3,0,W-1,37),(56.,6.,6.,7.),(2.,5.,3.,6.),(59.,30.,4.,9.),(30.,3.,5.,3.),(3.,34.,3.,4.)),varen=(('kano',11,43),('kano',45,42),('kano',36,44),('kano',4,42)),
 groen=(('palm',7,18,25,18,3,3),('palm',38,17,52,17,4,3),('struik',4,16,52,20,7,4)),
 volk=(('woman_1',22,26,3),('man_3',36,24,2),('girl_1',31,29,1),('old_man',34,27,2),('fat_man',25,30,2),('boy_1',12,27,0),('woman_2',42,27,1),('expert_f',50,27,0),('twin',13,14,0),('man_1',42,14,2),('little_boy',29,43,0),('woman_4',23,39,1),('gaucho',49,37,0),('girl_3',54,20,0),('man_5',14,42,0),('boy_2',36,39,3),('little_girl',30,19,0)))
# ---- de waterkant aan de overkant: grote boom, eetmarkt, wijk tegen het oerwoud
ZH=48
ZUID=dict(H=ZH,straat=((3,(4,9),(14,8),(28,8),(44,10),(54,9)),(4,(28,7),(27,15),(28,24)),(3,(4,9),(3,16),(5,24),(18,25),(30,24),(44,25),(53,24)),(3,(54,9),(54,16),(53,24)),(3,(5,24),(4,31),(6,38),(14,40),(24,39),(34,41),(41,39),(50,41),(54,38)),(3,(24,26),(26,32),(24,39)),(3,(41,25),(39,31),(41,39),(39,43),(40,47)),(3,(53,24),(54,31),(54,38))),
 rond_=((17.5,26,10,3.6),(40,25.5,8,2.6)),vloer=((8,6,54,10),(5,20,26,26),(31,21,53,33),(6,37,54,41),(41,33,54,38)),water=('N',[(0,7),(10,6),(20,7),(34,7),(46,8),(59,7)]),brug=((28,0,31,7),),steiger=((37,3,38,8),(19,3,20,7)),
 huizen=(('g_blad',12,22),('markthal',33,22),('puntdak',47,23),('laag',6,22),('puntdak',6,36),('joglo',12,38),('laag_groen',19,38),('puntdak',28,38),('laag',34,39),('joglo',43,38),('laag_groen',50,37)),
 dingen=[('lamp',x,y,'o') for x,y in((8,9),(24,9),(36,9),(49,10))]+[('bes',32,28,'-'),('drank',35,28,'-'),('bes',38,28,'-'),('kar',43,28,'-'),('ter',47,29,'-'),('ter',51,28,'-'),('lamp',33,32,'-'),('lamp',41,32,'-'),('lamp',22,31,'-'),('bank',11,30,'-'),('bank',19,30,'-'),('bak',14,31,'-'),('bakr',17,31,'-'),('vlag',11,26,'-'),('vlag',24,26,'-'),('vaten',45,24,'-'),('krat',31,24,'-'),
  ('kar',12,7,'-') if 0 else ('vaten',22,8,'-'),('krat',34,8,'-'),('vaten',41,9,'-'),('lamp',26,8,'-'),('lamp',33,8,'-')],
 bos=((0,8,2,ZH),(W-3,8,W-1,ZH),(0,44,37,ZH),(45,44,W-1,ZH),(59.,16.,3.,6.),(8.,45.,12.,4.),(56.,46.,8.,4.),(24.,46.,6.,4.),(2.,18.,3.,5.)),varen=(('kano',34,4),('kano',39,5),('kano',16,5),('kano',5,3)),
 groen=(('palm',5,14,10,18,4,4),('palm',33,14,52,14,4,3),('struik',4,13,54,18,7,5),('struik',5,33,54,36,7,3)),
 volk=(('woman_5',33,29,1),('man_5',36,29,1),('fat_man',39,29,1),('woman_1',44,29,1),('old_man',42,24,0),('girl_1',30,14,0),('boy_2',19,27,1),('woman_4',14,26,3),('little_girl',30,26,2),('man_1',10,41,0),('expert_f',22,41,2),('girl_2',41,44,1),('gaucho',51,42,2),('boy_1',12,9,3),('girl_3',50,29,2),('twin',42,30,3),('little_boy',37,5,0)))
def poppen(im,wie,boven):
    kaal=im.copy()
    for n,x,y,ri in sorted(wie,key=lambda q:q[2]):
        q=Image.open(REPO+f'graphics/object_events/pics/people/{n}.png'); a=np.array(q); pal=np.array(q.getpalette()[:48]).reshape(-1,3); h=a.shape[0]; sp=ri==3; r=2 if sp else ri; f=a[:h,r*16:r*16+16]; f=f[:,::-1] if sp else f
        im.paste(Image.fromarray(pal[f].astype('uint8')),(x*P,y*P+P-h),Image.fromarray(((f>0)*255).astype('uint8')))
    im.paste(kaal,(0,0),Image.fromarray((np.asarray(boven)>0).astype('uint8')*255)); return im
SCH=dict(noord=(('rotonde',30,29),('koepel',46,26),('straat',20,12)),zuid=(('gym',18,25),('markt',41,25),('wijk',23,38)))
def bouw(nm,d,U):
    k=kaart(nm,**d); k.leg(); s=k.bereik((20,0) if nm=='noord' else (30,0)); weg=[q for q in k.deuren if q not in s]; vol=[v for v in d['volk'] if k.dicht[v[2],v[1]]]
    print(nm,'uitgangen',{c:c in s for c in ([(20,0),(0,26),(29,46)] if nm=='noord' else [(29,0),(41,47)])},'lopen',len(s))
    print(nm,'fout',k.fout,'deuren onbereikbaar',weg,'volk in muur',vol); u=f'{U}/rom_{nm}'; q=gba.compileer(k.g.a,k.b.a,u,nm,k.over,lambda *a:None); v,bo=gba.render(u)
    o=k.g.a.copy(); m=k.b.a[...,3]>0; o[m]=k.b.a[m]; Image.fromarray(o[...,:3]).save(f'{U}/tekening_{nm}.png'); e=np.abs(v.astype(int)-(o[...,:3]&0xF8)).sum(2); vl=(e>60).reshape(k.H*2,8,-1,8).sum((1,3)); print(nm,{a:q[a] for a in q if not isinstance(q[a],(list,dict))},'vlekken',int((vl>=4).sum()))
    vk=v//2+100
    for Y_,X_ in np.argwhere(vl>=4): vk[Y_*8:Y_*8+8,X_*8:X_*8+8]=v[Y_*8:Y_*8+8,X_*8:X_*8+8]; vk[Y_*8,X_*8:X_*8+8]=(255,0,0)
    Image.fromarray(vk.astype(np.uint8)).save(f'{U}/vlek_{nm}.png')
    im=poppen(Image.fromarray(v),d['volk'],bo); im.save(f'{U}/{nm}.png')
    for t,x,y in SCH[nm]: X=min(max(0,x*P-112),W*P-240); Y=min(max(0,y*P-72),k.H*P-160); poppen(Image.fromarray(v),[('brendan/walking',x,y,0)]+[a for a in d['volk'] if a[1:3]!=(x,y)],bo).crop((X,Y,X+240,Y+160)).resize((720,480),0).save(f'{U}/scherm_{t}.png')
if __name__=='__main__':
    U=sys.argv[1]; os.makedirs(U,exist_ok=True); kind=[]
    for nm,d in (('noord',NOORD),('zuid',ZUID)):
        q=os.fork()
        if not q: bouw(nm,d,U); sys.stdout.flush(); os._exit(0)
        kind.append(q)
    [os.waitpid(q,0) for q in kind]; a,b=(Image.open(f'{U}/{n}.png') for n in('noord','zuid')); v=Image.new('RGB',(a.width,a.height+b.height)); v.paste(a,(0,0)); v.paste(b,(0,a.height)); v.save(f'{U}/geheel.png')
