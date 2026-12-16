# Rapport test 2++ voor het methodiekgesprek (29 nov)

> **VERVALLEN als werkwijze (16 dec).** Alleen naslag. De enige methodiek voor iconen is `docs/lessen/ICOON_WERKWIJZE.md`; spreekt dit bestand die tegen, dan geldt ICOON_WERKWIJZE.

Branch: `claude/admiring-mendel-5e1ah4` (gemerged met `claude/jolly-pascal-qcslsh`). Details en cijfers: `ROUTES_TESTEN.md` → "Test 2++"; regel `ICOON_WERKWIJZE.md` §0 nr. 27.

## Uitkomst
Route 2++ is afgewezen. Jordi: "ja ook voor het oog zijn dit echt geen mooie sprites en ze halen de 6-7/10 ranking niet".
Daarmee is front per onderdeel verkleinen (2+ en 2++) voor slanke vormen van tafel, en **slank heeft nog geen route**. Ook route G (Gemini maakt er een balletje van) en route O (andere interpretatie, brilbeerkop) vallen af. Alleen massief heeft een bewezen route: G+ (Cholucha, Hexpress).

## Wat getest is
- **Opdracht:** `delen_naar_icoon.py` verbeteren op de drie punten waarop test B faalde, als vaste regels voor alle soorten:
  - C1: dunne delen in de front dikker maken vóór het verkleinen;
  - C4: hapers en inkepingen van 1 px rechtzetten tot trapjes;
  - C6: één vaste set factoren per bouw.
- **Soorten:** Zapacha (ijking), Coathief, Princadee en Kadabra (regional).
- **Uitvoer:** in `*/icoon/b2/`, vel `icoon_pijplijn/test_2pp_vel.png`.
- **Rondes:** 5. Ronde 4 was een sweep van de gladregels en de dikmarge, ronde 5 een kleurreparatie na de keurder.

| | C1 dun (≤ 0,05) | C4 recht (≤ 0,27) | C4 trapjes (≥ 46) |
|---|---|---|---|
| Zapacha | 0,08 | 0,21 | 40 |
| Coathief | 0,03 | 0,21 | 42 |
| Princadee | 0,04 | 0,12 | 45 |
| Kadabra (r.) | 0,06 | 0,04 | 42 |

- **Keurder-agent:** alle vier NEE. Gekarteld en gefragmenteerd, de onderdelen sluiten niet op elkaar aan. Princadee's vleugel leest als een stok, Kadabra is een rommelige vlek en de kaart is weg. Zapacha is duidelijk minder dan het goedgekeurde icoon.

## Lessen (voor elke volgende route)
1. **Meetpunten halen is niet genoeg** (§0 nr. 27). Rechte stukken en dunne delen gingen vooruit tegenover test B, maar voor het oog niet. Een nieuwe route eerst op het oog toetsen (6–7/10, Shuppetto-niveau), daarna pas op C1–C8.
2. **Per onderdeel verkleinen breekt het silhouet.** Elk deel rondt anders af. Trapjes bleef bij elke instelling onder 46, dus het ligt aan de aanpak, niet aan een parameter. Bij complexe poses (gespreide vleugel, armen wijd) vallen kenmerkende delen weg.
3. **Kleur:** `kleur.py` stuurt donkere of grijze hoofdkleuren naar de verkeerde familie: Coathief werd zandkleur, Kadabra paars, Princadee's rug grijs. Per soort is een `familie`/`vast`-override nodig; de reden staat in de config (`pal_reden`). Er is geen chocoladebruin in de icoonpaletten, dus het donkerste bruin is 6.
4. **Herbruikbaar uit het script** (`delen_naar_icoon.py`, naslag):
   - reductie met overbemonstering;
   - C1-verdikking langs de middellijn;
   - gladregels met een log, elke pixel hooguit één keer;
   - de C1-meting.

   Het script heeft scipy en scikit-image nodig: `pip install scipy scikit-image`.
5. **"Frame 2 10–50 % anders"** in `icoon_check.py` is ook NEE bij het goedgekeurde Cholucha-icoon. Dat is geen echte C8-fout; de check aanpassen of negeren.

## Open vragen
1. **Welke richting voor slank, zonder krabbels (§0 nr. 24)?** Voorstel Claude: route G+ testen op 2–3 slanke soorten, met de huidige afwerking (palet op hoofdkleur, rand 15, oogvak). Het balletje bij Zapacha kwam uit de oude route G, en G+ is nooit op een slanke soort geprobeerd. Lukt dat niet, dan route B (een bestaand icoon met dezelfde bouw als mal) als reserve.
2. **Vallen snorharen en draden onder C1?** Nu tellen ze mee als "dun", ook in het goedgekeurde Zapacha-icoon (0,05). Voorstel: draden uitzonderen, zoals Gen 7–9 dat ook doet.
3. **Moet de lat "voor het oog 6–7/10" als eigen punt C0 in de consistentielijst §1?** Dan toetst de keurder het als eerste.
