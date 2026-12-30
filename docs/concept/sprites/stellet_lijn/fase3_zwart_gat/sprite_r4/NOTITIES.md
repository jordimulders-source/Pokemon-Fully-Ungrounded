# Zwart gat fase 3: sprite r4 (alleen de bolbinnenkant)

Vanaf `../sprite_r3/sprite_r3.png`. Twee varianten, allebei uit de meting (niets getekend):
- `sprite_r4a.png`: r3 + 8 zwarte openingen uit het model.
- `sprite_r4b.png`: bijna-puntmeting (dunnere armen, meer zwart) + openingen; armen weer verbonden met r3-pixels; oranje = r3.
Vel `vel.png`: r4a | r4b | r3 | model op 8×; bol 12× (r4a | r4b | r3 | model op dezelfde maat); 1×/2× op licht en donker.
Opnieuw bouwen: `python3 maak.py`; bewijs: `python3 diffcheck.py` (`diffcheck.txt`).

## Oorzaak van de ring
r3 mat per spritepixel een venster van 2,40 × 2,48 natieve px. In het model zijn de zwarte openingen tussen de spiraalarmen
1–3 natieve px (0,4–1,2 spritepixel), dus die vielen weg en de twee windingen smolten tot één ring.

## Methode
- `open.py` (r4a, en stap 2 van r4b): per pixel het RADIALE modelprofiel (lijn door het pixelmidden vanuit het kernmidden,
  natief j100,5 / i87). Ligt het midden van een zwarte run tussen twee blauw-witte runs (≤ 4 natieve px breed) binnen deze pixel,
  dan wordt de pixel zwart. Alleen pixels waar het model zwart toont worden zwart.
- `r4.py 0.4 0 0 …` (r4b stap 1): meetvenster 0,4 × de pixelmaat (bijna puntmeting), zelfde drempels/toongrenzen als r3; brug
  alleen als ALLE natieve cellen (≥ 0,85) op de lijn tussen de twee buren blauw-wit zijn (geen brug over een opening).
- `verbind.py` (r4b stap 3): waar de puntmeting een arm brak, één r3-blauw-witpixel terug die geen opening is: (34,30), (40,25).
- r4b: oranje komt volledig uit r3 (de puntmeting brak twee oranje strepen; oranje was niet het probleem).
- Zone = bolbinnenkant: y31–44, x19–39, r3-pixel zwart/oranje/blauw-wit en niet grenzend aan transparant, lijf, nek, dijen of scherven.

## Pixels per zone (`diffcheck.txt`)
| | r4a | r4b |
|---|---|---|
| blauw-wit → zwart (openingen) | 8 | 12 |
| blauw-wit tintwissel (meting) | 0 | 9 |
| oranje | 0 | 0 |
| buiten de bolbinnenkant | **0** | **0** |
Silhouet gelijk, 13 losse stukken (zoals r3), 11 kleuren + transparant, spiraal = één doorlopend stuk blauw-wit (geen losse streepjes).

Openingen r4a: (34,24) (36,24) linksboven tussen buitenarm en binnenkrul; (34,29) wig bovenin tussen bovenboog en binnenboog
(naast de al zwarte (33,30–31)); (38–41,32) rechts tussen binnen- en buitenstreng; (41,25) linksonder.

## Wat de meting zegt (en niet kan)
- Het model heeft op deze maat twee windingen (buitenarm: linksboven binnen → links → onder → rechts → boven, krult linksboven
  naar binnen; binnenwinding om de kern). Ze raken elkaar links (y37–39, x23–25: natief 6 cellen aaneen blauw-wit, met alleen
  een donkerblauwe 136-lijn i76, geen zwart) en linksboven (de krul). Daar blijft de sprite dicht: het model is daar niet zwart.
- Een arm die tot in het MIDDEN van de kern loopt staat niet in het model: de binnenste arm is de krul van de bovenboog naar de
  binnenwinding (x25–27, y33–35), die blijft staan. De kern is 0 % blauw-wit.
- Eigen oordeel: beide lezen duidelijker als spiraal dan r3 (openingen links, boven en rechts), r4b het meest; maar ze lezen
  nog steeds deels als lus, omdat de armen van het model 1–1,5 px breed zijn met openingen < 1 px. Het dikke/dunne verloop
  (komma-vorm) van de modelarmen gaat op 64 px grotendeels verloren. Niet "opgelost" door te tekenen.
