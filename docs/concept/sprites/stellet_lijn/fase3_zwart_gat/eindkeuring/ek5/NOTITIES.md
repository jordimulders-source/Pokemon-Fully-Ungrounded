# ek5 (Jordi over ek4 en ek4_dij: "ze zijn bij beide nog wat hoekig, de staart heeft ook nog 1 lange horizontale lijn die smoother mag")
Regel: "De vormen in het model zijn leidend, dat het niet pixel voor pixel overgenomen kan worden is niet erg".

Basis `../ek4/ek4_dij.png`. Resultaat `ek5.png` (+ `ek5_8x.png`), `vel.png` (ek5 | ek4_dij op 8×; poten + staart 12×: ek5 | model | ek4_dij;
1×/2× licht en donker). Opnieuw bouwen: `python3 basis.py; python3 ek5.py; python3 lijn.py; python3 afwerk.py; python3 check.py; python3 vel.py`
(`ek5_ruw.png`, `ek5_lijn.png` = tussenstappen). Hulp: `mgrid.py` (model met spriteraster).

## Werkwijze
- Modelomtrek eerst glad (Gaussian σ 3 modelpx, Gemini-trapjes weg), op spritemaat via een fit op de poten (S 12,4, ox 91, oy 49).
  De modelstaart eindigt ±2,5 px verder dan de bevroren spies: de staart is naar de spies getrokken (w = (x−43)/11; model = (y−0,5w, x+2,5w)).
- Dekking per pixel (8×8 subsamples) als gids; de omtrek per rij gekozen als schone boog (`SP` in `ek5.py`): stappen die geleidelijk veranderen.
- Tinten: pixels die in ek4_dij al binnen lagen houden hun ek4-tint; nieuwe/vroegere randpixels krijgen de modeltint (mediaan modelhelderheid).
- Lijnen 1 px DC zoals ek4 (`lijn.py`: lucht rechts/onder of randnormaal naar beneden = zwart; lichtkant = selout 2, 3 vóór licht).

## Vormen (rijen = y, kolommen = x)
- **Voorste dij:** links 22, 22, 21, 21, 22 (rij 49–53), daarna onderboog (54,23) → (55,24–25) → (54,26–27): een bolle onderkant i.p.v. de
  vlakke zwarte lijn van 5–6 px. Kniekuil (55,26–27) leeg zoals in het model.
- **Voorste scheen/voet:** achterrand 28, 28, 28, 28, 29, 30 (rij 55–60), voorrand 30, 30, 30, 31, 31, 31: schuin naar rechtsonder zoals het
  model, eindigt in een ronde voet (60,30–31) i.p.v. het haakse voetje.
- **Achterste dij:** rechterrand 40, 40, 41, 41, 42, 42 (rij 45–50, stappen 2-2-2); onderboog (54,35–36) → (55,37–39) → (56,40–42).
  Binnenlijn dij over staart (52,43) (53,43) (54,44) (55,44) (56,45): stappen 2-2-2, loopt door in de voorrand van de scheen.
- **Achterste scheen/voet:** achterrand 43, 43, 43, 44, 44, 44 (rij 57–62), voorrand 45, 46, 46, 47, 47; tenen (62,44–45) en (62,47) uit het model.
  Voettinten uit het model (rij 59–61 helderheid 44–47 → 3, als één vlak van 4 px).
- **Staart:** geen lange horizontale lijn meer. Bovenrand vanaf de dij: (51,43–44) → (52,45–48) → (51,49–50) → (50,51–52) → (49,53) → spies
  (een holle boog, runs 2-4-2-2-1). Onderrand: (56,46–47) → (55,48–49) → (54,50) → (53,51) → (52,52) → (51,53) → (50,54) (runs 2-2-1-1-1-1-1).
  Was: bovenrand 8 px recht op rij 52, dan een knik omhoog bij x50.

## Bewijs (`check.json`)
61 pixels anders dan ek4_dij, **0 buiten de zone poten + staart** (y49–62, x21–51): kop, scherven, ogen, bol, spiraal, oranje strepen en
spies onveranderd (oranje 0, spies/spiraal 0, palet gelijk, 13 losse stukken). Per deel: voorpoot 27, achterdij/scheen/voet 16, staart 18.
Alpha: +21 / −11.
