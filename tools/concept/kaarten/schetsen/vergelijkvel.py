"""python3 vergelijkvel.py <map met beelden nu> <map met beelden Hoenn> : Hoenn, Sielo nu en de schetsen op dezelfde schaal (beide mappen uit kaartmeting.py)"""
import sys; from kit import *
import schetsen
NU,REF=sys.argv[1:3]; C=5; f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def cel(p): i=Image.open(p).convert('RGB'); return i.resize((i.width*C//16,i.height*C//16),Image.LANCZOS)
def sch(n,W,H,P): i=Image.open(DOC+f'schets_{n}.png').convert('RGB').crop((26,44,26+W*P,44+H*P)); return i.resize((W*C,H*C),Image.LANCZOS)
M=[('Nevado Pass','Bergroute','bergroute'),('Hoge pas','Hogepas','hogepas'),('Woestijnroute','Woestijnroute','woestijnroute'),('Tafelberg','Tafelberg','tafelberg'),('Corriente Walk','Rivierroute','rivierroute'),('Kleurenberg','Kleurenberg','kleurenberg')]
def maat(n):
    i=Image.open(DOC+f'schets_{n}.png'); W,H=dict(bergroute=(54,98),hogepas=(134,34),woestijnroute=(112,54),tafelberg=(74,86),rivierroute=(50,124),kleurenberg=(76,70))[n]; return W,H,(i.height-44-82)//H
rijen=[('HOENN: elke route een eigen maat en vorm',[(n[:5]+' '+n[5:],cel(f'{REF}/{n}.png')) for n in ('Route101','Route102','Route104','Route113','Route114','Route119','Route117')]),
 ('SIELO NU: zes keer dezelfde bak',[(a,cel(f'{NU}/{b}.png')) for a,b,_ in M]),
 ('SIELO, VOORSTEL (schetsen van Claude, zelfde schaal)',[(a,sch(c,*maat(c))) for a,_,c in M])]
G=22; B=max(sum(i.width+G for _,i in r)+G for _,r in rijen); Hh=[max(i.height for _,i in r)+78 for _,r in rijen]; v=Image.new('RGB',(B,sum(Hh)+10),(24,28,44)); d=ImageDraw.Draw(v); y=8
for (t,r),h in zip(rijen,Hh):
    d.text((G,y),t,font=f(24),fill=(255,214,90)); x=G
    for n,i in r: d.text((x,y+34),n,font=f(14),fill=(255,255,255)); v.paste(i,(x,y+54)); x+=i.width+G
    y+=h
v.save(DOC+'vergelijking.png'); print(v.size)
