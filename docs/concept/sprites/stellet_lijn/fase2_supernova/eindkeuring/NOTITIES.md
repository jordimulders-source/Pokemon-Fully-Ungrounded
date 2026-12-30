# Eindkeuring Dragonfly Cave op sprite_r3 (supernova, fase 2)

Opdracht (Jordi, 24 nov: "schaduw, belijning, kleurtinten, dragonflycave"): alle drie toetsen én verbeteren, naast de maatstaf
(Dundragoon, Princadee, Skinguin, Zapacha) en Gen 3 `_gba` (Salamence, Aerodactyl, Flygon; purper ook Gengar, Haunter, Crobat).
Alleen uitvoering: vorm, silhouet en onderdelen van r3 blijven. Ogen zonder pupil zijn bewust (ontwerpregel lijn).

Bestanden: `ek1.png` (64×64, index 0 transparant, 14 kleuren + transparant), `ek1_8x.png`, `ek1_donker.png` (+ `_8x`: dezelfde
pixels met het r3-palet, zie keuze onderaan), `vel.png` (r3 | ek1 | model op 8×; daaronder 1×/2× op licht en donker: r3, ek1,
ek1_donker, Dundragoon, Princadee, Salamence), `diff.txt`.
Opnieuw bouwen: `python3 meet.py; python3 ek1.py; python3 vel.py`. Hulp: `meet.py` (modelhelderheid/-kleur per spritepixel,
geometrie uit `../sprite_r3/geo.py`, schrijft `meet.npz` ±200 KB), `tabel.py x0 y0 x1 y1` (index + modelhelderheid als raster),
`zoom.py uit.png x0 y0 x1 y1 [sprites]` (model met raster naast sprites), `analyse.py` (licht op de buitenrand, zwart aan de
lichtkant, zwart binnen, kleine clusters), `afwijk.py` (pixels ≥ 2 tintstappen van het model).

## Bewijs
`diff.txt`: r3 → ek1 = **26 pixels**, silhouet (index 0) identiek (assert in `ek1.py`), geen buitenlijnpixel verplaatst.
Het palet is voor 6 paarse indexen anders (alleen waarden).

## Belijning (DC r. 80–170, 340–470): oordeel en wijzigingen
Oordeel r3: grotendeels al volgens de gids en de maatstaf. Buitenlijn 1 px; lichtkant (boven/links) in de eigen donkerste tint
(paars 3, rood 7), schaduwkant (rechts/onder) zwart 1; geen afwisseling zwart/selout op één rand; geen dubbele zwarte lijnen.
Fouten tegen de gids (8 px, allemaal gerepareerd):
| zone | px | wat |
|---|---|---|
| B1 kop linksboven | 1 | (17,26) zwart op de lichtkant → 3, sluit aan op (18,25)/(19,25); zwart blijft de boog links/linksonder (16,27)–(15,28), zoals de Popplio-meting in SPRITE_KERN |
| B2 vlies linkervleugel | 2 | (9,26), (10,27): lichtrood 8 óp de bovenrand → outline base 7; de lichte streep (9,27) blijft 1 px binnen de lijn (outline highlight binnen) |
| B3 rode vleugelpunt rechts | 3 | (51,24) 8, (50,25) 9, (49,26) 9 op de bovenrand → 7; hooglicht a (51,25), (50,26) blijft binnen |
| B4 bolrand linksboven | 2 | (18,37), (19,38) rood 8 op de buitenrand (lichtkant; model daar lijn, helderheid 19/5) → 7 |
| B5 verre voet | 1 | (41,61) licht 5 op de onderrand (schaduwkant) → zwart 1 |
Gelaten (bewust, gelijk aan fase 3 ek4): kleine scherven (2–3 px breed) houden licht op de rand, te smal voor lijn + vulling;
binnenlijn kop/vleugel (16,27), (15,28) zwart: de vleugel erachter is zelf 2/3, een paarse lijn scheidt daar niets (keuring_r2).

## Schaduw: oordeel en wijzigingen
Oordeel r3: licht linksboven klopt overal (kop: lila glans linksboven, sikkel e rechts; bol: linkerplaten midden, rechter- en
onderplaten donker; dijen met glansstreep), en volgt het model per pixel (`tabel.py`: kop 73–75 vlak, glans 115–120, schaduw
46–47; rechterplaten 29–34). De grens kop 5 → e is gebogen (x25 → 24 → 23 ×3 → 22), geen band. Geen pillow shading.
Drie plekken weken af van het model (13 px):
| zone | px | wat |
|---|---|---|
| T1 staart onderkant | 3 | model: rode onderkant loopt door van x40 tot de punt; r3 had drie paarse onderbrekingen → (42,53), (45,52), (47,51) 8. Nu één doorlopende rode boog |
| T2 voorrandstreep vleugel rechts | 5 | model: lila streep boven, dooft naar de vleugelbasis uit tot middenpaars; r3 had 6 tot onderaan → (40,31) (40,32) (39,33) (38,34) (37,35) 5. Streep loopt nu af van licht naar midden |
| T3 band onder de voorrand | 5 | model 39–43 onder de streep (veld 54–55): (43,27) (42,28) (42,29) (42,30) (41,31) 4 → e. Lichte rib + schaduw eronder, alleen waar het model hem toont (rij 27–31) |
| T4 vleugelwortel | 4 | model 40–41 waar de vleugel achter bol/kop verdwijnt: (36,36) (37,36) (36,37) (36,38) 4 → e |
Gecontroleerd en gelaten: gloed/barsten (r3 punt 6 al per cel gemeten), ogen, nabije dij (glans 6 op modelplek 154–159),
verre voeten, scherven.

## Kleurtinten: oordeel en wijziging (alleen paletwaarden)
Oordeel r3: rood → oranje → witgeel heeft goede hue shift en stappen (49/84/126/155/194/226/248). Het paars zat te dicht op zwart:
2 (L22) en 3 (L36) zijn bijna 1 (L13), waardoor de donkere platen op 1× en op donkere achtergrond in de omlijning opgaan; Gen 3
purper heeft de donkerste lichaamstint duidelijk boven zwart (Aerodactyl 39/89/122/163, Gengar 54/91/125/156, Haunter 64/110/159/185,
Crobat 65/100/135/178). Ek1 tilt het paars op en zet de stappen ruimer; zwart 1 en alle roden gelijk; hue shift blijft
(donker blauwer, licht roziger).
| index | r3 | ek1 | helderheid |
|---|---|---|---|
| 2 | 28,14,50 | 40,20,66 | 22 → 31 |
| 3 | 44,24,80 | 60,32,100 | 36 → 48 |
| e | 70,36,108 | 84,44,128 | 54 → 65 |
| 4 | 98,52,138 | 112,60,156 | 75 → 86 |
| 5 | 134,76,174 | 146,86,188 | 104 → 115 |
| 6 | 190,134,222 | 198,142,228 | 160 → 168 |
Stappen 1-2-3-e-4-5-6: 18/17/17/21/29/53 (r3: 9/14/18/21/29/56).

## Keuze voor Jordi
- **ek1** (paars opgetild): platen, poten en staart lezen beter op 1× en op donker, dichter bij Gen 3-purper.
- **ek1_donker**: dezelfde 26 pixels, r3-palet: donkerder korst, dichter bij de helderheid van het model.
Voorstel Claude: ek1 (kleur mag van het model afwijken; de korst blijft donker).

## Checklist (E-punten FAKEMON_CHECKLIST)
E1 verre kant donkerder: ok (verre poot/vleugel in 2/3/e). E2 overlap met omlijning: ok (dij/bol, kop/vleugel). E3 aandeel zeer
donkere pixels: Dark-achtige korst, hoger dan 0,13 en bewust (model).

## Ter info voor Jordi (ontwerp, niet aangeraakt)
- Het rechtervleugelveld is in het model één vlakke tint; ook na T3/T4 is het grotendeels één paars. Meer volume zou tekenen zijn.
- Links onder op de bol mist een deel van de dwarsbarsten uit het model (al genoemd in r3).
