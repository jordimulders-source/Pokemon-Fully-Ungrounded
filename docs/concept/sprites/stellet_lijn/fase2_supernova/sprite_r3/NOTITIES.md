# Supernova (fase 2): sprite r3

Resultaat: `sprite_r3.png` (64×64, geïndexeerd, index 0 transparant, 14 kleuren + transparant), `sprite_r3_8x.png`,
`vel.png` (r2 | r3 | model op 8×; daaronder r2 en r3 op 1×/2× op licht en donker, Skinguin en Dundragoon ernaast).
r3 = r2 + alleen de benoemde keurpunten uit `../keuring_r2/`. Opnieuw bouwen: `python3 r3.py && python3 vel.py`
(leest `../sprite_r2/sprite_r2.png`, schrijft ook `diff.txt`). Meethulpjes: `zoom.py`/`detail.py` (model met spriteraster
naast de sprite, uitvoer in `zoom/`), `subcel.py` (3×3 subcellen per spritecel, dichtstbijzijnde paletkleur),
`grpcel.py`/`barstcel.py`/`barstauto*.py` (aandeel en helderheid gloeiende barst per cel). `geo.py` heeft `mgrp.npy`
nodig: eerst `python3 labels.py` (maakt `mgrp.npy`/`mlab.npy`, 4 en 8 MB, staan in `.gitignore`).

## Bewijs bevroren
`diff.txt`: indexdiff r2 → r3 = 43 px, **buiten de zones 0 px** (assert in `r3.py`), silhouet (index 0) identiek.
Het palet is wel overal anders (punt 9): alleen waarden, geen pixel verplaatst.

| punt | zone | px | wat |
|---|---|---|---|
| 1 vlies | x8–15 y25–34 | 15 | buitenrand 8→7, daarbinnen 8→9 |
| 2 spies | x9–14 y22–30 | 5 | streep 5, rand e→3 |
| 3 kop/vleugel | x15–18 y25–28 | 3 | lijn index 1 |
| 4 snuit | (15,29) | 1 | c→5 |
| 5 oog | x19–22 y29–31 | 5 | zie hieronder |
| 6 barsten | x19–33 y44–51 | 9 | zie hieronder |
| 7 scherven | x49–55 y24–33 | 5 | rand →7 |
| 8 verre voet | – | 0 | niet uitgevoerd, zie hieronder |

Zones 1 en 3 zijn iets ruimer dan in de keuring (vlies x tot 15, scheiding vanaf x15), omdat de modelvorm daar doorloopt.

## Per punt (alles "overgenomen uit het model", gemeten met `zoom.py`/`subcel.py`)
1. **Rood vlies.** Model: donkerrode rand buiten, lichtoranje streep vlak binnen de bovenrand, verder rood, zwarte onderlijn.
   Gedaan: buitenrand (8,25)–(8,27), (9,28)–(9,29), (10,30)–(10,32), (11,33) → 7; oranje streep (9,27), (10,28), (10,29)
   (bovenste strook) en (11,31), (11,32), (12,33) (onderste strook) → 9; rest blijft 8; zwarte onderlijn (12–13,34) bleef.
   (9,26) blijft 8: dat is een buitenrandpixel, dus geen oranje op de rand. Rij 30 heeft geen oranje: daar scheidt het
   model de twee stroken, zodat de twee punten blijven lezen.
2. **Paarse spies.** Model: lila streep (helderheid ±120) vlak binnen de zwarte rechter-/bovenrand, van (10,22) tot ±(13,26).
   Op dit raster valt de streep in de randcellen; de rand moet donker blijven, dus de streep ligt 1 px naar binnen:
   (11,24), (12,25), (13,26) → 5; randcellen (11,23), (12,24) e→3 (zelfde rand als de rest van de spies).
   Pixel die niet 1-op-1 uit het model komt: die verschuiving van 1 px.
3. **Kopomlijning.** Model: zwarte lijn tussen kop en donkere vleugel. Index 1 op (17,26), (16,27), (15,28): een
   doorlopende diagonaal van 1 px die aansluit op de bovenrand (18,25). (16,26) blijft vleugel (2).
4. **Snuitpunt.** (15,29) → 5 (kopkleur); alleen (15,30) blijft licht.
5. **Oog.** Amandel = rij 30 x20–22 (d d c, ongewijzigd) + rij 31 x20 c, x21 b (onderste rij iets warmer, zoals in het
   model). (21,29) → 5 en (22,29) → 4 (kop/ooglid, model 544/4ee boven); (19,31) a → 4 (model daar kop, 44b/444).
   Oog is nu 5 px, geen pupil (bewust).
6. **Barstuiteinden.** Per cel aandeel gloeiende barst en de helderheid van de barstkern in het model (`barstcel.py`,
   `barstauto_kern.py`). De stippels kwamen uit afwisselende tinten langs één lijn. Gedaan:
   - linker gloedrand kolom 23: c-b-**9**-b-a → c-b-**b**-b-a ((23,48) 9→b);
   - barst A linksonder: rij 50 a-**b**-a → a-a-a ((22,50) b→a); loopt naar de rand;
   - barst B (kolom 24, omlaag) bleef: c-c-c-b-a-9, al doorlopend; (24,50) b hoort daarbij;
   - de plaat die van onder in de gloed steekt (model: donkerrode V met paars eronder): punt (27,48) e→8, rand (26,48)
     b→9 en (28,49) a→9, paars (26,49), (27,49) 9→e. Zo houdt de gloed scherp op bij de plaat;
   - barst C (kolom 29–30, omlaag): kolom 30 a-**9**-**b**-a-a-a → a-a-a-a-a-a ((30,49) 9→a, (30,50) b→a); (29,49) b
     blijft als lichte kern bovenaan (kolom 29: d-c-b-a, doorlopend). Dwarsbarst rij 51 (31–32) bleef.
7. **Scherven.** Bovenrand scherf A (53,25), (54,25), (55,25) en scherf B (53,30), (54,30) → 7 (donkerrood); zwart aan
   de schaduwkant zat er al ((55,26), (54,27), (54,31)).
8. **Verre voet: niet uitgevoerd.** Gemeten in het model: de lichtste paarse pixels van de verre voet zijn helderheid
   74–77 (teen rond (29,59), kleur ±101,52,117 = index 4/5 en (29,59) is in r2 al 4). De 122–155 uit de keuring is
   witte achtergrond die in de randcellen (30,58)–(30,60) meetelt (lichtste pixels daar 253–255 grijs-wit). Een lichte
   klauw zoals de nabije voet (model 170–178) staat niet in het model; toevoegen zou een pixel zijn die niet uit het
   model komt. Beslissing aan Claude/Jordi.
9. **Palet** (alleen waarden; Taillow-stappen ±30–40 zijn met 7 paarstinten tussen 12 en 161 niet haalbaar, wel ruimer):

   | index | r2 | r3 | helderheid |
   |---|---|---|---|
   | 2 | 36,18,56 | 28,14,50 | 28 → 22 |
   | 3 | 50,26,74 | 44,24,80 | 39 → 36 |
   | e | 64,33,94 | 70,36,108 | 49 → 54 |
   | 4 | 80,42,116 | 98,52,138 | 62 → 76 |
   | 5 | 112,62,156 | 134,76,174 | 88 → 105 |
   | 6 | 166,118,206 | 190,134,222 | 142 → 161 |

   Stappen 1-2-3-e-4-5-6: 10/14/18/22/29/56 (r2: 16/11/10/13/26/54). Hue van 263° (2) naar 278° (6): donker blauwer,
   licht roziger. Kop (5/6/4) staat nu duidelijk los van de vleugel (3/e/2). Kop 105 ligt dichter bij het model (±103).

## Zelf gezien op 8× naast het model
- Vlies leest nu als rand + lichte streep + rood, zoals het model; twee punten blijven.
- Oog (5 px) is kleiner dan de modelamandel; dat is de vorm die de keuring vroeg. Groter maken zou rij 29 of x19 weer
  gebruiken.
- Spiesstreep is subtiel op 1× (3 px, index 5); 6 zou feller zijn dan het model (±120).
- Niet benoemd en dus niet aangeraakt: (52,30) lila pixel tussen de vleugel en scherf B; links onder op de bol mist een
  deel van de dwarsbarsten uit het model.
