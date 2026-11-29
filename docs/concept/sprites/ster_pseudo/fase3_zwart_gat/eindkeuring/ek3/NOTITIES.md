# ek3 (Jordi over ek1/ek2a/ek2b: "ze zijn allemaal nog niet goed, ook omdat de mond te hoekig is. Kijk naar het model, hetzelfde geldt voor de platen, daarvan zijn er ook een stel niet smooth diagonaal. De vormen in het model zijn leidend, dat het niet pixel voor pixel overgenomen kan worden is niet erg")

Basis `../ek2b.png`. Resultaat `ek3.png` (64×64, index 0 transparant, 11 kleuren, palet = ek2b), `ek3_8x.png`, `vel.png`
(kop 12× ek3 | ek2b | model; elke scherf 8× ek3 | ek2b | model; hele sprite 8× ek3 | model; 1×/2× licht en donker).

Opnieuw bouwen: `python3 kite.py; python3 kite_maak.py; python3 ek3.py; python3 afwerk.py; python3 check.py; python3 vel.py`
(`scherf_keuze.json` = vaste invoer: de zwaartepunt-verschuiving per scherf uit de eerste plaatsingsronde).
Hulp: `kopcov.py` (kopdekking van het model op spritemaat), `toon.py` (elke scherf als tekstraster met randprofielen), `kaart.py` (stukkenkaart).

## Kop en "mond" (snuit/kaak)
- Omtrek gemeten op het model (omtrek eerst glad gemaakt, σ 3 modelpx, zodat de Gemini-trapjes niet meetellen), via de ek2b-kopfit
  (s 10,3, k 1,1, dy +0,2, dx −0,2; ogen blijven op hun pixels). Daarna als schone boog per rij vastgelegd (`KOP_RIJEN` in `ek3.py`):
  | rij | 15 | 16 | 17 | 18 | 19 | 20 | 21–23 | 24–26 | 27 | 28 | 29 |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | x | 17–21 | 15–23 | 14–25 | 13–26 | 12–27 | 12–28 | 11–(nek) | 11–(nek) | 12–20 | 12–18 | 14–16 |
- Koepel: bovenkant 5 breed op rij 15 (ek2b: 8 breed plat op rij 16 met een hoek). Linkerboog stappen 2-1-1-1, dan verticaal 2, 6;
  achterhoofd stappen 2-2-1-1-1-1 naar de nek (geen rechte stukken, geen hoekjes).
- Snuit/kaak: model loopt onder de snuit rond door tot rij 29; ek2b stopte plat op rij 28 (6 px zwart recht) met een schuine knik.
  Nu: voorkant x11 tot rij 26, dan 12, 12, 14–16: een ronde kin (zwarte boog linksonder), kaaklijn terug naar de keel in stappen 2-2
  (rij 28 → 27 → 26: x18 → 20 → 22). Geen mondlijn (ontwerp heeft er geen).
- Pixels: 29 anders in de kopzone (15 erbij, 0 weg, 14 tint). Ogen exact gelijk (geen pupil), oranje en nek/banden 0 gewijzigd.
- Tinten: mediaan modelhelderheid per pixel (zoals ek2); lijnen DC 1 px (zwart rechts/onder/linksonder, selout 2/3 aan de lichtkant).

## Scherven ("platen", 12 stuks)
- Per scherf op het model gemeten (`kite.py`): lengteas (PCA), beide punten, breedste punt boven en onder (op één plek langs de as).
  Vorm = vlieger/ruit met die 4 hoekpunten, punten op een pixelmidden (scherpe enkele punt), randen recht → elke rand is een digitale
  rechte lijn met gelijkmatige stappen (bv. 2-3-2-3 of 1-2-1-1-2-1, steeds hetzelfde patroon), geen zigzag.
- Maat = modelmaat op 64 (12,4 modelpx per spritepixel, = lijf), om het ek2b-zwaartepunt. Waar een scherf dan een ander stuk raakt:
  kleinste verschuiving of iets kleiner (`kite_params.json`): 1 dy −1; 2 ×0,9 dy −1; 5 dx +1; 7 ×0,9 dx +1; 8 ×0,85 dy −1 (punt links
  op x0, (19,1) weg zodat de punt 1 px blijft); 9 dx −1; 10 dx +1; 12 dx −1; 13 dy +1; 3, 4, 11 op modelmaat zonder verschuiving.
- Scherf 4 (boven de kop, model 2,2 px dik) is te dun voor een vlieger: vaste naald, 2 px breed, stappen 3-3, punt boven en onder.
- Tint per pixel uit het model op dezelfde afbeelding (licht facet/hooglicht waar het model licht is), dan DC-lijn 1 px.
- 13 losse stukken (8-buren), overal ≥ 1 px tussenruimte.
| scherf | 1 | 2 | 3 | 4 | 5 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| px ek3 | 39 | 37 | 96 | 14 | 32 | 57 | 27 | 27 | 49 | 27 | 14 | 13 |
| px ek2b | 29 | 40 | 87 | 14 | 27 | 70 | 34 | 20 | 44 | 23 | 13 | 8 |
- Totaal scherven: 361 px anders (409 → 432 px).

## Rest (bol, dijen, staart): gecontroleerd, niets veranderd (0 px)
- Bol-omtrek: links verticaal en dan 2-1-1-1, rechts geleidelijk: geen trapjes.
- Staart: bovenrand 8-2-2-2 omhoog naar de spies, onderrand 1-2-1-1-1: vloeiend genoeg, geen zigzag.
- Ter info (niet aangeraakt, geen trapjes maar wel recht waar het model rond is): de voorste dij (rij 48–54, x21–29) is vrij blokvormig
  met een vlakke onderrand van 7 px; in het model is het een ronde dij. Zegt Jordi dat dit ook moet, dan als volgende stap.

## Bewijs (`check.json`)
anders dan ek2b: 390 px = kopzone 29 + scherven 361; **elders 0**. Ogen, oranje, spiraal/kern, bol: gelijk. 13 stukken, 11 kleuren, palet gelijk.
