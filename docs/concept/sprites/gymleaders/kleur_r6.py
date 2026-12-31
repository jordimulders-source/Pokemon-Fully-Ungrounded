"""Ronde 6 (30 dec): Joaninha A met haar eigen ogen, alleen afgewerkt; bovenkant van Nieves' riem. Cel voor cel met de hand."""
import re
src=open('docs/concept/sprites/gymleaders/kleur_r5.py').read()
exec(src[:src.index('GEZICHT={')])            # leest Nieves en Joaninha met hun palet; A = Joaninha A
exec(re.search(r'LIJF=\{.*\}',src).group(0)); huid=C['s']
for y,(x,t) in LIJF.items():
    for d in range(len(t)):
        if A[y,x+d]==huid: A[y,x+d]=C['L']
V=[('a4',{15:(25,'LL'),16:(24,'sLLL'),17:(25,'LL.....d'),18:(25,'L......d'),19:(32,'d'),20:(26,'L.....d'),21:(26,'L.....d'),22:(23,'LL......dd'),23:(23,'LL......dd'),24:(31,'d')}), # alleen huidtinten
   ('a5',{21:(23,'L......L')}),                 # + onderste oogwit krijgt de zachte tint van het model
   ('a6',{24:(25,'dhhhd'),25:(26,'hrrd')})]     # + mond met diepte
for k,D in V: zet(A,D,C); schrijf(A,P,f'joaninha/r6/front_{k}.png'); print(k,len(set(A[A>0])))
for k,D in dict(n1={28:(29,'bbbbbbB')},n2={29:(29,'deeeeed'),30:(29,'gwwgged')},n3={28:(29,'bbbbbbB'),29:(29,'deeeeed')}).items():
    A,P=lees('nieves/r5/front.png'); n=lambda s:P.index(H(s)); C=dict(w=n('ffffff'),g=n('eca848'),e=n('b46e50'),d=n('78463c'),b=n('6482b4'),B=n('46648c'))
    zet(A,D,C); schrijf(A,P,f'nieves/r6/front_{k}.png')
