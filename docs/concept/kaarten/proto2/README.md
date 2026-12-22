# Kaartprototypes ronde 2 (22 dec): Watervalstad in twee stijlen

Aanleiding (Jordi over ronde 1): "ik vind dit saai en vanilla, wat zouden we kunnen? Ben jij in staat om tiles te maken in een volledig uniforme artstijl? En dan bijv ook poke center enzo aanpassen", daarna "Of juist spannendere layouts in de emerald stijl", "Probeer maar wat dingen", "Toon je skills".

Dezelfde plattegrond (46×50 cellen, vier hoogtes, drie watervallen, 14 gebouwen) twee keer gebouwd. "Watervalstad" is een werknaam. Alleen beelden, niet in de ROM; wacht op Jordi.

| Beeld | Wat |
|---|---|
| `watervalstad_emerald.png` | Emerald-tegels, omgekleurd |
| `watervalstad_eigen.png` | eigen stijl: alles zelf getekend, geen Emerald-tegels |
| `gebouwen_eigen.png` | Center, Mart, gym en huizen in de eigen stijl |
| `streken_eigen.png` | dezelfde eigen tegels met andere paletten: hoogland, sneeuw, nacht |
| `pokemon_centers.png` | negen Centers, klein tot groot (`centers.py`); vaste herkenning: Poké Ball, rood, gestreepte luifel, glazen schuifdeur |
| `pokemon_centers_r2.png` | dezelfde negen opnieuw, met volume en de Emerald-kijkhoek (`centers2.py`); 26–42 kleuren per stuk |

**Eigen stijl (Jordi, 22 dec):** "Zelf denk ik dat er in een eigen stijl veel meer potentie zit om buiten de lijntjes te kleuren." De Centers hebben 20–37 kleuren per stuk (één palet = 15), dus twee of drie paletten per gebouw.

**Budget** (grens: 1024 tegels, 13 paletten). Emerald: 298 tegels, 15 paletten, 78 cellen met meer dan twee lagen. Eigen stijl: 1478 tegels, 29 paletten; past nog niet. Bij de eigen telling zijn slagschaduwen, bomen op tussenposities, lantaarns, bloemen en de varianten van de huizen niet meegerekend.

**Looproutes:** `python3 tools/concept/kaarten/watervalstad.py` controleert of elke deur bereikbaar is via paden, trappen en bruggen (alle 14 goed). Nog niet in de emulator.

**Maken:** `wv_emerald.py` en `wv_eigen.py` (tekenset in `eigen.py`), plattegrond in `watervalstad.py`.

**Oordeel Jordi over de Centers r2 (22 dec):** "Ja beter, al is paalwoning er nog niet. Maar dit was het idee en je kan idd heel netjes assets bouwen. Ik denk dat dit de manier gaat worden omdat we dan creatiever kunnen zijn met omgevingen." Paalwoning: nog open wat er niet klopt.

**Paalwoning r3 (22 dec):** Jordi over r2: "te frontaal". Nu van bovenaf gezien: diepe vloer rondom de hut, twee dakvlakken, uitstekende puntgevel, lagere muur (`paalwoning_r3.png`, r2 en r3 naast elkaar, `tools/concept/kaarten/centers3.py`). **Goedgekeurd** (Jordi, 22 dec: "Paalwoning idd goed").
