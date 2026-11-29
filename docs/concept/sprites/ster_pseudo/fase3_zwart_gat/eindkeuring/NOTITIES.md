# Zwart gat fase 3: eindkeuring ek1 (Dragonfly Cave: schaduw, belijning, kleurtinten + kop netjes rond)

Bron: `../sprite_r4/sprite_r4b.png`. Resultaat: `ek1.png` (64×64, index 0 transparant, 11 kleuren + transparant, palet ongewijzigd),
`ek1_8x.png`, `vel.png` (ek1 | r4b | model op 8×, Dundragoon en Princadee/awki als maatstaf, kop 12× ek1 | r4b | model, 1×/2× licht en donker).
Opnieuw bouwen: `python3 ek1.py` (log per pixel in `ek1_log.json`), bewijs `python3 diffcheck.py` (`diffcheck.txt`), vel `python3 vel.py`.

## Kop (Jordi: "het gezicht is nog niet netjes rond" · "de vorm van het model mag daar iets meer terug komen")
- Lokale fit van de kop op het model (`kopfit.py`: schaal 10,3 natieve px per spritepixel, IoU 0,97; de kop krimpte in r1 minder dan de rest).
  Omtrek per pixel uit die modeldekking (`kopmodel.py`), niets getekend.
- **Alpha erbij (12 px, alleen in de kopzone y16–28, x11–28, geen pixel weg):**
  - achterhoofd (model 88–99 %): (18,24) (19,25) (20,26) (21,26) (21,27) (22,27) (22,28) (23,28) [y,x]: de rechte trap achter de kop
    wordt de doorlopende boog van koepel naar nek zoals in het model;
  - kopkoepel bovenrand (model 30/33 %): (16,16) (16,21): bovenkant 6 breed i.p.v. 4, geen hoek van 3 px meer;
  - kaaklijn/keel (model 72/87 %): (26,21) (26,22): kin sluit aan op de keel zoals in het model.
- **Kop binnen (8 px):** oude buitenlijn die nu binnen ligt (18,23) (19,24) (20,25) (21,25) (22,27) → 2; zwarte "deuk"-pixels in de koepel
  waar het model licht is: (17,17) lum 49 → 2, (17,21) lum 31 → 2, (18,15) lum 90 → 4. Kaaklijn (zwarte binnenlijn kaak over nek) blijft.
- Kopzone omlijning (zie hieronder): 13 px. Ogen (22,19) (23,18–19) (24,17–19) exact gelijk, geen pupil, geen mond.

## Omlijningsronde (DC r. 80–170 / 340–470, zoals Dundragoon/Awki)
Regel: pixel met lucht rechts of onder, of randnormaal naar beneden (zwarte boog linksonder) = schaduwkant → zwart (1);
anders lichtkant → selout in de eigen donkerste tint 2, of 3 als outline highlight waar het vlak erachter licht (4/5) is.
Licht (4/5) op de lichte buitenrand schuift één pixel naar binnen (6 px "hooglicht naar binnen").
Dunne stukken (2 px, geen binnenpixel): het lichte facet blijft (geen ruimte voor lijn + vulling, zoals de "91"-punten van Dundragoon); de staartspies blijft ongewijzigd.
| wijziging | px |
|---|---|
| zwart → 2 (lichtkant, selout) | 24 |
| 3 → 2 (lichtkant) | 21 |
| 2/3/4/5 → 1 (schaduwkant) | 31 |
| 4 → 3, 1/2 → 3 (outline highlight lichtkant) | 18 |
| hooglicht naar binnen (2/3 → 4) | 6 |
| **omlijning totaal** | **94** (+6 binnen) |
Totaal 118 pixels anders t.o.v. r4b (som van de zones is 120: (22,27) staat in kop-alpha én kop binnen, en één kop-binnenpixel kreeg daarna nog een omlijningstint).

## Bevroren (bewezen in `diffcheck.txt`)
- alpha-diff buiten de kop **0**; in de kop 12 (alleen erbij).
- 13 losse stukken (8-buren), zoals r4b; scherven niet samengevoegd.
- oranje strepen: zelfde plekken én tinten (0 gewijzigd); spiraal/blauw-wit: 0 gewijzigd; zwarte kern blijft zwart en omringd door blauw-wit.
- bol (y31–47, x19–39): 1 pixel, (44,39) 2 → 1 = schaduwkant van de dij aan de bolrand.

## Kleurtinten en schaduw
Palet niet veranderd: stappen blauw 10/36/58/93/146 (±22–53), oranje 63/118/165, blauw-wit 113/188/240; hue shift aanwezig.
Schaduw komt al uit de modelhelderheid (r1); niets gladgestreken, geen nieuwe tintgrenzen buiten de rand.

## Ter info voor Jordi (geen wijziging gedaan)
- De nek/het lijf direct achter de oranje banden (y24–25, x30–33) is in het model donker gevuld, in de sprite wit; buiten de kopzone, dus niet aangeraakt.
- De dunne scherven links hebben hun lichte facet op de buitenrand (te smal voor een lijn); bewust zo gelaten.

---
# ek2 (Jordi over ek1: "de hoofdvorm is nog steeds nie rond genoeg")

Alleen de KOP opnieuw, nu als geheel uit het model (niet via het schraprooster). ek1 blijft staan.
Script `ek2.py <naam> <k> <dy> <dx> x` (omgeving `KOPTOP`), vel `vel_ek2.py` → `vel_ek2.png`
(kop 12× ek2a | ek2b | ek1 | model op dezelfde maat; hele sprite 8× ek2a | ek2b | ek1 | model; 1×/2× licht en donker).
Uitkomst per variant in `ek2a_info.json` / `ek2b_info.json`.

## Werkwijze
- Kopfit (s = 10,3, ox 235, oy 259); variant-schaal k rond het oogmidden, zodat de ogen op hun pixels blijven.
- Kopzone = kader y13–28 × x9–30, min de andere stukken + 1 px marge (scherven blijven los), min nek/banden rechtsonder
  (y ≥ 24, x ≥ 23; y23 x ≥ 29), min alle oranje (plek en tint bevroren, ogen inbegrepen).
- Omtrek = modeldekking ≥ 50 %. Alleen randpixels die het model voor 35–65 % dekt mochten in of uit, en alleen als de koepelrand
  daardoor convexer wordt (stappen naar buiten, afnemend, geen 1-1-1-rechte stukken); verschuiving ±0,4 px gezocht op de beste boog.
- Tinten = mediaan modelhelderheid per pixel (zonder oranje) → dichtstbijzijnde paletstap (<22 → 1, <47 → 2, <75 → 3, <120 → 4,
  anders 5). Daardoor is de koepel donker navy zoals het model, met de hooglichtstreep linksboven (geen 4-blok meer zoals in ek1).
- Lijnen: 1 px DC-regel zoals ek1 (rechts/onder/linksonder zwart, licht-kant selout 2, of 3 bij licht vlak erachter).

## Varianten
| | ek2a: kop op modelmaat (k 1,0; dy −0,2) | ek2b: kop 110 % (k 1,1; dy +0,2, dx −0,2; bovenrij 16) |
|---|---|---|
| alpha vs r4b in de kop | +12 / −2 ((17,23), (22,11)) | +31 / −0 |
| alpha buiten de kop | **0** | **0** |
| tint anders dan ek1 (dekkend in beide) | 34 | 44 |
| totaal anders dan ek1 | 40 (0 buiten de kop) | 63 (0 buiten de kop) |
| koepel links (y16→22) | x17,15,14,13,13,12,12 | x15,14,13,13,12,11,11 |
| koepel rechts (y16→22) | x20,22,24,25,26,27,27 | x22,25,26,26,27,27,27 |
| stukken / kleuren / ogen / oranje | 13 / 11 / gelijk / gelijk | 13 / 11 / gelijk / gelijk |

- ek2b: groter dan 110 % kan niet: de koepel zou dan tegen de scherf erboven komen (y13–14, x16–18) en daarmee versmelten; daarom
  is de bovenrand op y16 begrensd (bij k 1,1 zou het model op y15 maar 2 px geven: een bultje).
- Eigen oordeel: ek2b leest het meest als de ronde koepel van het model (bredere bovenkant, achterhoofd buigt door naar de nek);
  ek2a is trouwer qua maat maar houdt de smalle top (4 px) die op 64 px hoekig leest.
