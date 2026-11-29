# Langpootmug: eindkeuring Dragonfly Cave (29 nov)

**Oordeel: BIJNA.** Schaduw, belijning en kleurtinten zijn getoetst en verbeterd. Jordi's correctie van de linker voelspriet is uitgevoerd. Er blijft één open punt: de verre vleugel is, zoals gevraagd, terug naar r3, en is daardoor één vlak W2 zonder bolling (zie onderaan).

**Bestanden**
- `langpootmug.png`: 64×64 P, index 0 transparant
- `normal.pal`: gelijk aan r5
- `langpootmug_8x.png`
- `vel.png`: eind | r5 | model op 8×, skinguin en dundragoon op 6×, en 1× en 2× op licht en donker
- `closeup_voelspriet.png`: r3 | eind | model, 12×
- `closeup_ondervleugel.png`

**Scripts (in volgorde)**
1. `stap1_voelspriet.py`
2. `stap2_ondervleugel.py`
3. `stap3_achterlijf.py`
4. `stap4_schrijf.py`

Meetscripts: `meet_sprieten.py`, `modelkaart.py`, `meet_lijnen.py`, `controle.py`, `closeup.py`.

## Bewijs (`controle.py eind.npy`)
- **Silhouet-diff t.o.v. r5: 0.** In de verre vleugel (r3-groep W) is de silhouet-diff t.o.v. r3 ook 0.
- 16 kleuren incl. transparant. Het palet is ongewijzigd.
- 157 pixels zijn anders dan r5:
  - verre vleugel + voelspriet: 81
  - nabije vleugel: 62
  - achterlijf: 13
  - een ader-/randpixel: 1
- Ogen, vals oog en handjes: 0 px gewijzigd.
  - Nabij oog x18–23, y21–27: 0.
  - Vals oog: 0.
  - De 3 pixels in rij 22 boven het verre oog horen bij de verre vleugel. Het oog zelf (rij 23–27) is niet aangeraakt.

## 0. Correctie Jordi: verre vleugel en linker voelspriet
Jordi: "nu is de vleugel foutief mee gekleurd" · "de voelspriet overlapt de vleugel maar moet niet hetzelfde kleurpalet zijn" · "het komt denk ik omdat de voelspriet dunner is dan de rechtse".

- **Verre vleugel terug naar r3 (80 px):** de hele r3-groep W heeft weer de r3-indexen W2/W1/W3. De verre vleugel is daardoor weer donkerder dan de nabije (basis W2 tegen W1).
- **Voelspriet (15 px) in de eigen tinten:** de spriet ligt langs de zwarte rechterrand van de verre vleugel, zoals in het model. Per rij (13–18) staat er een lijn H3, een kern H1 en de bestaande zwarte rand. Daarbij:
  - de punt rij 12 x14–15 in H3;
  - de aansluiting op de kop (16,19) in H3.
  - Dit is dezelfde opbouw als de rechter spriet (9,7,1).
- **Breedte gemeten in het model** (`meet_sprieten.py`): helderheidsprofiel loodrecht op de as, 5 doorsneden per spriet.

  | | Breedte incl. omlijning | Lichte kern |
  |---|---|---|
  | Links | ±2,4 px | 1,29 px |
  | Rechts | ±2,7 px | 1,53 px |

  - Links is dus ±0,9× zo breed als rechts.
  - Aan de rechterkant liggen in het model nog een strookje vleugel (±0,4 px) en de zwarte vleugelrand (±0,4 px) tegen de spriet.
- **Hoe de sprite dat volgt:**
  - Rechts: 3 px per rij op 45°, loodrecht ±2,1 px.
  - Links: 3 px per rij op ±22°, loodrecht ±2,7 px, waarvan de zwarte rand gedeeld is met de vleugelrand.
  - Smaller kan niet: met 2 px is er geen plek meer voor lijn + kern.
  - Met 4 px (lijn + H1 + H2 + zwart) wordt hij ±1,7× de rechter. Daarom 3 px.
  - Hij is nu niet meer dunner dan de rechter en valt door de warme crème kern (H1 lum 206 tegen W2 158) en de bruine H3-lijn duidelijk buiten het vleugelpalet.
- **Opruimen (4 px):** de oude r3-sprietlijn (kolom x14 rij 13–15 en (15,15)) wordt W2. Anders liggen er twee lijnen naast elkaar. Om dezelfde reden worden de r3-lichtpixels (16,17) en (16,18) W2.
- **Buitenrand verre vleugel (15 px):**
  - Lichtkant (boven/links) wordt selout W3: punt (11,7), rij 8–9 en de linkerrand.
  - De losse zwarte (11,16) tussen W3 wordt W3. Gids-kernregel: "nooit zwart en donkerlila om en om".
  - (15,11) aan de schaduwkant wordt zwart; dat sluit aan op de zwarte rand rij 12–18.

## 1. Schaduw / volume
**Nabije vleugel, onderste deel (rij 21–28), 62 px.** Het model is uitgelijnd op de bevroren silhouetrand (`modelkaart.py`: verschuiving dx −0,5 / dy +0,25, IoU 0,94). Per cel is gemeten wat het aandeel aderpixels is (lum 50–118).

De oude patchwork van W1/W2-blokken van 4 px (rij 23–26, las als strepen) is nu basis W1 met 1-px aders in W2 op de gemeten modeladers:
- **Ader a:** (28,23) → (32,21), schuin naar het valse oog.
- **Ader b:** rij 25 x28–33 → rij 24 x34–38 → rij 23 x39–42. Dit is de stijgende hoofdader (model 38–56 %).
- **Ader c:** tak (34,26) naar de onderader.
- **Ader d:** (39–40,26) → (41–42,25).
- **Onderader rij 27:** alleen waar het model < 127 is (x29–37 en x41). Bij x38–40 (model 130–143) blijft het W1, zodat de schaduwvorm onderaan dikker en dunner wordt en geen rechte band meer is.
- **De rechte run van 5 px idx 2 onder het oog (rij 22 x39–43, model 115–146 = geen lijn)** is nu W2/W1/W1/W1/W2.

**Rij 28 (de rechte run van 10 px idx 2):** de lijn volgt nu het model. Hij loopt op rij 28 x28–33 en zakt dan naar rij 29 x34–37. Rij 28 x34–37 is weer vleugel: het model is daar 126–145, met 0–12 % zwart.

**Achterlijf:** het volume (H1 bovenaan als bolling, H2, en B3 als sikkel onderaan) uit r4/r5 klopt met het model. Alleen de rand is aangepast (zie punt 2).

## 2. Belijning volgens de gids
Gids, letterlijk (r. 103–106): *"The "outline shadows" are always black (or ever-so-slightly off-black) on Pokémon sprites"*.

Gids (r. 404–407): *"we take the base outlining shade for every color and color all of the outline except the shadows in that color, and remove the clusters so that the outline is always one pixel wide."*

Gids (r. 409–413): *"lighter pixels on the inside of the outline are a far better idea and can make the sprite look smoother against dark backgrounds"*.

Gids (r. 425–429): *"Put some of the shadow/outline highlight color on the outlines in the very most highlighted parts ... place pixels of the outline highlight color on the inside of the outline rather than the outside."*

**Gemeten** (`meet_lijnen.py`: randpixels aan de schaduwkant die zwart zijn):

| Sprite | Zwart aan de schaduwkant |
|---|---|
| Skinguin | 100 % |
| Dundragoon | 100 % |
| Zapacha (viscacha) | 99 % |
| Princadee (awki) | 68 % |
| Masquerain (Gen 3) | 33 % |
| Dustox (Gen 3) | 46 % |
| Ninjask (Gen 3) | 39 % |
| Beautifly (Gen 3) | 33 % |

Een lichte tint (> 150) aan de lichtkant van de rand komt in de maatstaf-sprites niet voor (0 %).

**Langpootmug zonder poten en handjes:**

| | Zwart aan de schaduwkant | Lichte pixels op de schaduwrand |
|---|---|---|
| r5 | 57 % | 3 |
| eind | 66 % | 0 |

**Uitgevoerd:**
- **Achterlijf bovenrand (7 px):** H1/H2 op de buitenrand (lichte tint op de rand) wordt H3 (outline base).
- **Achterlijf onderrand en punt (5 px):** B3 wordt zwart (model 19–75 % zwart). Het gaat om (40–42,36), (42,35) en (39,37).
- **Vleugel onderrand x38–40 rij 28:** W2 op de buitenrand aan de schaduwkant wordt zwart.
- **(51,12):** een enkele W3 naast zwart (dubbele rand) wordt W2.
- **Binnenlijnen:**
  - De segmentlijn van het achterlijf (35,31–32) wordt H3, zodat hij aansluit op de bovenrand.
  - Vleugeladers zijn W2 en de rand tussen vleugel en achterlijf is W3 (eigen donkerste tint, geen zwart).

**Bewust niet aangeraakt:**
- Lichte B1 op de rand van dunne poten en handjes. Kernregel: "behalve glans en dunne poten"; de handjesvorm is bevroren.
- De iris van het verre oog op de linkerrand (oog, niet aanraken).

## 3. Kleurtinten
- **Palet ongewijzigd** (16, incl. transparant). Hue shift is aanwezig: lichter is geler/warmer, donkerder is roder/paarser (H3, B4) of grijzer (W).
- **Helderheidsstappen:**
  - H0–H2: 33/43.
  - W1–W2: 43.
  - B1–B4: 51/40/30.
  - H3 (60 onder H2) en W3 (80 onder W2) worden alleen als lijn/selout gebruikt, niet als schaduwtint. Gids r. 115–119: *"The outlines must be reasonably dark."*
  - Ter vergelijking: de Gen 3-paletten (Dustox, Ninjask) hebben ook sprongen van 40–60 naar hun lijntint.
- **Tintvlakjes < 3 px buiten poten en ogen:** 0. Het enige dat overblijft is (46,13), W1 tussen rood en zwart van het valse oog. Dat hoort bij het vals-oogpatroon en is niet aangeraakt. Daarnaast zijn er 1-px stukjes in de dunne poten.
- r5 had 7 tintvlakjes; die van dit gebied zijn opgelost.

## Ter info voor Jordi (geen eis)
- **Verre vleugel:** volgens jouw opdracht weer zoals r3, één vlak W2 zonder bolling. Het model heeft daar een lichtere binnenrand en donkere aders. Als je die wilt, kan dat in een volgende ronde (vorm blijft).
- **Geen hooglicht op de nabije vleugel:** W1 is al de lichtste vleugeltint en het palet is vol (16). Het model is daar ook vlak (±147).
- **Linker voelspriet:** de sprite houdt de spriet tegen de bevroren rechterrand. In het model ligt de crème kern ±1 px verder naar links (de silhouetrand is daar ±1 px breder dan het model).
