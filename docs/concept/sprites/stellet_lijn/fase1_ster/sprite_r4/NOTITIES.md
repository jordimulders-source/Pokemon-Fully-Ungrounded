# Sprite r4, fase 1 ster-lijn

Basis: `../sprite_r3/sprite_r3.png`; zelfde palet en plaatsing (sprite = natief + (−1, +7)).
Jordi over r3: "ja er zijn nog iets teveel rechte lijnen en de bol is niet netjes helemaal recht, wijkt soms een beetje af. Plus de onderkant van de vleugel klopt qua kleur niet helemaal met de bol. Het model gaat daar iets geleidelijker qua kleur over, staart heeft een iets te rechte lijn, plus het hoofd is net iets teveel ingedeukt, maar dit zijn allemaal hele kleine wijzigingen nog maar. Let ook op de nek, die gaat nog niet helemaal netjes over".
Scripts: `fit_bol.py` (cirkelfit → `cirkel.json`), `maak_r4.py` (alle punten, logt elke pixel per zone in `_log.json`), `diff_r4.py` (bewijs), `runs.py` (rechte stukken), `vel_r4.py` (vel model | r3 | r4). Dekking per cel: `../sprite_r2/cellen.npz`.

## Per punt
1. **Bolomtrek:** de cirkel is gefit op de vrije modelomtrek op 1024 px (260 randpunten, mediane rest 0,09 cel): midden (31,78; 35,34), R 11,45. Gerasterd met midden (31,5; 35,5), R 11,3 (verschuiving 0,28/0,16 cel). Dat geeft een symmetrische cirkel van 23×23, kolom 20–42 en rij 24–46 (model 20,33–43,23 / 23,89–46,79). Per kwart is het patroon 5-3-1-1-1-1 / 1-1-1-1-3-5. Alleen de vrije bogen veranderen (links, linksonder, rechts); waar de bol tegen kop, arm, poten, staart of vleugel ligt, blijft alles staan. De bol volgde de cirkel al bijna overal. Verschil: (40,21) komt terug, zodat linksonder nu 5-3-1-1-1-1 loopt zoals de cirkel; rechts loopt het 5-3-1-1. (29,21) blijft staan, want die cel ligt tegen de kop (de cirkel zegt x 22; anders wordt de kaaklijn weer 6 recht). Het randverloop rechts is nu gebaseerd op de euclidische afstand tot de ronde bollijn (rand 10, dan 9, dan 10; modelwaarden 206/176/177/206), dus de tinten volgen de bocht.
2. **Rechte stukken** (`runs.py`, ≥ 4 px). In r3: 9, in r4: 7.
   - Weg: kop-bovenrand 7 → 5 (koepel), staart-bovenrand 5 → 0 (volgt nu de kromming), bol rechts 4 → 3.
   - Blijft: kaak rij 28 (5), achterkop x 31 rij 20–23 (4), snuitpunt x 13 (4), staartpunt x 49 (5), bol boven rij 24 (4), achterpoot x 41 (4). Bij deze is het model zelf recht of verticaal: achterkop 30,8–31,3, snuitpunt 13,0–13,3, staartpunt 50,3 over rij 35,6–38,6. De kaak loopt in het model schuin van rij 27,5 naar 29,3; de cellen eronder hebben maar 0,38 dekking, en als ik die toevoeg wordt de onderkant van de kop 8 recht.
3. **Vleugel → bol:** het model loopt van bol naar vlies 170 → 196 → 210 → 230 → 242. Vliescellen die de bol raken en bolcellen (9) die het vlies raken worden 10 (bleek ijsblauw, tussen vlies 14 en ijsblauw 9 in), dus 14 → 10 → 9 zonder harde band. Verder had (30,42) sinds r3 een lichte vliestint op de buitenrand (open rand); die is nu vliesrand 3.
4. **Staart:** (36,43) dekking 0,55, (36,47) 0,73 (in r1 als anti-aliasing weggehaald) en (43,43) 0,50 erbij. De bovenrand zakt nu bij x 44–46 en loopt op naar de punt, zoals in het model. De onderrand loopt 2-3-3. Daarna is de lijn opnieuw gezet: lichtkant 2, schaduwkant 1.
5. **Kop-deuk:** dekking uit het model.
   - Rij 14 x 21–25 (0,42–0,48): de modelbovenrand ligt op 14,55.
   - (15,19) 0,79 en (15,27) 0,62: in r1 weggehaald, wat de kop afplatte.
   - Achterhoofd (18,30) 0,62: r3 sprong daar 1 px in.
   - Voorhoofd boven de snuit (20,15) 0,40.
   De kop is nu een koepel: bovenkant 5, dan 2-1-1; rechterkant 1-1-1-2-4; links 2-2-1. De oude bovenlijn is vlak geworden met de tint van eronder.
6. **Nek:** de kop loopt rechtsonder nu schuin in de bol, zoals in het model (onderrand rij 26 x 31 → 27,5 x 29–30 → 28,5 x 26–28 → 29,5 x 22–25). (27,30) en (29,26) (mengcellen) zijn kop geworden. Elke kopcel tegen de bol krijgt binnenlijn 2: één doorlopende lijn 5-3-1-1 van de kaak tot de rechter koplijn. (28,22) en (28,23) waren een tweede lijn erboven (2 px dik) en zijn nu vlak. (28,21) is binnenlijn.
7. **Nopje dij:** (39,37) is bol (9) geworden; de bovenlijn van de dij ligt nu in rij 40 (x 35–38).

## Diff r3 → r4 (diff_r4.py)
| zone | px anders | silhouet |
|---|---|---|
| 1 bolomtrek (+ randverloop) | 10 | +1 (40,21) |
| 3 vleugel→bol | 10 | 0 |
| 4 staart | 6 | +3 (36,43), (36,47), (43,43) |
| 5 kop | 19 | +9 (rij 14 x 21–25, (15,19), (15,27), (18,30), (20,15)) |
| 6 nek | 11 | 0 |
| dij-nopje | 2 | 0 |
| buiten de zones | **0** | 0 |

## Zwak
- De rechterkant van de bol is nu rond (5-3-1-1). De ijsblauwe strook loopt over 5 rijen nog verticaal mee, omdat de omtrek daar zelf 5 recht is.
- Kaak rij 28 (5 recht) en staartpunt (5 verticaal) staan zo in het model.
- De kop is een halve cel hoger geworden (rij 14), op modeldekking 0,42–0,48, dus net onder de helft. Dat is een keuze voor rondheid.
