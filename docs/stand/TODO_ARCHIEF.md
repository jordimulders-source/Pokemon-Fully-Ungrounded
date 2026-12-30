# Archief: afgeronde of vervallen onderdelen van TODO.md

> Naslag, letterlijk verplaatst op 30 dec. Niet meer als takenlijst gebruiken; de actuele lijst is `TODO.md`.

## Volgende prioriteit: battle simulator (Jordi, 17 dec)
- Jordi: "De volgende prioriteit is een battle simulator maken in de engine met test fights, zodat we alle nieuwe pokemon in actie kunnen zien, hier is nog frame 2 en de backsprite voor nodig en daarnaast stats, movesets etc, aka het leuke werk".
- Stand 17 dec: geen enkele nieuwe soort staat al in de code (geen `SPECIES_*`); fronts en iconen zijn af (137), ruggen alleen batch 01 (8 soorten, `graphics_proef/pakketten/batch_01/af/`), frame 2 deels (`graphics_proef/frame2/`), shiny's wachten.
- **Besluiten (Jordi, 17 dec):** (1) "Dit wordt gewoon een losse rom. We gebruiken de romcode, maar we doen geen overworld. Puur vanuit een menu. Met een aantal pre made teams en de mogelijkheid om zelf teams te maken." (2) "Eerst graphics af" (rug en frame 2 vóór de soorten in de engine komen). (3) Stats/abilities/movesets: "Combinatie van 2 en 3" = Jordi levert zelf en/of geeft per lijn de richting; Claude werkt uit en zet het in de code.
- Techniek: het raamwerk bestaat al (aparte ROM `make battlesim`, zie "Battle sim" hieronder en `docs/battle_sim/BATTLE_SIM.md`); daarop verder bouwen.
- **Volgorde (Jordi, 18 dec):** "Eerst cries, ruggen en dan stats, movesets, abilities etc". De eigen animaties (`ANIM_FU_*`, zit al in de ROM) per soort aanzetten komt daarna ("Dat komt nog").
- **Cries:** alle af (Jordi, 19 dec: "alle cries af"); nog in de ROM zetten zodra Jordi dat zegt.
- Nodig: soorten in de code (species_info, graphics, kreet-plaatshouder), frame 2, rug, stats, types/abilities, movesets/learnsets, en een manier om test fights te starten.

## Fase 0: skelet (bezig)
1. ~~Fork + repo opruimen~~ (bronbestanden weg, Ungrounded-docs naar `docs/ungrounded/`).
2. ~~Spire, Battle Stadium en Battle Casino eruit~~ (v0.0.2).
3. (deels gedaan in v0.0.3: kaarten/code van Spacetime en Ultra Space; muziek nog, zie docs/concept/STAND_TECHNIEK.md) Overige Ungrounded-content eruit (**behalve Keccles**: transitie, thema, trainer; hij keert terug): Spacetime (+ Area Zero-muziek), Yoshi's Island, Rainbow Road/Bowser Castle, Ultra Space, legendary-/gym-/klasse-intro's en films (tools blijven), overgenomen muziek uit andere games, Battle Frontier/Tents/Trick House.
4. Expansion bijwerken: 1.14.4 → 1.17.1 (proefmerge 22 okt: 192 bestanden met conflicten, waarvan veel in `src/data/graphics/pokemon.h`/`cry_tables.inc` door onze Mega/Gmax-verwijzingen; die kant van upstream nemen en opnieuw toepassen).
5. Nieuwe start: nieuw spel begint in een plaatshouder-startstad (La Paz-achtig) in een eigen kaartgroep; titel "Pokémon Fully Ungrounded".
6. Hoenn eruit: **gedaan** (stap 1-8, 25 dec). Open keuzes voor Jordi: `docs/concept/PLAN_HOENN_ERUIT.md` bovenaan.
7. Dex halveren (±400–500 soorten + Zuid-Amerikaanse lijnen, zie `docs/concept/IDEEEN.md`); families uitzetten via de expansion-config.

## Battle sim (af, 22 dec; `docs/battle_sim/BATTLE_SIM.md`)
- Volgende stappen staan in BATTLE_SIM.md → "Nog niet" (link-gevechten, formats/clausules, team preview, zoeken in de bouwer, slimmere random sets, statistieken, eigen titel).

## Fase 1: concept
- **Cosmic-type uitwerken** (besloten 12 nov; soorten, moves en besluiten in `docs/concept/COSMIC.md`): type, typetabel, iconen, soorten, moves, Gem/Plate, Arceus-Cosmic en Datol Berry zitten in de code (v0.0.1155). Nog open: nieuwe Cosmic-moves ontwerpen (fase moves); Cosmic wordt gym 8 (besloten 9 dec, `CONCEPT.md`), team nog maken.
- `docs/concept/CONCEPT.md`: regiokaart, steden, gyms, E4, verhaal, starters (Fighting → Dark → Psychic), dex-lijst, fakemon-lijst.
- Proefronde fakemon-sprites (±5 soorten) om het spritewerk te oefenen.
- **Afronding goedgekeurde frontsprites** (Soulibri, Bandolingo, Coathief, Vigiloot): frame 2, rugsprite, icoon, shiny-palet (skins-regel), naam/data. Coathief daarnaast: A/B-test kleine kleurreparaties (zie `docs/concept/sprites/coathief/SPEC.md`). Frame 2/icoon/shiny bouwen op het goedgekeurde frame 1; de rugsprite is een nieuwe pose (overtrekvel gebruiken).
