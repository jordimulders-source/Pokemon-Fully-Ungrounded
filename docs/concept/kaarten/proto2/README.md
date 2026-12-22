# Kaartprototypes ronde 2 (22 dec): Watervalstad in twee stijlen

Aanleiding (Jordi over ronde 1): "ik vind dit saai en vanilla, wat zouden we kunnen? Ben jij in staat om tiles te maken in een volledig uniforme artstijl? En dan bijv ook poke center enzo aanpassen", daarna "Of juist spannendere layouts in de emerald stijl", "Probeer maar wat dingen", "Toon je skills".

Dezelfde plattegrond (46×50 cellen, vier hoogtes, drie watervallen, 14 gebouwen) twee keer gebouwd. "Watervalstad" is een werknaam. Alleen beelden, niet in de ROM; wacht op Jordi.

| Beeld | Wat |
|---|---|
| `watervalstad_emerald.png` | Emerald-tegels, omgekleurd |
| `watervalstad_eigen.png` | eigen stijl: alles zelf getekend, geen Emerald-tegels |
| `gebouwen_eigen.png` | Center, Mart, gym en huizen in de eigen stijl |
| `streken_eigen.png` | dezelfde eigen tegels met andere paletten: hoogland, sneeuw, nacht |

**Budget** (grens: 1024 tegels, 13 paletten). Emerald: 298 tegels, 15 paletten, 78 cellen met meer dan twee lagen. Eigen stijl: 1478 tegels, 29 paletten; past nog niet. Bij de eigen telling zijn slagschaduwen, bomen op tussenposities, lantaarns, bloemen en de varianten van de huizen niet meegerekend.

**Looproutes:** `python3 tools/concept/kaarten/watervalstad.py` controleert of elke deur bereikbaar is via paden, trappen en bruggen (alle 14 goed). Nog niet in de emulator.

**Maken:** `wv_emerald.py` en `wv_eigen.py` (tekenset in `eigen.py`), plattegrond in `watervalstad.py`.
