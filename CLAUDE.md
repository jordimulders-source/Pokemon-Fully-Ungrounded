# Pokémon Fully Ungrounded – werkafspraken voor Claude

Vervolg op **Pokémon Ungrounded** (Project Grounded), een fork op pokeemerald-expansion (1.17.1): alle revisies van Pokémon, moves en abilities en de QoL blijven. Nieuwe, originele regio **Sielo**, geïnspireerd op Zuid-Amerika. In code en tools heten veel dingen nog "Grounded"; dat blijft zo. De eigenaar is Jordi: antwoord in het Nederlands, en schrijf ook documenten en changelog in het Nederlands.

**Dit bestand laadt in elke sessie: houd het kort (max. 20 KB).** Details horen in de bestanden hieronder.

## Eerst lezen per onderwerp
Lees vóór je begint de regels en de stand van jouw onderwerp, niet alles tegelijk. De regels in `.claude/rules/` bevatten Jordi's letterlijke afspraken en laden ook vanzelf als je bestanden van dat onderwerp opent; geef ze mee aan agents.

| Onderwerp | Vaste regels | Stand | Werkwijze en lessen |
|---|---|---|---|
| Sprites, iconen, overworlds, Pokémon ontwerpen | `.claude/rules/sprites.md` | `docs/stand/SPRITES.md` | **altijd eerst `docs/lessen/SPRITE_KERN.md`** (meegeven aan elke sprite-agent); iconen `ICOON_WERKWIJZE.md`; overworlds `OVERWORLD_WERKWIJZE.md`; model van Gemini `SPRITE_WERKWIJZE.md` + `GEMINI.md`; trainerfoto's, vormen, kleurvarianten `GRAPHICS.md`; naslag bij twijfel: `SPRITE_NORM.md`, `SPRITE_OPDRACHT.md`, `SPRITE_REVIEW.md`, `SPRITING.md`, `FAKEMON_DESIGN.md`, `FAKEMON_CHECKLIST.md` |
| Muziek en cries | `.claude/rules/muziek.md` | `docs/stand/MUZIEK.md` | **altijd eerst `docs/lessen/MUZIEK_KERN.md`** (hoofdregels + een eigen plan per nummer); melodie `MUZIEK_MELODIE.md`; cries `CRIES.md`; naslag `MUZIEK.md`, `tools/grounded/MUZIEK.md` |
| Kaarten, dungeons, gyms, gebouwen, tilesets | `.claude/rules/kaarten.md` | `docs/stand/KAARTEN.md` | `docs/lessen/KAARTEN.md`, `docs/concept/ARTSTIJL.md` |
| Teksten, dialogen, verhaal, humor | `.claude/rules/teksten.md` | `docs/stand/VERHAAL.md` | `docs/concept/VERHAAL.md`, `docs/lessen/NAASLAG.md` (Dialoogstudio) |
| Soorten, moves, trainers, vindplaatsen, balans | `.claude/rules/soorten.md` | `docs/stand/POKEMON.md` | `docs/lessen/TRAINERS.md`, `docs/concept/SOORTEN_WERKWIJZE.md` |
| Intro's, menu's, gevechtsscherm, effecten | – | `docs/stand/PRESENTATIE.md` | `docs/lessen/INTROS.md`, `docs/concept/PRESENTATIE.md` |
| C-code, techniek, battle sim, saves | – | `docs/stand/TECHNIEK.md` | `docs/lessen/CODE.md`, `docs/battle_sim/BATTLE_SIM.md` |
| Emulatortests | – | – | `docs/lessen/TESTEN.md` |
| Agents, git, merges | – | – | `docs/lessen/AGENTS.md` |

## Waar staat wat
| Plek | Inhoud |
|---|---|
| `docs/concept/` | wat er besloten is; index: `CONCEPT.md`; open ideeën: `IDEEEN_OPEN.md` (ruwe bron: `IDEEEN.md`) |
| `docs/concept/pokemon/` | alles over één Pokémon: een bestand per lijn; index: `README.md` daar |
| `docs/concept/NAMEN.md`, `LOCATIENAMEN.md` | de enige naamlijsten (Pokémon met spritepad; plaatsen) |
| `docs/concept/sprites/` | per soort een map met `SPEC.md` en `af/` (eindversie); mappen heten naar de Pokémon; meer fases in één map = `<eerste soort>_lijn` (index: `README.md` daar) |
| `docs/stand/` | hoe elk onderwerp ervoor staat |
| `docs/lessen/` | geleerde lessen en werkwijzen; `naslag/` en `bronnen/` alleen bij twijfel |
| `docs/ungrounded/` | documenten van het vorige project (naslag); de oude repo is `jordimulders-source/projectgrounded` |
| `tools/grounded/`, `tools/concept/` | eigen gereedschap; index: `tools/grounded/README.md`. `archief/` = scripts voor verdwenen kaarten |
| `docs/tutorials`, `docs/changelogs`, `docs/install`, `migration_scripts`, `dev_scripts` | van upstream (expansion): niet verplaatsen of wijzigen, dan blijven updates te mergen |
| `bronnen/`, `tilesets/` | bronmateriaal; niet in de ROM |

- **Grote bestanden nooit in zijn geheel lezen:** `CHANGELOG.md` (1,2 MB), `docs/concept/IDEEEN.md` (230 KB), `docs/lessen/naslag/GEMINI_lessen.md` (145 KB), `docs/lessen/MUZIEK.md`, `tools/grounded/MUZIEK.md`, `docs/concept/MUZIEK.md`, `cries/README.md`. Eerst `grep -n '^#'` of zoeken op de naam, dan het stuk lezen.
- `docs/concept/sprites/` heeft ±44.000 bestanden: zoek altijd in één soortmap, nooit in alles.

## Hoe we samenwerken
- **Rollen:** Jordi gooit hersenspinsels, Claude maakt er een geheel van en documenteert het in `docs/concept/`.
- **Namen: 100% de vastgelegde namen (Jordi, 17 dec: "Ik probeer zelf de namen ook te onthouden, dus wil die 100% blijven gebruiken vanaf nu"):** enige bron `docs/concept/NAMEN.md`. Gebruik ze in de chat, documenten, SPEC's, makeropdrachten en commits ("Hoatoxin", niet "hoatzin fase 2"); "naam open" elders is verouderd. Een nieuwe of gewijzigde naam eerst in NAMEN.md en de kop van de SPEC, daarna pas elders. De eindsprite in `af/` heet `<naam>.png`.
- **Niet interpreteren (Jordi, 5 nov: "vanaf nu ga je niet meer dingen interpreteren die ik niet zeg"):** geef Jordi's woorden letterlijk door; vul niets in wat hij niet zei (geen eigen kenmerken, geen versmalde of verbrede lezing). Is iets onduidelijk: vragen, niet invullen.
- **Verbeteren, niet meepraten (Jordi, 26 dec: "als ik dingen zeg die niet kloppen verbeter me he", "daar heb ik meer aan dan meepraten"):** klopt iets niet, zeg het dan meteen, met wat er wel klopt en hoe zeker dat is.
- **Autonoom (Jordi, 9 okt en 27 nov: "ga aub werken zonder overal mijn goedkeuring voor te vragen"):** ga zelf door met taken uit `TODO.md` deel 1, van boven naar beneden; alleen eindresultaten en echte ontwerpkeuzes aan Jordi voorleggen.
- **Niet zo snel opgeven (Jordi, 31 dec: "moet je niet lui opgeven na 2 matige pogingen", "noteer in de way of working dat je niet zo zielig snel moet opgeven"):** is een ronde afgekeurd, dan itereren en bijwerken op zijn punten. Niet van aanpak wisselen of een besproken afspraak loslaten.
- **Zo weinig mogelijk moeite, zo veel mogelijk bereiken (Jordi, 9 okt):** hergebruik kaarten, tilesets, scripts en teams; plaatshouders voor intro's en thema's; alleen het riskante testen; dure onderdelen uitstellen en melden.
- **Alle versies tonen (Jordi, 16 dec: "ik merk dat Claude vaak teveel wil aanpassen en die daardoor slechter wordt"; "Vanaf nu ga ik bepalen wat de lat is, jij kan dat niet betrouwbaar"):** toon elke gemaakte versie op één vel (ook wat Claude of een keurder afkeurt) en pas daarna alleen aan wat hij noemt. Niet bij kaarten: daar alleen de nieuwe ronde naast de vorige (Jordi, 30 dec).
- **Goedgekeurd = afblijven:** wat Jordi heeft goedgekeurd, wijzig je niet meer zonder dat hij erom vraagt.
- **Designprincipes** (smaak, spelregels, humor) eerst aan Jordi voorstellen en pas na bevestiging vastleggen. Technische en werkwijzelessen mag je direct opschrijven.
- **Prompts alleen in de Gemini-balie (Jordi, 30 dec: "voortaan allemaal alleen in de app"), nooit in de chat** (rugprompts: in de werkbank); in de chat alleen de naam van de taak. Cries wel in de chat: elke ronde als wav-bestanden.
- **Korte statusberichten**; niet herhalen wat al in de changelog staat.
- **Max. 3–4 agents tegelijk**, met het relevante regel- en lessenbestand in hun opdracht (zie `docs/lessen/AGENTS.md`).

## Regels voor de game
- **De game respecteert de tijd van de speler.** Herhaling, wachttijden, overbodige teksten, ja/nee-vragen en minigames gaan eruit; toffe animaties en transities blijven. Al gedaan: `docs/QOL.md`. Bewust níet: Exp. Share als Key Item, pc in het menu, type-effectiviteit altijd tonen, zwakke encounters ontlopen, uitleg van de laatst-gebruikte-bal-knop, een echte levelcap.
- **Immersie:** alleen dingen die in de wereld kloppen (geen Reshiram-beeld als Reshiram niet in de game zit; bloemen alleen waar het plausibel is). Bij twijfel kort voorleggen.
- **Eén artstijl** voor de hele game: `docs/concept/ARTSTIJL.md`.
- **Geen namen in caps** in teksten (behalve BLEB FLORP, KLUNP, FLOYL, SLUNK, OOUMP).
- **Game en battle sim lopen altijd parallel** (Jordi, 18 dec): alles wat in de game komt, komt ook in de sim.
- **Types, abilities en evoluties altijd uit de repo**, nooit uit het geheugen of van internet: veel soorten zijn herzien.
- **Debugmenu blijft aan** (`DEBUG_OVERWORLD_MENU` en `DEBUG_BATTLE_MENU` in `include/config/debug.h`). Mail en Magikarp-levels niet aanpassen.
- **ROM-ruimte:** ±12,5 MB vrij (31 dec); verdeling in `docs/concept/RUIMTEBEGROTING.md`. Meten: `grep "__rom_end = " pokeemerald.map`, vrij = 0x0A000000 − dat. Bij de 1.0 minstens 512 KB vrij, nooit minder dan 256 KB; meld de ruimte bij elke grote toevoeging zodra we onder 1 MB komen. Kosten per onderdeel: `docs/stand/TECHNIEK.md`.
- **Grenzen:** flags via `FLAG_GROUNDED(n)`, trainer-id's max. 1199, max. 128 kaarten per kaartgroep; nieuwe save-velden alleen achteraan SaveBlock1.

## Bouwen en testen
- Bouwen: `make -j4`, zonder fouten vóór elke push; uitvoer filteren met `make -j4 2>&1 | grep -i error` (`grep "rror:"` mist linkerfouten). Battle sim: `make battlesim -j8`. Bij alleen documenten mag de build over.
- **Geen ROM versturen** tenzij Jordi erom vraagt.
- Emulatortests en screenshots alleen voor wat nieuw of riskant is (warps, scripts, mechanics): `python3 tools/grounded/maptools/testrom.py` (`docs/lessen/TESTEN.md`; emulator draait op `python3.11`). **Alleen op Sielo-kaarten testen (Jordi, 31 dec: "vanaf nu test je alles in fully ungrounded, niet meer in emerald"):** `warp MAP_RUINESTAD, x, y`, niet MAP_TEST_MAP; testmon Mewtwo lv 100 met Dark Pulse/Psychic/Thunderbolt/Ice Beam en alle badges. `data/scripts/debug.inc` nooit committen.
- `make check` (alle tests, ±15 min, in de achtergrond) moet sinds 30 dec **0 FAILED** geven; een rode test is een bug of een bewuste wijziging: dan de test aanpassen, nooit uitzetten. 15 keer ASSUMPTIONS_FAILED is normaal (dingen die niet in onze game zitten).
- Gebruik de bestaande tools in plaats van ze opnieuw te schrijven (`tools/grounded/README.md`).

## Een stuk werk afronden
1. `make -j4` slaagt (als er code of data is gewijzigd).
2. **Changelog:** een nieuwe sectie onderaan `CHANGELOG.md`, `### [v.x.y.z] - ...`. Nu 0.0.x (skelet); daarna 0.8.x tot de laatste fase vóór de beta; 0.9 = die fase; 1.0 = de beta. Het is Jordi's eigen logboek en mag "vervuild" zijn: niet opschonen of herstructureren.
3. **Stand:** de regel in het passende bestand in `docs/stand/` bijwerken (vervangen, niet erachter plakken) en `TODO.md` bijwerken. Alleen de tabel hieronder aanraken als de fase verandert.
4. **Lessen:** nieuwe fouten, feedback en testtrucs zelf toevoegen aan het passende bestand in `docs/lessen/`: kort, één regel per les, verouderde lessen bijwerken of schrappen.
5. Bij verplaatste of nieuwe documenten: `python3 tools/grounded/repo_check.py`.
6. **Klaar = naar `main` (Jordi, 18 dec):** werk op een branch, haal `main` binnen (`git fetch origin main` + merge), merge naar `main` en push, zonder te vragen en zonder PR. Conflicten oplossen en melden; nooit force-pushen.

## Stand in het kort (30 dec)
Fase: concept + skelet; de hele regio staat als beta-wereld in de ROM. Takenlijst: `TODO.md` (deel 1 = Claude zelf, deel 2 = wacht op Jordi).

| Onderdeel | Stand |
|---|---|
| Pokémon | alle 137 nieuwe soorten compleet in de ROM en de sim (stats, moves, cries, Pokédex); dex 569 nummers |
| Sprites | fronts, ruggen en iconen af; frame 2 van 89 soorten opnieuw via Gemini, pas als Jordi het zegt; trainers van Sielo lopen |
| Kaarten | alle plekken beloopbaar, keuringsronde 1 gerepareerd, rest van de keuring is open werk voor Claude |
| Gyms en dungeons | acht gebouwen, zeven speelbare gympuzzels en zeven dungeons in de ROM; wachten op Jordi's oordeel, net als de proef met een eigen vorm (Nevado Pass, Rusty Rails (Spoortunnel)) |
| Muziek | titelthema en battle themes van Mamallpa, Realm Trio, La Banda, trainer en Bleb Florp goedgekeurd; meerdere proeven wachten op Jordi |
| Presentatie | eigen menu's, titelscherm en opening in de ROM; gevechtsachtergronden: 21 in de ROM (Salterra wisselt met de seizoenen), reeks 2 (zestien) wordt getekend |
| Verhaal | richting bekend, uitwerking open |
