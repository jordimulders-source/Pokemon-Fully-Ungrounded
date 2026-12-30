#!/bin/sh
# hele keten opnieuw (zelfde uitkomst): python3 labels.py en natief.py alleen als het model verandert
set -e
[ -f natief_pal.npy ] || python3 natief.py
[ -f mlab.npy ] || python3 labels.py   # 1024x1024-indeling van het model (niet in git: 12 MB)
python3 verklein.py 0 0 6 punt
python3 frac.py
python3 kleur.py 0_0_6_punt
python3 delen.py
python3 bol_meet.py > /dev/null
python3 bol.py
python3 binnenlijn.py
python3 scherven.py > /dev/null
python3 vorm.py
python3 vleugel.py
python3 dij.py > /dev/null
python3 scheid.py
python3 afwerk.py
python3 png.py afwerk.npy afwerk.png
cp afwerk.png sprite_r2.png
python3 telling.py > telling.txt
python3 vel.py
