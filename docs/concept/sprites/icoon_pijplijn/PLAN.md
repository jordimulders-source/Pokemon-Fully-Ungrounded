# Plan van aanpak iconen (28 nov)

Doel: alle 119 open iconen op Shuppetto-niveau, met zo weinig mogelijk werk voor Jordi en Claude. Werkwijze: `docs/lessen/ICOON_WERKWIJZE.md`. Tests en routes: `ROUTES_TESTEN.md`.

## Fase 1: test O (één nieuw gesprek)
Plak:
> Iconen, fase 1 (test O) uit `docs/concept/sprites/icoon_pijplijn/PLAN.md`. Doe eerst `git fetch` en merge de nieuwste `claude/*`-branch met iconenwerk. Lees `docs/lessen/ICOON_WERKWIJZE.md` (§0 eerst) en `ROUTES_TESTEN.md`. Voer de stappen van fase 1 uit; niets tekenen, geen pose draaien.

Stappen in dat gesprek:
| # | Wie | Wat |
|---|---|---|
| 1 | Claude | `kleur.py` bouwen (kleurvertaling per kleurfamilie, palet op hoofdkleur, tinten op volgorde) en testen op het zijframe van de Zapacha-overworld |
| 2 | **Jordi** | Kleurvel keuren: blijft het geel geel en is het niet muffled? |
| 3 | Claude | Twee Gemini-prompts klaarzetten (driekwart naar links in overworldstijl, iets van boven mag), elk met `front_8x.png` als bijlage: Zapacha (ijking) en Coathief (slank, nog geen overworld) |
| 4 | **Jordi** | Beide prompts draaien, elk in een nieuw Gemini-gesprek; de plaatjes in de chat zetten |
| 5 | Claude | Iconen maken (kleur.py, plaatsen, frame 2), zelf keuren naast front en goedgekeurd icoon |
| 6 | **Jordi** | Eén vel keuren: Zapacha naast het goedgekeurde icoon, Coathief naast zijn front. Oordeel: route O ja/nee, en voor welke vormen |
| 7 | Claude | Uitkomst + Jordi's woorden in `ROUTES_TESTEN.md`, §0/§2 van de werkwijze, `wachtrij.py` (route per soort), changelog, push |

Jordi in fase 1: 2 keuringen, 2 Gemini-rondes.

## Fase 2: alleen als O niet (voor alle vormen) werkt
- O werkt niet voor slanke vormen → test B (`ROUTES_TESTEN.md`), eigen gesprek; Jordi: 1 keuring, geen Gemini.
- O werkt niet voor massieve vormen → test A, eigen gesprek; Jordi: 1 keuring, geen Gemini (modellen Cholucha/Hexpress bestaan).
- `kleur.py` uit fase 1 wordt in A en B hergebruikt.

## Fase 3: uitvoeren (22 gesprekken, max 6 soorten per gesprek)
Plak `SESSIE.md` met het gespreksnummer uit `WACHTRIJ.md`. Per gesprek:
| # | Wie | Wat |
|---|---|---|
| 1 | Claude | Prompts + bijlagen voor alle soorten van het gesprek in één keer |
| 2 | **Jordi** | De prompts draaien (1 Gemini-gesprek per soort, max 6), plaatjes in de chat |
| 3 | Claude | Iconen maken en zelf keuren; slecht model → één nieuwe prompt met één benoemde wijziging |
| 4 | **Jordi** | Eén vel met alle iconen van het gesprek: akkoord of punten per soort (kleine aanpassingen, of een letter kiezen uit varianten) |
| 5 | Claude | Af, wachtrij bijwerken, push |

Jordi per uitvoergesprek: ±6 Gemini-rondes (route 1-soorten geen) en 1–2 keuringen. Gesprekken kunnen naast elkaar lopen (max 3 tegelijk; ze raken andere soorten), changelog na `main` nummeren.

## Wat Jordi niet hoeft te doen
Geen rondes per pixel, geen tussenversies keuren, geen methode bedenken. Een nieuw idee van Claude gaat altijd eerst door de ijking (werkwijze §3) in een eigen gesprek.
