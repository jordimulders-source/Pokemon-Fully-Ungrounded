# Battle sim (17 dec, afgerond 22 dec)

Jordi, 17 dec: "Ga het raamwerk voor een battle Sim bouwen. Beetje pokemon showdown achtig, maar volledig vanuit de emerald engine. Dit wordt een aparte rom, maar de data van de pokemon, battle engine etc is altijd volledig gelijk aan de main game."

## Hoe het gelijk blijft aan de hoofdgame
- **Eén bron, twee ROM's.** `make -j8` bouwt de game (`pokeemerald.gba`), `make battlesim -j8` bouwt de sim (`pokeemerald-sim.gba`) uit precies dezelfde bestanden. Soorten, moves, abilities, items, typetabel, AI en gevechtsmotor zijn dus per definitie gelijk; elke wijziging aan de game zit bij de volgende `make battlesim` ook in de sim.
- De sim-build krijgt `-DBATTLE_SIM=1` en een eigen objectmap (`build/emerald-sim`), zodat beide builds elkaar niet overschrijven. `make tidysim` ruimt alleen de sim op.
- **Alles wat alleen de sim doet staat in `src/battle_sim.c`** (in de hoofdgame-build is dat bestand leeg op twee stubs na) en in kleine haakjes, allemaal met `BATTLE_SIM`:
  - `src/main_menu.c` (`CB2_InitMainMenu`): na het titelscherm naar het sim-menu i.p.v. het hoofdmenu.
  - `src/title_screen.c`: geen Quickstart (SELECT) in de sim.
  - `src/debug.c` (`GetDebugAiTrainer`): de tegenstander van de sim. De sim gebruikt de debug-gevechtsroute (`gIsDebugBattle`), die de trainergegevens en AI-vlaggen al uit één struct haalt. **Daarom moet `DEBUG_OVERWORLD_MENU` aan blijven** (staat al vast in CLAUDE.md).
  - `src/battle_script_commands.c` (`BattleTypeAllowsExp`): in de sim geen EXP (teams blijven zoals gebouwd, geen evoluties na een gevecht).
  - `src/battle_ai_main.c` (`BattleAI_SetupFlags`): de sim slaat de verkorte debug-route over; die gaf de AI geen doubles-logica en geen voorspelling.
  - `src/battle_main.c`, `src/battle_message.c`: opgeven met Run ("Give up this battle?"), ook in doubles.
  - `src/battle_controllers.c`: `gBattleSimAutoplay`, de AI speelt ook jouw kant (alleen voor de testscripts).
- Een gevecht in de sim is een gewoon engine-trainergevecht (`BATTLE_TYPE_TRAINER`, eventueel `BATTLE_TYPE_DOUBLE`), gestart met `CB2_InitBattle`. Er zit geen eigen gevechtscode in de sim.

## Wat er nu in zit
- **Hoofdmenu:** Random Singles, Random Doubles, Team Singles, Team Doubles, Play again (zelfde opzet nog eens; random teams zijn nieuw), Team Builder, Level (As built / 50 / 100, met links/rechts), AI (Smart / Smart+Predict / Basic), Save. Rechts een infovak; na een gevecht staat er "Last battle: won/lost/draw/forfeited". Run in een gevecht = opgeven.
- **Random teams:** 6 verschillende soorten uit alle eindvormen in de ROM (zonder restricted legendaries en mythicals), willekeurige ability en nature, item uit een lijst van 12 competitieve items, 84 EV's per stat, IV's 31, moves uit de eigen leerset met minstens twee STAB-aanvallen (kracht ≥ 60). Zoals Showdown Random Battles, maar eenvoudiger.
- **Team Builder:** 6 teams van 6. Team n staat in **pc-box n** (de pc wordt in de sim verder niet gebruikt), dus opslaan gaat met de gewone save en er is geen nieuwe save-data nodig. Per Pokémon: soort (alle soorten in de ROM, zonder Mega/Gmax/Totem/gevechtsvormen; regionale en blijvende vormen zoals DJ Rotom en de Oricorio-dansen wel), level, item (alle houdbare items met een effect), ability, nature (met +/- stat), 4 moves (alleen wat hij kan leren: level-up, tutor/TM, egg, ook via voorevoluties), EV's (per stat, max 252/510; L/R = 0 of max), IV's, shiny. Rechts de frontsprite, types en BST; bij moves type, categorie, kracht en accuracy; bij EV/IV de berekende stats.
- **Ungrounded-teams als tegenstander** (Jordi, 17 dec: "En als mogelijke teams om tegen te vechten, voeg teams toe uit Ungrounded"; keuze: de Battle Stadium-pool). Bij Team Singles/Doubles staan na "Random team" en je eigen teams: "Random Ungrounded" en de 93 trainers (de 20 van de evil teams zijn eruit, ook Galactic en N, Jordi, 23 dec) uit `docs/ungrounded/STADIUM_TEAMS.md`, met hun volledige Ungrounded-team, naam en (als die nog in de ROM zit) foto; anders een Cooltrainer van het juiste geslacht.
  - Jordi, 23 dec (bij het weghalen van de evil teams): "Al die teams zijn sws placeholders".
  - Soorten die niet meer in de ROM zitten worden vervangen (Jordi: "Vervangen door een vergelijkbare pokemon, indien mogelijk. Het is puur voor battle tests, dus het hoeft niet super perfect te zijn"): zelfde types, BST zo dicht mogelijk, liefst een eindvorm, geen dubbele. Moves, item, nature, EV/IV blijven; een ability die de nieuwe soort niet heeft wordt de standaard-ability. In het infovak staat een `+` voor een vervangen soort.
  - Bron: `src/data/battle_sim/ungrounded.party` (eenmalig geknipt uit `projectgrounded`, met `tools/grounded/battle_sim_teams.py <oude trainers.party>`). De C-header `ungrounded_teams.h` maakt de Makefile bij elke build opnieuw (niet in git), met types/BST van de huidige soortdata.
- **Types en moves volgen altijd de game** (Jordi, 17 dec: "Als van bestaande pokemon het type naar cosmic is veranderd wordt het dus ook cosmic, zelfde voor moves"): de sim leest alles uit dezelfde data; ook de vervangingshints worden bij elke build opnieuw uit de huidige `species_info` gehaald.
- **Showcase-teams** (22 dec): 29 kant-en-klare themateams (17 singles, 12 doubles), voor jezelf, als tegenstander en om in de bouwer te laden en aan te passen. Lijst: `SHOWCASE_TEAMS.md`.
- **Typeblokjes** (Jordi, 17 dec): types in het infovak als de gekleurde blokjes uit de game-menu's (sprites van het summary-scherm), niet als tekst.
- **Gevecht:** tegenstander = willekeurige Cooltrainer met een naam uit een lijstje, AI volgens de instelling. Alle badges staan aan (geen gehoorzaamheidsproblemen), battle style staat op SET.
- Eigen save: de sim-ROM heeft een eigen `.sav` (andere bestandsnaam), los van de game.

## Bediening
- D-pad: kiezen. A: openen/kiezen. B: terug. Links/rechts: waarde aanpassen (level, ability, nature, shiny, EV/IV, en Level/AI in het hoofdmenu). L/R: in lange lijsten een pagina verder; in de editor level ±10, bij EV/IV naar 0 of max.

## Nog niet (volgende stappen, zie TODO.md → Battle sim)
1. Link-gevechten tegen een andere speler (Showdown-gevoel: PvP). De engine kan link battles; de sim moet dan beide teams via de kabel uitwisselen.
2. Tegenstander kiezen uit trainers van Fully Ungrounded zelf (gyms, E4) zodra die er zijn.
3. Formats/clausules: Sleep/Species/Item clause, Little Cup (lv 5), Monotype, Doubles-regels; teamvoorvertoning (team preview) en 3 of 4 uit 6 kiezen (VGC).
4. Teambouwer: zoeken op naam/type, sorteren op dexnummer, gender, Tera-type (als de gimmick in de game komt), Hidden Power-type, teams kopiëren/hernoemen, import/export als tekst.
5. Random teams slimmer: rollen per soort (sets), levels per sterkte zoals Showdown.
6. Uitslagen/statistieken bijhouden (gewonnen/verloren per team).
7. Eigen titelscherm/naam en muziek voor de sim (nu: gewone titel, menu met `MUS_B_FRONTIER`).

## Bouwen en testen
- `make battlesim -j8 2>&1 | grep -i error` → `pokeemerald-sim.gba`.
- Eerste start: titelscherm → A/START → sim-menu (een lege save wordt automatisch klaargezet).
- `python3 tools/grounded/battle_sim_check.py`: zijn alle showcase-sets nog geldig (soort, ability, moves, EV's, items)? Draaien na een wijziging in learnsets of abilities. Met soortnamen erachter: wat kan die soort leren.
- `python3.11 tools/grounded/battle_sim_autotest.py <uitvoermap>`: de AI vecht tegen zichzelf met alle showcase-teams (±75 s); `--ungrounded` voor de 93 Ungrounded-teams, `--traag` met move-animaties. Meldt vastlopers en crashschermen met screenshot. Ook handig om de gevechtsmotor van de game zelf te testen.
- `python3.11 tools/grounded/battle_sim_animtest.py`: speelt alle eigen moves af in doubles en telt de sprites (max. 64); `--alles` voor alle 990 moves (±100 s).
