# Iconen: mogelijke routes en hun tests (28 nov)

Jordi: "Ik heb graag dat jij gaat bedenken wat voor routes er allemaal zouden kunnen zijn en hoe we er met zo weinig mogelijk werk voor ons beide kunnen komen, want het zijn maar icoontjes" · "Nieuwe routes testen kan zeker, beter misschien om in andere gesprekken te doen". Lat: Shuppetto-niveau (`ICOON_WERKWIJZE.md` §1).

## Uitgangspunt: de vorm bepaalt de route
Jordi na de route G-proef: "het ligt heel erg aan de pokemon vorm". Meetbaar als vulgraad (figuur / kader van de front; kolom Vorm in `WACHTRIJ.md`):
- **massief** (≥ 0,55; 63 open soorten): Cholucha 0,60, Hexpress 0,63, Shuppetto 0,59, Cuyby 0,78. Gemini versimpelt hier, maar maakt er "geen balletjes" van.
- **slank** (< 0,55; 56 open soorten): Zapacha 0,47, Coathief 0,39, Llamauler 0,52. Gemini maakte Zapacha "echt een balletje".
De drempel 0,55 is een hypothese; de tests hieronder bevestigen of verschuiven hem.

## Kandidaat-routes (goedkoopste eerst)
| Route | Wat | Werk Jordi per soort | Werk Claude per soort | Stand |
|---|---|---|---|---|
| 1 | Bestaand icoon omkleuren (regional met dezelfde vorm) | keuren | klein | bewezen, 9 soorten |
| G+ | Gemini-icoonmodel + betere afwerking door het script: palet op hoofdkleur, tinten op licht/donker-volgorde, ronder (geen rechte stukken), oogvak met pupil, losse pixels weg | 1 Gemini-ronde + keuren | config | **test A**; modellen voor Cholucha en Hexpress zijn er al, dus geen Gemini nodig voor de test |
| 2+ | Front verkleinen per onderdeel: kop/gezicht met grotere factor (meetstudie: kop ×1,25), lijf ×0,95, oog 1-op-1, dan `schaduw.py`, dan rondheidscheck | keuren | config + delen aanwijzen | **test B**; route 2 zonder dit is bewezen op Shuppetto/Pincurchin, maar met maatwerk |
| 3 | Recht kijkende front: Gemini draait naar driekwart op frontgrootte, daarna 2+ | 1 Gemini-ronde + keuren | config | bewezen op Cuyby |
| O | **Icoon uit de overworld** (nieuw, 28 nov): de overworld moet er toch komen en gaat via Gemini (won "no contest"); het zijframe naar links is al chibi, rond, belijnd, met schaduw, en even hoog als een icoon (0,83–1,20×). Jordi: "ik vind zigzagoon echt driekwart staan": een zijframe (profiel) is dus geen icoonpose. Aangepast voorstel: in hetzelfde Gemini-gesprek als de overworld één extra frame vragen, driekwart naar links (iets van boven mag, Jordi: "dat maakt niet zo uit of het van boven is of niet"), in dezelfde stijl en maat (hypothese: in de overworldcontext, met front en rug als bijlage, blijft de vorm slank, anders dan bij route G); icoon = dat frame → kleurvertaling → plaatsen | 0 extra (de overworld-ronde is er al) + keuren | config | **test O**; snelle proef op Zapacha: vorm schoon en herkenbaar (`viscacha/icoon/o1/vergelijk_af_vs_o1.png`), kleur nog niet: geel wordt oker (zelfde probleem als G) |
| V | Varianten kiezen i.p.v. repareren: het script maakt per soort 3–4 varianten (factor, palet, fase) op één vel; Jordi kiest een letter | 1 keuze | geen | werkwijze, geldt voor elke route |
| B | Bestaand icoon van een soort met dezelfde bouw als mal (zoals route 1, maar voor eigen soorten) | keuren | groot, risico verzonnen delen | reserve; alleen als A en B allebei falen |

Aanbeveling Claude (28 nov): eerst de kleurvertaling + test O (goedkoopst: geen extra Gemini, en de overworld moet er toch komen), dan A en B alleen voor wat O niet dekt. Verwachte verdeling als A en B slagen (zonder O): massief → G+ (63 soorten, 63 Gemini-rondes in bulk), slank → 2+ (56 soorten, geen Gemini), recht kijkend slank → 3. Slaagt alleen B, dan wordt 2+ de standaard en is Gemini alleen nodig voor de 21 recht kijkende soorten.

## Gedeeld knelpunt: kleurvertaling (eerst oplossen)
Elke route die niet uit een bestaand icoon komt (G+, O, 2+) moet de eigen kleuren naar één van de 6 gedeelde icoonpaletten vertalen. Per pixel "dichtstbijzijnde kleur" maakt het grauw en verliest geel (route G-proef én de overworldproef). Logische oplossing, één keer bouwen voor alle routes (`icoon_pijplijn/kleur.py`):
1. kleuren groeperen per kleurfamilie (tint), met het aandeel van elke familie;
2. palet kiezen op de hoofdkleur (grootste familie, plus herkenningskleuren zoals Zapacha's geel): het palet moet die familie kunnen tonen (Jordi: "Pikachu hoort altijd geel te zijn");
3. per familie de tinten op licht → donker-volgorde toewijzen aan de tinten van dezelfde familie in het palet (licht blijft licht); families die het palet niet heeft, naar de dichtstbijzijnde familie (Wailmer roze);
4. omlijning naar 15/14, oog/pupil apart.
Ijking: de overworld van Zapacha naar pal2 moet het geel van het goedgekeurde icoon houden.

## Test O: icoon uit de overworld (apart gesprek; geen Gemini nodig voor de test)
> Iconen, test O uit `docs/concept/sprites/icoon_pijplijn/ROUTES_TESTEN.md`. Doe eerst `git fetch` en merge de nieuwste `claude/*`-branch met iconenwerk. Lees `docs/lessen/ICOON_WERKWIJZE.md` (§0 eerst). Bouw `icoon_pijplijn/kleur.py` (kleurvertaling hierboven) en test die eerst op het zijframe van `viscacha/overworld/gemini_route/af/overworld.png` (alleen kleur: geel moet geel blijven). Schrijf daarna de prompt voor het extra driekwartframe (op basis van de overworldprompt in `viscacha/overworld/gemini_route/`, zie `docs/lessen/OVERWORLD_WERKWIJZE.md`); ik draai hem in Gemini; maak daaruit het icoon. Niets tekenen. Laat mij één vel zien: goedgekeurd icoon | o1 | nieuw. Uitkomst + mijn woorden hieronder en zo nodig in §0/§2.

## Test A: route G+ (apart gesprek; geen Gemini nodig)
Plak in een nieuw gesprek:
> Iconen, test A uit `docs/concept/sprites/icoon_pijplijn/ROUTES_TESTEN.md`. Doe eerst `git fetch` en merge de nieuwste `claude/*`-branch met iconenwerk. Lees `docs/lessen/ICOON_WERKWIJZE.md` (§0 eerst). Verbeter `icoon_pijplijn/model_naar_icoon.py` zodat de iconen van Cholucha en Hexpress (modellen staan al in `lama/fase3/icoon/gemini/r1.png` en `spooktrein_fase3/icoon/gemini/r1.png`, eerste uitvoer in `icoon/g1/`) aan §0 nr. 15–17 voldoen: kleuren niet muffled (palet op de hoofdkleur, tinten op licht/donker-volgorde), rond (geen rechte stukken, `hoekig_meet.py`), pupillen terug (oogvak), nette afwerking. Niets tekenen. Laat mij één vel zien met front | model | icoon, en de oude g1 ernaast. Uitkomst + mijn woorden in ROUTES_TESTEN.md en zo nodig §0/§2.

## Test B: route 2+ (apart gesprek; geen Gemini nodig)
> Iconen, test B uit `docs/concept/sprites/icoon_pijplijn/ROUTES_TESTEN.md`. Doe eerst `git fetch` en merge de nieuwste `claude/*`-branch met iconenwerk. Lees `docs/lessen/ICOON_WERKWIJZE.md` (§0 eerst) en `icoon_proefrit/METHODIEK_VOORSTEL.md` (het idee; staat als vervallen gemarkeerd, maar dit is precies de test). Bouw één script dat de front per onderdeel verkleint (kop/gezicht groter dan het lijf volgens de meetstudie, oog 1-op-1, dan `schaduw.py`), met 3 varianten per soort. Test op Zapacha (ijking: naast het goedgekeurde `viscacha/icoon/af/icon.png`) en Coathief (slank). Niets tekenen; alleen gelogde pixelfixes. Laat mij één vel zien. Uitkomst + mijn woorden in ROUTES_TESTEN.md en zo nodig §0/§2.

## Uitkomsten
(per test: datum, vel, Jordi letterlijk, besluit)
