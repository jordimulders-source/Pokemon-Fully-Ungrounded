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
| 2+ | Front verkleinen per onderdeel: kop/gezicht met grotere factor (meetstudie: kop ×1,25), lijf ×0,95, oog 1-op-1, dan `schaduw.py`, dan rondheidscheck | keuren | config + delen aanwijzen | **test B** (29 nov, `delen_naar_icoon.py`, vel `test_B_vel.png`): wacht op Jordi; route 2 zonder dit is bewezen op Shuppetto/Pincurchin, maar met maatwerk |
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

**Test B (29 nov, branch `claude/sharp-volta-kyx8u9`).** Script: `icoon_pijplijn/delen_naar_icoon.py` (configs: `viscacha/icoon/b1/config.json`, `coathief/icoon/b1/config.json`; uitvoer + `rapport.txt` in dezelfde mappen). Vel: `icoon_pijplijn/test_B_vel.png` (per soort front | A | B | C, bij Zapacha het goedgekeurde icoon; onderaan 1×).
Wat het script doet: hele front in één keer door `kleur.py`; onderdelen als polygonen (viscacha: de indeling uit `onderdelen/delen.py`), elk met een factor t.o.v. de algemene schaal S en geschaald rond zijn aanhechtpunt (aanhechtingen vast); S zo dat de hoogte op het doel van de meetstudie komt; varianten = kop ×1,13 / ×1,25 / ×1,40 (p25 / mediaan / p75 van de meetstudie); staart ×1,1 (Zapacha) / ×1,0 (Coathief), voorpoten ×1,17 (Zapacha, kort) / ×0,71 (Coathief, lang), achterpoten ×0,79 (Coathief); oog 1-op-1 (Zapacha 3×2 met glans, Coathief 2×2 rood + glans); rasterfase 0/⅓/⅔ en S ±0,01: de minst hoekige wint; los weg, omlijning; schaduw met `schaduw.py` **per onderdeel** (nieuw: optie `masker` + `aandeel` in `schaduw.py`, zodat poten en staart niet alle schaduw van het lijf krijgen). Pixelfixes: geen (0). Niets getekend.
Rondes: Zapacha 5 (o.a. schaduw liep eerst stil fout; poten/staart te dun → per deel `dekking`/`donker_deel`), Coathief 4.
Eigen oordeel Claude (vóór Jordi):
- Zapacha: herkenbaar, geel blijft geel, pupil + glans zichtbaar, geen balletje. B en C halen de rondheidsnormen (recht 0,20 / 0,23, trapjes 49 / 46), A net niet (trapjes 43). Zwakker dan het goedgekeurde icoon: oren kleiner, staart dunner, snorharen weg, binnenlijnen wat weinig (0,07–0,09).
- Coathief: herkenbaar (lange grijze snuit, rood oog, bruin lijf, staart met ringen), maar **te hoekig** (recht 0,30–0,33, trapjes 33–37; §0 nr. 16) en de ringen in de staart vallen deels weg. Kleur: `kleur.py` maakte het donkerbruine lijf grijs (14) en de zwarte kop één omlijningsvlek (§0 nr. 17); opgelost met de `vast`-optie van `kleur.py` per soort (lijf 6/7, kop 14/1, ringen 2), niet in `kleur.py` zelf.
Jordi: "vergelijk de staarten met de al bestaande staarten in pokemon van gen 7-9, evenals belijning en de vormen. Zapacha is duidelijk minder mooi dan het goedgekeurde icoon, omdat de verhoudingen telkens net anders een beetje lijken af te wijken en het goedgekeurde icoon netjes en smooth is"
**Besluit:** Zapacha haalt de ijking (§3 stap 1) niet. Vervolg: vergelijking staarten/belijning/vormen met Gen 7–9 (hieronder).
Vergelijking Gen 7–9 (29 nov, `icoon_pijplijn/staart_vergelijk.py`, vel `staart_vergelijk.png`; 18 soorten met staart: nickit, thievul, skwovet, yungoos, gumshoos, rockruff, litten, torracat, yamper, pawmi, pawmo, sprigatito, floragato, maschiff, shroodle, grafaiai, salandit, dachsbun):
| | recht | trapjes | omlijning dicht | dunne delen (strook ≤ 2 px, alleen lijn) |
|---|---|---|---|---|
| Gen 7–9 mediaan | 0,15 | 52 | 1,00 | 0,05 |
| Zapacha goedgekeurd | 0,10 | 55 | 0,99 | 0,05 |
| Zapacha A / B / C | 0,19 / 0,20 / 0,23 | 43 / 49 / 46 | 1,00 | 0,06 / 0,11 / 0,08 |
| Coathief A / B / C | 0,31 / 0,30 / 0,33 | 33 / 38 / 36 | 1,00 | 0,13 / 0,08 / 0,08 |
- **Staarten:** in Gen 7–9 is ook een dunne staart (litten, salandit, yungoos) minstens 3 px breed: lijn – kleur – lijn, met een doorlopende kleurstreep, in nette 45°-trapjes, en de punt heeft een eigen vorm. Bij route 2+ is de Zapacha-staart op plekken alleen lijn, de knik hapert en de gele punt is een blokje; de Coathief-staart is 2 px breed, bijna helemaal lijn met losse crème pixels (de ringen zijn geen ringen meer).
- **Belijning:** in de echte iconen is de omlijning één gelijkmatige pixel zonder inkepingen, met weinig binnenlijnen. Route 2+ geeft inkepingen en hapers in de omtrek (trapjes 33–49 tegen 52) en poten die alleen uit lijn bestaan (dunne delen 0,08–0,13 tegen 0,05).
- **Vormen:** echte iconen hebben een grote ronde kop, een compact lijf en korte poten als blokjes met kleur erin. Bij route 2+ verschuift elke verhouding een beetje per onderdeel (de factoren zijn per deel juist, maar de afronding per deel valt telkens anders uit); het goedgekeurde icoon is daardoor netter en "smooth".
- **Conclusie Claude:** route 2+ schiet tekort waar de verkleining geen kleur meer overlaat (staart, poten): Gen 7–9 houdt in elk ledemaat een kleurstreep van ≥ 1 px, en dat kan een reductie zonder tekenen niet garanderen. Besluit route 2+: aan Jordi.
