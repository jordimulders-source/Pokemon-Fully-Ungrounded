"""Trainerfoto uit de ROM halen. Regel (Jordi, 23 dec): zodra een klasse een Sielo-versie heeft, mogen de sprites uit de andere regio's weg.
Repo-root: python3 docs/concept/sprites/trainers_sielo/klasse_eruit.py HIKER_FRLG HIKER   (weg, vervanger)
Haalt data + tabelregel uit src/data/graphics/trainers.h en laat gFacilityClassToPicIndex naar de vervanger wijzen. PNG's blijven in de repo.
Kanto-overworlds (*_FRLG) zitten al niet in onze build (IS_FRLG). Daarna: ERUIT in overzicht/maak_vel.py en het vel opnieuw maken."""
import re, sys, glob
weg, nieuw = sys.argv[1:3]
P='src/data/graphics/trainers.h'; s=open(P).read()
m=re.search(r'(?m)^    \[TRAINER_PIC_%s\] =[^\n]*\n    \{\n        \.frontPic = TRAINER_FRONT_PIC\((\w+), (\w+)[^\n]*\n    \},\n'%weg,s)
assert m, 'niet gevonden (of heeft een rugfoto): '+weg
assert '[TRAINER_PIC_%s]'%nieuw in s, 'vervanger bestaat niet'
s=s[:m.start()]+s[m.end():]
for n in m.groups():
    if len(re.findall(r'\b%s\b'%n,s))==1: s=re.sub(r'(?m)^const u\d+ %s\[\].*\n'%n,'',s)
open(P,'w').write(re.sub(r'\n{3,}','\n\n',s))
P='src/data/pokemon/trainer_class_lookups.h'; t=open(P).read()
t,k=re.subn(r'= TRAINER_PIC_%s,'%weg,'= TRAINER_PIC_%s,'%nieuw,t); open(P,'w').write(t)
print('weg:',m.groups(),'lookups:',k)
for f in glob.glob('src/**/*.[ch]',recursive=True)+glob.glob('src/data/**/*.party',recursive=True):
    if 'frlg' in f: continue
    x=open(f,errors='ignore').read()
    if re.search(r'\bTRAINER_PIC_%s\b'%weg,x) or re.search(r'(?mi)^Pic: %s *$'%weg.replace('_',' '),x): print('LET OP, nog gebruikt in',f)
