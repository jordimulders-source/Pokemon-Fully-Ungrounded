"""La Caltura (24 dec): een kloof als één kaart, in drie delen die overlappen: rand, midden, bodem. Bouwer: landschap.py.
python3 lacaltura.py <uitmap> [rom]   rom = echte GBA-tegels per deel + budget, met NPC's en schermbeelden van 240x160"""
import proef7
from proef7 import *
import bouwer
from PIL import Image
ANDK=hx('b89878','987458','78543c','58382c','382020'); KL2=hx('e8b090','c07858','985040','683038','381c28')
BIO['bodem']=b_(MOS,MOSP,KL2,MEERW,T2(BLAD,BLAD,PAB),BLAD,0,lambda:[jungle.varen(),bush(1),bush(2,MAG),kei(KLEI)],KLEI,.8,pad='keienvol',n=(8,3))
BIO['caltura']=b_(PUNA,KEI,KLEI,MEERW,T2(QUE),ICHU,1,lambda:[bush(1),bush(1,MAG),kei(KLEI)],KLEI,.3,pad='keienvol',n=(6,3))
bouwer.GEB.update(b1=lambda:bergwoning(BAKS,TURK),b2=lambda:bergwoning(BAKS,TURK,2,dak_='was'),o1=lambda:bergwoning(OKER,TURK),o2=lambda:bergwoning(OKER,TURK,2,dak_='was'),r1=lambda:bergwoning(ROZE,TURK),r2=lambda:bergwoning(ROZE,TURK,2,dak_='was'),
 kabel=lambda:kabelstation(),cholet=lambda:cholet())
def lijn_(k,x0,y0,x1,y1,cab=()):
    """twee kabels van (x0,y0) onder naar (x1,y1) boven, in pixels, met cabines"""
    for y in range(y1,y0):
        x=x0+(x1-x0)*(y0-y)//(y0-y1)
        for d in (-9,8): k.b.p(x+d,y,IJZER[4]); k.b.p(x+d+1,y,IJZER[1])
    for K,y in cab: x=x0+(x1-x0)*(y0-y)//(y0-y1); k.ob.append((9999,x-16,y,bescherm(cabine(K)),None))
def na(k):
    rots=(k.L<0)&~k.wand; b=rots.copy()                          # plateau naast de kloof: structuur en stenen, geen effen vlak
    for a in range(-2,3):
        for c in range(-2,3): b&=sh(rots,a,c,True)
    k.zuinig=False; k.gras(rond(b),S['dak'],7,3,spik=9); k.zuinig=True; r=random.Random(3); O=[kei(ANDK,0,32,32),kei(ANDK,1,32,32),kei(ANDK),kei(ANDK,1)]
    for y in range(3,k.H-1,3):
        for x in range(1,k.W-3,4):
            X=x+r.randrange(3)
            if b[y-1:y+1,X:X+2].all() and r.random()<.55: k.zetob(O[r.randrange(4)],X,y,None)
    m=mast(); k.zetob(m,13,34,'rond',(3,1),dx=8); k.zetob(m,36,89,'rond',(3,1),dx=8)
    lijn_(k,14*P+8,70*P+6,14*P+8,30*P,((ROOD,60*P),(ROOD,45*P)))
    lijn_(k,37*P+8,102*P+6,37*P+8,85*P,((BLW,98*P),))
    tunnelmond(k,20,88)
KR=lambda K,n:(lambda:kraam(K,n))
S=dict(deel=[(0,50),(40,97),(88,140)],m=(60,140),buiten='rots',seed=5,wandk=ANDK,dak=hx('a88868','987858','806048','604434','402820'),
 bio=['bodem','bodem','caltura','caltura','caltura','caltura','sneeuw'],wh=[2,3,3,2,2,3,3],slinger=1.2,dicht=.5,gras=500,strooi=.035,brug=True,
 vlak=[(6,'v',42,12,15,7),(6,'s',[(42,12),(60,12)],7),(5,'v',30,29,26,12),(5,'s',[(0,28),(10,28)],6),
  (4,'v',30,52,26,8),(3,'v',30,66,27,8),(2,'v',30,82,26,10),(2,'s',[(0,84),(10,84)],7),
  (1,'v',29,103,20,8),(0,'v',30,121,20,10),(0,'s',[(0,122),(60,122)],9),(0,'s',[(34,124),(34,140)],7)],
 bed=[([(0,123),(60,123)],3)],
 w=[[(0,28),(8,29),(24,34),(42,34)],[(42,34),(42,14),(50,12),(59,12)],[(10,84),(0,84)],[(10,84),(24,87),(33,86),(48,84)],[(33,86),(24,70),(40,70)],[(24,70),(14,72)],[(40,70),(36,55),(18,55)],[(44,84),(34,89)],
  [(36,110),(22,107),(14,107)],[(36,110),(30,118),(34,128),(34,138)],[(20,98),(14,107)]],
 plein=[(29,33,9,4.5),(28,84,8,4)],
 h=[('kabel',18,28),('cholet',45,30),('o2',10,25),('o2',28,23),('o1',34,23),('chalet',33,9),('chalet',43,9),
  ('o2',16,53),('b2',20,53),('r1',27,53),('b2',31,53),('o1',36,53),('r1',40,53),('b1',44,53),
  ('kabel',11,70),('b2',27,67),('r1',32,67),('o2',42,67),
  ('pc_missie',14,82),('mart',36,82),('b2',44,82),('o1',48,82),('r1',8,82),
  ('b1',16,105),('kabel',34,108),('b2',24,105),('o1',26,117),('r1',37,117),('b1',16,117)],
 o=[(KR(ROOD,0),22,32,(3,2)),(KR(BLW,1),34,32,(3,2)),(KR(OKER,2),22,37,(3,2)),(KR(ROOD,0),34,37,(3,2)),(KR(OKER,2),26,30,(3,2)),(KR(BLW,1),30,30,(3,2)),(KR(BLW,1),32,42,(3,2)),(fontein,26,85,(4,2))],
 it=[(36,41),(50,36),(46,102),(12,126)],na=na)
MENS=[('brendan/walking',28,87),('old_woman',24,87),('little_boy',32,86),('girl_1',29,71),('man_2',38,56),('hiker',45,34),('gaucho',25,34),('expert_m',33,34),('little_girl',28,36),('woman_2',31,33),('girl_2',31,42),('old_man',33,90),('boy_1',18,107),('fisherman',27,121),('expert_f',39,109)]
SCH=[('rand','mall',28,34),('rand','sneeuw',42,17),('midden','plein',28,87),('midden','station',14,72),('midden','rand_in_zicht',37,45),('midden','bodem_in_zicht',21,92),('bodem','grot',20,99),('bodem','rivier',31,121)]
def poppen(im,y0,wie=None):
    for n,x,y in wie or MENS:
        p=REPO+f'graphics/object_events/pics/people/{n}.png'
        if not os.path.exists(p): print('geen',n); continue
        q=Image.open(p); a=np.array(q); pal=np.array(q.getpalette()[:48]).reshape(-1,3); f=a[:32,:16]; 
        im.paste(Image.fromarray(pal[f].astype('uint8')),(x*P,(y-y0)*P-16),Image.fromarray(((f>0)*255).astype('uint8')))
    return im
if __name__=='__main__':
    U=sys.argv[1]; os.makedirs(U,exist_ok=True); k=gebied(S,'lacaltura')
    if 'rom' not in sys.argv: poppen(klaar(k,f'{U}/geheel.png'),0).save(f'{U}/geheel.png')
    else:
        k.leg()
        for nm,(a,b) in zip(('rand','midden','bodem'),S['deel']):
            q=gba.compileer(k.g.a[a*P:b*P],k.b.a[a*P:b*P],f'{U}/{nm}_rom',nm,k.over[a:b],lambda *a:None); v,_=gba.render(f'{U}/{nm}_rom')
            o=k.g.a[a*P:b*P].copy(); m=k.b.a[a*P:b*P,:,3]>0; o[m]=k.b.a[a*P:b*P][m]; e=np.abs(v.astype(int)-(o[...,:3]&0xF8)).sum(2)
            im=poppen(Image.fromarray(v),a); im.save(f'{U}/{nm}.png')
            for d,t,x,y in SCH:                                 # schermbeelden: (x,y) = cel van de speler, midden in beeld
                if d==nm: poppen(poppen(Image.fromarray(v),a,MENS[1:]),a,[(MENS[0][0],x,y)]).crop((x*P-112,(y-a)*P-80,x*P+128,(y-a)*P+80)).resize((720,480),0).save(f'{U}/scherm_{t}.png')
            print(nm,'tegels',q['tegels_getekend'],'metatiles',q['metatiles'],'paletten',q['paletten'],f"anders {(e>40).mean()*100:.2f}%",'PAST' if q['past'] and q['metatiles']<=960 else 'PAST NIET',flush=True)
