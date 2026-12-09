# Sprite r1, fase 1 ster-lijn (babywyvern met sterlijf)

Onderlaag: `natief.png` (66×66, model op zijn eigen raster, pitch 15,355). Niet geschaald: de sprite is natief 1-op-1, alleen technisch opgeschoond. Script: `maak.py` (alles), `meet.py` (diff, rechte stukken, om-en-om), `vel.py` (vergelijkingsvel).

## Werkwijze (maak.py)
1. Masker: achtergrond = vanaf de rand bereikbaar en min(RGB) ≥ 248 (de witte glans in de bol blijft binnen, want die is ingesloten).
2. Zones uit positie + modelkleur: blauw (kop, poten, staart, voorpootjes, ovaal), bol (binnen de cirkel om (31,25; 35), r 11,6), vleugel (rechtsboven buiten de bol), oog (vak x 21–26, y 20–24), modellijnen (L < 45).
3. Tinten per pixel uit de modelhelderheid (drempels per zone), alleen de tinten zelf zijn gekozen. Vlies: helderheid eerst 5×5-mediaan (Jordi: binnenkant mag afwijken), zodat de twinkelpuntjes wegvallen en er 2–3 vlakken blijven.
4. Vlakjes < 3 px naar de meest voorkomende buur in dezelfde zone (glans 6 en 12 blijven), twee keer (voor en na de lijnen).
5. Buitenlijn = elke maskerpixel met een transparante 4-buur. Blauw: donkerblauw (2) aan de lichtkant, zwart (1) aan de schaduwkant (richting uit de transparante buren, gemiddeld langs de rand → geen om-en-om). Bol: richting uit het bolmidden (een boog per kant): lichtteal (8) linksboven, donkerteal (7) rechtsonder. Vlies: blauw B2 (5) aan de lichtkant, B4 (3) aan de schaduwkant (blauwe rand om het vlies).
6. Plaatsing: horizontaal gecentreerd (x 12–51), onderkant op rij 56 (y 22–56).

## Palet (15 + transparant), `normal.pal`
| i | hex | rol |
|---|---|---|
| 0 | #FF00FF | transparant |
| 1 | #10122C | buitenlijn schaduwkant |
| 2 | #1C2C6C | selout blauw / binnenlijn |
| 3 | #2848A0 | blauw schaduw (+ vliesrand schaduwkant) |
| 4 | #3464C8 | blauw midden |
| 5 | #5488E2 | blauw licht (+ vliesrand lichtkant) |
| 6 | #96BAF0 | glans blauw |
| 7 | #285474 | bollijn schaduwkant / bol tegen poten |
| 8 | #5C96BA | bol-selout lichtkant |
| 9 | #92CCEC | ijsblauw (bolrand) |
| 10 | #C0E6F8 | bleek ijsblauw (bol, oogrand) |
| 11 | #E4F5FC | bijna wit (bol, oog) |
| 12 | #FCFEFF | wit gloed / glans |
| 13 | #B4CEF4 | vlies midden |
| 14 | #DAE8FC | vlies licht |

## Silhouetdiff t.o.v. natief.png (dekking), 6 px totaal
- Kop: 2 px weg, (y15,x19) en (y15,x27): bovenrand was 9 px recht → 7 px, zodat de kop rond blijft (Jordi: "ronde vormen rond blijven"). Dit is een bewuste afwijking, geen AA.
- Staart: 2 px weg, (35,50) en (36,47): lichte AA-pixels aan de staartpunt zonder bol-buur.
- Poten: 2 px weg, (47,27) en (49,38): lichte AA-pixels naast de poten.
- Bol, vleugel, oog: 0.
(coördinaten in natief.png; sprite = natief − 1 in x, + 7 in y)

## Rechte stukken in de omtrek (≥ 4 px, spritecoördinaten)
- Kop: bovenrand 7 px horizontaal (daarna 2-1-1-trap), onderkaak 5 px (uit het model), snuitpunt 4 px verticaal.
- Bol: bovenkant 4 px horizontaal, rechterzijde 6 px verticaal (x 41, y 38–43); linkerzijde ligt grotendeels achter het voorpootje; onderkant max 4. Verloop links 4-5-3-1-1-1.
- Achterkop (x 30, y 27–30): 4 px verticaal.
- Staart: bovenrand 5 px, punt 5 px verticaal (vinvorm, geen bolling). Achterpoot 4 px verticaal, voorpootje onderkant 4 px.
- Om-en-om zwart/donker op één rand: 0 pixels (meet.py).

## Zwakke punten (eigen oordeel)
- Bol: de ijsblauwe rand loopt rechts als een verticale band naast het ovaal (zoals in het model, per pixel uit de helderheid); kan als banding lezen.
- De vleugelstijl (dunne diagonaal tussen bol en vleugel) is 1 px lijn-vul-lijn, wat druk is.
- Kop-bovenrand 7 px is nog vrij plat (model is daar zo); snuitpunt 4 px verticaal.
- Klein dier (40×35 op 64), zoals natief; bewust niet vergroot.
- Vlies is lavendelachtig blauw-wit; of het "duidelijk zichtbaar" genoeg is tegen de bol moet een keurder zeggen.
