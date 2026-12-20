# Gevechtspositie (20 dec)

Jordi: "Fix de gevechtspositie meteen". `python3 meet.py` → `positie.tsv` (per soort `frontPicYOffset`, `frontPicSize`, `backPicYOffset`, `backPicSize`, `enemyMonElevation`) en `vel.png` (front op het vijandplatform, rug ernaast).
- Regel, geijkt op de expansion (bij alle gen 1- en gen 3-soorten precies gelijk): yOffset = aantal lege rijen onder de sprite (front: over beide frames); size = bbox afgerond op 8.
- Zwevers: `zwevers.py` (25 soorten zonder poten op de grond: vliegende insecten, satellieten, Gastly-/Shuppet-/Lunatone-achtigen, regionale Baltoy/Claydol/Swablu/Altaria, Kunturay); waarde naar een vergelijkbare Gen 3-soort, afgekapt op de ruimte boven de sprite, minimaal 4.
- Rug ontbreekt nog bij 10 soorten (Volugo, Starmie (regional), Regiaqua, Regicosmo, Kunturay, Pumakay, Yakuray, Mamallpa; Grimer/Muk (regional) gebruiken hun Ungrounded-rug uit de ROM): opnieuw draaien zodra die af zijn.
- Pokédex-schaal (`pokemonScale`/`trainerScale`) volgt pas uit de lengte (later, per lijn).
