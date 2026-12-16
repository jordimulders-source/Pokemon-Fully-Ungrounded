# Plan van aanpak iconen (28 nov)

> **VERVALLEN als werkwijze (16 dec).** Alleen naslag. De enige methodiek voor iconen is `docs/lessen/ICOON_WERKWIJZE.md`; spreekt dit bestand die tegen, dan geldt ICOON_WERKWIJZE.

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

## Fase 2: test A en test B (twee aparte gesprekken, mogen tegelijk)
Fase 1 (28 nov, `claude/nifty-pasteur-tlozyd`): `kleur.py` goedgekeurd; route O vervalt voor slanke vormen (§0 nr. 20). Besluit (Claude, voorstel aan Jordi): route O helemaal laten vallen; massief → test A, slank → test B. A is goedkoper dan O op massief testen: de modellen van Cholucha en Hexpress bestaan al.
- **Test A** (massief: Cholucha, Hexpress): opdracht in `ROUTES_TESTEN.md`. Jordi: 1 keuring, geen Gemini.
- **Test B** (slank: Zapacha als ijking, Coathief): opdracht in `ROUTES_TESTEN.md`. Jordi: 1 keuring, geen Gemini.
- Beide gebruiken `kleur.py`; A ook de reductie uit `o_naar_icoon.py`. Elk gesprek mergt eerst de nieuwste `claude/*`-branch met iconenwerk.
- Daarna melden in het methodiekgesprek ("fase 2 klaar"). Slaagt er één niet: dat vormtype gaat naar route 3 (Gemini-driekwart op frontgrootte + reductie) of krijgt een nieuw recept via de ijking.

## Fase 3: uitvoeren (vorm na test H3, 29 nov)
Jordi: "Als H3 lukt dan zou een werkbare methode kunnen zijn om zoals bij curiqui en sunperor nu alle modellen klaar te zetten en zonder dat ik telkens hoef te interfereren daarna de icoontjes te maken. Is er hooguit nog detailiteratie vanuit mij nodig, dat zou ik een fijne werkmethode vinden. Zoals met Princadee".
Twee stappen, telkens per batch van ±10 soorten (hele lijnen bij elkaar):
| # | Wie | Wat |
|---|---|---|
| A1 | Claude | Per soort de prompt uit het sjabloon (route H: bouwblok + één deel dicht + gezichtskenmerk; route G+: icoonprompt; route 1: geen prompt), allemaal in één chatbericht, elk in een eigen codeblok, met de bijlagen |
| A2 | **Jordi** | De prompts draaien (elk in een nieuw Gemini-gesprek), plaatjes in de chat; bij route H 2 pogingen per soort |
| A3 | Claude + keurder-agent | Per soort het beste model kiezen op de checklist per bouw; mislukt → één nieuwe prompt met één benoemde wijziging (terug naar A2 voor alleen die soorten) |
| B1 | Claude + agents | Zonder Jordi alle iconen bouwen (G+-recept, `frame2.py`), zelf en met een keurder-agent keuren op A/B en C1–C8, repareren |
| B2 | **Jordi** | Eén vel per batch; alleen detailpunten (zoals bij Princadee: snavel, pupil, klauwen) |
| B3 | Claude | Detailpunten verwerken, `af/`, wachtrij, changelog, push |
Jordi per batch: één keer prompts draaien (± 10–20 Gemini-gesprekken) en één vel met detailpunten. Geldt pas als H3 slaagt; anders eerst de ontbrekende bouwblokken.

## Wat Jordi niet hoeft te doen
Geen rondes per pixel, geen tussenversies keuren, geen methode bedenken. Een nieuw idee van Claude gaat altijd eerst door de ijking (werkwijze §3) in een eigen gesprek.

## Stand 15 dec en hoe verder (Jordi: "ik merk dat mijn motivatie daalt omdat ik het iconen werk echt niet leuk vind" · "nee iconen zijn nu nodig" · "want ik heb daar later ook geen zin in")
Doel: alle iconen af met zo min mogelijk werk voor Jordi. Jordi doet alleen: (1) per batch de Gemini-prompts draaien (alleen route H, ±78 soorten; alle prompts van een batch in één bericht), (2) per batch één vel bekijken en alleen aanwijzen wat echt stoort. Al het andere doet Claude met agents, met een keurder-agent vooraf; onder 6/10 komt niet als kandidaat op het vel maar apart met de reden.
Volgorde:
1. **Batch F (15 dec, gedaan; alleen Claydol en DJ Rotom ≥ 6, zie ROUTES_TESTEN.md "Batch F"; de rest naar route H/G+):** gereedschap `route_f.py` (Cryomet-afwerking algemeen) + `maak_icoon.py` (één commando per soort, draait exact het recept uit de wachtrij) + alle 19 voorwerpen (route F, geen Gemini). Opdracht: `OPDRACHT_BATCH_F.md` (in een nieuw gesprek plakken als de uitvoer er nog niet staat).
2. **Gemini-batches route H:** per batch ±10 soorten; Claude zet de prompts uit `prompts/GESPREK_<n>.md` in één bericht; Jordi draait ze; daarna `maak_icoon.py` per soort, keurder, één vel.
3. **Rest:** 5 ronde soorten (Cuyby-recept), 4 nieuwe soorten zonder fiche (ster-pseudo-lijn, langpootmug-lijn): fiche maken, dan route H.
De vier iconen van gesprek 1 (branch `claude/gallant-archimedes-i6rq8q`, Jordi: "Dit lijkt nergens op") worden opnieuw gemaakt met `maak_icoon.py`.
