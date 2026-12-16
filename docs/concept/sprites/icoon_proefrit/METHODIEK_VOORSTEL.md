# Methodiek party-iconen (voorstel 28 nov, gebouwd op de Zapacha-studie)

> **VERVALLEN als werkwijze (16 dec).** Alleen naslag. De enige methodiek voor iconen is `docs/lessen/ICOON_WERKWIJZE.md`; spreekt dit bestand die tegen, dan geldt ICOON_WERKWIJZE.

> **Vervallen (28 nov):** vervangen door `docs/lessen/ICOON_WERKWIJZE.md` (route G). Alleen naslag; niet uitvoeren.
Jordi: "ik wil een werkende METHODIEK" · "zodat er daarna zoveel mogelijk automatisch kan gaan" · "en daarom hebben we de hele zapacha studie gedaan" · "die moet niet genegeerd worden".

Bronnen (niet opnieuw uitvinden): `rug_icoon_studie/verhoudingen/STUDIE_VERHOUDINGEN.md` (meetregels uit 31 soorten), `rug_icoon_studie/EISEN_ICOON.md` (lessen viscacha, §1b/1d/1e), `viscacha/icoon/onderdelen/` (onderdelen-methode), `docs/lessen/ICOON_WERKWIJZE.md` (regels van 28 nov).

Wat er misging op 28 nov: de batches gebruikten één schrapfactor voor de hele figuur. Dat slaat stap 2–4 hieronder over, dus geen chibi-verhoudingen, geen minimummaten, geen schaduw per deel en rechte lijnen. Krassault/Hanan Pacha waren frontsprite-methodes, geen icoonbewijs.

## Per soort

| Stap | Wat | Bron | Wie |
|---|---|---|---|
| 0 | Route: bestaand icoon met dezelfde vorm (route 1, omkleuren met toonladder) of route 2 hieronder; recht kijkende front: eerst Gemini-driekwartmodel (route 3, zoals Cuyby) en dan route 2 op dat model | ICOON_WERKWIJZE Stap 0 | Claude, Jordi bevestigt route 1 |
| 1 | 2–4 onmisbare kenmerken (vorm + maat) en de oogopbouw opschrijven | EISEN §13a, ICOON_WERKWIJZE stap 1 | Claude |
| 2 | Front opdelen in onderdelen (kop met oren/gezicht, romp, poten, staart, kenmerken) en meten: fronthoogte, kopkader, oogmidden en -maat, oor-, poot-, staartlengte, halsgewricht | delen.py, punten.py-afspraken | Claude (het enige handwerk: meten, niet tekenen) |
| 3 | Doelmaten uitrekenen: figuurhoogte 0,45 × front (tabel 25→15 … 61→24), breedte 0,50 ×; kop ×1,25 (kop = helft van de icoonhoogte); lijf ×1,0; snuit ×1,27; oog op dezelfde relatieve plek, maat 1,0 + 0,26 × front; oor 2,0 + 0,29 ×; voorpoot 1,2 + 0,28 × (min. 2); achterpoot ±0,7 × (min. 2); staart 3,0 + 0,32 × | STUDIE_VERHOUDINGEN §3 | script |
| 4 | Onderlaag: elk onderdeel met zijn eigen factor verkleind rond het halsgewricht; aanhechtingen vast (oren op de kop, poten aan het lijf); kleur per onderdeel = kleurvertaling | onderdelen/bouw.py (viscacha a2) | script |
| 5 | Kleurvertaling: zoals Game Freak vergelijkbare frontkleuren in iconen zet (bv. crème → lichtgeel + kaki, Sandygast/Whimsicott/Spinda); paletregel streng | EISEN §13i, Jordi 28 nov | script + tabel |
| 6 | Schaduw per onderdeel: aandeel licht/midden/donker uit de front als doel, licht linksboven, verre delen donkerder | EISEN §13 (viscacha: romp 74/15, dij 46/53 …), `schaduw.py` | script |
| 7 | Oog 1-op-1 (opbouw van de front, kleiner, pupil/glans blijft); dunne 1 px-delen als stompje in eigen kleur buiten het silhouet; gekleurde vlekken 2–6 px zonder binnenlijn | EISEN §13c–13j, Jordi "het oog moet altijd een uitzondering zijn" | script + check |
| 8 | Poetsen per zone, alleen pixelfixes die de vorm van de front volgen: rond waar rond, punten puntig (45°), geen rechte stukken ≥ 4 px, geen losse pixels/blur, inhammen uit het model blijven | EISEN §1b/1d/§2, ICOON_WERKWIJZE (pixel fixen ≠ tekenen) | maker, gelogd |
| 9 | Controle: `icoon_check.py` + `vorm_meet.py` + 8× naast front en naast in-game buren in dezelfde pose; eis 0 eerst (lijkt het op de front?) | EISEN §1–2 | script + Claude + verse keurder |
| 10 | Frame 2: alles 1 px omlaag, één pootrij minder, één klein gebaar (oor/pluim 1 px), geen pixel kwijt | ICOON_WERKWIJZE stap 7 | script |
| 11 | Jordi keurt per vel; reparaties alleen benoemd/krabbel, pixel voor pixel | ICOON_WERKWIJZE stap 6 | Jordi → maker |

## Automatisch
Stap 3, 4, 5, 6, 7 (oog plaatsen), 9 (checks) en 10 worden één script dat een metingsbestand per soort leest (stap 2). Per soort blijft over: meten (stap 2), poetsen (stap 8) en keuren.

## Eerst bewijzen
De viscacha opnieuw door het script halen: het moet zonder handwerk dicht bij `viscacha/icoon/af/icon.png` uitkomen (a2-onderlaag + gemeten doelmaten). Pas dan Cholucha, Coathief en Dikdik, en daarna batches.
