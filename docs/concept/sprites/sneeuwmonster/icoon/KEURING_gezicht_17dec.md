# Keuring gezicht (ogen_raster, §0 nr. 39), sneeuwmonster-lijn, 17 dec

Keurder-agent. Ik heb alleen beoordeeld en niets gewijzigd. Coördinaten: icoon = frame 1 (x,y), model = de front (x,y).
Ik heb pixel voor pixel vergeleken tussen m<n> en m<n>g, per fase.

## Wat er echt veranderd is (pixeldiff m<n> → m<n>g)
- **Sloshie:** in alle rondes en fasen zijn 2–4 oogpixels veranderd. De rest van het icoon is identiek, frame 2 ook.
- **Saunowman:** alleen f00 en f10 zijn veranderd, steeds 2 px van het linkeroog. **f01 en f11 zijn pixel voor pixel gelijk aan de oude ronde** (m1g–m5g).
- **Yetitowel:** in f00 is 1 px veranderd, in f10 6 px en in f11 3 px. **f01 is gelijk aan de oude ronde. m2g is in alle fasen gelijk aan m2**: de `gf`-vakken zijn niet verschoven, dus m2g is geen nieuwe versie (§0 nr. 36).
- In geen enkele soort is het lijf, de kleur of een vlak veranderd.

## Sloshie (model: elk oog 4×4, links x23–26 y22–25, rechts x30–33 y23–26; norm in het icoon 2×2; geen mond)
| Ronde/fase | Ogen in het icoon | In verhouding? | Leesbaar als oog? | Slechter dan oud? | A/B | Cijfer |
|---|---|---|---|---|---|---|
| m1g f00 | L (11–12,14–15), R (15–16,15–16) | ja, 2×2 (oud: '+' 3×3) | matig: het linkeroog plakt aan de omtrek x10 | nee | A ja, B matig | 5,5 |
| m1g f01 | L (11–12,14–15), R (14–15,15–16), beide los | ja | haakje (zie glans) | nee | ja/ja | 6 |
| m1g f10 | L (11–12,14–15) aan de omtrek x10, R (15–16,14–15) | ja | links niet | nee | ja/matig | 5,5 |
| m1g f11 | L (11–12,14–15), R (14–15,14–15) | ja, maar het rechteroog zit niet lager (in het model 1 px lager) | haakje | nee | ja/ja | 6 |
| m2g f00 | L is een L-vorm aan de omtrek x10, R is effen 2×2 | ja | links niet | nee | ja/matig | 5,5 |
| **m2g f01** | L (11–12,14–15) en R (14–15,15–16), effen 2×2, los | ja | **ja, twee nette ogen** | nee | ja/ja | **6,5** |
| m2g f10 | L smelt met de omtrek tot een donker blok (10–12,14–15), R is een L | ja | links niet | nee | ja/nee | 5 |
| m2g f11 | L hangt aan de omtrek (10–12,14), R is een L | ja | matig | nee | ja/matig | 5,5 |
| m3g f00–f11 | net als m1g, plus het lichtblauwe vlak uit m3 (effen.py 0,25–0,34) | ja | net als m1g | nee | ja/matig | 5–6 |

**Fout in m1g/m3g (glans):**
- De witte "glanspixel" in het icoon (linksboven in elk oog) is niet de glans uit het model. Het is de witte hoekpixel buiten de oogring: (23,22) links en (30,23) rechts.
- De echte glans zit op (24,24) en (31,25), in de onderste helft van het oog. In het icoon zou hij dus in de onderste rij van het 2×2-oog moeten staan.
- Gevolg: het oog wordt een haakje '┘', geen rond oog met glans.
- In m2g (`donker`) zit dit probleem niet.

**Top-3:** m2g f01 (6,5), m1g f01 (6), m1g f11 (6).

## Saunowman (model: L 4×5 (x21–24 y19–23) → norm 2×3; R 5×5 (x30–34 y20–24) → norm 3×3; golvende mond 13×2 (x21–33 y25–26) → norm 7×1, golf over 2 rijen)
| Fase | Ogen | Mond | In verhouding? | Leesbaar? | Opmerking |
|---|---|---|---|---|---|
| f00 g | L 2×3 (10–11,10–12), R 3×3 (15–17,10–12) | recht, (10–17,13) = 8 breed | ogen ja; mond 1 px te breed, golf weg | **L nee**: het oog plakt op rij 10 en 11 aan de omtrek x9. In het model zitten er 2–3 witte px tussen (x18–20) | oud: L was 3 breed |
| f01 (= oud) | L 2×3 (10–11,10–12), R 3×3 (14–16,10–12) | recht, (10–16,13) = 7 breed | ogen ja; golf weg | L raakt de omtrek alleen op (9,10) | niet nieuw |
| **f10 g** | L 2×3 (10–11,9–11), R 3×3 (15–17,10–12) | **golf**: (10,12),(12–13,12),(11,13),(14–16,13) = 7 breed | **ja, ogen en mond** | ja; L raakt de omtrek op (9,10) | oud: L was 3 breed |
| f11 (= oud) | L 2×3 (10–11,9–11), R 3×3 (14–16,10–12) | 10 px, met een klont van 2×2 op (10–11,12–13) | mond te dik links | L raakt de omtrek op (9,9) | niet nieuw |

- **m5/m5g (pal5):** de mond staat op 14 (donkergrijs), even donker als de ogen. In het model is de mond lichter dan het oog: (62,96,140) tegen een lidlijn van (24,32,56). In pal3 staat de mond op 4 (blauw), en dat klopt.
- **m1g–m3g:** de eerdere afkeur blijft gelden. m1g heeft een rode emmer, en m1g–m3g hebben het grote effen wit (KEURING_17dec). Volgens §0 nr. 38 zijn ze dus geen kandidaat. Het gezicht verandert daar niets aan.
- **Niets slechter geworden.**

| Ronde/fase | A/B | Cijfer |
|---|---|---|
| m4g f10 | ja/ja | 6,5 |
| m5g f10 | ja/ja (mond donker) | 6,5 |
| m4g f01 = m4 f01 | ja/ja | 6,5 |
| m5g f01 = m5 f01 | ja/ja | 6,5 |
| m4g/m5g f00 | ja/matig (L aan de omtrek) | 6 |
| m4g/m5g f11 | ja/matig (mondklont) | 6 |
| m1g–m3g, alle fasen | | ≤ 5 (effen wit, emmer) |

**Top-3:** m4g f10, m5g f10, m4g f01. Let op: m4g f01 is gelijk aan m4 f01.

## Yetitowel (model: elk oog 4×2, een lidlijn (62,96,140) boven met de pupil (24,32,56) eronder, L x26–29 y23–24 pupil (28,24), R x32–35 y23–24 pupil (33,24); norm 2×1; neus (30,25) en mondhaak (33,26), elk 1 px)
| Ronde/fase | Gezicht in het icoon | In verhouding? | Leesbaar? | Slechter dan oud? | Cijfer |
|---|---|---|---|---|---|
| m1g/m3g/m4g f00 | L (12,11)=4 + (13,11)=15; R (15,11)=4 + (16,11)=15; neus (14,12); mond (16,12) | L ja. **R leest 3 breed**: (17,11)=4 komt uit de gewone reductie, omdat x35 van het model in een derde blok valt (x35–36) | **nee**: <br>- de mondhaak (16,12) zit direct onder de pupil (16,11), samen een verticale balk van 1×2. In het model zit er een rij tussen (y25)<br>- de lidlijn staat naast de pupil, niet erboven, en heeft hetzelfde blauw (4) als de vachtlijnen eromheen ((13,10)=4) | nee (1 px: (14,11) van 6 naar 3) | m4g 5, m1g/m3g 4,5 (grijze steenpixels 1 op (15,10) en (17,10) in het voorhoofd) |
| alle f01 (= oud) | L (13,11)=4 + (14,11)=15; R (16,11)=15 + (17,11)=4; neus (15,12); mond (16,12) | ogen 2×1 ja | **nee**: (16,11), (15,12) en (16,12) vormen samen een zwarte klodder (rechteroog, neus en mond) | niet nieuw | m4 4,5, m1/m3 4 |
| m1g/m3g/m4g f10 | ogen alleen blauw: (12–13,10) en (15–16,10). **De pupillen zijn WEG** (KEUZE.txt: WEG). Zwart alleen op de neus (14,11) en de mond (16,12) | — | **nee**: de neus tussen de ogen leest als één oog in het midden. m1g/m3g hebben ook een grijze pixel 1 op (14,10) | **ja, slechter**: oud m4 f10 had pupillen (te groot, 3×2), g heeft geen ogen (§0 nr. 15) | 3,5 |
| m1g/m3g/m4g f11 | ogen alleen blauw: (13–14,10) en (16–17,10). **De pupillen zijn WEG**. Neus (15,11), mond (16,12) | — | nee | ja, slechter (§0 nr. 15). Oud had wel donker, maar als een balk van 3 px op (13–15,11) | 3,5 |
| m2g | identiek aan m2 | — | — | geen nieuwe versie | net als m2 |

- Bij Yetitowel haalt geen enkele versie lat A op het gezicht. Wat buiten het gezicht ligt, is ongewijzigd: lijf, stenen en emmer zijn net als in de oude rondes.
- **Top-3 (relatief):** m4g f00 (5), m4 f01 = m4g f01 (4,5), m1g f00 (4,5).

## Samenvatting per soort
| Soort | Gezicht nu in verhouding? | Beste (ronde fase) | Nog mis |
|---|---|---|---|
| Sloshie | ja, beide ogen 2×2 (oud 3×3 '+') | m2g f01 · m1g f01 · m1g f11 | m1g/m3g: de glans is de hoekpixel (23,22)/(30,23) i.p.v. (24,24)/(31,25), en het oog wordt een haakje; f00/f10: het linkeroog plakt aan de omtrek x10 |
| Saunowman | ogen ja (2×3 en 3×3); mond alleen in f10 met golf | m4g f10 · m5g f10 · m4g f01 (= oud) | f00: L aan de omtrek x9 (rij 10–11) en de mond 8 breed en recht; f11: mondklont (10–11,12–13); m5: de mond is even donker als de ogen |
| Yetitowel | f00/f01: ogen 2×1, maar het R-oog leest 3 breed in f00; f10/f11 g: pupillen weg | m4g f00 · m4g f01 (= oud) · m1g f00 | de mondhaak (16,12) plakt onder de pupil (16,11); in f10/f11 g ontbreken de pupillen; de blauwe lidlijn gaat op in de blauwe vachtlijnen. Geen versie haalt A |
