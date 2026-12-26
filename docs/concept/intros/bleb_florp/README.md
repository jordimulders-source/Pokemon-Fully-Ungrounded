# Gevechtsintro Bleb Florp (grunts)

Nog geen beeld (25 dec). De muziek ligt vast: song 619 `MUS_FU_VS_BLEB`, `tools/grounded/fu_bleb.py lang`; de intro is te horen in `docs/concept/muziek/previews/fu_vs_bleb_v15_4_slotnoot_1.05s.mp3`. Geluid niet wijzigen.

Wat Jordi zei (letterlijk):
- "je weet dat ik ervan houd om intro's met beeld en geluid te syncen, merkte bij La Banda al dat 10 sec te lang is, het mooie zou zijn als in de intro de BLEH het teken is om naar het gevechtscherm te transitioneren"
- Over de lengte van de slotnoot: "1,05 idd".

Eerst lezen: `docs/lessen/INTROS.md`, `docs/concept/sprites/dada_team/SPEC.md`, `docs/concept/VERHAAL.md`. Voorbeeld van een gesyncte intro: La Banda (`src/data/labanda_intro.h`). 
## Het idee van Jordi (25 dec, letterlijk)
"ik vind de eerste seconden echt goed passen bij het typische pokemon encounter geluid, dat het scherm dan langzaam van kleur verandert. Wat ik in gedachten heb is dat er dan op die manier van die cirkels ontstaan, dus het patroon van bleb florp, die veranderen in de kleur van de specifieke florp (zo noem ik ze vanaf nu) tegen wie je vecht en en dan mogelijk nog iets, maar met de BLEH, krijg je het hoofd van de florp te zien en dan begint het gevecht"

- **Florp** = een lid van Bleb Florp (Jordi: "zo noem ik ze vanaf nu").
- **Open:** "mogelijk nog iets" tussen de cirkels en de BLEH. Vragen aan Jordi, niet zelf invullen.

Bouwstenen (al af):
- Patroon (ringen om elkaar heen): `docs/concept/sprites/dada_team/patronen.py`, `patronen_r1.png`.
- Fronts met de hoofden: `docs/concept/sprites/dada_team/af/`, in de ROM `graphics/trainers/front_pics/{klunp,floyl,slunk,ooump}.png`.

| Florp | Hoofd | Kleuren |
|---|---|---|
| Klunp (leider, krijgt later een eigen nummer) | piramide | zwart-wit |
| Floyl | kubus | wit-zwart |
| Slunk | bol | blauw-roze |
| Ooump | cilinder | rood-geel |

## Tijden (seconden vanaf het begin van het nummer, 172 BPM, 60 beelden per seconde)
| Tijd | Beeld nr. | Wat er klinkt |
|---|---|---|
| 0,00 | 0 | bekken, kick, bas; het vallende loopje begint, een noot per 0,087 s, om en om over twee gitaren |
| 0,00-2,44 | 0-147 | kick elke 0,35 s |
| 2,79 | 167 | het loopje wordt twee keer zo traag (een noot per 0,174 s); vanaf hier accenten met de tweede gitaar |
| 2,79 / 3,31 / 3,84 / 4,36 / 4,88 / 5,41 | 167 / 199 / 230 / 262 / 293 / 324 | de zes accenten, elke 0,52 s |
| 5,58 | 335 | **slotnoot**: lage B, bas, kick en bekken samen |
| 6,63 | 398 | slotnoot stopt, stilte |
| 6,98 | 419 | **BLEH**: de overgang naar het gevechtsscherm |
| 7,41 / 7,50 / 7,59 | 445 / 450 / 455 | drie snareslagen als opmaat |
| 7,67 | 460 | de riff begint |

**Nagemeten in de mp3 (25 dec):** de noot van de BLEH begint op 6,98 s, maar de stem is pas hoorbaar vanaf 7,08 s en op volle sterkte rond 7,14-7,18 s; de slotnoot dooft uit rond 6,72 s. Het hoofd dus op 7,08 s of iets later, niet op 6,98 s. In de emulator nog eens meten.

De muziek kan in de game iets later starten dan het beeld: meten in de emulator, niet aannemen.

## Gesprek 25 dec
Jordi, letterlijk: "nee florp hoofd komt pas bij de bleh. Het van vorm veranderen kan, het kan ook dat er een soort van draaibeweging gaat ontstaan, zodat het hypnotisch wordt, weet niet hoe dat kan." En: "Schrijf de prompts voor alle 4 hun hoofden, houd rekening ermee dat de ogen niet naast elkaar staan".

- **Schetsen op de muziek** (`schets/schets.py`, niet uit de ROM): `schets_1_scheve_ringen.mp4` (ringen net niet om hetzelfde middelpunt, het geheel draait een ruk per accent) en `schets_2_vormen.mp4` (rond, vierkant, driehoek, en draaien). Wacht op Jordi.
- **Hoofden:** `hoofden/PROMPT_<florp>.txt` (bron `prompts.py`), bijlage `hoofden/bijlage_<florp>.png`. De bijlagen zijn de goedgekeurde fronts uit `af/`, 16x vergroot; de modellen in `r1/` hebben bij Slunk en Floyl de ogen nog andersom. Lager oog in beeld: links bij Slunk en Floyl, rechts bij Klunp en Ooump.
- Voorstel van Claude waar Jordi nog niets over zei: neus opzij; Slunk recht van voren, Floyl en Ooump iets van boven, Klunp iets gedraaid.

## Schetsen ronde 2 (25 dec)
Jordi, letterlijk: "kan je de eerste opnieuw maken en dan zorgen dat het een vloeiende beweging blijft en bij de tweede ervoor zorgen dat alle 4 de vormen erin zitten ipv 3, de cilinder missen we nog vgm".
- `schets_1_scheve_ringen_r2.mp4`: vaste draaisnelheid, precies een hele slag per twee accenten; de ringen worden geleidelijk schever. Op de accenten alleen nog de kleurflits (twee beelden omgekeerd).
- `schets_2_vormen_r2.mp4`: kubus, cilinder, piramide, bol, kubus, cilinder (de volgorde is van Claude). Wacht op Jordi. Ronde 1 staat er nog naast.

## Hoofden ronde 1 (25 dec): afgekeurd
Modellen `hoofden/r1/gemini_<florp>.png`, prompts ernaast. Jordi, letterlijk: "Er kijkt er maar 1 de speler aan voor mijn gevoel, en die neus zit ook schuiner dan zou moeten? die neus moet redelijk vooruit zijn, dus een klein beetje naar beneden".
- Neus opzij was een voorstel van Claude, geen keuze van Jordi. Nu: naar voren, een klein beetje naar beneden.
- Prompts ronde 2: `hoofden/PROMPT_<florp>.txt`, zelfde bijlagen. Ook Klunp nu recht van voren (geen tweede vlak).

## Schetsen ronde 3 (25 dec)
Jordi over ronde 2, letterlijk: "de eerste stopt nu alsnog meermaals, de tweede is prima, maar ik zou graag alle vormen twee keer willen zien, hij voelt nu onafgemaakt".
- **Schets 1:** gemeten met `schets/stilstand.py`: ronde 2 stond in de eerste 2,4 s na elke kick een kwart seconde stil, en de stip op de slotnoot haperde. Nu groeien de ringen gelijkmatig (op elke kick een ring verder), draait alles vanaf het begin met een vaste snelheid, is de kleurflits vervangen door een zachte zwelling en krimpen de ringen de hele slotnoot lang. Geen stilstand van 0,10 tot 6,67 s.
- **Schets 2:** bol, kubus, cilinder, piramide, en nog een keer. De groeiende cirkels zijn de eerste bol; wissels op de laatste kick (2,44) en de zes accenten. De laatste piramide draait en krimpt de hele slotnoot lang, in plaats van de stip. De tweede bol staat 0,4 s stil.

## Hoofden ronde 2 (25 dec)
Modellen `hoofden/r2/gemini_<florp>.png`: recht van voren. Jordi, letterlijk: "moet de neustop echt een bal zijn?" De bal kwam uit de prompt van Claude ("round tip", "a little wider"); op de fronts zijn de neuzen dun, zonder bal. Bijstuurtekst voor alle vier, in hetzelfde Gemini-gesprek: `hoofden/PROMPT_neus_r3.txt`.

## Hoofden ronde 3 en schetsen met hoofd (25 dec)
Jordi over de vier hoofden zonder bal, letterlijk: "allemaal juiste ontwerp, passen ze/". Modellen `hoofden/r3/gemini_<florp>.png`, op hun eigen raster van 64x64 `hoofden/r3/<florp>_64.png` (7-10 kleuren, `omzet.py`), vel in het scherm `hoofden/r3/vel_in_het_scherm.png`. Ze passen in een palet en op 2x vergroot in beeld (92-116 px van de 160).
- **BLEH in de schetsen:** achtergrond klapt om van de hoofdkleur naar de neuskleur, het hoofd staat op 2x en springt per snareslag dichterbij (2,45 / 2,9 / 3,35x). Idee van Claude, wacht op Jordi.
- **Schets 1, ronde 4** (`schets_1_r4_slunk.mp4`). Jordi, letterlijk: "1 moet het spiralen pas beginnen zodra alle cirkels er zijn". De cirkels komen recht binnen, een per kick, en dijen zacht uit; op de laatste kick (2,44) is het beeld vol en begint de draai.
- **Verdeling (Jordi, 25 dec), letterlijk:** "ik denk eraan om de 1 te koppelen aan dit theme, en 2 te koppelen aan de Klunp boss fight, daarin houden we de intro hetzelfde want dat is gewoon de Bleb Florp team intro. De tweede moet dan eindigen in de driehoek van Klunp en die moet iets langer blijven hangen dan de rest" en "en verder mag schets 1 dan per kleur corresponderne met de juiste florp".
  - Gelezen als: Klunps latere nummer begint met dezelfde muziekintro, dus de tijden hierboven gelden ook voor schets 2.
- **Schets 1 per florp:** `schets_1_r4_slunk.mp4`, `schets_1_r4_floyl.mp4`, `schets_1_r4_ooump.mp4` (hoofdkleur en neuskleur).
- **Schets 2, ronde 4** (`schets_2_r4_klunp.mp4`): zwart-wit; de laatste piramide draait op de slotnoot rechtop, sluit zich tot de omtrek van Klunps hoofd en blijft hangen tot de BLEH (5,41-7,08 s; de andere vormen +-0,5 s); dan verschijnt zijn gezicht in die driehoek.

## In de ROM, ronde 1 (25 dec)
**Goedgekeurd door Jordi (26 dec: "Intro's goedgekeurd").** Niet meer wijzigen, behalve de tijden als de BLEH verschuift.

Jordi op de vraag of de schetsen goed zijn en Claude kan bouwen: "Ja". Opnames uit de emulator: `r1/<florp>.mp4`.
- Code `src/data/bleb_intro.h` (`B_TRANSITION_BLEB_FLORP`), tabellen uit `tools/grounded/bleb_intro.py`. Nummer en intro hangen aan `TRAINER_CLASS_BLEB_FLORP` (`src/battle_setup.c`, `src/pokemon.c`): elke trainer van die klasse krijgt ze vanzelf; kleuren en hoofd volgen de trainerfoto. Bij twee tegenstanders telt de eerste.
- Klunp speelt nu ook `MUS_FU_VS_BLEB`; zijn eigen nummer komt later en moet met dezelfde muziekintro beginnen.
- **Verschuift de BLEH toch** (niet de bedoeling: Jordi laat hem zoals hij is, 26 dec: "prima, akkoord!"): `BLEH`, `SNARE` en `RIFF` bovenaan `bleb_intro.py` wijzigen, script draaien, bouwen, meten met `bleb_introsync.py <opname.mp4>`.
- Gemeten: 60 beelden per seconde; kicks, accenten, BLEH en snares vallen hooguit twee beelden naast het geluid. Klein verschil met schets 2: heel dunne ringen in Klunps driehoek (smaller dan een pixel) zijn weggelaten, dat werden stippellijnen.
