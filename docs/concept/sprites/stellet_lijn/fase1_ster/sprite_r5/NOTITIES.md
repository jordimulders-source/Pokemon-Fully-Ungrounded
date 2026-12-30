# Ronde 5 (r4 -> r5)

Jordi over r4: "In de staart zit nog een rechte lijn bovenop wat niet moet. Het hoofd is ook te rechthoekig".

## 1. Staart bovenkant (4 px)
- (36,46) erbij als lijn 2: de cel heeft ±0,4 modeldekking en is het begin van de opgaande bocht.
- Bovenrand nu 36 | 37 37 | 36 36 36 | 35 (1-2-3-1) in plaats van 1-3-2-1 met een rechte donkere band.
- Rij 37 x46–48: de cellen onder het opgaande stuk krijgen de modeltint (Lm 94/83/82, dus 4). Zo buigt onder de lijn een lichtere strook mee.

## 2. Kop ronder (19 px)
- Alleen cellen met lage modeldekking gaan eraf, en de buurcel wordt de nieuwe lijn. Snuit en oog blijven op hun plek.
  - Boven: rij 14 heeft 0,2 dekking, dus de bovenkant gaat van 5 naar 3 (x22–24). Daarna loopt de rand met 2-2-1 naar voren en 2-2-1 naar achteren. Eraf: (14,21), (14,25), (15,19) en (15,27). Nieuwe lijn 2: (15,21), (15,25), (16,19) en (16,27).
  - Achter: (20,31) heeft 0,55 dekking en gaat eraf; (20,30) wordt lijn 1. De rand is nu 3 + 3 in plaats van 5 recht.
  - Nek: de ellipsfit op het model (midden 23,63/22,43, halve assen 8,47×7,95) geeft de achterkant 31-30-30-29-28 naar de nek. Hierbij worden (25,31), (26,31), (27,30) en (28,29) bol in de tint van de bolbuur, en (25,30), (26,30) en (27,29) neklijn 2.
  - Onder: (28,16) heeft 0,65 dekking en gaat eraf; (27,16) wordt lijn 1. De kaak loopt nu 3-4 in plaats van 2-5.
- Coördinaten zijn natief; sprite = natief + (-1, +7).

## Diff (diff_r5.py)
- 1 staart: 4 px, silhouet +1.
- 2 kop: 19 px, silhouet -6.
- Buiten de zones: 0.

## Rechte stukken ≥ 4 (runs.py)
| | r4 | r5 |
|---|---|---|
| kop boven | 5 | weg (top 3) |
| kop achter | 4 | weg (3) |
| kop kaak | 5 | 4 |
| kop snuitvoorkant | 4 | 4 (ongewijzigd, snuit blijft) |
| staart punt (verticaal) | 5 | 5 (ongewijzigd, punt valt buiten de opdracht) |

## Zwakke punten
- Het model zelf is hoekig: vlakke top op y 14,5 over x21–26,5 en een rechte achterkant op x31,6. De afgeronde hoeken wijken dus licht naar binnen af van het model; het gaat alleen om cellen met dekking ≤ 0,65.
- De verticale staartpunt van 5 is niet aangeraakt.
