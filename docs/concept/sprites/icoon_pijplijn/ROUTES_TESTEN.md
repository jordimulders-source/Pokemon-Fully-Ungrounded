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
| V | Varianten kiezen i.p.v. repareren: het script maakt per soort 3–4 varianten (factor, palet, fase) op één vel; Jordi kiest een letter | 1 keuze | geen | werkwijze, geldt voor elke route |
| B | Bestaand icoon van een soort met dezelfde bouw als mal (zoals route 1, maar voor eigen soorten) | keuren | groot, risico verzonnen delen | reserve; alleen als A en B allebei falen |

Verwachte verdeling als A en B slagen: massief → G+ (63 soorten, 63 Gemini-rondes in bulk), slank → 2+ (56 soorten, geen Gemini), recht kijkend slank → 3. Slaagt alleen B, dan wordt 2+ de standaard en is Gemini alleen nodig voor de 21 recht kijkende soorten.

## Test A: route G+ (apart gesprek; geen Gemini nodig)
Plak in een nieuw gesprek:
> Iconen, test A uit `docs/concept/sprites/icoon_pijplijn/ROUTES_TESTEN.md`. Doe eerst `git fetch` en merge de nieuwste `claude/*`-branch met iconenwerk. Lees `docs/lessen/ICOON_WERKWIJZE.md` (§0 eerst). Verbeter `icoon_pijplijn/model_naar_icoon.py` zodat de iconen van Cholucha en Hexpress (modellen staan al in `lama/fase3/icoon/gemini/r1.png` en `spooktrein_fase3/icoon/gemini/r1.png`, eerste uitvoer in `icoon/g1/`) aan §0 nr. 15–17 voldoen: kleuren niet muffled (palet op de hoofdkleur, tinten op licht/donker-volgorde), rond (geen rechte stukken, `hoekig_meet.py`), pupillen terug (oogvak), nette afwerking. Niets tekenen. Laat mij één vel zien met front | model | icoon, en de oude g1 ernaast. Uitkomst + mijn woorden in ROUTES_TESTEN.md en zo nodig §0/§2.

## Test B: route 2+ (apart gesprek; geen Gemini nodig)
> Iconen, test B uit `docs/concept/sprites/icoon_pijplijn/ROUTES_TESTEN.md`. Doe eerst `git fetch` en merge de nieuwste `claude/*`-branch met iconenwerk. Lees `docs/lessen/ICOON_WERKWIJZE.md` (§0 eerst) en `icoon_proefrit/METHODIEK_VOORSTEL.md` (het idee; staat als vervallen gemarkeerd, maar dit is precies de test). Bouw één script dat de front per onderdeel verkleint (kop/gezicht groter dan het lijf volgens de meetstudie, oog 1-op-1, dan `schaduw.py`), met 3 varianten per soort. Test op Zapacha (ijking: naast het goedgekeurde `viscacha/icoon/af/icon.png`) en Coathief (slank). Niets tekenen; alleen gelogde pixelfixes. Laat mij één vel zien. Uitkomst + mijn woorden in ROUTES_TESTEN.md en zo nodig §0/§2.

## Uitkomsten
(per test: datum, vel, Jordi letterlijk, besluit)
