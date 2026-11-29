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

## Test O
Opdracht en stappen: `PLAN.md` fase 1 (Zapacha als ijking, Coathief als slanke soort zonder overworld; alleen de front als bijlage).

## Test A: route G+ (apart gesprek; geen Gemini nodig)
Plak in een nieuw gesprek:
> Iconen, test A uit `docs/concept/sprites/icoon_pijplijn/ROUTES_TESTEN.md`. Doe eerst `git fetch` en merge de nieuwste `claude/*`-branch met iconenwerk. Lees `docs/lessen/ICOON_WERKWIJZE.md` (§0 eerst). Gebruik het bestaande gereedschap, niets opnieuw uitvinden: `icoon_pijplijn/kleur.py` (goedgekeurde kleurvertaling) en de reductie uit `icoon_pijplijn/o_naar_icoon.py` (natief raster, ruis samenvoegen, oogvak, varianten). Maak daarmee de iconen van Cholucha en Hexpress (modellen staan al in `lama/fase3/icoon/gemini/r1.png` en `spooktrein_fase3/icoon/gemini/r1.png`, eerste uitvoer in `icoon/g1/`) aan §0 nr. 15–17 voldoen: kleuren niet muffled (palet op de hoofdkleur, tinten op licht/donker-volgorde), rond (geen rechte stukken, `hoekig_meet.py`), pupillen terug (oogvak), nette afwerking. Niets tekenen. Laat mij één vel zien met front | model | icoon, en de oude g1 ernaast. Uitkomst + mijn woorden in ROUTES_TESTEN.md en zo nodig §0/§2.

## Test B: route 2+ (apart gesprek; geen Gemini nodig)
> Iconen, test B uit `docs/concept/sprites/icoon_pijplijn/ROUTES_TESTEN.md`. Doe eerst `git fetch` en merge de nieuwste `claude/*`-branch met iconenwerk. Lees `docs/lessen/ICOON_WERKWIJZE.md` (§0 eerst) en `icoon_proefrit/METHODIEK_VOORSTEL.md` (het idee; staat als vervallen gemarkeerd, maar dit is precies de test). Gebruik voor de kleur `icoon_pijplijn/kleur.py` (goedgekeurd). Bouw één script dat de front per onderdeel verkleint (kop/gezicht groter dan het lijf volgens de meetstudie, oog 1-op-1, dan `schaduw.py`), met 3 varianten per soort. Test op Zapacha (ijking: naast het goedgekeurde `viscacha/icoon/af/icon.png`) en Coathief (slank). Niets tekenen; alleen gelogde pixelfixes. Laat mij één vel zien. Uitkomst + mijn woorden in ROUTES_TESTEN.md en zo nodig §0/§2.

## Uitkomsten
(per test: datum, vel, Jordi letterlijk, besluit)

**Test O (28 nov, loopt).** Stap 1: `kleur.py` gebouwd; ijking op het Zapacha-zijframe: pal2, geel blijft geel (`viscacha/icoon/o2/kleurvel.png`). Stap 2, Jordi over het kleurvel: "o1 is de staart en de wang heel donker geel, bijna bruin, sterker nog de staart is een groot deel van het geel verdwenen en de kleur van het lichaam geworden, in alle andere afbeeldingen is geel nog geel". Besluit: `kleur.py` geslaagd (geel blijft geel); per pixel dichtstbijzijnde kleur (o1) vervalt. Stap 3–4: prompts in `viscacha/icoon/o2/PROMPT.md` en `coathief/icoon/o1/PROMPT.md`. Gemini r1: allebei profiel (afgekeurd); r2: driekwart, maar Gemini tekent op een raster van ±64 i.p.v. 32 (factor 2,2–2,5 naar het icoon).
Stap 5: `icoon_pijplijn/o_naar_icoon.py` (natief raster, Gemini-ruis samenvoegen, `kleur.py`, reductie met donker ≥ 1/3, oogvak pupil + ring, 12 varianten hoogte × rasterfase en de minst hoekige wint, plaatsen, frame 2). Vel: `icoon_pijplijn/test_O_vel.png`.
Eigen oordeel Claude: Zapacha rond (recht 0,18), geel blijft geel, herkenbaar, maar het oog (dicht streepje) leest minder dan in het goedgekeurde icoon. Coathief: het Gemini-model wijkt al af van de front (ronde berenkop, korte snuit) en de 1-px-details (snuit, ringen) gaan bij factor 2,5 verloren; hoekig (0,43). Stap 6, Jordi: "Zapacha is een andere interpretatie, wat meer op 4 poten staand dan onze sprite, niet heel slecht, maar voor dat specifieke ontwerp lukt het niet. bij Coathief hallucineert gemini er meer een brilbeer hoofd op idd".
**Besluit:** route O nee voor slanke vormen (§0 nr. 20). Massief is met O niet getest. `kleur.py` blijft (goedgekeurd) en wordt in test A en B hergebruikt. Volgende stap volgens PLAN fase 2: test B (slank).

**Test A (29 nov, branch `claude/nice-gauss-735b7l`).** Route G+ op de bestaande Gemini-modellen, zonder nieuwe Gemini-rondes en zonder tekenen: `o_naar_icoon.py` (natief raster, ruis samenvoegen, oogvak, 12 varianten) + `kleur.py`. Uitvoer `lama/fase3/icoon/a1/` en `spooktrein_fase3/icoon/a1/` (config.json per soort); vel `icoon_pijplijn/test_A_vel.png` (front | model | nieuw icoon | oude g1).
- Kleur (§0 nr. 17): automatisch koos `kleur.py` pal0 (Hexpress' roest werd roze, groen één tint). Met palet vast op de hoofdkleur (Cholucha pal2, Hexpress pal5) + `donker_marge` 90 (donkere tinten blijven in hun familie i.p.v. grijs 14) is het niet meer grauw. Cholucha had daarnaast `familie`-overrides nodig (crème/beige → bruin, rood, magenta); de groene strepen hebben in pal2 geen familie en worden grijs.
- Rond (§0 nr. 16): Hexpress recht 0,13 / trapjes 51 (OK). Cholucha recht 0,51 / trapjes 34 (NEE): het Gemini-model is zelf blokkig (rechte nek, rug, poten); de nieuwe stap `afronden` (alleen buitenhoeken weg) haalt 1 hoek weg en lost het niet op. Ter vergelijking: Ponyta/Mudbray 0,00, Girafarig 0,27, Numel 0,31.
- Pupillen (§0 nr. 6): terug via het oogvak; Cholucha 1, Hexpress 2.
- Overig: Cholucha 13 kleuren (eis 6–11).
- Eigen oordeel Claude: Hexpress duidelijk beter dan g1 (groen + roest + beige wielen, gezicht leesbaar). Cholucha kleur beter dan g1, vorm herkenbaar, maar nog hoekig en druk.
- Jordi: "voor het blote oog zijn ze prima, als ik iets verder ga kijken is cholucha misschien nog aan de hoekige kant, ga eens vergelijken met andere niet gen 3 vormen, wat latere designs, misschien gen 7-9, klopt de belijning, de kleur, de vorm, de manier waarop de sprites verkleind zijn?"
- **Vergelijking met Gen 7–9** (vel `icoon_pijplijn/test_A_vergelijk_gen7_9.png`; Cholucha naast Mudbray, Mudsdale, Farigiraf, Cyclizar; Hexpress naast Carkol, Coalossal, Revavroom, Klawf; gemeten over alle `icon.png` per generatie):
  - Belijning: het spel gebruikt `icon.png` (`P_GBA_STYLE_SPECIES_ICONS` = FALSE). Daarin is de omtrek bij alle generaties (1–9) voor 100 % index 15; de regel "boven 15, onder 14" (`icoon_check.py`, `o_naar_icoon.py`) komt uit de vanilla `icon_gba.png` (mediaan 65 % 15 / 34 % 14). a1 had 49–51 % 15. Variant a2 (`omlijn_uniform`): 100 % 15, zoals de in-game iconen. Van onze goedgekeurde iconen hebben de meeste al ≥ 0,9 (route 1), viscacha 0,52.
  - Kleur: Gen 7–9 heeft 7–9 kleuren (p10–p90 7–11), grote vlakken met 1–2 tinten. Cholucha a1 had 13 → a2 10 (magenta → rood, groene strepen → blauw, goud één tint). Hexpress 8 (OK). Losse 1-px-vlekjes: Cholucha 16 %, Hexpress 19 %; Gen 7–9 10–25 %, dus binnen de norm.
  - Vorm: Hexpress (recht 0,13) zit tussen Carkol (0,00) en Revavroom (0,29). Cholucha (0,51) is hoekiger dan alle viervoeters (Mudbray 0,00, Mudsdale 0,05, Cyclizar 0,23, Farigiraf 0,38). Oorzaak: de poten zijn in het Gemini-model één blok met een rechte onderrand; Mudbray/Mudsdale hebben losse, schuine poten met ruimte ertussen. De reductie kan dat niet maken zonder tekenen.
  - Verkleinen: Gen 7–9 zijn geen uniforme verkleiningen: kop en ogen zijn groter dan in het lijf (Farigiraf, Klawf: ogen 2×2 met wit), het lijf is versimpeld tot een paar vlakken. Onze reductie is één factor (§0 nr. 5) met een oog van 1 px pupil; bij Hexpress is het gezicht daardoor minder leesbaar dan bij Carkol/Klawf.
- Jordi op de drie vragen (rand 15, Cholucha-vorm, kop/ogen groter): "1 ja, maar pas zapacha maar niet meer aan" · "2 laat maar voor nu, ze hoeven niet perfect te zijn, kijk bijv naar farigiraf, dat is ook geen mooi icoontje, maar dat maakt niemand uit. Ze moeten gewoon oke zijn en niet negatief opvallen" · "3 dat was sowieso al onze bevinding toch voor alle iconen?"
- **Besluit:** hele omtrek index 15 (§0 nr. 21; `icoon_check.py` toetst het, `o_naar_icoon.py` doet het standaard); Zapacha blijft zoals goedgekeurd (check geeft daar NEE 0,52, bewust). Cholucha-hoekigheid laten staan (§0 nr. 22, lat §1). Kop/ogen groter dan het lijf was al de bevinding (§0 nr. 2, meetstudie kop ×1,25); §0 nr. 5 verduidelijkt: één factor per onderdeel, horizontaal = verticaal. Route G+ (variant a2: palet op hoofdkleur, `donker_marge` 90, rand 15) is "oké" voor massieve vormen.
- Jordi: "ja, zet ze maar in af": Cholucha en Hexpress a2 → `icoon/af/`.
