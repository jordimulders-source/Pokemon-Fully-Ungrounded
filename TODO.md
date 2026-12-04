# TODO – Pokémon Fully Ungrounded

## Volgende prioriteit: battle simulator (Jordi, 17 dec)
- Jordi: "De volgende prioriteit is een battle simulator maken in de engine met test fights, zodat we alle nieuwe pokemon in actie kunnen zien, hier is nog frame 2 en de backsprite voor nodig en daarnaast stats, movesets etc, aka het leuke werk".
- Stand 17 dec: geen enkele nieuwe soort staat al in de code (geen `SPECIES_*`); fronts en iconen zijn af (137), ruggen alleen batch 01 (8 soorten, `graphics_proef/pakketten/batch_01/af/`), frame 2 deels (`graphics_proef/frame2/`), shiny's wachten.
- **Besluiten (Jordi, 17 dec):** (1) "Dit wordt gewoon een losse rom. We gebruiken de romcode, maar we doen geen overworld. Puur vanuit een menu. Met een aantal pre made teams en de mogelijkheid om zelf teams te maken." (2) "Eerst graphics af" (rug en frame 2 vóór de soorten in de engine komen). (3) Stats/abilities/movesets: "Combinatie van 2 en 3" = Jordi levert zelf en/of geeft per lijn de richting; Claude werkt uit en zet het in de code.
- Techniek: het raamwerk bestaat al (aparte ROM `make battlesim`, zie "Battle sim" hieronder en `docs/battle_sim/BATTLE_SIM.md`); daarop verder bouwen.
- **Volgorde (Jordi, 18 dec):** "Eerst cries, ruggen en dan stats, movesets, abilities etc". De eigen animaties (`ANIM_FU_*`, zit al in de ROM) per soort aanzetten komt daarna ("Dat komt nog").
- **Cries (Jordi, 18 dec):** nieuwe cries (niet bestaande hergebruiken); Jordi: "Ik ben al met 2 bezig" (loopt in een ander gesprek).
- Nodig: soorten in de code (species_info, graphics, kreet-plaatshouder), frame 2, rug, stats, types/abilities, movesets/learnsets, en een manier om test fights te starten.

## Fase 0: skelet (bezig)
1. ~~Fork + repo opruimen~~ (bronbestanden weg, Ungrounded-docs naar `docs/ungrounded/`).
2. ~~Spire, Battle Stadium en Battle Casino eruit~~ (v0.0.2).
3. (deels gedaan in v0.0.3: kaarten/code van Spacetime en Ultra Space; muziek nog, zie docs/concept/STAND_TECHNIEK.md) Overige Ungrounded-content eruit (**behalve Keccles**: transitie, thema, trainer; hij keert terug): Spacetime (+ Area Zero-muziek), Yoshi's Island, Rainbow Road/Bowser Castle, Ultra Space, legendary-/gym-/klasse-intro's en films (tools blijven), overgenomen muziek uit andere games, Battle Frontier/Tents/Trick House.
4. Expansion bijwerken: 1.14.4 → 1.17.1 (proefmerge 22 okt: 192 bestanden met conflicten, waarvan veel in `src/data/graphics/pokemon.h`/`cry_tables.inc` door onze Mega/Gmax-verwijzingen; die kant van upstream nemen en opnieuw toepassen).
5. Nieuwe start: nieuw spel begint in een plaatshouder-startstad (La Paz-achtig) in een eigen kaartgroep; titel "Pokémon Fully Ungrounded".
6. Hele Hoenn-wereld eruit: kaarten, trainers, teams, dialogen, scripts, Battle Frontier/Tents/Trick House (805 `MAP_*`-verwijzingen in de C-code). **Blijven (Jordi, 22 okt):** tilesets en alle assets; Pokémon Center en Mart precies zoals ze zijn (layouts + scripts); een set stock-gebouwen (generieke huis-interieurs, gebouwen in verschillende maten) als bouwstenen; een minimale startkaart + testkaart zodat het opstart.
7. Dex halveren (±400–500 soorten + Zuid-Amerikaanse lijnen, zie `docs/concept/IDEEEN.md`); families uitzetten via de expansion-config.
8. Vanilla-systemen die niet bij de QoL-filosofie passen: contests/Pokéblocks, Berry Blender en andere minigames, secret bases, Mystery Gift/e-Reader, Record Mixing/Union Room (eerst aan Jordi voorleggen).

## Battle sim (raamwerk af, 17 dec; `docs/battle_sim/BATTLE_SIM.md`)
- Volgende stappen staan in BATTLE_SIM.md → "Nog niet" (link-gevechten, formats/clausules, team preview, zoeken in de bouwer, slimmere random sets, statistieken, eigen titel).

## Fase 1: concept
- **Cosmic-type uitwerken** (besloten 12 nov, zie `docs/concept/CONCEPT.md` en `COSMIC.md` voor soorten en moves): welke soorten Cosmic worden (kandidaten van Jordi definitief, 21 nov; Elgyem-lijn puur Cosmic), Cosmic-moves, welke gym of welk E4-lid, Minior in de dex en **Cosmic/Flying** (Jordi, 27 nov; in de code nog Rock/Flying tot TYPE_COSMIC bestaat; geen evolutie, **Minior buffen**, hoe nog te bespreken), Fairy-nerf; daarna in de code (typetabel, icoon, Hidden Power/Gem/berry). Jordi gaat hiermee verder in een nieuw gesprek.
- `docs/concept/CONCEPT.md`: regiokaart, steden, gyms, E4, verhaal, starters (Fighting → Dark → Psychic), dex-lijst, fakemon-lijst.
- Proefronde fakemon-sprites (±5 soorten) om het spritewerk te oefenen.
- **Afronding goedgekeurde frontsprites** (Soulibri, Bandolingo, Coathief, Vigiloot): frame 2, rugsprite, icoon, shiny-palet (skins-regel), naam/data. Coathief daarnaast: A/B-test kleine kleurreparaties (zie `docs/concept/sprites/coathief/SPEC.md`). Frame 2/icoon/shiny bouwen op het goedgekeurde frame 1; de rugsprite is een nieuwe pose (overtrekvel gebruiken).

## Ontwerpen (bron: `docs/concept/POKEMON.md` en `IDEEEN.md`; namen: `docs/concept/NAMEN.md`)
Af en van de lijst (met namen): o.a. Flytron → Buzzquito, Rufflet (regional) → Harpiary, vuurwerk-, spooktrein- en Inca-vogellijn, Stinkling → Hoatoxin (originele Poison-lijn), Stellet → Supernyx → Singulord (2e pseudo, Dragon/Cosmic), Tillegs → Harvestilt (early route bug), Sputnot → Orbiwatch → Cosmodome (pseudo), Grainglass → Brainglass → Mainglass, Pecklith → Terroraxe, Glyptot → Glyptitan, Pacha-kwartet (Kunturay, Pumakay, Yakuray, Mamallpa), Sunova; regional: Oricorio-dansen, onderwater-Oddish-lijn, Poliwag-lijn (Ice/Poison), Mr. Mime → Mr. Prime, gaucho-Lotad-lijn.
- **Nieuwe evoluties:** Kecleon → leguaan (Galápagos), Flamigo-evolutie. (Pinsir → tor/kaiju gestopt, 23 nov; zie `docs/concept/sprites/pinsir_evo/SPEC.md`.)
- **Regional forms:** Tiwanaku-Golett/Golurk, Venomoth-vuurvlieg (Electric/Fire), Heliamphora-Bellsprout-lijn, Combee als carpenter bee, Yanma/Yanmega Dragon, yareta/Copiapoa (Rock-Cacnea?), Spheal/Sealeo + zeeleeuw-eindvorm (neiging), Natu/Xatu Nazca-kolibrie (genomineerd), Galápagos-vormen.
- **Nieuwe Pokémon:** Rock/Water-lijn fontein ↔ gargoyle (Jordi, 16 nov; richting open, uitwerking niet forceren), Nazca-astronaut, Golofa-kever, aardappel/maïs-lijn, guácharo, rode oeakari + witgezichtsaki, capibara, Norowara en Kyonpan.
- **Regionale fossielen:** Glyptot/Glyptitan eigen ability (later); besluiten in `IDEEEN.md` → "Regionale fossielen".
- **Dragon (Jordi, 27 nov):** "eigenlijk blijft alleen dragon echt achter, dus dat is nog huiswerk voor mij, maar dat ga ik pas doen als ik een goed idee heb" (telling per lijn in `docs/concept/DEX_IN_ROM.md`). Early route insect: "komt misschien nog later".
- **Brainstorm:** evoluties voor Shuckle, Ninjask, Sableye, Mawile, Manectric, Absol, Glalie; regionale Tropius; nog een Mr. Mime-vorm.
- Geschrapt (Jordi, 23 nov): vicuña → guanaco, carnavalspauw; Fire/Water-Pokémon is gedaan (onderwater-Oddish-lijn). Geschrapt (Jordi, 20 nov): regionale vogel die eindigt als condor, Lanturn-evolutie, brandweerhond-Growlithe, opossum (verwerkt in Abra).

## Sprites opknappen (Jordi, 24 nov)
- "dundragoon doet dat het beste van alle sprites die we gemaakt hebben, princadee en zapacha ook, zijn helaas nog wel wat meer sprites waar we het niet goed gedaan hebben en die mogelijk verbeterd moeten worden, maar dat is voor een ander moment." Jordi: "skinguin is trouwens ook uitstekend, die 4 lijken het meest alsof ze uit een pokemon game komen". Maatstaf: Dundragoon, Princadee, Zapacha, Skinguin + echte Gen 3 (`anim_front_gba.png`). Ook de Bibarel-evolutie (r19) gaat mee; regels uit `sprites/bibarel_evo/stijl_gen123/STUDIE_BESTE4.md` (alleen overgangen en lijntinten, palet en lijnposities blijven).
