"""Menu's ronde 1: startmenu, tas, team, Pokédex en statusscherm in de stijl van de gevechtsinterface (schetsen, 240x160)."""
import sys,os
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../r1')
import maak as r
from PIL import Image,ImageDraw
from maak import T,tw,box,dark,light,bar,W,GR,GE,BL
H=os.path.dirname(os.path.abspath(__file__));R=r.R;_c=r.code
r.code=lambda c:{',':0xB8,"'":0xB4,':':0xF0,'x':0xEC,'%':0x5B}.get(c) or _c(c)
r.code=lambda c,o=r.code:_c('x') if c=='x' else o(c)
NV=(32,36,56);N2=(38,43,67);NL=(72,80,112);SD=(8,8,24);LB=(168,176,208)
RED=(208,64,64);GRN=(56,144,88);ORA=(224,144,40);BLU=(64,112,208);PUR=(136,88,184);TEA=(48,144,152);GRY=(104,112,136)
KL=dict(normal=(152,152,112),psychic=(232,72,120),electric=(208,160,24),dark=(104,88,80),rock=(152,128,56),ice=(80,160,176),fire=(232,104,40),
 cosmic=(56,64,144),bug=(144,168,40),fairy=(224,128,168),fighting=(192,56,48),poison=(152,64,152))
def spr(p,w=None,h=None,y=0):
    i=Image.open(R+'/graphics/'+p);a=i.convert('RGBA');q=i.load()
    for yy in range(i.height):
        for x in range(i.width):
            if q[x,yy]==0:a.putpixel((x,yy),(0,0,0,0))
    return a.crop((0,y,w or i.width,y+(h or i.height)))
def put(im,s,x,y):im.paste(s,(x,y),s)
icon=lambda n:spr('pokemon/%s/icon.png'%n,32,32)
front=lambda n:spr('pokemon/%s/anim_front.png'%n,64,64)
item=lambda n:spr('items/icons/%s.png'%n,24,24)
def sil(s,c=(16,18,32)):
    o=Image.new('RGBA',s.size,c+(255,));o.putalpha(s.getchannel('A'));return o
def bg(acc):
    im=Image.new('RGB',(240,160),NV)
    for y in range(160):
        for x in range(240):
            if (x+y)//24%2:im.putpixel((x,y),N2)
    return im,ImageDraw.Draw(im)
def kop(im,d,t,acc,rt=''):
    d.rectangle([0,0,239,17],fill=SD);w=tw(t)+34
    d.polygon([(0,0),(w,0),(w-17,17),(0,17)],fill=acc);d.line([0,17,239,17],fill=light(acc,.25))
    T(im,8,1,t,W,dark(acc,.45));T(im,234,2,rt,LB,SD,'small',True)
def kn(d,x,y,w,h,c,sel=False):
    box(d,x,y,x+w,y+h,c,dark(c,.5),2);d.line([x+2,y+1,x+w-2,y+1],fill=light(c,.4))
    d.rectangle([x+1,y+h*2//3,x+w-1,y+h-1],fill=dark(c,.86));d.line([x+2,y+h,x+w-2,y+h],fill=dark(c,.5))
    if sel:box(d,x-1,y-1,x+w+1,y+h+1,None,W,2)
def vak(d,x,y,w,h,sel=False,f=(24,27,43)):box(d,x,y,x+w,y+h,f,W if sel else NL,2)
def sym(im,d,t,x,y):
    c=KL[t];box(d,x,y,x+11,y+11,dark(c,.5),c=2)
    i=Image.open(R+'/graphics/battle_interface/%s_indicator.png'%t).convert('RGB')
    for b in range(8):
        for a in range(8):
            if min(i.getpixel((a,8+b)))>225:im.putpixel((x+2+a,y+2+b),W)
def typ(im,d,t,x,y,w=58):
    c=KL[t];kn(d,x,y,w,13,c);sym(im,d,t,x+1,y+1);T(im,x+16,y-1,t.capitalize(),W,dark(c,.45),'small')
wereld=Image.open(H+'/wereld.png').convert('RGB')
# naam, level, hp, max, types, item, moves
P=[('Coathief','♂',32,87,87,['dark'],'leftovers'),('Sunperor','♂',47,96,158,['fire','psychic'],'fire_stone'),('Moonkey','♀',30,118,118,['psychic'],None),
 ('Zapacha','♀',29,21,71,['electric'],None),('Mosaguar','♂',36,99,115,['rock'],'sitrus_berry'),('Cryomet','',46,148,161,['ice','cosmic'],None)]
hpk=lambda a,b:GR if a*2>b else GE if a*5>b else (232,72,64)
START=[('Pokédex',RED),('Pokémon',GRN),('Bag',ORA),('PokéNav',TEA),('Jordi',BLU),('Save',PUR),('Options',GRY)]
def start_a():
    im=wereld.copy();d=ImageDraw.Draw(im)
    for i,(n,c) in enumerate(START):
        y=6+i*21;s=i==1;x=150-(12 if s else 0)
        d.polygon([(x+10,y),(239,y),(239,y+17),(x,y+17)],fill=c);d.line([x+10,y,239,y],fill=light(c,.4));d.polygon([(x+3,y+12),(239,y+12),(239,y+17),(x,y+17)],fill=dark(c,.86))
        d.line([(x+10,y),(x,y+17),(239,y+17)],fill=W if s else SD)
        if s:d.line([x+10,y,239,y],fill=W)
        T(im,x+20,y+1,n,W,dark(c,.45))
    return im
def start_b():
    im=wereld.copy();d=ImageDraw.Draw(im);d.rectangle([0,112,239,159],fill=NV);d.line([0,112,239,112],fill=SD);d.line([0,113,239,113],fill=NL)
    for i,(n,c) in enumerate(START+[('Exit',NL)]):
        x=5+i%4*58;y=119+i//4*20;kn(d,x,y,54,16,c,i==1);w=tw(n);T(im,x+27-w//2,y+0,n,W,dark(c,.45))
    return im
IT=[('Potion','potion',12),('Revive','revive',4),('Full Heal','full_heal',6),('Ether','ether',3),('Escape Rope','escape_rope',2),('Rare Candy','rare_candy',5),('Fire Stone','fire_stone',1),('Leftovers','leftovers',1)]
VAK=[('potion',ORA),('poke_ball',RED),('tm',BLU),('sitrus_berry',GRN),('town_map',PUR)]
UIT=['Revives a fainted','Pokémon with half','its HP.']
def bag_a():
    im,d=bg(ORA);kop(im,d,'Items',ORA,'1/5')
    for i,(n,c) in enumerate(VAK):
        y=21+i*27;s=i==0;d.rectangle([0,y,28 if s else 23,y+24],fill=c if s else dark(c,.55));put(im,item(n),3 if s else 0,y)
    for i,(n,ic,k) in enumerate(IT[:7]):
        y=22+i*13;s=i==1
        if s:box(d,34,y,234,y+13,ORA,W,2)
        T(im,40,y-1,n,W,dark(ORA,.45) if s else SD,'narrow');T(im,228,y-1,'x%d'%k,W if s else LB,dark(ORA,.45) if s else SD,'narrow',True)
    vak(d,34,115,200,42);put(im,item('revive'),42,124)
    for i,l in enumerate(UIT):T(im,76,114+i*13,l,W,SD,'narrow')
    return im
def bag_b():
    im,d=bg(ORA);kop(im,d,'Items',ORA,'')
    for i,(n,c) in enumerate(VAK):
        x=112+i*25;s=i==0
        if s:d.rectangle([x,0,x+24,17],fill=ORA)
        q=item(n).resize((16,16),0);put(im,q if s else q,x+4,1)
    for i in range(18):
        x=6+i%6*38;y=23+i//6*31;s=i==1;vak(d,x,y,35,28,s,dark(ORA,.6) if s else (24,27,43))
        if i<len(IT):
            put(im,item(IT[i][1]),x+2,y+2);T(im,x+34,y+15,str(IT[i][2]),W,SD,'small',True)
    d.rectangle([0,117,239,159],fill=SD);d.line([0,117,239,117],fill=ORA)
    T(im,8,120,'Revive',W,dark(ORA,.45));T(im,8,138,'x4',LB,SD,'small')
    for i,l in enumerate(UIT):T(im,86,117+i*13,l,W,SD,'narrow')
    return im
def party_a():
    im,d=bg(GRN);kop(im,d,'Pokémon',GRN,'6/6')
    for i,(n,g,l,h,m,t,it) in enumerate(P):
        x=4+i%2*118;y=22+i//2*46;s=i==0;vak(d,x,y,113,42,s,dark(GRN,.5) if s else (24,27,43));put(im,icon(n.lower()),x+3,y+3)
        T(im,x+38,y+1,n+g,W,SD,'small');T(im,x+38,y+15,'Lv%d'%l,LB,SD,'small');T(im,x+109,y+15,'%d/%d'%(h,m),W,SD,'small',True)
        bar(d,x+39,y+31,70,h/m,SD,hpk(h,m),3)
        for k,q in enumerate(t):d.rectangle([x+39+k*36,y+37,x+(108 if len(t)==1 else 72+k*36),y+38],fill=KL[q])
    return im
def party_b():
    im,d=bg(GRN);kop(im,d,'Pokémon',GRN,'6/6')
    for i,(n,g,l,h,m,t,it) in enumerate(P):
        y=20+i*23;s=i==0;w=112 if s else 100
        d.polygon([(0,y),(w,y),(w-10,y+21),(0,y+21)],fill=GRN if s else (24,27,43));d.line([(0,y),(w,y),(w-10,y+21),(0,y+21)],fill=W if s else NL)
        put(im,icon(n.lower()).crop((0,6,32,27)),2,y+1);T(im,36,y,n+g,W,SD,'small');bar(d,37,y+16,50,h/m,SD,hpk(h,m),2)
    d.polygon([(130,18),(239,18),(239,96),(118,96)],fill=(24,27,43));d.line([(130,18),(118,96),(239,96)],fill=KL['dark']);put(im,front('coathief'),150,28)
    T(im,122,98,'Coathief♂',W,SD,'narrow');T(im,234,98,'Lv32',W,SD,'narrow',True);bar(d,123,115,110,1,SD,GR,4)
    typ(im,d,'dark',122,124,50);T(im,234,121,'87/87',W,SD,'small',True)
    put(im,item('leftovers').resize((16,16),0),120,141);T(im,140,141,'Leftovers',LB,SD,'small')
    return im
DX=[(1029,'Bandolingo'),(1030,'Coathief'),(1031,'Vigiloot'),(1032,'Nocticue'),(1033,'Moonkey'),(1034,'Curiqui'),(1035,'Cuyby')]
def dex_a():
    im,d=bg(RED);kop(im,d,'Pokédex',RED,'Seen 87   Caught 61');pass
    d.polygon([(0,18),(104,18),(90,159),(0,159)],fill=dark(RED,.5));d.line([(104,18),(90,159)],fill=RED)
    put(im,sil(front('coathief')),21,39);put(im,front('coathief'),18,36);T(im,12,106,'No. 1030',(248,184,176),SD,'small');typ(im,d,'dark',12,124,58)
    b=item('poke_ball').resize((12,12),0)
    for i,(k,n) in enumerate(DX):
        y=20+i*20;s=i==1;q=n if i!=5 else '-----';x=107
        if s:box(d,x,y,237,y+18,RED,W,2)
        T(im,x+4,y+2,str(k),W if s else LB,SD,'small');
        if i!=5:put(im,icon(n.lower()).crop((0,7,32,26)),x+27,y)
        T(im,x+60,y+1,q,W if i!=5 else NL,dark(RED,.45) if s else SD,'narrow')
        if i not in(2,5):put(im,b,223,y+3)
    return im
GRD='palpaca llamauler cholucha bandolingo coathief vigiloot nocticue moonkey curiqui kiskiddo princadee sunperor zapacha tillegs harvestilt cuyby chiselcub mosaguar'.split()
def dex_b():
    im,d=bg(RED);kop(im,d,'Pokédex',RED,'Seen 87   Caught 61')
    for i,n in enumerate(GRD):
        x=5+i%6*39;y=21+i//6*38;s=i==4;vak(d,x,y,36,35,s,dark(RED,.6) if s else (24,27,43))
        q=icon(n);put(im,sil(q,(56,62,92)) if i in(5,8,11,14) else q,x+2,y+1)
    d.rectangle([0,137,239,159],fill=SD);d.line([0,137,239,137],fill=RED)
    T(im,8,140,'No. 1030',LB,SD,'small');T(im,62,140,'Coathief',W,dark(RED,.45));typ(im,d,'dark',176,142,58)
    return im
def dex_c():
    im,d=bg(RED);kop(im,d,'Coathief',RED,'No. 1030')
    d.polygon([(0,18),(96,18),(82,100),(0,100)],fill=dark(RED,.5));d.line([(96,18),(82,100)],fill=RED);put(im,front('coathief'),14,28)
    T(im,102,21,'Bandit Pokémon',W,SD,'narrow');typ(im,d,'dark',101,40)
    T(im,101,58,'Height',LB,SD,'small');T(im,190,58,'0.8 m',W,SD,'small',True);T(im,101,72,'Weight',LB,SD,'small');T(im,190,72,'16.0 kg',W,SD,'small',True)
    vak(d,4,104,231,52)
    for i,l in enumerate(('Everyone thinks Coathief are cute, but','their gangs cause utter chaos, stealing','food from people and Pokémon alike.')):T(im,12,106+i*15,l,W,SD,'narrow')
    return im
SK=[('HP',65,(88,200,112)),('Attack',90,(232,104,40)),('Defense',60,(224,176,48)),('Sp. Atk',40,(72,136,224)),('Sp. Def',55,(136,104,208)),('Speed',95,(232,88,136))]
def dex_d():
    im,d=bg(RED);kop(im,d,'Coathief',RED,'No. 1030');d.polygon([(0,18),(96,18),(76,159),(0,159)],fill=dark(RED,.5));d.line([(96,18),(76,159)],fill=RED);put(im,front('coathief'),10,30)
    typ(im,d,'dark',10,102);T(im,10,120,'Pickpocket',W,SD,'small');T(im,10,134,'Super Luck',W,SD,'small')
    for i,(n,v,c) in enumerate(SK):
        y=22+i*17;T(im,102,y,n,LB,SD,'small');T(im,164,y,str(v),W,SD,'small',True);bar(d,170,y+5,62,v/160,SD,c,5)
    for i,(n,q) in enumerate((('Bandolingo','Lv17'),('Vigiloot','Lv37'))):
        x=92+i*74;put(im,icon(n.lower()),x+14,122);T(im,x+48,130,q,W,SD,'small')
    return im
def stat():
    im,d=bg(BLU);kop(im,d,'Coathief♂',BLU,'Lv32');d.polygon([(0,18),(92,18),(78,96),(0,96)],fill=dark(BLU,.5));d.line([(92,18),(78,96)],fill=BLU);put(im,front('coathief'),10,24)
    for i,((n,_,c),v) in enumerate(zip(SK,(87,74,52,37,45,79))):
        y=20+i*13;T(im,98,y,n,LB,SD,'small');T(im,166,y,str(v),W,SD,'small',True);bar(d,172,y+5,60,v/100,SD,c,4)
    T(im,6,99,'Super Luck',W,SD,'small');put(im,item('leftovers').resize((16,16),0),88,98);T(im,107,99,'Leftovers',W,SD,'small');typ(im,d,'dark',176,101,58)
    for i,(n,t,p) in enumerate((('Knock Off','dark','20/20'),('Toxic','poison','10/10'),('U-turn','bug','20/20'),('Play Rough','fairy','10/10'))):
        x=4+i%2*118;y=118+i//2*20;c=KL[t];kn(d,x,y,114,17,c);sym(im,d,t,x+4,y+3);T(im,x+20,y+1,n,W,dark(c,.45),'narrow');T(im,x+111,y+2,p,W,dark(c,.45),'small',True)
    return im
def vel(l,naam,k=2):
    o=Image.new('RGB',(k*488-8,-(-len(l)//k)*350),(12,12,20));t=Image.new('RGB',(240,16),(12,12,20))
    for i,(n,f) in enumerate(l):
        q=f();q.save(H+'/%s.png'%f.__name__);h=t.copy();T(h,2,0,n,W,SD);o.paste(h.resize((480,32),0),(i%k*488,i//k*350));o.paste(q.resize((480,320),0),(i%k*488,i//k*350+28))
    o.save(H+'/'+naam)
if __name__=='__main__':
    vel([('Start 1',start_a),('Start 2',start_b),('Bag 1',bag_a),('Bag 2',bag_b),('Team 1',party_a),('Team 2',party_b)],'vel_1.png')
    vel([('Pokédex 1',dex_a),('Pokédex 2',dex_b),('Dex page: info',dex_c),('Dex page: stats',dex_d),('Summary',stat)],'vel_2.png')
