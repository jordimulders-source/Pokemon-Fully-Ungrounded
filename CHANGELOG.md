# Changelog – Pokémon Fully Ungrounded

De changelog van Pokémon Ungrounded staat in `docs/ungrounded/CHANGELOG_UNGROUNDED.md` (inclusief alle Pokémon-revisies, die in dit project gelden).

### [v0.0.1] - Fork van Pokémon Ungrounded
- Nieuwe repo `Pokemon-Fully-Ungrounded` met de volledige geschiedenis van Ungrounded (basis: `claude/dazzling-babbage-ud6oxr`, 22 okt) en daarmee van pokeemerald-expansion 1.14.4.
- Opgeruimd: 72 bronbestanden in de hoofdmap (mp3's, zips, gsf-rips, losse plaatjes en MIDI's); 35 plannings-/ontwerpdocumenten van Ungrounded naar `docs/ungrounded/`.
- Nieuw: `docs/concept/IDEEEN.md` (brainstorm), `TODO.md` (fases van het skelet), CLAUDE.md bijgewerkt voor het nieuwe project.

### [v0.0.2] - Spire, Battle Stadium en Battle Casino eruit; concept en regiokaart
- **Verwijderd:** The Spire (code, kaart, graphics, save-blok, alle gevechtshooks), het Battle Stadium (72 Stadium-trainers, 130 partners, 49 ongebruikte trainerfoto's, kaarten, slides) en het Battle Casino (kaart, specials, flags). Gewone gevechten werken zoals voorheen; gimmicks blijven uit. `VAR_STADIUM_STATE`/`VAR_CASINO_BETS` zijn weer vrij (`VAR_UNUSED_0x40B8`/`0x40BB`). ROM: 492 KB → 814 KB vrij.
- Bewust blijven staan: 7 ongebruikte Kanto/N-overworldsprites (hernummeren is riskant), Stadium-trainerklassen, de trainerfoto-generatoren (maken ook nog gebruikte foto's), de Frontier-kaarten (gaan mee met Hoenn).
- **Concept:** `docs/concept/CONCEPT.md` (besloten: starters Fighting → Dark → Psychic, gym 1 Ground in Uyuni, gym 2 Ice, gymtypes en E4, Inca-trio + Pachamama, toon) en `docs/concept/IDEEEN.md`.
- **Regiokaart, schets 1:** `docs/concept/regiokaart_namen.png`, met `tools/concept/regiokaart.py` in de stijl van de Emerald-kaart (kleuren en stadsiconen uit `graphics/pokenav/region_map`).

### [v0.0.3] - Spacetime en Ultra Space eruit (deel 1); concept, sprites en tilesets
- **Verwijderd:** de kaartgroepen Spacetime en Ultra Space (66 kaarten, 63 layouts, 65 tilesets), Azure Flute, Gen 1-GHOST, Ultra-portalen, 71 trainers (o.a. Shy Guy), 18 trainerfoto's, Yoshi/Calyrex-partners, 33 overworld-sprites, de Wario/Boo/Shy Guy-transities. Keccles blijft. ROM: 814 KB → 1,94 MB vrij. Muziek van die gebieden staat er nog (zie `docs/concept/STAND_TECHNIEK.md`).
- **Concept:** opgesplitst in CONCEPT/REGIO/VERHAAL/POKEMON/MUZIEK; dex-selectie voorlopig af (±441 soorten); gymlocaties; protagonist, Keccles als compagnon.
- **Sprites:** starters fase 1, rondes 1–4 (`docs/concept/sprites/`), spriteplan met Pokémon-design-sectie.
- **Tilesets:** assetbibliotheek (`tilesets/`), Andes-primary, La Paz en altiplano ronde 2, `TILESET_PLAN.md`.

### [v0.0.4] - Alle Ungrounded-muziek eruit; concept aangevuld
- **Verwijderd:** alle eigen muziek van Ungrounded (songs 610–725: eigen composities, covers, gym-/legendary-/personagethema's, alle remixes, nachtversies, YI/MKSC/WL4-rips, Area Zero, Poké Tower-remix), 143 voicegroups, 490 samples, 72 generatorscripts. Alleen de vanilla-/FRLG-muziek en **Battle! Keccles** (nu song 610) blijven; HQ-mixer blijft. Legendaries vechten op vanilla-muziek (Rayquaza, Regi, Mew, Mewtwo, Deoxys, beasts, overige `MUS_RG_VS_LEGEND`). ROM: 1,94 MB → 7,42 MB vrij.
- **Concept:** de OST wordt grotendeels nieuw; Quaxly-lijn in de dex (444 soorten); Kecleon vast in de dex; legendaries voorlopig alleen Mew, Mewtwo, Zarude; regional forms: Lotad (reuzenwaterlelie, stapstenen), Yanma (Dragon), Natu/Xatu (nominatie, Nazca-kolibrie); fakemon: mug (Poison/Electric), Flamigo-evolutie, pauw/zonneral met carnavalsinspiratie; Laguna Colorada en Isla Incahuasi komen in de game.

### [v0.0.5] - Intro's en films eruit; concept aangevuld
- **Verwijderd:** alle legendary-intro's, de gym-, rivaal- en personage-intro's en films (Steven, Wally, Colress, SickBlik e.d.), de soort-intro's (Pikachu, Magikarp, Psyduck, Koffing, Zangoose, Seviper, Zarude), de route-transities per gebied, 37 generatorscripts, 335 transitiegraphics en de bouwscripts van Spacetime/Ultra Space/YI/Glimwood/Chargestone/Coronet/Hall of Origin/lakes/National Park. Legendaries vallen terug op vanilla-transities (Groudon/Kyogre/Rayquaza/Regi's eigen, de rest Blur). **Blijven:** de klasse-intro's, alles van Keccles, de zee-/onderwatertransitie, alle tilesets en graphics-bronnen. ROM: 7,42 MB → 9,30 MB vrij.
- **Plan:** `docs/concept/PLAN_HOENN_ERUIT.md` (hele Hoenn-wereld eruit in 9 stappen).
- **Concept:** DJ Rotom (Electric/Steel, inspiratie in `docs/concept/sprites/dj_rotom/`), Cuyby (originele Normal-cavialijn), Carbink terug (carbunclo), ideeën: ruïne-Pokémon (Rock/Ghost of Rock/Psychic), jaguar, cactusopties (zuilcactus, regional forms van Cacnea/Maractus).

### [v0.0.6] - De Hoenn-wereld eruit (stap 1–6); concept: routes, dungeons, mythologie, gymlevels
- **Skelet:** nieuwe kaartgroep `gMapGroup_FullyUngrounded` (bouwscript `tools/grounded/maptools/skelet_maps.py`, bewaarlijst `skelet_keep.py`): StartTown (plaatshouder, kopie van Oldale), Pokémon Center 1F/2F en Mart (precies zoals ze waren), zeven stock-interieurs, en een TestMap (Route 102 met wilde Pokémon, water, bessenbomen, Keccles, PC). Nieuw spel start in StartTown; uitwitten naar het Pokémon Center. Debug Zone warp bijgewerkt.
- **Weg:** 648 kaarten, 542 layouts (12 blijven), 22 heal locations, alle wilde tabellen behalve de TestMap, 1036 trainerteams (behalve Keccles en wat algemene scripts nog nodig hebben: Burglars, Gabby & Ty, Phillip, SickBlik), rematchtabel en Match Call als plaatshouder. Tilesets en graphics blijven. Een overgangsheader (`include/constants/map_compat.h` + stubs) houdt de oude C-code bouwbaar tot stap 7. ROM: 9,30 MB → 11,32 MB vrij.
- **Let op:** oude saves en savestates werken niet meer (nieuw spel nodig). Testen: `warp MAP_TEST_MAP, x, y`.
- **Concept:** gymvolgorde en -plekken akkoord (Ice in de Cordillera Real), Fly na gym 4, routes per segment (`ROUTEPLAN.md`), originele dungeons (`DUNGEONS.md`), mythologie (`MYTHOLOGIE.md`), Titicaca met verzonken stad, Inca Trail als Victory Road, Galápagos (vangen zonder gevecht), Mew-dungeon in Guyana, Zarude diep in de jungle, legendary-plekken rond het startgebied, gymlevels 18–75 en League 80–90.

### [v0.0.7] - Pokémon buiten de dex eruit; starters ronde 5; 100 fakemon-pitches
- **Verwijderd uit de ROM:** 326 families (212 uit categorie C, 114 legendaries/mythicals/Ultra Beasts/paradoxen) en alle Mega-, Gmax-, Ultra Burst-, Tera- en Primal-vormen, plus 51 losse vormen (o.a. niet-gekozen regionale vormen, totems, Tyrogue/Hitmonlee/Hitmonchan; gewone Meowth/Persian en Grimer/Muk: Galar-Meowth en Hoenn-Grimer zijn de basisvorm). Behouden: 440 dexnummers / 582 soortconstanten, met Mew, Mewtwo en Zarude. Kreten 8,39 → 3,71 MB, Pokémon-data 4,58 → 2,17 MB. ROM: 11,32 MB → 18,5 MB vrij. Bronbestanden blijven in de repo; terughalen = één schakelaar. Lijst: `docs/concept/DEX_IN_ROM.md`.
- Starterkeuze is tijdelijk Bramblin/Charcadet/Quaxly; testmon in CLAUDE.md is nu Mewtwo.
- **Sprites:** starters ronde 5 (nachtaap: lijf ronde 4 + nieuwe ogen; olinguito: met de hand per pixel, Hoenn-starterformaat).
- **Concept:** `FAKEMON_PITCH.md` (100 pitches), Spaceworld-ontwerpen (Norowara, Kyonpan vrijwel zeker; Raitora als jaguar), gymlevels, routeplan.

### [v0.0.8] - Eerste Fully Ungrounded-muziek, regiokaart 3, sprites Cuyby en DJ Rotom
- **Muziek:** gedeelde Zuid-Amerikaanse instrumentenset (`tools/grounded/fu_samples.py`, 39 samples in `sound/direct_sound_samples/fu/`, voicegroup `fu`): charango, quena, zampoña, accordeon, trombone, nylongitaar, cuíca, 808-bas, supersaw, en slagwerk (dembow, bombo, cajón, bongó, conga's, güiro, shaker, claves, caixa, surdo, tamborim, agogô, apito). Zes originele schetsen als songs 611–616 (`tools/grounded/fu_themes.py`): instrumentendemo, altiplano-route, wild gevecht (Andes), La Paz, reggaeton-bende, samba; nog niet aan kaarten gekoppeld. Previews in `docs/concept/muziek/previews/`. Kosten ±205 KB.
- **Regiokaart variant 3** (`tools/concept/regiokaart3.py`, `docs/concept/regiokaart3_namen.png`): alle gyms, hoofdpad volgens het routeplan, spoor Uyuni–Oruro–La Paz, legenda met plekken zonder icoon. Variant 2 blijft de basis tot Jordi kiest.
- **Sprites:** alpaca ronde 5; Cuyby ronde 1 (A: kuif/rozet, B: Andesmuts); DJ Rotom ronde 1. Overzichten in `docs/concept/sprites/starters_fase1_ronde5.png` en `cuyby_djrotom_ronde1.png`.
- ROM: 18,32 MB vrij.

### [v0.0.9] - Hoenn-code opgeruimd (stap 7)
- 24 systemen opgeruimd (zie `docs/concept/PLAN_HOENN_ERUIT.md`, "Stand (23 okt)"): Pokémon Center wordt aan de layout herkend (healen, saven, uitwitten werken in elke nieuwe stad), Hoenn-specials en hun scripts weg (o.a. truck-intro, SS Tidal, kabelbaan, gympuzzels, braille, Mirage Tower, Regi-stippen, Faraway Island, post-game-rivaal), roamers zonder routes, Fly alleen naar StartTown, Pokédex-gebiedsscherm op kaarttype. Mechanieken zonder plek slapen tot de nieuwe regio (Forces, Enamorus, Burglar, draaihekken, Safari Zone, volgerberichten).
- Evoluties op een plek (Magnezone, Vikavolt, Leafeon, Glaceon, Crabominable) tijdelijk alleen met hun steen; Alolan Exeggutor tijdelijk op level-up met een Dragon-type in het team (open in POKEMON.md).
- Mom staat in het stock-huis (TwoStory) met haar standaardtekst, healen en PokéNav-registratie.
- Overgangslaag: 233 → 64 kaarten, 651 → 592 stubs; de rest hoort bij stap 8 (Frontier, Union Room, Contests, Secret Bases, Trainer Hill; inventaris met ROM-kosten in het plan). ROM: 18,38 MB vrij.

### [v0.0.10] - pokeemerald-expansion 1.14.4 → 1.17.1
- **Upstream-merge naar expansion 1.17.1** (TODO-stap 4). Nieuwe gevechtsmotor (cancelers, opgesplitste moveend, `battle_move_resolution.c`, volatiles in `gBattleMons[].volatiles`, statwijzigingen via een wachtrij; macro `queuestatchange` toegevoegd). Alle eigen moves/abilities/scripts omgezet of opnieuw geschreven (o.a. Kelp, Innard Punch, Overkill, Lure Light, Flash, Eye Spots, Super Splash, Totem Gaze/Burrow Maze, Weather Report, Pack Howl; Acid Rain en Pollen Haze als `EFFECT_WEATHER`). Spicy Spray en Eelevate gebruiken nu de upstream-versie (zelfde effect); Aura Guard blijft de onze.
- Zes regressies gerepareerd (Life Buoy, Wind Chime, Primeval Ward, Tusk Tumble, Venom Dust/Beaver Dam, Acid Rain/Pollen Haze-type). Eigen tests: 223 PASS, 0 FAIL (was 217/2 + 4 timeouts).
- Niet meegekomen: het nieuwe debug-geef-Pokémon-menu van upstream; kleurvarianten voor Frontier-tegenstanders.
- FRLG-code zit nu in upstream en kost ±0,4 MB (Kanto-regiokaart, Trainer Tower, Seagallop e.d.): kan weg bij stap 8/9. ROM: 17,86 MB vrij.
- Details en lessen: `docs/concept/STAND_TECHNIEK.md` (stap 4), `docs/lessen/AGENTS.md`.

### [v0.0.11] - Spriterondes starters en Cuyby-evolutie (Dragonfly Cave-lessen)
- Spritinglessen uit de Dragonfly Cave-gidsen toegepast; `docs/lessen/SPRITING.md` kreeg een verplichte checklist (§0: diagonale pose, ledematen tellen, geen rechte lijnen, ogen, silhouet, formaat, dynamische pose).
- **Nachtaap ronde 10: goedgekeurd (voor nu).** Feller violet, lichter gezicht, neutrale "uncanny schattige" blik, Nazca-spiraal los van het oor, pruim-pupillen.
- Olinguito ronde 10–11 (klauwen, ogen diagonaal, buikcirkel weg); ronde 12 loopt (mond, klauwen, kleinere poten, dynamischer pose).
- Alpaca ronde 10 afgekeurd (geen alpaca, te groot); ronde 11 from scratch loopt (één vachtkleur, handschoenen met Andes-breikleuren).
- Cuyby-evolutie ronde 2 (vacht i.p.v. gras, mooi shading/kleur); ronde 3 loopt (diagonaal, pluiziger, onverzorgd, referentiefoto's langhaarcavia).
- Les: verzonnen kleurvlakken mogen, als ze werken (`FAKEMON_DESIGN.md`).

### [v0.0.12] - Cuychu goedgekeurd, alpaca en olinguito verder
- **Cuychu** (evolutie van Cuyby, naam: cuy + ichu): sprite ronde 4 goedgekeurd. Keuring tegen 14 Gen 3-sprites (`cuyby_evo/ronde3/KEURING.md`); snuit kleiner, pony over de bles.
- Alpaca ronde 12 (kop omgebouwd, "Chernobyl") afgekeurd; ronde 13 = kop ronde 11 + kleuring/lijf ronde 12, vuisten weer op de grond. Bijna klaar; hint naar de evoluties nog te kiezen.
- Olinguito ronde 12–14 (mond, klauwen, 3/4-constructie, romp naar Mightyena); lijf bleef onnatuurlijk, ronde 15 tekent het over op het lijf van een echte Gen 3-viervoeter.

### [v0.0.13] - Alpaca goedgekeurd
- **Alpaca ronde 15 goedgekeurd:** kop ronde 11, kleuring/lijf ronde 12, vuisten op de grond, zwart oog met glans, vlechtkwastjes met rood knoopje en een aguayo-band in de halswol als hint naar fase 2 (kragen) en fase 3 (vlechten, manta). Neusstreep op verzoek weggehaald.
- Olinguito ronde 15 (lijf over Poochyena als skelet) voorlopig goed; onafhankelijke keuring volgt.
- Showcase-vel Cuyby + Cuychu (`docs/concept/sprites/showcase/`).

### [v0.0.14] - Alpaca klaar, olinguito ronde 16, vaste fakemon-werkwijze
- **Alpaca (fase 1) klaar** na onafhankelijke keuring: open randen dicht, achterpoten los, linkervoorpoot smaller; staartje omhoog gehouden (Jordi: leuker dan het lage, "dan maar minder immersie").
- **Olinguito ronde 16:** ronde kop, grotere ronde oren, masker met twee lobben en golvende rand, amandelogen met donker bovenlid, taps toelopende haakstaart. Palet blijft donker (Dark-type). Masker en oren: "uitstekende verbeteringen" (Jordi).
- **Vaste werkwijze per fakemon** (bovenaan `docs/lessen/FAKEMON_DESIGN.md`): ontwerp → silhouet op echt skelet → sprite + checklist → onafhankelijke keuring vóór Jordi → alleen benoemde reparaties; doel ≤ ±5 rondes.

### [v0.0.15] - Vormstudie en fakemon-checklist
- Studie van alle 1024 front-sprites (386 Gen 3 + 638 Gen 4–9) op vorm, pose en verhoudingen: `docs/lessen/vormstudie/` (STUDIE.md met 25 verbanden en 15 posetypes, contactvellen, metingen).
- `docs/lessen/FAKEMON_CHECKLIST.md`: 30 toetsbare punten (harde eisen/richtlijnen) + sjabloon "Pose kiezen" en mini-sjablonen per bouwtype; verplicht in `SPRITE_OPDRACHT.md`.
- `SPRITE_OPDRACHT.md` (vaste opdracht voor elke sprite-agent) en per Pokémon een `AFGEKEURD.md` (olinguito) tegen het herhalen van afgekeurde wijzigingen.
- Olinguito: rondes 17 en 19 afgekeurd; Galar-Linoone als leidraad; stap-voor-stap (kop → achterpoot → klauwen).

### [v0.0.16] - Checklist toegepast op de goedgekeurde sprites, kolibrie gestart
- Alle keuringspunten toegepast; Jordi koos: Cuyby ronde 4 (ronde 5 afgekeurd: voet in het lijf), Cuychu ronde 6 (pluk + diepere inkepingen + kussen weg), nachtaap ronde 12 met kleinere spiraal (950 px), alpaca ronde 17 met schuine hals en grotere kop.
- Olinguito: stap 1b (gezicht naar Galar-Linoone), ronde 20–21b (masker, hak, Sandslash-klauwen, dikke poten); ronde 22 loopt (poten zoals Linoone, diagonaal lopen).
- Kolibrie (testcase werkwijze met referenties): Ghost + Fairy/Flying, zielenbode (Guaraní mainumby, torpor van de Andes-hillstar); referentiefoto's, mythen met bronnen en drie concepten in `docs/concept/sprites/kolibrie/`.
- Nieuwe vaste regels: referentiemateriaal per fakemon, Jordi letterlijk citeren, diagonaal lopen (geen telgang).

### [v0.0.17] - Olinguito-ontwerp geschrapt
- Na ±30 rondes (incl. finale met onafhankelijke keuring) schrapt Jordi het olinguito-ontwerp en begint opnieuw met een eigen, andere aanpak. Rondes en keuringen blijven als naslag in `docs/concept/sprites/olinguito/`.
- Cuyby ronde 6: oranje/zwart gewisseld en zwart rond het rechteroog (consistent met Cuychu); wacht op akkoord.
- `docs/lessen/SPRITE_NORM.md` (één pagina norm voor sprite-agents), regel "zelfgenoemd zwak punt = fail", les "bouwtype bepaalt de moeite".

### [v0.0.18] - Kolibrie: ontwerp, silhouet en kleursprite
- Kolibrie (Ghost/Flying, eindvorm): modeltekeningen v1–v8 (`docs/concept/ontwerp/kolibrie/`) liepen vast; daarna silhouet op een skelet: Talonflame (v1–v4), daarna Jordi's foto's (v5–v6). **Silhouet v6 goedgekeurd** (pose van een drinkende kolibrie, jeguaka-kuif, drie slierten met zielvlammetjes).
- Kleursprite in 4 rondes met een sprite-agent en een onafhankelijke keurder (`docs/concept/sprites/kolibrie/ronde1–4`, `KEURING.md`). Fluweelpalet, vleugels doorschijnend zoals Venomoth. De slierten op het goedgekeurde silhouet lazen als poten (mug); de variant met een naar achteren slepende staart komt door de keuring. Eindversie: `docs/concept/sprites/kolibrie/eind/kolibrie.png` (wacht op Jordi: staart wijkt af van silhouet v6).
- Referenties van Jordi in `docs/concept/sprites/kolibrie/referenties/`; SPEC.md per onderdeel; lessen in FAKEMON_DESIGN.md.

### [v0.0.19] - Kolibrie: volume en oog
- Jordi over de eindversie: "erg mooi", maar "nog net iets te 2d qua shading" en "het oog is nog niet helemaal pokemon" (klein houden, "zoek naar pokemon met minimale ogen"). Staart naar achteren daarmee goedgekeurd.
- Ronde 5 (`docs/concept/sprites/kolibrie/ronde5/`): 102 px omgekleurd binnen hetzelfde silhouet: bolle kop (kapje + schaduw op wang/keel), schuin hooglicht op de borst, schaduwband onder de buik, gewelfde vleugelwortel, slierten met licht- en schaduwkant. Oog 2×3 als kraaloog naar Corviknight/Kilowattrel (zwart lid, glans, blauwgroene iris). Onafhankelijke keuring GOED.

### [v0.0.20] - Kolibrie: eindkeuring
- Nieuwe, onafhankelijke eindkeuring op alle richtlijnen (`docs/concept/sprites/kolibrie/ronde5/EINDKEURING.md`): alles PASS behalve open randen aan de bijna-witte kuiftoppen; 4 px omgekleurd naar de bleke omlijningstint (silhouet gelijk). Resultaat: `docs/concept/sprites/kolibrie/af/kolibrie.png`.
- Retrospectief kolibrie vs olinguito + aanbevelingen voor een sprite-editor: `docs/lessen/RETRO_KOLIBRIE.md`.

### [v0.0.21] - Kolibrie goedgekeurd
- Jordi keurt de kolibrie-frontsprite officieel goed (`docs/concept/sprites/kolibrie/af/kolibrie.png`). Twijfel over het zijaanzicht weggenomen: veel echte sprites zijn zijaanzicht (Yanma, Ninjask, Swellow, Taillow, Wingull, Skarmory, Latias en veel vissen); vergelijkingsvel `af/zijaanzicht_vergelijking.png`.
- Nog te doen: frame 2, rugsprite, icoon, shiny-palet, naam en data.

### [v0.0.22] - Olinguito v2 goedgekeurd + vaste sprite-werkwijze
- Olinguito v2 (Dark-starter): hoek gekozen met het 3D-poppetje (B2: lijf 40°, kop 49°, kantel 8°, Linoone-perspectief); silhouet = de B2-render verkleind (massa), met de hand opgeschoond (klauwen aan elkaar, oor, kop, achterpoten, staart; ronde 5); kleur in 4 rondes met een maker-agent, eigen controle en een onafhankelijke keuring. Jordi: "het beste olinguito ontwerp wat ik tot nu toe heb gezien"; goedgekeurd: `docs/concept/sprites/olinguito_v2/af/olinguito.png`.
- Nieuwe vaste werkwijze voor alle sprites: `docs/lessen/SPRITE_WERKWIJZE.md` (Jordi: "de beste methode", "zodat alle nieuwe gesprekken vanaf nu het zo oppakken"); verwijzingen in CLAUDE.md en FAKEMON_DESIGN.md.

### [v0.0.23] - Olinguito v2 af na eindkeuring
- Verse eindkeuring (`docs/concept/sprites/olinguito_v2/af/EINDKEURING.md`): hoofdvraag PASS; reparaties: verre voorpoot roze voetje (2 px), losse spriet onder de klauw weg en drie haakjes van 1 px in curven glad (Jordi akkoord). 0 open randen. `docs/concept/sprites/olinguito_v2/af/olinguito.png` is af.

### [v0.0.24] - Coathief: start (stap 0)
- Evolutie van de olinguito (fase 2, coati) heet **Coathief** (Jordi). Map `docs/concept/sprites/coathief/` met `SPEC.md` en `referenties/` volgens `SPRITE_WERKWIJZE.md`; stap 1: referentiefoto's van Jordi in `referenties/`, besloten: *Nasua nasua*, bivakmuts-kop met zwarte neus, langer lijf, geringde staart, confrontatie-looppose; 3D-poppetje met hoekenraster (`ontwerp/hoeken.png`) wacht op Jordi.

### [v0.0.25] - Coathief: ontwerp gekozen, silhouet ronde 1
- Kop-test A/B/C op hoek B1: Jordi koos **C** (zwarte bivakmuts met echte coati-vlekken boven en onder het oog, zwarte neus); kleiner oog.
- Poppetje bijgesteld zodat de pose op 64 leest (kop omhoog, opgetilde voorpoot hoger, verre poten in een eigen kolom); silhouet = de render direct verkleind + handreparaties aan voorpoten/klauwen en een achtervoet (46 px, 0 buiten de zones): `docs/concept/sprites/coathief/silhouet/vel_ronde1.png` (1297 px).

### [v0.0.26] - Coathief af (frontsprite)
- Evolutie van de olinguito, **Coathief** (*Nasua nasua*, fase 2): frontsprite goedgekeurd, `docs/concept/sprites/coathief/af/coathief.png`. Zwarte bivakmuts-kop met coati-vlekken, zwarte neus en oren, klein roodbruin oog, warm roodbruin lijf (donkerder dan Linoone/Furret), geringde staart, klauwen aan beide voorpoten; driekwart naar de speler toe lopend met één poot opgetild.
- Werkwijze: 3D-poppetje (hoek B1, kop C), silhouet direct verkleind, kleur met één maker-agent, een onafhankelijke keuring, een evolutiekeuring en twee verse eindkeuringen. De voorpoten pas goed na een **overtrekvel met pixelraster** waarop Jordi cellen aftekende; vastgelegd in `docs/lessen/SPRITE_WERKWIJZE.md`, met gemeten tokenkosten.
- Nog te doen: frame 2, rug, icoon, shiny, data; A/B-test kleine kleurreparaties (SPEC).

### [v0.0.27] - Ideeënlijst 29 okt verwerkt
- Jordi's nieuwe lijst (Bartitsu-Mr. Rime, capoeira-Hitmontop met evolutie, BJJ, Arbok, zout-Sandaconda, kaaiman-Krookodile, harpij, Oricorio-samba/tango/cumbia, hoatzin-Archeops, poedelmot, Tiwanaku-Golett, açaí, pitahaya, plátano-Tropius, carambola, gaucho, guaraná, Galápagos-vormen, fruitvampier, Electric viscacha) uitgewerkt in `docs/concept/IDEEEN.md`, met types en dex-status uit de repo en overlap met eerdere plannen.
- Besloten in `POKEMON.md`: harpij komt er sowieso; capoeira-Hitmontop krijgt een evolutie; viscacha wordt Electric.

### [v0.0.28] - Lama (alpaca-evolutie): start (stap 0)
- Fase 2 van de Fighting-starter: map `docs/concept/sprites/lama/` met `SPEC.md` en `referenties/` volgens `SPRITE_WERKWIJZE.md` (Coathief als voorbeeld). Vastgelegd: wat uit fase 1 meegaat, Jordi's eerdere woorden over de lijn (wolkragen om de poten, vier poten, andere vechtsport dan capoeira), formaatdoel 1100–1550 px, verschil lama/alpaca. Stap 1 (vechtsport, pose + foto, kleur, naam) wacht op Jordi.

### [v0.0.29] - Nachtaap fase 2: voorbereiding
- Map `docs/concept/sprites/nachtaap_evo/` met `SPEC.md` (lijn, wat uit fase 1 meekomt, afgekeurd) en `referenties/` (fase 1 goedgekeurd, vel met skelet-kandidaten: Aipom, Monferno, Kadabra, Kirlia, Vigoroth, Grovyle, Medicham, Lombre, Grumpig, Primeape).
- Ontwerp-brainstorm met Jordi loopt (richtingen: nachtwaker, maangezicht, sterrenlezer, leerling-genezer, drager); nog niets besloten.

### [v0.0.30] - Lama: richting stap 1
- Jordi: geen BJJ (wordt een losse fakemon), de lama draagt traditionele Andes-kleding die per fase ontwikkelt, voorlopig MMA-handschoenen, kleur echt lama, fase 3 duidelijk anders en volwassener. Vastgelegd in `docs/concept/sprites/lama/SPEC.md` met een voorstel voor de kledinglijn.

### [v0.0.31] - Lama: foto's en poppetje
- Jordi's foto's in `docs/concept/sprites/lama/referenties/` (pose = foto 1, oorkwasten/aguayo, bonte vacht, MMA-handschoenen). Fase 2 is een tussenvorm (Marshtomp/Charmeleon-idee), vacht iets donkerder dan de alpaca.
- 3D-poppetje met de kledinglijn (`ontwerp/pop3d_lama.py`), vel `ontwerp/vel_ronde1.png`: drie verhoudingen en drie vachten. Open: keuze, en of fase 3 een guanaco wordt.

### [v0.0.32] - Nachtaap fase 2: richting gekozen
- Jordi kiest **nachtwaker met maangezicht**: gehurkte/hangende pose met de ogen recht in de camera, lijf groter t.o.v. de kop. Vier foto's in `docs/concept/sprites/nachtaap_evo/referenties/` + vel met sprites die ook zo kijken (Zorua, Sableye, Slakoth, Mew, Espeon, Persian, Eevee…). POKEMON.md en SPEC bijgewerkt.
- Pose-referenties met de rug boven de kop (Jordi: "een pose van een pokemon waar het rug een beetje boven het hoofd uitsteekt"; tak niet in beeld): `referenties/rug_boven_kop.png`.
- Pose = Lairon (Jordi). 3D-poppetje van de nachtaap in die pose, met foto 1/4 als inspiratie voor massa en gezicht: `docs/concept/sprites/nachtaap_evo/pop3d/` (rasters met lijf 30–50°, kop 55–90°, staart omlaag of omhoog). Wacht op Jordi's keuze van de hoek.
- Poppetje bijgewerkt naar Jordi's keuze A2 van het staart-omhoog-vel (lijf 40°, kop 80°; eerst ten onrechte kop 65° door dubbele labels) met de staart omhoog: voorpoten verder teruggetrokken, vacht donkerder dan fase 1, halve manen boven de ogen duidelijker, grotere spiraal (`pop3d/a2_staart_omhoog.png`). Ogen en neutrale mond volgen in de kleurstap.
- Lijfmotieven op het poppetje (Jordi: "we kunnen ook iets qua motief met het lichaam doen, want dat is nu wel erg effen"): effen, oranje borst, borst + halvemaan op de flank, borst + sterren, borst + maanfasen; met 1×-voorbeeld (`pop3d/motieven.png`).
- Halve maan nu als één sikkel op het voorhoofd met de punten omlaag (Jordi); middenstreep loopt eronder tussen de ogen door. Lijfpatronen die van bovenaf gecentreerd zijn (ontworpen in uitgerolde rugcoördinaten, lopen over beide flanken omlaag): Shipibo-kené en chakana (`pop3d/motieven2.png`, met bovenaanzicht).
- Kop volgens Jordi's krabbel (`referenties/jordi_krabbel_halvemaan.png`): het enige wit is één grote halve maan over de helft van de kop, over de ogen heen, punten omlaag; gezichtsschijf, zijstrepen en middenstreep weg. Borstvlak weg ("vind ik er niet mooi uitzien"). Lijfpatroon: kené (`pop3d/kop_halvemaan.png`).
- Halve maan groter: bedekt nu het grootste deel van de bovenkop, punten tot onder de ogen (Jordi: "de halve maan mag nog wat meer van het hoofd bedekken").
- Halve maan symmetrisch in beeld (Jordi: "niet mooi synchroon meer op het hoofd"): ontworpen in het vlak loodrecht op de kijkrichting, gecentreerd tussen de ogen, i.p.v. in het gezichtsvlak van de 80° gedraaide kop.
- Halve maan opnieuw als echte 3D-tekening op de kop (Jordi: "kijk even goed vanuit een 3d model"): spiegelsymmetrisch om het middenvlak van de kop, ontworpen in bolcoördinaten rond het gezicht (buitenboog door de kruin, binnenboog over de bovenkant van de ogen, punten naast de ogen omlaag). Gecontroleerd van voren, in de pose en van opzij (`pop3d/kop_halvemaan.png`).
- Halve maan 20% kleiner (Jordi: "nu is het niet heel goed duidelijk meer een halve maan"), geschaald rond het voorhoofd; leest weer als sikkel met violet eromheen.
- Bovenkant van de halve maan rond (Jordi: "de bovenkant is te puntig"): nu twee bolkappen (echte cirkels op de bol) i.p.v. cirkels in lengte/breedtegraad, die bij de kruin samenknepen tot een punt; maat gelijk gehouden aan de 20% kleinere versie.
- Middenstuk tussen de ogen bolt iets verder de halve maan in (Jordi: "nu mag het middenstuk tussen de ogen in nog een klein beetje meer inbollen"): een extra kleine bolkap tussen de ogen uit de maan gehaald.
- **Poppetje goedgekeurd** (Jordi: "ja, maak er maar een silhouet van"). Silhouet 64×64 = de render direct verkleind (1456 px, ≈1,5× fase 1; Lairon 1599), met handwerk in drie benoemde zones (diff 0 erbuiten): spiraal opnieuw als buis met open binnenkrul (liep dicht), vingertop-inkeping en de nabije hand los van de verre, kleine inham tussen kruin en rug. `docs/concept/sprites/nachtaap_evo/silhouet/` (`vel_silhouet.png`, `silhouet_1x.png`, scripts `silhouet.py`, `hand.py`, `vel.py`).
- Silhouet goedgekeurd en bevroren (Jordi: "er is een klein gat ontstaan tussen hoofd en lichaam in, verder prima"): de nek-inham is teruggedraaid; `silhouet/silhouet_bevroren_1x.png` (1459 px).
- Kleur ronde 1 (maker-agent, intern): `docs/concept/sprites/nachtaap_evo/kleur/ronde1/` (alpha-diff 0). Eigen keuring: lijf, staart, spiraal en kené goed (bevroren); terug voor de halve maan (te smal, las als wenkbrauwband met lichtlila voorhoofd), een bezorgde i.p.v. starende blik en de verre hand (las als plankje). Ronde 2 loopt.
- Kleur ronde 2 (intern): grote witte maan, kleinere rode ogen met gecentreerde pupil (starend, anders dan fase 1), volwassener snoet, verre hand als crème hand met vingers. Eigen keuring: alleen het violette middenstuk loopt nog als spitse wig de maan in (leest als fase 1-middenstreep); ronde 3 maakt het een kleine ronde bult.
- Kleur ronde 3 (intern, 7 px): middenstuk tussen de ogen is een kleine ronde bult, de maan bovenaan één doorlopende boog (dikte gelijk aan de onderlaag). Naar de onafhankelijke keurder.
- Kleur ronde 4: maan D2 overgenomen (Jordi's keuze; sikkel naar zijn referentie), alleen opgeschoond in de maanzone (11 px t.o.v. D2, vorm gelijk); buiten de zone diff 0 met ronde 3.
- Onafhankelijke keuring (`kleur/ronde4/KEURING.md`): TERUG. F1 rechter maanpunt valt weg, F2 kop leest als doos (rechte binnenlijnen), F3 verre oog is een kopie, F4 handen/voeten lezen als plankjes, F5 kené leest als krassen. Voor Jordi: leest eerder Ghost/Dark dan Psychic, silhouet leest als rat/opossum. Ronde 5 (F1–F4) loopt; F5 is een vraag aan Jordi.
- Kleur ronde 5 (F1–F4 van de keuring): rechter maanpunt wit, kop ronder (kruin, kin, rechterzijde), verre oog (links) met perspectief, handen met vingers/duim en achtervoet met tenen, nog steeds crème. Naar Jordi met de open vragen (kené, handrug, type-lezing). Vel `kleur/ronde5/vel_jordi.png`.
- Kleur ronde 6 (Jordi: "doe maar wat de keurder goed lijkt"): kené als rechthoekig getrapte meander langs de ruggengraat, violette hand- en voetrug met crème vingertoppen/tenen, violette oortjes met klein lila binnenvlak. Vel `kleur/ronde6/vel_jordi.png`.
- Ronde 6: meander afgekeurd (Jordi: "de lijnen zijn sowieso te dun, een patroon zou altijd dikker moeten"); poten wel beter → bevroren. Les in SPRITE_NORM: patronen ≥ 3 px. Ronde 7: kené als dikke banden naar het poppetje.
- Kleur ronde 7: kené als dikke banden naar het poppetje (rugband + 3 getrapte dwarsbanden, elk 3 px, lichtlila met schaduw- en lichtrand); rest = ronde 6. Vel `kleur/ronde7/vel_jordi.png`.
- Verse eindkeuring met patroonstudie (`kleur/ronde7/EINDKEURING.md`, `patroonstudie.png`): alles PASS behalve de kené (leest als ribbels: hooglichttint, bevel, 2 px, rechte verticalen, geen middenlijn). Patroonregels als les in SPRITE_NORM. Ronde 8: kené vlak en dik met middenlijn + getrapte zijbanden, plus variant met een eigen patroonkleur.
- Kleur ronde 8: kené volgens de patroonregels (vlak, middenlijn van 3 px op de ruggengraat, 3 getrapte zijbanden van 3 px, eindpunten op verschillende hoogtes), in lila; variant B met een eigen patroonkleur maanzilver (index 15 vrijgemaakt). Naar Jordi ter keuze (`kleur/ronde8/vel_jordi.png`).
- Jordi bij ronde 8: "b is wel mooier, maar klopt het patroon nog? is het niet teveel naar ons perspectief gevormd?" → gecontroleerd door de kené van het 3D-poppetje naar 64 px te projecteren (`silhouet/kene_projectie.py`): klopt, de maker had de zijbanden in beeld schuin naar voren getekend; in 3D lopen ze vanaf de ruggengraat vrijwel recht over de flank omlaag. Nieuwe dikke kené in 3D (`kene_dik`), geprojecteerd als `silhouet/kene_dik_64.npy`; vel `kleur/ronde8/kene_3d_check.png`. Ronde 9 volgt die loop in de kleuren van variant B.
- Kleur ronde 9: kené volgt de 3D-projectie (zijbanden recht over de flank omlaag, verdikt tot ≥ 3 px op 2 uiteinden na), kleuren van variant B. Vel `kleur/ronde9/vel_jordi.png`.
- Jordi vindt de strepen niet mooi; studie van Emboar, Dusknoir, Vivillon-vormen, Zangoose, Arbok, Relicanth (`referenties/patronen_gamefreak.png`) en motieven op het poppetje (`pop3d/lijfmotieven3.png`: effen, kené-banden, Nazca-spiraal op de flank, grote kené-ruit op de rug). Ogen: vergelijking met Espurr (`referenties/ogen_espurr_vs_ronde9.png`).
- Tweede patroonstudie (Jordi's voorbeelden: Spinarak, Growlithe, Dunsparce, Slakoth, Vigoroth, Loudred, Duskull, Groudon, Bronzor, Regigigas, Darmanitan; `referenties/patronen_gamefreak2.png`) en nieuwe motieven op het poppetje: tapse wiggen vanaf de ruggengraat in donker indigo of licht (`pop3d/lijfmotieven4.png`). Ogen (Espurr-richting, Jordi akkoord) in ronde 10 bij de maker.
- Kleur ronde 10: ogen in de richting van Espurr (Jordi akkoord): geen zwart kader of grote glans meer; vlak bovenlid in donker violet, ringen lichtrood → karmijn → donkere kern, lichtpunt van 1 px; rest = ronde 9.
- Jordi: "ogen zijn zeer sterk" (ronde 10 bevroren) en "tapse wiggen licht zie ik wel zitten": lijfpatroon wordt drie lichte tapse wiggen vanaf de ruggengraat (3D-projectie `silhouet/wiggen_64.npy`). Ronde 11 bij de maker.
- Kleur ronde 11: drie lichte tapse wiggen vanaf de ruggengraat (3D-projectie gevolgd, bovenaan 4–6 px, ≥ 3 px over 2/3, punt 1 px; maanzilver/lila, geen bevel); rest = ronde 10. Naar een verse eindkeurder.
- Verse eindkeuring ronde 11 (`kleur/ronde11/EINDKEURING.md`): TERUG voor 2 kleine punten (achterste wig slordig, zoals Jordi zag; kin/rechterflank als doosje). Ronde 12: die 14 px door Claude gerepareerd (alpha-diff 0, geen nieuwe open randen). Kandidaat-eindversie `kleur/ronde12/nachtaap.png`, vel `vel_jordi.png`.
- Jordi bij ronde 12: concept goedgekeurd ("puur een beetje afwerking"); geen storende rechte lijnen; lori-gelijkenis is prima. Ronde 13: ruimte tussen achterste wig, staart en rechtercontour; kleurafwerking voorpoten.
- Kleur ronde 13: achterste wig verplaatst/ingekort (2 px vacht naar staartwortel en rechtercontour), voorpoten rustiger afgewerkt (verre hand zonder dambord, zwarte onderrand aan de schaduwkant, vlekjes op de onderarm weg, doorlopende vingerlijnen). Vel `kleur/ronde13/vel_jordi.png`.
- Kleur ronde 14: achterste wig precies volgens Jordi's krabbel (schuine streep in lila; de 2 linkerpixels van ronde 12 blijven, na "en toch haal je nu aan de linkerkant 2 pixels teveel weg"). Vel `kleur/ronde14/vel_jordi.png`.

### [v0.0.33] - Dark-starter fase 3: ontwerp krabbenetende wasbeer (silhouet nog open)
- Eindvorm van de olinguito-lijn: **krabbenetende wasbeer** (*Procyon cancrivorus*), solitaire **vigilante** met een knipoog naar Sly Cooper (Robin Hood vervalt), puur Dark, niet rechtop/mensachtig. Vast: koevoetklauwen (2 klauwen = steel, bocht, gespleten punt), geringde haakstaart, masker over de neusrug, buidel op de rug als herkenbare dievenzak (deel van het lijf), houding zoals Gumshoos met Weavile-beenlengte, kop van silhouet ronde 9–11. Alles in `docs/concept/sprites/wasbeer/SPEC.md` en `AFGEKEURD.md`; referentiefoto's in `referenties/`.
- Werkwijze: 3D-poppetje (3 rondes) en eigen silhouetbouw (rondes 1–11, collage + scriptkleuring) mislukten; Jordi: "erbarmelijk slecht". Daarna een maker-agent volgens de werkwijze (ronde 12–14). Les vastgelegd en de werkwijze verplicht gemaakt in `CLAUDE.md` en `docs/lessen/SPRITE_WERKWIJZE.md` (Coathief als voorbeeld; Claude tekent niet zelf).
- Samengevoegd: Coathief-tak (frontsprite af, v0.0.24–26) en de ideeënlijst van 29 okt (v0.0.27).

### [v0.0.34] - Lama: fase 3 als poppetje, lijn op schaal
- Jordi: fase 2 = verhouding B, karamel; fase 3 blijft een lama. Fase 3 toegevoegd aan het poppetje (bombín, vlechten met tullma's, manta, pollera, bonte vacht, zwaardere bouw), twee varianten (MMA-handschoenen / windsels met vrije hoeven); vergelijking `docs/concept/sprites/lama/ontwerp/lijn_ronde1.png`.

### [v0.0.35] - Lama: fase 2 en 3 unieker
- Fase 2 slungelige tiener in dekking (wilde wol, lange dunne poten, voorpoot opgetild, kop laag), fase 3 zware geworteld kampioen (geschoren lijf, brede borst, kop hoog, wol alleen als kleding); vergelijking `docs/concept/sprites/lama/ontwerp/lijn_ronde2.png`.

### [v0.0.36] - Lama: ontwerp goedgekeurd, halsband als leitmotif
- Jordi "zeer tevreden"; fase 2 en 3 krijgen elk een aguayo-halsband (leitmotif van de alpaca), fase 3 = variant Y (windsels). Bron voor het silhouet van fase 2 klaar (`docs/concept/sprites/lama/fase2/silhouet/`); maker-agent start.

### [v0.0.37] - Werkwijze: ontwerpfase met poppetje vastgelegd
- Jordi: "ik vind dit echt geweldig werk [...] noteer dat deze manier van werken tot nu toe uitstekend werkt". De ontwerpfase van de lama (poppetje met kleding als praatplaat, keuzevel, hele lijn op schaal, onderscheid via bouw + pose) staat als vaste aanpak in `docs/lessen/SPRITE_WERKWIJZE.md` (stap 1); dubbele regel daar opgeruimd.

### [v0.0.38] - Dark-starter fase 3: nieuw 3D-ontwerp (wasbeer)
- Nieuw poppetje in de stijl van het lama-ontwerp: `docs/concept/sprites/wasbeer/ontwerp/pop3d_v2.py`, vel `ontwerp/vel_v2_ronde1.png` (3 poses x 3 hoeken, met 1x-voorbeeld, naast foto 10, Gumshoos en Weavile). Op 2 poten voorover, slank lijf zonder dikke achterkant, kop ±33%, koevoetklauwen, geringde haakstaart, buidel als zak op de rug. Wacht op Jordi's keuze van hoek en pose.

### [v0.0.39] - Wasbeer: 3D-ontwerp ronde 2 (rond P13)
- Jordi koos P13 als basis: klauwen kort met alleen een koevoet-uiteinde, stompere dunnere pootjes, iets dikker en menselijker lijf. Varianten in romphoek en lijfdikte: `docs/concept/sprites/wasbeer/ontwerp/vel_v2_ronde2.png`. Lichte buik als ovaal (geen rechthoekig vlak).

### [v0.0.40] - Wasbeer: 3D-ontwerp ronde 3 (benen)
- Jordi koos E (romp 26°, dikker lijf). Benen niet meer naast elkaar: het nabije been stapt naar achteren (ook op de tenen), onderbenen dunner zoals op de foto's: `docs/concept/sprites/wasbeer/ontwerp/vel_v2_ronde3.png`.

### [v0.0.41] - Lama fase 2: silhouet ronde 1b
- Maker-agent: silhouet uit het goedgekeurde poppetje, handreparaties aan poten, oren, snuit en wolomtrek (`docs/concept/sprites/lama/fase2/silhouet/vel_ronde1b.png`, 1188 px). Wacht op Jordi.

### [v0.0.42] - Lama fase 2: silhouet goedgekeurd
- Jordi keurde silhouet ronde 1b goed; de rechte hals blijft ("de rustige lama stand [...] vrij iconisch"). Kleurronde 1 gestart (maker-agent).

### [v0.0.43] - Wasbeer: silhouet v2 (direct van de render)
- Ontwerp E2 bevroren met een grotere rugzak. Silhouet direct van de render (`docs/concept/sprites/wasbeer/silhouet_v2/`), handwerk door een maker-agent alleen in zones (koevoetklauw, spleet zak/staart, randen), keuring door een onafhankelijke keurder; ronde 2 (`vel_ronde2.png`, 1446 px) ligt bij Jordi.

### [v0.0.44] - Lama fase 2: kleur ronde 1c
- Maker-agent kleurde met de hand op het bevroren silhouet (karamel, aguayo-halsband, aguayo-doek, rode MMA-handschoenen, oorkwasten); Claude-controle + onafhankelijke keuring (BIJNA, 6 reparaties verwerkt): `docs/concept/sprites/lama/fase2/kleur/ronde1c/vel.png`. Wacht op Jordi.

### [v0.0.45] - Wasbeer: klauw, sluippose en kleur
- Klauw vastgelegd als twee korte klauwen naast elkaar met een inkeping tussen de punten (Sneasel-achtig, driekwart), eerst los in 3D getekend (`docs/concept/sprites/wasbeer/ontwerp/klauw3d.png`).
- Pose S1a: sluipend, diep door de knieën, één been ver achter op de tenen. Silhouet direct van de render (1682 px) goedgekeurd; kleur ronde 2 na een Game Freak-studie en een keuring: `docs/concept/sprites/wasbeer/kleur_v2/vel_ronde2.png`.

### [v0.0.46] - Lama fase 2: ronde 2 (meer lama, fluffy, Pokémon-kleuren)
- Na Jordi's feedback (hoekige poten, rechte poot, vacht niet Pokémon-achtig, te weinig lama): diagnose naast de bron, nieuw silhouet (banaanoren, stompe snuit, wolhals, wolmouwen/-broek, zachte knieën; Jordi akkoord), warme heldere vachtramp, wol in klonten; Claude-controle, verse keuring (BIJNA), verse maker voor ronde 2c: `docs/concept/sprites/lama/fase2/kleur/ronde2c/vel.png`. Wacht op Jordi.

### [v0.0.47] - Wasbeer af (frontsprite)
- Eindvorm van de Dark-starter (krabbenetende wasbeer, fase 3 na olinguito en Coathief): frontsprite goedgekeurd, `docs/concept/sprites/wasbeer/af/wasbeer.png`. Sluipend op 2 poten, warm grijsbruin, masker in 2 lobben over ogen en neusrug, witte wenkbrauwboog en snuit, oog met pupil, ronde neus, twee klauwen naast elkaar met een inkeping, roodbruine buidel als dievenzak, geringde haakstaart.
- Werkwijze: nieuw 3D-ontwerp (pop3d_v2.py), silhouet direct van de render, kleur met de hand door een maker-agent na een Game Freak-studie, vier keuringen en een verse eindkeuring; Jordi's laatste punten (neus, staarthaak, klauwlijn) met kleine silhouetzones. Lessen in `docs/lessen/SPRITE_WERKWIJZE.md`.
- Nog te doen: frame 2, rug, icoon, shiny, naam en data.

### [v0.0.48] - Review sprite-werkwijze na de wasbeer
- `docs/lessen/SPRITE_WERKWIJZE.md`: review van de wasbeersessies (wat goed en slecht ging) en vijf regels: elk kenmerk uit een echte bron, klein onderdeel los in 3D of op een tekenvel, wat Jordi goed noemt blijft bevroren, grote keuzes vóór pixelreparaties, verse maker na ±250–300k context. Stap 1 en 2 bijgewerkt (poppetje in lama-stijl voor slanke dieren op 2 poten, poten nooit gelijk, dunne delen herstellen vóór de kleur).

### [v0.0.49] - Brainstorm Uyuni-Silicobra
- Brainstorm voor de eerste regional form (Silicobra uit de Salar de Uyuni, met een mogelijke nieuwe evolutie) toegevoegd aan `docs/concept/IDEEEN.md`. Nog niets besloten.

### [v0.0.50] - Nachtaap fase 2: frontsprite af
- Verse eindkeuring met vergelijking tegen echte sprites en de Dragonfly Cave-gids (`docs/concept/sprites/nachtaap_evo/kleur/ronde14/EINDKEURING.md`, 17 gidsregels): twee kleine FAILs in de crème tenen (bruine onderrand aan de schaduwkant → zwart, hark op de achtervoet), 8 px door Claude gerepareerd; alpha-diff 0 tegen het bevroren silhouet.
- **Af:** `docs/concept/sprites/nachtaap_evo/af/nachtaap_evo.png` (+ `normal.pal`, `vel.png`, `EINDKEURING.md`). Jordi: "Het concept ben ik gewoon tevreden mee". Nog te doen: frame 2, rugsprite, icoon, shiny, naam en data.
- Prompt voor een nieuw gesprek over nachtaap fase 3 (eindvorm): `docs/concept/sprites/PROMPT_NACHTAAP_FASE3.md`.

### [v0.0.51] - Uyuni-Silicobra: Ground + Ice-immuniteit
- Besloten (Jordi): de Uyuni-Silicobra blijft Ground en krijgt een nieuwe ability met een immuniteit voor Ice; de sprite wordt een aangepaste bestaande sprite (`POKEMON.md`, `SPRITE_WERKWIJZE.md`). Uitleg waarom Ground/Electric klopt + matchups in `IDEEEN.md`.

### [v0.0.52] - Kolibrie pre-evo: ontwerp en kleurrondes (onaf)
- Nieuwe map `docs/concept/sprites/kolibrie_pre/`: pre-evolutie van de kolibrie, puur Flying (wordt Ghost/Flying bij de evolutie), zittend jong met ingeklapte vleugels en open bedelbekje; foto's van Jordi in `referenties/`.
- Ontwerp: drie richtingen (A jong vogeltje gekozen), mild lila kleur zoals Fletchling vóór Fire, korte snavel bewust.
- 3D-poppetje uit bollen (79–88% overlap) en opgeblazen silhouet geprobeerd; gaven geen goed beeld. Silhouet met de hand (maker-agent) en kleurrondes r1–r10 met keuringen; goedgekeurd: kop r8 lager, Starly-oog, snavel r7b met lijn bij de mondhoek, palet.
- r10 afgekeurd (geen driekwart pose, lijnen); volgende stap een 3D-model op de goedgekeurde vorm, gedraaid naar 3/4, daarna het silhouet daaruit. Overdracht bovenaan `SPEC.md`.
- Lessen in `docs/lessen/SPRITE_WERKWIJZE.md` (poppetje passend op de foto, keurder nooit inperken).

### [v0.0.53] - Lama fase 2: terug naar de bron, nieuwe kop en pose
- Jordi: de kop was "meer een paard dan een lama", het oog moest droger, de hals kaarsrecht, de wol minder klonterig/korrelig, de pose niet "gebroken". Poppetje ronde 3 (lamakop met half gesloten bovenlid, kaarsrechte ruige hals) goedgekeurd; oogstudie (Camerupt, Farfetch'd, Numel, Slakoth-lijn); posestudie (24 Gen 3-viervoeters); poppetje ronde 5: lijf horizontaal, kop driekwart, alle poten op de grond, Jordi koos pose F. Bron voor silhouet ronde 5 klaar; overdracht in `docs/concept/sprites/lama/SPEC.md` (VOLGENDE STAP). Lessen in `docs/lessen/SPRITE_WERKWIJZE.md`.

### [v0.0.54] - Uyuni-Silicobra: nieuwe evolutie, kleurrichtingen
- Besloten (Jordi): de Uyuni-Silicobra krijgt een **nieuwe evolutie** (geen Uyuni-Sandaconda). Ability: Jordi denkt nog na.
- `docs/concept/sprites/silicobra_uyuni/` met SPEC.md en drie kleurrichtingen (paletwissel op de bestaande sprite): A Zoutkorst, B Spiegel, C Lithium.

### [v0.0.55] - Uyuni-Silicobra: ontwerpstudie regional forms
- Studie van 12 regional forms (wat ze veranderen) en een ontwerpvoorstel voor de Uyuni-Silicobra in `docs/concept/sprites/silicobra_uyuni/ONTWERP.md` (pekelzak, zeshoekige korst, zoutkegel; niet als Ice of Nacli lezen). De kleurrichtingen van v0.0.54 zijn vervallen tot het ontwerp vastligt.

### [v0.0.56] - Uyuni-Silicobra: schetsen ronde 1
- Vier ruwe ontwerpschetsen op de echte Silicobra-sprite (`docs/concept/sprites/silicobra_uyuni/schetsen_ronde1.png`): zoutkorst, pekelzak, zoutkegel-staart, korstschild. Besloten (Jordi): loom en traag, een wall.

### [v0.0.57] - Kolibrie pre-evo: 3D-model op de goedgekeurde vorm
- `docs/concept/sprites/kolibrie_pre/model3d/`: 3D-model dat het goedgekeurde profiel zelf opblaast (lijf 97,7% gelijk aan silhouet r2, kop 99,6% aan r8 lager), met r10-kleuren, Starly-oog en r7b-snavel; draaibaar naar driekwart.
- Vel `model3d/vel_hoeken.png` met 9 hoeken naast Taillow en Starly; wacht op Jordi's keuze.

### [v0.0.58] - Uyuni-Silicobra: keuzes + schetsen ronde 2 (zoutkegel)
- Besloten (Jordi): zoutkorst, pekelzak, half dichtgevallen oog en zoutkuif. Twijfel over de zoutkegel: vier varianten in `docs/concept/sprites/silicobra_uyuni/schetsen_ronde2.png`; voorstel om de kegel als overworld-gedrag te gebruiken in plaats van in de sprite.

### [v0.0.59] - Uyuni-Silicobra: ontwerp vastgelegd (variant A)
- Jordi koos variant A (zoutkorst, pekelzak, half dichtgevallen oog, zoutkuif; geen zoutkegel in de sprite). SPEC.md bijgewerkt; maker-agent gestart.

### [v0.0.60] - Lama fase 2: silhouet ronde 5c
- Verse maker tekende het silhouet op pose F (lijf horizontaal, kop driekwart, kaarsrechte hals, alle poten op de grond, 0 korrels). Claude stuurde ronde 5 terug (doos-romp, paaltjespoten); 5b met ronde wolmassa en tapse poten; verse keuring BIJNA (6 reparaties: oplopende rug, buikboog, hoeven achter, handschoenen met platte zool) verwerkt in 5c: `docs/concept/sprites/lama/fase2/silhouet_r5/vel_ronde5c.png`. Wacht op Jordi (rug oplopend/vlak, staartpluim, formaat).

### [v0.0.61] - Lama fase 2: silhouet 5b goedgekeurd
- Jordi koos ronde 5b ("5b ok want c heeft opeens geen staart meer"); 5c afgekeurd (staart verdwenen in de oplopende rug). Silhouet 5b bevroren als basis voor de kleur (oogvarianten, wol als één zachte massa).

### [v0.0.62] - Lama fase 2: silhouet ronde 5d
- Jordi: "als c nu gewoon een staart zou hebben, zou die het beste zijn" → ronde 5d: 5c met de staartpluim van 5b terug (rest pixel voor pixel 5c, 0 korrels). Wacht op Jordi. Les: één versie naar Jordi, geen meerdere imperfecte opties (`docs/lessen/SPRITE_OPDRACHT.md` §4).

### [v0.0.63] - Lama fase 2: silhouet ronde 5e (kop driekwart)
- Jordi twijfelde over de kophouding van 5d. Oren nu vanaf het achterhoofd naar achteren in een V zoals het poppetje, schedel iets langer; rest gelijk aan 5d. Wacht op Jordi.

### [v0.0.64] - Lama fase 2: silhouet ronde 5f (kop van het poppetje)
- Jordi: de kop van 5e was "anders" dan het goedgekeurde poppetje. De kop is nu overgetrokken van het poppetje (dekkingskaart uit dezelfde camera, max. 1 px afwijking), de achterrand van de hals loopt recht door; rest gelijk aan 5e. Les: een goedgekeurd poppetje is de specificatie en wordt overgetrokken, niet hertekend (`docs/lessen/SPRITE_OPDRACHT.md` §2). Wacht op Jordi.

### [v0.0.65] - Nachtaap fase 3: richting en pose
- Fase 3 = muriqui (Jordi): gezicht, lange armen en benen; rechtop/zwevend; kleurpatroon van de lijn blijft; sinistere ogen (kleiner); spiraalstaart met bladeren. Lore: kanaliseert planten en takken met psychische kracht.
- Pose naar Jordi's krabbel goedgekeurd: horizontaal zwevend, arm en been omhoog om een onzichtbare tak, healerhand met de palm naar de tegenstander (lijf 40° / kop 80°). 3D-poppetje `docs/concept/sprites/nachtaap_fase3/pop3d/muriqui3d.py`.
- Handen in 3D mislukt (alle varianten afgekeurd); volgende sessie: handen als pixelzones naar een echte sprite-hand (Gen 1-Drowzee). Overdracht onderaan `nachtaap_fase3/SPEC.md`.
- Lessen in `SPRITE_WERKWIJZE.md`: "Vóór elk vel naar Jordi" (harde regel), ellipsoïde-poppetje faalt bij dynamische poses en handen, referentie van Jordi = die afbeelding, kenmerken zelf tellen.

### [v0.0.66] - Uyuni-Silicobra: frontsprite ronde 2
- Maker-agent ronde 1 en 2 in `docs/concept/sprites/silicobra_uyuni/ronde1/` en `ronde2/`. Ronde 2: barstnet i.p.v. bakstenen, ronde pekelzak i.p.v. edelsteen, oogring terug met half lid, gekleurde buitenlijn (Jordi: "vooral de buitenste lijn is te zwart"). Wacht op Jordi.

### [v0.0.67] - Sprite-werkwijze afgedwongen (keurslot)
- Jordi: "het is elke keer opnieuw dat we instructies vastleggen die je elke keer opnieuw weer overslaat" → "doe allemaal".
- Keurslot: `.claude/settings.json` + `.claude/hooks/sprite_keurslot.py` (PreToolUse op SendUserFile): geen afbeelding uit `docs/concept/sprites/` naar Jordi zonder `<bestand>.keuring.md` met bron, 8×/1× en `Oordeel: PASS`.
- Keurvel: `tools/grounded/keurvel.py` (werk naast bronnen op 8× en 1×, licht/donker, close-ups, keuringssjabloon).
- `SPRITE_WERKWIJZE.md`: korte Checklist bovenaan (keurslot, keurvel, referentie per onderdeel, één afwijking = niet sturen, keurder per mijlpaal, ritme, gereedschap per onderdeel); de rest is naslag.

### [v0.0.68] - Uyuni-Silicobra: frontsprite ronde 3
- Pekelzak kleiner en los van de staart, kuif links loopt geleidelijk uit (39 px; de rest pixel voor pixel gelijk aan ronde 2). `docs/concept/sprites/silicobra_uyuni/ronde3/`.

### [v0.0.69] - Lama fase 2: silhouet ronde 6 (model overgetrokken)
- Jordi keurde 5f af (lijf en poten weken flink af van het model). Verse maker trok het hele silhouet over van het poppetje (max. 1 px afwijking, alleen korrels weg). Wacht op Jordi.

### [v0.0.70] - Uyuni-Silicobra: frontsprite ronde 4 (halsband)
- Ronde 3 afgekeurd (kuif brokkelt af, zak als aanhangsel); bespreking in `docs/concept/sprites/silicobra_uyuni/bespreking/`. Besloten (Jordi): de pekel wordt een **halsband**. Ronde 4 (vanaf ronde 2): slordige pixel weg, nek terug naar het originele silhouet met een volle turquoise band; kop, voet en krul pixel voor pixel ronde 2.

### [v0.0.71] - Lama fase 2: silhouet ronde 6 goedgekeurd, kleurronde 4 gestart
- Jordi keurde ronde 6 goed ("zolang de staart maar definieerbaar blijft"; schokken gladstrijken in het spritewerk). Kleurronde 4 gestart: verse maker na een Game Freak-studie, wol als één zachte massa, staart leesbaar, drie oogvarianten (Numel-basis, Slakoth-droogheid, zwaar lid).

### [v0.0.72] - Uyuni-Silicobra: frontsprite ronde 5
- A: halsband 1 px hoger onder de kin. B (test): A plus een scheidingslijn tussen kop en zoutkuif. `docs/concept/sprites/silicobra_uyuni/ronde5/`.

### [v0.0.73] - Uyuni-Silicobra: frontsprite ronde 6
- Vanaf 5A: de gezichtslijn van de originele Silicobra terug in een zachte grijs-okertint; halsband aan de bovenkant 1–2 px hoger, onderkant gelijk. `docs/concept/sprites/silicobra_uyuni/ronde6/`.

### [v0.0.74] - Uyuni-Silicobra: frontsprite goedgekeurd
- Jordi: "ronde 6 uitstekend en akkoord". Frontsprite (frame 1) bevroren in `docs/concept/sprites/silicobra_uyuni/af/silicobra_uyuni.png` (64×64, 15 kleuren, transparency=0). Lessen van de zes rondes in `docs/lessen/SPRITE_WERKWIJZE.md` (Regional forms). Stand van zaken in CLAUDE.md bijgewerkt.
- Nog te doen: frame 2 (mond open), rugsprite, icoon, shiny, naam en data; de nieuwe evolutie; de ability.

### [v0.0.75] - Naam evolutie: Saltaconda
- De nieuwe evolutie van de Uyuni-Silicobra heet **Saltaconda** (salt + anaconda, dé slang van Zuid-Amerika). Ontwerprichting en type nog open (`docs/concept/sprites/silicobra_uyuni/ONTWERP.md`).
- Gewijzigd (Jordi): de naam wordt **Salticonda** ("vind ik net wat lekkerder bekken").

### [v0.0.76] - Salticonda: richting + eerste schetsen
- Besloten (Jordi): Salticonda wordt **Ground/Electric**, een bulky wall (HP en Def), in de geest van Runerigus: een eigen vorm met inspiratie van Sandaconda (zoutheuvel met pekelringen, hints naar een accu). `docs/concept/sprites/salticonda/` met SPEC.md en vier ruwe schetsen op de Sandaconda-sprite.

### [v0.0.77] - Kolibrie pre-evo: echt 3D-model in Blender
- Numpy-model (opgeblazen profiel, ronde kop, ronder lijf, K1-R2b) geprobeerd en verlaten: van opzij gezien plat en van alle kanten vreemd.
- `docs/concept/sprites/kolibrie_pre/blender/`: model in Blender (bpy) als één huid (smooth union): bolletje-lijf met ingewerkte vleugels, kop zonder nek, kort staartje, langere naaldsnavel; vel met rondom-renders en 3/4-standen naast Fletchling, Starly en Taillow. Foto's 6 en 7 van Jordi beschreven in `referenties/`.
- Lessen in `docs/lessen/SPRITE_WERKWIJZE.md` (profielkop is geen 3/4, silhouet als omtrek over de render tonen, model niet ongevraagd wijzigen).

### [v0.0.78] - Salticonda: silhouetronde 1
- Drie silhouetvarianten op Ekans als skelet, met de anaconda-foto's van Jordi als bron voor de kop (`docs/concept/sprites/salticonda/silhouet1/`): A 4 windingen + kop bovenop, B laag en breed + kop vooraan, C Ekans-houding met staart omhoog.

### [v0.0.79] - Lama fase 2: kleur ronde 4b
- Verse keuring van ronde 4: NEE (wol vlak, staart bultje, doek als koffer, oog als streepje). Ronde 4b verwerkt de 9 reparaties: zachte wolmassa met licht linksboven en wolbogen, staartpluim, doek met plooi, één droog oog (lid B + iris C), verre poten gescheiden met kleur. Wacht op Jordi.

### [v0.0.80] - Lama fase 2: kleur ronde 4c
- Jordi vond 4b beter maar het lijf nog een "flakke plank" en het oog "un-pokemon like". Ronde 4c: lijf en hals als overlappende wolbollen (zoals Mareep/Flaaffy), oog met zwaar vlak bovenlid, donkere iris met lichtje en lama-wimpers. Wacht op Jordi.

### [v0.0.81] - Salticonda: silhouetronde 2
- Vanaf A: bulkier (±2150 px, voet ±55 px breed), één doorlopende kegelomtrek, kop van A bevroren (5 px omhoog). D = 4 windingen, E = 3 dikke windingen (`docs/concept/sprites/salticonda/silhouet2/`).

### [v0.0.82] - Lama fase 2: kleur ronde 4d (hals)
- Jordi keurde lijf en oog van 4c goed; de hals mocht "nog ietsje meer". Ronde 4d: drie overlappende wolbollen op de hals met zachte bogen in de omtrek, de rest gelijk aan 4c. Wacht op Jordi.

### [v0.0.83] - Lama fase 2: kleur ronde 4e (hals)
- Jordi vond de hals van 4d "teveel buis achtig". Ronde 4e: vanaf de hals van 4c één zachte wolmassa met een kraagje vóór boven de halsband, geen gestapelde bollen. Wacht op Jordi.

### [v0.0.84] - Lama fase 2: kleur ronde 4f (hals)
- Jordi: "klein beetje meer nog". Hals iets voller: bredere lichtmassa, diepere schaduwkant, een pluk achter en een vollere kraag vóór. Wacht op Jordi.

### [v0.0.85] - Lama fase 2: kleur ronde 4g (hals)
- Jordi: de pluk achter op de hals van 4f was een "gekke uitstulping"; hals bolliger met een bol links onderaan. Ronde 4g: uitstulping weg, drie ronde overlappende wolbollen met een borstbol vóór boven de halsband. Wacht op Jordi.

### [v0.0.86] - Lama fase 2: kleur ronde 4h (hals)
- Jordi: de nek vooral "aan de binnenkant wat meer fluffy kleuren", silhouet niet veranderen. Ronde 4h: wolstructuur van het lijf doorgezet in de hals (lichte wolvlekken, krulhaakjes), silhouet gelijk aan 4g. Wacht op Jordi.

### [v0.0.87] - Salticonda: kleurronde 1 (A en E)
- A en E ingekleurd met het palet van de Uyuni-Silicobra (silhouetten bevroren, alpha-diff 0): buisvormige windingen met licht van linksboven, turquoise pekelringen in de gleuven, zoutkorst met Y-naden, kop met half oog, anacondastreep en lichte snuit, gebandeerde staart met turquoise punt. `docs/concept/sprites/salticonda/kleur1/`.

### [v0.0.88] - Lama fase 2: frontsprite af
- Jordi keurde kleur ronde 4h goed; verse eindkeuring: af na 6 px (nagels, handschoen). Frontsprite fase 2 staat in `docs/concept/sprites/lama/fase2/af/lama.png`. Volgende: fase 3 (lama met bombín). Lessen in `docs/lessen/SPRITE_WERKWIJZE.md`.

### [v0.0.89] - Idee: koningstiran met Inca-kroon
- Nieuw idee van Jordi in `docs/concept/IDEEEN.md`: een Pokémon naar de tropical royal flycatcher (koningstiran) met een Inca-hoofdtooi (mascaypacha). Uitgewerkt door Claude: het echte dier, de Inca-koppeling, kuif dicht/open als sprite-animatie, geslachtsverschil, lijn- en type-opties. Nog niets besloten.
- Brainstorm erbij: verwante vogels (tirannen met verborgen kroon, rotshaan, parasolvogel, zonneral, bergcaracara, incastern, kuifkardinaal) en vier lijnvoorstellen.

### [v0.0.90] - Lama fase 3: poppetje ronde 3 (eigen pose)
- Fase 3 (3Y, cholita-luchadora) gestart volgens SPRITE_WERKWIJZE: nieuw poppetje `docs/concept/sprites/lama/ontwerp/fase3_r3.py` met de goedgekeurde lamakop en kaarsrechte hals van fase 2, bombín, pony, vlechten met tullma's, brede halsband met 7 pompons, manta, pollera en windsels.
- Jordi: "ik wil wel een iets andere pose dan fase 2" → vier pose-opties (A geworteld 32°, B uitval, C bijna frontaal, D zij met de kop naar je toe); advies A. Vel `ontwerp/vel_fase3_ronde3.png`, naar Jordi.

### [v0.0.91] - Lama fase 3: poppetje ronde 4 (pose C, worsteloutfit)
- Jordi koos pose C. Nieuw `docs/concept/sprites/lama/ontwerp/fase3_r4.py`: grotere bombín, dikke gevlochten vlechten over de schouders naar voren, gelijke windsels om beide voorpoten (gouden manchetten), intocht-cape met knoop, gouden kampioensriem, worstelrok; variant Y met singlet. Vel `vel_fase3_ronde4.png`, naar Jordi (advies X).

### [v0.0.92] - Lama fase 3: poppetje ronde 5 (franje, X of Y)
- Foto's 9 en 10 (cholitas luchadoras) in `docs/concept/sprites/lama/referenties/`. Besloten: beide geslachten krijgen hetzelfde ontwerp (zoals Gardevoir, Meowscarada, Primarina), maar geen volledige jurk.
- `fase3_r4.py`: franje-opties (manta-franje, franje + kant onder de rok, beide) voor X (bont) en Y (blauw worstelpak); vel `vel_fase3_ronde5.png`, naar Jordi.

### [v0.0.93] - Lama fase 3: ontwerp Y bevroren, bron silhouet
- Jordi koos Y (blauw worstelpak) zonder franje. Bron voor het silhouet in `docs/concept/sprites/lama/fase3/silhouet/` (`bron.py`, model 50 %: 1265 px, box 35×62) met controlevellen; op 64 px lopen de voorpoten in pose C samen, vraag aan Jordi.

### [v0.0.94] - Salticonda: ronde 2 (3/4, nieuwe kop, staart als zoutkegel)
- Nieuw 3/4-lijf met drie dikke windingen als ellipsen, doorbuigende pekelringen, een grotere anaconda-kop met Sandaconda-neusbult en ouder half oog; kopvariant A (koepel) en B (kroon van zoutplaten); staart als klein zoutkegeltje met pekelringen. `docs/concept/sprites/salticonda/kleur2/`.

### [v0.0.95] - Lama fase 3: silhouet ronde 1 (pose C2)
- Pose C2 (lijf 45°) gekozen. Maker trok het model over: `docs/concept/sprites/lama/fase3/silhouet/ronde1.txt` (1286 px, alles ≤ 1 px van het model, 0 korrels). Op 64 px: voorpoten één blok, formaat maar 9 % boven fase 2; vraag aan Jordi.

### [v0.0.96] - Lama fase 3: buffer (buffstudie + hals/kop-varianten)
- Gen 3-buffstudie (`docs/concept/sprites/lama/fase3/buffstudie/gen3_buff.png`) en varianten met kortere, dikkere hals en relatief kleinere kop (`fase3/silhouet/vel_buff.png`): V2 = 1,42× fase 2. Geforceerd perspectief in het poppetje werkte niet. Naar Jordi (advies V2).

### [v0.0.97] - Lama fase 3: breder zonder de verhoudingen te veranderen
- V1–V3 afgekeurd ("raar en komisch"). Nieuwe knop `breed` in `fase3_r4.py`: lijf, hals en poten alleen dikker, lengtes gelijk; vel `docs/concept/sprites/lama/fase3/silhouet/vel_breder.png` (W1–W3, tot 1,27× fase 2). Naar Jordi.

### [v0.0.98] - Lama fase 3: silhouet ronde 2 (W3)
- Jordi koos W3 ("de cholitas zijn best stompig ook qua bouw"). Maker trok het model opnieuw over: `docs/concept/sprites/lama/fase3/silhouet/ronde2.txt` (1512 px, 1,28× fase 2, alles ≤ 1 px van het model, 0 korrels). Naar Jordi.

### [v0.0.99] - Salticonda: nieuwe kop in 3/4 (kleur3 → 3c)
- Kleur2 afgekeurd (misvormde koppen, zijaanzicht). Lijf van kleur1-E bevroren; alleen de kop opnieuw, op de Silicobra-Uyuni-kop als skelet in dezelfde 3/4-hoek, iets groter, met Sandaconda-neusbult. Jordi over kleur3: "veel beter de goede kant op". 3b: zouttextuur op de kuif (goed), maar kuif kleiner (afgekeurd). 3c: kuif +19% t.o.v. kleur3 (kraag van zoutplaten naar achteren), neusgaten terug. `docs/concept/sprites/salticonda/kleur3*/`.
- Ability-richting (Jordi): één ability met immuniteit voor Ice én Water die hem oplaadt (zout smelt ijs, water + zout = pekel); details en naam later (`docs/concept/sprites/silicobra_uyuni/ONTWERP.md`).

### [v0.0.100] - Lama fase 3: kleur ronde 1/1b (intern) en kopstudie
- Kleurrondes 1 en 1b (`docs/concept/sprites/lama/fase3/kleur/`) intern: bombín en vlechten lazen op 1× niet, want ze waren in het model te klein (vlechten lagen in de dikke hals). Kopstudie `fase3/kopstudie/vel_kopstudie.png`: grotere bombín naar links, dikkere zichtbare vlechten, kop 1,0/1,12/1,2. Naar Jordi.

### [v0.0.101] - Lama fase 3: silhouet ronde 3 (sprite-overdrijving kop)
- Ontwerp blijft; alleen de spritebron krijgt kop 1,2×, grotere bombín naar links en zichtbare vlechten. Verse maker trok over: `docs/concept/sprites/lama/fase3/silhouet/ronde3.txt` (1488 px, alles ≤ 1 px van de bron, 0 korrels). Naar Jordi.

### [v0.0.102] - Salticonda: kleur3e en kleur3d
- Jordi: kleur3 heeft de beste kuif en neus; 3b/3c afgekeurd. kleur3e = kleur3 met alleen de zouttextuur van 3b op de kuif (vorm identiek). kleur3d = kleur3 met dezelfde kuif 1,1× hoger/breder (1,32× oppervlak), sprite 3 px omlaag, neus en lijf ongewijzigd.

### [v0.0.103] - Salticonda: kleur3f (kop past bij het lijf)
- Jordi koos 3e. 3f: schaduwkant van de kop even diep als op de windingen (zelfde tinten/stappen), slagschaduw op de bovenste winding onder kaak en halsband; 75 px, alleen tinten, silhouet/kuif/neus/oog ongewijzigd.

### [v0.0.104] - Salticonda: onafhankelijke keuring
- Keuring van kleur3f (`docs/concept/sprites/salticonda/keuring/KEURING.md`): geslaagde regionale vorm (herkenbaar idee, ander materiaal/functie, verklaard door de regio, evolutie vergroot het kenmerk), maar 4 kleine FAILs: rechte runs in de ringen, onderrand te licht, staart leest niet op 1×, raakt de bovenrand. Zes smaakvragen voor Jordi.

### [v0.0.105] - Lama fase 3: kleur rondes 2–3 (alleen sprite)
- Terug naar het goedgekeurde silhouet ronde 2 (spritebron/silhouet ronde 3 vervallen). Kleur ronde 2/2b/3 in `docs/concept/sprites/lama/fase3/kleur/`: kop in de sprite ±1,25× groter dan het silhouet, neutrale droge lamablik, grotere bombín, vlecht met krullen, poten afgewerkt. Ronde 3 naar Jordi.

### [v0.0.106] - Salticonda: kleur3g (reparaties keuring + Electric-hint)
- Ringen en halsband zakken in het midden door (runs ≤8 px), donkere onderrand, nieuwe staart (5 px dik, pekelband, eindigt als zoutkegeltje), sprite 2 px omlaag (2 rijen lucht boven), Electric-hint: warm lichtgele glans op de halsband (paletindex 15). 207 px; kop, kuif, neus, oog en korst gelijk aan 3f.

### [v0.0.107] - Salticonda: frontsprite goedgekeurd
- Jordi: 3g "bijna helemaal goed", met de staart van 3f. kleur3h = 3g + staart van 3f, vastgelegd als `docs/concept/sprites/salticonda/af/salticonda.png` (64×64, 16 kleuren, transparency=0). Stand van zaken in CLAUDE.md bijgewerkt.
- Nog te doen voor de lijn: frame 2, rugsprites, iconen, shinies, data; de ability (naam en effect).

### [v0.0.108] - Werkwijze: eerst de dex met alleen frontsprites
- Jordi: "Ik wil eerst gewoon een pokedex maken met alleen een 1e frontsprite". Vastgelegd in `docs/concept/SPRITE_PLAN.md` en de Stand van zaken: elke nieuwe soort eerst alleen frame 1; frame 2, rug, icoon en shiny later voor de hele dex in één ronde.

### [v0.0.109] - Lama fase 3: kop overgetrokken van het model (kleur ronde 4/4b)
- Kop-overtrekbron `docs/concept/sprites/lama/fase3/kleur/kopbron/` (model, kop uniform 1,25× om de oorpunten); de maker trok de kop cel voor cel over (ronde 4) en maakte daarna alleen het oog leesbaar (ronde 4b). Lijf, kleding en poten gelijk aan 2b. Naar Jordi.

### [v0.0.110] - Nachtaap fase 3: 2D-model (muriqui-kop en achtervoeten)
- Buiten Blender (Jordi): kop en achtervoeten overgeschilderd op de Blender-render (`docs/concept/sprites/nachtaap_fase3/model2d/overschilder.py`); pose, lijf, armen, healerhand en staart ongewijzigd.
- Muriqui-gezicht naar foto 4/5: donker schild met rechte wenkbrauwlijn, kleine lichtblauwe ogen dicht bij elkaar, lichte neusrug naar een brede snuit, rechte mond, donkere kin, korte maansikkel.
- Voeten: bovenste grijpt als haak om de onzichtbare tak (tenen als want, grote teen tegenover), onderste hangt slap met losse grote teen.
- Vertaalbaar naar de sprite (les lama): kop 1,3× en alle gezichtsdelen ≥ ±2 px op 64; controle `model_64.png`, vel `vel_model.png` (keurder: maten verwerkt).

### [v0.0.111] - Lama fase 3: kleur ronde 5 (A en B, luie blik)
- Oogstudie (Slakoth, Slaking, Camerupt) en nieuw oog: zichtbaar zwaar bovenlid, oogwit, kleine pupil, "nonchalant en unimpressed". Twee versies: A (kop 1,25×, hals blijft, lijf ±7 % kleiner) en B (lijf gelijk, kop 1,1×); vel `docs/concept/sprites/lama/fase3/kleur/vel_ronde5.png`. Naar Jordi.

### [v0.0.112] - Lama fase 3: A gekozen, kleur ronde 5A2
- Jordi koos A. Vlechten terug naar zwart zoals het model; oog lui in plaats van boos (licht lidvlak, lidlijn dalend naar buiten, meer oogwit). `docs/concept/sprites/lama/fase3/kleur/ronde5A2/`. Naar Jordi.

### [v0.0.113] - Lama fase 3: kleur ronde 5A3 (hoed, oog)
- Bombín 1,2× en lager, aansluitend op de vlechten; oog terug naar 5A met een lichter lidvlak. `docs/concept/sprites/lama/fase3/kleur/ronde5A3/`. Naar Jordi.

### [v0.0.114] - Lama fase 3: oog goedgekeurd, hoed 1 px lager (5A4)
- Jordi keurde het oog van 5A3 goed. Ronde 5A4: bombín 1 rij lager, vlecht begint onder de rand. `docs/concept/sprites/lama/fase3/kleur/ronde5A4/`. Naar Jordi.

### [v0.0.115] - Lama fase 3: kleur ronde 5A5 (bombín links, verre achterpoot)
- Bombín links in hoedtinten en 2 px korter; verre achterpoot met volume. `docs/concept/sprites/lama/fase3/kleur/ronde5A5/`. Naar Jordi.

### [v0.0.116] - Kolibrie pre-evo: frontsprite af
- Stand A van het Blender-model gekozen (één oog, snavel langer en open, kop iets omhoog); silhouet direct uit de render.
- Kleur in 10 rondes met maker-agents en drie onafhankelijke keuringen: Starly-oog (iris en Combusken/Latias geprobeerd, terug naar Starly), opgeschoond tot ≤3 tinten per kleurgroep, contrast als Taillow, belijning zonder wisselende zwart/donkerlila, ronde vleugelschaduw, kleine pootjes in perspectief, holle hals naar bolle buik (foto 8 van Jordi).
- Allerlaatste keuring: kleur en Dragonfly Cave PASS na 8 px. Af: `docs/concept/sprites/kolibrie_pre/af/kolibrie_pre.png`.
- Afspraak (Jordi): frame 2, rugsprite, icoon, shiny, naam en data komen later voor alle soorten samen; eerst designs met frontsprites (CLAUDE.md, SPRITE_WERKWIJZE.md).
- Spritelessen samengevat in één pagina `docs/lessen/SPRITE_KERN.md` (Jordi: "vat de lessen echt enorm samen"); CLAUDE.md en de oude spritebestanden verwijzen ernaar, de rest is naslag.
- `docs/lessen/SPRITE_WERKWIJZE.md` compact herschreven (stappentabel + commando's); oude versie in `docs/lessen/naslag/SPRITE_WERKWIJZE_oud.md`.
- `docs/lessen/SPRITE_WERKWIJZE.md` compact herschreven (stappentabel + commando's); oude versie in `docs/lessen/naslag/SPRITE_WERKWIJZE_oud.md`.
- Blender-model is geen vereiste (Jordi): foto of model, wat werkt (SPRITE_KERN, SPRITE_WERKWIJZE).

### [v0.0.117] - Lama fase 3: eindkeuring + reparaties (ronde 5A7)
- 1 px bombín (5A6); verse eindkeuring met extra aandacht voor de poten: af na 7 kleine reparaties (28 px), uitgevoerd in `docs/concept/sprites/lama/fase3/kleur/ronde5A7/`. Naar Jordi.

### [v0.0.118] - DJ Rotom: bron en silhouet 1
- DJ Rotom opnieuw begonnen volgens `docs/lessen/SPRITE_WERKWIJZE.md`, met Jordi's bron (Pokopia-render) in `docs/concept/sprites/dj_rotom/referenties/` en een `SPEC.md`.
- Silhouet 1 (64×64): de bron direct verkleind (60×45, ±1750 px, zo groot als Frost/Wash); alleen de bliksem-noot en de spits met de hand dikker gemaakt (32 px). Vel: `docs/concept/sprites/dj_rotom/silhouet1/vel_silhouet1.png`. Wacht op Jordi.

### [v0.0.119] - Lama fase 3 frontsprite af
- Jordi keurde ronde 5A7 goed: `docs/concept/sprites/lama/fase3/af/lama3.png` (+ `normal.pal`, `vel.png`). Buffe, stompige cholita-luchadora-lama in pose C2 met bombín, zwarte vlechten, blauw worstelpak, cape, kampioensriem, rok in drie ruches en aguayo-windsels; kop 1,25× van het model, droge nonchalante blik. Nog: frame 2, rug, icoon, shiny, naam/data.

### [v0.0.120] - DJ Rotom: silhouet 2 (sterker perspectief)
- Jordi: "misschien iets meer perspectief als in pronounced vormen?" en "ik vind de bron juist driekwart". Het 3/4 van de bron sterker gemaakt door de bron zelf te vervormen (`docs/concept/sprites/dj_rotom/silhouet2/perspectief.py`): de nabije rechterspeaker groter, de verre linkerspeaker kleiner, boven- en onderlijn kantelen mee en de kop blijft breed. Drie sterktes A/B/C in `silhouet2/vel_perspectief.png`; de bliksem wordt na de keuze weer met de hand dikker gemaakt.

### [v0.0.121] - DJ Rotom: silhouet bevroren
- Jordi: "prima! ga maar in kleuren. Bliksem noot mag idd dikker dan". Variant B (mijn advies) met de bliksem-noot met de hand dikker (15 px) is bevroren: `docs/concept/sprites/dj_rotom/silhouet_af/silhouet.png`. Stijlnorm voor de kleur: de Rotom-vormen die al in de game zitten (Jordi: "gebruik vooral de stijl van de rotom sprites die al in de game zitten he").

### [v0.0.122] - Nachtaap fase 3: model af, silhouet ronde 1
- Model in drie stappen met Jordi: beide poten in één stuk met de schaduw van de render, voeten als want (naar Jordi's foto); staart gekanteld; kop meer driekwart, gezicht 1,2×, grote maan; lichtblauwe gloed om de healerhand (vlakke banden + omlijning, zoals Reuniclus; studie `referenties/psychische_effecten.png`). Maan (nog groter) en rugpatroon (op de rug, mee met de pose) volgen in de sprite.
- Silhouet ronde 1 (`docs/concept/sprites/nachtaap_fase3/silhouet/`): model overgetrokken op de 50%-dekking, 1796 px, 0 korrels, alles ≤ 1 px van het model; spiraalspleten < 1 px gevuld (windingen als lijnen in de kleur). Onafhankelijke keurder: één reparatie (staartrand).

### [v0.0.123] - DJ Rotom: kleur1 + grotere kop (silhouet 3)
- Kleur1 (maker-agent): gloed, game-Rotom-oranje (de bronkleur lag er vrijwel op), speakers, ogen en bliksem goed; het gezicht was te smal (kopvoorkant ±13 px), met een te klein display. Teruggestuurd.
- Jordi: "ja dan moet het middenstuk misschien wat groter om de ogen enzo goed te kunnen uitbeelden". Silhouet 3: kop-kubus + spits in de bron vergroot (×1,15 / ×1,25 / ×1,35), bliksem houdt zijn maat, rechterspeaker blijft ervóór; daarna dezelfde perspectiefvervorming (B). Vel: `docs/concept/sprites/dj_rotom/silhouet3/vel_kop.png`.

### [v0.0.124] - DJ Rotom kleur2–4
- Kleur2: kop ×1,25 in de sprite (Jordi: "silhouet naar sprite is niet 1 op 1 te vertalen"), varianten A/B voor het display; onafhankelijke keuring (`kleur2/KEURING.md`) koos B, met 5 reparaties.
- Kleur3: reparaties (kop in 3/4, conussen met stofkap, hoek rechtsonder, snoer, schaduw).
- Kleur4: hogere bliksem (y10–25, twee knikken, witte achtste noot) en de ogen pixel voor pixel naar het Frost-sjabloon (Jordi: "het zijn nog geen typische rotom ogen"). Les in `SPRITE_OPDRACHT.md`.

### [v0.0.125] - DJ Rotom kleur5 (Rotom-consistentie)
- Jordi: "best goed al, laat een agent het met de andere rotom sprites vergelijken en kijken of er dingen zijn die consistent zijn die in deze sprite missen". Analyse: `docs/concept/sprites/dj_rotom/kleur4/CONSISTENTIE.md`.
- Kleur5 (`kleur5/dj_rotom.png`): zwarte binnenlijn aan de schaduwkant, vrije spits van 10 px (bliksem 3 px omhoog), twee losse tandjes, hooglicht als vlekjes (4,5%), oranje/wit/grijs op de exacte game-waarden. Open voor Jordi: gloed voller, navy of grijs, extra plasma, verticale plek; daarna shiny, frame 2, rug, icoon.

### [v0.0.126] - DJ Rotom frontsprite af
- Verse eindkeuring PASS (`docs/concept/sprites/dj_rotom/kleur5/EINDKEURING.md`): op 1× een vorm uit dezelfde game als de zes Rotoms. Aanbevelingen uitgevoerd: naden tussen kop en kasten zwart (zoals Frost/Mow), equalizertoppen eigen groen zodat ze in de shiny niet perzik worden (46 px).
- Af: `docs/concept/sprites/dj_rotom/af/dj_rotom.png` (frame 1). Volgende: shiny, frame 2, rug, icoon, data.
- Les in `SPRITE_WERKWIJZE.md`: consistentie-analyse tegen de bestaande vormen bij vormen van een bestaande soort.

### [v0.0.127] - DJ Rotom hoger in het vak, zweeft
- Jordi: "kan die nog hoger dan?" De frontsprite is 4 px omhoog geschoven (pixels ongewijzigd) en staat nu net zo in het vak als Frost (boven y3, onder y58).
- Jordi: "hij hoort te zweven". In deze build krijgt elke tegenstander een schaduw (Gen 4-stijl); met `enemyMonElevation` > 0 zweeft de sprite erboven. Bij het invoeren: elevation ±6 zoals Frost, schaduw breed genoeg voor de speakers (genoteerd in `dj_rotom/SPEC.md`).

### [v0.0.128] - Idee: roomkleurige specht (Electric/Flying)
- Jordi's idee (cream-colored woodpecker, "net Pikachu") met Claude's haakjes in `docs/concept/IDEEEN.md`: convergente evolutie in plaats van pikaclone, drie bronnen voor de elektriciteit (telegraaflijn van Rondon, piëzo-elektrisch hout, bliksembomen), evolutie naar een kastanjebruine vorm (*Celeus elegans*), naam via *pica-pau*.

### [v0.0.129] - Specht: mimicry en naam Picapau
- `docs/concept/IDEEEN.md`: Mülleriaanse mimicry als reden voor de Pikachu-gelijkenis; Picapau genoteerd als favoriete naam (Jordi).

### [v0.0.130] - Specht: convergente soort
- `docs/concept/IDEEEN.md`: Picapau is een convergente soort van Pikachu (zoals Wiglett/Toedscool), dan via kleur en tekening in plaats van vorm; mimicry als optionele reden.

### [v0.0.131] - Specht: convergent is een fan-term
- `docs/concept/IDEEEN.md`: na Bulbapedia-check: "convergent species" is een fan-term, officieel gaat het om toevallige gelijkenis; haakje via de World Pokémon Ecological Society; mimicry staat lager.

### [v0.0.132] - Specht: stroombronnen samen, Raichu-achtige evolutie
- `docs/concept/IDEEEN.md`: roffelen + droog hout + bliksembomen samen, met een dorp dat op Picapau draait; evolutie die (net als Toedscruel bij Tentacruel) minder op Raichu lijkt, met de spechtentong als bliksemstaart.

### [v0.0.133] - Parallelle takken samengevoegd, changelog hernummerd
- De acht takken die naast elkaar liepen (lama, wasbeer, nachtaap, kolibrie pre-evo, Uyuni-Silicobra/Salticonda, DJ Rotom, koningstiran, specht) zitten nu in `main`. Elke tak telde vanaf v0.0.23 zelf door, waardoor dezelfde nummers vaak voorkwamen; alle secties staan nu op volgorde van hun commitdatum met unieke nummers (v0.0.24–v0.0.132). Inhoud ongewijzigd.
- `docs/lessen/SPRITE_WERKWIJZE.md` is de compacte versie (met de keurslot-checklist bovenaan); de lessen die andere takken in de lange versie zetten, staan in `docs/lessen/naslag/SPRITE_WERKWIJZE_oud.md`.

### [v0.0.134] - Picapau: start spriteproces
- `docs/concept/sprites/picapau/`: SPEC (stap 0), Jordi's twee foto's en een vergelijkingsvel (Pikachu + vogel-sprites op 4×).

### [v0.0.135] - Picapau: 3D-model en stand B1
- `docs/concept/sprites/picapau/blender/picapau.py`: Blender-model (één huid, zoals de kolibrie-pre-evo): grote ronde kop, ronde rode wang, kuif met twee zwarte punten (Pikachu-oren) en rafelige achterkuif, vleugels dicht, beitelsnavel 40° omhoog, roodbruine steunstaart met knik, poten die uit het lijf groeien. Pose naar Jordi's foto's (schuin lijf). Jordi koos stand B1 (lijf 30°, kantel 8°); het silhouet uit die render wacht op zijn keuring. Een eerste silhouet geknipt uit een foto is afgekeurd ("slordig knipwerk").

### [v0.0.136] - Picapau: kleursprite ronde 5
- Kleur in 5 rondes (maker-agent) met een onafhankelijke keuring na ronde 3; versie B (23 px silhouetwijziging: snavelbasis, poten, buik) ligt bij Jordi: `docs/concept/sprites/picapau/kleur_r5/picapau.png`.

### [v0.0.137] - Picapau: sprite v2 (overgetrokken van het model)
- r5 afgekeurd ("volledig 2d ..."); model B1 bleef bevroren ("subliem"). Sprite v2 cel voor cel van de B1-render (`sprite_v2/bron/`: kleur + onderdelen per spritepixel), 6 rondes met Jordi's krabbel, verse keurder (r5 NIET GOED → 83 px reparaties → r6 GOED). Nieuw gereedschap: `tools/grounded/model_vs_sprite.py` (vergelijking model ↔ sprite per onderdeel vóór Jordi). Lessen in `docs/lessen/GRAPHICS.md`.

### [v0.0.138] - Picapau frontsprite af
- Jordi over r6/r7: staartpunt, buikvlek, donkerder geel, vleugelstip, kuif (suggestie keurder), snavel bleef ("snavel is prima"); "prima om een iets andere kleur te doen idd". Verse eindkeuring r7: GOED zonder reparaties. Eindversie: `docs/concept/sprites/picapau/af/picapau.png` (+ `normal.pal`). Smaakvragen (tenen, kuifstelen): Jordi "nee prima zo".

### [v0.0.139] - Les: changelog na main nummeren
- `docs/lessen/AGENTS.md`: vóór het pushen naar `main` eerst `main` mergen en de eigen changelogsecties achteraan nummeren (Jordi).

### [v0.0.140] - Olinguito v2: eerste schets
- Nieuwe start op Jordi's aanpak: meer echte olinguito, sinister, iets langere snuit, donker masker, 2 lange klauwen (Linoone), pose naar de boomfoto. Twee schetsen (staart omhoog/omlaag) met silhouet in `docs/concept/ontwerp/olinguito_v2/`, plus Jordi's referenties. Nog geen pixels.

### [v0.0.141] - Olinguito v2: ronde 2
- Staart omhoog gekozen. Profiel met één oog en één dominant oor, dunnere staart, kortere snuit (langer pas bij de coati), zacht masker i.p.v. wasbeerband, Linoone-klauwen, achterpoten onder het lijf naar voren, geen buikvlak. `docs/concept/ontwerp/olinguito_v2/schetsen_v2.png`.

### [v0.0.142] - Olinguito v2: ronde 3
- Rondere kop, langere staart (boog terug over de rug), asymmetrische poten zoals op de boomfoto (één voorpoot gestrekt, één opgetild; één achterpoot opgetrokken, één gestrekt). `docs/concept/ontwerp/olinguito_v2/schetsen_v2_ronde3.png`.

### [v0.0.143] - Olinguito v2: ronde 4
- Veel kleiner oog, kop in 3/4 naar de kijker (snuit uit het midden van het gezicht), groter oor. `docs/concept/ontwerp/olinguito_v2/schetsen_v2_ronde4.png`.

### [v0.0.144] - Olinguito v2: ronde 5
- Kopvorm naar Jordi's foto: druppel met ronde schedel en spitse snuit, warmbruine kruin, grijs gezicht, donkere streep langs het oog, oor met donkere rand. `docs/concept/ontwerp/olinguito_v2/schetsen_v2_ronde5.png`.

### [v0.0.145] - Olinguito v2: ronde 6
- Kop overgetrokken van Jordi's foto (neus omlaag, oog laag, hoog voorhoofd, oor bovenop), kleiner lijf, poten verder naar voren onder het lijf, roze voeten. `docs/concept/ontwerp/olinguito_v2/schetsen_v2_ronde6.png`.

### [v0.0.146] - Olinguito v2: ronde 7
- Pose diagonaler (diepte: borst dichtbij, romp ver weg), poten elk in een andere fase van de stap, zwart masker oog-tot-oog zoals Patrat (alleen rond het oog). `docs/concept/ontwerp/olinguito_v2/schetsen_v2_ronde7.png`.

### [v0.0.147] - Olinguito v2: ronde 8
- Achterpoten gehurkt zoals op de foto's (dikke gevouwen dij, lage hak, platte voet naar voren). `docs/concept/ontwerp/olinguito_v2/schetsen_v2_ronde8.png`.

### [v0.0.148] - Olinguito v2: ontwerp gekozen
- Na schetsrondes 5–11 en een 3D-poppetje (`docs/concept/ontwerp/olinguito_v2/scripts/pop3d.py`: bollen/ellipsoïden met kijkhoek, textuur voor masker/snoet) koos Jordi het ontwerp: driekwart op 52°, kop naar de foto, Zigzagoon-masker met duister oog, grijsbruine snoet, Linoone-klauwen, gehurkte achterpoten, lange staart dicht op het lijf. Vastgelegd in `ONTWERP.md` + `ONTWERP_GEKOZEN.png`.

### [v0.0.149] - Showcase-vel van alle afgeronde frontsprites
- `docs/concept/sprites/showcase/frontsprites_af.png`: de 16 afgeronde frontsprites, incl. nachtaap fase 3 (muriqui, `af/` overgenomen van branch `claude/zen-mendel-9u6x44`) (4x vergroot, werknaam + type) op één vel om te tonen. Cuyby is ronde 4 (de goedgekeurde; ronde 6 wacht nog). Opnieuw maken na nieuwe sprites: `python3 docs/concept/sprites/showcase/maak_vel.py <uit.png>` (lijst bovenin het script aanvullen).
- Keurslot laat `docs/concept/sprites/showcase/` door (verzamelvellen van al goedgekeurde sprites; Jordi: het slot is voor keuren, niet voor tonen).

### [v0.0.150] - Nachtaap fase 3: kleur tot en met arm en lijf
- Kleurrondes 1–1s (`docs/concept/sprites/nachtaap_fase3/kleur/`): volume naar het model, onderste been één vorm met het lijf, spiraal als losse Nazca-spiraal, healerhand met vingers en palm (Drowzee/Deoxys), lichtblauwe gloed, maan als sikkel.
- Opgeheven been 7 px naar rechts (Jordi koos uit +3…+11) zodat het uit de heup komt; rug, heup en bil daarop afgewerkt.
- Vuistarm naar Jordi's krabbels: volle mouw van vuist tot schouder met vloeiende randen, onderrand halverwege tussen ronde 1p en zijn boog (Jordi: "50%"). Basis: `kleur/ronde1s/`.
- Rugpatroon verkend en geparkeerd tot het lijf af was; richting: brede banden die als boog om het lijf lopen (fase 2, Furret, Dusclops).

### [v0.0.151] - Nachtaap fase 3: lijf af, rugpatroon loopt
- Na de arm: lijf eerst als één geheel (studie rug met front- en back sprites), daarna vormshading (borstkas, buik, heup; been uit de heup), staartwortel loopt door in de heup; dij −2; healerhand bevroren (vier vingers) in zilverblauw, gloed en ogen turkoois, pols uit de gloed. Basis: `docs/concept/sprites/nachtaap_fase3/kleur/ronde7c/`.
- Rugpatroon: drie rondes (wiggen, strepen, banden/ringen) afgekeurd; loopt nog (Jordi: "afronden betekent niet half werk").
- Lessen in `docs/lessen/SPRITE_WERKWIJZE.md` (referentie van Jordi per onderdeel, eerst opties via een agent, geen sterkte-varianten, plooien en massa's, staartwortel, retro hand).

### [v0.0.152] - Nachtaap fase 3: rugbanden naar Jordi's krabbel
- Ronde 5: de krabbel letterlijk overgetrokken (drie ')'-banden). Jordi: het is een krabbel, geen blauwdruk.
- Ronde 6 (`docs/concept/sprites/nachtaap_fase3/rugpatroon/ronde6/`): drie gelijke, ronde banden op gelijke afstand, 3 px in het midden, taps uitlopend; shading wit/lichtblauw/grijsblauw van licht naar schaduw. Keurder: eerst FAIL (2 px te dun), daarna opnieuw opgebouwd uit één vaste bandvorm.

### [v0.0.153] - Nachtaap fase 3: draaistanden rugbanden
- Ronde 7 (`docs/concept/sprites/nachtaap_fase3/rugpatroon/ronde7/`): de banden van ronde 6 tegen de klok in gedraaid in vier standen, 0°, 8°, 15° en 22°, zodat Jordi kan kiezen. Bij 30° kwamen er trappetjes in de banden; die stand is geschrapt.

### [v0.0.154] - Nachtaap fase 3: frontsprite in af/, linkeroog ter keuze
- Jordi koos stand D (22°) voor de rugbanden. `docs/concept/sprites/nachtaap_fase3/af/` bevat de frontsprite, het palet, het vergelijkingsvel en EINDKEURING.md.
- Eindkeuring: GOED. Geen harde fouten; de wijzigingen ten opzichte van het bevroren lijf zitten alleen in de rugzone.
- Linkeroog: drie opties in `af/oog/` (A, B, C). Het oog mist nu de glans en leest dof.

### [v0.0.155] - Nachtaap fase 3: frontsprite af
- Linkeroog D: het oog kreeg linksboven een glans en de iris is nu boven donker (2 px). Het is daarmee even opgebouwd als het rechteroog, maar 1 kolom smaller. De eindkeuring staat nu op GOED. `docs/concept/sprites/nachtaap_fase3/af/nachtaap_fase3.png` is de frontsprite.
- Nog te doen: frame 2, rugsprite, icoon, shiny, naam en data.

### [v0.0.156] - Great potoo: ontwerp gestart
- Nieuwe fakemon besloten: **great potoo** (urutau), losse soort met één stage, type **Ghost/Normal** (Jordi: "ik wil sowieso een great potoo", "laten we 1 stage doen"). Tweede stage die met een tak versmelt afgewezen: geen Pokémon-sprite heeft een ondergrond in beeld; de camouflage gaat via de twee frames (stil ↔ bek open), het verenpatroon en de data.
- Map `docs/concept/sprites/potoo/`: SPEC.md, Jordi's foto's in `referenties/`, posevel `pose_keuze.png` (A van voren, B zijaanzicht, C bek open; Gen 3-skelet Hoothoot/Noctowl/Natu/Xatu). POKEMON.md en FAKEMON_PITCH bijgewerkt.

### [v0.0.157] - Great potoo: ontwerp vastgelegd, 3D-poging afgebroken
- Ontwerpkeuzes vastgelegd in `docs/concept/sprites/potoo/SPEC.md`: lichte vacht met schorsvlekken, pikzwarte ogen (Drifloon), geestpaarse mond in een echte snavel, pose 3/4 met open bek op een onzichtbare tak.
- 3D-model (`model3d/`) afgekeurd ("begin maar helemaal opnieuw"); overdrachtsprompt voor een nieuw gesprek in `docs/concept/sprites/potoo/OVERDRACHT.md`; lessen in SPRITE_WERKWIJZE.md.

### [v0.0.158] - Great potoo: 3D afgekeurd, poppetje in lama-stijl
- Merge-tekens uit CHANGELOG.md en CLAUDE.md opgeruimd (potoo-secties hernummerd).
- SPEC met Jordi's punten van 5 nov: alleen zijn 5 foto's als bron (linkerhelft duo-foto = leidraad kop), snavel en ogen = kern, veertjes tussen de ogen, schattig + uncanny, lekker overdreven grote bek, ogen hoger, bron getrouw nagemaakt.
- 3D v2 (gespleten koepel, `model3d_v2/`) en v3 (snavel uit onderdelen, `model3d_v3/`) afgekeurd ("pacman zeehond", "stop met blender").
- Poppetje in lama-stijl door één maker-agent (`docs/concept/sprites/potoo/poppetje/`), rondes 1–4b met overgetrokken foto-omtrekken als controle en twee keurders; ronde 3 de beste tot nu toe (Jordi), ronde 4 (kop vlakker, kaak naar voren, ogen hoger) bouwt daarop. Vel open snavels uit echte sprites: `potoo/referenties/open_snavels_sprites.png`.

### [v0.0.159] - Great potoo: poppetje rondes 6–14 en eerste frontsprites
- Poppetje als 2D-vectortekening (met de hand overgetrokken, geen fotopixels): kop/muil/snavel uit de leidraad (ronde 7), lijf naar Jordi's lichaamsvorm-illustratie (ronde 8), daarna rondes 9–14 op blinde tests (agent zonder context ziet alleen het plaatje). Diagnose ronde 12: schorspatroon verhoogt de herkenning (55 → 70% potoo), roze vs. paarse muil maakt weinig uit. Beste: `docs/concept/sprites/potoo/poppetje/ronde14_spritehoek.png` (50–65% potoo).
- Frontsprite 64×64 (frame 1, bek open): `docs/concept/sprites/potoo/sprite/ronde1–3/`. Blinde tests: r1 vis/beluga, r2 uil/potoo 15–45%, r3 duif 40% / potoo 45%.
- Werkwijze: blinde test per ronde met neutrale bestandsnaam (lessen in `docs/lessen/SPRITE_WERKWIJZE.md`).

### [v0.0.160] - Great potoo: vorm met Jordi's schetsen, overtrek, overdracht
- Studie grote open snavels (`potoo/referenties/GROTE_SNAVELS_STUDIE.md`); driekwart-tekenbasis en vormschetsen 5–7 naar Jordi's schetsen (kop voorover, nekboog, oog op fotopositie); kopvorm (schets 6) goedgekeurd.
- Overtrek van de bekrand (goedgekeurd) en de hele vorm op de leidraad (`potoo/sprite/bekrand_overtrek/`, `vorm_overtrek/`); Jordi trekt kop/snavel zelf over op `potoo/tekenbasis/` (leidraad met pixelraster).
- Keurslot: tekenbases mogen door met `<bestand>.tekenbasis.md` (Jordi).
- Overdrachtsprompt: `docs/concept/sprites/potoo/OVERDRACHT.md` (oude: `naslag_OVERDRACHT_5nov.md`).

### [v0.0.161] - Great potoo: Jordi's eigen omtrek, verhouding gekozen
- Jordi's overtrek van kop/snavel/bek letterlijk uitgelezen naar spritepixels (`potoo/jordi_overtrek/`: verschil met de leidraad, halslijn en kaakpunt met de hand afgelezen; oog op de fotopositie). "De kop gaat niet meer afwijken van deze omtrek."
- Lijf in rondes 8–13 (`potoo/sprite/ronde8_voorbeeld` t/m `ronde13_standen`): eerst te klein/verzonnen, daarna gemeten in oogmaten op al zijn foto's (oog→staartpunt 17–20 oog, breedte 7,7 oog), ineengedoken op de tak met de kop voorover, lijnen 1 px. Jordi koos het lijf 15% kleiner (`ronde13_standen/potoo_85.png`); de afgekapte vorm linksonder ("Zuid-Amerika") mag blijven.

### [v0.0.162] - Hitmontop: evolutie in plaats van regional form
- Jordi: Hitmontops Japanse naam is al capoeira, dus geen regional form maar alleen een nieuwe capoeira-evolutie. Eerst puur ontwerp. Drie richtingen (mestre/bananeira, Besouro-kever/armada, malandro/negativa) in `docs/concept/IDEEEN.md`; POKEMON.md en DEX_NOMINATIES bijgewerkt (dubbele Hitmontop-regel in POKEMON.md weg).

### [v0.0.163] - Hitmontop-evolutie: pose gekozen
- Jordi koos de pose: eenarmige handstand met benen in een V-split (foto in `docs/concept/sprites/hitmontop_evo/referenties/`), beschreven in `SPEC.md` daar.

### [v0.0.164] - Hitmontop-evolutie: ontwerp vastgelegd
- Jordi's ontwerp letterlijk in `docs/concept/sprites/hitmontop_evo/SPEC.md`: kleine niet-functionele hoorn, bruine huid, lange aansluitende blauwe broek, langer lijf, afro-Braziliaans haar (Eddy Gordo), langere benen met kleinere blauwe klauwvoeten, koordjes aan broek en armen (muay thai), ronde handen. Fanart "Mestrimba" als inspiratie in `referenties/`.

### [v0.0.165] - Hitmontop-evolutie: Fighting/Ground
- Jordi koos Fighting/Ground ("omdat die telkens aan de grond zit"); Dark past niet. Uniek in de dex (Great Tusk staat uit). In SPEC.md en POKEMON.md.

### [v0.0.166] - Hitmontop-evolutie: poppetje ronde 1 (intern)
- Eigen 3D-poppetje (lama-methode, `pop3d`) in Jordi's pose: `docs/concept/sprites/hitmontop_evo/ontwerp/` (standen A70/B55/C40). Pose klopt, maar leest als een mensje i.p.v. een Hitmon (kop, paardenstaart, slungelig lijf); niet naar Jordi, ronde 2 met Hitmontops kop, dreads en een voller lijf loopt.

### [v0.0.167] - Hitmontop-evolutie: poppetje ronde 2 (intern)
- `ontwerp/ronde2.py`: Hitmontop-kop (koepel met puntige bruine rand, schuine ogen, mond, stompe hoorn), voller lijf, blauwe klauwvoeten, dikkere cordão. Gezicht leest als Hitmontop, maar hangende dreads aan de omgekeerde kop lezen in alle drie varianten als octopuspoten. Na 2 rondes gestopt: haarvraag ligt bij Jordi.

### [v0.0.168] - Hitmontop-evolutie: poppetje afgekeurd, nu sprite art
- Jordi keurde de kop van poppetje ronde 2 af ("wat een mormel"). Nieuwe aanpak (Jordi): direct pixelen vanaf de Hitmontop-sprite, met zijn kop rechtop als skelet; maker-agent bezig in `docs/concept/sprites/hitmontop_evo/sprite_r1/`. Les in `docs/lessen/GRAPHICS.md`.

### [v0.0.169] - Hitmontop-evolutie: sprite ronde 1 (intern)
- Maker pixelde vanaf de Hitmontop-sprite (`docs/concept/sprites/hitmontop_evo/sprite_r1/`): kop = Hitmontops kop rechtop met haar in plaats van de rand, handen en voeten 1:1 van Hitmontop, broek/romp/benen met de hand. Maker en Claude: nog niet goed (leest liggend i.p.v. handstand, haar geen dreads, plankromp, buisbenen). Verse keurder beoordeelt hem blind (Jordi: "laat maar eerst een andere agent keuren").

### [v0.0.170] - Hitmontop-evolutie: sprite ronde 2 (intern)
- `docs/concept/sprites/hitmontop_evo/sprite_r2/`: pose opnieuw als Y (V-split, nek, vrije arm, kleinere voeten, marge); gezicht, steunarm en cordão bevroren (diff 0, 1 px omhoog). Zwak: kop te groot t.o.v. een kort lijf en korte benen, haar leest als pet i.p.v. dreads. Verse keurder bezig.

### [v0.0.171] - Hitmontop-evolutie: sprite ronde 3 (intern), gestopt
- `sprite_r3/`: dreads in eigen tint, hoorn 4 px, vrije arm met onderarm, voeten met enkel en klauwen, minder banding, ogen exact Hitmontop. Claude: nog niet goed (kop ±27 px tegen lijf ±15 px, haar leest als een platte bruine kap). Na 3 sprite-rondes gestopt volgens de werkwijze; aanpak ligt bij Jordi.

### [v0.0.172] - Hitmontop-evolutie: v2 afgekeurd, v3 vanaf de Hitmontop-pixels
- v2 ronde 1 (schone start, met de hand) door de keurder afgekeurd: leest als een chibi-mensje met zijstaart. Oorzaak na vier pogingen: telkens vanaf nul een menselijke houding. Nieuwe aanpak v3: Hitmontops eigen sprite (al ondersteboven met de benen in een V) stap voor stap bewerken zoals een regional form; steunhand i.p.v. kop op de grond, zijn eigen haar gerestyled. `docs/concept/sprites/hitmontop_evo/sprite_v3_r1/`.

### [v0.0.173] - Hitmontop-evolutie: nieuwe werkwijze, stap 1 skelet
- Jordi's werkwijze: eerst een stick man van de pose, dan stap voor stap onderdelen erop plakken (handen en voeten eerst), pas daarna één geheel maken; elke stap met opties. v3-maker gestopt. `docs/concept/sprites/hitmontop_evo/skelet/`: gewrichten op de gespiegelde foto, opties A (foto), B (Pokémon-maat: kop 1,3×, lijf 1,2×, benen 1,1×), C (B met bredere V).

### [v0.0.174] - Hitmontop-evolutie: stap 2 skelet in Hitmonlee-maat + handen en voeten
- Jordi: "geen menselijke verhoudingen", benen niet langer dan Hitmonlee, Hitmontop is "wimpy" t.o.v. hem. `docs/concept/sprites/hitmontop_evo/stap2/`: hoeken van de foto, lengtes in spritepixels (benen 22–26, romp 20–22, kop 18–20), Hitmontops ronde handen en zijvoeten 1:1 geplakt (alleen gespiegeld). Opties D/E/F; keuring van stap 1 (PASS) erbij.

### [v0.0.175] - Hitmontop-evolutie: stap 3 knip- en plakwerk
- Op skelet D14: Hitmontops kop 1:1 (hoorn omlaag of 180°, hele kop of alleen het gezicht), Hitmonchans armen, Hitmonlee's benen, romp van Hitmonchan of Tyrogue (opties A–D). `docs/concept/sprites/hitmontop_evo/stap3/`. Keurder: PASS als concept; de 1:1-kop (37 px breed) is te groot voor het skelet, keuze ligt bij Jordi.

### [v0.0.176] - Hitmontop-evolutie: stap 3b is de vorm
- Stap 3 opnieuw (`docs/concept/sprites/hitmontop_evo/stap3b/`): onderdelen per kleur netjes geknipt met omlijning op de knip, kop draait mee langs de nek, Hitmonchans bovenbeen als arm (zijn eigen arm is te verkort), kleine kop uit Hitmontops overworld-sprite als optie. Jordi: "ok dit is de vorm", "vanaf hier gaan we alles stap voor stap aanpassen". Keuring (FAIL op zichtbaarheid van de romp) als lijst voor de volgende stappen.

### [v0.0.177] - Hitmontop-evolutie: hoofd (stap 4) keurklaar
- Op de vorm (stap 3b C): Hitmontops gezicht (ogen, fronslijnen, mond met iets meer vreugde) op een ronde kop van ±23 px, stekel kleiner als geheel, haar glad naar achteren met kamstrepen naar een knot. 4 rondes (`docs/concept/sprites/hitmontop_evo/stap4_hoofd/`), eindversie `ronde3b/`; verse keurder PASS. Rest pixel voor pixel ongewijzigd.

### [v0.0.178] - Hitmontop-evolutie: hoofd terug naar het Hitmontop-ontwerp
- Jordi over ronde 3b: mond zat bovenaan ("kaal met een baard?"), haar en hoorn moeten één materiaal/kleur met de kop zijn, hoorn kleiner maar zichtbaar door het opgeknotte haar, ogen zwarte rondjes met wit puntje, mond een streepje, hele hoofd tegen de klok in draaien, simpel. Anime-plaatje en zijn krabbel in `referenties/`; SPEC en les bijgewerkt.

### [v0.0.179] - Hitmontop-evolutie: los hoofd ronde 5b
- Hoofd los ontworpen (Jordi: "eerst maar puur het hoofd"): één glad bruin geheel zonder streep tussen haar en kop, haar naar achteren opgeknot rond een kleinere punt, enige streep = haarlijn hoog als fade, ogen zwarte rondjes met wit puntje, mond een streepje, 27° tegen de klok in. `docs/concept/sprites/hitmontop_evo/stap4_hoofd/ronde5b/`; keurder PASS.

### [v0.0.180] - Hitmontop-evolutie: hoofd ronde 6 vanaf Hitmontops eigen pixels
- Jordi: "ik heb liever dat je hitmontops hoofd pakt en daarmee gaat spelen". Stap voor stap op zijn kop-pixels (uitsnede, 180° + licht, flappen weg/knot, hoorn kleiner, fade + mond, draaien), varianten A (knot achterop) en B (knot rond de punt). `docs/concept/sprites/hitmontop_evo/stap4_hoofd/ronde6/`. Keurder: stap 3B/4B lezen het sterkst als Hitmontop; tussenstappen getoond aan Jordi.

### [v0.0.181] - Hitmontop-evolutie: gepauzeerd
- Jordi over hoofd ronde 6: "compleet prutswerk"; daarna "nee laat maar". Het hoofd is gepauzeerd; pose, skelet en vorm liggen vast. Stand van zaken in CLAUDE.md bijgewerkt.

### [v0.0.182] - Hitmontop-evolutie: hoofd ronde 8 (Jordi's recept)
- Recept van Jordi bij de 3D-referentie: V tussen de ogen naar achteren, flappen samen in een knot (Hitmontops eigen hand + witte polsband), kleinere maar echte stekel, gladde bovenkant. Bron: zijn overworld-kop (rechtop, van voren), met de hand vergroot; ogen van de frontsprite. `docs/concept/sprites/hitmontop_evo/stap4_hoofd/ronde8/`; keurder PASS voor variant 2 rechtop.

### [v0.0.183] - Keurslot-hook verwijderd
- Jordi: "die keurcontrole is echt bizar, haal die eraf" (hij blokkeerde ook het terugsturen van zijn eigen referentieplaatje). `.claude/hooks/sprite_keurslot.py` en de hook in `.claude/settings.json` weg; CLAUDE.md, SPRITE_WERKWIJZE.md en SPRITE_OPDRACHT.md bijgewerkt.

### [v0.0.184] - Hitmontop-evolutie: hoofdconcept via Gemini, pixels ronde 9
- Jordi bewerkte het 3D-plaatje in Gemini met Claude's prompt: knot met witte band, V naar achteren, kleinere stekel ("Dit is het idee wat ik voor het hoofd had min of meer"). Bron in `referenties/hoofd_gemini_concept.webp`. Ronde 9 (`stap4_hoofd/ronde9/`): silhouet verkleind uit die bron, met de hand ogen (zwart rondje met wit puntje), V met punt tussen de ogen, mondstreepje, witte band; vooraanzicht, nog niet gedraaid.

### [v0.0.185] - Hitmontop-evolutie: hoofd ronde 9b (Jordi's doorgekruiste punten)
- Ogen: zwarte cirkel met witte cirkel erin (zoals het concept); mond: dunne lijn in de donkere huidtint zonder stippen; knot: volle bal achter de kop, de zwarte knip eronder weg. Verder niets veranderd.

### [v0.0.186] - Hitmontop-evolutie: model in de pose (Gemini)
- Jordi maakte met Gemini een volledig model van de evolutie in de pose (handstand, V-split, kop met knot en kleine stekel); v2 kreeg een ronde steunhand, v3 een gladde buisarm. `referenties/model_gemini_pose_v3.png` is de bevroren bron voor de sprite; Stand van zaken bijgewerkt.

### [v0.0.187] - Hitmontop-evolutie: silhouet stap 1 uit model v3
- `docs/concept/sprites/hitmontop_evo/silhouet_v3/`: masker direct uit het bevroren model `model_gemini_pose_v3.png` (lokale achtergrondschatting, grondschaduw weg, witte enkel rechts dichtgemaakt), naar 64×64 verkleind (63 px hoog, hand op de grond). Geen agents (Jordi).
- **A** = puur het model; **B** = "minder mens" volgens SPEC: lijf gedrongener (romp ±3 px korter langs zijn as; kop en steunarm staan exact stil). Vel: `vel_stap1.png` (model, rode omtrek over het model, A en B op 8×).

### [v0.0.188] - Hitmontop-evolutie: silhouet stap 2 (meer Hitmon, minder mens)
- Jordi: "het hoofd moet iets groter, de benen net wat korter en de voeten net wat groter, hij moet minder op een mens en meer op een hitmon lijken, handen dus ook iets groter".
- `silhouet_v3/stap2.py`: per lichaamsdeel op het grote masker van model v3: kop ×1,15 (vanuit de nek), handen ×1,3 (steunhand blijft op de grond), voeten ×1,22, benen ±9% korter (alleen het onderbeen; de voet schuift mee). Daarna weer passend op 64×64.
- **C** = A + aanpassingen, **D** = B (gedrongen romp) + aanpassingen. Vel: `silhouet_v3/vel_stap2.png`.

### [v0.0.189] - Hitmontop-evolutie: sprite ronde 1 (op silhouet D)
- Jordi: "is niet erg, het is een silhouet, ga maar een sprite bouwen dan kijken we verder". Gebouwd op **D** (gedrongen romp + grotere kop/handen/voeten, kortere benen).
- `sprite_model/render.py`: de render van model v3 met precies dezelfde vervormingen als D, verkleind naar 64×64 (pixeldiff met silhouet D: 0). `kleur.py`: materiaal uit de tint (bruin/blauw/wit, elk 3 tonen + selout), toon uit de schaduw van de render, 1 px omlijning (selout linksboven, donkerbruin rechtsonder), binnenlijnen waar materialen elkaar overlappen. `handwerk.py`: ogen pixel voor pixel van Hitmontop (`anim_front_gba.png`), binnenlijn kop vóór de schouder, mond als één streepje, witte band om de knot, witte klauwen, één witte streep op het shirt.
- Broek wit zoals in het model (SPEC: nog open, wit of blauw). Vel: `sprite_model/vel_r1.png`.

### [v0.0.190] - Hitmontop-evolutie: sprite ronde 1 afgekeurd
- Jordi: "lachwekkend slecht". Vastgelegd in SPEC; les in `SPRITE_KERN.md` (render per script kwantiseren is geen sprite). Silhouet D blijft staan.

### [v0.0.191] - Poedelmot: eigen lijn, poedel-larve, mot Bug/Fairy
- `docs/concept/POKEMON.md` en `IDEEEN.md`: de Venezolaanse poedelmot wordt een eigen lijn (Jordi). De larve heeft kenmerken van een poedelhond, de mot is Bug/Fairy. Nog open: het type van de larve, het aantal fasen, de ability en de lore.

### [v0.0.192] - Poedelmot eindvorm: van brainstorm naar draft-sprite
- `docs/concept/sprites/poedelmot/`: SPEC met Jordi's leidraad (zijn eerste lange bericht, zin voor zin) en alle besluiten; referenties (tak-foto, vilt, sprieten, zijaanzicht, fan-art); 3D-model (afgekeurd), poppetje op 45° (lama-methode, rondes 1–5b), silhouet rondes 1–3, en **draft-sprite ronde 1** (`sprite/ronde1/`, 64×64, poten naar Giratina). Vanaf nu stap voor stap verbeteren met Jordi.
- `CLAUDE.md`: vaste regel "niet interpreteren wat Jordi niet zegt"; `docs/lessen/SPRITE_KERN.md`: geen eigen kenmerken in een makeropdracht.

### [v0.0.193] - Koningstiran-lijn: Inca-rangen, ontwerp en Sapa Inca-sprite (rondes 1–15)
- Inca-rangen uitgewerkt (hatun runa, chaski, kuraka, orejón, apu, awki, Sapa Inca/Quya e.a.) met vier lijnvarianten.
- Eerste conceptschetsen van de koningstiran-lijn: `docs/concept/ontwerp/koningstiran/schets_v1.png` (script `ontwerp/scripts/koningstiran.py`).
- Jordi kiest de lijn hatun runa → awki → Sapa Inca (vastgelegd in `POKEMON.md`); schets v2 met de kop naar voren en een imposante kroon in twee lagen (`ontwerp/koningstiran/schets_v2.png`).
- Koningstiran-sprite gestart (eindvorm eerst): `docs/concept/sprites/koningstiran/SPEC.md` en pose-onderzoek met echte sprites (`referenties/pose_onderzoek.png`, `vogels_en_kronen.png`).
- Sapa Inca wordt een hybride koningstiran × bergcaracara (Jordi: "meer creatieve vrijheid"); 3D-poppetje `docs/concept/sprites/koningstiran/pop3d.py` met een raster van 9 hoeken (`pop3d_hoeken.png`): waaier als dichte paraplu met hangende kwastjes, caracaralijf, rood gezicht, gouden borst en oorschijf.
- Sapa Inca: pose aangepast naar Empoleon (borst vooruit, verre vleugel als gebaar, nabije vleugel als mantel, brede stand); les over T-poses in `FAKEMON_CHECKLIST.md`.
- Sapa Inca pose-ronde 3: vleugels gesloten en massief, gebiedend gebaar in plaats van gespreide "danser"-pennen.
- Sapa Inca: posegokken gestopt; kandidaat-skeletten voor een nonchalante koningspose in `docs/concept/sprites/koningstiran/referenties/nonchalant.png`.
- Sapa Inca pose-ronde 4 naar het Pachacútec-beeld in Cuzco (vleugel half omhoog, andere als Decidueye-cape, contrapposto, slanker).
- Sapa Inca: hoek B3 gekozen; opgeheven vleugel met knik en bolle achterrand (3 buigingen), benen niet meer in een V.
- Sapa Inca: buiging 1 gekozen, vleugel iets korter, poten korter.
- Sapa Inca: staart als scepter (eerste opzet).
- Sapa Inca: staart als scepter vereenvoudigd (gewone staart die afbuigt, niet onder de poten door); in deze hoek valt hij grotendeels achter het lijf, keuze voorgelegd.
- Sapa Inca: staart en bovenarm naar Jordi's krabbel (staart achter het standbeen door en aan de voorkant omhoog; bovenarm korter).
- Sapa Inca: staart-scepter vervalt (leest in deze pose niet als scepter); gewone roestbruine staart achter de poten.
- Sapa Inca: benen even lang onder het lijf, linkervleugel smaller.
- Sapa Inca: silhouet v1 op 64x64 (1560 px) uit het poppetje B3 (`docs/concept/sprites/koningstiran/silhouet_v1_vel.png`).
- Sapa Inca kleursprite ronde 1 en 2 (`docs/concept/sprites/koningstiran/ronde2/`): kroon bevroren; gezicht, vleugel, borst en staart met kleur gerepareerd; silhouetkeuzes voorgelegd.
- Jordi: ronde 2 "al heel netjes"; verder morgen. Lessen van de maker in `SPRITING.md`, Stand van zaken bijgewerkt.
- Sapa Inca: types Normal/Flying → Fire/Flying → Fire/Psychic (Jordi). Poppetje: linkervleugel hoger met staf (varianten veren/zonneschijf, `staf_varianten.png`), flank linksonder loopt door naar de dij; silhouet v2 (`silhouet_v2_vel.png`).
- Sapa Inca: de staart is de staf (Jordi): gouden staartstukje rechtsonder, staf buigt onder de hand achter het lijf; silhouet v2.
- Sapa Inca: arm houdt de staf weer zichtbaar vast, staf wordt hoger staart, staartstukje buigt naar links.
- Sapa Inca: staartstukje rechts weg; staf krult af bij de buik, piepklein krulletje tussen de poten; linkervleugel één vorm.
- Sapa Inca: staf verdwijnt achter de donkere flank, krulletje los tussen de poten (gemeten).
- Sapa Inca ronde 3 (`docs/concept/sprites/koningstiran/ronde3/`): staf in de linkervleugel, lijf linksonder opgevuld, staartpuntje tussen de poten; gezichtsvariant apart.
- Sapa Inca ronde 4 (`docs/concept/sprites/koningstiran/ronde4/`): vleugel om de staf in vleugelvorm, staf meer staart, linkerpoot aangesloten, trotse Pokémon-ogen.
- Sapa Inca: zes kroonvarianten (gouden stippen, gouden band, zonder stippen) in `docs/concept/sprites/koningstiran/kroon_varianten/`.
- Sapa Inca ronde 5: staf zichtbaar onder de vleugel. Stand van zaken bijgewerkt.
- Sapa Inca ronde 5b: zwart vlak tussen staf, vleugel en lijf opgelost.
- Sapa Inca ronde 6 en 6b: lijf ovaal volgens Jordi's rode lijnen, buik rond, staf vóór de vleugel tot de greep, poten afgewerkt, staf verdwijnt kort onder de hand achter het lijf.
- Sapa Inca ronde 7: lijf links voller, buik egaal ovaal, stafkop als staartveerpunt (variant met zonneschijf).
- Sapa Inca ronde 7b/8: linkeromtrek tussen 6b en 7, grotere zon-stafkop (7×7).
- Sapa Inca ronde 9: nieuw kroonpatroon per veer (3 varianten) en puntige stafkop.
- Sapa Inca: Jordi kiest kroon v3 en de puntige stafkop; kandidaat-frontsprite in `docs/concept/sprites/koningstiran/kandidaat/`.
- Sapa Inca: onafhankelijke keuring (13 PASS / 9 FAIL) en ronde 10 met de technische reparaties (open randen, ruis, omlijning, shading).
- Sapa Inca ronde 11: staf als goud zonder gloed, kop en ogen groter, kleur en schaduw naar latere generaties (paarsbruine schaduw, lichte selout, warm goud).
- Sapa Inca: ronde 11 afgekeurd; ronde 12 = ronde 10 met alleen de staf als goud zonder gloed.
- Sapa Inca: eindkeuring (20 PASS / 11 FAIL) en ronde 13 met de top-5-reparaties (ogen/snavel, banding, hooglicht romp, stafpunt, opschonen).
- Sapa Inca ronde 14: overgang staf/lijf, spitse stafpunt, poten, verre oog en paarse pixels opgeruimd.
- Sapa Inca: tweede eindkeuring (netheid per onderdeel) en ronde 15 met de 14-px top 5.
- Sapa Inca: overzicht van tien versies; samengevoegd tot ronde 12 met het hoofd en de tooivorm van ronde 2 (`samengevoegd/`).

### [v0.0.194] - Sapa Inca frontsprite af
- Frontsprite van de Sapa Inca (eindvorm koningstiran-lijn, Fire/Psychic) is af: `docs/concept/sprites/koningstiran/af/sapa_inca.png`, samengevoegd uit ronde 12 (binnenkant tooi, staf/staart, lijf, poten) en ronde 2 (hoofd, tooivorm). Retro in `docs/lessen/RETRO_SAPA_INCA.md`. Nog te doen: frame 2, rug, icoon, shiny, naam/data; daarna awki en hatun runa.

### [v0.0.195] - Poedelmot frontsprite af (Gemini-model)
- **Nieuwe fakemon: Venezolaanse poedelmot** (eigen soort, laatste evolutie; voorvorm: larve met poedelkenmerken, later). Frontsprite naar Jordi's eigen Gemini-ontwerp: lijf uit afbeelding 2, voelsprieten uit afbeelding 1. `docs/concept/sprites/poedelmot/af/poedelmot.png` (+ `normal.pal`, 8×-weergave), 64×64, box 62×45, 1782 px, 14 kleuren.
- 21 kleurrondes (`kleur_r1`–`kleur_r21`); keuring r21 PASS op de twee eisen (accuraat t.o.v. model + Gen 3) en eindkeuring Dragonfly Cave PASS. Ter info van de eindkeurder: het lijnennet in het onderlijf (uit het model) is het drukste deel van de sprite.
- **Werkwijze:** nieuwe belangrijkste spriteregel (bovenaan `SPRITE_KERN.md`): een model van Jordi namaken = alleen accuraat op het origineel + Gen 3; niet genoemd = niet goedgekeurd. Vaste methode "Gemini-model namaken" met stappen en lessen in `SPRITE_WERKWIJZE.md`.

### [v0.0.196] - Poedellarve frontsprite af (voorvorm poedelmot)
- Jordi's Gemini-model van de larve (`docs/concept/sprites/poedellarve/referenties/jordi_gemini.png`); Gemini kreeg hem niet korter. Claude maakte het stuk onder de kop lager zonder hem smaller te maken (`model/laag.py`: borst en voorpootjes ingedrukt, kop/sprieten/bolletjes onvervormd omlaag, achterlijf en voetjes onveranderd); Jordi koos 60%.
- Zwakke eerste vorm (evolueert op lv 15–20 max): formaat als Wurmple/Caterpie/Grubbin, 40×30 px, 778 px. Silhouet = model verkleind (`silhouet/sil.py`).
- Twee kleurrondes door één maker met het meetgereedschap van de poedelmot vanaf ronde 1 (`kleur_r1`, `kleur_r2`). Jordi: "ik vind ronde 2 wel goed, maar je moet hem spiegelen" en "dan is de sprite eigenlijk al af". Eindversie `af/poedellarve.png` (gespiegeld naar links, + `normal.pal`, 8×-weergave).
- Eindkeuring kleuren en schaduwen (Dragonfly Cave, naast poedelmot en Gen 3-sprites; Jordi): na het spiegelen viel het licht van rechtsboven → kleur r3 (21 px tinten, paletkleur 7 warmer, vorm ongewijzigd), herkeuring PASS. `af/poedellarve.png` is nu r3.

### [v0.0.197] - Les: Gemini herbouwt bij meerdere wijzigingen
- `docs/lessen/SPRITE_KERN.md`: Gemini tekent bij een prompt met meerdere wijzigingen een heel nieuw beeld; één wijziging per prompt, of de beste versie zelf bewerken (potoo).

### [v0.0.198] - Potoo: SPEC en referenties vastgelegd
- `docs/concept/sprites/potoo/SPEC.md` + `referenties/`: Jordi's besluiten (oog en snavel van Gemini v1, geen tak, klauwen in grijphouding, lijf langer) en de afgekeurde Gemini v2. Eerdere gesprekken over dit ontwerp waren niet vastgelegd.

### [v0.0.199] - Evolutie van Picapau: frontsprite af
- Ontwerp met Jordi (SPEC `docs/concept/sprites/picapau_evo/`): grote specht met Raichu Gen 1-motief (kastanje + crème, zwarte gekrulde slierten, dunne staartlus met bliksem), Raichu Gen 1 als inspiratie; tong-variant vervallen.
- Blender-modellen C1–C3 ("alien", ei-lijf) → r4/r5 grote vogel → poseproeven r6pose/r7pose (3/4 zoals Pidgeot, achterover). Sprite r1–r16 met de hand overgetrokken; snavel na 6 probeersels: P5 (Staravia-opbouw in grijs); slierten r11–r14 uit één voet, overlappend.
- Onafhankelijke keuring r14 FAIL (10 reparaties) → r15 → r16 PASS; Jordi: "helemaal prima". Eindversie `af/picapau_evo.png` (+ `normal.pal`). Naam nog open.
- Lessen in `docs/lessen/SPRITE_KERN.md`: Jordi's referentie is de hoofdbron; model alleen tot de richting staat; na "maak een sprite" niet terug naar het model; snavel/dunne delen niet tegen een donker vlak.

### [v0.0.200] - Viscacha: Gemini-basis gekozen
- Prompt voor Gemini opgesteld (Electric zonder elektriciteit, echte viscacha-anatomie, actieve pose, geen ondergrond); 5 rondes. Ronde 3 wordt het startpunt van een nieuwe prompt (woestijnkleur, energieker ontwerp). Referenties en feedback: `docs/concept/sprites/viscacha/gemini/`.
- Ronde 6 (nieuwe startprompt met ronde 3 als bijlage, woestijnkleur en energieker ontwerp) gekozen als ontwerpreferentie: `docs/concept/sprites/viscacha/referenties/gemini_gekozen_ronde6.png`.

### [v0.0.201] - Spriteregels voor Gemini-ontwerpen
- Nieuw `docs/lessen/GEMINI.md` (Jordi: "pas de regels maar aan voor gemini modellen die sprites gemaakt worden"): Jordi's Gemini-keuze is het bevroren ontwerp; de sprite is een trouwe vertaling (kwantiseren als onderlaag mag, daarna met de hand opschonen); de keurder toetst trouw + techniek, ontwerppunten zijn geen FAIL; promptlessen (nieuw gesprek i.p.v. bijsturen, geen ondergrond, benoemen wat niet mag lijken). Verwijzing in `SPRITE_KERN.md` en `CLAUDE.md`.
- Viscacha: kleur ronde 1 en 2 door keurders afgekeurd (wangpluk leest als kraag, contour, toonvlakken); ronde 3 volgens de nieuwe regels.

### [v0.0.202] - Gemini-prompt koningstiran fase 1 (hatun runa)
- `docs/concept/sprites/koningstiran/gemini/PROMPT_HATUN_RUNA.md`: prompt voor Gemini (grote kiskadie als anatomie, witte wenkbrauwstreep = gevlochten llawt'u, verborgen gele kroon als hint, Normal/Flying, palet van de Sapa Inca zonder kroon/staf), volgens `GEMINI.md` (3/4 links, geen ondergrond/effecten, witte achtergrond, ≤16 kleuren, AVOID-regel), plus tips voor bijsturen. Bijlage: Sapa Inca 6× (`bijlage_sapa_inca_6x.png`), eindvorm `af/sapa_inca.png` hierheen gekopieerd van de koningstiran-tak.

### [v0.0.203] - Gemini-prompts: Gen 3 in plaats van Gen 5
- Jordi: "maak er aub gen 3 van". `PROMPT_HATUN_RUNA.md` vraagt nu om een "official Gen 3 front sprite (Ruby/Sapphire/Emerald style)"; de vaste regel in `docs/lessen/GEMINI.md` (hierheen gehaald van de viscacha-tak) ook. Gen 5 (96×96) botste met de eis 64×64 en ≤16 kleuren.

### [v0.0.204] - Hatun runa: eerste Gemini-ronde besproken
- `docs/concept/sprites/koningstiran/gemini/README.md`: feedback op ronde 1 (hoofdband werd een losse hachimaki, kiskadiekop olijfgroen, profielpose) en de bijstuurzin.
- Jordi: "vind hem eerder japans lijken" (hachimaki). Prompt herschreven: geen hoofdband, maar een tocapu-weefmotief in rood/goud/zwart ín de witte wenkbrauwstreep; rug donkerbruin.
- Startprompt v2 voor een nieuw gesprek (met de Sapa Inca als bijlage): de Inca-verwijzing exact beschreven (llawt'u van de gewone burger = witte wenkbrauwstreep met één rij tocapu-vakjes in rood/goud/zwart; verborgen gouden kroonvlek als zaadje van de keizerskroon; verder niets Inca).
- Gemini-ronde 2 (startprompt v2) opgeslagen: kiskadiekop klopt nu, maar de tocapu-vakjes werden losse symbolen. Voorstel: doorlopend trapzigzag-motief.
- Startprompt v3 (Jordi: actievere pose, niet "weer vooruit poseren"): kiskadie op het moment dat hij afzet naar een insect (lijf schuin naar voren, nabije vleugel hoog in de opslag, snavel open roepend "bem-te-vi"); witte wenkbrauwstrepen zonder patroon, Inca-tekens pas vanaf fase 2.
- Gemini-ronde 4 (startprompt v3): Jordi "ik vind dit wel iets"; consistent hetzelfde ontwerp. Drie Gemini-lessen in `docs/lessen/GEMINI.md` (gedrag als pose-bron, geen details onder sprite-schaal, cultuur als verenvlak).
- **Hatun runa-ontwerp gekozen** (Jordi): Gemini-ronde 4 bevroren als `docs/concept/sprites/koningstiran/referenties/gemini_gekozen_hatun_runa.png`; de bijgestuurde versie daarna was slechter. Volgende sessie: frontsprite.

### [v0.0.205] - Alle takken in main
- Jordi: "zorg dat alle takken naar main gecommit worden". Twaalf takken samengevoegd (o.a. Sapa Inca, poedelmot/poedellarve, potoo, viscacha, Hitmontop-evolutie, Picapau-evolutie, nachtaap fase 3, spritewerkplaats/olinguito-schetsen van 24 okt, hatun runa-Gemini); vier oude takken van 25 okt (Coathief, lama, wasbeer, kolibrie pre-evo) als samengevoegd gemarkeerd: hun inhoud zat al in main. Keurslot-hook blijft weg (Jordi, 6 nov). Changelogsecties van de takken achteraan, hernummerd v0.0.140–v0.0.204. CLAUDE.md (Stand van zaken, dubbele regels) en GEMINI.md opgeruimd.

### [v0.0.206] - Hatun runa frontsprite: kandidaat
- `docs/concept/sprites/hatun_runa/` (koningstiran fase 1, kiskadie, Normal/Flying): silhouet = Gemini-model verkleind (48 px breed, 971 px), poedelmot-methode met één maker. r1–r2 maker; r3 kop/vleugel op Claude's punten; keuring r3 (oog zonder glans, dambord, toon verre vleugel); r4 = die reparaties (toon verre vleugel nagemeten: r4 80 tegen model 81); Jordi: "ik vind hem netjes"; eindkeuring Dragonfly Cave op kleur en schaduw (10 px); r5 = die 10 px (Claude). Kandidaat: `kleur_r5/hatun_runa.png`.

### [v0.0.207] - Hatun runa frontsprite af
- Jordi over r5: "ik vind het goed, er vallen 2 pixels uit de toon [...] als je die 2 fixt dan is die klaar". Twee losse zwarte pixels weg: (21,37) → donkerbruin, (34,47) → roodbruin (kleur van de omgeving). Buiksikkel blijft ("de donkere sikkel zie ik niet"). **Af:** `docs/concept/sprites/hatun_runa/af/hatun_runa.png` (+ `normal.pal`, `hatun_runa_8x.png`). Volgende in de lijn: awki (fase 2).

### [v0.0.208] - Great potoo frontsprite af (Gemini-model)
- Jordi's Gemini-model (`potoo/referenties/gemini_model_jordi.jpg`) volgens de poedelmot-werkwijze: los geknipt, tak weg, lijf 30% langer (alleen in de hoogte), gespiegeld (`potoo/model/`); silhouet = verkleind model; 6 kleurrondes (`kleur_r1`–`r6`), oog puur zwart met donkergrijze bol (variant C4), drie eindkeuringen (Dragonfly Cave + Noctowl/Xatu/Swellow/Drifloon/Dusclops; 35 + 16 px), vleugelrand en kruin bol, haarsliert weg.
- Af: `docs/concept/sprites/potoo/af/potoo.png`. 23 frontsprites af.

### [v0.0.209] - Viscacha frontsprite af
- Electric-viscacha (single stage) naar Jordi's Gemini-model (ronde 6), alleen het oog luier zoals een echte viscacha (Jordi's foto's). 8 rondes: r1–r6 op het oog (keurders FAIL, Jordi: gezicht en wangaanhangsel klopten niet), r7–r8 met de poedelmot-methode (verse maker, meten per pixel). Keuring twee eisen PASS, eindkeuring Dragonfly Cave PASS; Jordi: "ik vind hem erg goed ja!". Eindversie: `docs/concept/sprites/viscacha/af/viscacha.png` (+ `viscacha_8x.png`, `normal.pal`).
- Lessen van de poedelmot/poedellarve-sessie op deze branch gezet (SPRITE_KERN, SPRITE_WERKWIJZE "Gemini-model namaken", CLAUDE.md); `GEMINI.md` aangevuld.

### [v0.0.210] - Viscacha: bolle rug en Gen 3-kleur
- r9: rug minder vlak (Jordi) en kleur/schaduw naar Gen 3 (contrast ±30 per tint, hooglicht op rug en voorhoofd, staart belicht van linksboven, verre poten een tint donkerder, bilsikkel zonder banding); keuring PASS.
- r10: rug als één bolle boog en uitstekende pixel boven de staart weg, naar Jordi's krabbel ("echte viscachas hebben bijna een perfect bolle rug"). Jordi: "ik vind hem goed, keurder niet nodig". `af/` bijgewerkt naar r10.
### [v0.0.211] - Poedellarve: Bug/Normal
- Jordi (7 nov): de poedellarve wordt **Bug/Normal** (POKEMON.md). Overzichtsvel van alle afgemaakte frontsprites met typesymbolen gemaakt (starters voorop, dan Cuyby/Cuychu); nog niet in de repo, wacht op twee bijna afgemaakte sprites.

### [v0.0.212] - Eerste werknamen
- Jordi kiest werknamen: Picaraio, Hummlet, Bandingo, Cholucha, Pupoodle. Alpaca: Palpaca in overweging. Alles in POKEMON.md (Werknamen), met de niet gekozen voorstellen.

### [v0.0.213] - Palpaca, ronde namen op het vel
- Palpaca is werknaam (Jordi). Werknamen zijn rond tot ze ooit worden aangepast. Op het overzichtsvel staan ronde namen tussen aanhalingstekens, ook "DJ Rotom" en "Silicobra" (regional). `showcase/maak_vel.py` bijgewerkt (alle 21 afgemaakte frontsprites, typesymbolen uit `graphics/types/`, starters voorop, dan Cuyby/Cuychu); het vel zelf volgt met de twee bijna afgemaakte sprites.

### [v0.0.214] - Overzichtsvel nieuwe Pokémon
- `docs/concept/sprites/showcase/frontsprites_af.png`: alle 24 afgemaakte frontsprites met typesymbolen; starters voorop, dan Cuyby/Cuychu; ronde namen tussen aanhalingstekens (Jordi). Nieuw erbij: viscacha (Electric), hatun runa (Normal/Flying), potoo (Ghost/Normal).

### [v0.0.215] - Werknamen in CLAUDE.md, naar main
- Werknamen in Stand van zaken gezet, zodat nieuwe sessies weten wie Jordi bedoelt; alles naar `main` (Jordi).

### [v0.0.216] - Gemini-prompts koningstiran fase 2 (awki)
- Sparren over fase 2 (Fire/Flying, kroonprins). Besloten (Jordi): koningstiran met gesloten kuif als hamerkop (niet de vuurtiran), gele franje en kleine gouden oorvlekken, caracarabouw begint.
- Experiment met twee prompts: A = vuur in de gesloten kuif, B = vuur als vleugelpatroon van Andes-trapdriehoeken (*escalonado*), rood → oranje → geel.
- Prompts en bijlagen: `docs/concept/sprites/koningstiran/gemini/PROMPT_AWKI.md`; notitie in `POKEMON.md`.

### [v0.0.217] - Awki: Gemini-ronde 1 besproken
- Ronde 1 (A: vuur in kuif, B: trapdriehoeken op vleugel) afgekeurd door Jordi ("rare kop", "net pidgeot"); beelden en analyse in `docs/concept/sprites/koningstiran/gemini/README.md`.

### [v0.0.218] - Awki: Gemini-prompts v2
- Twee nieuwe startprompts (A kuif, B vleugel) na ronde 1: kuif korter en schuin omhoog als gesloten waaier, gezicht van fase 1 behouden, gewone snavel, trapdriehoeken als blokpiramides uitgelegd, Pidgeot vermeden. In `PROMPT_AWKI.md`.

### [v0.0.219] - Awki: Gemini-ronde 2
- Ronde 2 vastgelegd (kuif nu goed begrepen); Jordi wil A bijsturen met een groter vuurpatroon op de vleugel en een Inca-pose. Zie `koningstiran/gemini/README.md`.

### [v0.0.220] - Awki: bijsturing 1 vastgelegd
- Gemini gaf de vogel een extra vleugel; zie `koningstiran/gemini/README.md`.

### [v0.0.221] - Awki: startprompt v3
- Gemini liep vast; nieuwe startprompt (r2-A als basis, r3 voor vleugel en patroon, precies twee vleugels) in `PROMPT_AWKI.md`. Les over extra ledematen in `docs/lessen/GEMINI.md`.

### [v0.0.222] - Awki: startprompt v4
- Ronde 3 als bijlage geschrapt (patroon klopt niet); v4 met alleen r2-A als bijlage en het trappatroon in tekst uitgelegd.

### [v0.0.223] - Awki: startprompt v5
- Patroon vervangen door vuurkleuren per veerrij op de opgeheven vleugel (Jordi); les over patronen in `docs/lessen/GEMINI.md`.

### [v0.0.224] - Awki: startprompt v6
- Eén bijlage met fase 1, het voorlopige model (r2-A) en fase 3; de al opgeheven vleugel krijgt de vuurkleuren (geen vleugelwissel). In `PROMPT_AWKI.md`.

### [v0.0.225] - Awki: Gemini-ronde 4 en startprompt v7
- Ronde 4 (v6) vastgelegd; Jordi's idee: binnenkant van de vleugels is de zon, buitenkant bruin, Xatu-pose. Startprompt v7 in `PROMPT_AWKI.md`.

### [v0.0.226] - Awki: bijsturing op ronde 4
- Na vergelijking met fase 1 en 3: lavendel punten in de kuif en een beetje rood rond de snavel (Jordi). Zin in `PROMPT_AWKI.md`.

### [v0.0.227] - Awki: ronde 5 en kleuraccenten
- Gemini-bijsturing (r5) verknalde de kuif; Claude kleurde r4 zelf bij (lavendel kuifpunt, rood tussen snavel en oog): `awki_r4_accenten.png`.
- Besluit Jordi: de Sapa Inca wordt een late evolutie (Bisharp → Kingambit-idee); de awki mag er al sterk en "fully evolved" uitzien. In `POKEMON.md`.

### [v0.0.228] - Awki: frontsprite kleur ronde 1
- Maker-agent (poedelmot-regels, gereedschap van de hatun runa): silhouet-diff 0 (1396 px), Jordi's zes punten (vleugellijnen, buik→vleugel, poten, onderkant kuifpunt, belijning/schaduw kuif, oog) verwerkt. Vel: `docs/concept/sprites/awki/kleur_r1/vel.png`.

### [v0.0.229] - Awki: frontsprite kleur ronde 2
- Vleugellijnen doorlopend per veer (Jordi: "het belangrijkste"), karmijnvlak in de opgeheven vleugel, gat naast de hals transparant (8 px silhouetafwijking, volgt het model), keel volgens het model, rustigere kuifvoet, lavendel lichter. Vel: `docs/concept/sprites/awki/kleur_r2/vel.png`.

### [v0.0.230] - Awki: frontsprite kleur ronde 3
- Gele veerpunten en karmijnlijnen op de modelpixels, kuif met lengtestrepen en rode selout, rustige kuifvoet, leesbaar oog (iris + glans), tweetonige snavel. Maker ziet geen zwakke punten meer; volgende: keurder. Vel: `docs/concept/sprites/awki/kleur_r3/vel.png`.

### [v0.0.231] - Awki: keuring + ronde 4
- Keurder: alles PASS op de twee eisen (incl. Jordi's punten) behalve 4 staartpixels; die gerepareerd in `kleur_r4/`. Jordi: "mooi al, stuur maar naar de eindkeuring".

### [v0.0.232] - Awki: eindkeuring + kandidaat
- Eindkeuring (Dragonfly Cave, naast Taillow/Swellow/Pidgeotto/Fearow/Ho-Oh): 16/17 PASS; 2 staartpixels gerepareerd in `kleur_r5/` (kandidaat, `awki_8x.png`). Formaat 1388 px.

### [v0.0.233] - Awki frontsprite af
- Jordi: "rond af". Ronde 5 is de frontsprite: `docs/concept/sprites/awki/af/` (`awki.png`, `awki_8x.png`, `normal.pal`). 25 frontsprites af (na merge met main). Lessen in `SPRITE_WERKWIJZE.md` (awki) en `GEMINI.md`.

### [v0.0.234] - Olinguito (Bandingo): Gemini-prompt voor een verbeterronde
- Jordi wil Bandingo verbeteren via Gemini. Prompts (v1–v4) en bijlagen in `docs/concept/sprites/olinguito_v2/gemini/`; v1 kopieerde de oude sprite bijna letterlijk, v4 gaf een betere pose.

### [v0.0.235] - Olinguito (Bandingo): nieuwe frontsprite (Gemini-pose + oude inkleuring)
- Jordi: pose en kopvorm van Gemini (gladgemaakt), inkleuring van de oude sprite (rood oog, masker, patroon rond oog en neus, kruin, geen mond), lijf met Gen 3-schaduw.
- 6 rondes (`docs/concept/sprites/olinguito_v2/gemini_samen/`), keuring r5 en eindkeuring r6 (PASS na 7 px). Nieuwe versie: `olinguito_v2/af/olinguito.png`; de oude staat als `af/olinguito_v1.png`.

### [v0.0.236] - Hitmontop-evolutie: Gemini-prompt
- Nieuwe poging voor de capoeira-evolutie via Gemini: `docs/concept/sprites/hitmontop_evo/gemini/PROMPT.md`, met als bijlagen het goedgekeurde hoofd (`bijlage1_hoofd.webp`) en pose v3 (`bijlage2_pose.png`).
- Jordi: geen shirt, broek met gele en groene strepen, capoeira-koord aan de broek, armbanden à la Muay Thai maar in capoeira-stijl. Open: grondkleur broek (wit/blauw) en kleur van het koord.

### [v0.0.237] - Hitmongroove: ontwerp bevroren
- Gemini-rondes 1–5 voor de Hitmontop-evolutie (`hitmontop_evo/gemini/README.md`); ronde 5 bevroren als model (`referenties/gemini_gekozen_capoeira.png`) met Jordi's wijzigingen: benen i.p.v. broek en bolle torso via kleur, vuisten als bollen, steunarm korter, koordband om de steunarm.
- Naam: **Hitmongroove** (Jordi).
- Les in `docs/lessen/GEMINI.md`: een eerder Gemini-plaatje als bijlage in een nieuw gesprek wordt gekopieerd; een stickman leest hij niet als pose.

### [v0.0.238] - Hitmongroove frontsprite af
- Frontsprite van Hitmongroove (capoeira-evolutie van Hitmontop, Fighting/Ground): `docs/concept/sprites/hitmontop_evo/af/hitmongroove.png` (+ `_8x.png`), naar Jordi's Gemini-model in 5 rondes (`sprite_gemini/ronde1–5`).
- Keuzes van Jordi: benen B (met wit), torso c, ogen van Hitmontop, steunarm een derde korter met arm A (smallere koordband, taps), hoorn op modelmaat.
- Strenge eindkeuring ronde 5: eindkeuring en Gen 3 PASS, Dragonfly Cave na 3 pixelreparaties (schouder, hoornpunt, oksel) in orde. Ter info: de geeltinten hebben ongelijke stappen (paletkeuze).
- Lessen in `docs/lessen/GEMINI.md`.

### [v0.0.239] - Muriqui: opnieuw via Gemini, frontsprite af
- Jordi: de muriqui (nachtaap fase 3) is nog slordig; via Gemini mooier en natuurlijker maken met hetzelfde concept (pose, aansluiting ledematen, healerhand, Nazca-staart met een takje Andes-healingbladeren). Prompt en bijlage: `docs/concept/sprites/nachtaap_fase3/gemini/` (`PROMPT_MURIQUI.md`, `bijlage1_huidige_sprite_8x.png`); blad ingevuld als coca. Alleen de huidige sprite als bijlage (Jordi: "gemini kan wel een hand maken").
- Prompt herschreven (Jordi): de sprite moet op bijna alle vlakken mooier (gezicht, kopvorm, lijf, ledematen en aansluiting, patroon, staart); alleen de zweefhangende pose is heilig.
- Gemini ronde 1 afgekeurd (`gemini/afgekeurd_r1.png`: handen onnatuurlijk, silhouet, maan, boze blik, takje in de voet, rugpatroon). Prompt v3: oude sprite alleen als ruwe referentie, vrij hertekenen; neutrale blik, maan als in de oude sprite, takje alleen in de staart, nieuw rugpatroon.
- Gemini ronde 2 = basis (`gemini/basis_r2.png`, Jordi fan van de uitstekende maan); verbeterprompt: één kleur voor handen/voeten, takje echt in de staartkrul, bewust rugpatroon, grotere ogen.
- Gemini ronde 3 (`gemini/basis_r3.png`): takje eruit (Jordi); verbeterprompts A (meerdere sikkels op de rug) en B (één maanpatroon), grotere ogen.
- Sprite naar Gemini ronde 4 (Jordi: "voor de rest de sprite volledig overnemen", alleen ogen neutraler en rugpatroon 3 bogen als het origineel): `docs/concept/sprites/nachtaap_fase3/gemini_sprite/r5/muriqui.png` (+ `_8x`, `vel_jordi.png`: oud | nieuw | Gemini). Maker r1–r2, verse maker r3–r4, keurder (trouw + Gen 3) FAIL r3 → PASS na r4 + 6 px, Dragonfly Cave-eindkeuring GOED (`r5/EINDKEURING.md`). Wacht op Jordi; daarna naar `af/`.
- Jordi: model mooi nagemaakt; nog naar ogen ("net wat te lieflijk ... neutraler/mysterieuzer, een tikkeltje") en rugbogen ("klopt het rekenkundig gezien met de pose? ... iets te veel naar boven"), daarna een Gen 3-lichtronde. Opties in `gemini_sprite/r6/vel_opties.png`: ogen O1–O4, rugbogen R1–R3 (horizontaal / langs de romp-as / lager).
- Ogen O1–O4 afgekeurd ("kijk vooral naar wat voor ogen andere mysterieuze pokemon hebben"); rugbogen R2 gekozen. Studie `r7/studie_ogen.png` (Mewtwo, Xatu, Espeon, Umbreon, Absol, Alakazam, Gardevoir, Darkrai …), nieuwe opties `r7/vel_ogen.png` (Xatu, Mewtwo, Absol, Darkrai), alle met R2.
- Jordi: "doe maar o3" → ogen O3 (Absol) + rugbogen R2 = basis `gemini_sprite/r7/O3.png`. Laatste kleurronde (Gen 3-licht) gestart; Jordi: "met de laatste kleurronde mag je van het gemini model afwijken".
- Lichtronde r8 (hooglichttint vacht, benen als cilinders), eindkeuring GOED + 1 px. **Frontsprite af:** `docs/concept/sprites/nachtaap_fase3/af/nachtaap_fase3.png` (+ `_8x`, `normal.pal`, `voor_na.png`); oude versie in `af/oud_voor_gemini/`.
- Ter vergelijking (Jordi: "puur om even te kijken"): nieuwe versie met de ogen van de oude sprite, 1-op-1 / huidige grootte / iets groter: `gemini_sprite/r9/vel_oude_ogen.png`. `af/` ongewijzigd.
- Jordi: "oude ogen 1 op 1 ... wordt dit het ontwerp" → ogen van de oude sprite (V1) in `af/nachtaap_fase3.png` (+ `_8x`, `voor_na.png`). Muriqui-ontwerp definitief.

### [v0.0.216] - Picaraio blijft
- Raiopau overwogen; Jordi kiest Picaraio (POKEMON.md).

### [v0.0.217] - Bandolingo, Zapacha, Bootoo
- Werknamen (Jordi, 8 nov): Bandolingo (olinguito, vervangt Bandingo), Zapacha (viscacha), Bootoo (great potoo). POKEMON.md, Stand van zaken en overzichtsvel bijgewerkt.

### [v0.0.218] - Kiskiddo, rollen, overzichtsvel met 27 sprites
- Kiskiddo = werknaam hatun runa (Jordi). Rollen (Jordi): Inca-vogellijn = regional birds ("de pidgey van deze regio"), Zapacha = electric rodent; early route insect komt nog (niet Pupoodle).
- Overzichtsvel opnieuw: nieuwe olinguito- en muriqui-sprite, awki (Fire/Flying) en Hitmongroove (Fighting/Ground) erbij; volgorde starters, Cuyby/Cuychu, vogellijn, Zapacha, rest.

### [v0.0.219] - Moonkey
- Moonkey = werknaam nachtaap fase 2 (Jordi). Vel bijgewerkt.

### [v0.0.220] - Llamauler, Vigiloot, Nocticue, Princadee
- Werknamen (Jordi, 8 nov); POKEMON.md, Stand van zaken en vel bijgewerkt.

### [v0.0.221] - Sunperor
- Sunperor = werknaam Sapa Inca (Jordi); Intirano als reserve. Vel bijgewerkt.

### [v0.0.222] - Soulibri
- Soulibri = werknaam kolibrie (Jordi). Vel bijgewerkt.

### [v0.0.223] - Curiqui, Lanymph: alle afgemaakte sprites hebben een naam
- Curiqui (muriqui) en Lanymph (poedelmot) als werknaam (Jordi). Alle 27 afgemaakte frontsprites hebben nu een werknaam; overzichtsvel `docs/concept/sprites/showcase/frontsprites_af.png` bijgewerkt.

### [v0.0.224] - Curiqui: healerhand rond
- Jordi: rechte lijn rechts aan de healerhand ("Zou dat nog iets smoother kunnen?"). Opties `gemini_sprite/r10/vel_hand.png`: A hoek rechtsonder rond, B + muis van de hand bolt 1 px uit (gloed volgt). `af/` ongewijzigd.
- Jordi: "A lost het heel netjes op" → healerhand met ronde hoek rechtsonder (`gemini_sprite/r10/C.png`, optie A) in `af/nachtaap_fase3.png` (+ `_8x`, `voor_na.png`).
- Overzichtsvel `showcase/frontsprites_af.png` opnieuw gemaakt met de definitieve Curiqui.

### [v0.0.225] - Abra-lijn regional form: charlatan-Alakazam (concept + prompts)
- Nieuw concept (Jordi, 10 nov): Abra-lijn als illusionisten/oplichters, Dark/Psychic, geniepiger dan het origineel; motief één object (Kadabra) en twee dezelfde (Alakazam). Kadabra krijgt een hartteken. Vastgelegd in POKEMON.md → Regional forms.
- Alakazam eerst: Gemini-prompts in `docs/concept/sprites/alakazam_regional/gemini/PROMPT.md` (variant A twee toverstafjes, variant B twee identieke speelkaarten; zwart/wit/grijs, smoking uit eigen lijf, violette tint op het hoofd, opgekrulde snor, één oog half dicht, voorkant naar rechts, geen hoge hoed). Bijlage: Alakazam-frontsprite 8×. Rood accent nog open.

### [v0.0.226] - Charlatan-Alakazam: pose met hand achter de rug
- Jordi: "1 hand toont hij naar ons toe, de ander houdt die achter zijn rug, daar zie je dan dat hij een kaart vast heeft ook/of toverstaf". In beide Gemini-prompts (staf en kaarten) en POKEMON.md verwerkt. Daarna: "en die hand toont die dan nonchalant" (ook verwerkt).

### [v0.0.227] - Charlatan-Alakazam: rood strikje
- Jordi koos het strikje als rood accent; prompts (A en B), README en POKEMON.md bijgewerkt.

### [v0.0.228] - Charlatan-Alakazam: Gemini-ronde 1, prompt v2
- Ronde 1 (staf en kaarten) opgeslagen met Jordi's feedback in `alakazam_regional/gemini/README.md`; Jordi kiest de kaarten. Startprompt v2 (`PROMPT_v2.md`): bijna zijaanzicht naar rechts, één snor, subtielere smoking zonder Dracula-kraag, mag meer van Alakazam afwijken; plek van het violet nog open.
- Violet (Jordi: optie 4): grijs hoofd met een lichte violette glans in de schaduwen; in prompt v2 en POKEMON.md.

### [v0.0.229] - Charlatan-Alakazam: ronde 2, prompt v3 (hoofd)
- Ronde 2 opgeslagen; Jordi: pose klopt, meer charisma. Prompt v3 (`PROMPT_v3.md`): ronde 2 als bijlage, alleen het hoofd: iets meer naar ons toe, kijkt ons zijdelings aan, "wenkbrauw opgetrokken"-look zonder wenkbrauw, snor twirlt meer.

### [v0.0.230] - Charlatan-Alakazam: ronde 3, bijsturing v4
- Ronde 3 opgeslagen (Jordi: "uitstekend"). Bijsturingen `PROMPT_v4.md`: achterovergekamd haar (donkere kopbovenkant) en zwarte snor, elk apart.

### [v0.0.231] - Charlatan-Alakazam: Gemini-ontwerp gekozen
- Ronde 4 (achterovergekamd haar) afgekeurd ("erg lelijk"); zwarte snor weigerde Gemini. Jordi kiest ronde 3 als Gemini-ontwerp: `alakazam_regional/referenties/gemini_gekozen_charlatan.png`. In de sprite: snor zwart (zelf), licht/contrast naar Gen 3. Les in GEMINI.md.

### [v0.0.232] - Charlatan-Alakazam: bijsturing v5 (kleding als lijf, oren)
- Jordi wil de kleding natuurlijker als lijf en andere oren. `PROMPT_v5.md`: smoking alleen als kleurzones van Alakazams eigen platen (schouders zwart, borst wit, knieën zwart), geen naden/zomen/manchetten, strikje als tekening (Rowlet), oren horizontaler naar achteren.

### [v0.0.233] - Charlatan-Alakazam: ronde 5, bijsturing v6
- Ronde 5 opgeslagen. Jordi: oren van het origineel (ronde 3) beter; zijkanten en rug zwart, "beetje mr mime/rime lijn idee". `PROMPT_v6.md` met ronde 5 als basis en ronde 3 alleen voor de oren. Daarna: "evenals de bovenarmen" (ook zwart).

### [v0.0.234] - Charlatan-Alakazam: ronde 6
- Ronde 6 opgeslagen. Jordi: lijfsilhouet klopt nu, hoofd van ronde 3 is beter, lijfkleuren nog verbeteren.

### [v0.0.235] - Charlatan-Alakazam: samengesteld model, bijsturing v7
- Hoofd van ronde 3 op het lijf van ronde 6 (`samengesteld_kop3_lijf6.png`). `PROMPT_v7.md` (Jordi): onderarmen en bovenbenen niet zwart, schouderstukken als aparte platen, Alakazam-anatomie aanhouden.

### [v0.0.236] - Charlatan-Alakazam: silhouet vast, SPEC voor de frontsprite
- Ronde 7 opgeslagen; Jordi: silhouet klopt, kleuren aan Claude. `alakazam_regional/SPEC.md` met model (silhouet ronde 7, hoofd ronde 3, niet spiegelen) en kleurzones uit Jordi's woorden; maker-agent gestart.

### [v0.0.237] - Charlatan-Alakazam: frontsprite rondes 1–3
- Maker-agent volgens de Gemini-werkwijze: `alakazam_regional/kleur_r1..r3/` (silhouet = ronde 7 verkleind, kleurzones uit SPEC, 14 kleuren, kijkt naar rechts). Na r1 reparaties van Claude (gezicht, snor, zwarte massa), na r2 keurdersreparaties (rechterbovenarm zwart, kin/hals grijs, linkersnorkrul, kaartranden, mondlijn). r3 naar Jordi.
- r4 (Jordi: "de snor is ook nog teveel snor en niet genoeg in alakazam stijl zoals in het model"): snor als twee dunne snorharen van 1 px uit de snuit, band weg; stompje tussen hals en arm hoort bij de arm; schaduw onder de kaak.
- Jordi over r4: snor "2 haren die helemaal niet bij alakazam passen", "heel slordig afgewerkt", linkerkant hoofd, wit front als rechte lijn, handen "pixel blurs", voeten slordig; "Ik wil hem pas zien als die echt lijkt op het model". Verse maker (r5) met de onderlaag-methode (gekwantiseerd model, kleuren mappen, alleen technisch opschonen); snor als omlijnde streng in twee varianten (zwart / grijs). Les in GEMINI.md.
- Snor blijft grijs (Jordi: "nee houd hem grijs"); SPEC, POKEMON.md en Stand van zaken bijgewerkt.
- Correctie (Jordi): "ik heb nooit gezegd zwart, ik heb gezegd dat het kan vervagen naar zwart, maar ik ben tevreden met de grijze". "Zwarte snor" was een verkeerde lezing van Claude; SPEC en README bijgewerkt.
- Regel "na 2 mislukte rondes stoppen" weggehaald (Jordi: "die twee rondes misgaan mag je weghalen, want de poedelmot methode heeft bewezen dat er meer rondes nodig zijn, maar het resultaat dan uitstekend is"): CLAUDE.md, SPRITE_KERN.md, GEMINI.md.

### [v0.0.238] - Charlatan-Alakazam: frontsprite r5–r7 (poedelmot-methode)
- Verse maker vanaf het gekwantiseerde model (onderlaag, lijnkaart, px-metingen): r5 snor als omlijnde grijze streng, nette handen/voeten, wit front volgt de vorm. Keurder: snor, kop, voeten opgelost.
- r6: onderarmen grijs (Jordi; de horizontale rechterarm is de onderarm, keurder r2 had dat fout), tapse vingerlijnen, schoppen los, knieglans.
- r7 (Claude, 19 px keurdersreparaties): onderarmen terug naar 3 tinten, schaduw als sikkel, geen banding. Controle: open randen 0, losse o 0, alpha-diff 0. Herkeuring + DFC-eindkeuring: PASS na deze reparaties.

### [v0.0.239] - Charlatan-Alakazam: r8 (pupil, handen)
- r8: pupil 1 px naar links ("pupil perfect"), rechterhand A goed. Linkerhand nog niet: r9 maakt L1 (model nagemaakt) en L2 (grotere vuist, voorstel Claude). Daarna het lijf: tuxedokleuren in het lichaam verwerken zoals bij Mr. Rime, niet te cartoony (Jordi; SPEC bijgewerkt).
- r9–r10: linkerhand L1 (model nagemaakt; Jordi: "Links heeft in elk geval de kaart zeeer netjes vast") en L2 (vuist); r10 liet de onderarm doorlopen in de hand (Jordi: "nu heb je van een arm een hand gemaakt"). r11: armkleuren zoals het model, onderarmen zwart en bovenarmen grijs (Jordi), vorm ongewijzigd.
- r12–r12c: rechterbovenarm grijs; r12/r12b te smal (Jordi: "de rechterbovenarm is nog niet helemaal grijs, kom op he", "is dit geen onderdeel van de arm", "check het model ook"); r12c (Claude, 13 px): het hele stuk van schouder tot elleboog grijs, zoals het model.
- Lijfopties lijf_r1 (O1 grijs lijf + witte borstplaat, O2 + flank vervaagt naar zwart, O3 Mr. Rime-buikvlek, O4 = O2 met klein strikje), na een Mr. Rime-studie; samengevoegd met r12c in `lijf_r1/samengevoegd/` (x34 rij 29–31 blijft omlijning tussen front en arm).
- Keurder lijfopties: O1 PASS (3 px reparaties, door Claude: O1r), O2/O4 FAIL (d/c-strook leest als revers), O3 FAIL (blijft pinguin). O5 = O1r + klein strikje van O4 (voorstel keurder). Keuzevel `lijf_r1/samengevoegd/vel_keuze.png`.
- Rechterschouderplaat (Jordi: "deze pixellijn is schouderblad en dus verkeerd gekleurd"): rij 27 x37–40 van grijs naar zwart plaatmateriaal (nnmm) in O1r, O5, O3 en r12c.
- lijf_r2: 8 vervangers voor het strikje op O1r (Jordi: "teken eens wat en doe ook een stropdas patroon proberen", "geef me meerdere opties"): S1 keelwam, S2 sleutelbeenvlekken, S3 rode keelvlek, S4 rode stropdastekening, S5 zwarte streep + rood, S6 geen rood, S7 rode ruit op borstbeen, S8 zwarte streep. Vel `lijf_r2/vel.png`.
- Jordi kiest S1 (keelwam) op O1; eindafwerking gestart in `af_r1/` (DFC-checklist, vergelijking met Gen 3-sprites, één lichtrichting, kleur- en geometriecontrole).
- af_r1: eindafwerking (kop belicht van linksboven, palet 13→11, verre ledematen donkerder, oorknikje weg); DFC/checklist PASS op richtlijnpunten na. Eindkeurder: FAIL op selout (58 % zwart aan de lichtkant). af_r2: selout gekleurd (18 % zwart; Gen 3: 3–23 %), meer hooglicht, banding bovenarm weg, deukje kop dicht, onderarm ronder.
- Kadabra-regional: Gemini-prompt v1 (`docs/concept/sprites/kadabra_regional/gemini/PROMPT.md`): charlatan-leerling, één kaart in een "is this your card"-pose, hartteken, design consistent met de charlatan-Alakazam; kijkrichting nog open.
- Kadabra ronde 1 (Jordi: "de pose is teveel hetzelfde, hij moet veel meer de kaart frontaal tonen, is this your card, en zelf wat meer naar links kijken, en iets minder op alakazam lijken, meer op een kadabra versie van die alakazam ook"); prompt v2 met de originele Kadabra als anatomiebijlage.
- Kadabra ronde 2 (Jordi: "dit is te frontaal, hij moet meer driekwart. Plus hij lijkt nog steeds teveel op alakazam en het lijkt alsof die zn middelvinger opsteekt"); prompt v3 zonder Alakazam-bijlage, driekwart naar links, kaart opzij aan gestrekte arm, vastgeknepen tussen duim en vingers.
- Kadabra: klaverteken in plaats van hart (Jordi: "ik wil toch voor een klaver gaan ipv een hart ook"); prompt v3, POKEMON.md en Stand van zaken bijgewerkt.
- Klaver rood (Jordi).
- Kadabra prompt v4 (Jordi: "nee gewoon betere prompt"): twee bijlagen (lijf van Kadabra, kleuren van de Alakazam), pose als gedrag (straatgoochelaar toont kaart aan toeschouwer links), greep tussen duim en wijsvinger.
- Prompt v4 aangepast: alleen de Alakazam als bijlage (Jordi: "ik laat de kadabra bijlage weg dit keer"); Kadabra-lijf in woorden.
- Prompt v4: kaart volledig frontaal, Kadabra zelf driekwart (Jordi).
- Kadabra ronde 4: kaart niet vast, geen "is this your card"-pose; alleen rood op het hoofd (Jordi). Bijsturing `BIJSTURING_v4.md`.
- Kadabra ronde 5: "Helemaal perfect", behalve de open rechterhand (5 mensenvingers). Bijsturingsprompts A/B in `BIJSTURING_hand.md`.
- Kadabra: model aangepast door Claude (Jordi: "pas het model aan met hand met 3 vingers en klauwtjes"): `kadabra_regional/model/model_hand3.png`.
- Kadabra: Claudes eigen handaanpassing afgekeurd ("Jij kan dit dus niet"); Gemini-prompt hand v2 (`BIJSTURING_hand2.md`): hand als kopie van de eigen voeten (drie tenen met klauwtjes). Les in GEMINI.md.
- Kadabra: SPEC vastgelegd (model ronde 5; open hand 3 vingers met klauwtjes en arm in "tahdah/voila"-pose door de maker in de sprite; alleen rode klaver). Stand van zaken bijgewerkt voor de volgende sessie.
- Kadabra-model, tweede poging hand (12 nov): `kadabra_regional/model/model_hand3_v2.png`, uit ronde 8 de vierde vinger weggehaald (3 vingers met klauwtjes in Gemini-stijl); wacht op Jordi.
- Kadabra-model v3: middelvinger recht en taps (Jordi: "lijkt nu net alsof die gebroken is"), `model/model_hand3_v3.png`.
- Kadabra-model v4: aansluiting van de middelvinger op de hand glad gemaakt (Jordi: "het is de verbinding aan de hand die nog steeds krom is"), `model/model_hand3_v4.png`.
- Kadabra-model v5: hand naar Jordi's schets (handpalm met drie vingers als waaier naar rechts), `model/model_hand_v5.png`.
- Kadabra-hand: v5 afgekeurd ("echt niet mooi"); Gemini-prompt met Jordi's schets als bijlage (`gemini/BIJSTURING_hand3_schets.md`). Les in GEMINI.md.
- Kadabra-model v7: uit Gemini's schets-hand (ronde 9) de duim weggehaald, drie vingers als waaier naar rechts: `model/model_hand_v7.png`.
- Kadabra: v7 afgekeurd (geen duim); complete nieuwe Gemini-prompt `kadabra_regional/gemini/PROMPT_v5.md` (pose van ronde 5 in woorden, alleen rode klaver, handen "zoals zijn voeten": duim + twee vingers met klauwtjes).
- Kadabra ronde 10: A (open hand met duim + 2 vingers, "het beste gelukt tot nu toe") en B (meer de houding van Kadabra); Jordi neigt naar B.
- Kadabra: model = ronde 10 B (Jordi: "de 2e is beter"); beide handen naar 3 vingers in `model/model_B_hand3.png` (wacht op Jordi); extra bronnen in `referenties/`.
- Kadabra-model: kaarthand zonder nagels op de gebogen vingers (Jordi).
- Kadabra-model: kaarthand omgedraaid (handpalm naar de kijker, duim over de kaart; Jordi: "zouden wij als kijker de binnenkant van de hand moeten zien").
- Kadabra-model: kaarthand = Gemini's eigen hand met één vinger minder (Jordi).
- Kadabra-model akkoord (Jordi: "ja prima"): `kadabra_regional/model/model_B_hand3.png`. Les in GEMINI.md (vinger weghalen uit Gemini's eigen pixels).
- Kadabra: frontsprite gestart (`kadabra_regional/kleur_r1/`, poedelmot-methode, palet van de charlatan-Alakazam); in de sprite krijgt de kaartvinger een nagel (Jordi).

### [v0.0.240] - Charlatan-Alakazam af
- Jordi (13 nov): "zet de alakazam alvast in af". `alakazam_regional/af/` = af_r2 (sprite, 8×, raster); op het overzichtsvel `showcase/frontsprites_af.png` (27 sprites, "Alakazam (regional)", Dark/Psychic); Stand van zaken bijgewerkt. Gepusht naar main.

### [v0.0.241] - Kadabra-regional: frontsprite r1–r2
- r1 (maker, poedelmot-methode, model `model/model_B_hand3.png`, palet van de charlatan-Alakazam, 62×54 px): keurder eis 1 PASS, eis 2 FAIL (grijs te licht, lichtkant 2 % zwart). r2: grijs een stap donkerder (gem. 181,5; Alakazam 179,9), lichtkant 12 %, linkerplaat zwart, kin opgeruimd, klavervoet 2 px; klavervarianten A (4×4) en B (5×5) op het vel. Nagel op de kaartvinger zit erin maar leest op 1× niet.
- Kadabra r2 naar Jordi: "de schoppen ipv de klaver is mogelijk een beter idee, verder zie ik zijn pupillen niet en is de kaart net niet goed genoeg, verder erg prima". r3 gestart (verse maker): schoppen op het voorhoofd, pupillen, kaartvarianten.
- Kadabra r3: varianten voor de rode schoppen op het voorhoofd (1–3), de ogen met pupil (1–3) en de kaart (A modelmaat, B 7×10 rechtop, C 9×12); beste combinatie van de maker: schoppen_3 + oog_3 + kaart_B. Vel `kadabra_regional/kleur_r3/vel.png`; wacht op Jordi's keuze.
- Kadabra r3 naar Jordi: kaart niet rechtop, schoppen niet op de juiste plek van het hoofd. r4: schuine kaart (K1–K3) en positievarianten voor de schoppen (P1–P3).
- Kadabra r4: studie van de ster bij de Kadabra-sprites (op de middellijn, vult de ruimte tussen de ogen, vervormt niet); schoppen in positievarianten P1–P5 langs de middellijn (r3 lag 1 px te laag/links), oog_1 (alleen pupil) in de sprite, kaart schuin (±18°, K1–K3). Beste combinatie van de maker: P1 + oog_1 + K2. Vel `kadabra_regional/kleur_r4/vel.png`; wacht op Jordi.
- Kadabra r4 afgekeurd (kaartvorm, schoppen te groot en verkeerd geplaatst; "Maak er maar een ruit van"). r5 (Claude zelf, op r2): rode ruit op de modelplek (A/B), oog_1, kaart naar de goedgekeurde Alakazam-kaart. `kadabra_regional/kleur_r5/`.
- Kadabra r6: ruit 1 px naar rechts (Jordi: "de ruit mag 1 pixel naar rechts, daarna mag die naar eindkeuring"); A (3×5) en B (5×5) in `kadabra_regional/kleur_r6/`; eindkeuring gestart.
- Eindkeuring Kadabra r6 afgebroken door de gebruikslimiet (13 nov); Stand van zaken bijgewerkt: eindkeuring en ruitkeuze (A/B) staan nog open.

### [v0.0.242] - Kadabra-regional: eindkeuring, r7
- Eindkeuring r6 (DFC, checklist, naast Kadabra/Alakazam/Sneasel/Umbreon en de charlatan-Alakazam): PASS met kleine reparaties (lichtkant 10 % zwart, palet identiek aan de Alakazam, 1232 px). Advies keurder: ruit B (5×5) leest als ruit, A (3×5) als stip.
- r7 (Claude): nagel los van de kaart ((6,23) a→d) en tapse binnenlijn aan de oorbasis ((27,15) b→d). Niet gedaan (silhouet = model): oorpunt en elleboog 1 px. `kadabra_regional/kleur_r7/` (A en B); wacht op Jordi's ruitkeuze, dan naar `af/`.

### [v0.0.243] - Kadabra-regional af
- Jordi: "B want A is geen ruit, maak maar rond". `kadabra_regional/af/` = kleur_r7 B (ruit 5×5); op het overzichtsvel als "Kadabra (regional)", Dark/Psychic (28 sprites); Stand van zaken en lessen (GEMINI.md) bijgewerkt. Gepusht naar main.
- Namen (Jordi): "ze blijven kadabra en alakazam heten"; POKEMON.md en Stand van zaken bijgewerkt.

### [v0.0.244] - Poedelmot-lijn: tussenvorm poesrups
- Jordi (13 nov): de tussenvorm tussen Pupoodle en Lanymph wordt een poesrups (puss caterpillar); letterlijk in `POKEMON.md` en `IDEEEN.md`. Het idee stond nog nergens in de repo. Gemini-prompt geschreven; nog geen model.
- Poesrups Gemini ronde 1 afgekeurd (pruik); `sprites/poesrups/gemini/README.md`, les in GEMINI.md, nieuwe prompt.

### [v0.0.245] - Poesrups: frontsprite af
- Tussenvorm van de poedelmot-lijn (Pupoodle → poesrups → Lanymph), Bug/Fairy (Jordi). Gemini-model gekozen na 3 promptrondes (`sprites/poesrups/gemini/README.md`); sprite 54×33 in 4 rondes: r2 gekozen ("Ik vind ronde 2 al uitstekend"), r3 (kam groter) verworpen, r4 kleurronde, eindkeuring Dragonfly Cave + Gen 3 PASS, 20 px tintreparatie.
- `sprites/poesrups/af/`; overzichtsvel `showcase/frontsprites_af.png` (28 sprites); POKEMON.md, SPEC, lessen (GEMINI.md, SPRITE_WERKWIJZE.md), Stand van zaken.

### [v0.0.246] - Octillery-evolutie: Gemini-prompts
- Overleg (Jordi, 10 nov): Octillery-evolutie wordt een kraken met wapens, Water/Steel, groter en zwaarder, organisch metaal, max. 3 kanonnen, driekwart; geen oorlogsschip, beta-tank valt af. POKEMON.md bijgewerkt.
- Twee Gemini-prompts (A: gatlingsnuit + 2 tentakelkanonnen, B: 2 kanonnen op de mantel + snuit) met Octillery/Remoraid-bijlagen op 8×: `docs/concept/sprites/octillery_evo/gemini/`.

### [v0.0.247] - Octillery-evolutie: ronde 1 en prompt A2
- r1 (A en B) afgekeurd door Jordi ("gewoon octillery met wat kanonnen"); plaatjes en feedback in `octillery_evo/gemini/PROMPT.md`. Verder met richting A: meer kraken, echt oorlogswapen, steel natuurlijk zoals bij Empoleon. Nieuwe prompt A2.
- Les in GEMINI.md: "keep from X" geeft X met accessoires, ook zonder bijlage; steel als anatomie beschrijven.

### [v0.0.248] - Octillery-evolutie: r2, Humboldtinktvis, prompt A3
- r2 afgekeurd ("goedkoop, wat metaal erop geplakt"). Jordi: wapens als lichaamsdeel, Gemini laten ontwerpen, Humboldtinktvis i.p.v. kraken, gatling mag organisch, kanonnen onderdeel van de tentakels, mooi pantser zoals andere Steel-types. Studie Steel-voorbeelden + prompt A3 in `octillery_evo/gemini/PROMPT.md`.

### [v0.0.249] - Octillery-evolutie: r3 en prompt A4
- r3 (A3): vorm en anatomie beter, tentakelkanonnen goed; sifonwapen en pantser moeten organischer (Jordi). Prompt A4 met r3 als bijlage in `octillery_evo/gemini/PROMPT.md`.

### [v0.0.250] - Octillery-evolutie: r4 en prompt A5
- r4 (A4 met r3 als bijlage) "veel slechter": vorm weg, metaal past niet bij het lijf. Terug naar A3 (Jordi): compact Gen 3-formaat (niet te breed), staal alleen als textuur die op pantser duidt (geen platen; Jordi's overzicht van Steel-Pokémon in `octillery_evo/referenties/`), gatling wordt een rode octopusmond met een andere vorm, een soort kanon zoals bij Octillery. Prompt A5.

### [v0.0.251] - Octillery-evolutie: r5 en prompt A6
- r5 (A5): "juist, nu komen we ergens". Jordi: meer uitgestrekt (geen bal), mond meer gatling, schietende tentakels op schouderhoogte, 2 tentakels als rupsbanden, 2 kanonnen, voorste 2 gewone tentakels. Prompt A6.

### [v0.0.252] - Octillery-evolutie: r6 en prompt A7
- r6 (A6) minder goed: aders, rupsbanden niet als tentakels, gatling mislukt. Jordi: rupsbanden = zichtbaar tentakels in rupsbandvorm; kanonnen van r5 maar over de schouders; mantel van r5 als natuurlijk pantser; mond wordt een hypermodern krachtig kanon. Prompt A7 (basis A5).

### [v0.0.253] - Octillery-evolutie: r7 en prompt A8
- r7 (A7): maar één kanon, rechtertentakel klopt niet, rupsband te veel rupsband ("slechts tentakels in de vorm ervan, zo gevouwen"). Prompt A8: twee kanonnen over beide schouders, rupsbanden alleen gevouwen tentakels, precies zes ledematen; alles moet netjes aansluiten (Jordi: "het sluit ook allemaal niet netjes aan he"), alle ledematen uit één ring onder de ogen.

### [v0.0.254] - Octillery-evolutie: r8, zelfkritiek, prompt A9
- r8 (A8): "het wordt er niet beter op". Op Jordi's verzoek kritiek op de eigen prompts (tegenspraak uitgestrekt/compact, het woord "tank", "ridged", vormloos "hypermodern", "lobster", tentakels zonder begin/eind) en een laatste prompt A9 met elke tentakel uitgebreid beschreven (begin, verloop, eind, zichtbaarheid in driekwart). Alles in `octillery_evo/gemini/PROMPT.md`.

### [v0.0.255] - Octillery-evolutie: r9, Gemini-rondes klaar
- r9 (A9): posities van de tentakelkanonnen kloppen, de rest vergeten. Jordi: "Design 5 blijft het beste". Verdere aanpak wacht op Jordi.

### [v0.0.256] - Octillery-evolutie: SPEC en aangepast model v1
- r5 bevroren als ontwerp (`octillery_evo/referenties/gemini_gekozen_r5.png`), SPEC met Jordi's toegestane wijzigingen (kanonnen over de schouders, 2 rupsband-tentakels, 2 gespreide tentakels; kop 100% r5; kanontentakels mogen de kop deels overlappen). Schets `schets_tentakels.png`.
- Maker bouwde `model/model_v1.png` uit r5-onderdelen (kop: 0 afwijkende pixels buiten de kanonoverlap); wacht op Jordi.

### [v0.0.257] - Octillery-evolutie: ontwerp gekozen
- Gemini r10 (rupsbanden, Jordi) + de hele kanontentakel uit r5 samengevoegd (`octillery_evo/samenvoeg/`, scripts `seg.py`/`plak.py`). Jordi: "juist, dat is m" → `referenties/ontwerp_gekozen.png`. Formaat naar vierkant via Gemini (prompt "Formaat" in `gemini/PROMPT.md`).

### [v0.0.258] - Octillery-evolutie: Gemini-formaatrondes
- r11 (bijsnijden + afwerken) en r12 (compacter): netter, maar rupsbanden en tweede kanon raakten kwijt; Jordi: "Ook dit werkt dus niet". Formaat niet meer via Gemini; keuze tussen vertalen zoals het is (±64×42) of het bovenste kanon inkorten (±64×47) ligt bij Jordi.

### [v0.0.259] - Octillery-evolutie: model v3
- Onderste kanontentakel lager en aansluitend onder de kin (`samenvoeg/v3.png`, nu `referenties/ontwerp_gekozen.png`). Anatomie-analyse (8 tentakels, zuignappen, bewegen als "lopende" octopus) in SPEC. Toegestane afwijkingen voor de sprite: zuignappen op de donkere boog, verkeerde wratten onder de kin weg, plaknaden weg.

### [v0.0.260] - Octillery-evolutie: frontsprite af (kandidaat voor Jordi)
- Frontsprite naar model v3 in 5 rondes (3 makers, 2 keuringen): `octillery_evo/af/octillery_evo.png` (+ `_8x`, `maak.py`), werk in `octillery_evo/sprite/r1–r5`. Formaat zoals het model (±62×41). Toegestane afwijkingen uitgevoerd: zuignappen op de donkere boog, verkeerde wratten onder de kin weg, plaknaden weg; verder vereenvoudigd tot vormen die op 1× lezen.
- Bijna-zwart 36% (r3) → 20,6%; helderheid blijft onder Gen 3 doordat het model donker karmijn is (lichtere paletoptie: `sprite/r4/octi_palet_lichter.png`, Jordi kiest).

### [v0.0.261] - Octillery-evolutie: sprite afgekeurd
- Jordi keurt de sprite uit v0.0.239 af ("er gaat echt zoveel fout dat het niet eens zin heeft om het allemaal te benoemen"). Oorzaken in de werkwijze vastgelegd in `docs/lessen/GEMINI.md`; vervolg wacht op Jordi.

### [v0.0.262] - Octillery-evolutie: terug naar Gemini, prompts P1/P2
- Nieuwe tekening i.p.v. bewerken: compacte pose zodat het ontwerp in 64×64 past. P1 (pose strikt: van voren, mantel in verkorting) en P2 (pose vrij) in `octillery_evo/gemini/PROMPT.md`; zes zichtbare tentakels (de rest achter het lijf). Elk resultaat eerst als 64×64-verkleining toetsen.

### [v0.0.263] - Octillery-evolutie: Gemini r13/r14, toets 64×64, prompt P3
- P1/P2 gaven twee vierkante, op 64×64 leesbare versies (`toets64_r13_r14.png`); Jordi: de ene bolt te veel op, de andere heeft maar één rupsband en is kaal zonder de extra tentakels. Prompt P3: de kale versie als bijlage, met twee gelijke rupsbanden, extra tentakels en gele wratten.

### [v0.0.264] - Octillery-evolutie: Gemini r15, prompt P4
- r15 (P3): tentakels beter, gele wratten erbij; linker rupsband ontbreekt en de zuignappen zijn niet consistent (Jordi). Prompt P4: alleen de linker rupsband gelijk aan de rechter. Plakpoging van Claude niet schoon, weggegooid.

### [v0.0.265] - Octillery-evolutie: Gemini r16, prompt P5
- r16 (P4): twee rupsbanden, maar de linker schiet te ver uit en is anders vormgegeven (Jordi). Prompt P5: linker = spiegelbeeld van de rechter, korter, geen wit.

### [v0.0.266] - Octillery-evolutie: r17, linker rupsband zelf ingekort
- r17 (P5) slechter; Jordi: "Ik heb niet het gevoel dat we vooruit gaan". Geen Gemini-rondes meer voor de rupsband: r16 bewerkt met `octillery_evo/samenvoeg/rups_kort.py` (linker rupsband 75% lang, kleuren van de rechter) → `samenvoeg/r16_kort.png`, wacht op Jordi.

### [v0.0.267] - Octillery-evolutie: prompt P6 (from scratch)
- Jordi vindt de ingekorte r16 ook niet mooi; startprompts zonder bijlage met het hele ontwerp in woorden en alle lessen van de sessie: P6A (twee gelijke korte rupsbanden + vier tentakels) en P6B (geen rupsbanden, zes losse tentakels, uitdrukkelijk niet opgebold).

### [v0.0.268] - Octillery-evolutie: model v4 (onderkant geplakt)
- Gemini r18–r20 (P6A/P6B) vastgelegd; kop en tentakels niet beter dan r16 (Jordi). Op Jordi's plan: rechter rupsband van r16 gekopieerd naar links (achter het lijf), zuignappen geel, wratten op de twee lage tentakels: `octillery_evo/samenvoeg/model_v4.png` (`onderkant.py`). Wacht op Jordi.

### [v0.0.269] - Krassault
- Werknaam Octillery-evolutie: Krassault (Jordi; kraken + assault). Model v4 goedgekeurd als basis; sprite 2 gestart met Jordi's eisen (afwerking, belijning en aansluiting vóór silhouet; rupsbanden als assets).

### [v0.0.270] - Krassault: sprite overnemen i.p.v. hertekenen
- Sprite 2 (r1–r3, hertekend door makers) afgekeurd door Jordi ("alles aan het hertekenen ipv de sprite aan het overnemen"; rupsbanden "prutswerk"). Nieuw in `octillery_evo/sprite3/`: eigen pixelraster van het Gemini-model teruggehaald (127×115), exacte 2×-reductie met regels naar 64×58, rupsbanden als assets in het model naar elkaar toe geschoven (varianten A/B). Vel `sprite3/vel_p.png`; wacht op Jordi's keuze.

### [v0.0.271] - Krassault: silhouet vast, kleurronde 1
- Rupsbanden variant A gekozen; silhouet definitief ("het silhouet staat"). Ontkorrelen (`sprite3/glad.py`) en kleurronde 1 binnen het bevroren silhouet (`sprite3/kleur/r1.png`, bewaakscript `bewaak.py`): omlijning, Gen 3-palet, zuignapringen. Jordi: "veel beter al, begint echt ergens op te lijken nu"; nog: tentakelkanonnen, consistente belijning, kleine tentakels, zuignappen op de rupsbanden, mond.

### [v0.0.272] - Krassault: kleurrondes 2–4 en eindkeuring
- r2 (kanonnen, belijning, kleine tentakels, zuignapringen, mond), r3 (tentakel-aansluitingen en rupsbandkrul na keuring op Jordi's twee vragen), r4 (punten uit de Dragonfly Cave/Gen 3-eindkeuring). Silhouet steeds diff 0. Open: paletvariant B (basisrood een stap lichter) en pupil linkeroog. Alles in `octillery_evo/sprite3/kleur/`.

### [v0.0.273] - Krassault: frontsprite af
- Jordi kiest kleur B (voorkeur Claude/eindkeurder) en de pupil van 2 px ("rechts is completer"). Definitief: `octillery_evo/af/krassault.png` (+ `_8x`, `maak.py`); de afgekeurde brede sprite naar `af/oud_afgekeurd_breed/`. Overzichtsvel bijgewerkt (27 sprites).

### [v0.0.274] - Krassault, poesrups en Kadabra samen op main
- Branches van Krassault (Octillery-evolutie, Water/Steel) en de poesrups (tussenvorm Pupoodle → poesrups → Lanymph, Bug/Fairy) in main gemerged naast de Kadabra-regional. Changelogsecties van die branches hernummerd (poesrups v0.0.244–245, Octillery-evolutie/Krassault v0.0.246–273). Overzichtsvel opnieuw gemaakt: 30 frontsprites. Stand van zaken bijgewerkt.

### [v0.0.275] - Abra-regional: start ontwerp
- Jordi (13 nov): Abra wordt puur Dark, nog geen magiër maar wil het worden, nog geen smoking, zelfde huidskleur als Kadabra/Alakazam. Letterlijk in `POKEMON.md`; ontwerprichtingen voorgelegd.

### [v0.0.276] - Idee: Cosmic-type
- Jordi's idee voor een nieuw type Cosmic (kandidaten, Cosmic Power, opmerking over de typetabel) met de huidige repo-types van de kandidaten in `docs/concept/IDEEEN.md`. Nog niets besloten.

### [v0.0.277] - Cosmic: matchup-voorstel, correcties
- Jordi's matchup-voorstel voor Cosmic in `IDEEEN.md`. Correctie: Minior is Rock/Flying (niet Normal) en staat uit; `TYPE_MYSTERY` kan niet hergebruikt worden (codemarkering voor "geen type"), Cosmic krijgt een eigen nummer.

### [v0.0.278] - Cosmic: Ghost en Electric-resist eruit
- Jordi: Ghost uit de Cosmic-matchups, geen Electric-resist. Stand in `IDEEEN.md`.

### [v0.0.279] - Cosmic: naam en Fairy-nerf
- Jordi's vraag over de naam Cosmic en "fairy mag een flinke nerf" in `IDEEEN.md`.

### [v0.0.280] - Cosmic tegen Cosmic: super effective
- Jordi kiest super effective voor Cosmic tegen Cosmic. Volledige matchups in `IDEEEN.md`.

### [v0.0.281] - Typetabel met Cosmic als afbeelding
- `docs/concept/typetabel_cosmic.png`: alle 19 types incl. Cosmic (stand v0.0.229), om door te sturen.

### [v0.0.282] - Cosmic besloten
- Jordi: "we gaan het doen". Cosmic als 19e type in `docs/concept/CONCEPT.md` (matchups, kandidaten, techniek); een gym of E4-lid krijgt Cosmic (welke: open). Taak in `TODO.md`; uitwerking in een later gesprek.
- Nieuw idee in `IDEEEN.md`: de ruimte en de diepe zee als mysterieuze gebieden, mogelijk met eigen legendaries.

### [v0.0.283] - Cosmic-afspraken in main, Curiqui Psychic/Cosmic
- Jordi: "alle afspraken uit die niet-gemergede branch mogen gemerged worden en rondgemaakt". Cosmic-branch gemerged (secties hernummerd naar v0.0.276–282): Cosmic is besloten (matchups, kandidaten, techniek in `CONCEPT.md`/`IDEEEN.md`, typetabel `typetabel_cosmic.png`).
- Jordi: "Geef Curiqui gelijk Cosmic als secondary type". Curiqui is nu Psychic/Cosmic (POKEMON.md, Stand van zaken, overzichtsvel). Eigen Cosmic-badge voor het vel in `showcase/types/cosmic.png` (letters uit de bestaande typebadges, indigo); nog niet in de ROM.

### [v0.0.284] - Nieuwe ronde ideeën
- `IDEEEN.md`: nieuwe sectie (8 nov) met Jordi's vier richtingen, Dundragoon (lome, grappige draakevolutie van Dunsparce) en de nog niet bestaande typings (Ice/Poison, Fire/Fairy, eventueel Ground/Fairy); repo-check van die typings en voorstellen van Claude (open).

### [v0.0.285] - Reactie op de nieuwe ronde ideeën
- `IDEEEN.md`: Jordi's reactie (Dundragoon tweede vertakking naast Dudunsparce, vuurwerk ja, Ice/Poison-voorstellen nee, evoluties niet per se).
- `POKEMON.md`: Pachamama Ground/Fairy; Tiwanaku-Golett en mate-Poltchageist gaan we doen.

### [v0.0.286] - Ideeën: overzicht sowieso doen / brainstormfase
- `IDEEEN.md`: bovenaan een overzicht met wat we sowieso doen (Dundragoon, Ice/Poison-Pokémon, vuurwerk, Pachamama Ground/Fairy, Tiwanaku-Golett, mate-Poltchageist, Yanma Bug/Dragon, iets met een condor) en wat nog in de brainstormfase zit.

### [v0.0.287] - Dudunsparce eruit (besluit), Tiwanaku-type open
- `IDEEEN.md`/`POKEMON.md`: Dudunsparce komt niet in de game (Dundragoon is de draakvertakking van Dunsparce); voor de Tiwanaku-Golett is nog geen type bedacht. Technisch zit Dudunsparce nog in de ROM (Dunsparce evolueert met Hyper Drill); uitzetten gebeurt samen met Dundragoon.

### [v0.0.288] - Mate: vorm of origineel open
- `IDEEEN.md`/`POKEMON.md`: voor mate is nog open of het een Poltchageist/Sinistcha-vorm of een originele Pokémon wordt.

### [v0.0.289] - Dudunsparce uit de ROM
- Nieuwe schakelaar `FU_DUDUNSPARCE` (FALSE) in `include/config/species_enabled.h`: Dudunsparce (beide vormen) is uit de soortdata, vormtabel, kleurvarianten en kreten; Dunsparce evolueert niet meer met Hyper Drill (Jordi, 8 nov). Dundragoon komt later als evolutie.
- `IDEEEN.md`/`POKEMON.md`: condor-Pokémon sowieso; Venomoth-vuurvlieg (Electric/Fire) bij de Venomoth-regional form.
- ROM: `__rom_end` 0x08E16B18, ±17,9 MB vrij.

### [v0.0.290] - Ideeën: grote nieuwe lijst (9 nov)
- `IDEEEN.md`, overzicht: sowieso Banette-evolutie, Bartitsu-Mr. Rime, blobfish-lijn, Kricketune-dirigent, hoatzin, Galápagos-vormen, Venomoth-vuurvlieg (evolutie via een move, opnieuw met Gemini), condor = Hanan Pacha; brainstorm: Victreebel-vorm, Mr. Mime-vorm, Ledian, Lanturn, Sunflora, Golofa/Pinsir, Shuckle, Delibird, Octillery, Ninjask, Sableye, Mawile, Manectric, Cacnea/Maractus, Kecleon, Tropius, Absol, Glalie, Nazca-Pokémon, Flamigo. Repo-check van de dex-status.
- `POKEMON.md`: Venomoth-vorm en condor-legendary bijgewerkt.

### [v0.0.291] - Venomoth-vuurvlieg: onderbouwing
- `POKEMON.md`: waarom Venonat → vuurvlieg conceptueel klopt (Pokédex: door licht aangetrokken, eet insecten; *Photuris*; precedenten).

### [v0.0.292] - Venonat: inspiratie
- `POKEMON.md`: Venonat is op meerdere insecten gebaseerd, dus de evolutie kan alle kanten op (Jordi).

### [v0.0.293] - Spaceworld-ghosts erin, Delibird-evolutie, Golofa-foto
- `POKEMON.md`: Norowara en Kyonpan komen in de game; Raitora voorlopig niet.
- `IDEEEN.md`: Delibird-evolutie sowieso; blobfish-idee en Nazca-astronaut goed bevonden; Lanturn-hengelvis nog open; Golofa-foto van Jordi (Salento) als referentie.

### [v0.0.294] - Nazca-astronaut en Golofa-kever sowieso
- `IDEEEN.md`: de Nazca-astronaut komt erin; de Golofa-kever ook (regional Heracross of Pinsir nog open, met achtergrond over beide).

### [v0.0.295] - Heliamphora-Bellsprout sowieso
- `IDEEEN.md`: regional form van de Bellsprout-lijn naar *Heliamphora* (tepuis) gaat er sowieso in.

### [v0.0.296] - Tank-Octillery sowieso
- `IDEEEN.md`/`POKEMON.md`: de tank-Octillery (Spaceworld-beta) wordt een regional form van Octillery, met een nieuwe evolutie daarna.

### [v0.0.297] - Darwins vliegend hert geschrapt
- `IDEEEN.md`: Darwins vliegend hert (als Pinsir-vorm/evolutie) geschrapt, net niet uniek genoeg (Jordi).

### [v0.0.298] - Octillery-evolutie: kraken-battleship
- `IDEEEN.md`: richting voor de evolutie na de tank-Octillery: een soort kraken-battleship (Jordi).

### [v0.0.299] - Voorstellen regional forms met andere typen
- `IDEEEN.md`: lijst regional forms die type en rol compleet veranderen (Golofa-Heracross, pichiciego-Sandshrew, holenuil-Hoothoot, manenwolf-Growlithe, brulaap-Mankey, killer bee-Combee, Torkoal-locomotief e.a.), alles open.

### [v0.0.300] - Regional forms, niet Zuid-Amerikaans
- `IDEEEN.md`: Jordi is van de vorige lijst nog niet overtuigd; nieuwe lijst zonder Zuid-Amerikaanse link (goochelaar-Alakazam, brandweerhond-Arcanine, koffie-Snorlax, badeend-Golduck, onweer-Altaria, ijscokar-Miltank, origami-Skarmory, Zapacha-Mimikyu), alles open.

### [v0.0.301] - Pre-evolutie Bartitsu-Mr. Rime
- `IDEEEN.md`: origami, brandweerhond en nimbus eventuele opties (Jordi nog niet tevreden over link/uitvoering); voorstellen voor een regionale Mr. Mime als pre-evolutie van Bartitsu-Mr. Rime (bokser, polospeler, conducteur, Watson).

### [v0.0.302] - Jiujitsu-Mr. Mime
- `IDEEEN.md`: richting Jordi: regionale Mr. Mime als BJJ-vechter op zijn rug in een gi ("get into my guard"), daarna Bartitsu-Mr. Rime als oude gentleman met wandelstok.

### [v0.0.303] - Mime Jr. blijft, naamvoorstellen eindvorm
- `IDEEEN.md`: Mime Jr. blijft gewoon; typen nog open; naamvoorstellen voor de Bartitsu-eindvorm (Sir Mime, Mr. Prime e.a.).

### [v0.0.304] - Mr. Prime
- Naam van de Bartitsu-eindvorm: **Mr. Prime** (Jordi). `IDEEEN.md` en de werknamen in `POKEMON.md`.

### [v0.0.305] - Voorstellen Galápagos-regional forms
- `IDEEEN.md`: darwinvinken-Pikipek, reuzenschildpad-Torkoal, lavacactus-Cacnea, hamerhaai-Sharpedo, Sally Lightfoot-Krabby, zeeleguaan-Salandit, blauwvoetgent-Swanna, zeeleeuw-Spheal, Cramorant, Kilowattrel (open).

### [v0.0.306] - Kecleon-evolutie: leguaan
- `IDEEEN.md`/`POKEMON.md`: Kecleon krijgt een leguaan-evolutie die plaatsgebonden op de Galápagos-locatie evolueert (zoals Nosepass en Magneton). Welke leguaan en type: open.

### [v0.0.307] - Oricorio-vormen sowieso, Keccles evolueert op de Galápagos
- `IDEEEN.md`: de eerder besproken Oricorio-vormen (samba, tango, cumbia) gaan we sowieso doen; Keccles evolueert ook op de Galápagos-locatie (laat in het verhaal).

### [v0.0.308] - Geen cueca/marinera-Oricorio
- `IDEEEN.md`/`DEX_NOMINATIES.md`: cueca en marinera komen er niet in; welke leguaan voor Kecleon bedenken we later.

### [v0.0.309] - Ideeën Jordi: Galápagos-opties en meer
- `IDEEEN.md`: nieuwe lijst opties van Jordi (boobies, vampiervink, fregatvogels, cormorant, pinguïn, mockingbird, kerkuil, haaienlijn met hamerhaai, batfish, Pincurchin-zee-egel, chocolate chip-Staryu, Binacle-schildpad, pistoolgarnaal, reuzenkrab-Kingler, Corsola op dood koraal, mierenleger, bouwvakker-Bibarel, hannya, Andes-Baltoy, tempel-Pokémon, vlieg → mug, early game Bug, Ghost-mythes); Torkoal-schildpad, Sharpedo-hamerhaai en lavacactus-Cacnea geschrapt.

### [v0.0.310] - Pincurchin terug, carpenter bee-Combee
- `P_FAMILY_PINCURCHIN` weer aan in `species_enabled.h` (Jordi): krijgt een regional form (pencil-spined sea urchin). ROM: ±17,9 MB vrij.
- `IDEEEN.md`: Combee-regional als carpenter bee sowieso, evolueert onafhankelijk van geslacht.

### [v0.0.311] - Spooktrein sowieso
- `IDEEEN.md`: een trein-/spooktrein-Pokémon gaat er sowieso in (Jordi); verder deze sessie diverse voorstellen (Amazone-insecten, Pinsir-evolutie als tor/kaiju, poesrups-tussenstadium, Ghost-mythes, early game Bug).

### [v0.0.312] - Pseudo-draak: pitahaya
- `IDEEEN.md`: de pseudo-legendary draak wordt pitahaya-geïnspireerd (Jordi).

### [v0.0.313] - Sneeuwbol sowieso, Rock-ideeën Salta
- `IDEEEN.md`: sneeuwbol-Pokémon sowieso (Jordi); pitahaya-draak waarschijnlijk Grass/Dragon; typen-check (Rock leeg, Water en Steel dun); Rock-voorstellen rond Salta (gekleurde bergen, Cono de Arita, Quebrada de las Conchas, puimsteenveld, Ischigualasto, Llullaillaco).

### [v0.0.314] - Yareta, Copiapoa, Rock-Cacnea; lagen-Pokémon mesa-stijl
- `IDEEEN.md`: met yareta en Copiapoa gaan we iets doen; Jordi neigt naar een Rock-regional Cacnea-lijn (misschien zonder Grass); lagen-Pokémon in de stijl van het Minecraft-mesagebied.

### [v0.0.315] - Ice/Poison: kikkers met giftige kristallen
- `IDEEEN.md`: de Ice/Poison-lijn wordt een lijn kikkers met giftige kristallen op ze (Jordi), met echte hoge-Andes-kikkers als haakjes; sneeuwbol-uitwerking open; typen-telling.

### [v0.0.316] - Ice/Poison als regionale Poliwag-lijn
- `IDEEEN.md`: de kristalkikker wordt (waarschijnlijk) een regionale Poliwag-lijn; Poliwag en Poliwhirl sowieso, eindvorm (Poliwrath, Politoed of een nieuwe derde) open. Cinnaber als favoriet mineraal; eis: duidelijk anders dan Glimmora.

### [v0.0.317] - Harpij-arend: Braviary-vorm
- `POKEMON.md`/`IDEEEN.md`: de harpij-arend wordt een eigen Braviary-vorm (Jordi); vraag of Rufflet meegaat.

### [v0.0.318] - Regionale Rufflet, harpij Steel/Flying, aardappel/maïs-lijn
- `IDEEEN.md`: Rufflet gaat mee in de harpij-vorm; Jordi vindt Steel/Flying tof; nieuwe lijn: aardappel met maiskolf-handen die steeds meer een gerecht wordt.

### [v0.0.319] - Fire/Water erbij, Galápagos-regionals mogen Fire
- `IDEEEN.md`: een Fire/Water-Pokémon komt erbij (Jordi); Galápagos-regionals mogen Fire krijgen; aardappel/maïs-lijn richting (locro, causa, huancaína).

### [v0.0.320] - Onderwater-Oddish (Water/Fire)
- `IDEEEN.md`: een onderwater-Oddish-lijn voor de Galápagos, Water/Fire, geïnspireerd op fan-art maar in een eigen vorm (voorstel: kokerwormen van de hydrothermale bronnen).

### [v0.0.321] - Gaucho-Pokémon, convergente soorten
- `IDEEEN.md`: gaucho-Pokémon met hoed sowieso (optie: regionale Lotad); voorstellen convergente soorten (Ñanduo, pekari-Swinub, opossum-Kangaskhan e.a.); onderwater-Oddish zonder Bellossom.

### [v0.0.322] - Mightyena-evolutie, gaucho-voorkeur
- `IDEEEN.md`: Mightyena krijgt een evolutie die nog meer hyena wordt (Poochyena-lijn moet terug in de dex); lichte voorkeur voor de gaucho als Lotad-vorm.

### [v0.0.323] - Steenmozaïek-kat (Rock), zeeleeuw-Spheal
- `IDEEEN.md`: Rock-katachtige naar Jordi's steenmozaïekbeeldje uit Mexico (foto in `sprites/steenmozaiek/referenties/`); regionale Spheal/Sealeo met nieuwe evolutie, typevoorstellen voor de zeeleeuw.

### [v0.0.324] - Ideeënronde samengevat en met main samengevoegd
- `POKEMON.md`: nieuwe sectie "Besloten in de ideeënronde (Jordi, 8–10 nov)" met alle keuzes uit het brainstormgesprek, zodat andere sessies ze zien; `IDEEEN.md`-overzicht bijgewerkt (Mime-lijn, Octillery verwijst naar Krassault); Stand van zaken in `CLAUDE.md`.
- Branch samengevoegd met `main` (parallelle sessies); de changelogsecties van dit gesprek zijn hernummerd naar v0.0.284–v0.0.323. Bij Norowara/Kyonpan geldt het nieuwere "komen in de game" (9 nov), bij de tank-Octillery het nieuwere "valt af" (10 nov).

### [v0.0.325] - Cosmic nachtblauw; Abra als straatsloeber
- Cosmic-badge: eerste indigo leek te veel op Ghost/Dragon; Jordi koos nachtblauw ("alle kleuren van vlakken zijn effen"). `showcase/types/cosmic.png`, overzichtsvel opnieuw.
- Abra-regional: Jordi wil een duistere straatsloeber, zonder assets, die er slapjes bij ligt (POKEMON.md); ontwerprichtingen voorgelegd.

### [v0.0.326] - Abra-regional: Gemini-prompt v1
- Jordi: geen mond, ogen dicht, kerf in één oor, geen vachtplukken, geen rood; meer opossum, "die er half dood bij ligt", herkenbaar Abra. Letterlijk in POKEMON.md.
- `sprites/abra_regional/gemini/PROMPT.md` met bijlagen (originele Abra en regionale Kadabra, 8×); open keuzes: kleur van de platen en welke opossumkenmerken.

### [v0.0.327] - Abra-regional: Gemini ronde 1, prompts v2A/v2B
- Ronde 1: pose leest als kruipen (buik, poten naar voren, kop wakker, zweeft). Jordi: "Probeer allebei" → `abra_regional/gemini/PROMPT_v2.md`: A playing possum (zij/half op de rug), B ingezakte Abra-zit.

### [v0.0.328] - Abra-regional: Gemini-model gekozen, sprite gestart
- Ronde 2 (v2B, ingezakte Abra-zit) gekozen: "Deze is uitstekend, die lijkt half dood". `abra_regional/referenties/gemini_gekozen.png`, `SPEC.md`. Sprite via de poedelmot-methode met overnemen van het model (Krassault), geen hertekende onderdelen.

### [v0.0.329] - Abra-regional: sprite r1
- Maker: Gemini-raster teruggehaald (pitch 8 px, natief 127×127, figuur 96×96), exacte 2×2-reductie → 48×49 (1071 px; Abra 951, regionale Kadabra 1232), 10 modeltonen. 12 pixels gerepareerd (buitenrand, gesloten ogen); vlekjes/streepjes, oorkerf en staartrand onaangeroerd. `abra_regional/kleur_r1/` (vel, LOG).
- Open: handen/vingers lezen niet na de reductie, omlijning ±33%, linkeroog 1 px, huidtonen grijzer dan de regionale Kadabra.

### [v0.0.330] - Abra-regional: sprite r2 (Krassault-recept)
- Silhouet bevroren (diff 0 buiten de handen; 3 vingergaatjes uit het model erbij), 9 kleuren, lijnkleur grijs-violet, bijna-zwart 34,6% → 21,3%, 53 modelvlekjes behouden, ogen op de gemeten modelplek. `abra_regional/kleur_r2/`.
- Open (Claude op 8×): onderhelft (armen, handen, benen) nog mozaïek; rechterhand; lijnen samen ±41%.

### [v0.0.331] - Abra-regional: sprite r3
- Verse maker. Onderhelft per lichaamsdeel als banden uit het model (meerderheid per band), binnenlijnen alleen waar het model ≥2 zwarte pixels heeft, toonovergangen als toongrens, lichtere plooikleur voor vingers/tenen, lichte omlijning op de staartbovenrand, rechterhand per pixel uit het model. Kop, romp en silhouet bevroren (diff 0). Lijnen samen 40,7% → 32,3%, zwart 20,9%; 11 kleuren. `abra_regional/kleur_r3/`.

### [v0.0.332] - Abra-regional: keuring r3, sprite r4
- Onafhankelijke keurder (hoofdvraag "nog niet, wel dichtbij"; 11 MOET, 8 MAG; `kleur_r3/KEURING_r3.md`): linkeroog liep over in de kaak, rechteronderarm miste zijn rand, wangvlekje weg, en kleine lijnfouten.
- r4 (Claude, per script `kleur_r4/maak_r4.py`): alle 11 MOET-punten (35 pixels). MAG-punten nog niet.

### [v0.0.333] - Abra-regional: sprite r5
- Jordi over r4: linkeroog diagonaler ("desnoods doe je de linkerpixel 1 omhoog"), lijnwerk niet overal mooi, linkerarm te recht, rare witte pixel in het rechteroor, kop en rechts de staart te veel rechte lijnen.
- r5 (verse maker, 42 px t.o.v. r4): oog A (linkerpixel omhoog) en B (modeldiagonaal), rechteroor-binnenlijn als boog + gat (31,18) dicht (meethulpje telde hooglicht als achtergrond), rechterrand kop en kinlijn naar de modellijn, linkerarm hol zoals het model, staart rechts afgerond (2 silhouetpixels) en bovenrand zwart zoals het model. `abra_regional/kleur_r5/`.

### [v0.0.334] - Idee: sneeuwbol-lijn die Cosmic wordt
- Jordi: "ik zat te denken aan een pokemon lijn die begint als snow globe en daarna cosmic wordt". Letterlijk in IDEEEN.md (bij Sneeuwbol-Pokémon) en POKEMON.md; uitwerking open.

### [v0.0.335] - Sneeuwbol-lijn: eerste richting
- Jordi: eindvorm blijft Ice/Cosmic, groeit uit naar "een soort cosmisch ijs sferisch ding", sneeuwglobe moet een hybride zijn; begint puur Ice en vroeg te vangen, mogelijk 3 fases. Letterlijk in IDEEEN.md, met voorstellen van Claude (open).

### [v0.0.336] - Sneeuwbol-lijn: slak, fase 3 naar de vorm van de Interloper
- Jordi kiest de slak als richting; fase 2 moet meer vooruitgang zijn; fase 3 qua vorm een beetje als de Interloper (Outer Wilds). Letterlijk in IDEEEN.md, met voorstellen van Claude voor fase 2 (open).

### [v0.0.337] - Sneeuwbol-lijn: Interloper = langwerpige vorm
- Jordi: van de Interloper "vooral de langwerpige vorm, de donkere kern hoeft niet". In IDEEEN.md.

### [v0.0.338] - Sneeuwbolslak: Gemini-prompt fase 1
- Jordi akkoord met fase 2 (spiraal, ijskorst, sneeuwstorm binnenin, bevroren spoor), "maar zorg er wel voor dat het in een sprite uit te beelden blijft". Lijn in POKEMON.md.
- `sprites/sneeuwbolslak/gemini/PROMPT.md`: startprompt fase 1 (open keuzes: inhoud van de bol, kleur van het lijf; bijlage tuinslakfoto zelf toevoegen).

### [v0.0.339] - Sneeuwbolslak: keuzes prompt
- Jordi: "1c en 2a": een minuscuul huisje in de bol, lijf lichtblauw-wit. Ingevuld in `sprites/sneeuwbolslak/gemini/PROMPT.md`.

### [v0.0.340] - Sneeuwbolslak: Gemini-ronde 1
- Eerste Gemini-resultaat van Jordi bewaard: `sprites/sneeuwbolslak/gemini/r1_gemini.png`.

### [v0.0.341] - Sneeuwbolslak: Gemini-prompt v2
- Jordi: "ja schrijf die prompt, voetstuk mag blijven". Prompt v2 (nieuw gesprek, r1 als bijlage): kop met gezichtje, contrast glas/lijf, geen dithering, strakke omlijning. In `sprites/sneeuwbolslak/gemini/PROMPT.md`.

### [v0.0.342] - Sneeuwbolslak: Gemini-ronde 2
- Resultaat prompt v2 bewaard: `sprites/sneeuwbolslak/gemini/r2_gemini.png` (omlijning, contrast en ogen beter; kop nog klodderig, onderste voelsprieten lijken pootjes, geen mond).

### [v0.0.343] - Sneeuwbolslak: Gemini-prompt v3
- Jordi: "Ik vind het nog niet duidelijk genoeg een snow globe denk ik"; keuze: "meer sneeuwvlokken". Prompt v3 (r2 als bijlage, alleen meer vlokken) in `sprites/sneeuwbolslak/gemini/PROMPT.md`.

### [v0.0.344] - Sneeuwbolslak: ronde 3 en eerste hybride op 64×64
- Gemini r3a/r3b bewaard; natief raster (pitch 10,24) past direct in 64×64. Stervlokken vallen weg; hybride `sprite/hybride_v1.png` met witte plusjes en losse pixels. Les in GEMINI.md.

### [v0.0.345] - Sneeuwbolslak: sprite ronde 1 (onderlaag + bol blauwer)
- Jordi: vlokken prima, "bol ietsje blauwer", sprite gaan bouwen met de poedelmot-methode, "niet opnieuw dingen gaan tekenen, buiten wat we afgesproken hebben". `SPEC.md` aangemaakt.
- Natief Gemini-raster overgenomen (geen tekenwerk): achtergrond weg, 13 kleuren + transparant, bol-binnenkant eigen paletkleur in twee tinten (A/B). Vel `sprite/r1_vel.png`.

### [v0.0.346] - Sneeuwbolslak: bol B, maattest
- Jordi kiest bol B en wil hem kleiner. Maattest op 40/46/52 px breed (`sprite/maattest_vel.png`).

### [v0.0.347] - Sneeuwbolslak: sprite 46 px (maker r2)
- Jordi: "46 prima"; "nu zijn de ogen wel grotendeels weg" (over Gemini r5) doorgegeven aan de maker; "laat de maker maar doorgaan".
- Maker zette ogen, huisje, vlokken, glans, sneeuwlaag en omlijning met de hand terug op 46×37 (silhouet-diff 0, palet van r1_B). `sprite/maker/r2.png`, vel `vel_r2.png`. Gemini r4/r5 gemeten (r4 niet kleiner; r5 42×35, niet gebruikt).

### [v0.0.348] - Sneeuwbolslak: pupillen kleiner (A/B)
- Jordi: "op de ogen na ben ik tevreden, die zijn een beetje te groot deel van de oogballen nu lijkt". Twee varianten: pupil 2 px (A) en 1 px (B), verder pixeldiff 0. Vel `sprite/maker/vel_r3.png`.

### [v0.0.349] - Sneeuwbolslak: oogtype-probeersels
- Jordi: "nee een ander type oog, dit is alle 3 niet mooi". Maker nam ogen pixel voor pixel over van Magcargo, Surskit, Gastrodon en Sliggoo (alleen de voelspriettoppen, verder diff 0). Vel `sprite/maker/vel_ogen.png`.

### [v0.0.350] - Sneeuwbolslak: frontsprite af
- Jordi: "surskit is de enige die redelijk past, dus ga maar voor die en stuur hem naar de eindkeuring".
- Eindkeuring: PASS met 2 losse pixels gerepareerd. `sneeuwbolslak/af/sneeuwbolslak.png` (+ `_8x.png`), op het overzichtsvel (`showcase/frontsprites_af.png`). Stand van zaken: 31 frontsprites af. Les in GEMINI.md.

### [v0.0.351] - CLAUDE.md: niet meer naar projectgrounded pushen
- Jordi: "nee er moet niet naar projectgrounded gepushed worden, geen idee hoe dat in claude.md is gekomen". Regel in Stand van zaken vervangen.
- Jordi: "haal dat weg": ook de vervangende regel geschrapt; de pushinstructie staat er niet meer in.

### [v0.0.352] - Abra-regional: r6, ogen hangen meer
- Jordi: "kan je beide ogen nog iets meer laten hangen? zoals in het model?". Model gemeten: beide ogen zakken naar de neus toe. r6 (Claude, `kleur_r6/maak_r6.py`): A = rechteroog een nette diagonaal (30,28)(29,29)(28,30) + linkeroog 3 px diagonaal (24,31 erbij); B = alleen het rechteroog. Close-up `kleur_r6/ogen.png`.

### [v0.0.353] - Abra-regional: ogen zoals de echte Abra (variant D)
- Fout van Claude rechtgezet: de echte Abra heeft geen 3 maar 4 px per oog (zwarte diagonaal + donkerbruine pixel recht eronder; linkeroog begint met een bruine pixel). Variant D (`kleur_r6/abra_r6_D.png`, `ogen_D.png`): A + donkere lijntint aan dezelfde uiteinden. Les in GEMINI.md.

### [v0.0.354] - Sneeuwbolslak: rondere bol, Gen 3-belijning en shading
- Jordi (na "af"): bovenkant bol niet rond genoeg; "sowieso zijn de lijnen te strak en te zwart, ik was te vroeg" · "komt niet overeen met andere gen 3 sprites"; daarna "veel netter, nu nog shading, kleur belijning verbeteren".
- Bovenrand bol als cirkel (`sprite/rond/rond_A.png`); verse maker na studie van Castform/Swablu/Spheal: gekleurde selout per vlak, zwart alleen onderaan en in de ogen, sikkelschaduw op bol, voetstuk en voet (`sprite/lijn/r3.png`). Nog niet gekeurd.

### [v0.0.355] - Abra-regional: ogen 1 px naar rechtsboven (variant E)
- Jordi: "schuif beide ogen iets meer naar rechtsboven, want nu zit links vast aan de rand". `kleur_r6/abra_r6_E.png` = D met beide ogen (+1,−1); oude oogplek terug naar de r5-vulling. `ogen_E.png`.

### [v0.0.356] - Abra-regional: ogen 1 px terug naar links (variant F)
- Jordi: "ogen weer 1 pixel naar links, verhouding klopt niet meer". `kleur_r6/abra_r6_F.png` = E met beide ogen 1 px naar links (= D 1 px omhoog). `ogen_F.png`.

### [v0.0.357] - Abra-regional: ogen F gekozen, eindronde schaduw/kleur/lijn gestart
- Jordi: "ja" (F) "schaduw, kleuren en belijning". Basis `kleur_r7/basis_F.png`; eindkeuring Dragonfly Cave/Gen 3 op schaduw, kleuren en belijning.

### [v0.0.358] - Sneeuwbolslak: herkeuring, opnieuw af
- Jordi: "keur maar". Verse keurder: PASS; 3 pixels in de bolsikkel aangepast (geen stijve band meer). Nieuwe versie in `sneeuwbolslak/af/` en op het overzichtsvel; oude versie met zwarte lijnen in `af/oud_zwartelijn/`. Les in GEMINI.md.

### [v0.0.359] - Abra-regional: r7 schaduw, kleuren, belijning (A/B)
- Eindkeuring op basis F ("bijna"): banding op de snuit, twee bijna-dubbele tinten (m, I), vulpixel op de rand, drie randen met wisselende lijnkleur. r7 (37 px, `kleur_r7/maak_r7.py`): m en I opgeheven (9 kleuren), randen één lijnkleur, r3-MAG a/c/d/f uitgevoerd; silhouet en ogen ongewijzigd. Zwart 21,6% (volgt het model).
- Keuze voor Jordi: A = modeltonen, B = huid naar de regionale Kadabra. `kleur_r7/vel.png`.

### [v0.0.360] - Abra-regional: A gekozen; buitenrand en rechte lijnen
- Jordi: "A is prima, hij is juist nog niet een goochelaar zoals Kadabra, maar meer een soort van opossum die weinig hoop heeft, tot die evolved".
- Zwart op de buitenrand gemeten: echte Abra/Kadabra/Sneasel ±40 %, donkere soorten 76–86 %, onze Abra 61 % → te veel. Ronde 8 gestart: buitenrand lichter (selout zoals Abra) en de rechte lijnen die Jordi noemt (staart rechts, lijf rechts, beide armen, kop links).

### [v0.0.361] - Abra-regional: r8 buitenrand en curven
- Buitenrand naar het Abra/Kadabra-recept: 43 randpixels zwart → donkere lijntint (schaduwkant was 100 % zwart); rand-zwart 60,9 % → 42,7 % (Abra 40 %), zwart totaal 21,6 → 17,5 %.
- Curven waar het model ze heeft: staart rechts (1,1,1,2,3,2,1,1,1) en buitenkant linkerarm. Kop links, lijf rechts, binnenkant linkerarm en rechterarm zijn in het model op natieve resolutie recht: lichte curven daar alleen in variant `abra_r8_curve.png` (max. 1 px van het model). `abra_regional/kleur_r8/` (vel, closeup, LOG).

### [v0.0.362] - Abra-regional: r9 schouder + eindkeuring
- Jordi: "nu zitten er rechts op de schouder een paar overbodige pixels". Uitstekende puntpixel (46,31) weg en de dubbele zwarte lijnknoop eronder opgeruimd (5 px; in de curve-variant ook (45,34) weg, 7 px). Rand volgt het model binnen een halve pixel.
- Eindkeuring Dragonfly Cave/Gen 3: hoofdvraag ja; 3 MOET (schouder, uitgevoerd), 4 MAG niet uitgevoerd (3 zouden van het model afwijken). Rand-zwart 42,7 %, zwart totaal 17,4 % (Abra 40,3 / 18,0). `abra_regional/kleur_r9/`.

### [v0.0.363] - Abra-regional: zachtere ogen (r10 A/B)
- Jordi: "de ogen zijn nog wel wat hard met dat pure zwart, kan die iets zachter qua kleur?". `kleur_r10/maak_r10.py`: A = oogkern in de lijnkleur (60,54,80); B = nieuwe tussentint (36,32,52). Beide ook op de curve-variant. `kleur_r10/ogen.png`.

### [v0.0.364] - Abra-regional: frontsprite af
- Jordi: "A is mooi, commit en push naar main". `abra_regional/af/abra_regional.png` (+ `_8x`) = r10 A (r9 met de oogkern in de lijnkleur). Variant met lichte curven blijft in `kleur_r10/abra_r10_curve_A.png`.
- Op het overzichtsvel als "Abra (regional)", Dark (32 sprites). Stand van zaken, POKEMON.md en les (GEMINI.md) bijgewerkt. De charlatan-lijn (Abra, Kadabra, Alakazam) heeft nu alle frontsprites.

### [v0.0.365] - Steenmozaïek-jaguar: frontsprite eindvorm af
- Nieuwe lijn (Jordi): "een soort rock jaguar lijn ... gebaseerd op mijn beeldje uit mexico, 2 fases"; beide puur Rock, welp → volwassen, fase 2 "nog mooier en geavanceerder qua materiaal en kleur". Staand op 4 poten, brullend.
- Gemini: 5 rondes voor fase 2 (tijger met patroon → te buff → illustratie → chibi → gekozen; grotere staart is Jordi's eigen bijsturing). Extra wangoog weggehaald.
- Sprite: Gemini-raster teruggehaald (120×95) en 2× verkleind, alle mozaïekstukken behouden (Jordi's keuze); shading met licht linksboven; oog naar Jordi's pixelaanwijzingen; buikschaduw gecorrigeerd; gekleurde selout aan de lichtkant (Jordi: "ja rechts is echt beter"). Eindkeuring DFC: PASS.
- `docs/concept/sprites/steenmozaiek/af/steenjaguar.png`; op het overzichtsvel (nog zonder naam). Fase 1 (welp) volgt.

### [v0.0.366] - Sneeuwbolslak fase 2: Gemini-prompt
- Startprompt fase 2 (Ice) in `docs/concept/sprites/sneeuwbolslak_fase2/gemini/PROMPT.md`, op basis van Jordi's goedgekeurde voorstellen (spiraal en langwerpig, ijskorst met barsten, sneeuwstorm, bevroren slijmspoor). Bijlage: `bijlage_fase1_8x.png` (afgewerkte fase 1 op wit).
- Keuzes van Claude die Jordi nog niet besprak staan apart in het bestand: rijpspoor als bevroren staartpunt (geen spoor op de grond), huisje half in de storm, voetstuk blijft, ± 56 px.

### [v0.0.367] - Sneeuwbolslak fase 2: Gemini ronde 1
- `sneeuwbolslak_fase2/gemini/r1_gemini.png` opgeslagen. Huis is een schuine kegel met blokkenkorst geworden; vraag aan Jordi of de vorm (schuin omhoog vs. plat naar achteren) en de blokjes goed zijn.

### [v0.0.368] - Sneeuwbolslak fase 2: frontsprite af
- Ontwerp met Jordi via Gemini (rondes r1–r8, `sneeuwbolslak_fase2/gemini/PROMPT.md`): vanaf fase 2 geen slak meer; vorm van een zee-engel (Clione), kruipend, lijf van ijs met kristalstaart; de bol op de rug bevriest en barst, binnenin ontstaat een chaotische sneeuwstorm (in fase 3, de komeet, barst hij helemaal). Model = Gemini r8 met de bol van r7.
- Sprite (56 px breed, op Jordi's keuze): natief raster → onderlaag → maker; bol als echte cirkel (Jordi: "dat moet echt een bol blijven"); meetscripts `lijnkaart.py`, `recht.py` (rechte lijnstukken), `bewaak.py`. Rondes r1–r7b met twee makers, drie keurders en een eindkeuring (PASS, 8 pixels door Claude).
- Af: `docs/concept/sprites/sneeuwbolslak_fase2/af/sneeuwbolslak_fase2.png` (+ `_8x.png`), op het overzichtsvel. Naam open.

### [v0.0.369] - Sneeuwbolslak fase 2: bolinhoud
- Jordi: "binnenkant bol is nog net niet goed genoeg ... mag nog meer een sneeuwstorm lijken"; varianten A (sneeuwjacht) en B (plusvlokken zoals fase 1), Jordi: "hybride van a en b, vlokken met sneeuwstorm". De hybride (r8C) is de nieuwe `sneeuwbolslak_fase2/af/sneeuwbolslak_fase2.png` (+ `_8x.png`), ook op het overzichtsvel.

### [v0.0.370] - Sneeuwbolslak fase 2: mond en sneeuwstorm
- Jordi: "de mond is ook niet goed gelukt, is nu gewoon 3 pixels diagonaal op een willekeurige plek" en "de sneeuwvlokken zijn prima maar het is nog te weinig sneeuwstorm in de bal". Mond nu één glimlachlijn van de snuitpunt tot onder het wangvlak (variant A, donkerblauw; Jordi: "a is wel prima"); storm sterker (drie spiraalarmen, meer vlokken), plusvlokken ongewijzigd. Nieuwe `sneeuwbolslak_fase2/af/sneeuwbolslak_fase2.png` (+ `_8x.png`), overzichtsvel bijgewerkt.

### [v0.0.371] - Sneeuwbolslak fase 2: strenge eindkeuring
- Verse eindkeuring op de af-versie (na de bol- en mondrondes): PASS met één pixel (22,39) in de aansluiting kop/bol/nek, toegepast. Les in GEMINI.md: elke wijziging na een PASS opnieuw keuren.

### [v0.0.372] - Sneeuwbolslak fase 3: Gemini-prompt
- Startprompt voor de komeet (Ice/Cosmic) in `docs/concept/sprites/sneeuwbolslak_fase3/gemini/PROMPT.md`, met de afgewerkte fase 2 als bijlage (`bijlage_fase2_8x.png`). Jordi's woorden letterlijk erboven; eigen keuzes van Claude (zwevend, heldere kern met plusvlokken, mond, maat) apart.

### [v0.0.373] - Gengas: convergente Gastly-lijn (idee → frontsprite af)
- Jordi's idee (convergente Gastly-lijn op stervorming) met voorstel Claude in `IDEEEN.md` (Convergente soorten): Gastarly (Bok-globule) → Jaunter/Flaunter (protoster met jets) → Dwengar (bruine dwerg). Open.
- Vraag Cosmic/Poison voor de hele lijn: natuurkundig onderbouwd en typecombinatie doorgerekend (Psychic 4×) in `IDEEEN.md`.
- Naamalternatieven voor de lijn (Dustly, Harunter/Hauntar, Gengas/Dimgar) in `IDEEEN.md`.
- Jordi ziet Dustly en Gengas zitten; nieuwe Haunter-opties (Hunter, Huntar, Hurtler) in `IDEEEN.md`.
- Hunter afgewezen (gewoon een woord); opties Huntar, Herbunter, Hayunter, Haunflare in `IDEEEN.md`.
- Jordi kiest Hauntflare voor de Haunter-fase; lijn nu Dustly → Hauntflare → Gengas.
- Namen Dustly → Hauntflare → Gengas definitief (Jordi); lijn opgenomen in `POKEMON.md` (Convergente soorten).
- Cosmic/Poison voor de lijn bevestigd (Jordi). Start Gengas: `docs/concept/sprites/gengas/SPEC.md`.
- Gengas: ontwerp afgesproken, Gemini-prompt r1 (`sprites/gengas/gemini/PROMPT_r1.md`) met Gengar Gen 3 als bijlage.
- Gengas: Gemini r1 besproken, prompt r2 met drie kleurregels ter keuze.
- Gengas: r2 te rotsachtig (Jordi); prompt r3 zonder vorige versie als bijlage, gas-uiterlijk (wervelende banden, storm, rokerige oorpunten, alleen de manen van steen). Les in `GEMINI.md`.
- Gengas: Gemini r3 beter (Jordi); prompt r4 met echte driekwartpose en echte bruine-dwergkleuren (dof donkerrood/magenta).
- Gengas: prompt r5 (zwevend als hemellichaam, ledematen op onnatuurlijke posities alsof ze om hem heen draaien).
- Gengas: model uit Gemini r5 overgenomen (natief raster 99×99), lijf weer een echte bol, drie indelingen van de manen (`sprites/gengas/model/`).
- Gengas: Jordi kiest indeling 3 (schuine baan); model op spritemaat en opdracht ronde 1 in SPEC.
- Gengas: drie opties voor de plek van ogen en grijns (pixels uit de Gen 3-Gengar), `model/gezicht_opties.png`.
- Gengas: frontsprite ronde 1 (maker-agent, handgetekend raster; bol rond binnen 0,4 px, gezicht diff 0 op Gengar). `sprites/gengas/sprite_r1/`.
- Gengas: ronde 2 (manen als Gengar-handen/-voeten, diepte, neutraler grijs; lijf en gezicht diff 0). `sprite_r2/`.
- Gengas: ronde 3, alleen de stormwervel rond (diff 0 erbuiten). `sprite_r3/`.
- Gengas: rondes 1–3 afgekeurd (Jordi: manen willekeurige vormen, linkeroor, vlak onder rechteroor, krul, schaduwen, gezicht geplakt). Nieuwe basis: model 74→64 door rijen/kolommen te schrappen (`model/schrap.py`). Les in `GEMINI.md`.
- Gengas v2: model opgeschoond (gemeten 15 kleuren, ruis eruit, 47 gelogde pixelcorrecties), gezicht hybride (modelgrootte op r3-positie). `sprite_v2/`.
- Gengas v3: keuringspunten v2 gerepareerd (naden gezicht, lichte wig in het masker, krul 1-op-1 uit het natieve model, gat bij de rookarm, kraters). `sprite_v3/`.
- Gengas v4: lichtvlekkern terug (selout r samengevoegd met m, gemeten goedkoopste ruil). `sprite_v4/`.
- Gengas v5: gezicht ligt op het oppervlak (geen schaduwkom: dunne lijn, witte tanden, lijftint eromheen), linkeroog naar Gengars oogvorm. `sprite_v5/`.
- Gengas v6: ogen en grijns Gengars Gen 3-pixels 1-op-1, geïntegreerd (band in de gezichtszone lichter, geen kom). `sprite_v6/`.
- Gengas v7: Gengar-gezicht als één blok op de r3-plek (afstand oog–grijns exact Gengar), bandrand rond, losse pixels weg. `sprite_v7/`.
- Gengas v8a/v8b: bandenpatroon loopt weer door het gezicht (a: band door de ogen zoals het model; b: band als strook boven de ogen), krul afgerond, tandlijn exact Gengar. Claude kiest v8b. `sprite_v8/`.
- Gengas v9: naad rechts van het gezicht schuin zoals het model, twee egale stukken links weer bandovergangen; eindkandidaat. Lessen (gezicht 1-op-1, geen vlak rond het gezicht) in `GEMINI.md`. `sprite_v9/`.
- Gengas v10a/b: spiraal vervangen door een ovale stormvlek (a lichter, b donkerder dan de band); Claude kiest a, verfijnen. `sprite_v10/`.
- Gengas v11: geen stormvlek (bandenpatroon loopt door), gezicht 125% (Gengar per kleurlaag vloeiend geschaald, 17 pixels nagelopen tegen Gengar). `sprite_v11/`.
- Gengas v13: eindkeuring (schaduw, belijning, kleur, Gen 3, Dragonfly Cave) uitgevoerd: 44 pixels, palet ongewijzigd. Eindkandidaat. `sprite_v13/`.
- **Gengas: frontsprite af** (Jordi: "tof"): v13 → `docs/concept/sprites/gengas/af/gengas.png` (+ `_8x`), op het overzichtsvel (Cosmic/Poison). Stand van zaken bijgewerkt.

### [v0.0.374] - Hauntflare: Gemini-prompt
- Start Hauntflare (middenfase Dustly → Hauntflare → Gengas): `docs/concept/sprites/hauntflare/SPEC.md`.
- Gemini-prompt r1 (`sprites/hauntflare/gemini/PROMPT_r1.md`): protoster met stofschijf, bovenste jet = puntige kop, onderste jet = staart, handen = losse Herbig-Haro-knopen; ogen en grijns exact Haunter. Bijlage `referenties/haunter_gen3_8x.png`.

### [v0.0.375] - Hauntflare: Gemini r1 besproken
- Gemini r1 opgeslagen (`sprites/hauntflare/gemini/r1_a.png`) met beoordeling in `SPEC.md`.

### [v0.0.376] - Hauntflare: Gemini-prompt r2
- Prompt r2 (`sprites/hauntflare/gemini/PROMPT_r2.md`): Haunter-gezicht, dikke stofschijf i.p.v. Saturnusring, kijkt naar links, jets tegengesteld, matte gasbol. Les over bijlagen in `GEMINI.md`.

### [v0.0.377] - Hauntflare: Gemini r2 besproken
- Gemini r2 opgeslagen (`sprites/hauntflare/gemini/r2_a.png`) met beoordeling in `SPEC.md`.

### [v0.0.378] - Hauntflare: Gemini-prompt r3
- r2_b opgeslagen; prompt r3 (`sprites/hauntflare/gemini/PROMPT_r3.md`): opbouw van r2_b, gasbol en losse ring zoals r1.

### [v0.0.379] - Hauntflare: Gemini r3 + overzicht
- r3_a/b/c opgeslagen; overzichtsvel van alle ontwerpen: `sprites/hauntflare/gemini/overzicht_r1-r3.png`.

### [v0.0.380] - Hauntflare: laatste Gemini-prompt r4
- Prompt r4 (`sprites/hauntflare/gemini/PROMPT_r4.md`): r3 met handen in jetkleur, Haunters mond, gezicht boven de ring, vaste schaal voor knip- en plakwerk.

### [v0.0.381] - Hauntflare: Gemini r4 + overzicht van alle 9
- r4_a/b/c opgeslagen; overzichtsvel `sprites/hauntflare/gemini/overzicht_r1-r4.png`.

### [v0.0.382] - Hauntflare: twee modellen (knip- en plakwerk)
- Alle Gemini-plaatjes op hun natieve raster (`model/natief.py`; r1–r4 99×99, r3_b 79×79).
- Claude-model: r4_b + staart r4_a. Jordi-model: bol/pose r4_b, gezicht r3_b, handen r4_a, ring r4_c, kuif r3_b in r4_a-vlamkleuren. Naast elkaar: `sprites/hauntflare/model/naast_elkaar.png`.

### [v0.0.383] - Hauntflare: sprite r1
- Maker r1 (`sprites/hauntflare/sprite_r1/`): geschrapt naar 64×64, vlammen warmer, handen met oranje binnenrand, ring 3 tonen; gezicht nog niet goed (r2 loopt).

### [v0.0.384] - Hauntflare: sprite v2
- Nieuwe basis + maker v2 (`sprites/hauntflare/sprite_v2/`): Haunter-gezicht, vlammen/handen/ring gekleurd; v3 loopt.

### [v0.0.385] - Hauntflare: frontsprite-kandidaat (v6, keuring PASS)
- v3–v6 met twee keuringen; v6 PASS (`sprites/hauntflare/sprite_v6/hauntflare_v6.png`). Wacht op Jordi.

### [v0.0.386] - Hauntflare: gezichtsopties
- Linkeroog gespiegeld van het rechteroog (vier hoeken), nieuwe mond lager en meer naar links met V-tanden: `sprites/hauntflare/gezicht_v7/opties_heel.png`.

### [v0.0.387] - Hauntflare: gezichtsopties afgekeurd
- `gezicht_v7` afgekeurd (getekend oog en mond); les in `GEMINI.md`. v6 blijft de laatste sprite.

### [v0.0.388] - Hauntflare: gezicht v7 (keuring PASS)
- Verre oog gespiegeld en verkort voor perspectief, mond naar Haunters mond aangepast aan het lijf (lager, meer naar links, tong): `sprites/hauntflare/sprite_v7/hauntflare_v7.png`.

### [v0.0.389] - Hauntflare: tanden (v8, keuring PASS)
- Twee V-boventanden in de hoofdkleur naar Jordi's referenties: `sprites/hauntflare/sprite_v8/hauntflare_v8.png`.

### [v0.0.390] - Hauntflare: tanden boven en onder (v9, keuring PASS)
- Tanden vast aan de lip naar Haunter G3 en de pixelref, ongelijk en verspringend: `sprites/hauntflare/sprite_v9/hauntflare_v9.png`.

### [v0.0.391] - Hauntflare: tanden bijgesteld (v10)
- Rechter boventand iets kleiner, linker ondertand iets groter (Jordi): `sprites/hauntflare/sprite_v10/`.

### [v0.0.392] - Hauntflare: tanden naar Haunter G3 (v11)
- Rechter boventand en linker ondertand als G3-tand: punt van 1 px op een voet van 3 (`sprites/hauntflare/sprite_v11/`).

### [v0.0.393] - Hauntflare: v12
- Gemarkeerde tandpixel (31,33) weg (Jordi).

### [v0.0.394] - Hauntflare: vlammen en handen als vuur (v13)
- Kuif, staart en handen herkleurd naar Gen 3-vuur (Typhlosion, Ponyta e.a.): `sprites/hauntflare/sprite_v13/`.

### [v0.0.395] - Hauntflare: eindversie v15 (eindkeuring PASS)
- Eindkeuring kleur, schaduw en belijning: handenlijnen gerepareerd; `sprites/hauntflare/sprite_v15/hauntflare_v15.png` wacht op Jordi.

### [v0.0.396] - Hauntflare: opties mondhoek en mondkleur
- `sprites/hauntflare/sprite_v16/opties.png` (3 hoeken × 3 mondkleuren).

### [v0.0.397] - Hauntflare: v16 (keuring PASS)
- Punteriger rechter mondhoek, gloeiende kernkleur in de mond (rood + oranje tong), tand zonder rechte hoek: `sprites/hauntflare/sprite_v16/hauntflare_v16.png`.

### [v0.0.398] - Hauntflare: v17
- Gemarkeerde lippixel (31,32) hoofdroze (Jordi).

### [v0.0.399] - Hauntflare: frontsprite af
- Eindkeuring v17 → v18 PASS; `sprites/hauntflare/af/hauntflare.png`, op het overzichtsvel. POKEMON.md, Stand van zaken en les in GEMINI.md bijgewerkt.
### [v0.0.400] - Steenmozaïek-jaguar: welp-prompts met eigen patroon
- Jordi: de welp geen kleinere mozaïekversie, "een ander leuk patroon met een idee erachter". Twee Gemini-prompts (Jordi: "1 en 2 wil ik allebei proberen"): A ruwe luipaardjaspis (welp = ruw materiaal, wordt bij evolutie geslepen en ingelegd), B ingekerfd Chavín-reliëf (gegraveerd → ingelegd). `steenmozaiek/gemini/README.md`, prompt v3.
- Bijgewerkt (Jordi: "gewoon alleen onze sprite"): beide prompts met één bijlage, `af/steenjaguar.png`; welp, jaspis en Chavín in woorden.
- Welp ronde 1: B (Chavín) het beste van de twee; ronde-2-prompt (zittend, speels, poot likken; patroon groter/overdrevener; hoekiger lijf; oog minder chibi). `fase1B_ronde1.png`.
### [v0.0.401] - Steenjaguar-welp: sprite basis gekeurd (zonder spiraalronde)
- Model: Gemini ronde 3 (Chavín, zittend, poot likkend). r1 hertekend en afgekeurd; vanaf r2 model overgenomen (natief raster → 50×45). Jordi's punten: rug smooth, heup A, oog 1 px links, geen bolle schaduw, volume en gezicht uit het model, verre oog zoals Gen 3.
- r6–r11 met verse keurders per ronde; r11 basis PASS na neuspunt. Spiralen volgen in een aparte ronde. `docs/concept/sprites/steenmozaiek/welp/r11/`.
- Patroonronde (Jordi: "het moet meer een patroon op het lichaam gaan worden ... echt inkleuren en het lichaam moet niet veranderen erdoor"): spiralen als ingekleurde vlakken die de facetten volgen (p1–p4, keurder per ronde; p4 = keuring p3 toegepast). `welp/p4/welp_p4.png`, naar Jordi.
- Jordi's vier punten op p4 (tong los van de poot, lila rugband, voorhoofdspatroon, staartring), alleen met kleur, schaduw en lijnen: p5–p8, keurder per ronde; p8 = keuring p7 toegepast. `welp/p8/welp_p8.png`, naar Jordi.
### [v0.0.402] - Steenjaguar-welp: Chavín-inkleuring (gehouwen steen)
- Jordi (foto Chavín-jaguarbeeld): "Hij moet er eigenlijk uitzien alsof die uit steen gecarved is", "het steengevoel vind ik het belangrijkste", kleur mag ("vind het nu teveel een huisdier"), koplijnen om de ogen + 2 naar de kruin, "let op schaduwen". Silhouet en vorm gelijk aan p8.
- c1–c5 met keurder per ronde: lichte steen (greige én grijs), kerven met lichte lip, grote voluten op schouder en dij, pootbanden; de oogbogen bevroren na Jordi's "prima". `welp/c5/welp_c5.png` + `_grijs`, naar Jordi.
- Halve cirkel naast het oog (c10 variant 1), eindkeuring Dragonfly Cave + Gen 3: PASS na 5 randpixels + mondhoek. **Af:** `docs/concept/sprites/steenmozaiek/af/welp.png` (+ `_8x`, `welp_grijs.png`, `welp_normal.pal`, eindkeuring). Op het overzichtsvel.
### [v0.0.403] - IJskomeet (fase 3 sneeuwbolslak-lijn): nieuwe Gemini-prompt
- Jordi keurde de eerste twee plaatjes af ("lijken net kirby en mario vijandjes"): moet een bol met ijsuiteinden zijn, kern geëxplodeerd, grotesker, ijsstulpsels overal (Interloper), geen lachgezichtje, wel ogen.
- Nieuwe startprompt zonder bijlage: `docs/concept/sprites/ijskomeet/gemini/PROMPT.md`; afgekeurde plaatjes als `r1a/r1b_afgekeurd.png`. Citaat in IDEEEN.md.

### [v0.0.404] - IJskomeet: Gemini-prompt v2
- Ronde 2 afgekeurd (Jordi: ogen en mond te "kiddy"; "deze pokemon is de kern die uit de barst gekomen is en daardoor evolved is"). Prompt v2: de Pokémon is de ontsnapte kern, heel lijf zonder barsten, alleen smalle koude ogen, geen mond. `ijskomeet/gemini/PROMPT.md`, `r2_afgekeurd.png`.

### [v0.0.405] - IJskomeet: Gemini-prompt v3 (meer cosmic)
- Jordi: "nog niet cosmic genoeg"; alle vier voorstellen goed, ogen naar Minior, Lunatone en Solrock. v3: indigo/violet in de schaduwen, nevel in doorzichtige plekken, gasstaart achter de ijsstaart, ogen verzonken in donkere kassen die koud oplichten, geen mond. Ogenstudie `ijskomeet/gemini/ogen_studie.png`.

### [v0.0.406] - IJskomeet: Gemini-prompt v4
- Ronde 3 afgekeurd (te veel monster: boze ogen, boze mond; vorm meer Interloper). v4 met Jordi's Interloper-beeld als vormbijlage: ronde ijskoepel voorop, ijspunten allemaal naar achteren, gezicht neutraal met twee ijzige bologen, geen mond. `ijskomeet/gemini/PROMPT.md`, `r3_afgekeurd.png`, `interloper_referentie.png`.

### [v0.0.407] - IJskomeet: Gemini-prompt v5
- Ronde 4 "al iets beter"; buitenste laag te neutraal, "daar mag wat meer ijsschots vorm in". v5: r4 als bijlage, alleen de buitenlaag als grote hoekige ijsschotsen; v5b als terugval (v4 + die regel). `r4_gemini.png`.

### [v0.0.408] - IJskomeet: Gemini-prompt v6
- Ronde 5 "halve bak" (alleen naden op de gladde koepel). v6: nieuw gesprek met Interloper + r4; de ijsschotsen moeten het silhouet hoekig maken (dikke platen met zijkant, schuiven over elkaar). `r5_gemini.png`.

### [v0.0.409] - IJskomeet: Gemini-prompt v7
- Jordi: gasstaart "meer omringend aan het uiteinde", ogen "wat hoger en nog wat meer laten gloeien, sinister". v7 = v6 + brede komeetstaart om de achterkant (Interloper) + ogen hoog, fel gloeiend met halo, geen pupil.

### [v0.0.410] - IJskomeet: Gemini-prompt v8
- Ronde 6 "wat een mislukking": r4 was overgetrokken met een gasring eraan. v8: alleen de Interloper als bijlage, korter, kleuren en ogen in woorden. Les in GEMINI.md. `r6_afgekeurd.png`.

### [v0.0.411] - IJskomeet: ronde 7 beste tot nu toe, prompt v9
- Jordi: r7 "de beste tot nu toe", "bijna tevreden"; de ijsschotsen moeten "nog net iets meer op een dier lijken, alsof dat het lichaam is". v9: r7 als bijlage; Jordi: "zonder aan de vorm te zitten", dus silhouet exact gelijk, alleen naden en schaduw binnen de omtrek als kop + lijf. `r7_gemini.png`.

### [v0.0.412] - IJskomeet: ronde 8 afgekeurd
- v9 gaf alleen roodbruine naden ("gemini snapt het niet"). Voorstel: r7 als model bevriezen en de schotsen als lijf in de sprite oplossen. `r8_afgekeurd.png`, les in GEMINI.md.

### [v0.0.413] - IJskomeet: ronde 7 gekozen als model
- Jordi: "ja doe maar ronde 7 als model". `ijskomeet/referenties/gemini_gekozen_r7.png`. Diervorm van de schotsen nog open (voorstel Claude: slak, alternatief pissebed).

### [v0.0.414] - IJskomeet: frontsprite af
- Gemini-model r7 (Interloper-vorm, ijsschotsen, kern geëxplodeerd; Jordi: "het hele idee van deze vorm is dus dat een kern is geëxplodeerd en deze het hele dier in ijsschotsen heeft veranderd, de kern is ondertussen de drijvende kracht erachter"; tragisch "zoals bij parasect"). Schotsen als slakkenlijf (Jordi: "ja doe maar de slak").
- 23 spriterondes. r1–r14: makers en Claude tekenden/schoven naden; mislukte omdat elke onderlaag de mediaan per 3×3 nam en de dunne modellijnen wegvielen (Jordi: "KIJK NAAR DE LIJNEN"). r15: model 3× verkleind waarbij in het ijs de donkerste pixel wint → schotsstructuur van het model klopte meteen. Daarna: lichtere binnennaden (eigen navy), gasstaart lavendel → cyaan → wit met zachte rand, lichtere linkerbuitenlijn, kopbovenkant als drietand, pieken glad uit het model (gemiddelde per 3×3), ogen met teal ring, kern = zachte gloed van r21.
- `docs/concept/sprites/ijskomeet/af/ijskomeet.png` (+ `_8x`); op het overzichtsvel als "IJskomeet" (Ice/Cosmic), naast fase 1 en 2: de hele sneeuwbolslak-lijn is af. Naam nog open. (Startprompt fase 3 kwam uit `sneeuwbolslak_fase3/gemini/PROMPT.md`; vervolgprompts in `ijskomeet/gemini/PROMPT.md`.) Lessen in `docs/lessen/GEMINI.md` en bovenaan `SPRITE_KERN.md` (makers tekenen niet bij een Gemini-model).
### [v0.0.415] - Dustly: start ontwerp
- Jordi: "Tijd om Dustly te gaan maken". `docs/concept/sprites/dustly/SPEC.md` (Bok-globule, ontwerpvoorstellen Claude, open) en Gastly-referentie `dustly/referenties/gastly_gen3_8x.png`. Prompt volgt na Jordi's keuzes (GEMINI.md: eerst overleggen).
### [v0.0.416] - Dustly: Gemini-prompt r1
- Jordi: "ja een wolk, rondachtig zoals gen 1, schrijf de prompt maar". Prompt `docs/concept/sprites/dustly/gemini/PROMPT_r1.md` (bijlage Gastly Gen 3): donkere stofwolk met Gastly's gezicht, roze-rood waterstofgas eromheen, driekwart links.
### [v0.0.417] - Dustly: Gemini r1 en prompt r2
- Jordi over r1 (`dustly/gemini/r1_a.png`): "dit is nog teveel gastly"; "alleen de ogen en de mond hoeven te blijven". Prompt r2 (`gemini/PROMPT_r2.md`): geen bal, één bobbelige stofwolk, geen gasaura, belichte rand linksboven.
### [v0.0.418] - Dustly: Gemini r2 en prompt r3
- Jordi over r2 (`dustly/gemini/r2_a.png`): "het mag nog wel meer afwijken, dit is nog steeds net gastly". Prompt r3: klein gezicht, roestbruin stof, belichte halvemaankant linksboven, bloemkoolbulten en stofstrepen.
### [v0.0.419] - Dustly: Gemini r3 en prompt r4
- Jordi over r3 (`dustly/gemini/r3_a.png`, naast de lijn `lijn_r3.png`): "kijk beter", roestbruin niet mooi en te massief; "een wolk of gaswolk is het leukste". Prompt r4: losse gaswolk met slierten, donker grijsbruin, smalle roze-oranje lichtrand linksboven.
### [v0.0.420] - Dustly: Gemini r4 en prompt r5
- r4 (`dustly/gemini/r4_a.png`) viel terug op Gastly's bal (Jordi: "zucht"). Prompt r5 zonder bijlage en zonder het woord Gastly (gezicht in woorden). Les in `GEMINI.md`.
### [v0.0.421] - Dustly: Gemini r5 en prompt r6
- r5 zonder bijlage was weer Gastly (Jordi: "het is weer precies gastly"). Prompt r6: r3 als bijlage, alleen kleur (grijsbruin rook, smalle roze rand) en minder massief. Les in `GEMINI.md` bijgewerkt.
### [v0.0.422] - Dustly: model gekozen (Gemini r6)
- Jordi: "hiermee beginnen en dan de kleuren leuker maken bij het maken van de sprite? dus minder zwart". Model: `docs/concept/sprites/dustly/gemini/r6_a.png`.
### [v0.0.423] - Dustly: frontsprite-kandidaat (r4)
- Model Gemini r6, kleur A (Jordi: "kleurrijker", "ga voor A"): stoffig mauve-roze, pruimschaduw, roze-oranje lichtrand. Silhouet = kale modelreductie (diff 0), schaal 2/3, 46×42 / 1313 px.
- r2: mond te veel getekend (Jordi) → r3: mond = kale reductie, alleen de hoektanden in Gastly's Gen 3-vorm op de modelplek (met script gecontroleerd). Keuring r2: 5 px (terug naar modeltonen) → r4. Kandidaat `docs/concept/sprites/dustly/sprite_r4/dustly_r4.png` (+ `_8x`), naar Jordi.
### [v0.0.424] - Dustly: r5, drie varianten tegen "te blurry"
- Jordi over r4: "nog niet goed, te blurry". `docs/concept/sprites/dustly/sprite_r5/`: V1 vlakken samengevoegd, V2 + meer contrast, V3 + doorlopende bult- en buitenlijnen. Zonder tekenen: silhouet en gezicht diff 0 (script).
### [v0.0.425] - Dustly: r6 naar Gastly's belijning, schaduw en kleur
- Jordi: "kijk ook naar belijning, schaduw en kleur van de echte gastly". Studie `dustly/sprite_r6/studie.md`; r6 (op V3): lijn alleen om de dichte kern, gas zonder buitenlijn, Gastly's toonstappen en hue shift op palet A. r6b: zelfde pixels, verzadiging omhoog ("kleurrijker"). Silhouet en gezicht diff 0.
### [v0.0.426] - Dustly: r7/r8 kandidaat
- Jordi: "r6b, maar de lichtrand iets feller" → r7 (alleen palet lichtrand). Eindkeuring r7: 6 px (restjes oude gaslijn, mondlijn zwart/donker om en om) → r8, keurder: daarna PASS. Kandidaat `docs/concept/sprites/dustly/sprite_r8/dustly_r8.png` (+ `_8x`), naar Jordi.
### [v0.0.427] - Dustly: frontsprite af
- Jordi: "akkoord". `docs/concept/sprites/dustly/af/dustly.png` (+ `_8x`, eindkeuring) = r8. Op het overzichtsvel (`showcase/frontsprites_af.png`). Lijn Dustly → Hauntflare → Gengas heeft nu alle drie de frontsprites. POKEMON.md, Stand van zaken en GEMINI.md (les "te blurry") bijgewerkt.
### [v0.0.428] - Blobfish-lijn: start
- Jordi: typing Water → Water; eerst ideeën bespreken. Vastgelegd in `docs/concept/IDEEEN.md` (Blobfish-lijn); voorstellen voor uiterlijk en evolutie liggen bij Jordi.
### [v0.0.429] - Blobfish-lijn: concept en Gemini-prompts
- Jordi: fase 1 een blobfish van boetseerklei (zoals onder water, derpy blij, goede lippen, ligt op de bodem); fase 2 een echte, nog chagrijniger, extra gesmolten blobfish met kwijl, van gelei-speelgoed. Citaten in `IDEEEN.md`.
- Gemini-prompts: `docs/concept/sprites/blobfish/gemini/PROMPT.md` en `blobfish_fase2/gemini/PROMPT.md` (keuzes Claude apart gemarkeerd).
### [v0.0.430] - Blobfish fase 1: van klei naar houten decoy
- Gemini v1/v2 (klei) bekeken; Jordi twijfelde of Play-Doh in een sprite leest. Uit materiaalalternatieven koos hij de houten decoy (fishbait). Prompt v3: `docs/concept/sprites/blobfish/gemini/PROMPT_v3.md`.
### [v0.0.431] - Blobfish fase 1: winegum
- Jordi: decoy niet mooi, vorm wel goed; lijn meer richting pudding, fase 1 iets steviger: winegum. Prompt v4 (vorm van v3 als bijlage): `docs/concept/sprites/blobfish/gemini/PROMPT_v4.md`.
- Ook een ijsprompt (`PROMPT_v4_ijs.md`). Jordi: fase 2 wordt pudding → `docs/concept/sprites/blobfish_fase2/gemini/PROMPT_v2_pudding.md`.
### [v0.0.432] - Blobfish fase 1: frontsprite af (winegum)
- Naar Jordi's Gemini-model (winegum, vorm van de decoy-versie). Krassault-methode: natief raster 4 px, exacte 4×4-reductie (50×29 px, 848 px, tussen Feebas en Magikarp), silhouet bevroren vanaf r1. r2–r4: alleen herstel van wat de reductie wegnam (lipband via lipmasker uit het model, ogen, vinstralen, opkrul van de mond), keurder: trouw PASS, lijfcontrast te laag (uit het model).
- Jordi koos uit A/B en 7 oogvarianten: **oog v4 (zwart kraaloog met glanspixel) op B (lichtronde)**: "lijkt het door meer contrast meer op een winegum". Eindkeuring Dragonfly Cave: PASS na 17 px (mauve tint op de rugvin naar lijftint, 2 px dambord op de kop).
- **Af:** `docs/concept/sprites/blobfish/af/blobfish.png` (+ `_8x`). Op het overzichtsvel. Naam open.

### [v0.0.433] - Spooktreinlijn: fase 1 en 2 besloten
- Jordi: fase 1 = kleine schroothoop met treinspullen, één roestig stuk heeft ogen (Steel); fase 2 = krakkemikkige roestige wagon (geen mijnkar, dat is Carkol al) met een groene geest erin, één hand op de rand, één juichend, mond wijd open, kar zichtbaar aangedreven door de geest (Steel/Ghost). Vervangt "voorkant van de trein met 1 wagon". `docs/concept/sprites/spooktrein_fase1_2/SPEC.md`.

### [v0.0.434] - Spooktreinlijn: fase 1/2 uitgewerkt, prompt fase 2
- Jordi: fase 1 heeft nog geen geest ("gewoon een hoop met metaal dat sentient is ... wel een zwakke pokemon"); de schoorsteen staat half rechtop in de hoop, met 2 ogen erin. Fase 2: alle drie de aandrijvingen (groene barsten, spookwielen, geestwolk eronder); geest blijft dezelfde kleur als in fase 3.
- Gemini-prompt fase 2 v1: `docs/concept/sprites/spooktrein_fase1_2/gemini/PROMPT_fase2_v1.md`.

### [v0.0.435] - Spooktrein fase 2: ronde 1 afgekeurd, prompt v2
- Jordi over r1: "is te cartoony en niet genoeg gepowered door de geest". `gemini/r1/fase2_v1_afgekeurd.png`. v2: Gen 3-Ghost-stijl (Shuppet/Duskull/Gastly), geest ondeugend met karakter i.p.v. blij kind (Jordi: "veel ondeugender, veel meer een pokemon sprite", "meer karakter"), stalen i.p.v. houten wagon, groene energie dominant (brede barsten, wielen van damp, grote wolk), onderlijf van de geest stroomt de wagon in. `PROMPT_fase2_v2.md`.

### [v0.0.436] - Spooktrein fase 2: ronde 2
- Jordi: "nog teveel een cartoony blob, al is het gezicht wat beter". `gemini/r2/fase2_v2.png`. Jordi: "en de onderkant is lelijk van de geest" / "dat mag meer de kar bedekken" / "de pose is wel goed". (Slierten kwamen van Claudes eigen toevoeging in v2: onderlijf stroomt de wagon in; eruit.) Vorm van de geest eerst overleggen.
- Jordi kiest voor de geest een stoompluim met krullen ("c is prima"). Prompt v3: `gemini/PROMPT_fase2_v3.md`.
- Jordi: geest mag "een beeetje" op de mini-geest van fase 3 lijken; mond "overdreven wijd open". Prompt v4 met uitsnede als losse inspiratie: `gemini/PROMPT_fase2_v4.md`, `gemini/bijlage_minigeest_fase3.png`.

### [v0.0.437] - Spooktrein fase 2: ronde 3, prompt v5 (gezicht)
- Jordi over r3: "de vorm van de geest is nu goed, maar het gezicht vind ik echt slecht. Is teveel gengar, de mond moet echt overdreven groot zijn en doe maar kleine pretoogjes" / "en ik wil meer ghost power zien" / "dat de kar echt extreem hard gaat" / "en meer eenw agon dan een mine cart" / "staal, geen hout". `gemini/r3/fase2_v4.png`; v5 = r3 als bijlage, gezicht, meer geestkracht, extreme snelheid, spoorwagon i.p.v. mijnkar: `gemini/PROMPT_fase2_v5.md`.

### [v0.0.438] - Spooktrein fase 2: ronde 4 afgekeurd, prompt v6
- Jordi over r4: "hij volgt de instructies gewoon niet op" / "hier kunnen we nooit een sprite van maken en de geest heeft een rotkop" (`gemini/r4/fase2_v5.png`: stoompluim kwijt, weer Gengar-gezicht, wagon lang en van opzij). v6: nieuw gesprek zonder bijlage, alle besluiten in één startprompt: `gemini/PROMPT_fase2_v6.md`.

### [v0.0.439] - Spooktrein fase 2: ronde 5
- Jordi: "gemini gaat geen goed gezicht kunnen ontwerpen". `gemini/r5/fase2_v6.png`. Jordi: "ik vind de rest van het design wel tof". Gezicht via een andere bron (overleg).
- Ronde 6 (`gemini/r6/fase2_v6b.png`, zelfde prompt v6). Jordi: "pak deze en de vorige erbij, van welke kan je beter een sprite maken? dan maken we zelf het gezicht wel". Advies Claude: r5 (compacter, geest met donkere omlijning zoals Gen 3, minder zachte verlopen).
- Gezicht (Jordi): "voor de mond zat ik aan een overdreven grote O mond te denken" / "zo groot dat alleen geesten dat kunnen hebben, niet in verhouding groot"; eerder: "kleine pretoogjes".

### [v0.0.440] - Spooktrein fase 2: model gekozen, sprite gestart
- Jordi: "ronde 5 dan, met dingen uit ronde 6 als je dat nodig hebt"; mond: overdreven grote O, "zo groot dat alleen geesten dat kunnen hebben, niet in verhouding groot"; "die onderdelen die losgeschoten zijn en erachter vliegen mag je wegggummen". Map `docs/concept/sprites/spooktrein_fase2/` (SPEC, model). Ogen: "de ogen mogen zijn zoals de geest links in het rood" (`referenties/ogen_geest_rood.png`), "het gaat alleen om de vorm", groot mag. Mond: "de mond mag bijna swalot achtig worden" / "of gulpin" (referenties in de map).

### [v0.0.441] - Spooktrein fase 2: sprite met gezicht (r3)
- Maker: r1 kale verkleining van Gemini r5 (natief raster 199×199, losse onderdelen gegumd, staart B: alleen horizontaal ingedrukt), r2 wagon rustiger, wielen/as/krul/staartrand uit het model. Gezicht door Claude in varianten met Jordi: tong weg, 3/4 (verre oog links kleiner), D-vormige lachmond (15 px, 1 px links/omlaag), ogen zwart + donkergroen, wagonrandpixels langs de mond groen. `docs/concept/sprites/spooktrein_fase2/sprite_r3/`.
- Jordi: "damn dat is denk ik een record qua snelheid?". Volgende: groene spookwielen gedefinieerder (maker r4), dan kleur, lijnen, schaduw, keurder en Dragonfly Cave-eindkeuring. Les in `docs/lessen/GEMINI.md`.

### [v0.0.442] - Spooktrein fase 2: frontsprite af
- Rondes 4–8: spookwiel gedefinieerder (Jordi: "De groene wielen moeten nog wat meer gedefinieerd"), keuringen r4/r5/r6c FAIL → reparaties (gesloten buitenlijn met selout/zwart, spikkels weg, banden als ijzeren stroken, roest + plankbruin samengevoegd voor ≥30 tintstap, wolk met donkere onderrand, schaduwsikkel geest), r7b PASS, r8 drie opschoonpunten, eindkeuring Dragonfly Cave PASS. Verse maker vanaf r6.
- `docs/concept/sprites/spooktrein_fase2/af/spooktrein_fase2.png` (+ `_8x`, `_vel`); op het overzichtsvel als "Spooktrein fase 2" (steel/ghost). Naam nog open.
- Ter info (eindkeuring, niet aangepast): roestvlekken op het front zijn opgegaan in het middenbruin; rechte donkere strepen in de wolk (y52–53, y56) en lichte veegstrepen onderin volgen het model; kop licht met smalle schaduwsikkel (trouw aan het model).
- Jordi (17 nov): "het wiel is minder mooi geworden, die was eerst dikker" / "ja ronde 4 terug, die was gewoon prima": spookwiel van r4 terug in `af/` (79 px, alleen in de wielzone x20–31 y45–56; script-diff 0 daarbuiten). Varianten in `sprite_r9/`.
### [v0.0.443] - Spooktrein fase 3: sparren tot frontsprite af (r29)
- Jordi start de spooktreinlijn (3 fases). Zijn woorden en de open voorstellen van Claude (opbouw, typing, sprite-aanpak) in `docs/concept/IDEEEN.md`.
- Besluiten Jordi over de spooktreinlijn vastgelegd (fases, Steel → Steel/Ghost, semi-frontaal, Gemini, fase 3 eerst).
- Spooktrein fase 3: Gemini-startprompt met drie wagonvarianten (a/b/c) in `docs/concept/sprites/spooktrein_fase3/gemini/PROMPT.md`.
- Spooktrein: kleur vastgelegd (fase 1 roestbruin, fase 3 functioneel met hooguit tinten van roest); prompt fase 3 bijgewerkt.
- Spooktrein: geest in een groenige contrastkleur (Jordi); prompt fase 3 bijgewerkt.
- Spooktrein fase 3 Gemini ronde 1 (varianten a/b/c) opgeslagen in `spooktrein_fase3/gemini/r1/`; Jordi kiest het idee van b (wagons lossen op in rook), maar "het is nog geen pokemon".
- Spooktrein fase 3: Gemini-startprompt v2 (Pokémon-vorm, gedrongen, geen horrorgrijns, warm ijzer + groene geest, rook i.p.v. wagons; vier geest-varianten a–d) in `spooktrein_fase3/gemini/PROMPT_v2.md`.
- Spooktrein fase 3 ronde 2 (prompt v2) afgekeurd (Jordi: "flinke downgrade"); prompt v3 = v1-b met gerichte wijzigingen (gezicht, detailniveau, kleur) in `PROMPT_v3.md`. Les in GEMINI.md.
- Spooktrein fase 3 ronde 3 (prompt v3) opgeslagen; Jordi: nog te veel een normale locomotief, gezicht cheeky i.p.v. boos, geestrook perfect. Referenties (Clover, fan-design) in `spooktrein_fase3/referenties/`.
- Spooktrein fase 3: richting vastgelegd (onderdelen = lichaam, cheeky gezicht, 2 ogen, spookwielen, lang en laag, roestbruin/donkergrijs/groen); prompt v4.
- Spooktrein fase 3 ronde 4 (prompt v4) afgekeurd (Jordi: "dit ziet er echt stom uit"): mensengezicht op een gewone loc, koeienvanger geen kaak.
- Spooktrein fase 3: dier als skelet afgewezen (Jordi); prompt v5 = eerst ontwerp in Sugimori-artworkstijl, daarna sprite; roest als textuur; mensengezicht expliciet uitgesloten.
- Spooktrein fase 3: Jordi "nog minder een trein"; prompt v6 met variant A (geest als lijf, trein als stukken die hij draagt) en B (trein teruggebracht tot schoorsteen, koeienvanger, wielen).
- Spooktrein fase 3: prompt v6 variant C (meer zoals Cuphead: voorkant = gezicht, koeienvanger = grijns, levende vervormende loc).
- Spooktrein fase 3: prompt v6 variant D (geest woont in de loc als heremietkreeft en kijkt eruit; naar Jordi's referentie Locoalmotiv).
- Spooktrein fase 3 ronde 5 (v6 variant D) afgekeurd (Jordi: "een trein met een geest erin, dat is niet een pokemon"). Les in GEMINI.md.
- Spooktrein fase 3: prompt v7 (geest is het wezen: ijzeren schulp, wielen en rookstaart van geestenergie; "locomotive" niet als onderwerp).
- Spooktrein fase 3: kern van Jordi (schroot dat zonder de geest uit elkaar valt, razendsnel, geest heeft lol, zoals Rotom) + precieze vormbeschrijving in prompt v8.
- Spooktrein fase 3: prompt v8 variant B (steigeren als een paard, luikje aan de onderkant met geest eruit).
- Spooktrein fase 3 ronde 6 (v8): "al beter"; prompt v9 (Spiritomb-achtige zigzag-grijns, geen neus, geestarmen en extra gezicht als leger spirits, meer wielen, furieuzer).
- Spooktrein fase 3 ronde 7 (v9); prompt v10: terug naar Emerald-sprite, minder detail, één geest uit de schoorsteen met één arm (fluittouw-pose) en een mini-locomotiefkop.
- Spooktrein fase 3 ronde 8 (v10): bijna goed (Jordi: geest prima, achterkant meer geestwolken, "wat te klein").
- Spooktrein fase 3: prompt v11 (ronde 8 als bijlage; achterkant wordt geestwolken, lijf langer).
- Spooktrein fase 3: model gekozen (ronde 9, prompt v11; Jordi: "zou dit vertalen naar een sprite? ... ik vind zijn mond geniaal"). SPEC, natief raster (86×83) en ruwe 64-onderlaag via schrappen in `spooktrein_fase3/model/`.
- Spooktrein fase 3 sprite r1 (maker): BOX-onderlaag per kleurgroep (schrappen bij 26% vervormde), netjes gemaakt; Claude stuurt r2 met reparaties (ogen, mond, koeienvanger, wolken, kleine geest).
- Spooktrein fase 3 sprite r2 (LANCZOS-onderlaag): wolken beter, gezicht en koeienvanger niet; r3 = hybride (gezicht/koeienvanger/kleine geest per onderdeel geschrapt zonder lijnen te raken).
- Spooktrein fase 3 sprite r3 (hybride): gezicht nu het best (bevroren); r4 = ontruisronde (koeienvanger, roest, kleine geest).
- Spooktrein fase 3 sprite r4 (ontruisd, gezicht bevroren): automatisch overnemen zit aan zijn grens (koeienvanger en kleine geest niet leesbaar); vraag aan Jordi.
- Spooktrein fase 3: kleine geest onleesbaar op 64 px (ook in het natieve model); Gemini-prompt om alleen de geest groter te maken (`PROMPT_geest.md`).
- Spooktrein: Gemini-geest groter afgekeurd (Jordi: "gemini kan dit niet"); vel met Gen 3-geestmonden als bron (`geest_mond/gen3_geesten.png`).
- Spooktrein fase 3: r5-proef (kleine geest 1-op-1 uit het natieve model); Jordi: geest iets groter schalen, trein mag simpeler.
- Spooktrein fase 3 sprite r6 (verse maker): kleine geest 1,1× uit het natieve model, koeienvanger met 4 spijlen, trein vereenvoudigd; gezicht kleine geest nog onleesbaar → r7 met A/B (mond binnen licht zoals model / donker zoals Weepinbell).
- Spooktrein fase 3 sprite r7: kleine geest met één schaalfactor (×1,06), ogen en D-mond op modelplek; A (mond licht zoals model) / B (donker zoals Weepinbell) aan Jordi.
- Spooktrein fase 3 r7 afgekeurd door Jordi (mond klopt niet; r4 was beter); r8: mond letterlijk uit het model (open grijns). Les in GEMINI.md.
- Spooktrein fase 3 sprite r8: ogen en mond van de kleine geest letterlijk uit het model (overlay 0 afwijkingen); verse keurder (trouw + Gen 3/DFC) gestart.
- Spooktrein fase 3 r8 gekeurd: FAIL (geest ±1,4× te groot t.o.v. schoorsteen, geen hals; Jordi: verhouding met de schoorsteen klopt niet). r9: geest én schoorsteenrand 1-op-1 uit het natieve model met de eigen hals.
- Spooktrein fase 3 sprite r9: geest + schoorsteenrand 1-op-1 uit het natieve model (kop:rand en hals:rand = model), MOET 3/4 toegepast; verse keuring.
- Spooktrein fase 3 r9 gekeurd: FAIL op de trein (schoorsteenpijp te kort, kop links te recht, koeienvanger blokken i.p.v. bladen); groen goedgekeurd door Jordi. r10 (verse maker): alleen de trein.
- Spooktrein fase 3 sprite r10: koeienvanger opnieuw opgebouwd, kop links rond, pijp opgeschoond (groen diff 0); koeienvanger nog te rechtop/blokkig → r11 schuin en puntig uit het model.
- Spooktrein fase 3 sprite r11: koeienvanger per pixel uit het model (silhouet, puntige onderrand), nog druk; keurder met pixel-MOET voor de koeienvanger.
- Spooktrein fase 3 sprite r12 = koeienvanger-voorstel van de keurder (drie platen en een tand, schuine bovenranden, groen diff 0); eindkeuring.
- Spooktrein fase 3: eindkeuring r12 FAIL (21 px: losse zwarte pixels, dubbele onderlijn, buil); MOET toegepast → r13; korte herkeuring.
- Spooktrein fase 3 sprite r14: koeienvanger met de IJskomeet-methode (donkerste modelpixel wint bij genoeg lijn), alles 2 px naar rechts, wolkpunten netjes ingekort; nog korrelig → r15 (verse maker): koeienvanger ontkorrelen + kleur/schaduw kop.
- Spooktrein fase 3 sprite r15 (kop-kleur via gemiddelde per voetafdruk, koeienvanger ontkorreld maar weer blokken); r16 = r15-kop + r14-koeienvanger.
- Spooktrein fase 3 sprite r17 (opschoonscript eindkeurder): korrel weg, V-lijn onder de band; eindkeuring FAIL (koeienvanger nog blokken, kop niet bol). r18: verse maker.
- Spooktrein fase 3 sprite r18: V-lijn en naden van de koeienvanger per lijnpixel uit het model geprojecteerd; kop met toonkaart (licht linksboven), nieuwe lichtbruine tint; eindkeuring.
- **Spooktrein fase 3: frontsprite af** (r19, eindkeuring PASS): `spooktrein_fase3/af/spooktrein.png` (+ `_8x`), op het overzichtsvel; Stand van zaken en lessen (GEMINI.md) bijgewerkt. Open voor Jordi: pixel (25,31) en lichtbruine tint op de kop.
- Spooktrein fase 3 r20: losse pixel (25,31), lijntje rechts van de mini-geest en 2 losse pixels onder de koeienvanger weg (Jordi). Koeienvanger moet nog beter: makerronde.
- Spooktrein fase 3 r21: koeienvanger-tinten uit het model (contour bleek al binnen 1 px gelijk); Claude: de 'vorm' zit in de zwarte vlakken tussen de bladen (vooral rechts) → r22.
- Spooktrein fase 3 r22: zwarte vlakken tussen de bladen uit het model (lum<75, ≥40%); middentand nu los. Vorm rechts volgens meting gelijk aan model; vraag aan Jordi met vergelijking r22 vs model.
- Spooktrein fase 3 r23: koeienvanger volgens Jordi's tweede schets (rechte linkerrand, ^-punt, ruit, <-naad, hoekige rechteronderkant); korte herkeuring.
- **Spooktrein fase 3: frontsprite af, versie 2** (r24, keuring PASS): losse pixels weg, koeienvanger volgens Jordi's tweede schets, "<" 3 px. `af/` en overzichtsvel bijgewerkt; les in GEMINI.md.
- Spooktrein fase 3: strenge eindkeuring (schaduw, kleuren, lijnen, DFC) op r24: FAIL (contrast plaattinten 14, dambord schoorsteenlip, zwarte klonten); r25 met 8 px + 1 paletwaarde; restpunt modderig metaal (20% zwakke tintgrenzen, Gen 3 0–9%) → kleurronde palet.
- Spooktrein fase 3 r26: paletronde metaal + groen (alleen paletwaarden; zwakke tintgrenzen metaal 20,4% → 0,4%, groen 3,0% → 1,0%, groen-metaal 32,5% → 5,4%); variant C gekozen; herkeuring.
- **Spooktrein fase 3: frontsprite af, versie 3** (r27): strenge eindkeuring PASS; paletronde metaal + groen (zwakke tintgrenzen 10% → 2%), grijs weer grijs. `af/`, overzichtsvel, les.
- Spooktrein fase 3 r28: binnenlijnen in kop en koeienvanger zachter (Jordi: "voelen nog wat hard"): A = nieuwe donkere roesttint (62,32,26), B = roestdonker 9; buitenlijn blijft zwart. Keuze aan Jordi.
- **Spooktrein fase 3: frontsprite af, versie 4** (r29): binnenlijnen in kop en koeienvanger zachter (A, Jordi), strenge keuring PASS na 1 px; `af/` en overzichtsvel bijgewerkt.

### [v0.0.444] - Blobfish fase 2: Gemini-prompt r1
- `docs/concept/sprites/blobfish_fase2/gemini/PROMPT_r1.md`: eerste Gemini-prompt voor fase 2 van de blobfish-lijn ("pudding"), met Claude's eigen keuzes apart gemarkeerd.

### [v0.0.445] - Blobfish fase 2: Gemini r1 + bijsturing r2
- `blobfish_fase2/gemini/r1.png` bewaard; `PROMPT_r2.md` met Jordi's feedback ("meer pudding, chagrijniger, overdrevener, meer gesmolten").

### [v0.0.446] - Blobfish fase 2: Gemini r2 + bijsturing r3
- `r2.png` bewaard; `PROMPT_r3.md` ("ogen zijn nu te menselijk en de bovenkant moet rond blijven").

### [v0.0.447] - Blobfish fase 2: Gemini r3
- `r3.png` bewaard (beste tot nu toe; eindvorm nog twijfel); rondeoverzicht in `blobfish_fase2/gemini/README.md`.

### [v0.0.448] - Blobfish fase 2: Gemini-prompt r4
- `PROMPT_r4.md`: nieuw gesprek met r3 als bijlage, alleen groter ("ja misschien wat groter").

### [v0.0.449] - Blobfish fase 2: Gemini-prompt r5
- r4 veranderde niets (bijlage gekopieerd); `PROMPT_r5.md`: nieuwe startprompt met alle feedback, zonder r3 als bijlage.

### [v0.0.450] - Blobfish fase 2: Gemini r5
- `r5.png` bewaard (vrijwel gelijk aan r3).

### [v0.0.451] - Blobfish fase 2: extra lagen onder r5
- `blobfish_fase2/lagen/`: puddingvoet van r5 1 of 2 keer extra eronder gezet (gelijk of breder), script `stapel.py`, overzicht `overzicht.png`.

### [v0.0.452] - Blobfish fase 2: lagen donkerder
- Gekozen opbouw (+2 lagen, telkens 6% breder) met elke laag donkerder, twee sterktes; `stapel.py` kreeg een kleurfactor.

### [v0.0.453] - Blobfish fase 2: lagen zonder copy-paste-look
- `lagen/stapel2.py`: elke laag eigen spiegeling, verschuiving, dikte, breedte en donkerte; varianten a/b/c (`overzicht_varianten.png`).

### [v0.0.454] - Blobfish fase 2: varianten a/b/c afgekeurd
- Jordi bedoelde alleen de kleur; kandidaten blijven rechtsonder met elke laag donkerder (`donker92`/`donker86`).

### [v0.0.455] - Blobfish fase 2: lagen in andere kleuren
- `lagen/stapel_kleur.py`: rechtsonder met elke onderlaag een eigen kleur (donkerder); vier combinaties in `overzicht_kleuren.png`.

### [v0.0.456] - Blobfish fase 2: model gekozen
- Jordi koos B (onderlagen rood en bordeaux): `blobfish_fase2/referenties/model_gekozen.png`. Volgende stap: frontsprite naar dit model.

### [v0.0.457] - Blobfish fase 2: sprite r1
- Maker: natief raster r5 (99×99), model op natief raster herbouwd, reductie 1,5×; r1 61×45, 16 kleuren, 301 px afwijkend van de kale reductie. Reparaties r2: mond/neus, ogen, schaduw rechts.

### [v0.0.458] - Blobfish fase 2: frontsprite af
- `blobfish_fase2/af/blobfish_fase2.png` (+ 8× en vel), 61×45, 15 kleuren. r3 keuring PASS + reparaties (r4), r5 na tweede keuring PASS. Les in GEMINI.md. Naam, type en fase 1 nog open.

### [v0.0.459] - Blobfish fase 2: gelatina de capas
- Jordi herkent de gelaagde sprite als gelatina de capas (SPEC.md).
### [v0.0.460] - Pitahaya-draak fase 1: van idee tot frontsprite
- `IDEEEN.md`: Jordi's opzet (3 fases, fase 1 = pitahayahoofd met een lichaam eronder) en een lijstje Zuid-Amerikaanse draakachtige mythen als naslag.
- Jordi kiest de roze pitahaya en een komodo/teju-richting (fase 2 teju, fase 3 voorover leunend op 2 poten); Gemini-prompt fase 1: `docs/concept/sprites/pitahaya_draak/gemini/PROMPT.md`.
- Fase 1 is geen kleine hagedis (Jordi); lichaam open, prompt aangepast.
- Lichaam fase 1: stukje cactusrank (Jordi); prompt compleet.
- Gemini r1 pitahaya-draak fase 1 (idee klopt; gezicht en ledematen aanpassen), prompt v2.
- Gemini r2 (lijf goed, gezicht nog niet dragon), prompt v3.
- Gemini r3 (te overdreven; moet Gible/Axew-achtig), prompt v4.
- Gemini r4 (alleen ogen te Neopets), prompt v5.
- r5: blik "brutaal en ondeugend" (Jordi, keuze c), prompt v6.
- Pitahaya-draak fase 1: Gemini r6 gekozen als model (`pitahaya_draak/model/model.png`), SPEC.md; sprite r1 bij de maker (model overnemen, niets tekenen).
- **Frontsprite pitahaya-draak fase 1 af** (`docs/concept/sprites/pitahaya_draak/af/`): model overgenomen (natief raster 5,12 px, exacte 3×-reductie, donkerste pixel wint bij lijnen), toonkaart voor de vulling, 39 keurderwissels per pixel gemeten, oog B (Jordi). 31×49, 13 kleuren. Op het overzichtsvel.
- Pitahaya-draak fase 1 na feedback Jordi ("rechterarm zit vast aan het lichaam, kijk nog beter naar schaduw, kleur, belijning"): r6–r8 (arm los met modelcontour, lijf via toonkaart, kop minder zwart, groen verzadigder); eindkeuring r7 + 8 wissels = PASS. `af/` bijgewerkt.
- Pitahaya-draak: Dragonfly Cave-eindkeuring (FAIL op 3 nekpixels → PASS), r9 = af.
- Pitahaya-draak: witte areoolpixels uit het lijf, tand 1 px (Jordi koos C). af bijgewerkt.

### [v0.0.461] - Gengas: hoofdsprite v14 (bol linksonder rond)
- Jordi: "linksonder de mond is ook een puntje" → maker-agent haalde het puntje weg (3 px in rij 53–54, rand 15,15,18 → 15,16,17; alleen bestaande paletindexen, manen ongewijzigd). Jordi: "hoofdsprite na is de nieuwe hoofdversie". `af/gengas.png` en `af/gengas_8x.png` bijgewerkt; werkbestanden in `gengas/sprite_v14/` (branch `claude/upbeat-rubin-7s097g`).

### [v0.0.462] - Studie frame 2 (beweging frontsprites)
- `docs/concept/sprites/frame2_studie/STUDIE.md`: hoe de engine frontsprites laat bewegen (`frontAnimFrames`, `frontAnimId`, waar het speelt; frame 2 staat 0,1–0,25 s in beeld; 400 soorten in de expansion hebben geen frame 2).
- Meting op 384 Gen 3-sprites (`analyse.py`, `res.json`): mediaan 25% van frame 2 is nieuw getekend; 97 soorten < 15% (verschuif-frames), 148 > 30% (actiepose).
- Proef viscacha: kop en staartpluim verschuiven gaat met een script, maar onder de snorharen ontstaan gaten; naden en verborgen stukken zijn handwerk.
- Oordeel: verschuif-frames kan Claude betrouwbaar bouwen (script + maker voor de naden + automatische controles); echte actieposes alleen via een model van Jordi, waarbij alleen het bewegende deel wordt overgenomen.

### [v0.0.463] - Frame 2 viscacha, poging 3
- Poging 2 leek een muppet (kop los van het lijf). Nieuw: alleen oortoppen 1 px naar achteren en staartpluim 1 px zwiepen; niets komt bloot, geen nieuwe pixels (`frame2_studie/viscacha_poging3.gif`, vel `viscacha_anim_front.png`, script `viscacha_f2.py`). Les in STUDIE.md §6.

### [v0.0.464] - Frame 2: betere studie + viscacha poging 4
- Poging 3 afgekeurd (Jordi: "een paar pixels die op en neer bewegen is geen beweging").
- Nieuw in de studie (§7): verschilvellen (`vel.py`) van knaagdieren en kleine soorten in Gen 3- en DS-stijl, en per sprite de verschuiving van bovenkant en voeten (`banden.py`). Bij ±90% beweegt de hele bovenkant, meestal 2–4 px of meer; alleen kleine delen bewegen bij ±10%.
- Poging 4: het hele lijf strekt 3 px omhoog vanuit vaste voeten (A), en daarnaast een versie die ook 2 px naar voren leunt (B). Er hoeft niets bijgetekend te worden.

### [v0.0.465] - Frame 2: voorbeelden en Gemini-prompt viscacha
- `frame2_studie/voorbeelden_expansion.gif`: frame 1/2 van Pikachu, Rattata, Raticate, Patrat, Plusle en Sentret (DS-stijl, zoals in de game): echte andere poses (bek open, poot/arm mee).
- Oordeel na Jordi's twijfel: een tweede pose zelf tekenen kan Claude niet betrouwbaar; de route is een Gemini-bewerking van het model, waarvan alleen de veranderde onderdelen worden overgenomen.
- `viscacha/gemini/PROMPT_FRAME2.md`: prompt voor de tweede pose (bek open, voorpoot hoger, staart iets op; achterpoten blijven staan).

### [v0.0.466] - Viscacha frame 2: Gemini ronde 1
- Jordi's Gemini-beeld voor de tweede pose (`viscacha/gemini/frame2_ronde1.png`; bek open, kop naar achteren, voorpoten tegen de borst) en een gif met frame 1 (`frame2_ronde1.gif`). Het beeld ligt op hetzelfde 16×-raster als de sprite; lijf, achterpoten en staart vallen vrijwel samen met frame 1. Afwijkend: oren (nabij oor opzij, verre oor spits), korte snorharen, wangpluk. Keuze overnemen of opnieuw genereren ligt bij Jordi.

### [v0.0.467] - Frame 2: viscacha-test geslaagd, prompt Gengas
- Jordi: viscacha-frame 2 uit Gemini "echt verbazingwekkend goed"; alleen de snorharen ontbreken (nog te fixen). Werkwijze vastgelegd in STUDIE.md §8 en GEMINI.md.
- Hoopa Unbound bekeken (`frame2_studie/hoopa_unbound.gif`): in frame 2 verdwijnen alle losse armen. Ook `gengar.gif` ter vergelijking.
- `gengas/gemini/PROMPT_FRAME2.md`: prompt waarin alleen de vier manen (losse handen/voeten) bewegen.

### [v0.0.468] - Gengas frame 2: prompt v2 (knik)
- Prompt aangevuld: het hoofd (de gasbol met gezicht) gaat een paar pixels hoger als knikbeweging, naast de bewegende manen (Jordi). Lukt dit, dan ziet Jordi de tests als geslaagd en is dit de werkwijze voor frame 2.

### [v0.0.469] - Gengas frame 2: ronde 1 mislukt, prompt v3
- Gemini ronde 1 (`gengas/gemini/frame2_ronde1.png`, gif): bol platgedrukt i.p.v. verplaatst, manen nauwelijks bewogen. Jordi: "hij doet niks met de instructies, dus die moeten specifieker".
- Prompt v3: raster genoemd (64×64 op 16×), vijf onderdelen benoemd, per onderdeel richting en afstand in spritepixels en klokpositie, "niet platdrukken/rekken".

### [v0.0.470] - Gengas frame 2: ronde 2 mislukt, analyse
- Prompt v3 (getallen per onderdeel): Gemini tekende manen bij i.p.v. ze te verplaatsen en drukte de bol weer plat (`frame2_ronde2_v3.png`). Analyse waarom de viscacha wel lukte in STUDIE.md §9 en GEMINI.md.

### [v0.0.471] - Gengas frame 2: combinatie Gemini + script
- `gengas/frame2/manen.py`: haalt de vier manen uit de sprite (bewaard in `manen_lab.npy`) en maakt `lijf_zonder_manen(_8x).png` als bijlage voor Gemini. `PROMPT_HOOFD.md`: alleen de knikbeweging van het hoofd als handeling. Daarna zet het script de manen op nieuwe plekken.

### [v0.0.472] - Gengas frame 2: prompt hoofd v2
- Lijf zonder manen is rechtsonder afgesneden (daar lag de voet); prompt vraagt Gemini de bol daar rond af te maken.

### [v0.0.473] - Gengas frame 2: prompt hoofd v3
- Ook het puntje linksonder de mond (Jordi) laat Gemini rond maken.

### [v0.0.474] - Gengas: puntje linksonder rond (voorstel v14)
- Jordi: "linksonder de mond is ook een puntje" / "kan je de hoofdversie meteen beter maken". Maker-agent: 3 px in rij 53–54 (rand 15,15,18 → 15,16,17), alleen bestaande paletindexen, manen ongewijzigd. `gengas/sprite_v14/` (hoofdsprite + lijf zonder manen, vel `voor_na.png`). `af/` nog niet overschreven; wacht op Jordi.

### [v0.0.475] - Gengas frame 2: lijf zonder manen rond (v15)
- Maker-agent: rechtsonder (waar de voet lag) en onder de gasarm (waar de handmaan lag) de bol rond en dicht gemaakt, 14 px, alleen bestaande indexen, rest pixel voor pixel gelijk aan v14 (`gengas/sprite_v15/`). Gemini-bijlage voor de knik is nu `lijf_zonder_manen_v15_8x.png`; prompt zonder de alinea over rond maken.

### [v0.0.476] - Gengas frame 2 per script
- Gemini-knik r1 veranderde niets (zelfde bol, ander raster). Frame 2 nu per script (`gengas/frame2/frame2.py`): bol 3 px omhoog, bovenste maan 6 px links, rechterhand 5 px op, linkerhand 6 px op, voet 6 px links en 2 px op; niets getekend. Gif + vel `gengas_anim_front.png`. Werkwijze samengevat in STUDIE.md §10.

### [v0.0.477] - Gengas frame 2: prompt v5
- Script-frame 2 afgewezen door Jordi ("nee", "nieuwe prompt, gemini heeft nog niks veranderd"). Nieuwe knik-prompt die beschrijft wat zichtbaar moet veranderen (hoger in beeld, gezicht hoger op de bol, oren naar achteren, schaal 16× houden).

### [v0.0.478] - Gengas frame 2: prompt v6 (vel met twee frames)
- Jordi: "nee, nieuwe prompt". Andere aanpak: Gemini maakt een vel met links het origineel en rechts de knik, zodat het verschil zichtbaar moet zijn.

### [v0.0.479] - Gengas frame 2: Gemini v6 (twee frames) beoordeeld
- Met prompt v6 veranderde Gemini wel iets: de bol staat hoger en is achterover gekanteld (gezicht hoger op de bol). Het rechterframe is terug op 52 px gezet en in een gif naast frame 1 gelegd (`gengas/frame2/gemini_knik_v6.png/.gif`). Afwijkingen: wolkenbanden grotendeels weg, ogen ronder en niet meer boos, grijns groter, oren spitser; de sprong in hoogte was ±12 px (in de gif op 3 px gezet).

### [v0.0.480] - Gengas frame 2: prompt v7
- v6 ronde 2 had een andere vorm (Jordi). Prompt v7: rechterframe = linkerframe gedraaid (±10°) en iets omhoog, niet hertekend, met alle kenmerken die gelijk moeten blijven opgesomd. Terugval: knik via de engine-animatie, frame 2 alleen de manen.

### [v0.0.481] - Frame 2: waarom viscacha wel en Gengas niet
- Analyse in STUDIE.md §11 en een les in GEMINI.md: Gemini werkt als alleen een deel verandert; een beweging van de hele figuur laat het ontwerp verlopen.

### [v0.0.482] - Gengas frame 2: knik via Gemini gestopt
- Prompt v7 gaf twee identieke frames. Jordi: "dit lukt dus duidelijk niet". Knik via Gemini gestopt; vervolg ligt bij Jordi (engine-animatie en/of script).

### [v0.0.483] - Gengas frame 2: plan ter keuring
- `gengas/frame2/plan.py`: frame 2 = ronde bol (v15) stil, vier manen verplaatst (boven 6 links; rechterhand 5 op; linkerhand 6 op; voet 6 links, 2 op); niets getekend. Vel `gengas_anim_front_plan.png`.
- Knik via de engine, nagerekend uit `src/pokemon_animation.c`: `plan_v_slide.gif` (ANIM_V_SLIDE: op-neer-op, 6 px) en `plan_tip_move_forward.gif` (ANIM_TIP_MOVE_FORWARD: ±11° kantelen). Simulatie, niet in de emulator.

### [v0.0.484] - Gengas frame 2: manen verder (plan B)
- Jordi: "2 en 3 zijn best goed! kan je nog de manen wat meer laten bewegen naar andere plekken?" Plan B: alle manen 12–15 px tegen de klok in langs hun baan (boven → links boven het linkeroor, rechterhand → rechtsboven, linkerhand → linksonder, voet → rechts). Bestanden met `_b` in `gengas/frame2/`; `plan.py` leest de verplaatsingen nu uit `MANEN`/`SUF`.
- Kantelende engine-animaties in de expansion: ANIM_TIP_MOVE_FORWARD bij 14 soorten (o.a. Relicanth, Stunky, Whirlipede, Basculin, Clauncher, Crabrawler, Fomantis, Grookey, Drizzile, Zygarde), verder SWING_CONCAVE/CONVEX (±33), BOUNCE_ROTATE_TO_SIDES (±21), ROTATE_UP_SLAM_DOWN (4).

### [v0.0.485] - Gengas frame 2: gif zonder engine-animatie
- Jordi: "de hele sprite beweegt, maar de manen bewegen niet los naar een andere positie". `plan_b_alleen_frames.gif`: alleen frame 1 ↔ 2, langzaam, zonder engine-beweging.

### [v0.0.486] - Gengas frame 2: combinatie kop + manen
- Jordi: "kan je het niet combineren, én het hoofd dat anders staat én de manen". `gengas/frame2/combi.py`: in frame 2 is de bol 10° gekanteld (pixelrotatie zoals de engine doet) en 3 px omhoog, en staan de manen op de plekken van plan B. Twee richtingen: `combi_rechtsom` (gezicht omhoog) en `combi_linksom` (gezicht omlaag); vel `combi_vel.png`. Randen door de rotatie nog ruw (later opschonen door maker-agent).

### [v0.0.487] - Gengas frame 2: variant C (tegenbeweging)
- Jordi: de manen maken dezelfde beweging als het hoofd, daardoor lastig te zien ("puur artistieke richting"). Variant C (`gengas/frame2/combi_c.py`): bol kantelt rechtsom en gaat 3 px omhoog, de manen draaien 30° de andere kant op rond de bol en zakken 4 px. Gifs zonder engine, met V_SLIDE en met TIP_MOVE_FORWARD; frame 2 langer in beeld (34 tikken).

### [v0.0.488] - Frame 2: werkwijze besloten, Gengas variant C + V_SLIDE gekozen
- Jordi: "de tweede gif van de 3 vind ik echt uitstekend" (variant C met ANIM_V_SLIDE). Beide tests geslaagd; werkwijze in STUDIE.md §12 en verwijzing in SPRITE_WERKWIJZE. Maker-agent schoont de rotatieranden van frame 2 op (vorm en beweging bevroren).

### [v0.0.489] - Vuurwerklijn: ontwerp eindvorm (vuurwerkslang)
- Nieuwe lijn Fire/Fairy: sterretje → wondertol → vuurpijl (Jordi). Na stekelvarken (geschrapt: "beetje te puny") en Amaru (vrij gehouden voor de Uku Pacha-slang en de Dragon-gym) werd de eindvorm een vuurwerkslang: lijf en kop van vuur dat uit een vuurpijl (de staart) stroomt, kleurverloop goud-wit → roze → karmijn, verjaagt boze geesten.
- 14 Gemini-prompts (`docs/concept/sprites/vuurwerk/gemini/`), rondes en referenties in `docs/concept/sprites/vuurwerk/`; citaten en besluiten in `docs/concept/IDEEEN.md` (Vuurwerk). Gemini kan geen vuurwerkbarsten tekenen; die komen in de sprite naar Jordi's pixelart-vel.
- Lessen in `docs/lessen/GEMINI.md` (voorwerp-Pokémon zonder anatomie, regenboogbezem, kop in kraag, dunne strengen, vuurwerk = licht aan de uiteinden, frisse startprompt met alle besluiten werkte het best, modeloog vergroten i.p.v. vervangen).

### [v0.0.490] - Vuurwerkslang: frontsprite af
- `docs/concept/sprites/vuurwerk_fase3/af/vuurwerkslang.png` (+ `_8x`), naar Gemini-model v14 (`referenties/model_v14.png`), 17 rondes in `sprite/`; keuring PASS (`sprite/keuring_r12/`).
- Jordi's afwijkingen: kop 115%, rechteroog met pupil, glitter weg → vuurwerkspikkels (lijf en om de kop, naar `referenties/vuurwerk_pixelart_jordi.png`), vlamtong bovenop, losse vlam rechtsboven variant B. Linkeroog: "r12 p2 blijft het beste".
- Spikkels om de kop: variant B (grote barst linksonder) staat erin; variant "rond" (`sprite/r10/sprite_rond.png`) ligt klaar als Jordi wil wisselen.
- Op het overzichtsvel (`showcase/frontsprites_af.png`) als "Vuurwerkslang" (Fire/Fairy; naam open). Sterretje en wondertol (fase 1–2) nog te doen.

### [v0.0.491] - Vuurwerkslang: zonder losse vuurwerkbarst
- Jordi: afgekapt vuurwerk linksboven "gaat er raar uitzien in een gevecht"; de barst linksonder had "nog niet echt een verband" met de sprite; "pokemon hebben over het algemeen geen special effects". Alle losse vuurwerkspikkels/barsten weg (plek teruggezet naar het model via r10 "rond"); het vuurwerk zit nu in het dier zelf (staartpijl, kleurverloop, spikkels in het lijf, twinkels). Jordi: "ja hij is beter zonder, zorgt ook voor minder ruis waardoor de sprite beter leest".
- `af/vuurwerkslang.png` (+ `_8x`) en het overzichtsvel bijgewerkt; varianten in `sprite/r18`–`r20`.
### [v0.0.492] - Viscacha frame 2: snorharen terug
- Maker-agent (`viscacha/frame2/`): Gemini-frame teruggezet op 64×64 en het palet van frame 1; vaste zone wijkt 0 px af van frame 1; Gemini's stompje vervangen door de 37 snorhaarpixels van frame 1, als groep 11 px omhoog; 6 px opschoning. Aandachtspunt: de rechter haren lopen nu over de gele wangpluk en de wang (in frame 1 eronder).

### [v0.0.493] - Viscacha frame 2 af
- Jordi: "nee ik vind hem echt top zo" (snorharen over de wangpluk blijven zo). Frame 2 af: `viscacha/frame2/viscacha_anim_front.png`.

### [v0.0.494] - Gengas frame 2 opgeschoond
- Maker-agent (`gengas/frame2/schoon/`): rotatie-artefacten in frame 2 weg, 118 px. Ogen en grijns pixel voor pixel uit frame 1 op de gedraaide plek (grijns in 4 stroken met trapjes van 1 px), 13 randpixels gedicht, oorpunt en gaspluimpje weer vast; manen (418 px) en frame 1 ongewijzigd, geen nieuwe indexen. Vel `combi_c_anim_front_schoon.png`, gif `combi_c_v_slide_schoon.gif`.

### [v0.0.495] - Gengas frame 2 af
- Jordi: "prima". Frame 2 van Gengas af: `gengas/frame2/schoon/combi_c_anim_front_schoon.png`, engine-animatie `ANIM_V_SLIDE`, frame 2 ±34 tikken in beeld. Daarmee zijn beide frame 2-tests af (viscacha en Gengas).

### [v0.0.496] - Mate-lijn (origineel, Grass/Water): fase 1 frontsprite af
- Idee van Jordi (16 nov): fase 1 = de mate-kalebas zelf met handen en voeten, Shy Guy-vorm, masker; fase 2 = kano met een bladerventje (de yerba) dat roeit met twee bombilla's, kruiden voorin, warm water achterin. Origineel, twee fases. Letterlijk in `IDEEEN.md`.
- Gemini-rondes r1–r4 (`sprites/mate/gemini/PROMPT*.md`): ronde mate met zilveren rand en bombilla, ooggaten met groen erin, hoorntjes van het aña-aña-masker (Chané/Guaraní, Chaco); model = r4 met de mond van r3 (`referenties/model.png`).
- Sprite r1–r15 (`sprites/mate/sprite/`): vlekkentextuur afgekeurd ("erg korrelig", "groene blur") → 3 tinten + sikkelschaduw; hoorns, arm, neus, mond, voeten en ogen opnieuw uit het model verkleind na "de hoorns waren opnieuw getekend"; keuring per onderdeel op vorm; onderhoeken ronder (Jordi); Dragonfly Cave-eindkeuring: belijning op 8 px gerepareerd, palet lichter (variant B, Jordi: "rechts").
- **Frontsprite af:** `sprites/mate/af/mate.png` (+ `_8x`), op het overzichtsvel. Naam open.
- Lessen in `docs/lessen/GEMINI.md` (vlekkentextuur niet overnemen; keuring op metingen mist vormfouten).

### [v0.0.497] - Pitahaya-draak fase 2 (teju): frontsprite af
- Brainstorm met Jordi (16 nov): vruchtvlees in de open bek (niet als buikpatroon), "duidelijk de dragonfruit blijven laten tonen", laag op vier poten, net wat gemener, middenfase. Letterlijk in `IDEEEN.md` en `pitahaya_draak_fase2/SPEC.md`.
- Gemini r1–r2 (`pitahaya_draak_fase2/gemini/PROMPT.md`): r2 = model (rug ook roze schil met schubpunten, compacter).
- Sprite r1–r13: model 3× verkleind (natief raster 5,076); bek opnieuw opgebouwd met doorlopende contouren en de Gen 3-opbouw van open bekken (Croconaw, Gyarados, Exploud), op Jordi's vrijgave ("het model doet het ook niet super mooi"): binnenkant grijs i.p.v. roze, donkerste tint bovenin, bovenlip als trap, 4 pixels weg voor een schuine bekrand (Jordi), zwart van de mondhoek roze. Eindkeuring A–G (Dragonfly Cave, Gen 3): bek-roze, rechte stukken (staart, linkerpoot, kop), randen, palet, volume onderlijf en dijen; hooglicht op de rugplaten (Jordi: "dat is prima"); oog met pupil, variant B (Jordi: "b is erg netjes").
- **Frontsprite af:** `pitahaya_draak_fase2/af/pitahaya_draak_fase2.png` (+ `_8x`), 58×33, 14 kleuren. Op het overzichtsvel. Naam open.
- Regel van Jordi in `SPRITE_KERN.md`: kleur, schaduw en volume mogen altijd van het model afwijken ("het model is minder goed met kleuren dan onze keuringen").
### [v0.0.498] - Mate-lijn fase 2 (kano): Gemini-prompt
- `docs/concept/sprites/mate_fase2/gemini/PROMPT.md`: prompt A (kano met ogen, punt als neus) en B (plus mond), met Jordi's woorden; open punten (materiaal kano, hoorntjes, stoom) staan erbij.
- Jordi's keuze over het gezicht toegevoegd aan `IDEEEN.md`.

### [v0.0.499] - Mate-lijn fase 2: Gemini-prompt v2
- Gemini r1 bewaard (`mate_fase2/r1/`); Jordi's feedback in `IDEEEN.md`; `PROMPT_v2.md`: kano = de kalebas zelf, echte bombilla's, ogen in de kalebas gekerfd, compact Gen 3-silhouet.

### [v0.0.500] - Mate-lijn fase 2: Gemini-prompt v3
- r2 bewaard (kanovorm blijft); `PROMPT_v3.md`: bombilla's zoals in fase 1, gewone mond voor het ventje, zilveren rand langs de kano.

### [v0.0.501] - Mate-lijn fase 2: Gemini-prompt v4
- r3 bewaard (zilveren rand en mond goed); `PROMPT_v4.md` vraagt alleen een duidelijke roeihouding met de bombilla's.

### [v0.0.502] - Mate-lijn fase 2: Gemini-prompt v5
- r3 bewaard; v4 vervallen. `PROMPT_v5.md` (nieuwe startprompt): scherpere kano zonder getuite punt, gekerfde ogen/mond, zilveren rand, "wereldkampioen mate maker", bombilla-peddels.

### [v0.0.503] - Mate-lijn fase 2: Gemini-prompt v6
- r4 bewaard; `PROMPT_v6.md` combineert kano, stijl en gezicht van r3 (dunnere rand), roeihouding/peddels van r4 en de ogen van fase 1.

### [v0.0.504] - Mate-lijn fase 2: r2 als basis, Gemini-prompt v7
- r5 bewaard en overzicht r1–r5 (`mate_fase2/overzicht_r1_r5.png`). Jordi koos r2 als beste; `PROMPT_v7.md`: uitgekerfde ogen met mate erdoor, ventje minder boos, zilveren rand om het voorste vak.

### [v0.0.505] - Mate-lijn fase 2: r6 + water van r2
- r6 bewaard (zilveren rand om het voorste vak opgelost); het water van r2 teruggeplakt in `mate_fase2/r6_samengesteld/r6_water_r2.png`. Ogen nog open.

### [v0.0.506] - Mate-lijn fase 2: Gemini-prompt v8
- `PROMPT_v8.md`: alleen het gezicht van het ventje ("keihard aan het werk"); de kop wordt daarna in het samengestelde model geplakt. Natief raster van het model: `mate_fase2/ogen/natief.py` (pitch 10,24, fase 0).

### [v0.0.507] - Mate-lijn fase 2: gezichtsvarianten ventje
- r8 bewaard (emoji-blik, afgekeurd; kano goed). Vier gezichtsvarianten door Claude op het natieve raster in `mate_fase2/ogen/` (A vastberaden, B inspanning, C één oog dicht, D open tanden), elk ook als volledig model.

### [v0.0.508] - Mate-lijn fase 2: model bevroren
- `mate_fase2/referenties/model.png`: r6 met het water en het boze gezicht van r2; `mate_fase2/SPEC.md`.

### [v0.0.509] - Mate-lijn fase 2: lore
- Jordi's lore (ventje vast aan de kalebas, vult de mate uit zijn eigen lichaam bij, maakt zelf water) in `IDEEEN.md` en `mate_fase2/SPEC.md`.

### [v0.0.510] - Mate-lijn fase 2 (kano): frontsprite af
- `docs/concept/sprites/mate_fase2/af/mate2.png` (+ `_8x`): kalebas-kano met boos yerba-ventje dat roeit met twee bombilla's, zilveren rand om het yerba-vak, gekerfde ogen, warm water achterin. Model: Gemini r6 + water en gezicht van r2.
- Sprite r1–r9 in `mate_fase2/sprite/`: natief raster verkleind door schrappen (hals 2 kolommen, yerba-vak 2, naden in romp/water), achtersteven heel, rechterrand op één boog die achter het zeefje aansluit (Jordi koos B → zacht → A); keurder PASS en Dragonfly Cave-eindkeuring, 11 px reparaties.
- Op het overzichtsvel (`showcase/frontsprites_af.png`). De mate-lijn is af. Lessen in `docs/lessen/GEMINI.md`.

### [v0.0.511] - Banette-evolutie: idee vastgelegd
- Jordi's idee voor de Banette-evolutie (Ghost/Dark, puppetmaster met twee mini-Shuppets) letterlijk vastgelegd in `docs/concept/sprites/banette_evo/SPEC.md` en `IDEEEN.md`; eerst overleggen, daarna de Gemini-prompt.

### [v0.0.512] - Banette-evolutie: antwoorden en Gemini-prompt v1
- Jordi's antwoorden (draden, kledingstuk, beentjes, zigzagmond, houding) letterlijk in `banette_evo/SPEC.md`; prompt `banette_evo/gemini/PROMPT_v1.md` met Banette- en Shuppet-sprite als bijlage. Kleur nog open.

### [v0.0.513] - Banette-evolutie: Gemini r1 en prompt v2
- r1 bewaard (`banette_evo/gemini/r1/`), Jordi's feedback letterlijk in SPEC; prompt v2 (groter, jas = Banettes oude lijf, twee hoofdaanhangsels, wat donkerder, 64×64 vullen).

### [v0.0.514] - Banette-evolutie: Gemini r2 en prompt v3
- r2 bewaard, feedback letterlijk in SPEC; prompt v3 (narrenmutspunten, imposanter/sinisterder, lijf sluit aan op de rits, grotere Shuppets, kruizen groeien uit de armen).

### [v0.0.515] - Banette-evolutie: Gemini r3 en prompt v4
- r3 bewaard ("nog slechter"); prompt v4 zonder Banette-bijlage en Banette-naam (Gemini kopieerde steeds Banettes hoofd), kledingstuk en ogen in woorden.

### [v0.0.516] - Banette-evolutie: Gemini r4 en prompt v5 (stap 1)
- r4 bewaard (ook zonder bijlagen weer Banette); v5 in stappen: eerst alleen de puppetmaster zelf, daarna kledingstuk, daarna Shuppets. Les in `GEMINI.md`.

### [v0.0.517] - Banette-evolutie: Gemini r5
- r5 bewaard ("echt bizar slecht"); werkwijze voorgelegd aan Jordi.
- Prompt v6: begint bij de figuur (kwaadaardige nar die aan de touwtjes trekt), silhouet en gedrag; eerst artwork. Les in `GEMINI.md`.
- r6 bewaard (eerste ronde zonder Banette-hoofd); prompt v7 = v6 met een groot, breed silhouet ("imposant is niet mager, imposant is groot, breed").
- Jordi: "waardeloos ontwerp weer". Voorstel v8: terug naar r2 en per bericht één wijziging (`gemini/PROMPT_v8_vanaf_r2.md`); v7 in de wacht.
- Referentie Shuppeteer (fan-fakemon) van Jordi; prompt v9 met Shuppeteer als maat ("nog groter en imposanter") en alle besluiten uit SPEC.
- r7 bewaard ("iets beter"); les: geen Sugimori-artwork als tussenstap.
- Jordi: "nog steeds teveel banette"; prompt v10 = r7 als bijlage, hoofd minder Banette + Gen 3-sprite.
- r7 per besluit tegen de SPEC afgevinkt; prompt v11 (lijf = gladde geest, kledingstuk = Banettes oude lijf, kruizen zijn de handen, tanden in hoofdkleur, van bovenaf, Gen 3-sprite). Les in `GEMINI.md`.
- r8 bewaard en afgevinkt (lijf, kledingstuk, kruizen, tanden goed; hoofd en imposant fout); prompt v12 met r8 + hoofdvorm van r7 als bijlagen.
- r9 bewaard ("manmanman": bodybuilder, derde arm, hoofd-bijlage genegeerd); werkwijze voorgelegd.
- Vormschets (`gemini/bijlage_vormschets.png`) en prompt v13 in twee varianten: A met vormschets, B met Shuppeteer als voorbeeld.
- r10 (A en B) bewaard: allebei slecht; Gemini haalt dit concept niet. Werkwijze voorgelegd, les in `GEMINI.md`.

### [v0.0.518] - Banette-evolutie: asset voor asset
- Main (mate fase 2, pitahaya fase 2) in de branch gemerged; Banette-changelogsecties hernummerd naar v0.0.511–517.
- Plan asset voor asset zonder Banette-referenties (`banette_evo/gemini/assets/PLAN.md`), prompt asset 1 (hoofd).
- Hoofd r1 weer Banette/Gengar (r7-bijlage was zelf een Banette-hoofd); hoofdprompt v2 zonder bijlage en zonder "ghost", narrenmuts in woorden.
- Hoofd r2 (twee punten, maar bal + grijns leest als Banette); hoofdprompt v3: lang narrengezicht met puntige kin, stoffen punten.
- Hoofdprompt v4: alle mogelijke Banette-verwijzingen weg (kleur, rode ogen, "puppet"), expliciet "do not draw Banette".
- Hoofd r3: mond goed ("eindelijk"), punten werden duivelshoorns; hoofdprompt v5 met r3 als bijlage, alleen de punten naar slappe narrenmutsstof.
- Hoofd r4: vorm beter, moet meer nar; hoofdprompt v6 met r4 als bijlage: belletjes aan de punten.
- Hoofd r5 (belletjes; "moet meer een jester vorm worden"); hoofdprompt v7: hele bovenkant wordt de narrenmuts met band boven de ogen, brede punten omhoog en omgeslagen.
- Hoofd r6: mond goed, muts is een accessoire; hoofdprompt v8: muts wordt deel van het hoofd (geen rand, punten groeien uit het hoofd, twee kleuren blijven).
- Hoofd r7: vorm goed (kleuren later); prompt voor de rest van het lijf op dit hoofd (`gemini/assets/PROMPT_2_lijf_v1.md`).
- Lijf r1 (dik, pak en handen fout); prompt lijf v2: groot zoals Dusknoir/Grimmsnarl, niet dik/gespierd, half uit het poppenpak gestapt, kruishanden als +.
- Lijf r2 "beter gelukt"; Jordi pauzeert en herevalueert het ontwerp. Stand in SPEC en CLAUDE.md.
- Jordi herevalueerde: lijf grotendeels weg, alleen hoofd en armen, Spiritomb-mond, Shuppeteer als hoofdreferentie; prompt `PROMPT_3_hoofd_armen.md`.
- Hoofd + armen r1: "kijk nu komen we ergens"; prompt v2: alleen het hoofd groter.
- Gemini vergrootte het hoofd niet; Claude vergrootte het zelf in het model, 4 vormen (`hoofdarmen_groter/vormen.png`: 1,4×, 1,6×, 1,6× lager, 1,8×).
- Jordi koos D (1,8×); prompt om het ontwerp met Gemini op te poetsen (`PROMPT_4_oppoetsen.md`).
- Gemini-oppoetsronde niet goed; D opnieuw zonder meegeknipt armstuk en met de armen 0/60/110 px lager (`hoofdarmen_D2/vormen_D2.png`).
- D2 afgekeurd ("dit kan je niet"); prompt `PROMPT_5_armen.md`: D als bijlage, los grijs stuk weg en armen lager uit de zijkanten van het hoofd. Les in `GEMINI.md`.
- Armen-ronde: Gemini veranderde bijna niets ("zucht"). Prompt hoofd + armen v3: de startprompt van r1 met een enorm hoofd en armen uit de zijkanten in de tekst.
- Jordi: "hij mag best de hele sprite redrawen"; prompt `PROMPT_6_redraw.md` (D als ontwerpreferentie, alles opnieuw tekenen, armen uit de zijkanten).
- Redraw-ronde: Gemini kopieert D weer bijna 1-op-1 ("hij doet het weer niet goed"). Volgende: hoofd + armen v3 zonder D (alleen Shuppeteer).
- Hoofd + armen v3: weer bijna D (Gemini hield het vorige gesprek/beeld vast); Jordi heeft een ander idee.
- Hoofd langs Jordi's gele lijn geknipt en 1,5/1,65/1,8× geschaald, armen los van de kruizen en aan de zijkant van het hoofd gezet (`gemini/assets/knip/knip.py`); model = 1,8× (`banette_evo/model/model.png`). Sprite wordt gebouwd.
- Naam Banette-evolutie: **Shuppetto** (Jordi). In SPEC, POKEMON.md (Werknamen) en CLAUDE.md.

### [v0.0.519] - Shuppetto (Banette-evolutie): frontsprite af
- Sprite naar het model (Gemini hoofd + armen, hoofd 1,8× langs Jordi's gele lijn) in 14 rondes: makers r1–r10, keurders per ronde, Dragonfly Cave-eindkeuring (r12), slotcontrole r14 PASS. Pixelreparaties r11–r14 door Claude uit de keuringen.
- `docs/concept/sprites/banette_evo/af/shuppetto.png` (+ `_8x.png`, `_vel.png` naast het model); op het overzichtsvel. SPEC, CLAUDE.md (46 frontsprites) en een les in `GEMINI.md` bijgewerkt.

### [v0.0.520] - Shuppetto: punten van Jordi verwerkt (r15–r18)
- Linkeroor gebogen met schaduw, linker-Shuppet 2 px lager (ruimte onder de bel), mutsrand als bolle boog over het linkerkruis, losse pixels (7,24), (8,24), (9,25). Eindkeuring r18 PASS; `banette_evo/af/` en het overzichtsvel bijgewerkt. Les in `GEMINI.md` (screenshot van Jordi registreren).

### [v0.0.521] - Pitahaya-draak fase 3 (komododraak): Gemini-startprompt
- Jordi (17 nov): "fase 3 van de dragonfruit draak. Komodo draak". Startprompt v1 in `docs/concept/sprites/pitahaya_draak_fase3/gemini/PROMPT.md` (op 2 poten, voorover leunend; pitahaya-schil en cactusrank op het lijf als keuze van Claude, schrappen mag).
- Bijgewerkt na de merge met `main`: fase 2 (teju) is af; de prompt gaat nu uit van fase 1 én fase 2 als bijlagen.
- r1 (`gemini/r1.png`): Jordi "beetje too much overdesigned [...] vertaalt die niet lekker naar een sprite"; wil een dragonfruitbloem en een dragonfruit-knots aan de staart. Prompt v2 (nieuw gesprek) in `PROMPT.md`.
- Prompt v2 bijgewerkt: lijf groener (Jordi), plus alle vier ideeën van Claude (bloem als kraag/kam, driekantige rugplaten, luchtwortels, tong van meeldraden; Jordi: "laten we allemaal proberen").
- r2 (`gemini/r2.png`): pose, staart en hoofd prima; bloemkraag, roze op de rug, cactusribben in het lijf, tong simpeler. Prompt v3 (zelfde gesprek).
- r3 (`gemini/r3.png`): Jordi "beter maar de bloem moet weg"; tongproef op 64 px (`r3_proef64_8x.png`); prompt v4 A (tong blijft) / B (tong weg).
- r4 (`gemini/r4a_tong.png`, `r4b_zonder_tong.png`): bloem weg. Jordi: "probeer maar met tong". Model bevroren (`pitahaya_draak_fase3/model/`), `SPEC.md`; sprite gestart.

### [v0.0.522] - Pitahaya-draak fase 3 (komododraak): frontsprite af, drie versies
- Model: Gemini r4 (prompts v1–v4 in `pitahaya_draak_fase3/gemini/PROMPT.md`: minder druk, groener lijf, roze rug, cactusribben, dragonfruit-knots aan de staart; bloem weer weg; tong geprobeerd).
- Sprite r1–r6 (`sprite_r*/`): model overgenomen (natief raster, niet-gehele reductie 3,66× naar 62 px, lijnen uit het modelskelet), palet van de teju; keurder na r4 (arm en keel), keurder + Dragonfly Cave na r5.
- **Af:** `pitahaya_draak_fase3/af/` in drie versies: A met tong, B zonder tong, C buik in vruchtvlees wit met zwarte pitjes (Jordi). Overzicht `af/keuze_8x.png`. Keuze en naam open.

### [v0.0.523] - Pitahaya-draak fase 3: buikversie zonder tong af
- Jordi koos C (buik vruchtvlees) zonder tong; kritiek: geen lijn achterpoot/staart, te weinig contrast, rafels knots (uiteinde te groot, beenzijde verdwenen).
- Sprite r7–r9 (`sprite_r7/`–`sprite_r9/`): groen palet donkerder en gespreid (L 60/96/137/199 + 37), licht/schaduw per vorm, lijn achterpoot/staart, nek/schouder, verre ledematen donkerder, rafels naar het model, banding en streepruis weg. Keurder: r8 FAIL (klein), r9 PASS.
- **Af:** `pitahaya_draak_fase3/af/pitahaya_draak_fase3.png`; oude versies A/B/C in `af/oud_r6/`.

### [v0.0.524] - Pitahaya-draak fase 3: knots, bek en schaduw bijgewerkt (r10–r14)
- Jordi over r9: knots niet los van het been, bek slordig (1 pitje); r10: blad rechtsboven de knots omgedraaid naar het model, groene brug weg, verre achterbeen één tintstap onder de verre arm.
- Bek: r11 varianten C/D/E (Jordi koos D: teju-opbouw, grijze bovenrij, pitjes als driehoek); r12 rechte lijn y30 weg in de bek, kaakonderrand met trapje (silhouet +1 px); r13 schaduw onderin de bek: F/G/H, G gekozen (ondertanden in de schaduw zoals het model). Buikpitjes onregelmatig (7).
- Eindkeuring G: 7 px gerepareerd (r14). **Af:** `pitahaya_draak_fase3/af/pitahaya_draak_fase3.png`.

### [v0.0.525] - Pitahaya-draak fase 3: definitief af
- Jordi: "de stippen op de buik waren eerst beter, kopieer de buik van eerder en dan is die klaar". r15 = r14 met de buikpitjes van r10 terug (17 px gekopieerd, verder pixelgelijk). `pitahaya_draak_fase3/af/pitahaya_draak_fase3.png`.

### [v0.0.526] - Studie rugsprites, iconen en overworldsprites
- `docs/concept/sprites/rug_icoon_studie/STUDIE.md`: 962 soorten (Gen 1–9, in-game set) en 385 originele GBA-sprites gemeten. Rug ±1,16× zo breed als de front en even hoog, onderkant vlak afgesneden (`backPicYOffset` = lege rijen eronder), zelfde palet; icoon ±0,44× de fronthoogte, onderkant y 29, frame 2 meestal bovenkant 1 px lager; overworld ±0,43× (HGSS-stijl, voor/achter/opzij, 32×32, alleen in de ROM als de soort in de wereld staat; volgers staan uit). Tabel per fronthoogte, want kleine soorten krijgen relatief grote ruggen en iconen.
- Bevindingen: de rug is een nieuw aanzicht (kop in profiel over de schouder, ingezoomd), het icoon een mini-ontwerp (grote kop, eigen eenvoudige pose, één kenmerk groot), geen verkleining.
- Voorgestelde werkwijze (rug via Gemini-rugmodel + Jordi kiest + overnemen in het frontpalet; iconen in batches met script-onderlaag en handwerk; overworld pas als nodig) en open vragen (volgers, icoonpose, proef viscacha + Gengas).
- Vellen `1_vel_ingame.png`, `2_vel_gba.png`, `3_icoon_vs_verkleining.png` en scripts `vel.py`, `naief.py`, `meet_*.py`.

### [v0.0.527] - Rug/icoon: antwoorden Jordi en voorbereiding proef
- Antwoorden Jordi in `rug_icoon_studie/STUDIE.md` §6: volgers voorlopig niet, wel Pokémon in de overworld die alle kanten op kijken; iconen mogen een eigen pose hebben zoals bij Game Freak.
- Gemini-rugprompts klaar: `viscacha/rug/PROMPT_RUG.md` (voorbeeld Raticate-rug) en `gengas/rug/PROMPT_RUG.md` (voorbeeld Gengar-rug); nog niet gebruikt.
- `rug_icoon_studie/icon_onderlaag.py` (onderlaag voor iconen, nooit eindresultaat); `vel.py` toont iconen nu in hun echte icoonpalet. Correctie: icoonpaletten 3–5 worden door een paar tientallen soorten gebruikt.

### [v0.0.528] - Proef rug en icoon met de viscacha; eisenlijst iconen
- **Viscacha-rug af** (`docs/concept/sprites/viscacha/rug/af/rug.png`, backPicYOffset 13): Gemini-rug zonder voorbeeldbijlage (Jordi's poging), 1-op-1 verkleind (16-px raster), A gekozen boven B ("b lijkt opgeblazen"), oog 4 gekozen, selout aan de lichtkant na keuring; keurder PASS. Jordi: "backsprites lukken iig, dat is geslaagd". Verloop in `viscacha/rug/PROMPT_RUG.md`.
- **Viscacha-icoon in de maak** (`viscacha/icoon/maker/`, v1–v4, v5 loopt): Gemini-iconen afgekeurd (eigen ontwerp/pose; bewerken hield de vorm maar niet het detail); nu uit onze front. v4: "type ontwerp is uitstekend, super consistent", maar viscacha niet herkenbaar → v5 met herkenningstekens.
- **Overworld:** Gemini gaf een Raichu/Pachirisu; nog open.
- **Eisenlijst iconen** `docs/concept/sprites/rug_icoon_studie/EISEN_ICOON.md` + `icoon_check.py` (17 automatische eisen: maat, palet, omlijning, binnenlijnen, kleurvlakken, hoekigheid, frame 2, pose), normen uit vanilla Gen 1–3, de in-game set (die de game toont) en fanmade Gen 9; strengere ontwerpregels en smokkelruimte; herkenningstekens eerst vastleggen. Hulpscripts `vorm_meet.py`, `hoekig_meet.py`, `icoon_groepen.py`, `icoon_paren.py --new`, `pose_buren.py`.
- Jordi: iconen en overworld "minder belangrijk ... moeten gewoon consistent zijn"; les in SPRITE_KERN: "namaken, niet scheppen".
- **Volgende proef:** Krassault-icoon via een Gemini chibi-model op 64×64 (`octillery_evo/icoon/PROMPT_ICOON.md`).

### [v0.0.529] - Viscacha-icoon frame 1 af; meetstudie en eisenlijst iconen
- `docs/concept/sprites/viscacha/icoon/af/icon.png` (frame 1 af, pal2; frame 2 nog nalopen). Na Gemini-pogingen, verkleinen en handwerk werkte: onderdelen-methode (front per onderdeel verkleind, `icoon/onderdelen/bouw.py`), poetsen per zone, rekenregels uit de meetstudie, en Jordi's krabbels pixel voor pixel. Verloop en citaten in `icoon/PROMPT_ICOON.md`.
- Meetstudie front → icoon op 31 soorten (`rug_icoon_studie/verhoudingen/STUDIE_VERHOUDINGEN.md`): kop ×1,25, lijf ×0,95, oog verschuift niet binnen de kop, minimummaten voor kleine delen.
- Eisenlijst (`EISEN_ICOON.md`) uitgebreid: eis 0 lijkt op de front, rekenen niet schatten, onmisbare kenmerken per soort, kleine details, snorharen/1-px-details, overlap (Dragapult laat de Dreepy's weg), gekleurde vlekken zonder binnenlijn, lijnkleur binnen het lijf, "witter" ≠ wit, de 6 gedeelde icoonpaletten (geen aanpassingen: Jordi). Vellen 10–24 en scripts (`icoon_check.py` 17 eisen, `gelijkenis.py`, `hoekig_meet.py`, `vorm_meet.py`, `front_icoon_8x.py`).
- Krassault-icoon: Gemini-chibi als vormmodel geprobeerd (silhouet goed, rupsbanden anders); nog niet verder.

### [v0.0.530] - Viscacha-icoon frame 2 af
- Frame 2 opnieuw opgebouwd uit frame 1: alles 1 px omlaag, één pootrij minder (voeten blijven), pluimpunt zwiept 1 px; geen pixels verloren. Vergeleken met 15 in-game buren (`rug_icoon_studie/26_frame2_8x.gif`); Jordi: "alle sprites doen hetzelfde!". Icoon `viscacha/icoon/af/icon.png` + `icon_anim.gif` is af.

### [v0.0.531] - Werkwijze iconen vastgelegd
- Nieuw: `docs/lessen/ICOON_WERKWIJZE.md`, compacte, verplichte stappen voor een party-icoon (kenmerken → onderdelen-methode → meetstudie-regels → poetsen → script + 8× → krabbels pixel voor pixel → frame 2 door schuiven). Verwijzing in CLAUDE.md.


### [v0.0.532] - Overworldsprite viscacha en werkwijze overworld
- Meetstudie overworldsprites (`docs/concept/sprites/rug_icoon_studie/overworld/`): maat per aanzicht, loopframes en kleur over 775 sprites; handmeting kop/oog/oren/poten/staart bij 15 viervoeters (`meting_onderdelen/RESULTAAT.md`).
- Test twee routes naast elkaar: Gemini-model (ronde 2, front + rug als bijlage) tegen een eigen methode zonder Gemini. Jordi: "dit is no contest", "Gemini is echt zeer goed", "en de eigen route echt heel matig".
- Viscacha-overworld (Gemini-route, 3 rondes + keuring): `docs/concept/sprites/viscacha/overworld/gemini_route/af/overworld.png` (+ pal, 8x, loop.gif). Eigen route bewaard in `viscacha/overworld_eigen/`.
- Werkwijze vastgelegd in `docs/lessen/OVERWORLD_WERKWIJZE.md`.
- Viscacha-overworld goedgekeurd als af (Jordi: "de overworld sprites hoeven allemaal niet perfect te zijn, ze moeten herkenbaar zijn en consistent").

### [v0.0.533] - Werkwijze overworld aangevuld; toon en kreten
- `docs/lessen/OVERWORLD_WERKWIJZE.md`: Gemini is leidend; nog niet getest wanneer Gemini de fout in gaat; volgorde eerst front, rug en icoon, dan samen naar Gemini; promptsjabloon van de viscacha (ronde 2).
- CLAUDE.md, toon: Jordi "je hoeft de serieuzere toon niet zo te benadrukken, ungrounded is gewoon humor alom en fully ungrounded wordt gewoon net als normale pokemon games".
- IDEEEN.md, kreten: geen bestaande kreten vervormen; latere generaties gebruiken soms geluiden die op echte dieren lijken (komt later).

### [v0.0.534] - Picapau opgeknapt via Gemini
- Opknapronde gestart (`docs/concept/sprites/OPKNAPRONDE_GEMINI.md`): Picapau, Picaraio, Soulibri, Moonkey en Hummlet opnieuw via Gemini, omdat ze nog "een beetje in 2D" staan.
- **Picapau af (v3):** Gemini-model in driekwart (5 rondes, `picapau/gemini/`), sprite v3 door maker + keurders (vorm r17 na Jordi's punten: stekels, kop rond naar het model, verre oog 1 px, rand onder de snavel volgens zijn tekening), kleur- en schaduwronde met keurder-PASS. Palet van Picapau, vleugels in Pikachu-bruin, staartschaduw Pikachu-roodbruin. `picapau/af/` (oude versie in `af/oud_v2/`), overzichtsvel bijgewerkt.
- Lessen in `docs/lessen/GEMINI.md`: "geen issue" betekent terugzetten; diepte (kam achter de kop) is een kleur-/schaduwvraag; "ronder" = geen rechte stukken; een krabbel van Jordi meten, niet schatten.

### [v0.0.535] - Picaraio opgeknapt via Gemini
- **Picaraio af (v2):** Gemini-model in 9 rondes (`picapau_evo/gemini/`; Fearow-verwijzingen geschrapt, pose = vliegend en achteroverleunend zoals het origineel, illustratie r7 als ontwerp, r9 als gepixeld model), sprite v2 door makers + keurders (4 vormrondes, kleurronde met bliksem naar Raichu, eindkeuring GOED), laatste losse pixels onder poten en staart door Jordi aangewezen. `picapau_evo/af/` (oude versie in `af/oud_v1/`), overzichtsvel bijgewerkt.

### [v0.0.536] - Hummlet: opknapronde via Gemini gestart
- Jordi: "hummlet is net niet genoeg een hummingbird chick". Keuzes: alles mag beter ("maar wat wel goed vertaalt naar een sprite"), snavel langer en dun en dicht, kleuren blijven, pose als bolletje zoals foto 5.
- Gemini-prompt v1 + bijlagen in `docs/concept/sprites/kolibrie_pre/gemini/`; SPEC en `OPKNAPRONDE_GEMINI.md` bijgewerkt.

### [v0.0.537] - Hummlet opnieuw via Gemini: frontsprite af
- Gemini r5 gekozen (kolibriekuiken als bolletje zoals foto 5, kop schuin omhoog, lange dichte snavel); Jordi: "ja echt veel beter, ga maar bouwen" · "op alle fronten".
- Sprite (maker + keurder, 3 rondes): model overgenomen op 40 px breed, kleurpalet van de oude sprite ("dat was het enige aan de originele sprite dat ik zeer goed vond"), perspectief via licht en schaduw. Keurder GOED + Dragonfly Cave-eindkeuring. Jordi: "Akkoord".
- `kolibrie_pre/af/` vervangen (oud in `af/oud_voor_gemini/`), overzichtsvel bijgewerkt, les in `GEMINI.md`.
- Soulibri: Gemini-prompt v1 voor de opknapronde klaargezet (`kolibrie/gemini/PROMPT.md`).

### [v0.0.538] - Soulibri opnieuw via Gemini: frame 1 en 2 af
- Jordi: "mag nog wat meer een typische kolibrie pose, maar behoud de kleuren en design". Gemini r1 bijna goed; snavel met eigen pixels +2 verlengd ("+2 is perfect"); te breed voor 64×64 → staart via bijsturing laten krullen (r4, 63×53).
- Gemini r3 (andere pose) wordt frame 2 ("niet erg overigens, want we hebben nu een frame 2"); op dezelfde schaal gebracht (×0,76), Jordi's eigen vleugellijn (21 px) subtiel afgewerkt (variant a: "nee A, want bij B is een stuk staart verdwenen").
- `kolibrie/af/`: frame 1, frame 2, `anim_front.png`, palet en `soulibri_uit_de_bal.gif` (bal → groeien volgens sAffineAnim_Battler_Emerge → frame 2 + ANIM_V_SLIDE). Oud in `af/oud_voor_gemini/`. Jordi: "uitstekend, frame 1 en 2 zijn klaar".

### [v0.0.539] - Vuurwerklijn: vuurpijl als rode draad
- IDEEEN.md → Vuurwerk: Jordi's oplossing (19 nov): de vuurpijl komt in elke fase terug, wat eruit komt verschilt per fase; fase 3 = de vuurwerkslang; fase 1 = rechtopstaande vuurpijl met vuur uit de onderkant dat eromheen krult (wat precies nog open); fase 2 nog open.
- IDEEEN.md → Vuurwerk: idee fase 2 (Jordi, open): de Pokémon houdt zelf de vuurpijl vast, als een wapen of zoiets.
- IDEEEN.md → Vuurwerk: besloten dat het wezen in alle drie de fases uit de pijl komt; vijf voorstellen voor het krullende vuur van fase 1 (open). Fase 2: komt uit de pijl én houdt hem vast. Fase 1 moet cute zijn. Fase 1: armpjes die zich aan de pijl vastklampen, gezichtje erbovenuit; dier open. Krullen als motief in alle drie de fases. Fase 1: armen krullen eerst om de pijl, daaronder pas de handen. Dier: salamander/gekko; alleen het bovenlijf zichtbaar. "De rest komt niet uit de vuurpijl." Alleen een bovenlijf; salamander én gekko proberen.
- Gemini-prompt fase 1 vuurwerklijn: `docs/concept/sprites/vuurwerk_fase1/gemini/PROMPT.md` (A salamander, B gekko; besluiten letterlijk, lezing Claude apart).
- Vuurwerk fase 1 r1 (Gemini A/B) opgeslagen in `docs/concept/sprites/vuurwerk_fase1/r1/`; Jordi: Charmander-kop, lijf niet zichtbaar uit de pijl, armen geen extra ronde. Prompt v2 (vuursalamander/wimpergekko, zonder bijlage (Jordi), vlam uit mondstuk = lijf, armen een volle ronde om de huls).
- Vuurwerk fase 1 r2 opgeslagen (`r2/`); Jordi: kleuren prima, armen krullen niet, komt niet uit de pijl. Prompt v3: lijf recht omhoog, de armen zijn de krullen, één vlam uit het mondstuk = het wezen.
- Vuurwerk fase 1 r3 opgeslagen (`r3/`); Jordi: "het wordt er niet beter op", "flinke stap achteruit".
- Vuurwerk fase 1: vormschets (`schets/vormschets.png`, script ernaast) als bijlage + prompt v4 (v2 als basis, opbouw uit de schets, alleen de armen krullen).
- Vuurwerk fase 1 r4 (met vormschets) opgeslagen (`r4/`); Jordi: hoofd te hoog, armen nog steeds niet goed, komt nog steeds niet uit de vuurpijl.
- Vuurwerk fase 1 prompt v5: opnieuw opgebouwd vanuit het beeld (geest uit een wonderlamp, lamp = vuurpijl), armen als kapperspaalstreep, kop vlak boven de punt, korter; analyse waarom v1–v4 misgingen in het bestand.
- Vuurwerk fase 1 r5 (prompt v5) opgeslagen (`r5/`); Jordi: "geen idee wat dit is". Wel: "de designs vind ik echt prima, mooi kleur gebruik, prima gezicht, alleen dezelfde 2 dingen gaan telkens fout".
- Vuurwerk fase 1: Jordi: "ze krullen nog nergens echt goed", samenstellen vervalt; nieuwe opbouw van Jordi (vuur maakt het dier, 2 armen 2 keer om de pijl, handen pakken hem bovenin, hoofd daar vlak bij) → prompt v6.
- Vuurwerk fase 1 r6 opgeslagen; Jordi: lukt niet. Prompt v7: alleen pijl + vuur dat onderuit komt en omhoog om de pijl krult (asset voor asset).
- Vuurwerk fase 1 r7 (alleen pijl + vuur) opgeslagen: eerste keer dat het vuur echt om de pijl krult.
- Vuurwerk fase 1 prompt v8: r7 als bijlage + kop (r5) met zichtbare handjes bovenin, korte bocht onderaan; Jordi: de sliert mag het lijf zijn "zolang de handen maar zichtbaar eruit komen".
- Vuurwerk fase 1 r8 opgeslagen (axolotl; Jordi: "dat vind ik prima"); prompt v9: punt van de pijl terug, kop opzij.
- Vuurwerk fase 1 r9 opgeslagen (Jordi: "geweldige pose"); prompt v10: handen uit de golvende krul, staart sluit aan op het vuur uit de pijl. Sterretjes rondom mogen weg (Jordi; Claude wist ze zelf).

### [v0.0.540] - Vuurwerklijn fase 1: frontsprite af
- `docs/concept/sprites/vuurwerk_fase1/af/vuurwerk_fase1.png` (+ `_8x.png`): vuuraxolotl (Fire/Fairy) waarvan het vuurlijf uit de onderkant van een rechtopstaande vuurpijl komt en eromheen krult; handjes pakken de pijl onder de punt, kop opzij. Model = Gemini r10 (stap voor stap via bijlagen opgebouwd), sprieten uit Gemini r11, 29×62 px (vorm als Sentret).
- Rondes r1–r15 in `sprite/`: krullen op de kop weg (r10 B), sprieten/kieuwen erbij, vlamtongetjes en kleurverloop (B), palet van fase 3 als motief en strepen doorgetrokken tot onder de punt (r14, Jordi: "r14 is top"), eindkeuring Dragonfly Cave verwerkt (r15).
- Op het overzichtsvel (`showcase/frontsprites_af.png`, werknaam "Vuurwerk-axolotl", naam open). Alle uitspraken van Jordi in `vuurwerk_fase1/SPEC.md`.
- Lessen in `docs/lessen/GEMINI.md`: lange armen om een voorwerp tekent Gemini niet; asset voor asset met bijlagen werkt; "leest niet" is geen tekenopdracht; Gemini voegt goed iets toe aan een eigen sprite maar poetst slecht op.

### [v0.0.541] - Nocticue opknappen: Gemini-prompt
- Nocticue (nachtaap fase 1) in de opknapronde via Gemini. Jordi: "ik ben echt fan van het design, dus het is puur de pose. De cuteness moet niet weg" · "ook de positie van zijn armen" · "dus puur de hoek".
- Prompt v1 + bijlage (huidige sprite 8×) in `docs/concept/sprites/nachtaap/gemini/`; alleen de hoek (lijf en armen) naar driekwart links, design/kleuren/schattigheid bevroren.

### [v0.0.542] - Nocticue opgepoetst: driekwart via Gemini
- Nocticue (nachtaap fase 1) heeft een nieuwe frontsprite: `docs/concept/sprites/nachtaap/af/nachtaap.png` (oud in `af/oud_voor_gemini/`, voor/na in `af/voor_na_8x.png`). Jordi: "ik ben echt fan van het design, dus het is puur de pose. De cuteness moet niet weg" · "dus puur de hoek".
- Gemini: 6 rondes (`nachtaap/gemini/PROMPT.md`); r4 gekozen, met Teddiursa als hoekvoorbeeld. r5 (molliger lijf) en r6 (streep tussen de ogen) mislukten.
- Sprite (`nachtaap/sprite_r4/`): natief raster van r4 1-op-1 overgenomen (37×36, even groot als de oude sprite), palet van de oude sprite, Gen 3-volume; streep tussen de ogen smaller in twee tinten met crème rand om het linkeroog (Jordi's keuze om dat in de sprite-fase te doen). Keurder PASS, daarna Dragonfly Cave-eindronde (licht op armen/voet, kooilijnen romp, staartkrul, verre oog, wangschaduw) en Jordi's punten: oogrand onder het linkeroog, zonder hoekpixel. Jordi: "nice".
- Overzichtsvel bijgewerkt; Nocticue in de opknapronde af.

### [v0.0.543] - Overzichtsvel: pitahaya-draak fase 3 erbij
- `docs/concept/sprites/showcase/frontsprites_af.png` (+ `maak_vel.py`): pitahaya-draak fase 3 (`pitahaya_draak_fase3/af/`, Grass/Dragon) toegevoegd naast fase 1 en 2; daarmee staat de hele lijn op het vel.

### [v0.0.544] - Opknapronde: Palpaca-prompt
- `docs/concept/sprites/alpaca/gemini/PROMPT.md` + bijlage (huidige sprite 8×): Gemini-prompt v1 om Palpaca op te knappen. Design blijft, pose wordt een echte alpacagang (telgang: poten aan dezelfde kant tegelijk, anders dan het diagonale draven van een paard), driekwart hoek, gezicht dat bij die hoek klopt.
- `OPKNAPRONDE_GEMINI.md`: tweede ronde met Jordi's woorden (netter maken, geen designwijziging; Palpaca; spooktrein fase 3).

### [v0.0.545] - Palpaca opgepoetst: telgang en driekwart
- Palpaca (alpaca, Fighting-starter fase 1) heeft een nieuwe frontsprite: `docs/concept/sprites/alpaca/af/palpaca.png` (+ `_8x`, `normal.pal`; oud in `af/oud_voor_gemini/`). Jordi: "palpaca heeft bijv nog steeds een beetje een gek aangezicht" · "de sprite moet zijn zoals een alpaca in het echt loopt" · "Het design moet zo blijven alleen de pose moet natuurlijker, de hoek moet natuurlijker, hij moet netter" · "hij moet een cute starter zijn".
- Gemini (`alpaca/gemini/PROMPT.md`, 11 rondes): r4 gaf ontwerp, gezicht en geheven handschoen, maar een paardengang; vijf pogingen om de achterpoten om te wisselen mislukten; een foto van een lopende alpaca als bijlage (r10) gaf de telgang; achterpoten van r10 ruw in r4 geplakt en Gemini liet de naad gladmaken (r11 = model, `alpaca/model/model.png`).
- Sprite (`alpaca/sprite/r1–r6`): verkleining van het model, daarna kleur/schaduw; Jordi's punten (snuit, oren, staartaanzet, oog, haardos, verre oog, schaduw achterpoot); kleuren en binnenlijnen uit het model i.p.v. de oude sprite (r4); Dragonfly Cave-eindronde met torso-perspectief en losse pixel weg (r5). r6 (rondere romp-omtrek) afgewezen: "r5 is beter".
- Overzichtsvel bijgewerkt.

### [v0.0.546] - Coathief opgepoetst: echte driekwart en Gen 3-kleur
- Opknapronde via Gemini: Coathief stond bijna zijwaarts. Prompt met alleen de huidige sprite als bijlage (`coathief/gemini/PROMPT.md`); Gemini r1 gekozen als nieuw model ("eigenlijk is die heel goed he"; klauwen zoals Gemini ze tekende).
- Sprite = Gemini's eigen pixelraster (natief pitch 8 → 2×2, 52×62, `coathief/sprite/reduce.py`), vorm bevroren. In de sprite: oog rood (oude kleuren), oren zwart (bivakmuts), kop koel antraciet, lijf warm roodbruin.
- Rondes r1–r7: maker + vier keuringen (trouw/techniek, Dragonfly Cave/Gen 3, controle, lijfvolume). Na Jordi's opmerking "die is wel erg effen 2 kleuren" kreeg het lijf volume: ronde schouder en dij met sikkelschaduw, 4e hooglichttint, gekartelde vachtgrenzen. 15 kleuren.
- `coathief/af/coathief.png` = r7; oude sprite in `coathief/af/oud_voor_gemini/`. Overzichtsvel bijgewerkt.
- Lessen: opknappen met alleen de huidige sprite als bijlage (GEMINI.md); keurders toetsen eerst volume, dan regels (SPRITE_KERN.md).

### [v0.0.547] - Llamauler opknappen: Gemini-prompt
- Llamauler (lama fase 2) toegevoegd aan de opknapronde via Gemini. Jordi: "erg plat, niet helemaal goed in verhouding, niet goed aangekleed, handschoenen kunnen beter en de kop is net niet llama genoeg"; MMA-handschoenen blijven ("hij wisselt juist van vechtstijl").
- Prompt v1 + bijlagen (oude sprite 8×, lamafoto voor de pose, MMA-handschoenen): `docs/concept/sprites/lama/fase2/gemini/`.

### [v0.0.548] - Gemini: geen extra referentiefoto's
- Llamauler prompt v2 (`docs/concept/sprites/lama/fase2/gemini/PROMPT.md`); ronde 1 en de les "opknappen = eerst de hele SPEC lezen" vastgelegd.
- Jordi: "gemini heeft echt een prima referentie kader dus die andere fotos zijn niet nodig" → vaste regel in `docs/lessen/GEMINI.md`.

### [v0.0.549] - Llamauler: nieuwe frontsprite (kandidaat na eindkeuring)
- Gemini-rondes r1–r15 (`docs/concept/sprites/lama/fase2/gemini/PROMPT.md`): fluffy lama met droog ooglid, kleed en halsband (r4); telgang via een gespiegelde loopfoto (r12); handschoenen van r3; samengesteld model `gemini/poten/model_v3.png`.
- Sprite (`docs/concept/sprites/lama/fase2/sprite/`): r3 met modeltonen (Palpaca-werkwijze), poten uit een Gemini-bewerking van de sprite op 16× (r15), poten rustig (r4b), consistente ramps en wolbogen (r5), kleed r4b + geleidelijke achterpoot (r6), Dragonfly Cave-eindkeuring (r7: 11 px + lichter hooglicht). Nog niet naar `af/`.
- Les: opknappen = eerst de hele SPEC lezen (`docs/lessen/GEMINI.md`).

### [v0.0.550] - Moonkey opgepoetst: driekwart via Gemini
- Moonkey (nachtaap fase 2) heeft een nieuwe frontsprite: `docs/concept/sprites/nachtaap_evo/af/nachtaap_evo.png` (oud in `af/oud_voor_gemini/`, voor/na in `af/voor_na_8x.png`). Jordi: "ook prima model en design, maar iets betere pose." · "driekwart hoek en iets meer kloppend qua perspectief".
- Gemini (`nachtaap_evo/gemini/PROMPT.md`): r1 met Persian als hoekvoorbeeld veranderde te veel aan het design ("zonder persian is het beter"); r2 zonder voorbeeld behield het design; r3 (verbeterprompt voeten in perspectief) gekozen.
- Sprite (`nachtaap_evo/sprite_r3/`): natief raster van r3 1-op-1 (58×54), oud palet, ogen uit de oude sprite, maan uit de oude sprite op de nieuwe kopvorm; Jordi: "misschien kunnen we de bovenkant van de halve maan iets inkorten en aan de rechterkant is die niet helemaal lekker rond" · "de maan moet symmetrisch zijn" → symmetrisch rond de as tussen de ogen, 2 px korter (B). Gen 3-volume, keurder PASS (30 px wissels), Dragonfly Cave-eindkeuring (17 px). Jordi: "uitstekend".
- Daarmee is de opknapronde via Gemini rond (Picapau, Picaraio, Soulibri, Hummlet, Nocticue, Moonkey). Overzichtsvel bijgewerkt.

### [v0.0.551] - Idee: Skinguin (Delibird-evolutie)
- `IDEEEN.md` → Delibird-evolutie: Skinguin, een pinguïn met ski's als voeten, rood/wit, een ski-/kerstmuts als hoofdvorm, en een pose alsof hij razendsnel van een piste afvliegt (Jordi, 19 nov). Achtergrond rockhopper, voorstel macaronipinguïn en open vragen erbij.

### [v0.0.552] - Skinguin: koningspinguïn-argument
- `IDEEEN.md` → Skinguin: Jordi's argument voor de koningspinguïn ("s-kinguin") erbij.

### [v0.0.553] - Skinguin: pose en hybride
- `IDEEEN.md` → Skinguin: pose (vleugels strak naar achter, ski's schuin naar voren, muts/hoofd naar achter) en het idee van een hybride koningspinguïn met een macaroni-kenmerk.

### [v0.0.554] - Skinguin: kuif
- `IDEEEN.md` → Skinguin: kuif "delibird stijl" en Jordi's opmerking over de L-vorm.
- L-vorm is een beschrijving van de pose, geen bezwaar (Jordi).

### [v0.0.555] - Skinguin: Gemini-startprompt
- Zak verdwijnt (Jordi). Startprompt r1 in `docs/concept/sprites/skinguin/gemini/PROMPT.md` met de Delibird-sprite als bijlage (`bijlage_delibird.png`); foto van een koningspinguïn zoekt Jordi erbij.

### [v0.0.556] - Skinguin: snavel en wenkbrauwen van de macaroni
- Prompt bijgewerkt: snavel en wenkbrauwen in de vorm van de macaronipinguïn, in Delibirds artstijl (Jordi).
- Prompt: hij staat niet op ski's, zijn voeten hebben een skivorm (Jordi).
- Prompt zonder bijlagen (Jordi).

### [v0.0.557] - Skinguin: Gemini r1 en prompt v2
- r1 (`skinguin/gemini/r1.png`): zwart-witte pinguïn met losse muts en losse ski's. Jordi: rood/wit zoals Delibird, snavel en ski's Delibird-geel, wenkbrauwen wit, muts onderdeel van het rode lijf met witte buik, verder voorover leunen. Nieuwe startprompt `PROMPT_v2.md` (nieuw gesprek).
- Prompt v2: "de pinguin mag wat groter" (Jordi).

### [v0.0.558] - Skinguin: Gemini r2
- r2 (`skinguin/gemini/r2.png`): rood/wit, muts-hoofd, voorover. Jordi: "beter", lichaam iets langer (nu Delibird-formaat), poten echt ski's met uiteinden als tenen, "Verder ben ik wel tevreden". Bijstuurprompt `PROMPT_r3_bijsturen.md`.
- Bijstuurprompt: twee ski-voeten, r2 lijkt er maar één te hebben (Jordi).

### [v0.0.559] - Skinguin: Gemini r3
- r3 (`skinguin/gemini/r3.png`): langer lijf, twee ski-poten met tenen. Jordi: "ik vind deze echt tof, alleen hij gaat nog niet snel genoeg, ski's iets dichter bij elkaar en iets meer voorover leunend". Bijstuurprompt `PROMPT_r4_bijsturen.md`.

### [v0.0.560] - Skinguin: Gemini r4
- r4 (`skinguin/gemini/r4.png`). Jordi: "lichaamspose is nu goed, alleen bovenste lijn muts niet zo, poten zijn alleen verknald helaas".- Nieuw Gemini-gesprek (Jordi): `PROMPT_r5_nieuw_gesprek.md` met r4 + r3 als bijlage; poten van r3, muts zonder lange rechte bovenlijn.

### [v0.0.561] - Skinguin: model en type
- r5 (nieuw gesprek) afgekeurd ("nee dit is niks"). Model = r4 met de ski-voeten van r3 (schenen liggen in beide pixel-exact gelijk, dus naadloos vanaf y 700), gespiegeld naar links: `skinguin/model/model.png`. Bovenkant muts wordt bij het spritewerk gefixt.
- Type: Ice/Water (Jordi).

### [v0.0.562] - Skinguin: frontsprite r1 (A, B, B2)
- `skinguin/sprite_r1/`: model verkleind (natief raster pitch 10,24, 75 → 61 px door rijen/kolommen te schrappen), muts-bovenlijn gebogen (Jordi: "de muts is netjes"), herbelicht. Keurder: vorm PASS; 2 losse pixels gerepareerd.
- Varianten: A zoals het model; B (2 px opzij) gaf geen zichtbaar verschil (Jordi); B2: verre ski omlaag, tussenruimte gem. 4,4 → 2,4 px.

### [v0.0.563] - Skinguin af
- Jordi koos A ("b is alleen de achterkant die dichterbij is ... maar ik vind A wel prima"). `docs/concept/sprites/skinguin/af/skinguin.png` (+ `_8x`, `normal.pal`); op het overzichtsvel.

### [v0.0.564] - Skinguin: Dragonfly Cave-eindkeuring
- Jordi: "misschien schaduw/belijning/kleur check nog 1 keer". Eindkeuring: schaduw en belijning PASS; rood te weinig contrast. Palet rood index 3 → (168,32,48), index 4 → (224,64,56); 12 zwarte binnenlijnen in lichte staartveren → donkerrood; los grijs pixel weg; geel strookje onder linkerski, teennaden en pompon-schaduw. 24 px, vorm/muts/gezicht onaangeroerd. `af/` en overzichtsvel bijgewerkt.

### [v0.0.565] - Overzichtsvel: blobfish fase 2 erbij
- Blobfish fase 2 ("pudding", Water) staat nu op het overzichtsvel, naast fase 1 (Jordi: "die is helemaal af").

### [v0.0.566] - Spooktrein fase 3 opknappen: Gemini-prompt
- Jordi: "het hele model hetzelfde blijven, maar de afwerking mag wat mooier en minder slordig". Prompt + bijlage (huidige sprite 8×): `docs/concept/sprites/spooktrein_fase3/gemini/opknap/`.

### [v0.0.567] - Spooktrein fase 3: koeienvanger los via Gemini
- Opknap-r1 (hele sprite) gaf hetzelfde probleem ("de koeienvanger blijft lelijk"). Jordi koos: alleen de koeienvanger opnieuw ("heel lelijk afgewerkt, willekeurige lijnen etc"). Prompt + uitsnede: `spooktrein_fase3/gemini/opknap/PROMPT_koeienvanger.md`.

### [v0.0.568] - Spooktrein fase 3: opknappen geparkeerd
- Koeienvanger-prompt gaf de hele trein zonder geest (`gemini/opknap/r2_koeienvanger.png`). Jordi: "laat maar zitten voor nu, hier moeten we iets anders voor bedenken". Geparkeerd in `OPKNAPRONDE_GEMINI.md`; les in `GEMINI.md`.

### [v0.0.569] - Harpij-arend: frontsprite af
- Nieuwe soort volgens het Perrserker-idee: **regionale Rufflet (puur Flying, harpijkuiken) evolueert in de harpij-arend** (Steel/Flying); gewone Rufflet blijft Braviary. Steel zit in klauwen en snavel. Naam gepauzeerd (werknaam Harpiary). Alles in `docs/concept/sprites/harpij_braviary/SPEC.md`.
- Model: Gemini r6 (9 rondes, bronfoto van Jordi) + kuifveren door Claude getekend op het natieve raster (variant D + middelste veer J, `plak/`).
- Sprite: r1–r3 waren te veel getekend (801/1380 px afwijking van de kale reductie, Jordi: "Je gaat me toch niet vertellen dat ze opnieuw getekend zijn he?"); r4 opnieuw vanaf de kale reductie, daarna alleen pixel fixes. Jordi's keuzes: oog c, kuif B, snavel V2 met subtielere mond (naar Pidgeot), pootstrepen. Eindkeuring Dragonfly Cave: 4 pixelfixes.
- Af: `docs/concept/sprites/harpij_braviary/af/harpij.png` (+ `_8x.png`, `normal.pal`, `harpij.txt`); op het overzichtsvel.
- Les in `docs/lessen/GEMINI.md`: afwijkingsgetal van de maker is een stopsignaal.

### [v0.0.570] - Regionale Rufflet: SPEC en Gemini-startprompt
- `docs/concept/sprites/rufflet_regional/` (SPEC met Jordi's besluiten en de beschrijving van zijn inspiratiefoto; `gemini/PROMPT.md` r1 voor een nieuw gesprek).

### [v0.0.571] - Regionale Rufflet: frontsprite af
- Fase 1 van de harpij-lijn (puur Flying, harpijkuiken), naar Gemini r1 ("Ik vind deze heel tof, pose goed, lijkt op rufflet"). Exacte 2×-reductie van het natieve raster (33×46).
- Jordi's keuzes: groter grijs masker met Rufflets oog pixel voor pixel (r4A), Rufflets rode kuifveer korter (V3) met linkerrand opgeschoond en 2 bovenste rode pixels wit. Keurder BIJNA → PASS; eindkeuring Dragonfly Cave: 11 pixelfixes; verre (linker)vleugel één tint donkerder ("luister naar de gidsen").
- Af: `docs/concept/sprites/rufflet_regional/af/rufflet.png` (+ `_8x.png`, `normal.pal`); op het overzichtsvel. Rufflets originele sprite als referentie in `referenties/`. Naam open.

### [v0.0.572] - Ontwerpenlijst bijgewerkt
- Jordi (20 nov): "lopende lijnen zijn allemaal af" (vuurwerk fase 1–3, spooktrein fase 1–3, koningstiran-lijn met namen Kiskiddo → Princadee → Sunperor). Bestanden van vuurwerk fase 2 en spooktrein fase 1 staan nog niet in de repo.
- Geschrapt: regionale vogel die eindigt als condor ("We hebben een regionale vogel en hanan pacha wordt de enige condor"), Lanturn-evolutie.
- Af genoteerd: één pinguïn (Skinguin), Rotom-boombox (DJ Rotom).
- Nieuw: een Steel/Cosmic-lijn waarin één Pokémon een satelliet is.
- `TODO.md`: nieuwe sectie Ontwerpen met alles wat nog open staat.

### [v0.0.573] - Rock/Water-idee terug, twee ideeën geschrapt
- Rock/Water-lijn fontein ↔ gargoyle (Jordi, 16 nov) stond alleen op branch `ccr-02976dbb-9o96jp` (v0.0.433); nu in `IDEEEN.md` en `TODO.md`.
- Geschrapt (Jordi, 20 nov): brandweerhond-Growlithe ("niet zo'n goed idee"), opossum (verwerkt in Abra; ook opossum-Kangaskhan).
- Ook overgenomen van die branch: fontein/gargoyle-prompts geschrapt en "uitwerking nog niet forceren"; vicuña/guanaco alleen met een leuk idee (Jordi, 16 nov).

### [v0.0.574] - Onderwater-Oddish-lijn: start
- Besloten (Jordi, 20 nov): reuzenkokerworm; Oddish Water, Gloom en Vileplume Water/Fire; Oddish-lichamen en gelaat blijven, "niet veel uitmaakt wat je er bovenop zet"; Oddish wit als de koker met de rode pluim bovenop. `docs/concept/sprites/oddish_regional/SPEC.md`.
- Gemini-prompt fase 1: `docs/concept/sprites/oddish_regional/gemini/PROMPT_v1_fase1.md`.

### [v0.0.575] - Onderwater-Oddish-lijn geschrapt
- Gemini-rondes (20 nov): kokerworm-Oddish lukte (v5, kolonie r1); Gloom/Vileplume werden palette swaps (schoorsteen) of kwasten/taarten (kolonie). Jordi: "ja hier doen we een streep doorheen" (de hele lijn). Doorgestreept in `IDEEEN.md`, `POKEMON.md`, `TODO.md`; naslag `docs/concept/sprites/oddish_regional/`. Les in `GEMINI.md`.

### [v0.0.576] - Onderwater-Oddish-lijn weer open
- Jordi (20 nov): onderwateridee blijft; Vileplume = heetwaterbron omringd door zeeplanten/anemonen, Oddish anemonen/kelp/"wat dan ook", Gloom "iets van een bol"; geen partners in de sprite. Referenties: andermans regionale Vileplumes en de anemoon-fan-art in `docs/concept/sprites/oddish_regional/referenties/`.

### [v0.0.577] - Onderwater-Oddish: kelp-lijn en Oddish-frontsprite af
- Lijn (Jordi, 20 nov): Oddish = Galápagos-kelp (Water/Grass, turquoise, kelp-hechtvoetjes) → Gloom = gezonken, dieprood gelatineus lijf met lavabrok, verschroeide kelp en gloeiend kwijl (Water/Fire) → Vileplume = levende heetwaterbron met vijf anemonen, wit lijf op steltpoten (Water/Fire). Modellen bevroren in `docs/concept/sprites/oddish_regional/referenties/`.
- Oddish-frontsprite af: model verkleind (maker), 7 px keurderreparaties, gezicht 1-op-1 van de game-Oddish met schaduwlijn boven de mond (Jordi), kelp subtiel amber met golvende rand (Jordi: "Akkoord, maar houd het subtiel"); r6 (middelste blad) verworpen; Dragonfly Cave-eindkeuring PASS. `oddish_regional/af/`, op het overzichtsvel.
- Sessieprompts voor de Gloom- en Vileplume-sprites: `oddish_regional/SESSIE_PROMPTS_gloom_vileplume.md`.

### [v0.0.578] - Onderwater-Gloom: frontsprite kandidaat
- Frontsprite van de regionale Gloom (Water/Fire) naar het bevroren Gemini-model `referenties/gemini_gekozen_gloom.png`: `docs/concept/sprites/oddish_regional/gloom_sprite/r2/gloom_r2.png` (+ `gloom_r2_8x.png`). Natief raster van het model teruggehaald (pitch 6,83 px, 149×149), oppervlakgewogen verkleind ×0,412 tot 43×42 px (1177 px), onderkant op y52 zoals de Gloom in de game; 15 kleuren incl. transparant.
- Gloeiende delen (kieren, kwijl/mond, kelppunten) in een eigen fel oranje-geel uit het model (204,74,40 / 244,124,48 / 252,184,80); gloed en dunne mondlijnen winnen in de reductie, dus op de gemeten modelplekken.
- r1 maker (161 px afwijkend van de kale reductie: buitenlijn, ontkorrelen, gloed, 5 px hooglicht); keurder BIJNA → r2 = 13 pixelwissels (selout aan de lichtkant links, hooglicht van de kelpschaduw af, kelpspleet rechts, vinnetje links iets lichter). Wacht op Jordi.

### [v0.0.579] - Onderwater-Gloom: frontsprite r3
- Jordi over r2: "best netjes al, in het hoofd mag je wat meer kleurtinten/schaduw gebruiken voor de lava, voor de rest is het alleen afwerking". r3 (`gloom_sprite/r3/gloom_r3.png` + `_8x`): kieren per pixel op de modelgloed getint (dieprood randen, oranje, geel op de kruisingen), schaduwkant van de brok één tint donkerder met nieuwe tint sintel (150,40,32); 16 kleuren incl. transparant. Afwerking: mondring rechts bordeaux i.p.v. zwart, los vlekje in het linkervinnetje weg (34 px t.o.v. r2).
- Jordi over r3: "ja fenomenaal werk wat betreft die lava" (lava bevroren). Eindkeuring: PASS, geen moeten.

### [v0.0.580] - Onderwater-Gloom: frontsprite r4 (volume lijf)
- Jordi: "ja graag wat meer bolling, schaduw, tinten etc, doe dat in een eindkeuring". Eindkeurder (studie Ditto/Gulpin/Grimer/Gloom op 8×) zette 133 tintwissels binnen lijf en vinnen: lichte bolling linksboven, schaduwsikkel rechts die naar onder breder wordt, diepe sikkel tegen de rand en onder de rechtervin, eigen lobben met hooglichtje in de voet; lijf-licht (index 8) (198,108,116) → (204,116,120). Diff 0 in lavabrok, gloed, ogen, kelp, zwart en silhouet (`gloom_sprite/r4/bewijs.py`). `gloom_sprite/r4/gloom_r4.png` + `_8x`.
- Jordi: "commit en push naar main" → frontsprite af: `docs/concept/sprites/oddish_regional/gloom_sprite/af/gloom.png` (+ `gloom_8x.png`).

### [v0.0.581] - Oricorio: drie nieuwe dansen, studie + Gemini-prompts
- Snelle studie van de vier bestaande Oricorio-vormen (vaste kern: zangvogellijf, roze snavel/poten, slaperig oog; de veren zijn het kostuum; eigen kuif, één kleurfamilie, pose = dansbeweging): `docs/concept/sprites/oricorio_dansen/STUDIE.md` + `bestaande_vormen.png`.
- Drie Gemini-startprompts (samba Grass, tango Dark, cumbia Water) in `oricorio_dansen/gemini/`.

### [v0.0.582] - Oricorio-dansen: hoofdkleur = typekleur
- Jordi: hoofdkleur is de kleur die je het meest met het type associeert. Prompts aangescherpt: samba vooral groen, tango vooral zwart, cumbia vooral blauw (rest als accent).

### [v0.0.583] - Oricorio-dansen: prompts r2 (oog)
- r1 (samba, tango, cumbia) gaf 3× een spleetoog met wit; Oricorio niet herkenbaar genoeg. Prompts r2 beschrijven het echte oog (zwart ovaal, wit glimpje, dikke ooglidlijn, geen wit eromheen) met `oricorio_dansen/koppen.png` als tweede bijlage. Les in GEMINI.md.

### [v0.0.584] - Oricorio-dansen: r2 beoordeeld, samba/tango r3
- Cumbia r2 kan door naar de sprite. Samba en tango: nieuwe prompts zonder bijlagen (samba: minder, grotere veren, kop vrij; tango: hoed als verenkuif, klein rond lijf, echte tangopose).

### [v0.0.585] - Oricorio samba: prompt r4
- Samba r3 miste de pauwachtige tooi (Jordi); r4 vraagt alleen die tooi terug als grote waaier achter het lijf.

### [v0.0.586] - Oricorio tango: prompt r4
- Tango r3 bleef een kraai met hoed en mes (Jordi: "tango moet wat gracieuzer"). r4 zonder de woorden hat/knife, slanker, staart als split tangojurk, sierlijke pose. Les in GEMINI.md.

### [v0.0.587] - Oricorio samba: prompt r5
- Oog = het blije Pom-Pom-oog (wijd open, geen ooglid); lijf rechtop als een persoon (verticaal ei-lijf) zoals alle Oricorio-vormen. Jordi: slaperig oog en lijfvorm niet Oricorio.

### [v0.0.588] - Oricorio: samba r6, tango r5
- Samba r6: lange puntige bladveren, kleinere en donkerdere waaier. Tango r5: gracieuze vrouwelijke danseres (Jordi) met tangojurk en strakke knot; rechtop lijf en blij oog van samba r5.

### [v0.0.589] - Oricorio cumbia: frontsprite af
- Oricorio Cumbia (Water/Flying) af in `docs/concept/sprites/oricorio_dansen/cumbia/af/` (r6): Gemini-model r2 overgenomen, lichtblauw "midden" (Jordi), oog en snavel van Pom-Pom, poten van Pa'u; eindkeuring PASS na kleur/lijnreparaties (volume kop/lijf, minder zwarte binnenlijnen, rokrand, onderste ruche). Op het overzichtsvel.

### [v0.0.590] - Oricorio tango: prompt r6
- Jordi stelde een nieuw Gemini-ontwerp voor ("hoef je minder te gokken"). r6: dunne Oricorio-pootjes die onder de jurk uitkomen, geen split, onregelmatige rode franjezoom.

### [v0.0.591] - Oricorio tango: prompt r7
- r6 beter qua lengte en pootjes, maar de pose leest minder als tango. r7 verandert alleen de vleugels: nabije vleugel hoog op schouderhoogte (tango-omhelzing), verre vleugel laag naar achteren.

### [v0.0.592] - Oricorio: tango-maker op model r7, samba prompt r7
- Tango: maker gestart op Gemini r7 (oog/snavel Pom-Pom, Oricorio-voeten, rode franje). Samba: sprite r1 blijft de beste (r2 hertekend, r3 alleen herkleurd); nieuwe Gemini-prompt r7 met 7 grote gladde veren (om en om geel), losse lichtere kuif, vleugels als één vorm.

### [v0.0.593] - Oricorio samba: prompt r8 (danseres)
- Naar Jordi's inspiratie (samba-danseres): tooi van pluimen op het hoofd, vleugels als zijvleugels, geen overlap tussen tooi, vleugels en lijf.

### [v0.0.594] - Oricorio samba: prompt r9
- r8 niet herkenbaar als samba (Jordi). r9: grote tweelaagse tooi met gouden middenstuk, gouden borst- en heupband met kwastjes, zijvleugels met geel en wat blauw, samba no pé.

### [v0.0.595] - Oricorio samba: prompt r10 (laatste)
- r9 al beter (Jordi). r10: tooi met ±9 grote pluimen en 5 brede gele binnenveren, effen borstband, opgetild been zichtbaar vóór het lijf, vleugels asymmetrisch (nabije hoog, verre laag).

### [v0.0.596] - Oricorio tango: frontsprite af
- Oricorio Tango (Dark/Flying) af in `docs/concept/sprites/oricorio_dansen/tango/af/` (r9 op Gemini-model r7): sierlijke danseres met strakke knot, V-hals en rode franjezoom; Pom-Pom-oog en -snavel, Baile-voeten; kleur afgestemd op de game (Jordi: "het model is qua kleur niet leidend"); eindkeuring PASS na rondes op schaduw/tinten (vleugelbelichting, jurkplooi, torsovolume, open randen). Op het overzichtsvel.
- Samba: model Gemini r10 (tooi op het hoofd en zijvleugels zoals een sambadanseres, geen overlap); sprite r4 gemaakt, afwerking volgt.
### [v0.0.581] - Vlieglijn: start fruitvlieg
- Nieuwe lijn fruitvlieg → huisvlieg → mug (Jordi, 20 nov); mug blijft Poison/Electric, typen fase 1–2 open. SPEC en Gemini-startprompt fase 1 in `docs/concept/sprites/vlieglijn_fase1/`.
- Fruitvlieg Gemini r1 bewaard; Jordi: "dit is net beedrill".
- Fruitvlieg r1: Jordi denkt na over richting en kleuren.
- Fruitvlieg: prompt r2 (plat naar achteren gevouwen vleugels, amber, paarse ogen, poten als stroomkabels).
- Fruitvlieg r2 bewaard; Jordi twijfelt of fruitvlieg en huisvlieg genoeg verschillen.
- Vlieglijn wordt 2 fases: vlieg → mug (fruitvlieg en horzel vervallen); poten als stroomkabels blijven.
- Vlieg: prompt r3 (LED-ogen met blije paarse expressie, amber + zwart, stroomkabelpoten).
- Vlieg r3 bewaard met Jordi's feedback.
- Vlieg: prompt r4 (glad lijf, zwart + zwart-geel achterlijf, dikkere poten, ^ ^-ogen).
- Vlieg: r4 bewaard; prompt r5 (grijze kop, twee LED-oogschermen zonder mond, grijs achterlijf met zwarte vlekken, lichtere vleugels).
- Vlieg: Bug/Electric, robotischer; r5 bewaard, prompt r6.
- Vlieg: prompt r7 (mechanischer achterlijf, scherpere vleugels, kabelpoten naar Xurkitree).
- Vlieg: r7 bewaard ("nu begint het op een pokemon te lijken"); prompt r8 (boller achterlijf).
- Vlieg: model samengesteld (r8 + strepen van r7) in `vlieglijn_fase1/model/`.
- Vlieg: sprite r3–r5 (50 px, maker + keurder); poten blijven fout → Gemini-ronde r9 voor de poten (prompt + bijlage).
- Vlieg: sprite r6–r10 (poten via Gemini r9 + krabbel Jordi, eindkeuring r9 + reparaties) → kandidaat `vlieglijn_fase1/sprite_r10/`.

### [v0.0.582] - Robotvlieg (vlieglijn fase 1): frontsprite af
- Frontsprite af: `docs/concept/sprites/vlieglijn_fase1/af/vlieg.png` (+ 8×, `normal.pal`), Bug/Electric, 50 px breed; op het overzichtsvel (`showcase/frontsprites_af.png`) als "Robotvlieg". Lijn: vlieg → mug (2 fases), evolutie rond lv 30; mug (Poison/Electric) nog te doen. Naam open.
- Ontwerp: Gemini r1–r8 (fruitvlieg → huisvlieg → robotisch; LED-vizier met blije paarse ^, stroomkabelpoten naar Xurkitree: ronde kabel met glans, witte ringen, twee koperdraadjes als klauwtjes); model = r8 + strepen van r7.
- Sprite: r1–r2 op 42 px (te klein: kop en kabels gingen verloren), r3–r5 op 50 px; poten via Gemini r9 (alleen een extra achterpoot) en Jordi's krabbels; buis onder het achterlijf weg, voorpoten naar achteren, LED-ogen O2, ringen A, randbelichting onderkant borststuk (P1), lichte vleugellijn (L12), keuringen en Dragonfly Cave-eindronde; r24 = rechte lijnen gebroken + kleurronde. Alle rondes en Jordi letterlijk in `vlieglijn_fase1/SPEC.md`.

### [v0.0.583] - Overzichtsvel frontsprites in drie categorieën
- `docs/concept/sprites/showcase/maak_vel.py` deelt het vel nu in (Jordi, 21 nov): **New** (40, volledig originele designs, lijnen bij elkaar op volgorde), **Evolutions of existing Pokémon** (4: Hitmongroove (Hitmontop), Krassault (Octillery), Shuppetto (Banette), Skinguin (Delibird)), **Regional forms / convergent Pokémon** (9: Silicobra-lijn, Abra-lijn, Dustly-lijn, DJ Rotom). Rufflet en Harpiary komen in de derde sectie zodra ze af zijn. Lange namen krijgen automatisch een kleiner lettertype.
- Ontbrekende designs van andere branches op het vel gezet (sectie Regional forms / convergent, nu 14): regionale Rufflet en "Harpiary" (`claude/fervent-dijkstra-lvtc7o`), regionale Oddish en Gloom (idem) en Vileplume (`claude/great-maxwell-bgon7h`); hun `af/`-mappen zijn naar deze branch gehaald.
- Spooktrein fase 1 (`spooktrein_fase1/af/`, van `claude/cool-lovelace-5vjif4`, Steel; Jordi 21 nov: "die is allang goedgekeurd") op het vel en in de stand van zaken.
- Werknaam: spooktrein fase 2 heet **Wagogogon** (Jordi, 21 nov); op het vel, in POKEMON.md en CLAUDE.md.
- Llamauler: opgeknapte sprite r7 (19 nov) naar `lama/fase2/af/` (Jordi, 21 nov: "r7 akkoord, zet maar op het vel"); oude in `af/oud_voor_gemini/`; op het vel.
- Sessieprompt voor de mug (vlieglijn fase 2) in `docs/concept/sprites/vlieglijn_fase2/SESSIE_PROMPT.md`.
- Werknamen (Jordi, 21 nov): Flytron, Purrpillar, Globsnail, Clionice, Cryomet, Mosaguar, Axolaunch, Pyrowyrm, Pitaling; op het vel en in POKEMON.md.
- Werknamen (Jordi, 21 nov): **Rowmate** (mate-kano) en **Tejuice** (pitahaya-draak fase 2); overige namen gepauzeerd (voorstellen in POKEMON.md).

### [v0.0.584] - Merge naar main
- Branch `claude/peaceful-cori-756ovj` (vlieglijn, overzichtsvel in drie categorieën, werknamen 21 nov, Llamauler r7) samengevoegd met `main`; eigen changelogsecties hernummerd naar 581–583. Regionale Vileplume (`oddish_regional/vileplume_sprite/af/`, van `claude/great-maxwell-bgon7h`) staat daarmee ook in main.

### [v0.0.585] - Regionale Vileplume (onderwater-Oddish-lijn, Water/Fire): frontsprite af
- Naar het bevroren Gemini-model (`referenties/gemini_gekozen_vileplume.png`): wit lijfje op twee steltpoten, vijf rode anemonen rond een gloeiende krater. 19 rondes in `docs/concept/sprites/oddish_regional/vileplume_sprite/` (r1–r19), af in `vileplume_sprite/af/vileplume_regional.png` (+ 8×).
- Afwijkingen van het model op Jordi's woord: tentakels geklonterd (optie A); gezicht = ogen en mond van de Vileplume uit de game, ogen net onder de kroon, geel met tinten, lachmondje; middelste anemoon bovenaan naar links (gaatje dicht); voorste twee anemonen uit r3 met modelomtrek; mondjes alle vijf gelijk; poten per rij uit het natieve model.
- Keuring poten (r18 FAIL nipt → r19), eindkeuring r19 PASS (`r19/EINDKEURING.md`; 3 optionele pixelreparaties niet uitgevoerd om goedgekeurde delen niet te raken). Figuur x2–60, y1–62, 16 kleuren.

### [v0.0.586] - Regionale Vileplume: pootreparatie uit de eindkeuring
- Jordi: "poten na, de rest voor". In `af/vileplume_regional.png` is de linkerrand van beide poten nu gelijk (licht tot halverwege, donker eronder; 6 px). Arm- en inkepingsreparaties niet uitgevoerd.
### [v0.0.587] - Onweerswolk-Swablu-lijn: idee vastgelegd
- Jordi: "Onweerswolk regional forms van de Swablu lijn". Idee en open voorstellen in `docs/concept/IDEEEN.md` → "Onweerswolk-Swablu-lijn".

### [v0.0.588] - Onweerswolk-Swablu-lijn: eerste besluiten
- Jordi: Altaria Electric/Dragon, geen Zuid-Amerikaanse link, Alola-aanpak (anders maar herkenbaar), Swablu in een pose zoals zijn bijlage maar wakker, Altaria in een woeste donderwolk met blauwe statische schokken. Citaten in `IDEEEN.md`.

### [v0.0.589] - Onweerswolk-Swablu-lijn: wolken, kleur en type
- Jordi koos: Swablu Electric/Flying, lijfkleur A (dieper blauw, leigrijze wolk), nieuwsgierige Swablu, static vonkjes in en op de wolk. Wolkvoorstellen (cumulus congestus / cumulonimbus met aambeeld) in `IDEEEN.md`.

### [v0.0.590] - Onweerswolk-Swablu: voelsprieten
- Jordi: "bij swablu kan je de voelsprieten in gele vonkvorm maken" (`IDEEEN.md`).

### [v0.0.591] - Onweerswolk-Swablu-lijn: Gemini-prompts r1
- Jordi: "en shelf cloud akkoord", "maak maar prompts". Prompts Swablu en Altaria in `docs/concept/sprites/swablu_regional/gemini/PROMPTS.md`; Jordi's bijlage in `referenties/`.

### [v0.0.592] - Onweerswolk-Swablu-lijn: Gemini r1, Altaria-prompt r2
- Swablu r1: Jordi "ziet er al goed uit". Altaria r1 nog niet: moet in de wolk zitten, kleur en static richting fan art. Rondes, referentie en prompt r2 in `docs/concept/sprites/swablu_regional/`.

### [v0.0.593] - Onweerswolk-Swablu: frontsprite r1
- Jordi over Swablu Gemini r1: "ik vind bij swablu de issues geen issue, ga maar bouwen". Model bevroren (`swablu_regional/model/`), SPEC. Maker r1: natief raster (cel 4,27 px) → reductie 0,42×, figuur 38×34 (864 px, game-Swablu 785 px), 113 px technisch opgeschoond t.o.v. de kale reductie, niets bijgetekend (`sprite_r1/NOTITIES.md`).

### [v0.0.594] - Altaria: Gemini r3 en combinatie A
- Jordi koos A: wolk en static van r2, kop/hals/kuif van r3 erin geplakt (zelfde raster, elders pixelgelijk; `swablu_regional/gemini/plak_r2r3.py` → `altaria_A_r2wolk_r3kop.png`).

### [v0.0.595] - Onweerswolk-Altaria: model bevroren
- Jordi: "ja, dit is het model voor Altaria". Model + SPEC in `swablu_regional/altaria/`.

### [v0.0.596] - Onweerswolk-Swablu: frontsprite r2 (minder blurry)
- Jordi over r1: "swablu is nog wat blurry". Oorzaak: gemiddelde modeltint per pixel gaf middentinten; r2 laat de modelband per pixel winnen (meerderheid), palet in stappen ±30–40, 20 px naden op modelplekken, 3 px hooglicht kop, vonken feller. Silhouet gelijk aan r1 (`sprite_r2/NOTITIES.md`).

### [v0.0.597] - Onweerswolk-Swablu: frontsprite r3 (kleur, lijn, schaduw)
- Jordi over r2: "hoofd is nog steeds blurry, evenals de belijning van de bovenste donkere wolk en de voelsprieten, maar je hoeft alleen nog maar kleur, belijning, schaduw te fixen". r3: 59 px (kop 29, wolklijnen 15, sprieten 6, vonken 9), silhouet gelijk (`sprite_r3/NOTITIES.md`).

### [v0.0.598] - Onweerswolk-Altaria: frontsprite r1
- 1/3-reductie van het model (natief raster 5,12 px), 1820 px (game-Altaria 1778), 277 px technisch opgeschoond (`altaria/sprite_r1/NOTITIES.md`). Claude: lijnen te hard/zwart (Jordi-feedback Swablu r3 geldt ook hier), gezicht leest slecht, static te fel → r2.

### [v0.0.599] - Onweerswolk-Swablu r4; Altaria kopmeting
- Jordi over Swablu r3: "nee de lijnen zijn veel te hard nu ... De belijning moet juist zachter en niet zwart. Kijk desnoods naar de snavel van de echte swablu". r4: zwart → gekleurde selout (75 px; zwart alleen oog en buitenkant onderwolk), snavel belijnd als de echte Swablu (open bovenkant), tussentinten (`sprite_r4/NOTITIES.md`).
- Altaria: Jordi vroeg de kop te meten. r1-kop ±10×8 px (zonder kuif), game-Altaria ±13×11 px bij gelijke figuuroppervlakte (1820 vs 1778 px): lineair ±0,75×, oppervlak ±de helft.

### [v0.0.600] - Onweerswolk-Altaria: kop x1,3 in het model (optie A)
- Jordi: "A zou misschien wel moeten lukken, omdat we Altaria's hoofd in de wolk kunnen verstoppen, extra overlap over de wolk heen is ook niet erg, kijk dan wel of de voelsprieten nog wel goed in verhouding zijn". Kop + kuif x1,3 op het natieve raster, anker op de kin (`altaria/model_kop/kop13.py` → `natief_kop13.png`); wolk, hals en static pixelgelijk. Kop op spriteformaat ±13x10 (game ±13x11). Kuif: ±2,3x kopbreedte (game-Altaria ±2,7x), verhouding blijft.
- Swablu: Jordi over r4 "de mond van swablu is nog niet herkenbaar genoeg, de mondlijn, verder vind ik hem wel goed" → r5 alleen mondlijn.

### [v0.0.601] - Onweerswolk-Swablu: frontsprite r5 (mondlijn)
- 5 px mondlijn op de modelplek in de donkerste selout, diff buiten de snavel 0 (`sprite_r5/NOTITIES.md`).

### [v0.0.602] - Onweerswolk-Altaria: grotere kop goedgekeurd
- Jordi: "altaria grotere hoofd/nek lijkt goed te passen, werk verder, laat pas zien als het echt een goede nette versie is". Model met kop x1,3 bevroren.

### [v0.0.603] - Onweerswolk-Swablu: frontsprite r6 (oog, mond)
- Jordi over r5: oog met subtiele lichtere tint rond het zwart; mondlijn "te hard en 1 pixel te veel naar links ... net teveel 2 lijnen". r6: 12 px (oog 3, mondlijn 5 zachter en 1 px naar rechts, onderrand 4 als schaduw), elders diff 0 (`sprite_r6/NOTITIES.md`).

### [v0.0.604] - Onweerswolk-Altaria: frontsprite r2 (kop x1,3)
- Op het kop x1,3-model; zachtere lijnen (zwart alleen pupillen), 4 wolktinten, kleine vlakjes/naden/static-stukjes samengevoegd ("iets minder detail is niet erg"), static lichtblauw (`altaria/sprite_r2/NOTITIES.md`). Keuring loopt; nog niet aan Jordi getoond.

### [v0.0.605] - Onweerswolk-Swablu: r7 oog
- Jordi: "oog wil ik 2 pixels linksboven en linksonder de witte pixel. de pixel rechts van het zwart van het oog mag weg". Halotint op (27,27) en (27,29); variant A haalt (30,29) weg, B (29,27) (`sprite_r7/`).

### [v0.0.606] - Swablu r8 naar eindkeuring; Altaria-kop x1,5
- Swablu: Jordi "middenlinks van de witte pixel moet een andere kleur zijn dan linksboven en linksonder, kijk naar hoe de originele swablu dat doet, daarna mag die naar eindkeuring". Echte Swablu: middenlinks donkere lijntint, diagonaal middentint → (27,28) selout, (27,27)/(27,29) vogel donker; variant A (r7A) als basis (`sprite_r8/`). Eindkeuring loopt.
- Altaria: keuring r2 FAIL (`altaria/sprite_r2/KEURING.md`); verre oog past niet → volgens Jordi's regel kop nog te klein: model kop x1,5 en 10 natieve px in de wolk gezakt (`model_kop/natief_kop15_dy10.png`, `vergelijk_kop15.png`). Verse maker r3.

### [v0.0.607] - Onweerswolk-Swablu: eindkeuring + r9
- Eindkeuring r8: bijna PASS, 3 MOETEN (10 px in de onderwolk; `sprite_r8/EINDKEURING.md`). Toegepast in r9 (`sprite_r9/bouw.py`), verder diff 0 → PASS. Wacht op Jordi.

### [v0.0.608] - Onweerswolk-Swablu: frontsprite af
- Jordi: "ja zet maar in af, commit en push naar main". `docs/concept/sprites/swablu_regional/af/swablu.png` (+ `swablu_8x.png`) = r9. Lessen in `docs/lessen/GEMINI.md`; Stand van zaken bijgewerkt.

### [v0.0.609] - Merge naar main
- Main (vlieglijn, regionale Vileplume, overzichtsvel) samengevoegd met de onweerswolk-Swablu-lijn; onze changelogsecties hernummerd naar v0.0.587–608.

### [v0.0.610] - Werknaam Hexpress
- Spooktrein fase 3 heet **Hexpress** (Jordi, 21 nov: "Hexpress is geniaal"; hex + express); op het vel, in POKEMON.md en CLAUDE.md.
- Regionale Swablu (onweerswolk, Electric/Flying, `swablu_regional/af/`) op het overzichtsvel (Regional forms).

### [v0.0.611] - Dundragoon: oude testsprite uit Ungrounded erbij
- Jordi: "Laten we Dundragoon doen, vis de Dundragoon vroege sprite erbij uit de ungrounded repo". Gevonden in `projectgrounded`, commit `c5cc51c42` (20 okt, "Testsprites Dundragoon en vuurvlieg-Venomoth (niet in de game)"): `tools/grounded/fakemon/dundragoon.png`, `_zoom.png` en `dundragoon.py`.
- Gekopieerd naar `docs/concept/sprites/dundragoon/ungrounded/` als naslag (buizen-/ellipsen-methode, dus ontwerpschets, geen basis voor pixels). Type en verdere richting nog open.

### [v0.0.612] - Dundragoon: keuzes en Gemini-startprompt
- Jordi: "dit design is nog niet heel goed gelukt, maar daar kan gemini bij helpen"; "Dundragoon wordt Dragon/Normal". Keuzes: oude testsprite niet als bijlage; grote vleugels blijven; staart loopt over in de boor; Dunsparce-lijf, groter; twee korte poten; gezicht "Lijkt op Dunsparce maar meer dragon vorm".
- Nieuw: `docs/concept/sprites/dundragoon/SPEC.md` (citaten + keuzes) en `gemini/PROMPT.md` (r1).

### [v0.0.613] - Dundragoon: Gemini r1 afgekeurd, prompt r2
- r1 (`dundragoon/gemini/r1.png`) afgekeurd: "niet gelukt, hoofd is nog hetzelfde, vorm heel raar, vleugels niet groot genoeg"; "en niet uniek genoeg de vleugels".
- Keuzes: langere snuit, hoorntjes, oogring houden; diagonaal; vleugels "gewoon zoals dunsparce, maar iets groter, ze moeten vrij bizar zijn, niet typisch dragon". Prompt r2 in `gemini/PROMPT_r2.md`.

### [v0.0.614] - Dundragoon: Gemini r2, prompt r3
- r2 (`dundragoon/gemini/r2.png`): "dit begint ergens op te lijken, al is het nu iets teveel een dragonite/dunsparce fusion"; "De complete vorm ... Hij mag best een wat lompe vorm hebben zoals dragonite, maar dit is too much"; boor: "Ja, duidelijke boor".
- Vergelijking naast Dunsparce en Dragonite (`gemini/r2_vgl_dunsparce_dragonite.png`); prompt r3 (`gemini/PROMPT_r3.md`): lang, lomp slangenlijf diagonaal in plaats van rechtop, geen armen/streepbuik/spriet, duidelijke boor.

### [v0.0.615] - Dundragoon: Gemini r3, prompt r4
- r3 (`dundragoon/gemini/r3.png`): "staart, vleugels, hoofd goed, maar wil geen slang"; lijf wordt Dunsparce-romp, dik; "al mag de drill naar verhouding nog wat groter". Prompt r4 (`gemini/PROMPT_r4.md`, nieuw gesprek, alleen tekst).

### [v0.0.616] - Dundragoon: Gemini r4, bijsturen r5
- r4 (`dundragoon/gemini/r4.png`): "hij is te horizontaal en net wat te lang"; "hij mag in een soort vliegpose wel". Bijstuurprompt r5 (`gemini/PROMPT_r5_bijsturen.md`): schuiner en korter, de rest houden.

### [v0.0.617] - Dundragoon: r5 mislukt, gedraaide r4 als posevoorstel
- r5 (bijsturen): "hij snapt het niet". Claude draaide r4 zelf 15/25/35 graden (`dundragoon/plak/`) als voorstel voor de schuine vliegpose.
- Jordi: "nee nieuwe prompt from scratch, geen bijlage"; prompt r6 (`gemini/PROMPT_r6.md`) met de schuine vliegpose bovenaan en een korter lijf.

### [v0.0.618] - Dundragoon: Gemini r6, prompt r7
- r6 (`dundragoon/gemini/r6.png`): "best prima, maar hij mag nog iets dikker"; "beetje chubby". Prompt r7 = r6 met dikker lijf en precies 2 poten.

### [v0.0.619] - Dundragoon: Gemini-model gekozen (r7)
- Jordi bij r6: "beetje chubby" (verwerkt in prompt r7). Bij r7: "dit is hem"; "de drill is nog niet zo mooi, maar dat kunnen we in de sprite met kleurgebruik oplossen". Bevroren model: `docs/concept/sprites/dundragoon/referenties/gemini_gekozen_r7.png`. Volgende stap: frontsprite.

### [v0.0.620] - Dundragoon: frontsprite r1–r3 (kandidaat)
- Maker: r1 kale reductie van het model (61×61, silhouet = model) + opschoning; r2 gebogen rughooglicht, oogring middenblauw met donkere buitenrand, boor per winding schaduw → midden → licht (kleur, met toestemming Jordi).
- Verse keurder: PASS, geen MOET; Claude zette 4 KAN-punten (8 px: vleugelrand, lobrand, vlekje in de boor, blauwe wangstrook) → r3 (`dundragoon/sprite_r3/`).

### [v0.0.621] - Dundragoon: eindkeuring (r4)
- Jordi: "op naar eindkeuring". Eindkeurder (Dunsparce, Gulpin, Dragonair, Whiscash, Altaria, Flygon op 8×): PASS; alleen het lijf: schaduwsikkel boven de buik (18 px) en het rughooglicht taps doorgetrokken (6 px), palet en vorm ongewijzigd (alpha-diff 0). `dundragoon/sprite_r4/`.

### [v0.0.622] - Dundragoon: frontsprite af
- Jordi: "commit en push maar naar main". `docs/concept/sprites/dundragoon/af/dundragoon.png` (+ `_8x`) = r4; op het overzichtsvel (`showcase/maak_vel.py`, Dragon/Normal). Stand van zaken: 59 frontsprites af. Les in `GEMINI.md`.

### [v0.0.597] - Oricorio samba: frontsprite af (alle drie de dansen af)
- Oricorio Samba (Grass/Flying) af in `docs/concept/sprites/oricorio_dansen/samba/af/` (r11, variant C): Gemini-model r10 (tooi op het hoofd en zijvleugels zoals een sambadanseres, gouden borst- en heupband, blauwe puntjes); Pom-Pom-oog en -snavel, Baile-standvoet; afwerking op Jordi's punten (veren als bladvormen, linkervleugel, poten, tooiveer rechtsboven) en eindkeuring PASS na kleurrondes (zebra in veren en franje weg, spikkels weg). Op het overzichtsvel. Daarmee zijn cumbia, tango en samba af.
### [v0.0.623] - Onweerswolk-Altaria: frontsprite r3
- Op het kop x1,5-model (`altaria/sprite_r3/`): beide ogen lezen op 1x, geen zwart/navy in de lijnen, ronde kappen per bol. Claude: static te fel, kuif rommelig, vleugeltoppen te licht/vlak → r4. Nog niet aan Jordi getoond.

### [v0.0.624] - Onweerswolk-Altaria: frontsprite r4
- Static subtieler (150,206,230; 6 stukken, 76 px), kuif als twee strengen, vleugels donkerder; silhouet -16 px (`altaria/sprite_r4/NOTITIES.md`). Claude: vleugels lezen nog als vlakke massa met trapjesrand → r5 alleen vleugels.

### [v0.0.625] - Onweerswolk-Altaria: frontsprite r5 (vleugels)
- Alleen vleugels (89 px): kap per modelbol (links 6, rechts 5), alpha links 2 px (`altaria/sprite_r5/NOTITIES.md`). Eindkeuring loopt.

### [v0.0.626] - Onweerswolk-Altaria: eindkeuring r5
- FAIL: kop/ogen/snavel goed (bevroren); korrel, kuifpixels, static 2 px dik, onderste bol te licht, lijf/rechtervleugel als platen met rechte naden. MOETEN 1-6 als pixellijst toegepast op `proef_eindkeuring.png` (94 px); MOET 6b (bollen in lijf en rechtervleugel) naar een verse maker (`altaria/sprite_r5/EINDKEURING.md`).

### [v0.0.627] - Onweerswolk-Altaria: frontsprite r6
- MOET 6b: bollen in lijf en rechtervleugel per bol ingekleurd (393 px), rechte naden weg (`altaria/sprite_r6/NOTITIES.md`). Claude: lijf leest als lichte stippen op een donkere vlakte → r7 met de modellijnen tussen de bollen als selout-bogen (zoals de Swablu).

### [v0.0.628] - Onweerswolk-Altaria: frontsprite r7
- Modellijnen tussen de bollen als selout-bogen (289 px); bollen lezen nu als hoekige kasseien (`altaria/sprite_r7/NOTITIES.md`). Na 7 rondes vastgelopen op de wolkbollen: vergelijking r4-r7 + model voor Jordi (`altaria/vergelijk_r4_r7.png`).

### [v0.0.629] - Onweerswolk-Altaria: feedback Jordi op r4-r7
- Jordi: wolken zijn niet het probleem, wel kleurgebruik/schaduw/tinten; meer static (uit het model), kuif meer definitie en kleur, kop nog blurry; "niks zelf tekenen" (citaat in `altaria/SPEC.md`). Verse maker r8.

### [v0.0.630] - Onweerswolk-Altaria: frontsprite r8
- Wolk in de 4 modeltinten (navy/donker teal/teal/licht cyaan) + navy selout, meerderheidsband per pixel (r5 had 498 px in een tussentint die het model niet heeft); static 105 px op modelplekken; kuif en kop per pixel uit het model (`altaria/sprite_r8/NOTITIES.md`). Eindkeuring loopt.

### [v0.0.631] - Onweerswolk-Altaria: eindkeuring r8 → r9
- Eindkeuring r8: PASS na 16 px (14 static-hoekpixels, 1 kuifglans, 1 wolkkap; `altaria/sprite_r8/EINDKEURING.md`). r9 = die proefkopie (`altaria/sprite_r9/`). Aan Jordi getoond.

### [v0.0.632] - Onweerswolk-Altaria: gezicht naar echte Altaria
- Jordi over r9: wolken goed, gezicht niet (linksonder valt weg, linkeroog slecht zichtbaar, rechte rechterkant); gezicht mag van het model afwijken, baseren op de echte Altaria. r10: alleen de kop.

### [v0.0.633] - Onweerswolk-Altaria: frontsprite r10 (kop naar echte Altaria)
- Kop pixel voor pixel van de Gen 3-Altaria (rijen Y16-17, kolommen X28/X34 geschrapt), omgekleurd naar ons violet/teal; diff met r9 85 px alleen in de kop, alpha -11/+1 in de kopzone (`altaria/sprite_r10/NOTITIES.md`).

### [v0.0.634] - Onweerswolk-Altaria: r11 grotere kop (A/B)
- Jordi: "ik denk dat de kop nog wat groter moet, want de vorm is echt raar". A = Gen 3-Altaria-kop op 100% (17x12), B = ±117% (20x14); kuif hoefde niet te schuiven; pluis cyaanwit met wolk-selout (`altaria/sprite_r11/NOTITIES.md`).

### [v0.0.635] - Onweerswolk-Altaria: r12 kop+hals 2 px rechts
- Jordi: "a is perfect, zou je alleen het hele hoofd + nek 2 pixels naar rechts kunnen schuiven en mij dan een vergelijking kunnen laten zien?". Kop+hals als laag verschoven (niets hertekend); K1 kuif blijft, K2 kuif mee; vrijgekomen pixels = r9-wolk of wolkband ernaast (`altaria/sprite_r12/`).

### [v0.0.636] - Onweerswolk-Altaria: r13 (K2 + 2 vergeten kuifpixels)
- Jordi: "vanzelfsprekend dat de kuif meeschuift, je bent wel 2 pixels vergeten mee te schuiven." (40,20)/(41,20) navy rand van de kuifpunt mee naar (42,20)/(43,20). Naar eindkeuring (hals-aansluiting, lijnen, tinten, schaduw).

### [v0.0.637] - Onweerswolk-Altaria: eindkeuring r13 → r14
- PASS na 5 px: halsrand doorgetrokken tot de wolkkwab, L-hoek weg, gaatje in de kuif dicht, kuifpunt eindigt tegen de vleugelrand (`altaria/sprite_r13/EINDKEURING.md`). r14 = proefkopie.

### [v0.0.638] - Onweerswolk-Altaria: frontsprite af
- Jordi: "akkoord, commit en push naar main". `docs/concept/sprites/swablu_regional/altaria/af/altaria.png` (+ `_8x`) = r14. Lessen in `docs/lessen/GEMINI.md`; Stand van zaken bijgewerkt. Daarmee is de onweerswolk-Swablu-lijn af.

### [v0.0.639] - Merge naar main
- Main (Dundragoon, Oricorio-dansen) samengevoegd met de onweerswolk-Altaria; onze secties hernummerd naar v0.0.623–638; achtergebleven conflictmarkeringen uit een eerdere merge op main opgeruimd.

### [v0.0.640] - Mightyena-evolutie gestart
- Besloten (Jordi, 22 nov): Dark/Fighting, female only (clanleider), duidelijke Mightyena-evolutie in grootte en machtigheid, typische hyenakop, pose misschien met 1 poot alsof hij geniepig lacht. `docs/concept/sprites/mightyena_evo/SPEC.md`, Gemini-prompt r1 in `gemini/PROMPT.md`.
- r1 van Gemini opgeslagen; bijstuurprompt r2 (kop valser en meer hyena, poot hoger).
- r2 opgeslagen; bijstuurprompt r3 (blik geniepig in plaats van evil, mond opnieuw; rest perfect volgens Jordi).
- r3 opgeslagen; bijstuurprompt r4 (mond open).
- Frontsprite r1–r3 (maker, keurder BIJNA → PASS op r2, r3 = 9 losse pixels opgeruimd): `sprites/mightyena_evo/sprite_r3/`, ter beoordeling bij Jordi.
- Eindkeuring PASS (3 kleurpixels), **frontsprite af**: `docs/concept/sprites/mightyena_evo/af/alphyena.png`. Naam **Alphyena** (Jordi). Op het overzichtsvel (evoluties); POKEMON.md (werknamen), TODO en Stand van zaken bijgewerkt.

### [v0.0.641] - Overzichtsvel: regionale Altaria erbij, naar main
- Regionale Altaria (Electric/Dragon) op het overzichtsvel bij de regional forms (stond er nog niet op); vel opnieuw gemaakt. Jordi: "commit en push naar main".

### [v0.0.642] - Robotmug naar main en op het overzichtsvel
- De robotmug (vlieglijn fase 2, Poison/Electric, af op 21 nov) stond alleen op branch `claude/intelligent-bohr-npyumy`. Jordi: "de mug ontbreekt". `docs/concept/sprites/vlieglijn_fase2/` overgenomen (af, SPEC, Gemini, keuringen), met de lessen in GEMINI.md, POKEMON.md en TODO; op het overzichtsvel naast Flytron ("Robotmug", naam gepauzeerd). Details over de rondes: changelog op die branch (v0.0.584 daar).
- Naam robotmug: Jordi neigt naar **Buzzquito** (22 nov); in POKEMON.md bij de gepauzeerde namen.
- Werknaam robotmug: **Buzzquito** (Jordi: "ja"); op het overzichtsvel, POKEMON.md en Stand van zaken.

### [v0.0.643] - Cosmic: kandidaten definitief
- Jordi (21 nov): "de kandidaten die ik noemden mogen cosmic worden definitief": Elgyem-lijn, Lunatone & Solrock, Baltoy-lijn, Clefairy-lijn (Minior en Deoxys ook, maar die staan niet in de dex).
- Typingvoorstel: Lunatone/Solrock Rock/Cosmic, Baltoy/Claydol Ground/Cosmic, Clefairy-lijn Fairy/Cosmic, Elgyem/Beheeyem puur Cosmic of Psychic/Cosmic (open).
- Typeverdeling (ROM + 67 besloten nieuwe soorten, 528 soorten): Water 97, Flying 59, Grass 56, Bug 56, Ground 54, Poison 53, Dark 52, Electric 51, Ghost 51, Normal 49, Psychic 46, Fire 38, Steel 37, Ice 35, Dragon 35, Fighting 26, Rock 26, Fairy 24, Cosmic 5 (±13 met deze kandidaten). 56 van de 171 combinaties ontbreken; prioriteit: Fire-, Ice- en Dragon-combinaties voor de gyms, een pure en een vroege Cosmic.
- Bijgewerkt: CONCEPT.md, POKEMON.md, IDEEEN.md, TODO.md. Nog niets in de code (Cosmic bestaat nog niet als type).

### [v0.0.644] - Cosmic: Elgyem-lijn puur Cosmic
- Jordi (21 nov): "Elgyem lijn puur cosmic". Elgyem en Beheeyem worden puur Cosmic (eerste pure Cosmic-soorten).
- Aanwezigheid per type na de Cosmic-omzetting (528 soorten; gemiddeld 45 per type): Water 97, Flying 59, Grass 56, Bug 56, Ground 54, Poison 53, Dark 52, Electric 51, Ghost 51, Normal 49, Psychic 40, Fire 38, Steel 37, Ice 35, Dragon 35, Fighting 26, Rock 26, Fairy 24, Cosmic 14.

### [v0.0.645] - Regionale Baltoy-lijn: richting Rock/Psychic
- Jordi (21 nov): "De regional Baltoy lijn wordt denk ik rock/psychic, waar het origineel nu dus ground/cosmic is". Genoteerd in IDEEEN.md (nog niet definitief).
- Telling per lijn (261 lijnen, gemiddeld 25,5; een lijn telt één keer per type dat erin voorkomt): Water 50, Flying 42, Normal 31, Electric 31, Ghost 31, Grass 30, Ground 29, Dark 29, Bug 28, Poison 26, Fire 23, Psychic 23, Steel 22, Ice 19, Dragon 18, Rock 15, Fighting 14, Fairy 14, Cosmic 8. Met de regionale Baltoy-lijn: Rock 16, Psychic 24.

### [v0.0.646] - Idee: regionale Sableye met evolutie (zeebodem, gezonken schatten)
- Jordi (21 nov): regionale Sableye met een evolutie, een niet-Water-type dat op de oceaanbodem leeft en gezonken schatten vindt; in Pokémon ontbreken niet-Water-types die in het water leven, waardoor waterroutes monotoon zijn. Genoteerd in IDEEEN.md; typing open.

### [v0.0.647] - Regionale Sableye: Jordi denkt aan Ghost/Rock
- Jordi (21 nov, nog niet besloten): regionale Sableye mogelijk Ghost/Rock, en de gewone Sableye dan terug naar Ghost/Dark. Genoteerd in IDEEEN.md.

### [v0.0.648] - Vuurduivel fase 1: frontsprite af
- Nieuwe lijn (Jordi, 22 nov): vuurduivel, 2 fases. Fase 1 = cute maar cheeky Fire/Dark sater-duiveltje dat ongein uithaalt en daarom lacht ("zelfde idee" als het duiveltje van Ashley in WarioWare, niet hetzelfde design). Evolutie: "de wat volgroeidere bokkenduivel look".
- Gemini-rondes r1–r4 (`docs/concept/sprites/vuurduivel_fase1/gemini/`); gekozen r3a, staart bijgestuurd naar pijlvorm (r4 = bevroren model). Pijlopties A–D in de sprite afgewezen ("behoud de vlam maar"): staartpunt van r6 blijft.
- Frontsprite r1–r9: model overgenomen (2×-reductie van het natieve raster), gezicht in 3 rondes hersteld (Haunter-techniek; witte pixel in de onderhoek van de pupil, Jordi), kleurronde (zwart lijf lichter met glans zoals Houndour/Umbreon, broek als twee dijen, roze tong), eindkeuring verwerkt (11 px, 2 paletkleuren). 64×64, 16 kleuren, 50 px hoog.
- Af: `docs/concept/sprites/vuurduivel_fase1/af/vuurduivel.png` (+ `_8x`); op het overzichtsvel (sectie New).
- Les in SPRITE_KERN.md: witte pixel in de pupil in de onderhoek, niet tegen het oogwit; GEMINI.md: geen eerdere ronde als bijlage.
- Gemini-prompt voor de evolutie: `docs/concept/sprites/vuurduivel_fase2/gemini/PROMPT.md` (+ sessieprompt).

### [v0.0.649] - Sunflora-evolutie: typing Grass/Cosmic
- Jordi wil een Sunflora-evolutie ("een van de allerzwakste pokemon"), typing Grass/Cosmic. Brainstormrichtingen in `docs/concept/IDEEEN.md`; ontwerp nog open. Concept: Sunflora is "zo hard gegaan op de fotosynthese dat die kosmische krachten heeft gekregen" (Jordi). Uiterlijk: tussen plant en ster, erg kosmisch en "unlocked", lichaam nog plant; heel blij gezicht (Jordi).

### [v0.0.650] - Sunflora-evolutie: SPEC en Gemini-prompt r1
- Jordi: "laten we hem maar zweven, dat is leuk". `docs/concept/sprites/sunflora_evo/SPEC.md` (alleen Jordi's citaten) en `gemini/PROMPT_r1.md`.

### [v0.0.651] - Sunflora-evolutie: Gemini r1 afgekeurd
- Jordi: "het hoofd is vrijwel hetzelfde terwijl juist daar de verandering in moet zitten" + heelalpatroon ongewenst. r1 in `sunflora_evo/gemini/r1.png`; les in GEMINI.md.

### [v0.0.652] - Sunflora-evolutie: Gemini-prompt r2
- Jordi: "de bloem wordt veel meer een ster, maar dan geen 5punt ster, meer een kosmisch uitziende ster". SPEC bijgewerkt, `gemini/PROMPT_r2.md` (zonder Sunflora-naam bij het gezicht, heelalpatroon verboden).

### [v0.0.653] - Sunflora-evolutie: Gemini r2 + bijsturen
- Jordi: "ok het is teveel detailwerk, het hoofd is nog net te klein denk ik ook, dat mag nog wat overdrevener". r2 opgeslagen; bijstuurprompt r3 onder `gemini/PROMPT_r2.md`.

### [v0.0.654] - Sunflora-evolutie: r3 mislukt, startprompt r4
- Jordi over r3 (bijsturen): "niet gelukt". `gemini/PROMPT_r4.md`: r2-prompt met groter hoofd en minder detail in de tekst, nieuw gesprek zonder bijlage.

### [v0.0.655] - Sunflora-evolutie: r4 hoofd goed, prompt r5
- Jordi: "hoofd wel prima nu, als we de kleuren wat simpeler maken"; meer punten; "nog net wat meer echt een kosmische entiteit"; lijf van Sunflora. r4 opgeslagen, `gemini/PROMPT_r5.md` (eerst hoofd, dan lijf).

### [v0.0.656] - Sunflora-evolutie: r5 + hoofd groter geschaald
- Jordi over r5: "vrij oke, maar het hoofd moet echt overdreven groot zijn tov het lichaam, door de extreme fotosynthese". Hoofd per script 1,5× en 1,8× geschaald op het r5-lijf (`gemini/r5_kop_groter_150_180.png`).

### [v0.0.657] - Sunflora-evolutie: hoofd 1,8× / 2,2× / 2,6×
- Jordi: "dat het lijf heel klein is, is niet erg. Gemini had het lijf in verhouding nog groter gemaakt dan de normale sunflora". Extra schalen 2,2× en 2,6× (`gemini/r5_kop_groter_180_220_260.png`, script `gemini/gereedschap/kop_schaal.py`).

### [v0.0.658] - Sunflora-evolutie: sprite r1 en r2
- r1: hoofd overgenomen uit r5 (gezicht 0 px afwijking), lijf verkleind en hertekend. Jordi: "het lichaam zit niet vast aan het hoofd en je hebt het lichaam opnieuw getekend" · "dat mag niet".
- r2 (`sprite_r2/vel.png`): hoofd = r1 (diff 0), lijf = Sunflora-pixels zonder handwerk, vast aan de ster, voeten 90° gedraaid zodat ze hangen. A = lijf 1×, B = 2× kleiner, C = 1,25× groter. Ter keuze voor Jordi.

### [v0.0.659] - Sunflora-evolutie: lijf via Gemini r6–r12, hoofd erop geplakt
- r6–r11: Gemini maakte geen goed vastzittend lijf (vóór het hoofd, rank, "swamp demon", losse bladeren). r12 (prompt vanaf nul) gaf een Sunflora met een lijf dat goed onder het hoofd zit; Jordi: "we kunnen hier het hoofd op plakken". r5-hoofd erop in drie maten (`gemini/r12_kop_r5.png`).

### [v0.0.660] - Sunflora-evolutie: sprite r3 (model 1,6)
- Model gekozen (Jordi: "1,6 is precies wat ik bedoel"): `gemini/model_16.png`. r3 = r1-hoofd (diff 0) + kale verkleining van het r12-lijf op hetzelfde raster, geen handpixels. Jordi: "als je dan nog de voeten zo kan zetten dat het lijkt alsof die zweeft dan ben ik tevreden": voeten als blok gedraaid in vier varianten (model/binnen/buiten/slap), `sprite_r3/vel.png`.

### [v0.0.661] - Sunflora-evolutie: sprite r4 en r5 (lijf)
- Jordi over r3: "r3 buiten is goed, maar nu moet je nog de lijnen wat minder recht maken en kijken naar kleurtinten/schaduw en lijngebruik. Bijv niet overal zwarte lijnen bij het lichaam, hoofd vind ik prima zo".
- r4 (maker): selout donkergroen boven/links, zwart onder/rechts, 3 groentinten met volume. Keurder BIJNA: armen nog rechte balken. r5: ronde bladonderkanten uit het model, losse voetpixel weg (25 px, hoofd per assert onaangeroerd); A modelgroen, B Sunflora-groen (`sprite_r5/vel.png`).

### [v0.0.662] - Sunflora-evolutie: lijfkleur C
- Vraag Jordi: verandert een plant van kleur bij extreme fotosynthese, en hoe past dat bij een zonnebloem? Varianten C (dieper groen) en D (C + paars accent op de stengel). Jordi koos **C**: `sprite_r5/sunflora_evo_r5_C_donkergroen.png`.

### [v0.0.663] - Sunflora-evolutie: eindkeuring, r6 en r7
- Eindkeuring BIJNA: open rand bovenop het rechterbeen dicht (r6). Jordi: "ja fixen" voor de twee punten in het hoofd: okerrand linksonder aan het gele bloemblad, groen vlekje verbonden met de linker bladhand (r7, 5 px; `sprite_r7/`).

### [v0.0.664] - Sunflora-evolutie: frontsprite af
- Jordi: "ja commit en push naar main". `docs/concept/sprites/sunflora_evo/af/sunflora_evo.png` (+ `_8x`) = r7; op het overzichtsvel onder "Evolutions of existing Pokémon"; Stand van zaken en les in GEMINI.md bijgewerkt.

### [v0.0.665] - Merge naar main
- Main (Mightyena-evolutie Alphyena, robotmug, Cosmic-besluiten, vuurduivel fase 1) samengevoegd met de Sunflora-evolutie; onze secties hernummerd naar v0.0.649–664.

### [v0.0.666] - Vuurduivel fase 2: Gemini r1 + prompt v2
- Gemini r1 bewaard (`docs/concept/sprites/vuurduivel_fase2/gemini/r1.png`). Jordi: "nog wat meer een typische baphomet pose" en "langere hoorns die meer krullen"; pose gekozen: zittend met gekruiste poten, één arm omhoog, één omlaag.
- Prompt v2: `docs/concept/sprites/vuurduivel_fase2/gemini/PROMPT_v2.md` (alleen pose en hoorns gewijzigd t.o.v. v1).

### [v0.0.667] - Vuurduivel fase 2: Gemini r2 + prompt v3
- r2 bewaard (`docs/concept/sprites/vuurduivel_fase2/gemini/r2.png`). Jordi: "hij is nu te cartoony, dat hoefde alleen bij fase 1. Hij mag serieuzer kijken, de hoorns hoeven geen vuur patroon te hebben"; "en het is een zijwaartse pose".
- Prompt v3: `docs/concept/sprites/vuurduivel_fase2/gemini/PROMPT_v3.md` (niet cartoony, serieuze blik, hoorns zonder vuurpatroon, lijf naar de kijker).

### [v0.0.668] - Vuurduivel fase 2: Gemini r3 + prompt v4
- r3 bewaard (`docs/concept/sprites/vuurduivel_fase2/gemini/r3.png`; Baphomet-pose, effen krulhoorns, serieus). Jordi: "nieuwe prompt, het moet ook meer een sprite worden".
- Prompt v4: `docs/concept/sprites/vuurduivel_fase2/gemini/PROMPT_v4.md` (alleen het stijlblok: echte 64×64-sprite, eenvoudige vormen, compact).

### [v0.0.669] - Vuurduivel fase 2: Gemini r4 + prompt v5
- r4 bewaard (`docs/concept/sprites/vuurduivel_fase2/gemini/r4.png`). Jordi: "laten we afwijken van de armpose"; gekozen: vuur in de handpalm (zitten met gekruiste poten blijft).
- Jordi over de hoorns: "nog niet mooi", "beetje te wijd", "staan ze bijna helemaal horizontaal"; v5 vraagt hoorns die eerst omhoog gaan en dicht langs het hoofd krullen.
- Prompt v5: `docs/concept/sprites/vuurduivel_fase2/gemini/PROMPT_v5.md`.

### [v0.0.670] - Vuurduivel fase 2: Gemini r5 + prompt v6
- r5 bewaard (`docs/concept/sprites/vuurduivel_fase2/gemini/r5.png`; vuur in beide handpalmen). Jordi: "hoorns niet goed, dat moet echt een opgerolde bok achtige zijn".
- Prompt v6: `docs/concept/sprites/vuurduivel_fase2/gemini/PROMPT_v6.md` (alleen de hoorns: opgerolde ramshoorns, beide gelijk, strak langs het hoofd).

### [v0.0.671] - Vuurduivel fase 2: Gemini r6 + prompt v7
- r6 bewaard (`docs/concept/sprites/vuurduivel_fase2/gemini/r6.png`; ramshoorns goed). Jordi: "het lichaam is nu te menselijk, verder wel goed".
- Prompt v7: `docs/concept/sprites/vuurduivel_fase2/gemini/PROMPT_v7.md` (bijstuurzin voor hetzelfde gesprek + volledige prompt met een BODY-regel).

### [v0.0.672] - Vuurduivel fase 2: Gemini r7 + prompt v8
- r7 bewaard (`docs/concept/sprites/vuurduivel_fase2/gemini/r7.png`; bijsturen gaf een dikke gladde buik). Jordi: "zucht, het moet meer een geiten lichaam".
- Prompt v8: `docs/concept/sprites/vuurduivel_fase2/gemini/PROMPT_v8.md` (BODY = rechtop zittende zwarte geit, slank; Jordi: "niet dikker").
- Les in GEMINI.md: lijf omschrijven als het dier dat het wel is, niet alleen wat het niet is.

### [v0.0.673] - Vuurduivel fase 2: model r8 + frontsprite r1–r4
- Jordi over r8: "het gezicht is nu anders, maar dat is juist tof, ga maar bouwen" → bevroren model `docs/concept/sprites/vuurduivel_fase2/referenties/gemini_gekozen_r8.png`, SPEC.md.
- Sprite r1 (2×-reductie van het natieve raster), keuring r1 (BIJNA). Oog mag afwijken (Jordi: "rood met zwart erin of zwart met rood erin, geen wit"); 10 opties uit echte Gen 3-ogen, Jordi koos "sharpedo A".
- r2: lijftinten neutraal lichter, vlammen in banden; r3: Sharpedo A-oog, slankere hand- en staartvlam; eindkeuring r3 (BIJNA: rompvolume); r4: romp met volume naar de modelhelderheid, rustige dijselout. Kandidaat voor Jordi: `sprite_r4/vuurduivel2_r4_8x.png`.

### [v0.0.674] - Vuurduivel fase 2: frontsprite af
- Jordi over r4: "uitstekend". Af: `docs/concept/sprites/vuurduivel_fase2/af/vuurduivel2.png` (+ `_8x`); op het overzichtsvel (sectie New, na fase 1). De vuurduivel-lijn is daarmee af (namen open).
### [v0.0.675] - Kricketune-evolutie Krickestro: frontsprite af
- Besloten (Jordi, 22 nov): Bug/Fairy, dirigent, duidelijke 3e fase, "groter en grootser" = een echte maestro (uitstraling, kleding, silhouet), niet dikker; stok = één vinger die ook wapen is (zoals een krab met één grotere klauw); vleugels als rokpanden; armen omhoog. `docs/concept/sprites/kricketune_evo/SPEC.md`.
- Gemini: r1, r2a/r2b, v2 (nieuwe prompt), v3 met uitgewerkte maestro-definitie → gekozen (`model/`); stok in de handkleur gezet, ogen naar Kricketune.
- Frontsprite r1 (maker, schrappen 75×85 → 56×64), keurder BIJNA → r3 (ruis); oog links naar de modelplek (r2); oogstudie A/B/C, Jordi koos A (Kricketune frame 2) + afgeronde onderkant rechteroog (r4); eindkeuring BIJNA → 22 px (r5) → **af**: `kricketune_evo/af/krickestro.png` (+ `_8x`). Werknaam **Krickestro** (Jordi). Op het overzichtsvel (evoluties); POKEMON.md, TODO, Stand van zaken en GEMINI.md-lessen bijgewerkt.

### [v0.0.676] - Teller frontsprites gecorrigeerd
- Stand van zaken in CLAUDE.md: 71 frontsprites af (zoals op het overzichtsvel: 44 new + 8 evoluties + 19 regional forms). Jordi: "pas de teller in CLAUDE.md aan naar 71".
### [v0.0.677] - Solrock-evolutie (corona): frontsprite af
- Ideeën (Jordi, 17 nov): Cosmic-lijnen (Steel/Cosmic met satelliet, supernova/zwart gat), Solrock/Lunatone-evolutie als eclips; Lanturn-evolutie geschrapt. Voorstel Claude: optie B (Solrock evolueert met Lunatone in het team en omgekeerd); Solrock = corona van steen, Lunatone = bloedmaan (nog te doen). Citaten: `IDEEEN.md` (Cosmic-lijnen), SPEC: `docs/concept/sprites/solrock_evo/SPEC.md`.
- Gemini v1–v7 (`solrock_evo/gemini/PROMPT.md`, `r1/`–`r7/`); v5 gekozen als model (losse afgebroken stenen, gebarsten zwarte kern, eclipsrand, Solrocks gezichtsplaat). Lava en olivijnkristal (eigen voorstellen Claude) geschrapt; diagonale baan werd in Gemini een Saturnusring.
- Sprite: r1–r3 met Jordi's breuk in de plaat (varianten A/B, Solrock-ogen letterlijk/aangepast) → Jordi: "ze zijn geen van allen mooi, probeer maar het model na te maken" (zonder breuk). r4–r8: model trouw, ogen per pixel naar het model (pupil aan het lid), linker plaatrand ronder (Jordi); keurder PASS. Eindkeuring Dragonfly Cave (r9), "blurry" → meer tinten en schaduwopbouw in de kern (r10–r11), Jordi koos kleurvariant B (koele schaduw, warm licht), eindkeuring B (r12), barsten in de plaat lichter (r13).
- Af: `docs/concept/sprites/solrock_evo/af/solrock_evo.png` (+ `_8x`); op het overzichtsvel (Evolutions of existing Pokémon, nu 9; teller 72; type op het vel = Solrocks huidige type, eigen type open). Naam en evolutiemethode open.
### [v0.0.678] - Lunatone-evolutie: Gemini-prompts (22 nov)
- `docs/concept/sprites/lunatone_evo/gemini/PROMPT.md` (v1) + bijlage `bijlage_lunatone_gen3.png`: bloedmaan als tegenhanger van de Solrock-corona (fervent-hamilton), met de lessen uit die rondes.
- Rondes v1–v13 (`lunatone_evo/r*/`): sikkel bleef terugkomen zolang de Lunatone-bijlage of -naam in de prompt stond; v10 (pure beschrijving, geen bijlage) + v11 (meer uitgebrokkeld) gaf de vorm.

### [v0.0.679] - Lunatone-evolutie "bloedmaan": frontsprite-kandidaat
- Model (Jordi): Gemini v11 met oog en neus van v5 geplakt, kleinste puin weg (`lunatone_evo/referenties/model.png`, `model/script/plak2.py`); SPEC met Jordi letterlijk.
- Sprite r1–r5 (`lunatone_evo/sprite/`): verkleining van het model, niets hertekend; plaknaden rond het oog weggewerkt (toegestaan). Keuring r3: barsten te druk, tinten ongelijk → r4 lange modelbarsten, tinten 48/79/113/147; eindkeuring r4 PASS op beide eisen. r5 = r4 + klein hooglicht op de bolling (keurder, optioneel).
- Kleurvariant B (dieper bloedrood, dichter bij het model): `sprite/r5/sprite_B_bloedrood.png`. Jordi kiest. Vellen: `lunatone_evo_8x.png`, `lunatone_evo_B_bloedrood_8x.png`, `sprite/r5/vel.png`.

### [v0.0.680] - Lunatone-evolutie: nieuw model v16 (driekwart) en sprite-kandidaat
- Gemini v14–v17: pose met perspectief; Jordi koos v16 ("voor mijn gevoel is deze beter"); rechterkant rond gemaakt en brokkels uit r5 terug (Jordi akkoord).
- Sprite `lunatone_evo/sprite/v16_r1`–`v16_r7`: Jordi koos r2A om de driekwart van de donkere rechterband; daarna schaduw over het hele lijf voor perspectief (r5), twee donkerdere roodtinten rechts in het oog (r6, Jordi), keuringsreparaties (r7). Keuring r5: trouw PASS, techniek bijna PASS; r7 lost de resterende punten op.
- Vel: `lunatone_evo/lunatone_evo_v16_8x.png` (naast Lunatone). Vorige kandidaat (model v11) blijft in `sprite/r5/`.

### [v0.0.681] - Lunatone-evolutie "bloedmaan": frontsprite af
- r8: neusaansluiting netter, pupil 1 px lager (kijkt niet meer omhoog), oog op 0/2/4 px naar rechts × iris zoals r7/donkerder; Jordi: "midden onder is goed" (2 px, donkere iris).
- r9: losgekomen barstjes rechts van het oog taps laten uitlopen (3 px).
- Af: `lunatone_evo/af/bloedmaan.png` (+ 8×), op het overzichtsvel onder "Evolutions of existing Pokémon" als "Bloedmaan (Lunatone)", rock/cosmic. Naam en evolutiemethode open.

### [v0.0.682] - Idee: Gnome-lijn
- Jordi: "Ik denk aan een Gnome fairy lijn. Het woord gnome laat ook veel woordgrappen toe". Vastgelegd in `IDEEEN.md` → "Gnome-lijn", met voorstellen voor woordgrappen en open vragen.

### [v0.0.683] - Gnome-lijn: neus en muts
- Jordi: "Iig een grote ronde neus en een muts die de ogen blokkeert". Toegevoegd aan `IDEEEN.md` → "Gnome-lijn".

### [v0.0.684] - Gnome-lijn: fases en voorstellen
- Jordi: tuinkabouter; fase 1 Gnomini, fase 2 Gnomad (loopt veel), meerdere fase 3-vormen aangepast aan klimaat of vervoer (Fairy/Ground, Fairy/Flying enz.). Claude stelde naam (Gnometrotter), evolutie (stappen + plek bepaalt vorm) en vormen voor; alles in `IDEEEN.md` → "Gnome-lijn".

### [v0.0.685] - Gnome-lijn: naam fase 3
- Jordi: "Ik dacht aan Gnomigration maar Gnometrotter bekt wat lekkerder". In `IDEEEN.md` → "Gnome-lijn".
- Jordi: "en hij gaat niet in een stuk vervoer want dan is het gweoon een mannetje in tools"; vervoer-voorstellen vervallen.
- Jordi: "hij past zich volledig aan aan de omgeving, dus zijn lichaam verandert mee".
- Jordi: "Rock, Flying en Steel doen we" (drie Gnometrotter-vormen).

### [v0.0.686] - Gnomini: frontsprite af
- Gnome-lijn fase 1 (Fairy): Gemini-prompts v1/v2 (`gnomini/gemini/`), Jordi koos r2 als model ("de muts is uitstekend"). Sprite in 4 makerrondes: r1 A (lijf als model; B "compleet mislukt, dat is niet rond"), r2 keurderreparaties, r3 gebogen roze/blauw-grens + donkerblauwe streep (B gekozen) en rond linkerarmpje, r4 lijf smoother (A gekozen). Eindkeuring PASS, 5 pixels gerepareerd → `docs/concept/sprites/gnomini/af/gnomini.png`; op het overzichtsvel onder New. Les in GEMINI.md ("ronder" = echt rond).

### [v0.0.687] - Gnomad: frontsprite af
- Gnome-lijn fase 2 (Fairy), naar Gemini r1 (r2 "too much qua details"). Sprite in 7 makerrondes: snor rafeliger, riem als Machoke (zwarte lijnen boven/onder, bruine band), gesp naar Jordi's vormfoto (crème, afgeronde hoeken, staand gat, in driekwart links), riem sluit op zichzelf aan en volgt de bol. Eindkeuring PASS na 7 lijnreparaties (zwart 21,4 → 18,2 %) → `docs/concept/sprites/gnomad/af/gnomad.png`; op het overzichtsvel. Gnome-lijn: Steel-vorm = urban areas, ijsvorm overwogen (IDEEEN.md); geslacht open.

### [v0.0.688] - Gnomad: omlijning volgens Dragonfly Cave
- Na Jordi's feedback over te veel zwart: r8 (zwart in snor, haarpluk, armen naar tinten), r9 (snorrand bruin i.p.v. roze: "dat moet een kleur zijn die bij de snor past juist"), r10 (hele sprite volgens de Dragonfly Cave-gids: eigen outline base per onderdeel, zwart alleen aan de schaduwkant), r11-A (geen zwart meer onder neus en snor) + 1 verdwaalde pixel. Zwart 18,2 → 12,3 %. `gnomad/af/gnomad.png` en overzichtsvel bijgewerkt. Les in GEMINI.md: omlijning in de eigen tint, DC-regel citeren.

### [v0.0.689] - Merge naar main
- Main (Lunatone-evolutie bloedmaan, Solrock-corona, Krickestro, vuurduivel fase 2) samengevoegd met de gnome-lijn (Gnomini, Gnomad); onze secties hernummerd naar v0.0.682–688. Overzichtsvel opnieuw gegenereerd.

### [v0.0.690] - Gnomini: omlijning volgens Dragonfly Cave
- Jordi: "Gnomini mag trouwens ook nog wel een dragonflycave keuring ja". r6-A (binnenlijnen in de eigen tint, zwart alleen aan de schaduwkant/buitenrand; zwart 14,8 → 8,4 %); varianten B/C met zwart bij de neus afgewezen; vergeleken met de Grumpig-snuit. `gnomini/af/gnomini.png` en overzichtsvel bijgewerkt. Werkwijze: Dragonfly Cave-omlijning verplicht in de eindkeuring (SPRITE_WERKWIJZE stap 7); les in SPRITE_KERN: eerst meten, dan beweren.
- Neus nagemeten op Popplio (lijn rondom donkerste eigen tint, zwart alleen aan de buitenrand): af = r6-A. Les in SPRITE_KERN.
- Correctie: Jordi wil de Gnomini met zwarte omlijning terug ("daarna is alles fout gegaan"); alleen de neuslijn aangepast zoals Popplio (zwart aan de buitenrand, donkerroze tegen muts/lijf, 27 px). af = `sprite_r9/gnomini.png`; r6–r8 vervallen.
- Gnomini r10: neusomlijning precies zoals Popplio (zwart van linksmidden via linksonder tot onder-midden, donkerroze bovenom en rechts, 1 px). Jordi: "kijk eindelijk" → af = `sprite_r10/gnomini.png`.

### [v0.0.691] - Regional Baltoy-lijn: besluiten + Gemini-prompt Baltoy r1
- Besloten (Jordi, 22 nov): inspiratie Tiwanaku-monoliet; Rock/Psychic voor Baltoy en Claydol (de levende tempel krijgt een andere typing); "moet herkenbaar zijn vanwege de ogen, het silhouet mag veranderen". `docs/concept/sprites/baltoy_regional/SPEC.md`, IDEEEN.md bijgewerkt.
- Startprompt Baltoy r1: `docs/concept/sprites/baltoy_regional/gemini/PROMPT_baltoy_r1.md` (frontaal, spleetogen in rode band + rond borstoog).

### [v0.0.692] - Regional Baltoy r1 afgekeurd
- r1 bewaard (`docs/concept/sprites/baltoy_regional/gemini/baltoy_r1.png`). Jordi: "dit is geen pokemon sprite, niet driekwart, geen goede vorm en totaal geen baltoy". Keuzes voor r2 (vorm deels monoliet, alleen tekst) in SPEC.md.
- Jordi: wat van Baltoy blijft = "die ronde ogen met een streep erin met het rode patroon erboven". Prompt r2: `docs/concept/sprites/baltoy_regional/gemini/PROMPT_baltoy_r2.md`.
- r2 (`baltoy_regional/gemini/baltoy_r2.png`): Jordi "nu is die herkenbaar baltoy"; maattest 64/48 px in `baltoy_regional/maattest/`.
- Jordi over r2: "dus dan moet de vorm veranderen en dan moet de band robuuster" → prompt r3 (`baltoy_regional/gemini/PROMPT_baltoy_r3.md`).
- r3 (`baltoy_regional/gemini/baltoy_r3.png`): Jordi "hij is nog herkenbaar baltoy".
- Prompt r4 (trapmotief in de band, pijlerlijf): `baltoy_regional/gemini/PROMPT_baltoy_r4.md`.
- r4 (`baltoy_regional/gemini/baltoy_r4.png`).
- Prompt r5 (levendiger): `baltoy_regional/gemini/PROMPT_baltoy_r5.md`.
- r5 (`baltoy_regional/gemini/baltoy_r5.png`).

### [v0.0.693] - Regional Baltoy: frontsprite r1–r3
- Jordi: "ga maar bouwen dan" → model r5 bevroren (`baltoy_regional/referenties/gemini_gekozen_r5.png`), punt mag in de sprite aan het lijf.
- r1 (maker, schrappen naar 47×48), keuring BIJNA; r2 (5 benoemde reparaties), keuring BIJNA + eindkeuring PASS; r3 = r2 + 6 lijnpixels (Claude). Kandidaat: `baltoy_regional/sprite_r3/naast_model.png`.
- r4A (34×34) te veel hertekend (Jordi: "ik zie dat heel veel opnieuw getekend is" · "niet de bedoeling"); r5 vanaf de kale 2×-reductie. Les in GEMINI.md.
- r5 (kale 2×-reductie + 48 px): Jordi "hij is best prima" + punten voor r6 (lijnen, kleur/schaduw, hoofd 1 px langer).

### [v0.0.694] - Regional Baltoy: frontsprite r5–r13
- r5: opnieuw vanaf de kale 2×-reductie (34×35) met alleen technische reparaties uit de bronpixels; Jordi: "hij is best prima" + afwerkpunten.
- r6–r8: hoofd 1 px langer, zachtere lijnen, steenramp na een studie van blokvormige Pokémon (`sprite_r7/studie.md`), lijnen wisselen van tint.
- r9–r10: lijfreliëf naar Tiwanaku (A handen/kero/staf, B getrapte gordel, C chakana), in driekwart; Jordi koos B.
- r11–r12: armen en stekel met volume, stekel weer leesbaar, mondpixels weg. Eindkeuring BIJNA → 31 pixels → r13 (kandidaat).

### [v0.0.695] - Regional Baltoy: stekel en eindkeuring (r14–r19)
- Stekel: vormprobeersels (r14), tolpunt per laag uit het model (r15–r16); Jordi: "anders gewoon van de originele baltoy pakken" → r17 = r13 + de tolpunt van de Gen 3-Baltoy 1-op-1 in steentinten; Jordi koos 1 px naar links (r18).
- Eindkeuring Dragonfly Cave r18: PASS met 1 pixel → r19 (`docs/concept/sprites/baltoy_regional/sprite_r19/baltoy_r19.png`, kandidaat). Lessen in GEMINI.md.
### [v0.0.696] - Idee: Emolga-evolutie (wingsuit)
- Jordi's idee voor een Emolga-evolutie gebaseerd op wingsuit flying vastgelegd in `docs/concept/IDEEEN.md`.

### [v0.0.697] - Emolga-evolutie: besluiten + Gemini-prompt r1
- Jordi's besluiten in `docs/concept/sprites/emolga_evo/SPEC.md`; Gemini-prompt r1 in `emolga_evo/gemini/PROMPT_r1.md`.

### [v0.0.698] - Emolga-evolutie: Gemini-prompt r2
- Feedback op r1 in `emolga_evo/SPEC.md`; prompt r2 zonder bijlage, super groot wingsuit, aerodynamisch, steilere duik, Emolga's echte kleurpatroon.

### [v0.0.699] - Emolga-evolutie: Gemini-prompt r3
- Feedback op r2 in `emolga_evo/SPEC.md`; prompt r3: langere puntoren, langwerpig lijf vastgegroeid aan de vleugels, langere poten, aerodynamisch buikpatroon, visorkleur rond de ogen i.p.v. wangen.

### [v0.0.700] - Emolga-evolutie: aanpak r4
- r3 afgekeurd; r4 vertrekt van r2 als bijlage met max. 2 wijzigingen per ronde (`emolga_evo/gemini/PROMPT_r4.md`).

### [v0.0.701] - Emolga-evolutie: prompt r4 naar het Skinguin-voorbeeld
- `emolga_evo/gemini/PROMPT_r4.md` herschreven als nieuwe startprompt in Skinguin-opbouw (geen bijlage); les in `docs/lessen/GEMINI.md`.

### [v0.0.702] - Emolga-evolutie: prompt r5
- Feedback r4 in SPEC; `PROMPT_r5.md`: verhoudingen in maten, oogpatroon als vachttekening.

### [v0.0.703] - Emolga-evolutie: prompt r6 (colugo) + fruitvampier-idee
- `emolga_evo/gemini/PROMPT_r6.md`: colugo als anatomie. Jordi's idee fruitvampier als 3e vorm van de Emolga-lijn in IDEEEN.md.

### [v0.0.704] - Emolga-evolutie: prompt r7 (reuzenvliegende eekhoorn)
- r6 (colugo) "vrij ok"; `PROMPT_r7.md` met Petaurista als anatomie.

### [v0.0.705] - Emolga-evolutie: r7 + idee fase 3
- r7 (Petaurista) minder goed; fase 3 fruitvampier op zijn kop met gesloten vleugels voorgesteld door Jordi (IDEEEN.md).

### [v0.0.706] - Emolga-lijn fase 3: Gemini-prompt r1
- `docs/concept/sprites/emolga_evo_fase3/` (SPEC + prompt r1: fruitvampier op zijn kop, vleugels gesloten).

### [v0.0.707] - Emolga-lijn fase 3: prompt r2
- r1 te compact; r2 lang en slank.

### [v0.0.708] - Emolga-lijn: 2 evoluties
- Fase 3 fruitvampier r2 "gaat lukken"; Emolga krijgt 2 evoluties (Jordi).

### [v0.0.709] - Emolga-lijn fase 2: r6 gekozen
- r6 (colugo) is het design voor fase 2; draaiproeven en bijstuurprompt voor de duik. Fase 3 = fruitvampier.

### [v0.0.710] - Vleermuislijn vervalt
- Fruitvampier = fase 3 van de Emolga-lijn (Electric/Flying); POKEMON.md, IDEEEN.md en SPEC bijgewerkt.

### [v0.0.711] - Emolga-lijn fase 2 (wingsuit-colugo): twee frontsprites af
- Model Gemini r6b (duikvlucht). Gebouwd als het model 1-op-1 (`emolga_evo/af/model.png`) en met alleen de kop 1,4× vergroot (`af/kop14.png`, Jordi: "bouw maar het originele gemini model en A net allebei"; overlap met het lijf mag zoals bij de Sunflora-evolutie).
- Maker r1, keurder (A0 BIJNA, A PASS), r2 (zebra gezicht, vachttint), eindkeuring Dragonfly Cave r2 → r3 (oog/pupil zwart, hand, tint): beide PASS.
- Ter info (eindkeuring): voorste vleugel bijna egaal geel en zwarte binnenlijnen, trouw aan het model; gezicht leest beter in de versie met de grote kop.

### [v0.0.712] - Emolga-lijn fase 2: keuze
- Jordi kiest de versie met de originele kop (`emolga_evo/af/model.png`); vergelijking naast het model in `af/naast_model.png`.

### [v0.0.713] - Emolga-lijn fase 2: buikonderrand
- 5 pixels van de buikonderrand naar de curve van het model (Jordi: "hele subtiele wijzigingen"); `af/model.png` = sprite_r4.

### [v0.0.714] - Emolga-lijn fase 2: terug naar r3
- r4 (buikrand) gaf te dikke hoekjes; `af/model.png` weer r3. Rastervergelijking model | r3 | r4 in `sprite_r5/raster_buik.png`.

### [v0.0.715] - Emolga-lijn fase 2: 3 pixels van Jordi
- Buik: (40,41) zwart, (31,50) lichtgrijs, (28,52) donkergrijs zoals in het model; `af/model.png` = sprite_r6.

### [v0.0.716] - Emolga-lijn fase 2: eindkeuring
- Eindkeuring r6 BIJNA (open rand); (31,51) zwart (ook Jordi's idee) → r7 PASS. `af/model.png` = sprite_r7.

### [v0.0.717] - Emolga-lijn fase 2 (wingsuit-colugo): frontsprite af
- Kleurrondes r8–r12 na Jordi's feedback ("klopt die echt al aan de kleurtinten?", "erg effen", "nog steeds een effen vlak"): donkere ramp 38/64/98 koel, volume in kop, oor, lijf, donkere band en bovenbuik (glans + index 10 (140,152,172)), schaduw op de gele vleugel; r12 haalt het donkere zilver onder het handje weg. Vorm/omlijning sinds r3 ongewijzigd (op Jordi's 4 buikpixels na).
- `emolga_evo/af/model.png` = r12; op het overzichtsvel bij "Evolutions" als "Wingsuit-colugo (Emolga)" (naam open).


### [v0.0.718] - Merge naar main
- Emolga-lijn (fase 2 af, fase 3-prompts) samengevoegd met main (Gnomini-omlijning, regional Baltoy); onze secties hernummerd naar v0.0.696–717. Overzichtsvel opnieuw gemaakt.
### [v0.0.719] - Gnometrotter: drie vormen (Rock, Ice, Grass) + twee hybrides, 5 eindsprites
- Gnome-lijn fase 3 besloten: Gnometrotter met 3 vormen, Fairy/Rock (rock gnome), Fairy/Ice (deep gnome), Fairy/Grass (forest gnome); Flying en Steel vervallen; BG3 als kleine referentie (IDEEEN.md → Gnome-lijn).
- Ontwerp Rock via Gemini r1–r8: hele lichaam van steen met behoud van de kleurpatronen, opbouw uit losse rotsstukken (Regirock-idee), voorovergebogen oude wandelaar met stok, stenen baard/muts/riem/rugkam/zolen. Model `gnometrotter_rock/r8/`.
- Ice en Grass met Rock r8 als bijlage (zelfde pose en maat, Wormadam-principe), plus hybride modellen: het ijs-/houtlijf uit de eerste versies geknipt en geplakt binnen de omtrek (`*/hybride/`).
- 5 frontsprites (64×64, zelfde verkleining en palet voor zwart/roze/blauw, zelfde voetlijn): Rock `gnometrotter_rock/sprite_r4/`, Ice `gnometrotter_ice/sprite_r3/`, Grass `gnometrotter_grass/sprite_r3/`, Ice hybride `gnometrotter_ice/sprite_hybride_r2/`, Grass hybride `gnometrotter_grass/sprite_hybride_r2/`; alle vijf met eindkeuring (Dragonfly Cave-omlijning) en reparaties. Overzicht: `gnometrotter_rock/eindsprites/vijf_eindsprites.png`.
- Ice: het gat bij de mutspunt is dichtgemaakt (open las als oog); open variant in `gnometrotter_ice/sprite_r2/gnometrotter_ice.png`.

### [v0.0.720] - Gnometrotter Rock: frontsprite af
- Gnometrotter (Rock-vorm, Fairy/Rock): frontsprite af (`docs/concept/sprites/gnometrotter_rock/af/gnometrotter_rock.png` = sprite_r15), op het overzichtsvel (New, na Gnomad). Model Gemini r8; vormen bevroren op r7b; daarna alleen belijning/tinten/schaduw (r8–r11, eindkeuring PASS), ronde neus (r12) en Jordi's krabbel per pixel (r15). Ice en Grass volgen op dezelfde manier.
- Definitieve eindkeuring Gnometrotter Rock r15: PASS zonder reparaties (`gnometrotter_rock/keuring_r15/`). Overdracht voor Ice/Grass: `gnometrotter_rock/OVERDRACHT_ICE_GRASS.md`.
- Gnometrotter Rock toch nog niet af (Jordi: "nee die is nog niet af" · "dat is nog niet mooi"); laatste stand sprite_r16.

### [v0.0.721] - Gnometrotter Rock af (r17)
- Na r15: neusboog 1 px (r16) en in zeer donker roze i.p.v. zwart (r17; index 12, blauw hooglicht → 11). Jordi: "links is af nu". In `af/` en op het overzichtsvel.

### [v0.0.722] - Merge naar main
- Branch `ccr-e4619ef4-kb7349` (gnome-lijn, Gnometrotter Rock) naar main; conflicten in CHANGELOG/CLAUDE.md/GEMINI.md samengevoegd, overzichtsvel opnieuw gemaakt.

### [v0.0.723] - Emolga-lijn fase 3 (fruitvampier): frontsprite af
- Gemini r1–r9 (`emolga_evo_fase3/gemini/`): Moche vervalt ("gewoon een normale fruitvampier. maar wel duidelijk maken dat die in de emolga lijn zit"); vleugels openvallen (r7–r9) was fout, r4/r6 "de beste qua vorm"; "het moet niet geel worden om maar geel te hebben".
- Model = r6 met het lijf per script 25% breder (`model/model.png`, ±26×64 px); sprite via verkleining (maker r1–r3), keuring r2 BIJNA → r3, eindkeuring (Dragonfly Cave, A_geel) BIJNA → 35 px belijning → r4.
- Jordi koos A_geel: leigrijze oogvlek (fase 2), zwarte kap met V, geel voorhoofdvlekje. `af/fruitvampier.png`, lijnoverzicht `af/lijn.png`; op het overzichtsvel als "Fruitvampier (Emolga)" (naam open).
- Jordi: "de designs zijn tof, het enige waar ik over twijfel is of fase 2 evolved in 3 of naast elkar komen te staan, maar dat is iets voor mij om te bedenken."

### [v0.0.724] - Gnometrotter Ice af, Rock met Ice-neus
- Ice en Grass niet op de Rock-sprites gebouwd ("want alle rock versies vertalen niet goed"), geen knip- en plakwerk: Ice vanaf `gnometrotter_ice/sprite_r3`, Grass vanaf `gnometrotter_grass/sprite_hybride_r2` (Jordi).
- Gnometrotter Ice: r4–r9 (gesp weg, rechterschouder rond, linkerhand = Rock, lijf ijsfacetten uit het model, benen rustig met één barst per dij, muts los van het rugijs, haar), eindkeuring r9 BIJNA → r10 met 13 lijnpixels; frontsprite af (`gnometrotter_ice/af/`), op het overzichtsvel.
- Gnometrotter Rock: neus van Ice r9 1-op-1 overgenomen (Jordi: "mag direct gecopy paste worden naar rock") → sprite_r18 = af.
- Gnometrotter Grass: r4–r13 (neus/schouder/linkerhand = Rock, romp 2 gebogen plankennaden, benen met volume, stok/muts/baard herkleurd, groenpalet 5/12–14 herverdeeld, muts-bladeren naar een studie van Sewaddle/Shiftry/Chikorita e.a.); nog niet af.

### [v0.0.725] - Merge naar main
- Branch `claude/gallant-allen-ifpm5k` (Gnometrotter Ice af, Rock-neus, Grass tussenstand) naar main; conflicten in CHANGELOG/CLAUDE.md/GEMINI.md naar de main-versie, overzichtsvel opnieuw gemaakt.

### [v0.0.726] - Gnometrotter Grass af; gnome-lijn af
- Gnometrotter Grass: r14–r16 muts (grote blad bevroren, overige bladeren opnieuw uit de lijnen van het model; onderblad naar Jordi's krabbel), eindkeuring r16 BIJNA → r17 met 11 lijnpixels; frontsprite af (`gnometrotter_grass/af/`), op het overzichtsvel (Jordi: "akkoord").
- Daarmee is de hele gnome-lijn af: Gnomini, Gnomad, Gnometrotter Rock/Ice/Grass.

### [v0.0.727] - Merge naar main
- Branch `claude/gallant-allen-ifpm5k` naar main.

### [v0.0.728] - Regionale Claydol: frontsprite af
- Ontwerp via Gemini (r1–r10, `docs/concept/sprites/baltoy_regional/gemini/`): Zonnepoort/Stafgod-figuur → Claydol-schotelkop met oogring → krans van oogbolletjes; Jordi koos r3 als basis.
- Sprite: Gemini r3 ongewijzigd omgebouwd (`claydol_gemini_r3/`), onderkop terug na "rustiger = pixelblur", tinten onderin warmer (palet B), krans . - . - (stipjes uit r6), eindkeuring Dragonfly Cave.
- Twee ogen (Jordi: drie ogen staan van voren gek): samengestelde koppen werden een lappendeken; Gemini-bewerkingen van de eigen sprite tekenden alles opnieuw; doorbraak = de kop van Gemini r10 (één bron) op ons r3-ontwerp (`claydol_r10kop/`), daarna neus en ogen uit de 3-ogenversie, rode lijn om het rechteroog, kop- en lijfshading, eindkeuring (alleen tinten), voeten met eigen ronding, rechtervoet 1 rij korter.
- Af: `docs/concept/sprites/baltoy_regional/claydol_af/claydol_regional.png` (+ `_8x`), op het overzichtsvel (Regional forms).
- Les bovenaan `docs/lessen/SPRITE_KERN.md`: "rustiger maken" = pixelblur; lessen in `GEMINI.md`.

### [v0.0.729] - Regionale Pincurchin: ontwerpkeuzes en Gemini-prompt
- Jordi (23 nov): Poison/Rock; "hybride, lijkend op een soort onderwater mijn" (pencil urchin + zeemijn); Pincurchins gezicht.
- `docs/concept/sprites/pincurchin_regional/SPEC.md` en `gemini/PROMPT.md` (v1, bijlage = Pincurchins sprite 8× voor het gezicht). IDEEEN.md en POKEMON.md bijgewerkt.

### [v0.0.730] - Regionale Pincurchin: frontsprite af (+ merge main)
- Model: Gemini v8 (v1–v8 met Jordi: bruin lijf, donkerrode gladde potloodstaafjes, dicht en lang, zeemijn met 3 contacthoorns en een naad). Gezicht = Pincurchins eigen ogen en mond, 1-op-1 uit zijn sprite: linkeroog smaller (kolom geschrapt, pupil heel), rechteroog 1 px lager, mond 115 % bovenop de naad met lijf tussen mond en ogen (V1).
- Eindkeuring Dragonfly Cave (schaduw, kleurtinten, belijning): 29 px gerepareerd, middenrood iets lichter (B). Af: `docs/concept/sprites/pincurchin_regional/af/pincurchin_regional.png`; op het overzichtsvel (Regional forms). Alles in `pincurchin_regional/SPEC.md`.

### [v0.0.731] - Regionale Pincurchin: naam en evolutie
- Jordi: "blijft pincurchin, geen evolutie". Vastgelegd in `pincurchin_regional/SPEC.md`, POKEMON.md en Stand van zaken.
### [v0.0.732] - Ontwerplijst opgeschoond
- Geschrapt (Jordi, 23 nov): wilde lijn vicuña → guanaco, carnavalspauw.
- Fire/Water-Pokémon van de lijst: gedaan (onderwater-Oddish-lijn).
- Bijgewerkt in `TODO.md`, `IDEEEN.md`, `POKEMON.md`.

### [v0.0.733] - Steel/Cosmic-lijn (satelliet): concept + prompt fase 1
- Besloten met Jordi (23 nov): pure machines met één oog; Spoetnik-bolletje → satelliet → ruimtestation (groter en complexer, zoals Magneton); geen Zuid-Amerika-link nodig; nu alleen designs.
- `docs/concept/sprites/satelliet_lijn/SPEC.md` en Gemini-prompt fase 1 r1.

### [v0.0.734] - Satelliet-lijn fase 1 (Spoetnik): frontsprite af
- Steel/Cosmic-lijn (Jordi, 23 nov): pure machines met één oog; Spoetnik-bolletje → satelliet → ruimtestation; fase 1 wordt onderdeel van fase 2 en 3.
- Gemini-model r7 gekozen (r1–r7 in `satelliet_lijn/fase1/gemini/`), in het model korte 5e antenne weggehaald en onderste antenne verlengd (`fase1/model/`).
- Sprite: r1–r3 (1548 px, eindkeuring PASS), daarna op Jordi's verzoek verkleind naar ±985 px (r4, eindkeuring PASS). Bol rond (≤0,71 px), geen onnodig zwart, antennes ≥2 px.
- `fase1/af/satelliet_fase1.png`; op het overzichtsvel (sectie New).

### [v0.0.735] - Merge naar main
- Branch `claude/fervent-euler-uckbbn` (ontwerplijst opgeschoond, satelliet-lijn fase 1 af, prompt fase 2) samengevoegd met main; conflicten in CHANGELOG/CLAUDE/TODO/GEMINI/overzichtsvel opgelost (beide kanten behouden, versies hernummerd naar 0.0.732–734).

### [v0.0.736] - Idee Capybarrel
- `docs/concept/IDEEEN.md`: nieuw kopje "Capybarrel" met Jordi's idee en de eerste voorstellen (alles open).

### [v0.0.737] - Capybarrel: niet Normal/Water
- `IDEEEN.md`: Jordi wil Normal/Water vermijden (Bibarel, die nog een evolutie krijgt).

### [v0.0.738] - Capybarrel: Normal
- `IDEEEN.md`: Capybarrel begint als puur Normal (Jordi); evolutie open.

### [v0.0.739] - Capybarrel: ook evolutie niet Normal/Water
- `IDEEEN.md`: Jordi's correctie vastgelegd.

### [v0.0.740] - Capybarrel: geen Water
- `IDEEEN.md`: geen Water-type in de Capybarrel-lijn (Jordi).

### [v0.0.741] - Capybarrel: geen water als thema
- `IDEEEN.md`: ook geen water-concepten; nieuwe voorstellen (candombe-trommel, buskruitvat, wijnvat).

### [v0.0.742] - Capybarrel: evolutie groeit uit de ton
- `IDEEEN.md`: Jordi's idee dat de evolutie uit de ton groeit.

### [v0.0.743] - Capybarrel: nieuwe evolutie-ideeën
- `IDEEEN.md`: Jordi's citaten (ton gaat kapot, niet overtuigd) en vier nieuwe voorstellen.

### [v0.0.744] - Capybarrel: visuele evolutie-ideeën
- `IDEEEN.md`: drie voorstellen die als design werken.

### [v0.0.745] - Capybarrel: evolutie wordt een houten kart
- `IDEEEN.md`: Jordi's besluit (het hout evolueert mee tot een houten autotje, lichaamsdelen steken uit).

### [v0.0.746] - Capybarrel-evolutie: puur Normal
- `IDEEEN.md`: de kart-evolutie is puur Normal (Jordi).

### [v0.0.747] - Capybarrel: 2 fases
- `IDEEEN.md`: lijn van 2 fases (Jordi).

### [v0.0.748] - Capybarrel: Gemini-prompts r1
- `docs/concept/sprites/capybarrel/gemini/PROMPTS.md`: twee varianten (lijf ís de ton / zit in de ton).

### [v0.0.749] - Capybarrel: r1-feedback en prompt r2
- `capybarrel/gemini/`: r1 variant B bewaard, Jordi's feedback en prompt r2 (lopend op vier poten, ton om het lijf).

### [v0.0.750] - Capybarrel: prompt r3
- `capybarrel/gemini/`: r2 bewaard, Jordi's feedback ("meer pokemon stijl, kijk naar andere regional rodents") en prompt r3.

### [v0.0.751] - Capybarrel: r3 op het oog na goed
- `capybarrel/gemini/r3/`: r3 bewaard; Jordi: "ok op oog na vind ik hem prima".

### [v0.0.752] - Capybarrel: prompt r4 (oog)
- `capybarrel/gemini/PROMPTS.md`: Jordi's oogwens en een prompt die alleen het oog verandert.

### [v0.0.753] - Capybarrel: frontsprite af
- Capybarrel (Normal, fase 1 van 2): frontsprite af in `docs/concept/sprites/capybarrel/af/` (64×64 + 8×). Naar Gemini r3 (capibara op vier poten met een liggende houten ton om het lijf), blije oog overgenomen uit Flareon met zwart rondje (Jordi: "doe maar het blije oog"), vacht r6b (Jordi: "akkoord ... r6b").
- Rondes: maker r1–r6 (oogstudie, keurderreparaties, hoepels 3 px), keurder PASS (r5), Dragonfly Cave-eindkeuring (r6: belijning, schaduw poten/romp, sprite lichter); vachtkleur r6b door Claude bruiner gemaakt (r6 werd zalmroze).
- Op het overzichtsvel (sectie New). Fase 2 (houten kart, puur Normal) nog te ontwerpen.

### [v0.0.754] - Levende Inca-tempel: start ontwerp
- Nieuwe ontwerpmap `docs/concept/sprites/tempel/` met `SPEC.md`: Jordi's idee letterlijk (static encounter, groot zoals Snorlax, Ghost/Rock, fake-out als ingang) en zijn keuzes: trapeziumdeur + nissen, deur = mond, geen ledematen, ogen = licht uit gaten in de architectuur.
- Gemini-prompt v1 in `tempel/gemini/PROMPT.md`; `IDEEEN.md` bijgewerkt.

### [v0.0.755] - Levende Inca-tempel: frontsprite-kandidaat
- Ontwerp via Gemini r1–r7 (tempel gelaagd tegen een bergwand naar Jordi's Inca Trail-foto's, ingang = mond, lichtende raampjes = ogen); r7 bevroren als model.
- Frontsprite r1–r7 in `docs/concept/sprites/tempel/sprite/`; keurder- en eindkeuring (Dragonfly Cave) verwerkt. Kandidaat `sprite/r7/tempel.png`, wacht op Jordi.

### [v0.0.756] - Levende Inca-tempel: frontsprite af
- Ogen op Jordi's aanwijzing ("teveel vierkantjes die niet mee gaan met het perspectief"): trapeziumvormig raampje in de donkere steentint, donkere diepte links, licht rechts, lichtkleur goud (Jordi's keuze uit geel/goud/groen/cyaan/paars).
- `docs/concept/sprites/tempel/af/tempel.png`; op het overzichtsvel (sectie New). Naam, data en plek nog open.
- Lessen in `docs/lessen/GEMINI.md` (gebouw-Pokémon, ogen van een gebouw).

### [v0.0.757] - Levende Inca-tempel: kleurronde (Dragonfly Cave)
- Op Jordi's feedback ("meer mos", "veel effen vlakken, weinig kleurtinten, schaduw is niet goed, belijning kan nog net wat beter"): kleurrondes k1–k3, vorm/ogen/deur diff 0. Mos verdubbeld (3 tinten), steen 6 tinten van warm naar koel, tint per steen, slagschaduw, bergwandfacet; gebroken ruïneblok naast de middelste gevel gelijnd als de gevel (Jordi). Eindkeuring PASS na k3.
- `tempel/af/tempel.png` vervangen; overzichtsvel bijgewerkt.

### [v0.0.758] - Levende Inca-tempel: zijvlakken en perspectief
- Op Jordi's omcirkelde zones ("teveel effen vlakken ... lijkt gewoon willekeurig gedaan ... daardoor leest het perspectief niet goed"; "dus puur kleurtinten, schaduw, lijnen"): kleurrondes k4–k6. Rechts nu de drie toonzones uit het model (lichte bovenranden, middengrijze zijvlakken met grote stenen, gladde donkere bergwand), gevelplaten met lichte nok, streep naast de deur als doorlopende steenlaag. Keurder PASS (k5); vorm, ogen, deur, mos en linkerhelft diff 0.
- `tempel/af/tempel.png` vervangen; overzichtsvel bijgewerkt; les in SPRITE_KERN.

### [v0.0.759] - Levende Inca-tempel: volume per steen
- Op Jordi's vraag "zijn de vakjes nog steeds niet te effen?": kleurrondes k7–k8, elke steen licht linksboven en sikkel rechtsonder (2 px bij grote stenen) binnen het toonbereik van zijn vlak, vlekjes uit het model, banding in het onderblok weg. Toonzones, lijnen, mos, ogen en deur diff 0. Keurder PASS.
- `tempel/af/tempel.png` = k8; overzichtsvel bijgewerkt.

### [v0.0.760] - Levende Inca-tempel: bergwand, poort en latei
- Jordi's punten na k8: donkere bergwandvlakken niet meer effen (volume per steen binnen de donkere zone, geen diagonalen, kleine stenen zonder putje), poort volgens de regels (selout aan de lichtkant, zwart alleen rechts/onder), latei steekt rechts 2 px uit zoals in het model. Keurder PASS (k11).
- `tempel/af/tempel.png` = k11; overzichtsvel bijgewerkt.

### [v0.0.761] - Levende Inca-tempel: poort rechts
- Jordi: "de rechterkant van de mondpoort iets teveel gedaan ... met rechte lijnen" en "horen die lijnen ... nog zwart te zijn?": rechterstijl schuin zoals het model, parallelle voegen ernaast weg, poortlijnen (binnenlijnen) niet meer zwart maar de donkerste warme steentint. Keurder PASS (k13).
- `tempel/af/tempel.png` = k13; overzichtsvel bijgewerkt.

### [v0.0.762] - Levende Inca-tempel: latei schuin
- Jordi: "de bovenste lijn volledig horizontaal": latei in perspectief zoals het model (2 px daling naar rechts, onderlijn en overstek mee). `tempel/af/tempel.png` = k14; overzichtsvel bijgewerkt.

### [v0.0.763] - Levende Inca-tempel: topgevels
- Jordi: bovenste lijn "volledig horizontaal" (bovenin de sprite): linkerpunt en dal van de topgevels als silhouet (k15). `tempel/af/tempel.png` = k15; overzichtsvel bijgewerkt. Jordi: "geen probleem".

### [v0.0.764] - Bibarel-evolutie: frontsprite af; regionale Baltoy af; overzichtsvel
- **Bibarel-evolutie** (Water/Fighting, bouwvakker-bever, fase 3): ontwerp via Gemini r1–r10 (bouwvakker alleen via lichaam: helm = kop, tuinbroek = vachtpatroon, potloodstam, pylonstaart oranje/wit, kraag van Bibarel, witte tanden); model r10 bevroren, staart 8 natieve px achter het lijf; tuinbroekvorm uit Gemini r5 in de kleuren van r10. Frontsprite r1–r19: keuringen, eindkeuring Dragonfly Cave, studie Gen 3 (Kangaskhan, `_gba`) en de beste vier eigen sprites (Dundragoon, Princadee, Zapacha, Skinguin). Af: `docs/concept/sprites/bibarel_evo/af/bibarel_evo.png` (= r19), op het overzichtsvel. Naam en evolutiemethode open.
- **Regionale Baltoy** af (`baltoy_regional/af/`, = r19) en op het overzichtsvel.
- Overzichtsvel: Solrock-evolutie als Rock/Cosmic (Solrock zelf is Rock/Cosmic sinds 21 nov).
- TODO: opknapronde sprites met de beste vier als maatstaf.
- Lessen: Gen 3-referentie = `anim_front_gba.png` + `normal_gba.pal` (SPRITE_KERN); kritiek van Jordi als checklist per ronde; eindkeuring toetst ook textuur; "kijk hoe die sprites het doen" = overgangen en lijntinten, niet palet of lijnposities (GEMINI.md).

### [v0.0.765] - Mr. Prime: frontsprite af
- Eindvorm van de regionale Mime-lijn (Mime Jr. → bokser-Mr. Mime → Mr. Prime), Fighting/Psychic: oude gentleman in schermuitval met wandelstok.
- Ontwerp: 10 Gemini-rondes (`docs/concept/sprites/mr_prime/gemini/`), model r9 gekozen (pose, snor, armpose, lijf).
- Sprite: 16 rondes + eindkeuring (Dragonfly Cave). Hoed, haarvleugels en zijhaar 1-op-1 van Mr. Rime, ogen van Gen 3 Mr. Mime (monocle geschrapt), ronde kop met de Mr. Mime-boog, koel blauwgrijs palet naar Alphyena, achterbeen gestrekt in uitval; niets opnieuw getekend.
- `docs/concept/sprites/mr_prime/af/`, op het overzichtsvel (Regional forms); alles in `mr_prime/SPEC.md`.
- Les in `docs/lessen/GEMINI.md`: latere Pokémon in vormen beschrijven, niet bij naam.

### [v0.0.766] - Regionale (jiujitsu-)Mr. Mime: ontwerp gestart
- Keuzes Jordi: Fighting/Psychic; gezicht + rode wangen, blauwe haarpieken en roze ballen blijven; blauwe gi met band; eerst alleen Mr. Mime, Mr. Prime later.
- `docs/concept/sprites/mrmime_regional/SPEC.md` en Gemini-startprompt r1 (`gemini/PROMPT.md`).

### [v0.0.767] - Regionale Mr. Mime: Gemini r1 afgekeurd, prompt r2
- r1 opgeslagen (`gemini/r1.png`); Jordi: geen willekeurige roze ballen, "mag echt wel wat anders", "zie galar mr mime". Nieuwe startprompt `gemini/PROMPT_r2.md`.

### [v0.0.768] - Regionale Mr. Mime: r3 en prompt r4
- r3 opgeslagen; Jordi: op zijn rug in driekwart, met de handen "get into my guard" gebaren, rode huid en kop, lichtblauwe vingertoppen en voeten, gele wangen, paarse "oren" blijven, zwarte band. Prompt `gemini/PROMPT_r4.md`; Jordi denkt nog na over het design.

### [v0.0.769] - Regionale Mr. Mime: r4 en prompt r5
- r4 opgeslagen (kleuren goed, ligt nog op zijn zij). Prompt `gemini/PROMPT_r5.md`: pose concreet (op de rug als een schildpad, kijker = tegenstander aan zijn voeten); huid terug naar de normale Mr. Mime-tint (Jordi: anders klopt Mr. Prime niet).

### [v0.0.770] - Regionale Mr. Mime: r5 en prompt r6 (de gi is het lijf)
- r5 opgeslagen (vogelvlucht, hoofd ondersteboven); les in `GEMINI.md`. Jordi twijfelt over "een Mr. Mime in een pak"; prompt r6: de gi is zijn eigen lijf, zoals bij Mr. Mime en Mr. Rime.

### [v0.0.771] - Regionale Mr. Mime: r6 en aanpak in twee stappen
- r6 opgeslagen (twee figuren). Prompt r7 stap A: eerst alleen het ontwerp in een staande pose, daarna de guard-pose met dat plaatje als bijlage.

### [v0.0.772] - Regionale Mr. Mime: idee geschrapt
- r7a (staand) had weer gewoon een gi aan; Jordi: "ik denk dat dit ontwerp het niet gaat worden". Daarna: "het hele idee bedoel ik". Geschrapt in SPEC, TODO en IDEEEN; Mr. Prime open. Les in `GEMINI.md`: geen bijlagen voorstellen.

### [v0.0.773] - Bokser-Mr. Mime: nieuw idee voor Mr. Prime, prompt r1
- Jordi koos de ouderwetse bokser ("rocky marciano achtig", heel anders dan Hitmonchan, niet Mr. Mime met handschoenen). Gedrongen silhouet met Mr. Mime-hoofd, crouch; prompt `mrmime_regional/bokser/PROMPT.md`.

### [v0.0.774] - Bokser-Mr. Mime: r1 en prompt r2
- r1 "best aardig idee"; r2: meer gentlemanly, zwart-wit palet, oren ver achterover, houding van Jordi's 19e-eeuwse boksersfoto (rechtop, één vuist vooruit, de andere tegen de borst).

### [v0.0.775] - Bokser-Mr. Mime: rondes r2–r4, posepoppetje en prompt r6
- r2 (zwart-wit, verkeerde pose), r3 (minder Mr. Mime, stoot), r4 (met Jordi's foto: mensenlichaam). Posepoppetje `bokser/pose_stickman.png` (grote kop, tonlijf, korte benen) als bijlage + Hitmongroove-verhoudingen in `bokser/PROMPT_r6.md`.

### [v0.0.776] - Bokser-Mr. Mime: r6–r10 en prompt r11
- Posepoppetje gaf de pose maar een plat poppetje (r6–r7); r9 palette swap; r10 (Mr. Mime niet genoemd) pose goed. Jordi: verschil via een V-patroon op de torso (borstspieren, geen mensenlijf), getapete vingers (5), haren iets meer achterover, heel klein snorretje, minder stocky. Prompt `bokser/PROMPT_r11.md`.

### [v0.0.777] - Bokser-Mr. Mime: frontsprite af
- Regionale Mr. Mime als ouderwetse gentleman-bokser (zwart-wit), fase 2 van Mime Jr. → bokser-Mr. Mime → Mr. Prime. Gemini-model r12 (pose naar Jordi's boksersfoto), daarna 24 spriterondes: kop op Mr. Mime-formaat met twee achterovergekamde kuiven, ronde Mr. Mime-romp en -schouderballen, armen en getapete vuisten uit r9, boksbroek, donkergrijze V rekenkundig 20° gedraaid voor de driekwarthoek (Jordi's idee).
- `docs/concept/sprites/mrmime_regional/bokser/af/bokser.png`; op het overzichtsvel bij de regional forms. Tweede type, naam en evolutiemethode open; Mr. Prime volgt in een nieuw gesprek.
- Lessen in `docs/lessen/GEMINI.md`: ligposes lukken niet met tekst, geen bijlagen voorstellen, geen half werk naar Jordi, makerrapport op "zelf getekend" lezen.

### [v0.0.778] - Merge naar main: Mr. Prime en bokser-Mr. Mime
- Branches `claude/loving-bell-swhg2l` (Mr. Prime af) en `claude/funny-ptolemy-meuol6` (bokser-Mr. Mime af) samengevoegd in main (Jordi: "ik zie mr mime nog niet, die is akkoord"). Changelogsecties van de bokser-branch hernummerd naar v0.0.766–777; overzichtsvel opnieuw gemaakt (bokser vóór Mr. Prime).

### [v0.0.779] - Satelliet (Steel/Cosmic-lijn fase 2): frontsprite kandidaat
- Model: Gemini r1 (Jordi: "best oke"), gespiegeld naar driekwart links, oog 1,5× door Claude. Gemini r2–r7 (kleinere panelen, driekwart, groter oog, lijf groter, panelen hoger, vanaf nul) afgekeurd; gemeten veranderde Gemini nooit de lijfmaat.
- Panelen zelf kleiner geschaald rond hun aansluitpunt (`paneel_varianten/`); 75 % kapte het lijf af, 80 % met ander anker (80b) niet.
- Sprite r1–r7: maker (model overnemen), keuring (BIJNA → 6 reparaties), eindkeuring Dragonfly Cave met omlijningsronde (PASS). Kandidaat met twee oogvarianten (a = model, b = één ring minder): `docs/concept/sprites/satelliet_fase2/voor_jordi_r7.png`, bestanden in `eindkeuring_r6/r7/`. Wacht op Jordi.
- Lessen in `docs/lessen/GEMINI.md` (verhoudingen, onderdeel kleiner zonder afkappen, spiegelen).

### [v0.0.780] - Satelliet (Steel/Cosmic-lijn fase 2): frontsprite af
- Na de kandidaat r7: oog b (één ring minder) en pupil p2 (kijkt naar de driekwart) gekozen; r8–r15 per onderdeel bijgewerkt, waarbij de vorm van het hoofd wegdreef (lens te groot, kap te bol); r16 het hoofd opnieuw vanaf het model op het 64-raster (`sprite/r16/modelraster.py`), antennes van r15 gehouden; r17–r18 paarse rand (= bovenrand van het kleine paneel) en tinten/schaduw uit het model; r19–r20 golvende rechtercontour; eindkeuring Dragonfly Cave (r21–r22: lijftintladder zoals Glalie, lenslijnen aan de lichtkant in eigen donkere tint, paneelrand doorlopend, kaprand schuin), PASS.
- Af: `docs/concept/sprites/satelliet_fase2/af/satelliet.png` (+ `_8x`), op het overzichtsvel (New). Naam en type van deze fase open; fase 1 (Spoetnik) is in een andere sessie af (`satelliet_lijn/fase1/af/`); palet nog niet afgestemd op fase 1.
- Lessen in `docs/lessen/GEMINI.md`: vorm na elke ronde toetsen op hetzelfde 64-raster als het model; "het gaat niet zo zeer erom dat elke pixel klopt, maar dat de vorm klopt".
### [v0.0.781] - Capykart: start fase 2 Capybarrel-lijn
- Fase 2 heet **Capykart** (Jordi): hoofd iets volgroeider, steekt uit een houten speelgoedwagentje, achterop drie of vier gestapelde houten blokken; puur Normal.
- Nieuwe map `docs/concept/sprites/capykart/` met `SPEC.md` en Gemini-prompt r1 (`gemini/PROMPTS.md`).

### [v0.0.782] - Capykart: r1 en prompt r2
- r1 werd een mijnkar met de capibara erin; Jordi: houten speelgoedautotje, de capibara ís de auto, alleen het hoofd steekt uit, blokken opgestapeld. Prompt r2 in `docs/concept/sprites/capykart/gemini/PROMPTS.md`.

### [v0.0.783] - Capykart: r2 en prompts r3A/r3B
- r2: houten speelgoedauto als lijf ("beter"); blokken stonden nog in twee stapels. Prompts r3A (derby car) en r3B (open houten autootje) met één blokkentoren; Jordi's foto's in `docs/concept/sprites/capykart/referenties/`.

### [v0.0.784] - Capykart: r3 en bijstuurprompt r4
- r3 goedgekeurd op één punt na: een groen driehoekig blok bovenop de toren en het blauwe blok dezelfde vorm als de andere twee (Jordi). Bijstuurprompt r4 in `docs/concept/sprites/capykart/gemini/PROMPTS.md`.

### [v0.0.785] - Capykart: r4 en bijstuurprompt r5
- r4 akkoord als basis. Jordi koos: gezicht en palet van Capybarrel (spritefase), hoepels terug, hoofd netjes laten overgaan in de auto. Bijstuurprompt r5 (overgang + hoepels); volgroeider hoofd (beige, ronder) nog in overweging.

### [v0.0.786] - Capykart: model r5
- Gemini r5 (hoofd gaat over in de houten auto, twee grijze hoepels, toren van vier blokken met groene driehoek): Jordi "als silhouet prima". Model in `docs/concept/sprites/capykart/referenties/model_r5.png`; volgroeider hoofd volgt in de spritefase.

### [v0.0.787] - Capykart: frontsprite af
- Capykart (Normal, fase 2 van de Capybarrel-lijn): frontsprite af in `docs/concept/sprites/capykart/af/` (64×64 + 8×). Naar Gemini r5; vacht B (dieper bruin), snuit uit het model, blije oog + wenkbrauw van Capybarrel, morrillo, tanden uit Bibarel, hout en hoepels in Capybarrel-kleuren, blauw blok met blauwgrijze zijkant.
- Rondes: maker r1–r6 (palet, kopvolume, wielen, kopvarianten V1–V3, tandvarianten T1–T3), keurder PASS (r3b), Dragonfly Cave-eindkeuring (r7, omlijning, silhouet diff 0).
- Op het overzichtsvel (sectie New). Daarmee is de Capybarrel-lijn af.

### [v0.0.788] - Capykart: frontsprite opnieuw af
- r7 (24 nov) door Jordi afgekeurd (weinig tint/schaduw, lijnen, blokken). Schaduwrondes r8–r16 met de hand werkten niet (rechte lijnen, plat, blurry, blokken hertekend).
- Opnieuw gebouwd volgens de Dundragoon-methode (r17: kale reductie van Gemini r5 in modeltonen, toren 100 % uit het model), daarna volledige Dragonfly Cave-eindkeuring (schaduw, kleurtinten, belijning; varianten a–e in `eindkeuring_dc/`).
- Kop: Capybarrel-oog; tanden en morrillo op verzoek van Jordi weggehaald; snuitplaat uit het model.
- `docs/concept/sprites/capykart/af/` vervangen en overzichtsvel bijgewerkt. Lessen: vast foutpatroon in `SPRITE_KERN.md`, eindkeuring = schaduw + belijning + kleurtinten in `SPRITE_WERKWIJZE.md`, maatstaf-sprites (Skinguin, Dundragoon, Zapacha, Princadee).

### [v0.0.789] - Merge naar main: Capykart
- Branch met de Capybarrel-lijn fase 2 (Capykart) naar main gemerged; overzichtsvel opnieuw gemaakt.

### [v0.0.790] - Idee: regionale Jynx als sirene
- `docs/concept/IDEEEN.md`: Jordi's idee voor een regionale Jynx naar de sirenes uit de Odyssee, met open vragen (vorm, type, Smoochum, band met de regio/Iara).

### [v0.0.791] - Regionale Jynx: keuzes; regel over de regio-link
- `IDEEEN.md`: regionale Jynx wordt een vogelvrouw zoals in de Odyssee, type Fairy (tweede type open); Smoochum blijft gewoon.
- `CLAUDE.md`: vaste regel dat niet elke Pokémon een link met Zuid-Amerika hoeft te hebben (Jordi).

### [v0.0.792] - Regionale Jynx: Fairy/Dark
- `IDEEEN.md`: type van de regionale Jynx (sirene) is Fairy/Dark (Jordi).

### [v0.0.793] - Regionale Jynx: kleurrichting
- `IDEEEN.md`: Jordi's kleurrichting voor de sirene-Jynx (mix van Jynx en oud-Griekse kleuren; Jynx herkenbaar maar echt anders).

### [v0.0.794] - Regionale Jynx: kleur voorstel 1
- `IDEEEN.md`: Jordi kiest kleurvoorstel 1 (vaas); haar en lippen een andere kleur dan Jynx, gezichtsvorm blijft, haarstijl mag passender bij een sirene.

### [v0.0.795] - Regionale Jynx: Gemini-prompt v1
- `docs/concept/sprites/jynx_regional/PROMPT.md`: eerste Gemini-prompt voor de sirene-Jynx (bruin haar; lipkleur, haarstijl en pose als voorstel van Claude gemarkeerd).

### [v0.0.796] - Regionale Jynx: r1 afgekeurd, prompt v2
- `jynx_regional/gemini/r1.png` afgekeurd (vogel met mensenhoofd, geen Jynx). Prompt v2 in `PROMPT.md`: Jynx-bouw als basis met de Gen 3-sprite als bijlage, sirene-elementen erin. Les in `docs/lessen/GEMINI.md`.

### [v0.0.797] - Regionale Jynx: prompt v3
- `jynx_regional/PROMPT.md`: r2 bewaard; prompt v3 = v2 + zingend/lokkende blik, rustig verenkleed zonder borstmotief, weinig detail (Jordi akkoord; onderlijf-als-vogel afgewezen).

### [v0.0.798] - Regionale Jynx: prompt v4
- r3 bewaard; prompt v4 zonder vaasverwijzingen, kleuren als hexcodes (Jordi). Les in `docs/lessen/GEMINI.md`.

### [v0.0.799] - Regionale Jynx: r4 (design ok), prompt v5
- r4: design ok volgens Jordi; prompt v5 draait naar driekwart en maakt de blik minder slaperig (r4 als bijlage).

### [v0.0.800] - Regionale Jynx: model gekozen
- `jynx_regional/gemini/r5.png` is het model (driekwart, wakkerder blik); `SPEC.md` met Jordi's besluiten. Spritewerk gestart.

### [v0.0.801] - Regionale Jynx: frontsprite kandidaat (r3)
- `jynx_regional/sprite_r1–r3`: verkleining van Gemini-model r5 (Dundragoon-methode, silhouet-diff 0), keuring BIJNA → reparaties (haarvolume, lijnen, onderlip, rok) → eindkeuring Dragonfly Cave PASS. Ter keuze: variant kinschaduw; klauwen nu haar-donker (model grijsbruin).

### [v0.0.802] - Regionale Jynx: r4/r5
- r4: rokvouw rechts naar het modelpad; Jordi koos variant B (dwarslijn weg): "rechts beter". r5 = r4 B, verse eindkeuring (schaduw/tinten/lijnen) PASS zonder wijzigingen.

### [v0.0.803] - Regionale Jynx: frontsprite af
- `docs/concept/sprites/jynx_regional/af/jynx_regional.png` (= r5) af volgens Jordi ("zijn non issues"); op het overzichtsvel onder Regional forms (Fairy/Dark). Stand van zaken: 92 frontsprites af. Les in `GEMINI.md`.

### [v0.0.804] - Regionale Mr. Mime: Fighting/Psychic
- Bokser-Mr. Mime is Fighting/Psychic (Jordi): `mrmime_regional/SPEC.md`, CLAUDE.md en overzichtsvel bijgewerkt.

### [v0.0.805] - Overzichtsvel: Capykart na Capybarrel
- `showcase/maak_vel.py`: Capykart direct na Capybarrel (Jordi); vel opnieuw gemaakt.

### [v0.0.806] - Typeverdeling hele dex
- `DEX_IN_ROM.md`: telling van de typeverdeling over de hele dex (behouden soorten + nieuwe designs + Cosmic-besluiten), met aannames.

### [v0.0.807] - Typeverdeling: regionale vormen erbij
- `DEX_IN_ROM.md`: telling opnieuw; regionale vormen vervangen niets (Jordi: "als ze al erin zaten, gaan ze niet eruit"). 542 soorten.

### [v0.0.808] - Cosmic: Dottler en Orbeetle
- `CONCEPT.md`: Dottler en Orbeetle worden Bug/Cosmic in plaats van Bug/Psychic (Jordi). Blipbug-lijn staat nog als geschrapt in DEX_IN_ROM.

### [v0.0.809] - Blipbug-lijn terug in de dex
- `species_enabled.h`: `P_FAMILY_BLIPBUG` weer aan (Jordi: "komt terug in de dex"); `DEX_IN_ROM.md` bijgewerkt. Cosmic-type bestaat nog niet in de code, dus Dottler/Orbeetle zijn in de ROM voorlopig Bug/Psychic. `make` slaagt.
### [v0.0.810] - Idee: impala-lijn
- `docs/concept/IDEEEN.md`: nieuwe sectie "Impala-lijn" met Jordi's idee (impala → kudu of iets soortgelijks); alles open.
- Impala-lijn: Jordi's voorkeur dikdik → impala → kudu toegevoegd aan `IDEEEN.md`.
- Impala-lijn: alle drie Normal, dual type kan; dikdik puur Normal (Jordi).
- Impala-lijn: lichaamskleur brons → zilver → goud; hoorns dof ijzer → gepolijst staal → spiegelglans met slijprand; dikdik Normal, impala en kudu Normal/Steel met hoorns echt van metaal (dikdik niet); hoorns als gevechtswapens, hoornvorm blijft kloppen (Jordi). Besloten punten in `POKEMON.md` → Impala-lijn.

### [v0.0.811] - Dikdik (impala-lijn fase 1): frontsprite af
- Ontwerp via Gemini r1–r3b (`docs/concept/sprites/impala_lijn/dikdik/gemini/PROMPTS.md`): kleine dikdik met korte houten speren met dof ijzeren punt, grote kop, lange hangende snuit, donkere vlek voor het oog, nieuwsgierig; model r3b.
- Sprite r1–r7: model verkleind naar 52 px (maat als Vulpix/Growlithe), 2 keuringen + eindkeuring Dragonfly Cave; oog als ronde vorm uit het model (dunne ring, grote iris), ver oog, kuif, kin terug; donker brons (Jordi koos dit boven een lichtere variant), oog variant B (glimlicht linksonder).
- Af: `docs/concept/sprites/impala_lijn/dikdik/af/dikdik.png`, op het overzichtsvel (New). Naam open.
- Concept impala-lijn (dikdik → impala → kudu; Normal → Normal/Steel; brons → zilver → goud; hoorns als wapens) in `IDEEEN.md` en `POKEMON.md`; vakjes en staaltest in `docs/concept/sprites/impala_lijn/`.

### [v0.0.812] - Gaucho-Lotad-lijn: besluiten en eerste prompt
- Nieuwe regional Lotad-lijn (Lotad → Lombre → Ludicolo, geen vierde fase): een plant die gaucho is, geen kleding, geen accessoires. Grass en Water eruit: Lotad Ground, vanaf Lombre Fighting.
- `docs/concept/sprites/lotad_regional/SPEC.md` (Jordi letterlijk) en Gemini-startprompt v1 in `gemini/PROMPT.md`.

### [v0.0.813] - Gaucho-Lotad: ronde 1
- Gemini r1 bewaard (`lotad_regional/r1/`); Jordi akkoord met het idee, hoed wordt per evolutie steeds meer een gauchohoed. Lijf te groot vergeleken met Lotad: varianten 100/85/75/65 % gemaakt.

### [v0.0.814] - Gaucho-Lotad: model gekozen
- Na 8 Gemini-rondes (v1–v7; bijlagen en "dicht bij Lotad" gaven palette swaps, poten bijsturen/plakken lukte niet) koos Jordi `lotad_regional/r8/gemini_r8_1.png` als model, op 4 poten in plaats van 6.

### [v0.0.815] - Gaucho-Lotad: frontsprite af
- Regionale Lotad (Ground, fase 1 van de gaucho-lijn): frontsprite af in `docs/concept/sprites/lotad_regional/af/lotad_gaucho.png` (43×41, 14 kleuren). Model Gemini r8-1 (sombrero-blad, rafelkraag, 4 poten) overgenomen, kleuren van r1, Lotad-ogen met lijftint, blik oog G (driekwart), DC-eindkeuring (schaduw kraag, belijning, kleurtinten). Op het overzichtsvel (Regional forms).
- Lessen in `GEMINI.md`: geen bijlagen; "dicht bij de basisvorm" geeft een palette swap; omkleuren pas in de spritefase.

### [v0.0.816] - Gaucho-Lombre: startprompt
- Regionale Lombre (Fighting, fase 2 van de gaucho-lijn): Gemini-startprompt v1 in `docs/concept/sprites/lotad_regional/lombre/gemini/PROMPT.md` (opzet van de Lotad-prompt v7; gauchohoed met platte bol en vlakke rand, kleuren van de Lotad-sprite).

### [v0.0.817] - Gaucho-Lombre: frontsprite af
- Regionale Lombre (Fighting, fase 2 van de gaucho-lijn): frontsprite af in `docs/concept/sprites/lotad_regional/lombre/af/lombre_gaucho.png` (42×57, 15 kleuren). Model Gemini r1 (gauchohoed met platte bol, vechthouding) overgenomen; mond A5 = Gen 3-Lombre-mond (1 kolom geschrapt) in de snaveltinten van de gaucho-Lotad; ogen naar de Lombre-artwork (r3 A); keuring + DC-eindkeuring (schaduw hoedband, belijning olijf, kleurramps). Op het overzichtsvel (Regional forms).

### [v0.0.818] - Regionale Poliwag-lijn: eindvorm Poliwrath
- Eindvorm van de Ice/Poison-Poliwag-lijn is een regionale Poliwrath (Ice/Poison); Politoed blijft gewoon (Jordi). Evolutiemethode later. `IDEEEN.md`, `POKEMON.md`, `TODO.md` bijgewerkt.

### [v0.0.819] - Regionale Poliwag: besluiten en Gemini-prompt v1
- Jordi: harlekijnpad, ijs met cinnaber, beetje kristal, spiraal als venster, hoofdkleur als de harlekijnpad. Vastgelegd in `docs/concept/sprites/poliwag_regional/SPEC.md`; Gemini-prompt v1 + bijlage in `poliwag_regional/gemini/`.

### [v0.0.820] - Regionale Poliwag: Gemini-prompt v2
- Na v1 (geen staart, te veel kleur/detail): zuignap van het harlekijnpad-kikkervisje als buikvenster, Poliwags staart, 2–3 kristallen, spiraal in één kleur, één ijstint. `poliwag_regional/SPEC.md`, `gemini/PROMPT.md`.

### [v0.0.821] - Regionale Poliwag: Gemini v2 bewaard
- `poliwag_regional/gemini/r2/gemini_v2.png`; Jordi: "kleuren vind ik goed".

### [v0.0.822] - Regionale Poliwag: Gemini v2 gekozen
- v2 is het model (`poliwag_regional/referenties/gemini_gekozen_v2.png`); alleen de mondkleur mag anders (Jordi).

### [v0.0.823] - Regionale Poliwag: mondkleur rood, sprite r1 gestart
- Mond rood (Jordi); maker-agent bouwt r1 uit Gemini v2 (`poliwag_regional/sprite_r1/`).

### [v0.0.824] - Regionale Poliwag: frontsprite af
- `docs/concept/sprites/poliwag_regional/af/poliwag_regional.png` = r1 (Jordi: "helemaal goed", eindkeuring overgeslagen). Op het overzichtsvel (Regional forms). CLAUDE.md, POKEMON.md, TODO.md en lessen (GEMINI.md) bijgewerkt.

### [v0.0.825] - Regionale Poliwhirl: besluiten en Gemini-prompt v1
- Jordi: hybride, herkenbaar Poliwhirl maar slanker/scherper, grotere kristallen, kleur hele lijn gelijk, twee poten, geen zuignap, handschoenen, ogen bovenop, spiraal. `docs/concept/sprites/poliwhirl_regional/`.

### [v0.0.826] - Regionale Poliwhirl: Gemini v1 gekozen, sprite gestart
- Model `poliwhirl_regional/referenties/gemini_gekozen_v1.png`; spiraal van Poliwhirl, ogen fixen (Jordi).

### [v0.0.827] - Regionale Poliwhirl: frontsprite af
- `docs/concept/sprites/poliwhirl_regional/af/poliwhirl_regional.png` (Gemini v1, Poliwhirl-ogen 6×6 op modelplek, linkeroog variant B, spiraal van de regionale Poliwag, DC-eindkeuring). Op het overzichtsvel; CLAUDE.md, TODO, POKEMON.md, lessen bijgewerkt.

### [v0.0.828] - Idee: glitch → bug → virus-lijn
- Jordi's idee (glitch → bug → virus) met voorstel van Claude (digitale bug, Grace Hoppers mot uit 1947, Bug in alle fases) in `IDEEEN.md`; typen nog open.
- Jordi: "meer een soort conceptuele bug dan echt een typisch insect" toegevoegd.
- Jordi over blur en evolutie + voorstel indeling per fase (C → B → A) toegevoegd.

### [v0.0.829] - Glitch-lijn fase 2: Gemini-test
- Twee testprompts (vrij wezen van codesymbolen / keverbouwplan van codesymbolen) in `docs/concept/sprites/glitch_lijn/fase2_bug/gemini/PROMPTS.md`.
- Ronde 1 afgekeurd (insect met tekens erop); les in `GEMINI.md`.
- Jordi: Bug komt er vanaf fase 2 bij, puur conceptueel (`IDEEEN.md`).
- Jordi: fase 1 Electric.
- Jordi: "een puur digitaal wezen, een glitch die sentient wordt"; prompt r2 (alleen zijn woorden) in PROMPTS.md.
- Jordi: fase 3 blijft ook Bug.
- Jordi: look in alle fases digitaal, fase 1 meer MissingNo-achtig.
- Jordi: opbouw per fase (vaag gezicht vanaf fase 1, fase 2 gevormd en evil, fase 3 combinatie van fase 2-en zoals Magneton).
- Jordi: GBA-corruptie als beeldtaal; prompt r3 fase 2.
- Ronde 3: te evil, corruptievlakken te klein, niet glitchy genoeg; prompt r4.
- Ronde 4: te willekeurig; les in `GEMINI.md`.
- Jordi definieert de vorm van fase 2; prompt r5 stap 1 (intacte vorm).
- Ronde 5 afgekeurd; gedetailleerde prompt r6; referenties (fan-art van anderen) in `sprites/glitch_lijn/referenties/`.
- Ronde 6 afgekeurd; Jordi kiest grove pixelblokken + grafisch gezicht; prompt r7.
- Ronde 7: "totaal niet digitaal genoeg"; prompt r8 (GBA-tegels).
- Jordi: corruptie doen wij zelf, Gigabite-richting; referentie toegevoegd; prompt r9 (intacte vorm).
- Ronde 9 afgekeurd ("broodrooster"); corruptietest op r9 + script; prompt r10.
- Ronde 10 afgekeurd; Gemini-lus gestopt (les in `GEMINI.md`).
- Referentie zwart-rood figuurtje (Jordi: te comic-achtige menselijke ogen); fase 1 eerst, prompt r1.
- Fase 1 ronde 1: te blokkerig, mond te klein, ogen te vierkant; prompt r2.
- Fase 1 ronde 2: "crumbled afvalpoppetje"; prompt r3 (plat grafisch, geen materiaal).
- Jordi: oorsprong computerscherm, keuze A (gemaakt van schermbeeld); prompt r4; les over de AVOID-regel.
- Fase 1 r4 (Gemini) afgekeurd; MissingNo-referentie; eerste eigen test fase 1 (3 varianten van rommeltegels met vaag gezicht).
- Fase 1 prompt r5 from scratch.
- Fase 1 ronde 5: te veel kleur, gezicht te duidelijk, van vormen; prompt r6.
- Fase 1 ronde 6 afgekeurd; Jordi: Gemini kan dit niet (les in `GEMINI.md`).

### [v0.0.830] - Glitch-lijn fase 1: MissingNo-studie en Gen 3-glitchtests
- Studie hoe MissingNo aan zijn sprite komt en wat de Gen 3-tegenhanger is: `docs/concept/sprites/glitch_lijn/fase1_glitch/STUDIE.md`.
- Drie testscripts in `docs/concept/sprites/glitch_lijn/gereedschap/` (willekeurige ROM-data, pointer naast een sprite, echte sprite met verkeerde afmeting); de derde werkt (`fase1_glitch/gen3_afmeting/vel.png`).
- Test 4 (getrouw): trainerdata uit de ROM als sprite (`fase1_glitch/gen3_trainerdata/vel.png`).
- Test 5: kaarttegels (tilesets) als sprite (`fase1_glitch/gen3_tileset/vel.png`).
- Test 6: Gengar +13 dichter, geconcentreerd middenstuk met vonkjes eromheen (`fase1_glitch/concentratie/vel.png`).
- Test 7: Gastly-achtige wolk van gemengde ROM-rommel met vaag gezicht (`fase1_glitch/wolk/vel.png`).
- Test 8 (collage van assets): Jordi "betere kant op, maar meer dichtheid"; test 8b dichter (`fase1_glitch/rommel_dicht/vel.png`).
- Test 9: herkenbare kaartstukken (eigen renderer `kaartbrok.py`), menu-graphics en data, half in elkaar geschoven (`fase1_glitch/assets/vel.png`).
- Test 10: banen uit grover gepixelde kaartstukken en data, net niet aansluitend, neutraal gezicht (`fase1_glitch/banen/vel.png`).
- Variant 3 uitgewerkt: onregelmatiger vorm; gezicht uit het materiaal zelf (`fase1_glitch/banen_3b/vel.png`); les in `GRAPHICS.md`.
- Lijn gepauzeerd (Jordi: "stop maar we komen echt nergens"); stand in `IDEEEN.md` en CLAUDE.md.
- Nieuwe poging: Gemini-silhouet gevuld met eigen MissingNo-rommeldata, ogen uit de rommel (`fase1_glitch/eigen_missingno/vel.png`).
- Vorm zelf kapot gemaakt (verschoven banen, onderbroken omlijning, lekkende rommel); beste tot nu toe `fase1_glitch/eigen_missingno/kapot/beste_tot_nu.png`.
- Variaties met vaag de fase 2-vorm erin, kleiner (`fase1_glitch/wezen/vel.png`).
- Beste tot nu toe met een hap linksonder (MissingNo-achtig): `fase1_glitch/eigen_missingno/kapot/beste_hap_linksonder.png`.
- Kleinere maten (100/80/70/60 %), met en zonder hap (`fase1_glitch/klein/vel.png`).
- 80 % zonder hap met de ogen van de grote versie 1-op-1 erin geplakt (`fase1_glitch/klein_ogen/klein_80_ogen_geplakt.png`).

### [v0.0.831] - Glitch-lijn fase 1: frontsprite af
- Eigen MissingNo: Gemini-silhouet op 80 % gevuld met ROM-data als 2-bitspatroon, vorm kapotgemaakt (verschoven banen, rafelige zwarte randen met hier en daar een kleurpixel), ogen 1-op-1 uit de grote versie, losse zwarte pixels; 13 kleuren + doorzichtig.
- Af: `docs/concept/sprites/glitch_lijn/fase1_glitch/af/glitch_fase1.png`, op het overzichtsvel (New). Naam open. Werkwijze en alle tests: `glitch_lijn/fase1_glitch/STUDIE.md`.

### [v0.0.x] - Glitch-lijn fase 2: Gemini-prompt r11 (25 nov)
- Jordi's nieuwe richting voor fase 2 (fase 1 meer gedefinieerd, hoofd met 2 armen, losse blokken, hooguit een paar glitchblokjes, gekleurde digitale ogen/mond, geen mensenoog) in `docs/concept/IDEEEN.md`.
- Prompt r11 met fase 1 als bijlage: `docs/concept/sprites/glitch_lijn/fase2_bug/gemini/PROMPTS.md` en `r11/bijlage_fase1.png`. Zelf getekende test afgekeurd en weggegooid; les in `docs/lessen/GEMINI.md`.

### [v0.0.x] - Glitch-lijn fase 2 af, fase 3-prompt (25 nov)
- Fase 2 frontsprite af: `docs/concept/sprites/glitch_lijn/fase2_bug/af/glitch_fase2.png` (Electric/Bug), op het overzichtsvel. Gemini r12 terug naar het natieve raster, armen omgekleurd naar het hoofd, verschoven pixelrijen op 5 plekken buiten ogen en mond, naar 15 kleuren (`gereedschap/fase2_natief.py`, `fase2_armen.py`, `fase2_trainer.py`, `fase2_plekken.py`, `fase2_sprite.py`).
- Fase 3: Gemini-prompt r1 met fase 2 als bijlage (`glitch_lijn/fase3_virus/gemini/PROMPTS.md`).

### [v0.0.x] - Glitch-lijn fase 3 af (25 nov)
- Fase 3 frontsprite af: `docs/concept/sprites/glitch_lijn/fase3_virus/af/glitch_fase3.png` (Electric/Bug), op het overzichtsvel. Gemini r1 (vijf fase 2-koppen), hoofden uit r2, magneten en tussenruimte ingekleurd met fase 2-data en foutkleurbalkjes (`gereedschap/fase3_glitch.py`), 3 randkolommen links en 1 rechts weg, 15 kleuren. Glitch-lijn compleet; namen open.
- Fase 3 gezichten in de kleuren van fase 2, met de ogen (pupillen) van fase 2 op de drie naar voren kijkende hoofden (`gereedschap/fase3_kleuren.py`, `fase3_pupillen.py`). Fase 1 zweeft 4 px hoger, fase 2 8 px hoger in het vlak.

### [v0.0.832] - Regionale Poliwrath: frontsprite af (25 nov)
- `docs/concept/sprites/poliwrath_regional/af/poliwrath_regional.png` (Ice/Poison, eindvorm van de regionale Poliwag-lijn). Model = Gemini v2 gespiegeld (r1 te veel de gewone Poliwrath; bijgestuurd slanker/hoekiger), natief raster 75→62 geschrapt; hele Poliwrath-oog met lid in modelkleuren op ware grootte (E2), mond = 1-px boog met hoeken omlaag (M1), modelspiraal (S1); palet = regionale Poliwhirl; DC-eindkeuring. Op het overzichtsvel (Regional forms). Alles in `poliwrath_regional/SPEC.md`.

### [v0.0.833] - Gaucho-Ludicolo: frontsprite af (26 nov)
- `docs/concept/sprites/lotad_regional/ludicolo/af/ludicolo_gaucho.png` (Fighting, eindvorm van de gaucho-Lotad-lijn; 51×62, 14 kleuren). Model = Gemini r6 (r1 + poncho als deel van het lijf, iets langer); kale reductie (variant 0), eindkeuring 1 (zwarte ponchobinnenlijnen → rode lijn, dubbele lijnen 1 px, rood uit elkaar, geel = Lotad/Lombre), ogen wit (oog B), snavel omlijnd met zwarte onderkant, eindkeuring 2 (snavelrand). Op het overzichtsvel (Regional forms). Lijn Lotad → Lombre → Ludicolo af. Alles in `lotad_regional/SPEC.md`.

### [v0.0.834] - Ruimtestation (satelliet-lijn fase 3): frontsprite af
- Ontwerp via Gemini (r1–r9): van ringstation via "te simpel" naar een kruisvormig station met vier oogbollen (achterste oog onzichtbaar), zijarmen kleiner, geen antennes, drie paar panelen; inspiratie Tiangong/ISS van Jordi. Gemini r10 (compact) mislukte.
- Model bevroren = r9 met fixes r10–r13b (panelen 4 vakken voor/achter, mast 3, tweelingpaneel, ogen zonder wit, zij-ogen naar voren-links, rechteroog uit het voorste oog).
- Sprite: r1–r2 afgekeurd (hertekend); vanaf r3 kale modelreductie + benoemde reparaties; kleurronde (3 romptinten), panelen in het fase 2-recept, oogbollen groter (voor ×1,3, zij ×1,8), panelen breder, ogen in driekwart uit het model, mastpanelen gecentreerd op de stok en gelijk (3 vakken, 6 px). Eindkeuring r15 en r16 PASS.
- `docs/concept/sprites/satelliet_fase3/af/ruimtestation.png`; op het overzichtsvel. Naam open. Alles in `satelliet_fase3/SPEC.md`; lessen in `docs/lessen/GEMINI.md` (pitch meten, geometrie = ook tekenen, begrenzende as, afgesproken aantallen natellen).
### [v0.0.835] - Oddish-plantvoorstellen geschrapt
- `IDEEEN.md`: de vijf voorstellen voor regionale Oddish-planten (Brugmansia, pijpbloem, passiebloem, bromelia/Puya, frailejón) doorgestreept; Jordi (25 nov): "Oddish heeft al een regional lijn, mag je schrappen."

### [v0.0.836] - Creepy guaraná: besluiten en eerste Gemini-prompt
- Jordi (25 nov): creepy guaraná wordt een lijn van 2 fases, Grass/Ghost; lichaam = kruipende liaan; fase 1 dichte rode tros met barstjes waar ogen door kijken, fase 2 opengebarsten vol ogen; toon onbehaaglijk; fase 1 eerst.
- `IDEEEN.md` bijgewerkt; nieuw `docs/concept/sprites/guarana/SPEC.md` en startprompt `guarana/gemini/PROMPT_r1.md`.

### [v0.0.837] - Guaraná fase 1: Gemini r1 besproken, prompt r2
- Jordi over r1: kruipende tak blijft ("lekker creepy", alleen de ogen zijn dierlijk); beter naar een sprite te vertalen en meer guaraná. Prompt r2 in `docs/concept/sprites/guarana/gemini/PROMPT_r2.md`; SPEC bijgewerkt.

### [v0.0.838] - Guaraná fase 1: Gemini r2 besproken, prompt r3
- Ogen getest op 64 px (leesbaar bij ±56 px hoogte). Prompt r3: groene buigzame rank, grijpranken i.p.v. pootjes, gladde vruchten zonder raster/stekeltjes, ogen iets groter.

### [v0.0.839] - Guaraná fase 1: frontsprite kandidaat
- Sprite naar Gemini r5 (model), 44×37 px, 809 px; maker r1–r4, keurder (BIJNA → BIJNA), DC-eindkeuring PASS (schaduw tros, groen contrastrijker). Twee oogversies ter keuze: Psyduck-oogwit met pupil in de modelkijkrichting, of Weepinbell-ogen (groter). In `docs/concept/sprites/guarana/eindkeuring/`; vel `guarana/voor_jordi_ek.png`.

### [v0.0.840] - Guaraná fase 1: frontsprite af
- Jordi koos variant B (Weepinbell-ogen): "ja rechts is veel beter". `docs/concept/sprites/guarana/af/guarana.png` (+ `normal.pal`, 8×), op het overzichtsvel (sectie New, Grass/Ghost). Naam open.
- Opengebarsten schil om de ogen en gladde bolletjes komen in fase 2 (nieuw gesprek); overdracht in `guarana/SPEC.md`. TODO, Stand van zaken en lessen (GEMINI.md, SPRITE_WERKWIJZE.md) bijgewerkt.

### [v0.0.841] - Impala (impala-lijn fase 2): eerste Gemini-prompt
- `docs/concept/sprites/impala_lijn/impala/gemini/PROMPTS.md`: prompt r1 (Normal/Steel, liervormige hoorns van gepolijst staal, zilveren vacht met scherpe drieslag rug/flank/buik, zwarte M, plukjes). Eigen invulling van Claude staat er apart bij.

### [v0.0.842] - Impala: Gemini r1 bekeken, prompt r2
- `impala_lijn/impala/gemini/r1/impala_r1.png` met Jordi's punten (te veel gekleurd dier, hert i.p.v. impala, oren groter); prompt r2 in `PROMPTS.md`.

### [v0.0.843] - Impala: Gemini r2 bekeken, prompt r3
- `impala_lijn/impala/gemini/r2/impala_r2.png`; Jordi: stoïcijns, protectorhouding. Prompt r3 in `PROMPTS.md`.

### [v0.0.844] - Impala: Gemini r3 bekeken, bijsturing r3b
- `impala_lijn/impala/gemini/r3/impala_r3.png`; Jordi: nog te veel dier, "misschien door het oog?". Bijstuurprompt r3b (oog + voorstellen kop/strepen/hoorns) in `PROMPTS.md`.

### [v0.0.845] - Impala: r3b bekeken, oog zelf maken
- `impala_lijn/impala/gemini/r3b/impala_r3b.png`; Jordi: "niet beter", "anders moeten wij maar een oog maken". Bronvel Gen 3-viervoeters voor het oog: `impala_lijn/impala/oog/bronnen.png` (`bronnen_vel.py`).

### [v0.0.846] - Impala: prompt r4 met de kuif uit fase 1
- Jordi: de kuif van de dikdik "iets meer mee evolved". Prompt r4 (r3 + kuif) in `impala_lijn/impala/gemini/PROMPTS.md`.

### [v0.0.847] - Impala: Gemini r4 bekeken, bijsturing r4b (kuif over de hals)
- `impala_lijn/impala/gemini/r4/impala_r4.png`; bijstuurprompt r4b in `PROMPTS.md`.

### [v0.0.848] - Impala: r4b bekeken, prompt r5
- `impala_lijn/impala/gemini/r4b/impala_r4b.png` (kuif loopt onduidelijk over in de hals, "beetje jotaro"); prompt r5 (kuif als korte manen met eigen omlijning) in `PROMPTS.md`.

### [v0.0.849] - Impala: Gemini r5 (illustratie), reductietest, bijsturing r5b naar pixelart
- `impala_lijn/impala/gemini/r5/impala_r5.png`, test `impala_lijn/impala/test/snelle_reductie.png` (`snelle_reductie.py`), bijstuurprompt r5b in `PROMPTS.md`.

### [v0.0.850] - Impala: r5b (pixelart lukt Gemini niet), r5 wordt het ontwerp
- `impala_lijn/impala/gemini/r5b/impala_r5b.png`; geen vast pixelraster. Sprite komt uit eigen reductie van r5.

### [v0.0.851] - Impala: sprite r1–r2 en oogvarianten
- Spritefase gestart op model r5 (eigen reductie, strepen volgens Jordi). Rondes in `impala_lijn/impala/sprite/r1`, `r2`; oogvarianten uit Gen 3 (Rapidash, Absol, Stantler) in `impala_lijn/impala/oog/oog_varianten.png`.

### [v0.0.852] - Impala: sprite r3–r12, eindkeuring en oog B3
- Rondes r3–r10 (hoorns taps en glad, staal, kuif, manen over de hals, rechte lijnen gemeten op het model), eindkeuring DC r11 (PASS: belijning, schaduw, staalpalet naar Steelix), r12 = r11 + oog B3 (Jordi). Kandidaat: `impala_lijn/impala/sprite/r12/impala_r12.png`.

### [v0.0.853] - Impala (impala-lijn fase 2): frontsprite af
- Jordi (26 nov): "nja goed, prima". `docs/concept/sprites/impala_lijn/impala/af/impala.png` (= `sprite/r15`): r13–r14 poten volgens Kirlia (tinten in de lengte), r15 borstgrens gebogen naar het model. Op het overzichtsvel (sectie New, na de dikdik). POKEMON.md, Stand van zaken en lessen (`GEMINI.md`) bijgewerkt.
### [v0.0.x] - Ideeën Ice/Fire-lijn (25 nov)
- `docs/concept/IDEEEN.md`: nieuwe sectie "Extra Ice-lijn: Ice/Fire" met Jordi's wens en zes voorstellen (zonder Zuid-Amerika-link).

### [v0.0.x] - Sneeuwmonster-lijn besloten (25 nov)
- `docs/concept/IDEEEN.md`: Ice/Fire-lijn wordt een sneeuwmonster (Flurry-geïnspireerd sneeuwmannetje → met emmer en gloeiende steen → sauna-yeti), Ice → Ice/Fire → Ice/Fire; early game en in de gym.
- Sneeuwmonster-lijn: yeti = variant a; de knopen van fase 1 worden per fase steeds grotere gloeiende stenen.
- Sneeuwmonster fase 1: Gemini-prompt r1 in `docs/concept/sprites/sneeuwmonster/gemini/PROMPTS.md`.

### [v0.0.x] - Sneeuwmonster fase 1 frontsprite af (26 nov)
- Nieuwe lijn (Ice → Ice/Fire → Ice/Fire, early game en in de gym): fase 1 = wandelend sneeuwmannetje, geïnspireerd op de Flurry, met koude donkere steentjes als knopen; naar Gemini r1c, zonder mond (Jordi).
- Frontsprite `docs/concept/sprites/sneeuwmonster/af/sneeuwmonster.png` (+ `_8x`): kale reductie van het model, ogen rond 4×4 met glans onder (variant c), knopen verkleind uit de natieve modelknopen (r9 v1), hoofdrand en kuif afgerond, schaduw linksonder uit het model, eindkeuring Dragonfly Cave (donkerder lijntint, enkele rand, taps), buiklijn bij de linkerarm lichter. Op het overzichtsvel. Naam open.

### [v0.0.x] - Werknamen (26 nov)
- Jordi: Scrapstack (spooktrein fase 1), Impyre (vuurduivel fase 1), Bibuilder (Bibarel-evolutie), Impalar (impala). In `POKEMON.md` → Werknamen, `CLAUDE.md` en op het overzichtsvel.

### [v0.0.x] - Overzichtsvel: Hoenn-Grimer/Muk, gaucho-typen (26 nov)
- Regionale Grimer en Muk (uit Ungrounded, Poison/Ground; `graphics/pokemon/{grimer,muk}/hoenn/`, frame 1 met normal.pal als `docs/concept/sprites/{grimer,muk}_hoenn/af/`) op het overzichtsvel bij Regional forms (Jordi: "die zijn technisch gezien ook origineel").
- Gaucho-Lombre en -Ludicolo zijn Ground/Fighting (Jordi: "lombre en ludicolo zijn ground/fight"); SPEC, POKEMON.md, CLAUDE.md en het vel bijgewerkt.

### [v0.0.x] - Werknaam Gumfish (26 nov)
- Blobfish fase 1 heet Gumfish (Jordi: "blobfish fase 1 mag gumfish heten"); POKEMON.md, CLAUDE.md en het overzichtsvel.

### [v0.0.x] - Werknaam Missingraph. (26 nov)
- Glitch-lijn fase 1 heet Missingraph. (met punt; Jordi: "glitch fase 1 mag Missingraph. heten"). 12 tekens, precies de maximale naamlengte (`POKEMON_NAME_LENGTH` 12). POKEMON.md, CLAUDE.md en het overzichtsvel.

### [v0.0.x] - Sneeuwmonster fase 2 frontsprite af (26 nov)
- Fase 2 van de sneeuwmonster-lijn (Ice/Fire): groter, ruige sneeuwvacht met armen, houten saunaemmer op de kop, tevreden dichte ogen, twee grotere gloeiende stenen op de knoopplekken (Jordi: houten saunaemmer, twee grotere stenen, groter met armen, tevreden/ontspannen).
- Model: Gemini r1a met de ruwe donkere gloeistenen van r3a erop geplakt (70 px, lager onder de baard). Prompts en rondes in `docs/concept/sprites/sneeuwmonster_fase2/gemini/PROMPTS.md`.
- Frontsprite `docs/concept/sprites/sneeuwmonster_fase2/af/sneeuwmonster2.png` (+ `_8x`, 48×56 px, 16 kleuren): kale reductie, golvende mond, doorlopende duignaden, eindkeuring Dragonfly Cave (lijntint en sneeuwtinten gelijk aan fase 1), ooglid gebogen, stenen met grijze facetten en gloed in scheuren en rand (variant A), rechte randen vloeiender naar het model. Op het overzichtsvel. Naam open.

### [v0.0.854] - Hoatzin geschrapt, nieuwe Poison-lijn gezocht (26 nov)
- Hoatzin geschrapt voor nu (Jordi). Nieuw: een originele Poison-lijn; bestaande ideeën "niet overtuigend genoeg". Nieuwe voorstellen (Chinchorro-mummie, curare-liaan, kwik-blob, zombieschimmel, gifbeker) voorgelegd; nog open. TODO, IDEEEN en stand van zaken bijgewerkt.
- Ronde 3 (niet-dieren/planten) voorgelegd; Jordi kiest kwik als beste idee, gasmasker kan (maar doet denken aan Pokémon Clover); hoatzin misschien toch, met plaagmasker; eerst overleggen.
- Hoatzin-lijn: Jordi's eisen genoteerd in IDEEEN.md (2 fases, kuiken → snavelmasker, Poison/Dark, zuur op de vleugels, rood oog, blauw in het masker, niet stocky, simpel palet).
- Hoatzin-lijn: antwoorden van Jordi + postuurreferentie (andermans Hoatzirit) toegevoegd.
- Hoatzin-lijn: `sprites/hoatzin/SPEC.md` met alle besluiten en Gemini-prompt fase 2 v1.
- Hoatzin fase 2: Gemini r1 opgeslagen met Jordi's feedback.
- Hoatzin fase 2: keuzes 1a/3c, prompt v2.
- Hoatzin fase 2: Gemini r2 + feedback.
- Hoatzin fase 2: Gemini r3 + feedback, prompt v3 (kop = één doorlopend masker zonder aansluitingslijn).
- Hoatzin fase 2: Gemini r4 + feedback; voorstel kop apart.
- Hoatzin fase 2: r5 + prompt v4 (buikteken alleen bladen + stip).
- Hoatzin fase 2: Gemini r6 + feedback.
- Hoatzin fase 2: model = r6 + r4-hoofd (3 maten) en teken in perspectief (4 varianten).
- Hoatzin fase 2: sprite r1 (maker).
- Hoatzin fase 2: sprite r2–r5 (keurder BIJNA → reparaties, oog, DC-eindkeuring); r5 naar Jordi.
- Hoatzin fase 2: sprite r6–r9 (snavel, kuif K1, teken halverwege, linkervoet, eindkeuring); Jordi over r7: "uitstekend".
- Hoatzin fase 2: kleurrondes r10–r12 (volume, minder donker).

### [v0.0.855] - Hoatzin fase 2: frontsprite af (26 nov)
- Originele Poison-lijn = hoatzin-lijn (Poison/Dark, kuiken → pestmasker-hoatzin). Fase 2 frontsprite af: `docs/concept/sprites/hoatzin/af/hoatzin_fase2.png` (= r13; model Gemini r6 + hoofd r4, kuif K1, teken halverwege, kleurronde naar Murkrow, twee DC-eindkeuringen). Op het overzichtsvel (New). Naam open.
- Kuiken (fase 1) nog te doen: `hoatzin/OVERDRACHT_KUIKEN.md`.
- Les in GEMINI.md: veerlijnen in een donker vlak vinden via de fractie zeer donkere modelpixels.

### [v0.0.856] - Originele Ground-lijn: kandidaten verzameld (26 nov)
- `IDEEEN.md`: Jordi merkt op dat een originele Ground-lijn ontbreekt; bestaande kandidaten uit FAKEMON_PITCH op een rij. Keuze open.
- Fossielen: Jordi denkt aan Glyptodon; lijst met andere uitgestorven dieren in IDEEEN; zandloper "tof idee".
- Terreurvogel en glyptodon komen sowieso (regionale fossielen, in TODO); zandloper-lijn wordt gebouwd, voorstellen voor de ontwikkeling in IDEEEN.
- Zandloper-lijn: Jordi wil grotere sprongen (zandloper zelf / zand eruit / systeem); volgordevoorstellen in IDEEEN.
- Zandloper fase 3: twee Gemini-prompts (systeem / zand vrij) in `sprites/zandloper/fase3/gemini/PROMPTS.md`.
- Zandloper fase 3: r1 binnen (Jordi kiest idee 1, te menselijk en te veel detail), prompt r2.
- Zandloper: sparren over het wezen (Psychic); voorstellen in IDEEEN.
- Zandloper: opbouw besloten (zandloper met ogen → brein breekt uit → djinn uit geopende zandloper); prompt r3 met varianten brein als hoofd/core.
- Zandloper fase 3: r3 binnen (nog geen djinn), prompt r4 met djinn-kenmerken.
- Zandloper fase 3: r4 "begint ergens op te lijken"; prompt r5 (glazen boeien, zand uit het midden).
- Zandloper fase 3: r5 "best prima design", verkleiningstest, prompt r6 (versimpeld).
- Zandloper fase 3: r6 minder; prompt r7 (r5 + glaswerk verbonden met het lijf, vlakke kleuren).
- Zandloper fase 3: r7 ook niet beter; prompt r8 (r5 + alleen het glaswerk); les in GEMINI.md.
- Zandloper fase 3: r8 bovenkant goed, onderkant fout; prompt r9 (r8 als bijlage, alleen de onderkant).
- Zandloper fase 3: r9 fout (tweede staart); prompt r10: onderkant als los onderdeel, daarna samenvoegen met r8.
- Zandloper fase 3: onderkant r10 los gemaakt en samengevoegd met r8 (r11).
- Zandloper fase 3: r11 slordig; prompt r12 (collage als bijlage, Gemini tekent hem als één geheel).
- Zandloper fase 3: besluiten model in `sprites/zandloper/fase3/SPEC.md` (r5 + barst midden + glaswerk uit r7/r8; brein open).

### [v0.0.857] - Zandloper-lijn: zand-djinn (fase 3) frontsprite af (27 nov)
- Nieuwe originele Ground/Psychic-lijn: zandloper met ogen → brein breekt uit → zand-djinn. Fase 3 frontsprite af in `docs/concept/sprites/zandloper/fase3/af/` (model Gemini r5 + glas en ogen uit r8, barst uit r10; 11 makerrondes + DC-eindkeuring PASS). Op het overzichtsvel. Besluiten in `zandloper/fase3/SPEC.md`.
- Terreurvogel en glyptodon als regionale fossielen in TODO.
- Lessen: versimpelwoorden in Gemini-prompts maken het lijf slap; geen ruwe plakversie tonen; "rustig" is geen pluspunt.
### [v0.0.858] - Guaraná fase 2: frontsprite af (26–27 nov)
- Ontwerp via Gemini r1–r10 (`docs/concept/sprites/guarana_fase2/gemini/`): vertakte liaan met drie trossen (Jordi), getwijnde liaan + echt guaraná-blad (keuze 1 en 3), minder/grotere ogen, gesloten vruchten erbij, hangende trossen met peervormige vruchten (r9/r10, "meeste guarana"). Gemini telde steeds te laag ("twice as many" deed niets); model = r10 met elke tros verschoven nog eens erachter geplakt (`plak/dubbel.py`).
- Sprite: 16 makerrondes + DC-eindkeuring (PASS, 57 px). Belangrijkste stappen: volume en schaduw (r3), gladde randen (r4), pupillen gevarieerd (r5), afwerking naar fase 1-palet en -verhoudingen (r6–r8), ronde trosranden (r10), ronde oogvruchten i.p.v. vierkanten (r13, bewaard in `bewaard_r13/`), trossen ±1,6× groter mogen over blad/takken vallen (r14, Jordi), fase 1-oog en precies vier ogen naar linksonder (r15–r16). Palet = fase 1 (12 kleuren).
- `docs/concept/sprites/guarana_fase2/af/guarana_fase2.png` (+ `normal.pal`, 8×); op het overzichtsvel (sectie New). Lijn af; namen open. Vaste regels en alle citaten in `guarana_fase2/SPEC.md`; lessen in `docs/lessen/GEMINI.md`.

### [v0.0.x] - Sauna-yeti (sneeuwmonster fase 3) frontsprite af (27 nov)
- Eindvorm van de sneeuwmonster-lijn (Ice/Fire): grote, zittende, onderuitgezakte yeti van sneeuw met de armen over een onzichtbare leuning, halfopen relaxte ogen, de houten emmer op de kop, gloeiende vulkanische stenen op schouders, buik en knieën (Jordi: "heel relaxte tevreden vriendelijke yeti", "groot en gevaarlijk qua postuur").
- Model: Gemini s3b (pose via een posebijlage, daarna lengte en ogen bijgestuurd). Prompts en rondes in `docs/concept/sprites/sneeuwmonster_fase3/gemini/PROMPTS.md`.
- Frontsprite `docs/concept/sprites/sneeuwmonster_fase3/af/sauna_yeti.png` (+ `_8x`, 62×49 px, 16 kleuren): kale reductie r2 + Jordi's punten (minder rechte lijnen, buiksteen, dikkere band), eindkeuring (houttinten per pixel, gezichtshuid in modeltint met licht en schaduw, binnenlijnen niet zwart, pupil naar binnen). Op het overzichtsvel. Lijn af; naam open.
- Nieuwe vaste regel (Jordi): "als je iets 'rustig' vindt is dat een ander woord voor hertekend naar pixelblur en dus compleet verknald" (`CLAUDE.md`, `SPRITE_KERN.md`).

### [v0.0.859] - Zandloper-lijn: fase 1 frontsprite af (27 nov)
- Fase 1 (zandloper met ogen, Ground/Psychic) frontsprite af in `docs/concept/sprites/zandloper/fase1/af/`: zwevende, scheve zandloper met de sluwe ogen van de opgesloten djinn in het zand en twee losse houten handen. Model = Gemini r6 + handen uit r3 (gedraaid, variant C); sprite = model 1-op-1 op zijn eigen raster (63×64) + eindkeuring tinten/schaduw. Op het overzichtsvel. Prompts r1–r8 in `zandloper/fase1/gemini/PROMPTS.md`, besluiten in `zandloper/fase1/SPEC.md`.
- Lessen (GEMINI.md): feitelijke opmerking van Jordi = kritiek; pixel aanwijzen via een krabbel op de sprite; ver oog in driekwart nooit groter.

### [v0.0.860] - Kudu (impala-lijn fase 3): keuzes en Gemini-prompt r1
- Jordi (26 nov): uitstraling koninklijk en kalm, manen + keelfranje, hoorns heel groot, pre-evolutie niet noemen, "mag echt een grote sprite zijn ook", kudustrepen erop "indien mogelijk". `docs/concept/sprites/impala_lijn/kudu/SPEC.md`, prompt in `kudu/gemini/PROMPTS.md`.

### [v0.0.861] - Kudu (impala-lijn fase 3): frontsprite af
- Jordi (27 nov): "ik zie amper verschil, doe maar duidelijk". `docs/concept/sprites/impala_lijn/kudu/af/kudu.png` (= `sprite/r16/kudu_r16B.png`). Gemini r1–r5 → model r3b met manen verschoven over de schouder (A3); reductie r1–r6 met 2 keuringen; oog K4 (Bidoof, klein zwart oog); manen opnieuw als losse vorm met licht gerafelde rand (B6a + schouder r12); eindkeuring Dragonfly Cave (gekleurde selout, gedeelde warme lijnkleur), rechte lijnen nagelopen (r15) en volume (r16 B, extra tussentint). Op het overzichtsvel na de impala; impala-lijn af. Lessen in `SPRITE_WERKWIJZE.md` (referentie 1-op-1 nadoen, velscripts niet importeren) en `GRAPHICS.md` (gedeelde lijnkleur bij goud).
### [v0.0.862] - Hoatzin fase 1 (kuiken): frontsprite-kandidaat (27–28 nov)
- 17 Gemini-rondes voor het kuiken (`docs/concept/sprites/hoatzin/gemini/fase1_r*.png`); Jordi koos r4 als model, met rughaar weg, vleugelharen vervangen door sprite-haren, donkere wig = lijf en poot doorgetrokken.
- Sprite r1–r4 in `hoatzin/sprite_fase1/` (maker → keurder → DC-eindkeuring PASS): 40×44, ±736 px, zwart-aandeel 41 → 20 %, 11 kleuren, haren A en B. Wacht op Jordi.
- Les in GEMINI.md: referentiefoto eerst zelf beschrijven en laten bevestigen; geen eigen vormen in prompts; sarcasme niet als compliment lezen.

### [v0.0.863] - Hoatzin fase 1 (kuiken): frontsprite af (28 nov)
- Frontsprite af: `docs/concept/sprites/hoatzin/af/hoatzin_fase1.png` (= `sprite_fase1/r9`). Na r4: Jordi op de rechterhelft ("niet goed te zien waar de ledematen los van elkaar zitten") → nabije vleugel als één gevouwen vorm (Jordi's omtrek), binnenlijnen niet zwart maar donkere eigen tint (r5–r8), DC-eindkeuring r9 (13 px, PASS). Haren B (Jordi).
- Op het overzichtsvel (New, vóór fase 2). Hoatzin-lijn af; namen open.
- Les in GRAPHICS.md: haarwortels apart houden in binnenlijnscripts; slagschaduw naast een lijn in dezelfde tint = dubbele lijn.

### [v0.0.864] - Zandloper fase 1: terug naar fase 1-maat (27 nov)
- De 1-op-1-versie was groter dan fase 3 (Jordi: "hij is nu te groot geworden"); `af/zandloper_fase1.png` is nu de 0,70-reductie (44×45, ±980 px, Baltoy-maat) met dezelfde keuring van tinten en schaduw en linkeroog variant A (pupil 2 px hoog). Grote versie bewaard in `zandloper/fase1/sprite/r14_natief/af_oud/`. Overzichtsvel bijgewerkt.
### [v0.0.865] - Idee: Ledian-evolutie (27 nov)
- `docs/concept/IDEEEN.md`: Jordi's idee voor een Ledian-evolutie (Bug/Cosmic, superheld die door de ruimte vliegt) + repo-check (Ledian = Bug/Normal, Ledyba-lijn nog niet in de dex).
### [v0.0.866] - Ledian-evolutie: besluiten + Gemini-prompt r1 (27 nov)
- Jordi: fase 3, nog meer superheld, space superhero, Ledians designrichting verder doortrekken (`IDEEEN.md`).
- Prompt r1: `docs/concept/sprites/ledian_evo/gemini/PROMPT_r1.md`.
### [v0.0.867] - Ledian-evolutie: Gemini r1 + prompt r2 (27 nov)
- r1 bewaard (`ledian_evo/gemini/r1.png`); prompt r2 noemt Ledian, superheld/tokusatsu, vliegpose met arm vooruit (Jordi).
### [v0.0.868] - Ledian-evolutie: Gemini r2 + prompt r3 (27 nov)
- r2 bewaard; prompt r3 met r2 als bijlage: rug kleiner/aerodynamisch als spacevliegtuigvleugels, hoofd aerodynamischer (Jordi).
### [v0.0.869] - Ledian-evolutie: Gemini r3 + prompt r4 (27 nov)
- r3 bewaard; Jordi: "het mag echt nog meer space robot". Prompt r4 = nieuwe startprompt zonder bijlage met alle besluiten.
### [v0.0.870] - Ledian-evolutie: Gemini r4a/r4b + prompt r5 (27 nov)
- r4b beter (Jordi); prompt r5 met r4b als bijlage: volledig stervormig rood hoofd, mondje weg, iets langer.
### [v0.0.871] - Ledian-evolutie: Gemini r5 + prompt r6 (27 nov)
- r5 afgekeurd (geen mond, armen te kort/gek); prompt r6 from scratch met alle besluiten.
### [v0.0.872] - Ledian-evolutie: Gemini r6 (27 nov)
- r6 bewaard ("deze vind ik tof"); spritecheck: natief ±66×66, ±9 kleuren.
### [v0.0.873] - Ledian-evolutie: model r6 bevroren + sprite r1 (27 nov)
- SPEC `docs/concept/sprites/ledian_evo/SPEC.md`; mond blijft zoals in het model (Jordi).
- Sprite r1 (`ledian_evo/sprite_r1/`): verkleining van het model (natief 66×66, rijen 54/57 en kolommen 61/63 geschrapt), 13 kleuren, 52 px afwijking alleen op de buitenrand; spleten arm/hoofd en tussen de benen transparant. Nog geen kleur-/schaduwronde.
### [v0.0.874] - Ledian-evolutie: kleurronde r2 (27 nov)
- `ledian_evo/sprite_r2/`: tinten van de Gen 3-Ledian op de verdeling van r6 (Jordi: "2, maar mag net iets roder"), rood in drie varianten (a −5°, b −8° hoofd, c −11°); 69 donkergrijze binnenlijnen → rode selout; silhouetdiff 0, 13 kleuren.
### [v0.0.875] - Ledian-evolutie: rood c + DC-eindkeuring (27 nov)
- Jordi koos rood c ("ik vind c wel tof, verder helemaal goed").
- Eindkeuring (`ledian_evo/eindkeuring/`, PASS): 33 px belijning (outline base aan de lichtkant, zwart aan de schaduwkant, outline highlights); zwarte binnenlijnen hoofd/arm/vleugel bewust gehouden (selout liet ze versmelten); silhouetdiff 0, 13 kleuren + transparant (nieuw: Ledians donkerste geel a47b00 als voetlijn).
### [v0.0.876] - Ledian-evolutie: frontsprite af (27 nov)
- Jordi: "zeker, nice". `docs/concept/sprites/ledian_evo/af/ledian_evo.png` (+ 8×) = eindkeuring; op het overzichtsvel (Evolutions of existing Pokémon). Naam open; Ledyba-lijn moet terug in de dex. TODO-brainstorm Ledian weg.
### [v0.0.877] - Ledyba-lijn terug in de dex (27 nov)
- Jordi: "ledyba lijn moet zeker terug". `P_FAMILY_LEDYBA` weer aan (`include/config/species_enabled.h`); `DEX_IN_ROM.md` en `IDEEEN.md` bijgewerkt. ROM niet gebouwd (Jordi: "je hoeft de rom nog niet te bouwen").
### [v0.0.878] - Ledyba-lijn: alleen genoteerd (27 nov)
- Jordi: "gewoon noteren dat ze terug erin komen en dat pushen". `P_FAMILY_LEDYBA` terug op `FALSE`; in `DEX_IN_ROM.md` staat dat de lijn terugkomt.
### [v0.0.879] - Ledyba-lijn: schakelaar aan (27 nov)
- Jordi: "maar je kan false toch true maken zonder de rom te hoeven bouwen?" `P_FAMILY_LEDYBA` weer op `P_GEN_2_POKEMON`; ROM nog niet gebouwd.
### [v0.0.880] - Zandloper-lijn fase 2: frontsprite af (27 nov)
- Jordi's idee voor fase 2 (gebroken zandloper, groot zandbrein, losse ogen eronder, vraag- en uitroepteken van zand erboven, alles verbonden) vastgelegd met prompt r1 in `docs/concept/sprites/zandloper/fase2/gemini/PROMPTS.md`.
- r1 beoordeeld (alles los); prompt r2: één zandwolk, kleinere zandloper op de grond, ? en ! als handen.
- r2 beoordeeld (rest prima); prompt r3: zandloper kapot en op de grond, brein is de vorm i.p.v. een tekening.
- Gemini r3 = model; sprite op 0,80 (Jordi) via r1–r4 met keuringen: `docs/concept/sprites/zandloper/fase2/sprite/r4/`; besluiten in `fase2/SPEC.md`. Wacht op Jordi.
- Na Jordi ("wat hard omlijnd", "het gaat niet om dunnere lijn maar kleur"): r4 behouden → DC-eindkeuring (zwarte binnenpixels in lijnkleur van het eigen onderdeel, 13 outline highlights). Af (Jordi: "ja commit en push naar main"): `docs/concept/sprites/zandloper/fase2/af/zandloper_fase2.png`; op het overzichtsvel. Zandloper-lijn af, namen open.

### [v0.0.881] - Regicosmo en Regiaqua: idee vastgelegd (27 nov)
- `docs/concept/IDEEEN.md` → "Regicosmo en Regiaqua": Jordi's beschrijving letterlijk, plus Claudes voorstellen voor de stippen (open).

### [v0.0.882] - Regicosmo en Regiaqua: besluiten + Gemini-prompts r1 (27 nov)
- Jordi: Regicosmo stippen = B (kaart van zijn eigen lichaam), losse hemellichamen vormen samen een golem. Regiaqua: zwevende waterarmen, echte stippen niet in de hoofdkleur, oplichtend in een diepzeekleur.
- `docs/concept/sprites/regicosmo/` en `regiaqua/`: SPEC.md (citaten) en PROMPT.md (r1).

### [v0.0.883] - Regicosmo r1 + prompt r2 (27 nov)
- `regicosmo/gemini/r1.png` bewaard; Jordi: conceptueel goed, te veel planeten en stippen (max 8). Prompt r2 in `regicosmo/PROMPT.md`: 7 delen, 7 stippen.
- Typing (Jordi): "ja ze zijn monotype": Regicosmo Cosmic, Regiaqua Water.

### [v0.0.884] - Regiaqua r1 + stippencheck (27 nov)
- `regiaqua/gemini/r1.png` bewaard (Jordi: "al heel erg hoe ik hem in gedachten heb"); vergelijking met de Gen 3-Regi's en een 64 px-proef in `regiaqua/gemini/`.

### [v0.0.885] - Regicosmo prompt r3 (27 nov)
- Na r2 (Jordi: "te random", "niet goed genoeg golem", romp "meer een mars kleur"): prompt r3 met vaste golembouw en Mars-romp in `regicosmo/PROMPT.md`.

### [v0.0.886] - Regiaqua: reactie op de stippencheck (27 nov)
- Jordi: r1 "lijkt wel goed"; stippen worden in de sprite vierkantjes (zoals Gen 3). In `regiaqua/SPEC.md`.

### [v0.0.887] - Regiaqua: model vastgezet, sprite gestart (27 nov)
- Jordi: 7 stippen "is prima" → model = `regiaqua/gemini/r1.png`; maker gestart in `regiaqua/sprite/`.

### [v0.0.888] - Regicosmo r3 + prompt r4 (27 nov)
- r3 bewaard (Jordi: te veel vast, hemellichamen te gelijk, r2 toffer); prompt r4 in `regicosmo/PROMPT.md`.

### [v0.0.889] - Regicosmo r4 + prompt r5 (27 nov)
- r4 bewaard (9 stippen, Mars leest als bloedmaan, schouders/handen te hoog); prompt r5 in `regicosmo/PROMPT.md`.

### [v0.0.890] - Regicosmo r5 + prompt r6 (27 nov)
- r5 bewaard (Jordi: "mars is nu een paasei"); prompt r6: Mars perfect rond met bolschaduw.

### [v0.0.891] - Regicosmo r7 + positievarianten (27 nov)
- r7 bewaard (Jordi: "nog beter"); ijsplaneet en Saturnus per script omlaag geschoven in 3 hoogtes (`regicosmo/positie/`).

### [v0.0.892] - Regiaqua frontsprite r1/r2 (27 nov)
- Maker r1 (`regiaqua/sprite/r1/`): kale reductie van Gemini r1 (silhouet-diff 0), 11 kleuren, 62×50, 7 stippen als 2×2. Keurder BIJNA; r2 (`sprite/r2/`) verwerkt de 4 punten (15 px). Naar Jordi.

### [v0.0.893] - Regiaqua: frontsprite af (27 nov)
- `docs/concept/sprites/regiaqua/af/regiaqua.png` (= sprite r2). Op het overzichtsvel onder het nieuwe kopje "Legendaries" (Jordi), `showcase/maak_vel.py`.

### [v0.0.894] - Regicosmo: eindkeuring r7 + merge met main (27 nov)
- Regicosmo-sprite r7 na DC-eindkeuring (PASS), `regicosmo/sprite/r7/`; Saturnus/maan-posities en rondere bollen in r4–r6 (zie `regicosmo/SPEC.md`). Branch samengevoegd met main (Ledian-evolutie, zandloper); overzichtsvel opnieuw gebouwd; mijn changelogsecties hernummerd naar v0.0.881–893.
### [v0.0.895] - Idee: carambola-Staryu/Starmie (27 nov)
- `IDEEEN.md` → Fruit en planten → Carambola: Jordi's uitspraak toegevoegd ("Ik denk nog aan carambola staryu/starmie").
### [v0.0.896] - Regionale Staryu/Starmie: Gemini-prompts carambola en chocolate chip (27 nov)
- `docs/concept/sprites/staryu_regional/PROMPT.md`: vier prompts (carambola-Staryu/-Starmie, chocolate chip-Staryu/-Starmie), elk met de Gen 3-sprite als bijlage (`gemini/bijlage_*_gen3.png`). Jordi: bij twee goede uitkomsten gaat carambola voor. Type en serieus/grap open.
### [v0.0.897] - Regionale Staryu/Starmie: chocolate chip gekozen (27 nov)
- Gemini r1 van alle vier opgeslagen in `docs/concept/sprites/staryu_regional/gemini/`. Jordi kiest chocolate chip (carambola-Starmie vertaalt niet door de twee sterren); bijstuurprompt r2 voor een minder bleke, lekkerdere koekkleur in `PROMPT.md`.
### [v0.0.898] - Regionale Starmie: prompt versierd koekje (27 nov)
- Jordi: Staryu chocolate chip, Starmie "allerlei versieringen"; nieuwe Starmie-prompt (v2) in `docs/concept/sprites/staryu_regional/PROMPT.md`.
### [v0.0.899] - Regionale Staryu/Starmie: r2 + prompts v3 (27 nov)
- r2 opgeslagen; Jordi: "nog wat saai", "staryu is maar half gedecoreerd", "het mogen echt meer koekjes worden". Nieuwe prompts v3 (Staryu en Starmie) in `docs/concept/sprites/staryu_regional/PROMPT.md`.
### [v0.0.900] - Regionale Staryu/Starmie: r3 (27 nov)
- r3 (prompts v3) opgeslagen; Jordi: "wel lachen", twijfel over de achterste ster van Starmie.
### [v0.0.901] - Regionale Starmie: achterste ster zoals de echte Starmie (27 nov)
- Jordi: "zoals de echte starmie"; bijstuurprompt r4 in `docs/concept/sprites/staryu_regional/PROMPT.md`.
### [v0.0.902] - Regionale Starmie: r4 (27 nov)
- r4 opgeslagen; Jordi: achterkant "veel te puntig", fixen in de spritefase met de echte Starmie als voorbeeld.
### [v0.0.903] - Regionale Staryu: frontsprite af (27 nov)
- Chocolate chip-koekje met rood juweel, naar Gemini r4 (driekwart; r3 stond te recht). Sprite r5: exacte 2×-reductie van het model + keuring (BIJNA → reparaties) en DC-eindkeuring (PASS). `docs/concept/sprites/staryu_regional/staryu/af/` (+ `normal.pal`, 8×); op het overzichtsvel (Regional forms, type open).
- Starmie: model = Gemini r4 (Jordi: "doe maar r4"); Gemini kon driekwart + achterster niet samen (v5–v8). Sprite in de maak: achterpunten minder puntig zoals de normale Starmie.
### [v0.0.904] - Staryu/Starmie Water/Cosmic; regionale Starmie r5 (27 nov)
- Jordi: gewone Staryu en Starmie worden Water/Cosmic (`CONCEPT.md` → Cosmic). Type regionale vorm open.
- Regionale Starmie sprite r5 vanaf model r4: achterpunten zonder / licht / sterk afgestompt naar de Gen 3-maten (`staryu_regional/starmie/sprite_r5/`).
### [v0.0.905] - Regionale Staryu/Starmie: types (27 nov)
- Jordi: regionale Staryu Fairy, regionale Starmie Fairy/Psychic. Overzichtsvel bijgewerkt.
### [v0.0.906] - Regionale Starmie: frontsprite af (27 nov)
- Versierd koekje (paars glazuur, witte zigzag, hagelslag, paars juweel) op een koekster met chips, naar Gemini r4; alle tien punten afgestompt naar de Gen 3-Starmie (r6 licht), bovenpunt 1 rij terug (r8 A), keuring + DC-eindkeuring PASS (r7, r9). `docs/concept/sprites/staryu_regional/starmie/af/` (+ `normal.pal`, 8×); op het overzichtsvel (Fairy/Psychic). Regionale Staryu-lijn af.
### [v0.0.907] - Regionale Starmie: afwerking (27 nov)
- Jordi omcirkelde twee plekken ("nog niet netjes afgewerkt"): achterpunt rechtsboven opgeschoond (licht/donker vlak, chips, nette binnenlijn) en rechter voortip even stomp als links (r10, r11 B; "smoother", "rechts is de punt puntiger"). `starmie/af/` = r11 B; overzichtsvel bijgewerkt.
### [v0.0.881] - Pacha-kwartet: start sparren (27 nov)
### [v0.0.908] - Idee: regionale Hitmonlee en Hitmonchan (27 nov)
- `IDEEEN.md`: nieuwe sectie met Jordi's idee (Hitmonchan Ice, ijssculptuur met kubushandschoenen; Hitmonlee misschien vuur), repo-check en open vragen.

### [v0.0.909] - Pitch regionale Hitmonlee (27 nov)
- `IDEEEN.md`: zes ideeën voor de regionale Hitmonlee onder "Regionale Hitmonlee en Hitmonchan".
- Besloten: Tyrogue blijft hetzelfde (Jordi).
- Besloten: regionale Hitmonlee = voetballer in omhaalpose, van gloeiend geblazen glas (Jordi).

### [v0.0.910] - Regionale Hitmonlee: keuzes + Gemini-prompt r1 (27 nov)
- Hitmonlee regional: puur Fire, gloeiend geblazen glas, omhaalpose, geen bal, knipoog naar "de man van glas" (Jordi). Prompt en besluiten in `docs/concept/sprites/hitmonlee_regional/SPEC.md`.

### [v0.0.911] - Regionale Hitmonlee: Gemini r1 + prompt r2 (27 nov)
- r1 opgeslagen (`hitmonlee_regional/gemini/r1.png`); Jordi: pose klopt niet, nog niet glasachtig. Prompt r2 in de SPEC (echte omhaal liggend in de lucht, glas doorschijnend met gloeiende kern).

### [v0.0.912] - Regionale Hitmonlee: model gekozen (Gemini r2) (27 nov)
- Jordi: "dit is hem". Kale reductietest in `hitmonlee_regional/test/` (raster 68×74 → 64).

### [v0.0.913] - Regionale Hitmonlee: frontsprite-kandidaat + eindkeuring (27 nov)
- Maker nam Gemini r2 over (raster 5,12 px, rijen/kolommen geschrapt naar 59×64, 15 kleuren); eindkeuring ek1 PASS. Ter beoordeling bij Jordi: `hitmonlee_regional/eindkeuring/ek1.png`.
- Les in `GEMINI.md`: pitch altijd op 8× controleren.

### [v0.0.914] - Regionale Hitmonlee: tweede eindkeuring ek2 (27 nov)
- Verse DC-keurder: PASS, 1 px gewijzigd (`hitmonlee_regional/eindkeuring/ek2.png`). Open punt: linkerwand van de romp rechter dan de koepel in het model.

### [v0.0.915] - Regionale Hitmonlee: rechte lijnen gefixt (r15 / ek3) (27 nov)
- Jordi: benen, arm en bovenkant kop hadden slordige rechte lijnen. Benen nu per ring gebouwd zoals de Gen 3-Hitmonlee, koepel rond, arm taps; rest gelijk aan ek2. Eindkeuring ek3 PASS (`hitmonlee_regional/eindkeuring/ek3.png`).
- Lessen in `GEMINI.md`: rijen schrappen maakt rondingen recht; geribbelde ledematen per ring van 3 rijen.

### [v0.0.916] - Regionale Hitmonchan: Gemini-prompt r1 (27 nov)
- `hitmonchan_regional/SPEC.md`: ijssculptuur met kubushandschoenen, prompt r1. Intussen Hitmonlee r16 (gladde beenomtrek) in de maak.

### [v0.0.917] - Regionale Hitmonlee: gladde benen + Jordi's punten (r16 / ek4) (27 nov)
- Benen met gladde "getapete" omtrek, ringen alleen binnenin (r16); ek4: losse pixels weg, verre oog ovaal, plooi in de trapvoet schuin, aansluiting kop↔trapbeen vloeiend (`hitmonlee_regional/eindkeuring/ek4.png`).
- Hitmonchan regional: Gemini r2 + prompt r3 (uppercut, kubusvuisten één stuk met de arm).

### [v0.0.918] - Regionale Hitmonlee: frontsprite af (27 nov)
- Jordi: "ja hij is af". `hitmonlee_regional/af/hitmonlee_regional.png` (= ek4), op het overzichtsvel bij Regional forms (Fire). Stand van zaken in CLAUDE.md bijgewerkt.

### [v0.0.919] - Regionale Hitmonchan: frontsprite-kandidaat + eindkeuring (27 nov)
- Gemini r3 (uppercut, uitgehakt ijs) overgenomen: gezicht 1-op-1 op modelgrootte (Jordi: "de ogen zijn het belangrijkst"), rest ±76 %, 7 kleuren. Eindkeuring ek1 PASS (`hitmonchan_regional/eindkeuring/ek1.png`). Les in `GEMINI.md`.

### [v0.0.920] - Regionale Hitmonchan: frontsprite af (27 nov)
- Jordi: "nu is die af". `hitmonchan_regional/af/hitmonchan_regional.png` (= ek4: rechte lijnen nagemeten, linkeroog-puntje uit het model, ^-lijn schouder↔kubus terug), op het overzichtsvel bij Regional forms. Stand van zaken in CLAUDE.md bijgewerkt (110 frontsprites).
### [v0.0.921] - Terreurvogel fase 2: frontsprite af (27 nov)
- Regionaal fossiel (Rock/Fighting, snelle physical sweeper); tegenhanger van de glyptodon (Rock/Normal). Ontwerp via Gemini r1–r7 (`docs/concept/sprites/terreurvogel/fase2/gemini/PROMPTS.md`); Jordi koos uiteindelijk r1 met minder detail (`r1_eenvoud.png`): sprint naar links met bijlsnavel, verhouding ±64×40 zoals Lapras.
- Snavel van staal naar steen ("anders klopt het type niet meer"), palette swap v8 gekozen (stenen snavel, antraciet lijf, roestaccenten, beige poten), Spearow-oog (driekwart). Sprite r4 (rond volume per onderdeel) + DC-eindkeuring ek1 (PASS). Af: `docs/concept/sprites/terreurvogel/fase2/af/terreurvogel_fase2.png`; op het overzichtsvel; naam open.
- Fase 1 (kuiken met enorme kop en snavel) in de eindkeuring; glyptodon-lijn (fase 2 in ontwerp) meegemerged van een andere sessie.
### [v0.0.922] - Glyptodon-lijn (regionaal fossiel): frontsprite-kandidaten fase 1 en 2 (27 nov)
- Regionale fossielen besloten (IDEEEN.md → "Regionale fossielen"): terreurvogel Rock/Fighting (snelle physical sweeper), glyptodon Rock/Normal (wall, eigen ability later), 2 fases elk.
- Glyptodon fase 2: Gemini r1–r6, model = r4 + stekel met band van r6 (plek en hoek als r6) + staart van r3_3 + schildstrepen van r6, geplakt op het natieve Gemini-raster (`glyptodon/fase2/model.png`, `gereedschap/model_natief.py`). Sprite r1–r7 (per onderdeel uit de scherpe bron), oog = 5 oranje pixels uit het model met zwarte pupil op (13,41), lid en vizierlijn bruin (B + lijn); eindkeuring ek1–ek2 (randen in eigen tint, strepen, voeten met tenen): `fase2/eindkeuring/ek2.png`.
- Glyptodon fase 1: model = Gemini r1 A; sprite r1–r5 op 0,6 (51×32, 940 px); oog uit de modelcellen, 6 pixels ([wit, zwart, crème]/[zwart, zwart, crème]), goedgekeurd door Jordi: `fase1/sprite/r5.png`.
- Naast elkaar: `glyptodon/lijn_fase1_fase2.png`. Open: poten fase 2 nog recht (model ook), eindkeuring fase 1, kleurverschil grijs ↔ bruin tussen de fases, namen.
- Lessen: plakken tussen Gemini-plaatjes op het natieve raster (GEMINI.md); tintenlimiet is geen regel van Jordi; kleine ogen (SPRITE_KERN.md, referentievel `glyptodon/referenties_ogen/`).

### [v0.0.923] - Glyptodon-lijn: fase 1 en 2 frontsprite af (27 nov)
- Jordi: "akkoord, fase 1 en 2 af". Fase 1 = sprite r5 (`glyptodon/fase1/af/glyptodon_fase1.png`; eindkeuring niet nodig volgens Jordi), fase 2 = eindkeuring ek3 (`glyptodon/fase2/af/glyptodon_fase2.png`; poten als Rhydon/Camerupt met bolle dij en sikkelschaduw, met Jordi's toestemming afwijkend van het model). Beide op het overzichtsvel (bij de terreurvogel); 120 frontsprites af. Namen en eigen ability open.
### [v0.0.924] - Terreurvogel fase 1: frontsprite af, lijn af (27 nov)
- Kuiken met enorme kop en snavel, zittend en onhandig ("uncanny cute"), naar Gemini-model (`terreurvogel/fase1/gemini/model_kandidaat.png`), 45×45, silhouet bevroren ("het silhouet/de vorm is verder uitstekend").
- Kleur: modelkleuren met rampen verder uit elkaar (Jordi: "te vergelijkbaar ... game boy color"), gezicht als eigen kleurgroep (warm lichtbruin), okerstenen snavel, oog D (Pidgeot). DC-eindkeuring ek1 PASS. Af: `docs/concept/sprites/terreurvogel/fase1/af/terreurvogel_fase1.png`; op het overzichtsvel. Terreurvogel-lijn af, namen open.

### [v0.0.925] - Pacha-kwartet: start sparren (27 nov)
- `POKEMON.md` → Legendaries: Jordi's uitgangspunten voor het kwartet (Hanan Pacha, Kay Pacha, Uku Pacha, Pachamama): niet in gym-/E4-teams, geen Cosmic ("ze zijn juist aards"), moeten ogen als box legendaries; eerst sparren over ontwerp en types, daarna één voor één designen.
- Correctie: Amaru als thema van de Dragon-gym in Cuzco was een voorstel van Claude, nooit van Jordi; weggehaald uit `CONCEPT.md`, `ROUTEPLAN.md` en `IDEEEN.md`.

### [v0.0.926] - Pacha-kwartet: wezens, geen godenbeelden (27 nov)
- `POKEMON.md`: Jordi: het kwartet wordt Pokémon als mythische wezens (zoals Groudon/behemoth en Kyogre/leviathan), geen godenbeelden; typenvoorstel Claude (driehoek Fire/Flying, Grass/Fighting, Water/Ghost) genoteerd als open.

### [v0.0.927] - Hanan Pacha: Fire/Flying (27 nov)
- `POKEMON.md`: condor (Hanan Pacha) wordt Fire/Flying (Jordi); poema, slang en Pachamama-wezen nog open.

### [v0.0.928] - Kay Pacha: Grass/Psychic (27 nov)
- `POKEMON.md`: poema (Kay Pacha) wordt Grass/Psychic (Jordi); poema-lore in `IDEEEN.md`. Slang en Pachamama-wezen nog open.

### [v0.0.929] - Uku Pacha: Water/Ghost (27 nov)
- `POKEMON.md`/`TODO.md`: slang (Uku Pacha) wordt Water/Ghost (Jordi); typen van het trio rond. Pachamama-wezen nog open.

### [v0.0.930] - Hanan Pacha: ontwerpbrief (27 nov)
- `docs/concept/sprites/hanan_pacha/SPEC.md`: Jordi's eisen voor de condor-legendary (machtig, vleugels gespreid bijna als zon, niet te horizontaal, duidelijk condorhoofd, heroïsch, kraag, zwart/wit/goud/vuur, geen vlammen, geen Inca-patroon).

### [v0.0.931] - Hanan Pacha: Gemini-prompt v1 (27 nov)
- Jordi's antwoorden (shinen = felheid/kleur, driekwart links met de hele vorm zichtbaar, vuur niet zichtbaar) in `hanan_pacha/SPEC.md`; prompt v1 in `hanan_pacha/gemini/PROMPT.md`.

### [v0.0.932] - Hanan Pacha: r1 + prompt v2 (27 nov)
- Gemini r1 bewaard met Jordi's feedback (te zwart-wit, losse ring, geen legendary, kalkoenkop); prompt v2: vleugels vormen de kring, goud als hoofdkleur + vuurtinten, sierveren/massief/heroïsch, gierenkop zonder lel.

### [v0.0.933] - Hanan Pacha: r2 + prompt v3 (27 nov)
- Gemini r2 bewaard met Jordi's feedback (te veel Ho-Oh en zwart, kop klein en hangend, kraag kalkoen, niet heroïsch, staart ook naar links en tussen de klauwen); prompt v3.

### [v0.0.934] - Hanan Pacha: prompt v4 (27 nov)
- Keuzes na r3 (karmijnrode kop, losse vingerpennen, witte vleugelband + donkere punten, V-pose met pennen als zonnestralen) in SPEC; prompt v4.

### [v0.0.935] - Hanan Pacha: r4 + prompt v5 (27 nov)
- Gemini r4 bewaard ("beter, nog net niet majestueus"); Jordi's staartreferentie in `hanan_pacha/referentie/`; prompt v5 = v4 met een lange, omlaag hangende waaier van losse lansvormige staartveren.

### [v0.0.936] - Hanan Pacha: prompt v6 (27 nov)
- v5 (staart naar referentie, alleen vorm en richting) + kroonkam (K-a): grote vlezige kam die als natuurlijke kroon omhoog rijst.

### [v0.0.937] - Hanan Pacha: r5, bijsturen, prompt v7 (27 nov)
- r5 (ontwerp goed, pose te horizontaal) en het mislukte bijsturen bewaard; prompt v7 = v6 met steil opgeheven vleugels en expliciet vierkant beeldformaat (brede Gemini-beelden gaven brede poses).

### [v0.0.908] - Uku Pacha: ontwerpkeuzes + Gemini-prompt v1 (27 nov)
- Slang-legendary van het Pacha-kwartet (Water/Ghost): anaconda met twee koppen aan een gevorkte nek en kleine vleugels, achterlijf loopt uit in geest, diepblauw en grijs zonder grijze brei. Citaten in `docs/concept/sprites/uku_pacha/SPEC.md`, prompt in `gemini/PROMPT.md`.
- Branch sleepy-hawking (Pacha-kwartet, Hanan Pacha) hierin gemerged.

### [v0.0.909] - Uku Pacha: r1 + prompt v2 (27 nov)
- r1 bewaard met Jordi's feedback (koppen groter en elk een andere pose/blik, geen gewone staart maar lijf dat geest wordt, twee vleugels lager); nieuwe startprompt v2.

### [v0.0.910] - Uku Pacha: r2 gekozen als vorm (27 nov)
- r2 bewaard (Jordi: "deze is tof, prima legendary vorm"); vertaalcheck naar sprite in de SPEC.

### [v0.0.911] - Uku Pacha: slangenvel + bijsturen lijnfrequentie (27 nov)
- Vergelijkingsvel met alle slang-Pokémon; Jordi wil de lijnfrequentie van Arbok, bijstuurprompt voor het r2-gesprek.

### [v0.0.912] - Uku Pacha: sprite r1, model trouw verkleind (27 nov)
- Natief raster r2 (100×100) → 64 px (factor 0,70) met oppervlakgewogen stem, omlijning wint vanaf 34%, oog/tong/oogwit vast in het palet (`sprite/r1/reduceer.py`). Nog geen lijnen weggehaald.

### [v0.0.913] - Uku Pacha: sprite r2 (maker, 27 nov)
- Doorlopende lijnen, omlijning, koppen en vleugels per pixel naar het model; geen lijnen weggehaald (Jordi: "ik wil eerst een eindproduct zien", "misschien werken de lijnen gewoon"). Gemeten: Arbok-banden 5–8 px, Uku-buik 4–6 px. Kronkels nog een mozaïek en rechteroog afwijkend: ronde r3 loopt.

### [v0.0.914] - Uku Pacha: sprite r3 (27 nov)
- Kronkels per band geschaduwd (geen mozaïek per blokje), spiraallijnen doorlopend zwart, rechteroog 1-op-1 uit het model, zwarte buitenrand rond de kronkels; alle lijnen nog aanwezig.

### [v0.0.915] - Uku Pacha: sprite r4 (27 nov)
- Pupillen in beide ogen (gemeten op het model), 70 borstlijnpixels uit het model, losse tintvlekjes weg. Borstlijnen nog onregelmatig: r5 met een verse maker.

### [v0.0.916] - Uku Pacha: sprite r5 (27 nov)
- Verse maker: borstplaten per nek als doorlopende lijnen op de modelplek (rechts 3, links 4, zoals het model), 2×2-klonten weg, laatste waas naar modelhelderheid; pupillen gehouden.

### [v0.0.917] - Uku Pacha: r6 en r7 (27 nov)
- r6: tong als doorlopende vork, rechterpupil 1 px links, mondlijn en lichtere streep op de rechterkop. Jordi: "de pupil is nu weer verdwenen" → r7A: oograndpixel links van de pupil in koptint, zodat de pupil los staat (r7B als alternatief: pupil een rij lager).

### [v0.0.918] - Uku Pacha: eindkeuring (27 nov)
- DC-eindkeuring op r7A: rechte stukken in geestvlam, rechtervleugel, linkerkop en kronkellijn naar de modelkromming (14 alpha-pixels), gekleurde buitenlijn aan de lichtkant, binnenlijnen in eigen donkerste tint behalve tegen de diepste schaduw, lijfladder meer contrast (28/29/37). Pupillen en borstplaten ongewijzigd.

### [v0.0.919] - Uku Pacha: r8 zichtbare pupillen (27 nov)
- Jordi: "voor de rest perfect". 2 pixels: oogwit boven de linkerpupil, geel links van de rechterpupil.

### [v0.0.920] - Uku Pacha: frontsprite af (27 nov)
- `docs/concept/sprites/uku_pacha/af/uku_pacha.png` (= r8), op het overzichtsvel onder Legendaries.
### [v0.0.938] - Hanan Pacha: frontsprite af (27 nov)
- Condor-legendary Hanan Pacha (Fire/Flying) frontsprite af: `docs/concept/sprites/hanan_pacha/af/hanan_pacha.png` (+ 8×). Model Gemini r7 (pose) met de kleuren van r5 (goud, pennen wit → oranje → karmijn → donker, kop), staart van r5.
- Nieuwe spritemethode (Jordi: "deze nieuwe methode is echt een top methode"): natief raster → exacte 2× met regels (vorm boven vlakkleur) → rijen/kolommen schrappen met kop/kraag beschermd. r1–r2 (oppervlaktegewogen 2,44×) waren pixelblur.
- Klauwen 1-op-1 van Fearow (`_gba`, verre voet uit frame 2), karmijn (variant C); eindkeuring (42 px tint). Jordi: "ik ben tevreden, mogelijk kan die in de toekomst nog beter, maar voor nu prima".
- Op het overzichtsvel (sectie Legendaries); lessen in `docs/lessen/GEMINI.md`. Gemerged met main (eigen changelogsecties hernummerd naar v0.0.925–938).
### [v0.0.939] - Regicosmo: frontsprite af (27 nov)
- Jordi: "ja die is af". `docs/concept/sprites/regicosmo/af/regicosmo.png` (= r7 na DC-eindkeuring PASS; hemellichamen als golem, Cosmic). Op het overzichtsvel onder Legendaries naast Regiaqua.

### [v0.0.940] - Kay Pacha (poema-legendary): ontwerp + frontsprite-kandidaat (27 nov)
- Type Grass/Psychic vastgelegd; Inca-decoratie zoals Entei/Raikou; kleuren open. `docs/concept/sprites/kay_pacha/SPEC.md`, POKEMON.md.
- Kleurrichting A (poemavacht + Inca-goud + groene accenten); Gemini-prompt r1 in `kay_pacha/PROMPT.md`.
- Kay Pacha: Gemini r8/r9; model bevroren (r9: groene poema met crème Inca-gezichtsplaat en trapkroon, goudgele ichu-mantel, paarse trapstrepen, twee bladlintstaarten); frontsprite gestart.
- Gemini r10a (compacte pose, staarten omhoog) bevroren; oog volgens Jordi (wit-paars-wit + wit erboven, variant B). Sprite r1 (maker) + DC-eindkeuring ek1 (`kay_pacha/sprite/ek1/`).

### [v0.0.941] - Kay Pacha: frontsprite af (27 nov)
- Jordi: "tuurlijk is die af". `docs/concept/sprites/kay_pacha/af/kay_pacha.png` (= ek1), op het overzichtsvel onder Legendaries; Stand van zaken bijgewerkt.

### [v0.0.942] - Pachamama (opper-legendary): frontsprite af (28 nov)
- Ontwerp met Jordi: levende berg als moeder in een mantel met sneeuwkap (Virgen del Cerro-idee, abstract), Ground/Fairy, kleuren van Vinicunca (rood → roze → oker → turquoise). Gemini-rondes r1–r10 in `docs/concept/sprites/pachamama/gemini/`; model romp/kap = Gemini r7 (`referenties/gemini_gekozen_r7.png`), gezicht = neutraal androgyn stenen masker uit Gemini r10.
- Frontsprite: `docs/concept/sprites/pachamama/af/pachamama.png` (+ `_8x`), via `sprite_r7model/` r1–r12 + Dragonfly Cave-eindkeuring (`eind/`): kap = kale reductie van r7, masker driekwart met neus N2, buitenlijn aan de lichtkant in eigen tint, korrel weg. Jordi: "prima voor nu". Op het overzichtsvel onder Legendaries.
- Open: naam, rol; twijfels eindkeuring (armen zachter, sneeuw warmer, rode band zonder middentint). Alles en Jordi letterlijk in `pachamama/SPEC.md`.
### [v0.0.940] - Pseudo-legendary = satelliet-lijn (27 nov)
- Jordi: "Pseudo wordt trouwens niet de pitahaya draak" en "de satelliet lijn wordt de pseudo". Bijgewerkt in `POKEMON.md`, `IDEEEN.md` (pitahaya-pseudo achterhaald) en Stand van zaken.
- Early route insect: "komt misschien nog later maar heb geen inspiratie meer voor nu. Er kan idd altijd nog een bestaande soort in de tussentijd." (in `POKEMON.md` → Rollen).

### [v0.0.941] - Vuurwerk-lijn: 2 fases (27 nov)
- Jordi: "fase 2 is geschrapt en fase 3 is fase 2 geworden". Lijn = Axolaunch → Pyrowyrm (map `vuurwerk_fase3/` blijft zo heten). Bijgewerkt in `IDEEEN.md`, `POKEMON.md` en Stand van zaken.

### [v0.0.942] - Typeverdeling per lijn (27 nov)
- Op vraag van Jordi: types per lijn (origineel, regionaal, evo's, nieuw totaal, hele dex; zonder legendaries) in `docs/concept/DEX_IN_ROM.md`; script `tools/grounded/typen_per_lijn.py`.

### [v0.0.943] - Dragon als open punt (27 nov)
- Jordi: "eigenlijk blijft alleen dragon echt achter, dus dat is nog huiswerk voor mij, maar dat ga ik pas doen als ik een goed idee heb". In `TODO.md` → Ontwerpen.

### [v0.0.944] - Proefserie overige graphics: Gemini-pakket (27 nov)
- Jordi: "ik wil onderzoeken hoe we dit met zo weinig mogelijk werk kunnen doen"; Gemini via de app (geen API). Proefsoorten Gumfish (bol), Sunperor (vogel), Hexpress (object; Jordi: "hexpress is ook een complex design, dus goede testcase"); Gengas niet ("daar hebben we al frame 2 voor").
- `docs/concept/sprites/graphics_proef/`: fronts op 8× + `PROMPTS.md` (één sjabloon voor de rug, per soort alleen "Body plan"; frame 2 via Gemini alleen voor Sunperor, Gumfish en Hexpress per script).

### [v0.0.945] - Proefserie: eerste Gemini-resultaten (27 nov)
- Gemini p1 in `docs/concept/sprites/graphics_proef/`: Gumfish-rug, Sunperor-rug, Sunperor frame 2, Hexpress-rug. Jordi over frame 2: "frame 2 mag wel wat anders zijn zolang het maar goed als een beweging leest"; verder eens met de beoordeling (Gumfish: glans terug; Sunperor: gaten en oogjes weg; Hexpress: nieuwe poging).
- `gereedschap/natief.py` (generiek: pitch zoeken, natief raster terug); `nat_*.png`: Gumfish-rug 48×28 (pitch 14,5), Sunperor-rug 45×55 en frame 2 46×62 (pitch 16, exact op het frontraster).

### [v0.0.946] - Proefserie: kandidaten rug en frame 2 (27 nov)
- Maker-agent (Jordi akkoord met de reparaties): `graphics_proef/kandidaat/` met Gumfish-rug (48×28, frontpalet, winegum-glans van de front 1-op-1 linksboven op de koepel), Sunperor-rug (gaten onder de kroon dicht met lijfbruin, twee losse oogjes weg, vloerbalk weg) en Sunperor frame 2 (verschuiving +1,+1 op de front, 57 px verschil, vooral de open snavel; `sunperor_anim_front.png` + gif). Script `gereedschap/bouw_kandidaat.py`.

### [v0.0.947] - Proefserie: Sunperor-rug gaten weer open (27 nov)
- Jordi over de dichte versie: "dit gaat niet helemaal goed" (kop verdwijnt in één donkere massa). Variant `kandidaat/sunperor_rug_A_gaten_open.png` (alleen oogjes en vloerbalk weg; vergelijking `sunperor_rug_vergelijk_dicht_open.png`). Les: gaten dichtvullen kan geen kop maken die Gemini niet tekende; dan een nieuwe Gemini-poging.
- Ruggen hebben 1 frame (64×64); de beweging doet de engine (`backAnimId`).

### [v0.0.948] - Proefserie: Sunperor-rug p3 (27 nov)
- Gemini p3 (kop expliciet in profiel) → `graphics_proef/sunperor_rug_p3.png`, natief 41×41 (`nat_sunperor_rug_p3.png`): kop goed zichtbaar, maar kleiner dan p1, vlekkerig lijf, staf een stompje, gaten weer terug. Voorstel: p1 + kop uit p3 (zelfde 16-px raster), wacht op Jordi.

### [v0.0.949] - Proefserie: Hexpress-rug p4 (27 nov)
- Jordi: "heb je al benoemd dat de groene rook de achterkant moet bedekken?" (nee) → prompt p4 met de groene rook over de achterkant en het gezicht in profiel rechts. Resultaat `graphics_proef/hexpress_rug_p4.png`, natief 60×43 (`nat_hexpress_rug_p4.png`): richting en gezicht kloppen, schroot en wielen grotendeels onder de rook; oordeel bij Jordi.

### [v0.0.950] - Proefserie: rug-kandidaten ronde 2 (27 nov)
- Jordi: "lichte afwijkingen zijn geen ramp, dus ja dit is beide prima". Maker-agent: `graphics_proef/kandidaat/sunperor_rug_v2.png` (p1 met open gaten + kop uit p3, zelfde 16-px raster, oude snavel weg, staf heel; 15 kleuren) en `hexpress_rug.png` (p4 in het frontpalet, x 2–61 / y 21–63, streep linksonder en één ruispixel weg; 14 kleuren). Vergelijking `vergelijking_r2.png`, script `gereedschap/bouw_r2.py`.

### [v0.0.951] - Overige graphics: inventaris en Gemini-pakketten (27 nov)
- `graphics_proef/INVENTARIS.md`: 129 soorten met bouw, maat en frame 2-categorie (G 63, G? 28, S 38; al frame 2: Gengas, Cuyby, Cuychu).
- `graphics_proef/pakketten/batch_01`–`batch_16` (125 soorten, zonder de proefsoorten en Zapacha): per soort 8×-bijlage + rugprompt volgens het sjabloon, bij G ook frame 2-prompt.

### [v0.0.952] - Frame 2 per script: batch A (27 nov)
- 18 soorten in `graphics_proef/frame2/batch_a/` (anim_front 64×128 + gif + `batch_a_vel.png`, `animids.txt`, script `batch_a.py`). Zwak: Cryomet, Spoetnik, satelliet, Purrpillar, guaraná 1; ruimtestation het zwakst (kandidaat voor Gemini of reparatie). Scrapstack en de glitch-lijn waren RGBA: omgezet naar P met hun eigen kleuren.

### [v0.0.953] - Frame 2 per script: batch B (27 nov)
- 17 soorten in `graphics_proef/frame2/batch_b/` (script `batch_b_f2.py`, hulpjes `f2b.py` met RotSprite). Goed: Dustly, Hauntflare, Solrock-evo, Bloedmaan, Regicosmo, Staryu, Starmie, zandloper 2, Claydol, Altaria, Regiaqua, Sunflora-evo. Zwak: Swablu, Pincurchin, DJ Rotom; Muk en Shuppetto eigenlijk Gemini (lokale pose).

### [v0.0.954] - Shiny-voorstellen (27 nov)
- 67 lijnen, één idee per lijn, alle 129 soorten: `graphics_proef/shiny/` (vellen `vel_new_1/2`, `vel_evolutions`, `vel_regional`, `vel_legendaries`; per soort `<slug>_shiny.pal`; `recepten.py`, `maak_shiny.py`, `OVERZICHT.md`). A/B bij alpaca-lijn, terreurvogel-lijn en Oricorio-dansen. Twijfels: Capykart (kar deelt kleuren met de capibara), Llamauler A te weinig verschil (daarom B), Mosaguar mogelijk druk.

### [v0.0.955] - Icoongereedschap algemeen + proeficonen (27 nov)
- `graphics_proef/icoon/icoon_bouw.py` (front + JSON → onderlaag 32×32, paletkeuze op Delta E) en `icoon_af.py` (poetslijst + frame 2 uit dezelfde JSON). Proef: Gumfish (pal0, 15/17 checks; de twee NEE's liggen binnen echte Gen 3-vissen) en Sunperor (pal5, 17/17). Paletafwijkingen: Gumfish baksteenrood, Sunperors lijf grijs (geen icoonpalet heeft die tinten). Verwachting: ±30–45 min agentwerk per soort.

### [v0.0.956] - Proeficonen afgekeurd (27 nov)
- Jordi over de proeficonen Gumfish en Sunperor: "Nee de iconen zijn niet goed gelukt". Geen iconen in serie tot de oorzaak duidelijk is.

### [v0.0.957] - Frame 2 Gumfish en Hexpress gekozen (27 nov)
- Jordi: "De gifs werken prima. Gumfish squishy en Hexpress die rechtse" → Gumfish v1 (`ANIM_V_SQUISH_AND_BOUNCE`) en Hexpress h3 (`ANIM_V_SHAKE_H_SLIDE`) in `graphics_proef/frame2/af/`.

### [v0.0.958] - Gemini frame 2-prompts voor zwakke script-soorten (27 nov)
- 11 soorten (Cryomet, Purrpillar, Spoetnik, satelliet, ruimtestation, guaraná 1, Shuppetto, Swablu, Pincurchin, Muk, DJ Rotom) kregen een frame 2-prompt in hun pakket (batch 03, 06, 08, 10, 13–16); tabelkolom → G.

### [v0.0.959] - Overworld: legendaries en tempel (27 nov)
- Jordi: overworldsprites sowieso voor de legendaries en de levende tempel; legendaries mogen groter (zoals Rayquaza), de tempel heel groot, "alsof het een echte poort is naar een gebouw". In `OVERWORLD_WERKWIJZE.md` en `graphics_proef/PLAN.md`.

### [v0.0.960] - Frame 2 per script: batch D (27 nov)
- 13 twijfelsoorten in `graphics_proef/frame2/batch_d/` (Jordi: "bij twijfel wel een frame 2 te bouwen, want ik kan altijd nog overrulen"). Goed: Vileplume, Grimer, fruitvampier, Lotad gaucho, Baltoy, Dundragoon, Oddish. Zwak (→ Gemini): Krassault, Gloom, Hitmonlee, Hitmongroove, Ledian-evo, wingsuit-colugo.

### [v0.0.961] - Frame 2 per script: batch C (27 nov)
- 14 twijfelsoorten in `graphics_proef/frame2/batch_c/`. Goed: Curiqui, Wagogogon, Buzzquito, Flytron, Clionice, Rowmate. Zwak (→ Gemini): Bootoo, Globsnail, Axolaunch, mate-kalebas, Capykart, glyptodon 1 en 2, zand-djinn (twijfel).

### [v0.0.962] - Proeficonen ronde 2 (27 nov)
- Opnieuw volgens de Zapacha-lessen (gemeten transformatie viscacha front → icoon): `graphics_proef/icoon_r2/{gumfish,sunperor}/` (17/17 checks). Gumfish pal1 (kop 52 %, geen schaduwtint: geen palet heeft karmijn), Sunperor pal5 (kroon+kop 63 %, lijf lichter bruin; silhouet blokkig, compactheid 0,38 onder de norm). Nog niet door een verse keurder; wacht op Jordi.

### [v0.0.963] - Icoonmethodiek per bouw (27 nov)
- 55 Gen 3-paren front → icoon gemeten per bouw (vis, vogel, tweevoeter, bol, object, plant, viervoeter): `rug_icoon_studie/per_bouw/REGELS_PER_BOUW.md` + vellen + `meet/`. Kern: compacte bouw bijna verkleining, uitstekende bouw chibi (kop ×1,25/×1,45, kopaandeel 0,37→0,57); attributen schalen met de kop. In ICOON_WERKWIJZE als stap 0.

### [v0.0.964] - Proeficonen ronde 3 (27 nov)
- Volledige Zapacha-route + recept per bouw: `graphics_proef/icoon_r3/{gumfish,sunperor}/` (17/17, vorm binnen de normen). Eigen oordeel Claude: Gumfish bruikbaar (lippen, oog, glans, vinnen; palet maakt hem zalmroze); Sunperor niet: kroon domineert, gezicht te klein, lijf grijs door pal5.

### [v0.0.965] - Sunperor-icoon r4; iconen met dominant attribuut geparkeerd (27 nov)
- `graphics_proef/icoon_r4/sunperor/`: kroon en kop apart geschaald, lijf idx 14 (pal5 heeft geen donkerbruin), gezicht ±8×6. Oordeel Claude: leest nog als paddenstoel, gezicht te klein (Xatu ±11×10). Gestopt met rondes (afspraak Jordi): soorten waarbij een attribuut de kop overheerst, hebben net als in de Zapacha-studie Jordi's krabbel voor het gezicht nodig. Compacte bouw (Gumfish) gaat wel zelfstandig.
- Stand van zaken in CLAUDE.md bijgewerkt.

### [v0.0.966] - Gumfish-icoon r3b; Sunperor-icoon via Gemini (27 nov)
- Jordi: Gumfish f1 en f2 "bijna goed alleen hij lijkt een witte bult te hebben wat in de sprite gewoon puur de glans van het hoofd is, als dat hoofd gewoon rond is, is die prima" → `graphics_proef/icoon_r3/gumfish/icon_r3b.png`: kopbovenrand doorgetrokken (6 px per frame), glans binnen de koepel; 16/17 (hoekigheid 0,29 tegen grens 0,27).
- Sunperor-icoon: Gemini-prompt (driekwart in plaats van frontaal).

### [v0.0.967] - Gumfish-icoon af (27 nov)
- Jordi: "ja ik vind gumfish prima zo, ze hoeven echt niet perfect te zijn, check wel ff of kleurtinten en schaduw kloppen". Gemeten aan Gen 3-iconen (Octillery, Corsola, Slugma, Krabby): per kleurgroep basis + lichte tint, donker = omlijning. Gumfish had een vlak rood lijf → lichtband (roze) langs de bovenrand van het lijf, zoals de kop. Af: `graphics_proef/icoon_af/gumfish_icon.png` (pal0).

### [v0.0.968] - Sunperor-icoon Gemini p1 (27 nov)
- `graphics_proef/sunperor_icoon_gemini_p1.png` (natief 43×62 op 16-px raster): Gemini tekende de front opnieuw op frontmaat, geen icoon (maat, chibi en driekwart genegeerd). Prompt p2 met nadruk op 32×32 in de chat gegeven.

### [v0.0.969] - Sunperor-icoon: Gemini p2 als driekwartmodel (27 nov)
- Gemini p2 (`graphics_proef/sunperor_icoon_gemini_p2.png`, natief 46×62) weer op frontmaat (Jordi: "hij begrijpt er niks van helaas"), maar wel met de kop driekwart naar links. Gebruikt als model voor icoon r5 via de eigen icoonroute. Les in GEMINI.md.

### [v0.0.970] - Sunperor naar de opknapronde (27 nov)
- Icoon r5 uit Gemini p2 gestopt (Jordi: "lelijke snavel en het gezicht klopt niet meer"). Sunperor gaat via de opknapronde (zoals Soulibri/Coathief): Gemini tekent de front in echte driekwart; frame 2, rug en icoon volgen daarna uit dat model. Zie OPKNAPRONDE_GEMINI.md.

### [v0.0.971] - Sunperor opknap/icoon geparkeerd (27 nov)
- Opknap p2 bijna gelijk aan de front met een slecht gezicht (Jordi: "nee het lukt hem niet"). Sunperor-icoon en -opknap geparkeerd; de front blijft.

### [v0.0.972] - Batch 01: 6 ruggen omgezet (28 nov)
- `graphics_proef/pakketten/batch_01/af/`: Llamauler (zwevende poten weggesneden), Bandolingo, Coathief, Vigiloot, Nocticue, Moonkey (64×64, frontpalet, onderkant y 63, niet geschaald; `vel.png`, `bouw.py`). Open: Palpaca (p2, oorpompons + schoentjes), Cholucha (Jordi: "heeft geen vlechten", p2), Coathief zwart achterlijf (Jordi: "heeft coathief een zwarte kont?"; front: bruin tot de staartwortel).

### [v0.0.973] - Coathief-rug: achterlijf bruin (28 nov)
- Jordi: "coathief mag je zelf herkleuren dan". Zwart achterlijf (Gemini) omgekleurd naar de bruine rugtinten (licht boven, schaduw onder) met een ronde overgang naar de zwarte poten, zoals in de front. Oud bewaard als `coathief_rug_zwartekont.png`.
- Jordi: "nu is nog steeds de halve kont van coathief zwart" → hele achterlijf bruin tot rij 58–59, alleen de poten onderaan zwart.
- Llamauler-rug naast Gen 3-ruggen (`batch_01/af/llamauler_vs_gen3.png`): grote soorten vullen bij Game Freak het hele vak en worden afgesneden; onze ruggen zijn kleiner.

### [v0.0.974] - Llamauler-rug: afsnijden op het eigen raster (28 nov)
- Jordi: "Je kan bij Llamauler ook een stuk wegknippen, dan hoeft niet heel het plaatje erop te staan en hoef je het wss niet kapot te compressen, maar is dat plaatje dan bruikbaar?" → natief op 10,66 px (55×89), bovenste 64 rijen genomen, frontpalet: `batch_01/af/llamauler_rug_crop.png` (vergelijking `llamauler_crop_vergelijk.png`: oud | crop | Tyranitar). Vult het vak zoals een Gen 3-rug van een grote soort, geen samenpersing.

### [v0.0.975] - Rugsjabloon v2 (28 nov)
- Jordi: "kijk nog eens goed naar de al bestaande back sprites en vergelijk wat we nu hebben ermee" → 12 Gen 3-ruggen naast batch 01: Game Freak toont het bovenlijf van dichtbij, zonder poten; onze ruggen waren zijaanzichten van het hele dier. Sjabloon v2 (close-up bovenlijf, "legs NOT visible", AVOID zijaanzicht) getest op Bandolingo: leest als Raticate. In PROMPTS.md.

### [v0.0.976] - Rugsjabloon v3 in alle pakketten (28 nov)
- Jordi akkoord met "vul het beeld" + knippen op de buiklijn (Bandolingo naast Rattata/Raticate/Sentret). Alle 125 rugprompts omgezet; batch 01-prompts aangevuld (Palpaca, Cholucha, Coathief).

### [v0.0.977] - Batch 01 ruggen v3 (28 nov)
- Palpaca, Cholucha, Coathief, Vigiloot, Nocticue: v3-prompt, omgezet en geknipt op de buiklijn (`batch_01/af/*_rug_v3.png`, `vel_v3.png`). Jordi: "nocticues hoofd bovenop klopt nog steeds niet" → kopbovenkant rond in selout-tinten zoals de front (oud `nocticue_rug_v3_platkop.png`). Moonkey: v3b afgekeurd ("dit gaat niet goed", staart uit de kop); Jordi: "eerder moonkey design pakken akkoord" → p1 geknipt op rij 55 (`moonkey_rug_knip.png`). Cholucha wacht op een zijvlecht-poging.

### [v0.0.978] - Batch 01: Cholucha en Nocticue v4 (28 nov)
- Cholucha: gezicht en lijf v3 + rode hoedband en de bestaande v4-vlecht op twee plekken (Jordi: "we hebben al een vlecht gesprite, nu moeten we gewoon zorgen dat die op de goede plekken komt"): achter de kaak langs de nek, en meer zijwaarts deels achter de nek. Nocticue: v4 (ronde brede kop, open spiraalstaart, neutrale mond), geknipt. `batch_01/af/vel_v4.png`, scripts in `scripts_v4/`.

### [v0.0.979] - Batch 01: Cholucha en Nocticue geparkeerd (28 nov)
- Jordi: "cholucha ziet er niet uit, nocticue bijna prima alleen hij lacht en heeft een veel grotere mond" · "en een veel puntiger hoofd" · "plus neus die de front niet heeft". Mondpixel-poging (`nocticue_rug_v4.png`, oud `_lach.png`) lost het niet op. Beide geparkeerd na 3–4 pogingen; batch 01 af: Palpaca, Llamauler, Bandolingo, Coathief, Vigiloot, Moonkey.

### [v0.0.980] - Cholucha-rug: v3 zoals hij was (28 nov)
- Na de bewerkpogingen bekeek Jordi de versie van vóór het bewerken: "laat maar zo" · "het zal wel". Cholucha-rug = `batch_01/af/cholucha_rug_v3.png` (originele Gemini-vlecht, geen hoedband). Bewerkte versies bewaard (`cholucha_rug_v4*.png`).

### [v0.0.981] - Nocticue-rug af (28 nov)
- Basis v3 (Jordi: "links is al heel dichtbij"): kruin glad, open spiraalstaart uit v4 als los onderdeel, kleine mond van 2 px; `batch_01/af/nocticue_rug_v5.png`. Batch 01 klaar.
- Jordi: "deze 2 mondpixels weg en voila" → Nocticue-rug zonder mond, af als `batch_01/af/nocticue_rug.png` (v5 met spiraalstaart).
- Nocticue-rug definitief (Jordi: "ja dit is hem"): v5 met de mond zoals in v3, zonder de twee schaduwpixels die Jordi aanwees; `batch_01/af/nocticue_rug.png`. Les: bij "deze pixels weg" eerst de versie in Jordi's screenshot vaststellen en op een raster met coördinaten werken.

### [v0.0.982] - Body plans batch 02–16 nagelopen (28 nov)
- Jordi akkoord met het nalopen van de body plans. 117 rugprompts aangepast (alleen Body plan + AVOID), getoetst aan de fronts en SPEC-greps; overzicht `graphics_proef/pakketten/BODYPLAN_CHECK.md`. Fouten hersteld o.a. bij Bootoo (witte kop), Alakazam (geen staart), satelliet fase 1/2 (aantal staven/panelen), Rufflet, Gnomad, Pitaling, Regiaqua, glyptodon fase 1; misleidende woorden weg (Scrapstack, Wagogogon, Gnometrotters).

### [v0.0.983] - Namen ronde 1 (28 nov)
- 18 namen besloten door Jordi (zie `docs/concept/NAAMVOORSTELLEN.md`), ronde 2 met nieuwe voorstellen voor de rest, Tejuice (start met Pita) en het Pacha-kwartet.

### [v0.0.984] - Alle soorten benoemd (28 nov)
- Laatste ronde: Saunowman (sneeuwmonster fase 2), Yakuray (Uku Pacha). Alle 33 naamloze soorten + Pitaleap (was Tejuice) + Pacha-kwartet (Kunturay, Pumakay, Yakuray, Mamallpa) hebben een naam; in `POKEMON.md`, `NAAMVOORSTELLEN.md` en op het overzichtsvel (`maak_vel.py`).
- Overzichtsvel: Pumakay (`kay_pacha/af/`, uit main), Yakuray (`uku_pacha/af/`, uit branch upbeat-clarke) en Mamallpa (`pachamama/af/`, uit main) erbij in Legendaries (Jordi: "die sprites zijn af").

### [v0.0.859] - Minior terug in de dex + pitches evolutie (27 nov)
- Jordi: "ik heb al 3 keer gezegd dat die in de dex moet". `P_FAMILY_MINIOR` weer aan (`species_enabled.h`); DEX_IN_ROM (Terug, uit Categorie C), CONCEPT, POKEMON en IDEEEN bijgewerkt zodat het niet meer als "niet besloten" staat. Bouwt; ±17,8 MB vrij.
- Pitches Minior-evolutie (pallasiet, ingeslagen meteoriet, meteorenzwerm, planetesimaal; gimmick Shields Down) in `IDEEEN.md` → "Minior-evolutie".
### [v0.0.860] - Minior wordt Cosmic/Flying (27 nov)
- Jordi: "cosmic/flying wordt die", de evolutie "blijft cosmic/flying". Vastgelegd in CONCEPT, POKEMON, IDEEEN, DEX_IN_ROM en TODO (Cosmic uitwerken). In de code staat Minior nog op Rock/Flying omdat `TYPE_COSMIC` nog niet bestaat; een FU-commentaar bij `MINIOR_MISC_INFO` (`gen_7_families.h`) wijst de plek aan.
### [v0.0.861] - Minior: geen evolutie, wordt gebufft (27 nov)
- Pitches ronde 2 (kern komt uit, bolide-vogel, sterrenbeeld, ruimtekwal) in IDEEEN. Jordi: "nee prima, we gaan hem wel buffen, we skippen de evolutie". Vastgelegd in CONCEPT, POKEMON, IDEEEN, DEX_IN_ROM, TODO en het commentaar in `species_enabled.h`; hoe de buff eruitziet is nog open.

### [v0.0.859] - Idee: regionale Tangela naar Medusa (27 nov)
- Jordi: vines worden slangen, midden blijft zwart met ogen (ogen iets anders); bij succes een nieuwe evolutie voor Tangela.
- Jordi's idee genoteerd in `docs/concept/IDEEEN.md` → "Regionale Tangela: Medusa", met de open vragen.
- Gemini-startprompt v1: `docs/concept/sprites/tangela_regional/gemini/PROMPT.md` (bijlage: Gen 3-Tangela 8×).
- Gemini v1 bewaard in `tangela_regional/r1/`; Jordi neigt naar paars voor de slangen.
- Jordi: regionale vorm liever níet in Tangela's kleurfamilie; blauwpaars vervalt.
- Geschrapt (Jordi): "het gaat niet vertalen naar een sprite"; Tangela blijft gewoon.

### [v0.0.985] - Vergeten werk van andere branches binnengehaald (28 nov)
- Branch `ccr-38733d6b-22wc6b` gemerged: Minior terug in de dex (`P_FAMILY_MINIOR` aan), wordt Cosmic/Flying, geen evolutie maar gebufft (CONCEPT, DEX_IN_ROM, IDEEEN, POKEMON, TODO; codecommentaar bij `MINIOR_MISC_INFO`). Hun changelogsecties staan hierboven (versienummers 0.0.859–0.0.861 dubbel met main, zo gelaten).
- Branch `ccr-25c87a03-9x6h3h` gemerged: idee regionale Tangela (Medusa), Gemini v1, geschrapt (Jordi: "het gaat niet vertalen naar een sprite"); les in `GEMINI.md`; bestanden in `sprites/tangela_regional/`.
- Branch `claude/sleepy-hamilton-0hpeyh` (geen gedeelde geschiedenis, tekst overgenomen): electric wizard-lijn (teslaspoel, gepauzeerd) en het eerste glitch-lijngesprek (22 nov) onderaan `IDEEEN.md`; de glitch-besluiten van 25 nov winnen. Referentie `sprites/electric_wizard/referenties/hoes_dopethrone_jordi.png`.
- `claude/cool-lovelace-5vjif4`: `sprites/spooktrein_fase1/SPEC.md` + model en gekozen oogvariant D.
- `claude/fervent-pascal-pkv07m`: `sprites/nazca_astronaut/SPEC.md` (gepauzeerd 22 nov) + laatste stand `sprite_r17/astro_a_L1.png`; regel in POKEMON.md, les in GEMINI.md.
- `claude/pensive-ptolemy-bc83zz`: `sprites/pinsir_evo/SPEC.md` (gestopt 23 nov) + laatste sprite v2 r7; POKEMON.md en TODO.md bijgewerkt, les in GEMINI.md.
- `claude/laughing-rubin-xcv63u`: `sprites/cryogonal_evo/SPEC.md` (gestopt 25 nov); regel in IDEEEN.md.
- `claude/wizardly-bell-d0g7bi`: `sprites/cacnea_regional/SPEC.md` + prompt r7 (yareta eigen Rock-lijn; Copiapoa-Cacnea Grass/Ground → nieuwe soort Ground/Dark; ontwerp halverwege, r7 nog niet gedaan); besluit 23 nov in IDEEEN.md. Gemini-beelden en grote modellen van deze branches niet overgenomen (staan nog op de branches).

### [v0.0.986] - Glitch fase 3 heet Malhydra (29 nov)
- Malwyrm vervalt (Jordi: "malwyrm moet toch een andere naam, want we hebben ook al pyrowyrm"); na vier rondes: Malhydra (malware + hydra, vijf koppen). POKEMON.md, NAAMVOORSTELLEN.md en overzichtsvel bijgewerkt.


### [v0.0.987] - Party-iconen: proefrit en methodiek (28 nov)
- Proefrit met drie bakken (`docs/concept/sprites/icoon_proefrit/OPDRACHT.md`). Jordi: "Ze hoeven niet perfect te zijn, zolang ze maar niet negatief opvallen ... maar ze moeten wel gewoon kloppen"; paletregel blijft streng ("Wailmer en Wailord worden ook roze").
- Regionale Poliwag: bestaand Poliwag-icoon omgekleurd (pal3, `poliwag_regional/icoon/af/`); spiraal daarna pixel voor pixel uit het origineel (`spiraal_E.png`, wacht op Jordi). Poliwhirl/Poliwrath niet via deze route ("echt andere designs").
- Shuppetto: r1 afgekeurd ("niet driekwart en lijkt op een soort verlepte versie van zichzelf" · "maar dat komt omdat je weer zelf aan het tekenen bent" · "dat moet echt verboden worden"). Route 2 zonder tekenen: s1 gekozen ("de vorm van het hoofd klopt namelijk volledig bij s1, alleen de afwerking moet beter"), s5 = ogen met pupil uit de front, kruizen via 2×-reductie, spikkels weg. Jordi: "shuppetto prima, zou het een 6 of 7 scoren, maar dat is niet erg". Af: `banette_evo/icoon/af/` (pal0); r1 naar `afgekeurd_r1/`.
- Cuyby: reductie van de rechte front afgekeurd ("want dat is een precieze verkleining en hij staat niet goed in driekwart"); route 3 via Gemini-driekwartmodel, kandidaat `cuyby/icoon/r3/af/` (r8, pal3). Prompt r2 voor een ronder model klaar ("jigglypuff en marill blijven namelijk netjes rond en cuyby is wat uitgebold").
- Nieuwe regels in `docs/lessen/ICOON_WERKWIJZE.md`: zelf tekenen verboden; driekwart verplicht; Stap 0 met drie routes (bestaand icoon / front al driekwart / eerst Gemini-driekwartmodel); bij ronde soorten draait alleen het gezicht; dezelfde schrapfactor horizontaal en verticaal; het oog is altijd een uitzondering (pupil blijft); dunne diagonale delen via 2×-reductie. Indeling van alle 131 fronts per route: `icoon_proefrit/ROUTES.md` (voorstel).

### [v0.0.988] - Cuyby-icoon af (28 nov)
- Jordi: "ik vidn cuyby prima overigens" · "hoger dan 6-7 zelfs, dus goed genoeg imo". `docs/concept/sprites/cuyby/icoon/af/` = r8 (route 3, pal3); vorige reductie naar `afgekeurd_r1/`. Randproeven r9/r10 vervallen.
- Regels erbij in ICOON_WERKWIJZE: "er is een verschil tussen een paar pixels fixen en tekenen he" · "tekenen is helemaal nieuw geometrische vormen maken, dan maak je ze veel te recht of te rond" · "check ook voor schaduw".

### [v0.0.989] - Party-iconen: route 1-batch, Pincurchin, route 2-gereedschap (28 nov)
- Route 1 (bestaand icoon omkleuren): Oddish, Staryu, Starmie, Grimer, Muk (drolletje uit de front), Abra en bokser-Mr. Mime (paletswap, Jordi), Silicobra (lichte pixelfix nek/kop). Overzicht `docs/concept/sprites/icoon_proefrit/batch_route1.png`. Jordi: "Verder allemaal prima, alleen ze missen schaduw" · "bij oddish zie je dat het beste" → schaduwronde loopt. Starmie frame 2 (achterster weg) doet het originele icoon ook.
- Pincurchin (route 2): lijf/stekels uit de front, gezicht 1-op-1 uit het originele icoon met oranje mond, rode stekelpunten met omlijning. Jordi: "pincurchin r11 akkoord". `pincurchin_regional/icoon/af/`.
- Poliwag: spiraal uit het origineel, Jordi: "poliwag akkoord".
- Nieuw: `icoon_proefrit/route2.py` (algemeen route 2-script met alle lessen) en `MAKER_ROUTE2.md`; drie makers bouwen 41 soorten waar een 6 of hoger haalbaar is (Jordi: "ga alle iconen bouwen waarvan jij zelfvertrouwen hebt dat je een nette versie kan neerzetten, een 6je, 7tje of hoger").

### [v0.0.990] - Party-iconen route 2: drie batches (28 nov)
- Route 1 schaduwronde: toonladder per zone; Jordi: "oddish heb je nu de gewone versie gemaakt? Dan maar groene kelp" (pal4) · "lichtbruine grimer en muk niet erg".
- Route 2 met `route2.py`, keurvellen `icoon_proefrit/batch_A.png`, `batch_B.png`, `batch_C.png`. Af (maker-cijfer 6–7): Palpaca, Llamauler, Bandolingo, Coathief, Vigiloot, Nocticue, Moonkey, Kiskiddo, Princadee, Hummlet, Picapau; Bootoo, Globsnail, Clionice, steenjaguar-welp, Gumfish, Pitaling, Impyre, Capybarrel, terreurvogel fase 1, Glyptodon fase 1 en 2; Alphyena, Bibuilder, Salticonda, Dustly, Hauntflare, Rufflet (reg.), Harpiary, Lotad (gaucho).
- Kandidaat onder de 6: Cholucha, Purrpillar, Gengas (geen wijnrood), Bloedmaan (oog wordt roze), Swablu (reg.), Ludicolo (gaucho). Overgeslagen: Pupoodle, Tejuice, Dikdik, Hoatzin fase 1, Lombre (gaucho).
- Lessen in `docs/lessen/ICOON_WERKWIJZE.md`.

### [v0.0.991] - Iconen: route 2-batches afgekeurd, schaduwstap (28 nov)
- Jordi over de route 2-batches: "het zijn allemaal teveel verkleiningen zonder rekening te houden met wat we allemaal geleerd hebben, dus het zijn allemaal lo fi sprites, zonder schaduw die niet lekker meescalen" · "alleen purrpillar en hummlet zijn prima, alleen missen ook schaduw". De overige route 2-iconen (batch A/B/C) gelden als afgekeurd; route 1 blijft goedgekeurd.
- Nieuw: `icoon_proefrit/schaduw.py` (schaduw per deel: aandeel licht/midden/schaduw uit de front, licht linksboven; modus "verschuif" houdt patronen zoals ringen). Hummlet `kolibrie_pre/icoon/s1.png`, Purrpillar `poesrups/icoon/s2.png`; vergelijking `icoon_proefrit/schaduw_hummlet_purrpillar.png`.

### [v0.0.992] - Iconen: één methodiek, route G, wachtrij en proef klaar (28 nov)
- Jordi: "ik wil voorkomen dat ik elke keer opnieuw foute werkwijzen moet gaan corrigeren" · "Het belangrijkste is een goede werkbare methodiek af krijgen". Werk van `claude/upbeat-clarke-93rkf6` hierheen gemerged (changelog hernummerd na v0.0.942).
- `docs/lessen/ICOON_WERKWIJZE.md` herschreven als enige bron: §0 "Nooit meer" (14 fouten die Jordi al corrigeerde, letterlijk, met wat wél), lat, routes, stappen, rollen en grenzen per gesprek (max 6 soorten, max 3 modelpogingen, correctie eerst in §0, push na elke soort). De oude onderdelen-/schrapstappen staan in de git-geschiedenis en in `EISEN_ICOON.md`; `MAKER_ROUTE2.md`, `METHODIEK_VOORSTEL.md` en `OPDRACHT.md` gemarkeerd als vervallen.
- Route G (nieuw, te bewijzen): Gemini tekent de soort in icoonverhoudingen op 2× (alleen de front als bijlage, zoals Cuyby), daarna automatisch `icoon_pijplijn/model_naar_icoon.py`: natief raster, icoonpalet, exacte 2×-reductie met oog-uitzondering, omlijning, frame 2, `icoon_check.py` en een vel naast front en echte iconen. `prompt.py` maakt per soort de prompt + bijlage (houding zelfde/draai/rond/voorwerp).
- `icoon_pijplijn/WACHTRIJ.md` (`wachtrij.py`): alle 132 fronts met lijn, route, houding, maten en status; 13 af, 119 open in 23 gesprekken. `SESSIE.md` = vaste opdracht om in een nieuw gesprek te plakken.
- Afgekeurde route 2-iconen uit `icoon/af/` gehaald (naar `afgekeurd_route2/`), zodat alleen echt goedgekeurde iconen "af" heten; Hummlet en Purrpillar naar `vorm_ok_schaduw_nodig/`.
- Proef (gesprek 1) klaar: Gemini-prompts voor Zapacha (ijking), Cholucha en Hexpress in `<soort>/icoon/gemini/`.

### [v0.0.993] - Iconen: proefmodellen route G binnen, kleurvertaling nog niet goed (28 nov)
- Gemini-modellen van Jordi voor Zapacha, Cholucha en Hexpress in `<soort>/icoon/gemini/r1.png`; configs in `<soort>/icoon/config.json`, eerste uitvoer in `icoon/g1/` (niet af, niet aan Jordi getoond).
- `model_naar_icoon.py`: reductiefactor nu vrij (blokken van wisselende maat, geen rijen schrappen) zodat de doelhoogte klopt; paletkeuze per kleurgroep.
- Uitkomst: de modellen zijn bruikbaar, maar de kleurvertaling per pixel naar het dichtstbijzijnde icoonpaletkleur maakt alles grauw en verliest de ogen. Volgende stap: vertalen per kleurgroep met behoud van licht/donker-volgorde, plus oogvakken. Jordi: "de kleuren zijn heel muffled he" (nog navragen: modellen of iconen).

### [v0.0.994] - Iconen: route G vervallen (28 nov)
- Zapacha via route G naast het goedgekeurde icoon (`viscacha/icoon/g1/vergelijk_af_vs_g1.png`). Jordi: "compleet anders". Route G (Gemini tekent het icoon) vervalt; als nr. 15 in §0 van `ICOON_WERKWIJZE.md`. Gemini blijft alleen voor het draaien van een recht kijkende front op frontgrootte (Cuyby).

### [v0.0.995] - Iconen: methodiek op bewezen recepten (28 nov)
- Jordi: "de focus van dit gesprek is een methodiek maken, niet iconen helemaal perfect maken". `ICOON_WERKWIJZE.md` §2–7 herschreven: recepten alleen wat Jordi goedkeurde (route 1 omkleuren; route 2 per soort zoals Shuppetto/Pincurchin + `schaduw.py`; route 3 = Gemini-driekwart op frontgrootte + route 2, zoals Cuyby), §3 ijking voor elk nieuw recept (Zapacha naast het goedgekeurde icoon, dan één soort van het bedoelde type, dan Jordi), stappen per soort, rollen, grenzen per gesprek (max 6 soorten, max 5 rondes, methodiek- en uitvoergesprekken gescheiden).
- `WACHTRIJ.md`: routes 1/2/3 (9/101/22), 119 open in 22 gesprekken; `SESSIE.md` bijgewerkt.

### [v0.0.996] - Iconen: routes per vorm, testopdrachten (28 nov)
- Jordi over de route G-proef: "Zapacha is echt een balletje geworden ... Cholucha en Hexpress zijn versimpeld, maar geen balletjes geworden. Wel erg rechthoekig, geen enkel icoontje moet rechthoekig zijn" · "het ligt heel erg aan de pokemon vorm". Lat: "Shuppetto niveau is voor alle 119 prima". Palet: hoofdkleur eerst ("Pikachu hoort altijd geel te zijn", Wailmer roze minder belangrijk). Geen 20 rondes per icoon; nieuwe routes testen in aparte gesprekken.
- `ICOON_WERKWIJZE.md`: §0 nr. 15 bijgesteld (route G hangt af van de vorm), nr. 16–18 erbij (rechthoekig, muffled, te veel rondes); lat, paletregel en testregel in §1–6.
- `WACHTRIJ.md`: kolom Vorm (vulgraad van de front: massief ≥ 0,55, slank < 0,55; 63/56 open soorten).
- `icoon_pijplijn/ROUTES_TESTEN.md`: zes kandidaat-routes met werk per soort voor Jordi en Claude, en twee kant-en-klare testopdrachten (A: Gemini-icoonmodel + betere afwerking op Cholucha/Hexpress, zonder nieuwe Gemini-rondes; B: front per onderdeel op Zapacha/Coathief).

### [v0.0.997] - Iconen: route O (icoon uit de overworld) en gedeelde kleurvertaling (28 nov)
- Jordi: "Je mag ook nieuwe methodes bedenken als die werken, maar baseer het op logica". Nieuw voorstel route O: de overworld (via Gemini, moet er toch komen) heeft een zijframe dat al chibi, rond en belijnd is en even hoog als een icoon. Proef Zapacha: `viscacha/icoon/o1/` (vorm schoon en herkenbaar, geel wordt oker).
- Diagnose: de kleurvertaling naar de gedeelde icoonpaletten is het gedeelde knelpunt van alle routes (G-proef en O-proef). Plan `kleur.py` (kleurfamilies, palet op hoofdkleur, tinten op licht/donker-volgorde) en testopdracht O in `icoon_pijplijn/ROUTES_TESTEN.md`.

### [v0.0.998] - Iconen: route O bijgesteld (28 nov)
- Jordi: "ik vind zigzagoon echt driekwart staan". Een overworld-zijframe (profiel) is geen icoonpose; §0 nr. 19. Route O wordt: in het overworld-Gemini-gesprek één extra frame in driekwart vragen (hypothese, te testen in test O); de kleurvertaling blijft het eerste deel van de test.

### [v0.0.999] - Iconen: plan van aanpak (28 nov)
- `icoon_pijplijn/PLAN.md`: fase 1 test O (kleurvertaling + Gemini-driekwartframe in overworldstijl op Zapacha en Coathief; Jordi 2 keuringen en 2 Gemini-rondes), fase 2 test A/B alleen als O faalt, fase 3 de wachtrij (22 gesprekken van max 6 soorten; Jordi per gesprek ±6 Gemini-rondes en 1–2 keuringen). Jordi: "Claude kan voor zover ik gezien heb van een zijwaartse pose geen driekwart pose maken" (in §0 nr. 3).

### [v0.0.1000] - Iconen: test O stap 1 en 3, kleurvertaling `kleur.py` (28 nov)
- `icoon_pijplijn/kleur.py`: vertaalt eigen kleuren naar één van de 6 icoonpaletten zonder pixels te verplaatsen. Brontinten die aan elkaar grenzen (een tintladder) worden één groep; elke groep gaat als geheel naar de dichtstbijzijnde kleurfamilie van het palet (families per palet met de hand ingedeeld); palet op de hoofdkleur (`hoofd` telt zwaarder); per familie de tinten op licht/donker-volgorde; donker gekleurd blijft in de familie (hooguit 14), alleen echt donker/grijs wordt omlijning 15; bijna-wit dat lichter is dan de familie wordt wit. Rapport per bronkleur.
- Ijking op het zijframe van de Zapacha-overworld: pal2 (zelfde als het goedgekeurde icoon), geel blijft citroengeel (o1 maakte het oker). Vel: `viscacha/icoon/o2/kleurvel.png` (`icoon_pijplijn/kleurvel.py`).
- Gemini-prompts voor het driekwartframe in overworldstijl klaargezet: `viscacha/icoon/o2/PROMPT.md` (bouw en kenmerken uit de goedgekeurde overworldprompt) en `coathief/icoon/o1/PROMPT.md` (kenmerken uit de SPEC), elk met `front_8x.png`.

### [v0.0.1001] - Iconen: test O stap 2, kleurvertaling goedgekeurd (28 nov)
- Jordi over het kleurvel: "o1 is de staart en de wang heel donker geel, bijna bruin, sterker nog de staart is een groot deel van het geel verdwenen en de kleur van het lichaam geworden, in alle andere afbeeldingen is geel nog geel". `kleur.py` houdt geel geel; vastgelegd in `ROUTES_TESTEN.md`. Wacht op de twee Gemini-plaatjes (stap 4).

### [v0.0.1002] - Iconen: test O, Gemini r1 afgekeurd, prompts r2 (28 nov)
- Gemini r1 voor Zapacha en Coathief (`viscacha/icoon/o2/gemini_r1.png`, `coathief/icoon/o1/gemini_r1.png`): allebei profiel en niet chibi, dus geen icoonpose (§0 nr. 3/19). Prompt r2 met één wijziging (driekwart concreet beschreven: schuin naar de kijker, beide ogen zichtbaar; kop zo groot als het lijf) in beide `PROMPT.md`'s.

### [v0.0.1003] - Iconen: test O stap 5, iconen uit het Gemini-driekwartframe (28 nov)
- `icoon_pijplijn/o_naar_icoon.py`: Gemini-model → icoon zonder tekenen (natief raster, ruis samenvoegen op dE < 8, `kleur.py`, reductie met donker ≥ 1/3, oogvak met pupil + ring, achtergrond alleen wit dat aan de rand vastzit (crème in de figuur blijft), 12 varianten hoogte × rasterfase, minst hoekige wint). `kleur.py`: tinten op relatieve plek + absolute helderheid samen (één hoofdtint wordt niet opgerekt); kleurvel blijft gelijk.
- Iconen: `viscacha/icoon/o2/r2/`, `coathief/icoon/o1/r2/`; vel voor Jordi `icoon_pijplijn/test_O_vel.png` (`o_vel.py`).

### [v0.0.1004] - Iconen: test O afgerond, route O vervalt voor slanke vormen (28 nov)
- Jordi: "Zapacha is een andere interpretatie, wat meer op 4 poten staand dan onze sprite, niet heel slecht, maar voor dat specifieke ontwerp lukt het niet. bij Coathief hallucineert gemini er meer een brilbeer hoofd op idd". Route O vervalt voor slanke vormen (`ICOON_WERKWIJZE.md` §0 nr. 20, §2); `kleur.py` blijft als gedeelde kleurvertaling. Uitkomst in `ROUTES_TESTEN.md`; volgende stap test B. Wachtrij ongewijzigd (geen soort kreeg route O).

### [v0.0.1005] - Iconen: fase 1 verwerkt, fase 2 klaargezet (28 nov)
- `claude/nifty-pasteur-tlozyd` (test O, v0.0.956–0.0.960) gemerged: `kleur.py` goedgekeurd, route O vervalt voor slanke vormen (§0 nr. 20).
- Voorstel: route O helemaal laten vallen; fase 2 = test A (massief, bestaande modellen Cholucha/Hexpress) en test B (slank, Zapacha + Coathief) in twee aparte gesprekken, beide zonder Gemini. Opdrachten in `ROUTES_TESTEN.md` verwijzen nu naar `kleur.py` en de reductie uit `o_naar_icoon.py` (niet opnieuw bouwen). `PLAN.md` fase 2 bijgewerkt.

### [v0.0.1006] - Iconen: test A (route G+) op Cholucha en Hexpress (29 nov)
- `claude/jolly-pascal-qcslsh` gemerged. Iconen uit de bestaande Gemini-modellen (`lama/fase3/icoon/gemini/r1.png`, `spooktrein_fase3/icoon/gemini/r1.png`) met `o_naar_icoon.py` + `kleur.py`; uitvoer in `icoon/a1/` (config, natief, icon.png, gif, rapport). Vel: `icoon_pijplijn/test_A_vel.png` (front | model | nieuw icoon | oude g1).
- Kleur: palet op de hoofdkleur vastgezet (Cholucha pal2: blauw poncho, bruin lijf, rood/magenta zadel, geel; Hexpress pal5: groen, bruin, rood), `donker_marge` 90 zodat donkere tinten in hun familie blijven i.p.v. grijs 14. Cholucha: crème/beige/rood/magenta via `familie` naar de juiste familie.
- `o_naar_icoon.py`: optionele stap `afronden` (buitenhoek tussen twee rechte randstukken weg; alleen weghalen, gelogd). `kleur.py`: `familie`-override naar een familie die een palet niet heeft wordt overgeslagen (gaf KeyError).
- Meting: Hexpress recht 0,13 / trapjes 51 (rond, OK); Cholucha recht 0,51 / trapjes 34 (nog rechthoekig: komt uit het blokkige model, afronden haalt 1 hoek weg) en 13 kleuren (max 11). Pupillen terug via het oogvak (Cholucha 1, Hexpress 2). Wacht op Jordi's oordeel.

### [v0.0.1007] - Iconen: test A vergeleken met Gen 7–9 (29 nov)
- Jordi: "voor het blote oog zijn ze prima, als ik iets verder ga kijken is cholucha misschien nog aan de hoekige kant, ga eens vergelijken met andere niet gen 3 vormen, wat latere designs, misschien gen 7-9, klopt de belijning, de kleur, de vorm, de manier waarop de sprites verkleind zijn?"
- Vergelijkingsvel `icoon_pijplijn/test_A_vergelijk_gen7_9.png`; bevindingen in `ROUTES_TESTEN.md` (Uitkomsten, test A). Kort: in-game iconen (`icon.png`, alle generaties) hebben de hele omtrek in 15, onze regel 15 boven / 14 onder komt uit de vanilla GBA-iconen; Cholucha had te veel kleuren (13) en is hoekiger dan alle Gen 7–9-viervoeters (poten één blok in het model); Gen 7–9 vergroten kop en ogen.
- `o_naar_icoon.py`: optie `omlijn_uniform` (hele rand 15). Variant `a2` voor beide soorten: rand 15, Cholucha 10 kleuren.

### [v0.0.1008] - Iconen: omlijning helemaal 15, test A afgerond (29 nov)
- Jordi: "1 ja, maar pas zapacha maar niet meer aan" · "2 laat maar voor nu, ze hoeven niet perfect te zijn, kijk bijv naar farigiraf, dat is ook geen mooi icoontje, maar dat maakt niemand uit. Ze moeten gewoon oke zijn en niet negatief opvallen" · "3 dat was sowieso al onze bevinding toch voor alle iconen?"
- `ICOON_WERKWIJZE.md` §0 nr. 21 (hele omtrek index 15, zoals de in-game iconen; Zapacha niet aanpassen) en nr. 22 (niet perfect willen maken, Farigiraf als maatstaf); nr. 5 verduidelijkt (één factor per onderdeel; kop mag groter, zoals nr. 2).
- `icoon_check.py`: check "omlijning boven donkerder dan onder" (uit de GBA-iconen) vervangen door "omlijning = index 15". `o_naar_icoon.py`: `omlijn_uniform` staat standaard aan.
- Test A-besluit in `ROUTES_TESTEN.md`: route G+ (variant a2) is oké voor massieve vormen.

### [v0.0.1009] - Iconen: Cholucha en Hexpress af (29 nov)
- Jordi: "ja, zet ze maar in af". Variant a2 (route G+) gekopieerd naar `lama/fase3/icoon/af/` en `spooktrein_fase3/icoon/af/` (icon.png, icon_anim.gif, config.json); `WACHTRIJ.md` opnieuw gegenereerd.

### [v0.0.991] - Tweede pseudo: ster → supernova → zwart gat (29 nov)
- Idee van Jordi vastgelegd in `IDEEEN.md` (citaten), `POKEMON.md` en Stand van zaken: Dragon/Cosmic-pseudo naast de satelliet-lijn, eerste vorm vroeg te krijgen (gym 4), ontwerp = kosmische draak met ster-, supernova- en zwart-gat-elementen. Levels en stats later.
- Ontwerpkeuzes erbij (29 nov): blauw-wit, wyvern (fase 3 compleet, met gradaties ernaartoe), alle fases kosmisch/buitenaards.
- Jordi's keuze buitenaardse kenmerken (1, 2, 4, 5; sterrenhemel valt af) in `IDEEEN.md`; nieuwe map `docs/concept/sprites/ster_pseudo/` met `SPEC.md` en Gemini-prompt r1 voor fase 3 (zwart gat).
- Fase 3 r2-prompt: lijf = zwart gat (A), Outer Wilds-achtig zonder ring, minder Charizard (`PROMPT_r2.md`).
- Fase 3 r3a/r3b-prompts: buitenaardse vleugels (vlies naar de kern gezogen / zwevende scherven), blauw-wit terug bij de kern.
- Fase 3 r4-prompt: kopstekels → zwevende scherven zoals de vleugels (bijlage r3b).
- Fase 3: Gemini r5 (zonder mond) bevroren als model (`fase3_zwart_gat/model/model.png`), SPEC bijgewerkt; spritefase gestart.
- **Fase 3 (zwart gat) frontsprite af** (`docs/concept/sprites/ster_pseudo/fase3_zwart_gat/af/zwart_gat.png` = eindkeuring ek5): model Gemini r5; sprite r1–r4b (keurder PASS), eindkeuring ek1–ek5 met Jordi's punten (kop rond, mond, scherven smooth diagonaal, poten en staart vloeiend; "De vormen in het model zijn leidend"). Op het overzichtsvel (sectie New, na de satelliet-lijn). Overdracht voor fase 2: `ster_pseudo/OVERDRACHT_FASE2.md`. Naam open.

### [v0.0.992] - Voorstellen early route bug en tweede Dragon-lijn (29 nov)
- `docs/concept/IDEEEN.md`: Jordi's vraag en zes voorstellen van Claude (3 bug, 3 Dragon), allemaal open.

### [v0.0.993] - Tweede ronde bug- en Dragon-voorstellen; pitahaya-lijn is geen pseudo (29 nov)
- `docs/concept/IDEEEN.md`: Jordi's reactie op ronde 1 en een tweede ronde (5 bug, 6 mythische draken), allemaal open.
- Pitahaya-lijn is niet pseudo (Jordi): gecorrigeerd in `CLAUDE.md`, `POKEMON.md`, `IDEEEN.md`.

### [v0.0.994] - Derde ronde bug- en Dragon-voorstellen; waterbeertje voorlopig favoriet (29 nov)
- `docs/concept/IDEEEN.md`: Jordi's reactie op ronde 2 (waterbeertje beste optie, Bug/Steel overdone) en ronde 3 (types waterbeertje, 4 bugs, 7 bekendere mythische draken), open.

### [v0.0.995] - Dragon/Cosmic-voorstellen (29 nov)
- `docs/concept/IDEEEN.md`: Jordi wil richting Dragon/Cosmic; vijf voorstellen, open. Duizendpoot bestaat al (Venipede, Sizzlipede).

### [v0.0.996] - Besloten: Dragon/Cosmic-drakenlijn ster → supernova → zwart gat (29 nov)
- Jordi's besluit genoteerd in `IDEEEN.md`, `POKEMON.md` (Nieuwe Pokémon) en `TODO.md` (Ontwerpen); ontwerp en types per fase open.
- `IDEEEN.md`: hooiwagen-voorstellen (verschil met spinnen + vier lijnen), open.

### [v0.0.997] - Hooiwagen-lijn: concept "misbegrepen maar vreedzaam" (29 nov)
- `IDEEEN.md`: gesprek over de hooiwagen (eerdere fases, sprite-aanpak poten) en Jordi's concept: langpootmug en hooiwagen, misbegrepen zoals Absol, vreedzame Pokémon. Rest open.

### [v0.0.998] - Early route bug: langpootmug → hooiwagen (29 nov)
- Besloten (Jordi): langpootmug redelijk early route, evolueert tussen lv 20 en 30 in de hooiwagen; lijf groot genoeg en leesbare ogen, hooiwagen anders dan bestaande spinnen. Genoteerd in `IDEEEN.md` en `TODO.md`, met vijf thema-voorstellen (open).

### [v0.0.999] - Hooiwagen: vreedzame boer, typetwijfel (29 nov)
- `IDEEEN.md`: Jordi kiest richting vreedzame boer; twijfel over Bug/Grass; type-alternatieven van Claude (open).

### [v0.0.1000] - Langpootmug Bug, hooiwagen Bug/Ground (29 nov)
- Besloten (Jordi): langpootmug puur Bug en nog geen boer; hooiwagen Bug/Ground, ploegt met zijn eigen poten. In `IDEEEN.md` en `TODO.md`, met designvoorstellen voor de langpootmug (open).

### [v0.0.1001] - Langpootmug: SPEC en Gemini-startprompt (29 nov)
- `docs/concept/sprites/langpootmug/SPEC.md` en `gemini/PROMPT.md` (L1 slungel + L2 de bange, Jordi). Langpootmug en hooiwagen komen op het overzichtsvel na Cuychu als ze af zijn (Jordi).

### [v0.0.1002] - Langpootmug: Gemini r1 en prompt v2 (29 nov)
- `langpootmug/gemini/r1.png` (Jordi: "nog net teveel dier en te weinig pokemon"); `PROMPT_v2.md` met Pokémon-verhoudingen in maten.

### [v0.0.1003] - Langpootmug: Gemini r2 en potenprompt (29 nov)
- `r2.png` (lijf/hoofd goed, poten stijf) en `r2b_poten.png` (Jordi: "beetje te random"); `PROMPT_r3_poten.md`: nieuw gesprek met r2 als bijlage, alleen de poten, geordend in 3 paren.

### [v0.0.1004] - Langpootmug: prompt v3 (langpootmug-kenmerken terug) (29 nov)
- `PROMPT_v3.md`: Pokémon-hoofd van r2 houden, poten 2–3× de lijflengte, lange smalle vleugels opzij, slank lijf; vervangt de potenprompt.

### [v0.0.1005] - Langpootmug r3; eerst een design-hook kiezen (29 nov)
- `langpootmug/gemini/r3.png` (Jordi: "dit is geen pokemon"); SPEC bijgewerkt; les in `GEMINI.md`: zonder design-hook schommelt Gemini tussen dier en mascotte.

### [v0.0.1006] - Langpootmug: design-hook gekozen, prompt v4 (29 nov)
- Jordi: verstopt onder zijn vleugels + eng patroon op de buitenkant. SPEC bijgewerkt, `gemini/PROMPT_v4.md`.

### [v0.0.1007] - Langpootmug r4 en prompt v5 (29 nov)
- `r4.png` (Jordi: "dit is geen langpootmug meer"); voorstel v5: verstoppen áchter de vleugels, achterlijf en lange poten zichtbaar (`PROMPT_v5.md`).

### [v0.0.1008] - Langpootmug r5 (29 nov)
- `r5.png` (Jordi: "deze vind ik erg leuk"); spritetest en aandachtspunten in de SPEC.

### [v0.0.1009] - Langpootmug: bijsturing r5 (29 nov)
- `gemini/BIJSTUUR_r5.md`: grotere echte ogen + opgeruimd gezicht, 6 poten met spitse punten.

### [v0.0.1010] - Langpootmug r5b; handjes terug (29 nov)
- `r5b.png`: handjes voor de mond waren weg door Claudes "clean up" (Jordi vond ze juist geinig); bijsturing 2 in `BIJSTUUR_r5.md`; les in `GEMINI.md`.

### [v0.0.1011] - Langpootmug: model r5c (29 nov)
- `gemini/r5c.png` = `model/model.png` (handjes terug, grotere ogen, 6 bruine poten); spritetest 64 px leest goed.

### [v0.0.1012] - Langpootmug: frontsprite af (29 nov)
- Early route bug fase 1 (puur Bug; evolueert lv 20–30 in de hooiwagen, Bug/Ground). Model Gemini r5c (langpootmug met mottenvleugel met vals oog, bange grote ogen, handjes voor de mond), sprite 48 px hoog (44×48).
- Rondes: r1–r2 (overname model, ogen van Spinarak, handjes, knieën), r3 kleur/volume, r4–eindkeuring (keurderpunten), r6 = r3 + verre vleugel/linkervoelspriet uit de eindkeuring + schaduwronde, r7b volume verre vleugel. `af/langpootmug.png` = r7b.
- Op het overzichtsvel na Cuychu (`maak_vel.py`). Lessen in `SPRITE_WERKWIJZE.md`.

### [v0.0.1013] - Overdracht hooiwagen (29 nov)
- `docs/concept/sprites/langpootmug/OVERDRACHT_HOOIWAGEN.md` voor een nieuw gesprek; Stand van zaken: early route insect = langpootmug → hooiwagen.

### [v0.0.1014] - Ster-pseudo fase 2: richting en prompt r1 (29 nov)
- Jordi's keuzes voor fase 2 (supernova) in `SPEC.md` en `IDEEEN.md`; Gemini-prompt r1 in `ster_pseudo/fase2_supernova/gemini/PROMPT_r1.md`.

### [v0.0.1015] - Ster-pseudo fase 2 (supernova): frontsprite af (1 dec)
- Gemini-rondes r1–r6 voor fase 2; Jordi liet zelf drie versies maken en koos nummer 3 als model (`ster_pseudo/fase2_supernova/model/model.png`).
- Sprite: r1–r3 (maker, model overgenomen), keuring r2 (BIJNA), eindkeuring Dragonfly Cave ek1 (paars opgetild), gezicht naar het model (oog = schuine amandel, mond = één doorlopende lijn); Jordi koos g2 en ek1-kleuren → `fase2_supernova/af/supernova.png` (54 × 44, Dragon/Cosmic, naam open). Op het overzichtsvel na de satelliet-lijn.
- Meting verre vleugel aan Gen 3-sprites (`model_bouw/gen3_vleugels.py`): wortels op gelijke hoogte, grootte vrij.

### [v0.0.1016] - Ster-pseudo fase 1: richting en prompt r1 (4 dec)
- Jordi's keuzes voor fase 1 (heldere blauw-witte bol, twee poten, kleine vliezen aan de voorpoten, gladde kop) in `docs/concept/sprites/ster_pseudo/SPEC.md`; Gemini-prompt `ster_pseudo/fase1_ster/gemini/PROMPT_r1.md`.

### [v0.0.1017] - Ster-pseudo fase 1: Gemini r1 (4 dec)
- `ster_pseudo/fase1_ster/gemini/r1.jpg` met kritiek van Claude en voorstel `PROMPT_r2.md`.

### [v0.0.1018] - Ster-pseudo fase 1: Gemini r2, prompt r3 (lichtvlies) (4 dec)
- `r2.jpg` (vleugel "te dierlijk", Jordi); Jordi koos een lichtvlies; `PROMPT_r3.md`.

### [v0.0.1019] - Ster-pseudo fase 1: Gemini r3, prompt r4 from scratch (4 dec)
- `r3.jpg` (vliezen weg); `PROMPT_r4.md` nieuw vanaf nul (Jordi).

### [v0.0.1020] - Ster-pseudo fase 1: Gemini r4, prompt r5 (4 dec)
- `r4.jpg` (vlies goed maar te laag/horizontaal, kop minder, mond); `PROMPT_r5.md`: r3 als basis + vliezen van r4.

### [v0.0.1021] - Ster-pseudo fase 1: prompt r6 from scratch (4 dec)
- r5 vervalt (Gemini kan geen twee bijlagen combineren); `PROMPT_r6.md`.

### [v0.0.1022] - Ster-pseudo fase 1: Gemini r6, modelkandidaat (6 dec)
- `r6.png` (kop te dolfijn/zeehond, vleugels goed); op Jordi's voorstel r2 + vleugels van r6: `fase1_ster/model_bouw/r2_vleugels_r6.png`.

### [v0.0.1023] - Ster-pseudo fase 1: plakmodel vervalt, prompt r7 (6 dec)
- Plakmodel afgekeurd ("prutswerk", Jordi); `PROMPT_r7.md` vanaf nul: kop naar r2 (platte hagedissensnuit), vliezen naar r6.

### [v0.0.1024] - Ster-pseudo fase 1: Gemini r7, prompt r8 (6 dec)
- `r7.png` (kop slecht, Jordi wil de kop van r2); `PROMPT_r8.md`: r2 als bijlage, alleen het vleugelmateriaal.

### [v0.0.1025] - Ster-pseudo fase 1: model bevroren (Gemini r8), natief raster (6 dec)
- `fase1_ster/model/model.png` = r8 ("bouw deze maar"); natief raster 66×66 (dier ±39×35) in `sprite_r1/`.

### [v0.0.1026] - Ster-pseudo fase 1: sprite r1–r3, keuring PASS (7 dec)
- `fase1_ster/sprite_r1–r3/` (natief raster overgenomen, ovaal/oog/bol/dij naar het model); keurder PASS.

### [v0.0.1027] - Ster-pseudo fase 1: sprite r4 (7 dec)
- Jordi's punten op r3: bolomtrek als nette cirkel, minder rechte lijnen, vleugel→bol geleidelijker, staart, kopdeuk, nek.

### [v0.0.1028] - Ster-pseudo fase 1: sprite r5 (8 dec)
- Staartbovenrand zonder recht stuk, kop ronder (Jordi over r4).

### [v0.0.1029] - Ster-pseudo fase 1 (ster): frontsprite af (8 dec)
- `docs/concept/sprites/ster_pseudo/fase1_ster/af/ster.png` (= sprite r5; model Gemini r8, natief raster 1-op-1, rondes naar het model en Jordi's punten). Op het overzichtsvel vóór de supernova. Daarmee is de ster-pseudo-lijn af; namen open.

### [v0.0.1030] - Naamvoorstellen ster-pseudo-lijn (8 dec)
- Drie sets in `docs/concept/NAAMVOORSTELLEN.md`, open.

### [v0.0.1031] - Namen ster-pseudo-lijn: Stellet, Supernyx, Singulord (8 dec)
- Jordi koos Stellet → Supernyx → Singulord; vastgelegd in `POKEMON.md` (Werknamen), `NAAMVOORSTELLEN.md`, SPEC en op het overzichtsvel.

### [v0.0.1032] - Hooiwagen: frontsprite af (8 dec)
- Fase 2 van langpootmug → hooiwagen (Bug/Ground, vreedzame boer). Ontwerp: na afgekeurde rondes (hooi/strohoed, landbouwmachines) Gemini v6 B: rode koepel met crème onderkaak en glimlach, ronde ogen vóór op het lijf, crème knieballen, aarde aan de onderpoten; torentje bovenop weg (Jordi). 6 poten zoals Game Freak spinachtigen vereenvoudigt (Jordi: "Bouw maar met 6 poten dan").
- Sprite r1–r10: lijf op één schaal uit het model (oogzone-vervorming maakte het lijf hoekig), ogen groter dan het model (Jordi: "vind ik juist wel mooi"), uitlopende onderpoten, achterste linkerpoot schuiner. `af/hooiwagen.png` = eindkeuring op r9 (pootranden gelijkmatig, omlijning volgens Dragonfly Cave). Op het overzichtsvel na de langpootmug. Naam open.
- Lessen in `docs/lessen/GEMINI.md` (voorwerp niet noemen als lichaamsdeel, hybride = vorm van het voorwerp + materiaal van het dier, olijfgroen + bouten = leger).

### [v0.0.1033] - Namen langpootmug-lijn: Tillegs en Harvestilt (8 dec)
- Jordi koos **Tillegs** (langpootmug; "Zelfs passend bij tipula") en **Harvestilt** (hooiwagen). Vastgelegd in `NAAMVOORSTELLEN.md`, `POKEMON.md` (Werknamen), beide SPEC's en het overzichtsvel.
### [v0.0.1010] - Iconen: test A verwerkt, wachtrij per vorm (29 nov)
- `claude/nice-gauss-735b7l` (test A) gemerged: route G+ "oké" voor massieve vormen (recept a2: palet vast op de hoofdkleur, donker_marge 90, hele rand 15); Cholucha en Hexpress af; §0 nr. 21–22.
- Met die merge kwam ook het parallelle iconenwerk van `main` (27 nov, `graphics_proef/`, `rug_icoon_studie/per_bouw/REGELS_PER_BOUW.md`) binnen. Gumfish-icoon (af volgens Jordi, 27 nov) gekopieerd naar `blobfish/icoon/af/icon.png`, zodat de wachtrij hem telt.
- `WACHTRIJ.md`: massief → route G+ (60 open), slank wacht op test B (56 open); 16 af.
- Changelog: de iconensecties van deze branch (vroeger v0.0.943–0.0.961 en v0.0.987–0.0.990, botsend met `main`) hernummerd naar v0.0.987–0.0.1009.
### [v0.0.1011] - Iconen: test B (route 2+, front per onderdeel verkleinen) op Zapacha en Coathief (29 nov)
- `claude/jolly-pascal-qcslsh` gemerged (kleur.py e.d.).
- Nieuw: `docs/concept/sprites/icoon_pijplijn/delen_naar_icoon.py`: kleur.py op de hele front, onderdelen (polygonen) met eigen factor rond hun aanhechtpunt (kop ×1,13 / 1,25 / 1,40 = varianten A/B/C, staart/poten volgens de meetstudie), oog 1-op-1, minst hoekige rasterfase, schaduw.py per onderdeel. Vel: `b_vel.py` → `icoon_pijplijn/test_B_vel.png`.
- `icoon_proefrit/schaduw.py`: optionele `masker` en `aandeel` per groep (schaduw per onderdeel); zonder die velden werkt hij als voorheen.
- Uitvoer: `viscacha/icoon/b1/`, `coathief/icoon/b1/` (config, icon_A/B/C, gifs, rapport). Geen pixelfixes.
- Eigen oordeel: Zapacha herkenbaar en rond (B en C halen de normen), zwakker dan het goedgekeurde icoon; Coathief herkenbaar maar te hoekig, en kleur.py maakte het bruine lijf grijs (per soort opgelost met `vast`). Jordi's oordeel volgt; uitkomst in `ROUTES_TESTEN.md`.

### [v0.0.1012] - Iconen: test B vergeleken met Gen 7–9-iconen (29 nov)
- Jordi over test B: "Zapacha is duidelijk minder mooi dan het goedgekeurde icoon, omdat de verhoudingen telkens net anders een beetje lijken af te wijken en het goedgekeurde icoon netjes en smooth is"; in §0 als nr. 21.
- Nieuw: `icoon_pijplijn/staart_vergelijk.py` + vel `staart_vergelijk.png` (18 Gen 7–9-iconen met staart naast Zapacha/Coathief, met recht/trapjes/omlijning/dunne delen). Uitkomst in `ROUTES_TESTEN.md`: echte staarten en poten houden altijd een kleurstreep tussen twee lijnen (≥ 3 px breed) en een gladde omtrek; route 2+ niet.

### [v0.0.1013] - Iconen: test B verwerkt, consistentielijst, test 2++ klaar (29 nov)
- `claude/sharp-volta-kyx8u9` (test B) gemerged; zijn §0-regel is nr. 23 geworden (botste met nr. 21 van test A).
- Jordi: "ze hoeven niet perfect te zijn, wel consistent. Dat zit hem in dingen als niks kleiner dan 3 pixels dik (indien dat echt zo is) hetzelfde belijnd en gekleurd, smooth ronde vormen en niks hoekig en misschien nog andere consistenties die ik gemist heb" → consistentielijst C1–C8 met normen en checks in §1 van `ICOON_WERKWIJZE.md` (C1, C6, C7 aangevuld door Claude).
- Jordi: "maatwerk met krabbels wil ik echt niet gaan doen" (§0 nr. 24) · "als er een hele lijst aan icoontjes af is die 80-90% kloppen, dat ik een vel doorloop en per vorm aangeef wat er nog kan verbeteren, maar niet tot in den treurigheid itereren" (§0 nr. 25; §4 stap 6: keuren per vorm, één reparatieronde als scriptregel).
- Test 2++ (slank, geen Gemini) klaargezet in `ROUTES_TESTEN.md`: route 2+ met dunne delen ≥ 3 px, omtrek glad langs de front, één set factoren per bouw; op Zapacha, Coathief, Princadee en Kadabra (regional).

### [v0.0.1014] - Iconen: eerst een agent, dan Jordi (29 nov)
- Jordi: "1 reparatieronde wil ik niet hard maken" → vaste ene reparatieronde uit §4 stap 6 gehaald.
- Jordi: "ik merk dat Claude steeds laagdrempeliger om mijn mening gaat vragen met dingen die niet eerst mijn kant op hadden gehoeven, omdat een agent dat al had kunnen controleren" → §0 nr. 26; §4 stap 5: altijd een verse keurder-agent met §0 en C1–C8 vóór Jordi, punten eerst repareren; naar Jordi alleen smaak, herkenbaarheid op het eindvel en echte keuzes.

### [v0.0.1015] - Iconen: test 2++ (route 2+ met vaste regels C1/C4/C6) (29 nov)
- `icoon_pijplijn/delen_naar_icoon.py` herschreven: onderdelen met een type en één vaste factorset per bouw (C6, geen factoren per onderdeel), dunne aanhangsels in de front dikker langs de middellijn vóór het verkleinen (C1), overbemonsterde reductie + gelogde gladregels voor hapers/inkepingen/trapjes (C4), rand 15, oog 1-op-1, palet per soort met reden.
- Getest op Zapacha, Coathief, Princadee en Kadabra (regional): `*/icoon/b2/`, vel `icoon_pijplijn/test_2pp_vel.png`. Rechte stukken overal binnen de norm, trapjes nergens (40–45 tegen ≥ 46); keurder-agent alle vier NEE; Zapacha haalt de ijking niet. Uitkomst en cijfers in `ROUTES_TESTEN.md`; besluit bij Jordi.
- Jordi: "ja ook voor het oog zijn dit echt geen mooie sprites en ze halen de 6-7/10 ranking niet". Route 2++ vervalt (ICOON_WERKWIJZE §0 nr. 27); slank heeft nog geen route.

### [v0.0.1016] - Iconen: test 2++ verwerkt, test G+ slank klaar (29 nov)
- `claude/admiring-mendel-5e1ah4` (test 2++) gemerged: route 2++ afgewezen (§0 nr. 27); front per onderdeel verkleinen valt af voor slanke vormen.
- Open vragen van het testgesprek zelf beslist (§0 nr. 26): C0 "eerst op het oog 6–7/10" vooraan in de consistentielijst; C1-uitzondering voor snorharen, antennes en draden buiten het silhouet als 1-px stompjes (Gen 3-data: Meowth, Persian, Cutiefly; `EISEN_ICOON.md` 13e).
- Richting slank: de route G-proef maakte van Zapacha een balletje omdat onze prompt om "chubbier ... rounded" vroeg. Nieuwe houding `slank` in `prompt.py` (zelfde houding en verhoudingen, geen balletje); test G+ slank klaar in `ROUTES_TESTEN.md` met prompts voor Zapacha, Coathief en Princadee (`<soort>/icoon/gemini/PROMPT_slank.md`). Reserve: route B na eigen ijking.
- Nog te repareren (technisch): de check "frame 2 10–50 % anders" geeft ook NEE bij goedgekeurde iconen (Cholucha).

### [v0.0.1017] - Iconen: test G+ slank (29 nov)
- Drie Gemini-modellen met de slank-prompt opgeslagen (`viscacha/`, `coathief/`, `awki/icoon/gemini/r1_slank.png`); Jordi: Gemini heeft ze nauwelijks veranderd.
- `o_naar_icoon.py`: optie `verdik` (C1-verdikken langs de middellijn op het hele model, alleen dunne delen, `uitsluit` voor snorharen), `model_crop` (de front zelf als model, kleur van de hoek = achtergrond), k na het verdikken op de doelhoogte. `pip install scipy scikit-image` nodig voor `verdik`.
- Iconen uit het model (`icoon/gs2/`) en, op verzoek van Jordi als controle, uit de front (`icoon/gf2/`); vel `icoon_pijplijn/test_Gslank_vel.png`.
- Uitkomst: verse keurder alle zes NEE (3–4/10); front-versie even goed als de Gemini-versie, dus geen Gemini nodig, maar het recept haalt C0 niet voor slanke vormen. Details en cijfers in `ROUTES_TESTEN.md`. Wacht op Jordi.

### [v0.0.1018] - Iconen: test G+ slank verwerkt, route G32 klaargezet (29 nov)
- `claude/inspiring-curie-c8c9lu` (test G+ slank) gemerged: geen van de zes iconen haalt C0 (keurder 3–4/10), uit het Gemini-model én uit de front; Gemini tekende met de slank-prompt de front opnieuw. Slank heeft nog geen recept (§2 bijgewerkt).
- Nieuwe route G32 (logica): Gemini tekent het icoon direct op 32 px, zonder verkleining. Bewijs dat het kan: Gemini r1 van 18 nov bij de viscacha (grote kop, dikke poten, gladde omtrek); de toen afgekeurde grijze rand is nu sowieso regel (rand 15). Prompt `icoon32` in `prompt.py`; prompts voor Coathief en Princadee klaar (`PROMPT_32.md`); Zapacha's model bestaat al. Testopdracht in `ROUTES_TESTEN.md`.

### [v0.0.1019] - Iconen: route P (compacte pose) klaargezet (29 nov)
- Jordi: "de icoontjes makkelijker te maken zouden zijn als de poses wat simplistischer worden, bijvoorbeeld princadee is telkens niet mooi door de geheven vleugel". Nagekeken op 16 Gen 7–8-soorten (`icoon_pijplijn/pose_front_vs_icoon_gen7_9.png`): uitgespreide poses worden in het icoon compact (Braviary, Hawlucha, Talonflame vleugels in; Decidueye hurkt; Lycanroc zit), compacte soorten houden hun pose.
- Route P: Gemini zet de soort in een compacte pose op frontmaat (prompt `compact` in `prompt.py`), vulgraad ≥ 0,55, dan het goedgekeurde G+-recept voor massief. Prompts voor Zapacha, Coathief en Princadee (`PROMPT_compact.md`); testopdracht in `ROUTES_TESTEN.md`.

### [v0.0.1020] - Iconen: route P met één poseverandering per soort (29 nov)
- Jordi: "Gemini maakt ze nu allemaal opgekropt liggend". Oorzaak: onze prompt ("compact resting pose ... everything held close"). Prompt `compact` in `prompt.py` vraagt nu één benoemde poseverandering per soort en verbiedt liggen/opkrullen; nieuwe prompts voor Zapacha, Coathief, Princadee.
- Selectie (Jordi: "welke pokemon een pose verandering nodig zouden hebben"): alleen slanke soorten, alleen het deel dat van het lijf af steekt (geheven vleugel, opgeheven poot, hoge staart); Claude per soort één regel in NOTITIES; massief houdt de pose. In `ROUTES_TESTEN.md`.

### [v0.0.1021] - Iconen: paradoxvel, test V klaar (29 nov)
- Vergelijking front/icoon van alle 20 paradox-Pokémon (`icoon_pijplijn/pose_front_vs_icoon_paradox.png`): 16 houden de pose, lange delen worden korter en de kop groter; alleen Iron Valiant krijgt een andere pose; Iron Moth en Iron Jugulis houden hun uitgespreide delen. Jordi: "ok dan is een andere pose een noodoplossing" (§2 van de werkwijze).
- Test V klaargezet (parallel aan P): Gemini houdt de pose en past alleen de verhoudingen aan op frontmaat (kop ×1,5, lange delen een kwart korter, ledematen niet dunner), daarna het G+-recept. Prompt `verhouding` in `prompt.py`; prompts voor Zapacha, Coathief, Princadee en Llamauler (`PROMPT_verh.md`).

### [v0.0.1022] - Iconen: test V gestopt (29 nov)
- Jordi: "zelfde issue, gemini past amper iets aan". Test V niet doorgezet: de modellen zijn vrijwel de front, dus het zou de al afgewezen front-reductie voor slank herhalen. Les in `GEMINI.md`: Gemini verandert op frontmaat wel de pose (één benoemd deel), niet de verhoudingen.
### [v0.0.1023] - Iconen: test P (compacte pose) uitgevoerd (29 nov)
- Jordi's drie compacte Gemini-modellen opgeslagen als `gemini/r1_compact.png` (Zapacha, Coathief, Princadee). Vulgraad 0,62 / 0,69 / 0,65: alle drie massief.
- Iconen met het G+-recept (palet met de hand, `donker_marge` 90, rand 15, pupil, verdikken, frame 2 per script; niets getekend): `viscacha/icoon/p2/`, `coathief/icoon/p1/`, `awki/icoon/p1/`. Vel `icoon_pijplijn/test_P_vel.png` (`test_P_vel.py`).
- Eigen oordeel en verse keurder: alle drie NEE (C0 3–4/10). Gemini laat in de compacte pose de kenmerken vallen (oren en staart van Zapacha, geringde staart van Coathief, vleugels van Princadee); bij Princadee haalt ook de verkleining C2–C4 niet. Details in `ROUTES_TESTEN.md` → Test P.
- Princadee-icoon in twee versies (op Jordi's verzoek): p1 netjes afgewerkt t.o.v. het model (`awki/icoon/p1_net/`) en een Princadee-versie van het Pidgeotto-icoon (`awki/icoon/p_pidgeotto/`); vel `icoon_pijplijn/test_P_princadee_vel.png`. Keurder 6 en 6,5/10.
- Jordi keurt beide Princadee-versies af: "de hele poses niet kloppen, nu met de pidgeotto vergelijking zie je het perfect, de hele hoek is veel meer van bovenop". Rapport voor het methodiekgesprek: `icoon_pijplijn/RAPPORT_TEST_P.md`.

### [v0.0.1024] - Iconen: test P verwerkt, test H klaar (29 nov)
- `claude/vigilant-brahmagupta-seeb1p` (test P) gemerged. In de werkwijze verwerkt (het testgesprek mocht dat niet): §1 lat A/B voorop ("A) de pokemon herkenbaar is en B) niet negatief opvalt"; meetpunten wegen minder), §0 nr. 28 kijkhoek van bovenaf ("de hele hoek is veel meer van bovenop"), §0 nr. 29 afwijkende pose niet afkeuren alleen om de afwijking.
- Test H: alleen onderzoeken of Gemini Princadee in de juiste kijkhoek kan zetten (Jordi: "we gaan hier puur princadee voor gebruiken"); voorstelprompt `awki/icoon/gemini/PROMPT_hoek.md`. Coathief p1 blijft optie.

### [v0.0.1025] - Iconen: test H (kijkhoek van bovenaf) geslaagd (29 nov)
- Test H op Princadee: Gemini zet de soort in de icoonhoek (van bovenaf, zoals het Pidgeotto-icoon). Checklist H0–H5, 2 rondes, 6 prompts; h_r2b gekozen (Jordi: "voor het blote oog is het ook B", "met vlag en wimpel is geslaagd"). Log en sjabloon `awki/icoon/gemini/HOEK_LOG.md`, rapport `icoon_pijplijn/RAPPORT_TEST_H.md`, uitkomst in `ROUTES_TESTEN.md`, les in `GEMINI.md`.
- A/B-test van de ijkpunten gestart: icoon van r2b volgens het G+-recept (`awki/icoon/h_ijk/`) en een vrije vertaling (`awki/icoon/h_vrij/`).

### [v0.0.1026] - Iconen: Princadee-icoon uit de icoonhoek, frame 2-regel (29 nov)
- A/B van r2b: A (ijkpunten, G+-recept) wint van B (vrij); Jordi: "A is op alle fronten beter. Hele nette vertaling van r2b" · "Ik vind b ook niet herkenbaarder".
- A afgewerkt tot `awki/icoon/h_ijk2/` (snavel, pupil, klauwen); Jordi: "frame 1 vind ik goedgekeurd".
- Frame 2 voortaan zoals de in-game iconen: lijf 1 px omlaag, onderste 4 rijen (voeten) blijven (`icoon_pijplijn/frame2.py`, in `o_naar_icoon.py` en `model_naar_icoon.py`); Jordi: "zoals tranquill". ICOON_WERKWIJZE §0 nr. 30 en C8 bijgewerkt.


### [v0.0.1027] - Iconen: test H verwerkt, route H kandidaat voor slank (29 nov)
- `claude/kind-keller-73bjc1` (test H) gemerged. Princadee-icoon (h_ijk2) naar `awki/icoon/af/` (Jordi: "frame 1 vind ik goedgekeurd"; frame 2 volgens `frame2.py`).
- §2 van de werkwijze: route H (kijkhoek van bovenaf via Gemini, dan het G+-recept) als kandidaat voor slanke vormen, bewezen op Princadee; vertaling naar andere vormen in test H2 (Sunperor, Curiqui). Wachtrij: slank → "H (kandidaat, na test H2)".

### [v0.0.1028] - Iconen: test H2 (kijkhoek voor Sunperor en Curiqui) (29 nov)
- Test H2: Gemini zet Curiqui (`nachtaap_fase3/icoon/gemini/h_r2b.png`, 2 rondes) en Sunperor (`koningstiran/icoon/gemini/h_r3a.png`, 4 rondes) in de icoonhoek; per soort vergelijkingsiconen (`h_ref.png`, script `icoon_pijplijn/h2_ref.py`), checklist en `HOEK_LOG.md`. Jordi: "ja 2b is herkenbaar" · "ja je mag 3a dan vastleggen."
- Sjabloon v2 met bouwblokken liggend/rechtop en rapport voor het methodiekgesprek: `icoon_pijplijn/RAPPORT_TEST_H2.md`; uitkomst en Jordi's woorden in `ROUTES_TESTEN.md` (Test H2); les in `docs/lessen/GEMINI.md`.
- Merges: `claude/jolly-pascal-qcslsh` en `claude/kind-keller-73bjc1` (test H).

### [v0.0.1029] - Iconen: test H2 verwerkt (29 nov)
- `claude/wonderful-carson-bz3qwd` (test H2) gemerged: Gemini zet ook Curiqui en Sunperor in de icoonhoek (met kanttekeningen: Curiqui 2 ledematen in beeld, Sunperor nauwelijks verkort; kop groter/poten korter moet het icoonrecept doen). Sjabloon v2 (bouwblokken liggend/rechtop, precies één deel dicht, één gezichtskenmerk). Hun §0-regel werd nr. 31 (botste met nr. 30 frame 2).
- Route H in §2 bijgewerkt; test H3 (blinde proef, één prompt per soort: Kudoro, Sputnot, Yakuray) loopt.

### [v0.0.1030] - Yakuray: linkeroog ook geel; iconen test H3 voorbereid (29 nov)
- **Yakuray (Uku Pacha):** linkeroog van wit naar het gele van het rechteroog (4 pixels naar index 13, pupil blijft). Het verschil kwam uit Gemini r2 en was nooit besloten; Jordi: "ja, maak de linkse ook maar geel". `uku_pacha/af/uku_pacha.png` en `_8x`, overzichtsvel en `icoon/gemini/front_8x.png` + `h_ref.png` bijgewerkt.
- **Iconen test H3 (blinde proef sjabloon v2):** voor Kudoro, Sputnot en Yakuray `front_8x.png`, referentievel `h_ref.png` (Sawsbuck/Stantler/Wyrdeer, Magnemite/Beldum/Bronzor, Arbok/Zweilous/Seviper), checklist met nagemeten normen en één prompt in `<soort>/icoon/gemini/HOEK_LOG.md`. Wacht op Jordi's Gemini-pogingen. Yakuray-prompt: "calm look" (eigen invulling van Claude) vervangen door "closed mouth".

### [v0.0.1031] - Iconen: test H3 (blinde proef sjabloon v2) (29 nov)
- Eén prompt per soort, één poging van Jordi: **Kudoro lukt** (eigen viervoeterblok; hoorns vereenvoudigd, consistent met het Wyrdeer-icoon), **Yakuray lukt** (RECHTOP aangepast, nek omlaag; Jordi: "geen kritiekpunten"), **Sputnot lukt niet** (front overgetekend; voorwerpblok te zwak).
- `ROUTES_TESTEN.md` kopje "Test H3" met Jordi's woorden; `icoon_pijplijn/RAPPORT_TEST_H3.md` (wat sjabloon v2 per bouw mist); uitkomsten in de drie `HOEK_LOG.md`'s; vergelijkingsvel `impala_lijn/kudu/icoon/gemini/h3_vel_wyrdeer.png`.

### [v0.0.1032] - Iconen: test H3 Sputnot geëvalueerd (29 nov)
- Sputnot (voorwerp) lukt niet via de kijkhoekprompt: 6 prompts, 10 pogingen; Gemini geeft óf de front, óf een bovenaanzicht met het oog onderaan (0,78–0,91 van de bol; echte ronde iconen 0,45–0,6) en 2–5 antennes. Jordi: "genoeg prompts gedaan nu, laten we evalueren, het wordt niet beter"
- Rapport, ROUTES_TESTEN en Sputnot-log bijgewerkt; vergelijkingsvel `satelliet_lijn/fase1/icoon/gemini/h3_vel_rond.png` (alle pogingen + Magnemite, Beldum, Meltan). Bron voor het Sputnot-icoon (front of `h3_v2_a`) wacht op Jordi.

### [v0.0.1033] - Iconen: Sputnot-model vastgelegd (29 nov)
- `satelliet_lijn/fase1/icoon/gemini/h3_v2_a.png` (prompt 2: bol van boven, antennes naar achteren, 3 antennes) is het Sputnot-model; Jordi: "ja, leg v2_a maar vast". Kandidatenvel `h3_vel_kandidaten.png`.

### [v0.0.1034] - Iconen: test H3 alle drie gelukt (29 nov)
- Sputnot telt als gelukt met prompt 2 (voorwerpblok v2); Jordi: "sputnot is toch gewoon wel gelukt?". Rapport, ROUTES_TESTEN en log aangepast.

### [v0.0.1035] - Iconen: route H klaargezet voor alle open soorten (29 nov)
- Jordi: "ik wil het zodanig voor elkaar hebben dat Claude zelf passende prompts zou kunnen bedenken". `icoon_pijplijn/HOEK_REGELS.md` (7 blokken met hun geteste soort, velden, verboden woorden, keuring, max. 2 prompts), `hoek_prompt.py` (fiche → prompt, maakt front_8x.png), `hoek_fiches.json` (116 open soorten: 110 nieuw ingevuld uit front + SPEC, 6 met vastgelegd model), `prompts/GESPREK_1–22.md` (kant-en-klare prompts per gesprek). ICOON_WERKWIJZE §2 route H, SESSIE.md stap 1.

### [v0.0.1036] - Iconen: test H3 en route H verwerkt, wachtrij volgt de fiches (29 nov)
- `claude/focused-feynman-dzmy3m` gemerged (test H3: Kudoro, Yakuray in één prompt, Sputnot met prompt 2; `HOEK_REGELS.md`, `hoek_fiches.json`, `hoek_prompt.py`, prompts voor alle 22 gesprekken). §0: nr. 31 (Kudoro: attribuut vereenvoudigd mag) en nr. 32 (geen aparte test per nieuwe bouw) van die branch; de Zapacha-regel is daardoor nr. 33 geworden. Changelogversies van die branch hernummerd naar v0.0.1030–1035.
- `wachtrij.py` leest de route nu uit `hoek_fiches.json` (blok per soort): 109 open soorten op route H (rechtop 41, voorwerp 22, viervoeter 17, zwevend 16, liggend 9, slang 5), 5 rond via G+, 9 route 1.
- `HOEK_REGELS.md` §4: na Claude's keuze een verse keurder-agent vóór Jordi (§0 nr. 26).

### [v0.0.1037] - Iconen: gesprek 1 met voorwerpen (29 nov)
- Jordi: "maak een prompt voor gesprek 1 met een paar voorwerpen erin". Gesprek 1 = Palpaca, Llamauler (viervoeter, lange nek) + Cryomet, Scrapstack, Baltoy (regional) (voorwerp, het zwakst geteste blok). `wachtrij.py` (lijst EERST), alle `prompts/GESPREK_*.md` opnieuw gemaakt (21 gesprekken). Twee fichezinnen rechtgezet (Baltoy "stays", Scrapstack ogen dubbel).

### [v0.0.1038] - Iconen: gesprek 1, kijkhoekmodellen vastgelegd (4 dec)
- Merge `claude/jolly-pascal-qcslsh` (conflicten in changelog en `GEMINI.md`: beide kanten gehouden; overzichtsvel opnieuw).
- Route H, gesprek 1: modellen vastgelegd in `hoek_fiches.json`: Palpaca `alpaca/icoon/gemini/h_a.png` (prompt 1), Llamauler `lama/fase2/icoon/gemini/h_p2a.png` (prompt 2: nek leunt naar voren), Baltoy (regional) `baltoy_regional/icoon/gemini/h_a.png` (prompt 1), Cryomet `ijskomeet/icoon/gemini/h_p4a.png` (prompt 4, ijsschots), Scrapstack `spooktrein_fase1/icoon/gemini/h_p3a.png` (prompt 3, wiel en schoorsteen rechtop). Verloop per voorwerp in `icoon/gemini/HOEK_LOG.md`; G+-pogingen (`r1.png`) van Cryomet en Scrapstack afgekeurd ("te rond", "vooraanzicht").
- Jordi: "Jij moet geen iconen bouwen. Dat komt later. We maken alleen de modellen." → ICOON_WERKWIJZE §0 nr. 34, `SESSIE.md`: een iconengesprek levert alleen de modellen; proefreducties weggehaald.
- `HOEK_REGELS.md`: voorwerpblok eerst de bouw van het ding beschrijven (Jordi's uitleg voor Cryomet en Scrapstack).
- `wachtrij.py`: lijnnummers bijgewerkt na de nieuwe soorten op het overzichtsvel (langpootmug, supernova, zwart gat; nieuwe lijn Ster-pseudo); `WACHTRIJ.md` en `prompts/GESPREK_2–22.md` opnieuw (22 gesprekken).

### [v0.0.1039] - Iconen gesprek 1: voorwerpen zonder bovenaanzicht (7 dec)
- Promptanalyse voorwerpblok (`icoon_pijplijn/analyse/`); Jordi: "Solrock heeft geen bovenaanzicht. Dus we kunnen cheaten" · "rolycoly/carkol/bronzong ook" → `HOEK_REGELS.md` §5.
- Baltoy (regional): model = de front zelf (Jordi: "Baltoy gewoon gelijk trekken zoveel mogelijk"). Scrapstack: voorstel model = de front (p3a voegde niets toe). Cryomet: prompt 5 (vuur naar achteren). Cryomet- en Scrapstack-model eerder ten onrechte vastgelegd en teruggedraaid (§0 nr. 35).

### [v0.0.1040] - Iconen gesprek 1 af: alle vijf modellen vast (7 dec)
- Scrapstack: model = G+ r1 (`spooktrein_fase1/icoon/gemini/r1.png`); Jordi: "en scrapstack is prima ja".
- Cryomet: p5a/p5b alsnog opgeslagen (Jordi: "alleen de hoek van het ijs veranderd ... een paar gekke lijnen"); G+ houding voorwerp r2 werd een bal; model = de front. Jordi: "we houden cryomet gewoon als model" · "desnoods wordt dat maar gewoon een simplistische versie".
- In-game vergelijkingsvellen vuur/staart en veel-delen-ontwerpen (`icoon_pijplijn/analyse/`); ICOON_WERKWIJZE §0 nr. 36 (eerst het icoononderzoek lezen; geen "icon" of verhoudingswoorden in een modelprompt).
- Rapport voor het methodiekgesprek: `icoon_pijplijn/RAPPORT_GESPREK_1.md`; WACHTRIJ: gesprek 1 alle modellen vast.

### [v0.0.1041] - Iconen: onderzoek icoon rechtstreeks uit het model (7 dec)
- Gesprek 1 (branch `ccr-12e3c262-009qez`, modellen Palpaca, Llamauler, Baltoy, Scrapstack, Cryomet; §0 nr. 34–36) gemerged.
- Jordi: "laten een agent eens onderzoeken of het mogelijk is om iconen te bouwen gewoon vanuit het model en zo ja, voor hoeveel pokemon dat zou werken" · "en dan bedoel ik dat ze vertalen zoals de al goedgekeurde iconen". Agent-onderzoek: `icoon_pijplijn/ONDERZOEK_ICOON_UIT_MODEL.md`, vel `onderzoek_uit_model_vel.png`, proeficonen in `<soort>/icoon/um1/`. Uitkomst: nee voor de lat 6–7/10 (proefsoorten 2–5,5/10). De 17 goedgekeurde iconen: compacte fronts worden bijna gewoon verkleind, slanke krijgen ×1,3–2,0 meer massa en een andere hoek of pose, en die komt altijd uit een andere bron (GF-icoon, Gemini-model, handwerk). Het Gemini-bronmodel van de front was nergens beter dan de front.

### [v0.0.1042] - Iconen: recept vastgelegd in o_naar_icoon.py (8 dec)
- Jordi: "Cholucha en vooral princadee was wel zodanig soepel dat ik het niet erg vind. Graag, dit gesprek is er om methodiek te fixen". In gesprek 1 ging model → icoon mis doordat het recept werd overgeslagen (automatisch palet: pal0 bij Palpaca, Llamauler, Baltoy).
- `o_naar_icoon.py` stopt nu zonder `kleurcfg.pal` + `pal_reden`; `donker_marge` 90 en verdikken standaard aan (rand 15 en `frame2.py` waren al standaard). Bug opgelost: een front als model (pitch 1) ging door een 3×3-mediaan en vervaagde; nu 1-op-1 (getest op Baltoy: 14 kleuren in, 14 uit). Princadee-config geeft nog hetzelfde icoon (99 % gelijk). Regel in ICOON_WERKWIJZE §2.

### [v0.0.1043] - Iconen: Cryomet-icoon uit de front afgewerkt (9 dec)
- `claude/jolly-pascal-qcslsh` gemerged (conflict changelog: beide delen gehouden; overzichtsvel opnieuw gemaakt met `maak_vel.py`, gelijk).
- Proeficoon um1 netjes afgewerkt zonder opnieuw te ontwerpen: `docs/concept/sprites/ijskomeet/icoon/um2/afwerk.py` (log `rapport.txt`, pixelfixes `fixes.json`, vel `vel.png`): staartrand naar lichtblauw 12, staartruis per pixel tegen de front gemeten, losse stippen weg, rand ronder (twijfelpixels), binnenomlijning langs de bolcirkel uit de front en een ooglid in 14; 46 pixels gewijzigd, 3 rondes, keurder 6,5/10.
- Jordi: "Ja prima zo" → `docs/concept/sprites/ijskomeet/icoon/af/` (icon.png, icon_anim.gif). Citaten en afwerkstappen in `icoon_pijplijn/ROUTES_TESTEN.md` → "Cryomet: front-icoon afgewerkt".
- `ICOON_WERKWIJZE.md` §0 nr. 37: geen ring om een oog (bril); een lijn tussen delen volgt de gemeten vorm van het voorste deel.

### [v0.0.1044] - Iconen: route F (front + afwerking) in de methodiek (9 dec)
- Cryomet af (Jordi: "Ja prima zo"; branch `claude/cryomet-icoon-afwerken-pm5kas` gemerged, §0 nr. 37 binnenomlijning). Route F in ICOON_WERKWIJZE §2: front verkleinen + afwerking volgens `ijskomeet/icoon/um2/afwerk.py`. Wachtrij: voorwerpen (front is al het model, HOEK_REGELS §5) op route F. Changelognummers van de merges rechtgezet (v0.0.1041–1043).

### [v0.0.1045] - Iconen gesprek 1: Palpaca, Llamauler, Scrapstack en Baltoy ter keuring (15 dec)
- `claude/jolly-pascal-qcslsh` gemerged (Cryomet af, route F; conflict changelog: beide delen gehouden).
- Iconen gebouwd op de vastgelegde modellen, niets getekend: Palpaca (`alpaca/icoon/h2f2/`, model h_a, k 2, pal0 + 3 pixelfixes oog/oor), Llamauler (`lama/fase2/icoon/h3f/`, model h_p2a, zonder verdikken, pal5 + ooglid), Scrapstack (`spooktrein_fase1/icoon/g2f/`, G+ r1, `donker_deel` 0,75, pal5 + 4 fixes wielhoeken), Baltoy regional (`baltoy_regional/icoon/f3f/`, route F uit de front, pal2 zoals de in-game Baltoy, grijze steen, 5 fixes pupillen en hoeken).
- Drie rondes met een keurder-agent (r1 4–6/10 → r3 5–6,5/10; alle vier "tonen ja", Scrapstack met kanttekening: wiel leest als klont). Vel voor Jordi: `icoon_pijplijn/gesprek1_vel_jordi.png`.
- Gereedschap: `o_naar_icoon.py` kreeg `pitch`-override; nieuw `icoon_pijplijn/pixelfix.py` en `gesprek_vel.py`. Lessen in ICOON_WERKWIJZE §2 (verdikken uit bij viervoeters, `donker_deel` bij lijnrijke modellen).

### [v0.0.1046] - Iconen gesprek 1 af: Palpaca, Llamauler, Scrapstack, Baltoy (15 dec)
- Jordi over de gesprek 1-iconen: "Hier wordt toch helemaal niet de succesvolle methode voor het omzetten naar iconen gebruikt?" · "Scrapstack is gewoon een 2d plaatje geworden ... dit is echt basic" → ICOON_WERKWIJZE §0 nr. 38–39: elk icoon eerst naast een gewone vlakverkleining van het model leggen.
- Nieuw: `icoon_pijplijn/vlak_naar_icoon.py` (BOX-verkleining van het model → frontkleuren → vast palet → rand 15 → frame 2; gelogde fixes).
- Vel versie 1 vs 2 (`icoon_pijplijn/gesprek1_versie1_vs_2.png`); Jordi: "door de afwezigheid van kleur zijn de eerste lamas het beste, scrapstack en baltoy de 2e". In `icoon/af/`: Palpaca (h2f2), Llamauler (h3f), Scrapstack (vlak v1 + ogen), Baltoy regional (vlak v2, grijze steen + pupillen). Recept per vorm in §2. Wachtrij: 23 af.

### [v0.0.1047] - Iconen: batch voorwerpen afgekeurd (15 dec)
- 17 voorwerpen (route F) via `vlak_naar_icoon.py` (+ oogvak, auto-palet); keurder liet er 6 door, Jordi keurde ze af: "ze zijn allemaal zo plat ... het schaduwgebruik klopt daar niet ... de bol is niet eens een bol" → ICOON_WERKWIJZE §0 nr. 40. Een proef met een lichtladder per kleurfamilie werd ruisiger (weggegooid). Uitkomst: automatisch verkleinen van de front haalt de lat niet (zoals `ONDERZOEK_ICOON_UIT_MODEL.md`); voorwerpen wachten op een besluit over de bron.

### [v0.0.1048] - Iconen: Cosmodome, Huacasa, Missingraph. opnieuw ingekleurd (15 dec)
- Jordi: "cosmodome en huacasa moeten beter ingekleurd worden", "het zijn de lijnen ... die harder moeten, zoals de sprite", "missingraph. moet de vage ogen zoals in de sprite krijgen". Handmatige kleurtabel per frontkleur (licht→donker), `vlak_naar_icoon.py` kreeg `modus: "meest"` (per blok de meest voorkomende kleur) en `lijnen` (blok wordt lijn vanaf een aandeel lijnkleur). Versies: Cosmodome v2–v6, Huacasa v2–v9, Missingraph. v2–v5; vel `icoon_pijplijn/batchF_vel_r2.png`.
- Keurder: Cosmodome 4/10 (lijnenweb, pupillen weg), Huacasa 4/10 (koud grijs, lagen ruis), Missingraph. 5/10; Errorlog en Malhydra 6/10. Niets naar `af/`. Jordi: "dat is overigens wat er bij capykart, rowmate etc ook allemaal fout ging, het was een kopie van het silhouet, maar voor de rest is de inkleuring een effen brei" → ICOON_WERKWIJZE §0 nr. 41.

### [v0.0.1049] - Iconen: Cosmodome rondere bollen, Missingraph. zonder rand (15 dec)
- Jordi: "de bollen van cosmodome moeten ronder, missingraph. heeft een zwarte omlijning die niet helemaal klopt, de rest vind ik prima". Huacasa v9, Errorlog en Malhydra v1 goedgekeurd.
- Nieuw `icoon_pijplijn/half_icoon.py`: exacte 2x2-reductie van de front (methode Krassault): lijn vanaf 2 lijnpixels per blok, anders meest voorkomende kleur → handmatige kleurtabel. Cosmodome h6 (wit 3, lila 12, ring 11, panelen 4). `vlak_naar_icoon.py` kreeg `rand: false`: Missingraph. v6 zonder doorlopende rand. Proef `bol_plak.py` (bollen apart plakken) hielp niet. Keurder: beide tonen. Vel `icoon_pijplijn/batchF_vel_r3.png`. Wacht op Jordi's akkoord voor `af/`.
- Jordi: "ik kan 800000 gemini modellen maken, maar als jij modellen niet goed vertaalt naar een icoon maakt dat geen zak uit" en "ik wil juist door met zo weinig mogelijk gemini modellen".

### [v0.0.1050] - Iconen: 5 af, 12 voorwerpen via 2x2-reductie (15 dec)
- Jordi: "prima en door" → in `icoon/af/`: Cosmodome (h6), Huacasa (v9), Missingraph. (v6), Errorlog en Malhydra (v1). Wachtrij: 28 af.
- `half_icoon.py`: lege randen na de reductie weg, offset 1 werkt aan de rand van de front. De 12 afgekeurde voorwerpen opnieuw met de 2x2-reductie + handmatige kleurtabel per soort (`<map>/icoon/h0`, `h1`; keuze in `icoon_pijplijn/batchH_lijst.json`); vel `icoon_pijplijn/batchH_vel_r1.png`.
- Keurder: tonen Regicosmo (7), DJ Rotom (6), Grainglass (6); niet: Blobble, Orbiwatch, Hauntflare, Wagogogon, Capykart, Rowmate, Regiaqua, Sputnot, Lunacrim (gezicht/oog weg of hoofdkleur buiten het palet).

### [v0.0.1051] - Iconen: 5 voorwerpen af, 6 hersteld (16 dec)
- Jordi: "spudnot is goed genoeg, orbiwatch ook, capykart ook ... dj rotom prima ... regicosmo wel ok denk ik" → in `icoon/af/`: Sputnot, Orbiwatch, Capykart, DJ Rotom, Regicosmo (half_icoon). Wachtrij: 33 af.
- Herstel na Jordi's punten (vel `icoon_pijplijn/batchH_vel_r2.png`): Blobble o2 (ogen + ruis weg via gelogde fixes), Wagogogon o3 (groen hoofd, ogen als fixes), Rowmate o2 (kalebas 7/6), Grainglass o1 (oogvak), Lunacrim o4 (rechterkant rood i.p.v. zwart, oog als fixes), Regiaqua o3. `half_icoon.py` kreeg `ogen`, `geen_lijn`. Keurder: Blobble, Wagogogon tonen; Rowmate, Grainglass, Lunacrim (oog), Regiaqua nog niet. Hauntflare: "beter, maar nog niet goed genoeg" (geen herstel, punt onbekend).

### [v0.0.1052] - Iconen: terug naar route 2 met de oogregels (16 dec)
- Jordi: "Je bent volgens mij maar gewoon wat aan het doen en niet de manier aan het volgen van hoe eerdere goede iconen ontstonden" en "De ogen zijn het belangrijkste en dat doe je keer op keer fout. We hebben toch onderzocht naar hoe dat bij de andere iconen zit? Volg dat" → ICOON_WERKWIJZE §0 nr. 42.
- Proef Blobble en Hauntflare via `icoon_proefrit/route2.py` + NOTITIES.md (onmisbare kenmerken) + gelogde fixes volgens EISEN_ICOON (oog = opbouw van de front, kleiner, 2–3 px, plek uit de front; geen ring): Blobble r5 (ogen 2x2 zwart, hangende lip met twee lobben), Hauntflare r5 (symmetrische boze ogen, grijns 5 px). Vel `icoon_pijplijn/route2_proef_vel.png`.

### [v0.0.1053] - Iconen gestopt (16 dec)
- Jordi over de route 2-proef Blobble/Hauntflare: "Nee echt lachwekkend slecht, stop maar" → ICOON_WERKWIJZE §0 nr. 43. Open: Blobble, Wagogogon, Rowmate, Grainglass, Lunacrim, Hauntflare, Regiaqua; gesprek 2-modellen; Curiqui, Sunperor, Kudoro, Yakuray.
### [v0.0.1046] - Iconen: plan voor zo min mogelijk werk voor Jordi (15 dec)
- Branch `claude/gallant-archimedes-i6rq8q` (iconen gesprek 1, afgekeurd: §0 nr. 38) gemerged. Diagnose: het recept bestond alleen als Cryomet-script en Claude's opdracht noemde voor Scrapstack een andere route dan de wachtrij.
- Jordi: "ik merk dat mijn motivatie daalt omdat ik het iconen werk echt niet leuk vind" · "nee iconen zijn nu nodig" · "want ik heb daar later ook geen zin in". `PLAN.md` onderaan: Jordi alleen nog Gemini-prompts per batch en één vel per batch; batch F eerst (gereedschap `route_f.py` + `maak_icoon.py` + 19 voorwerpen, opdracht `OPDRACHT_BATCH_F.md`). Stand van zaken in CLAUDE.md.

### [v0.0.1047] - Iconen: batch F (19 voorwerpen) (15 dec)
- `route_f.py` (Cryomet-afwerking algemeen, Cryomet komt identiek terug) en `maak_icoon.py` (één commando per soort, recept uit de wachtrij). Batch F op alle 19 voorwerpen: na een verse keurder halen alleen Claydol (regional) en DJ Rotom 6/10; Baltoy, Sputnot, Regicosmo 5–5,5; de rest 3,5–5,5. Route F werkt alleen voor eenvoudige vormen; voorwerpen met detail gaan naar route H/G+. Vellen `batch_F_vel.png`, `batch_F_keurder_vel.png`; uitkomst in `ROUTES_TESTEN.md`.

### [v0.0.1054] - Iconen: één methodiek (16 dec)
- Jordi: "Voeg alle icoon methodiek bestanden samen en maak een eenduidige methodiek van hoe van een model een net icoon gemaakt kan worden. Er dient rekening gehouden te worden met het model, want ogen en mond verschillen natuurlijk per pokemon. Zorg dat alle gesprekken hierna deze instructies vormen."
- Gemerged: `claude/gallant-archimedes-i6rq8q` (iconen tot "stop maar") en `claude/jolly-pascal-qcslsh` (batch F); conflict changelog: beide delen gehouden (twee secties v0.0.1046/1047 naast elkaar).
- Nieuw `docs/lessen/ICOON_WERKWIJZE.md` (enige bron): §0 13 verboden (samengevat uit de 43 correcties), lat A/B + C-lijst, bron per soort (`1` omkleuren, `front` via `half_icoon.py`, `kijkhoek` via Gemini + `o_naar_icoon.py`, `rond`), gezichtstabel (per oog en mond een vak met een vaste modus uit het model), 9 stappen, grenzen, Gemini-kijkhoekregels, gereedschap en een opdracht om te plakken. Oude versie met alle citaten: `docs/lessen/naslag/ICOON_WERKWIJZE_tot_16dec.md`; alle andere icoonbestanden hebben bovenaan een vervallen-regel.
- `half_icoon.py`: Nieuwe gezichtsmodi `glans` (donker oog, glans blijft) en `pupil` (oogwit, pupil blijft) en `gezicht.json` per icoon; bestaande modi ongewijzigd (DJ Rotom komt identiek terug). Nieuw `maak_varianten.py` (4 rasterfasen, kiest de fase waarin elk gezichtsonderdeel er is, `KEUZE.txt`, `varianten_8x.png`) en `kleurtabel.py` (eerste kleurtabel via `kleur.py`). Intern geproefd op Hauntflare en Blobble (niet getoond, geen icoon af).
- `wachtrij.py`: routes heten nu `1`, `front`, `kijkhoek: <blok>`, `rond`. Vervallen scripts (`route_f.py`, `maak_icoon.py`, `vlak_naar_icoon.py`, `delen_naar_icoon.py`, `model_naar_icoon.py`, `prompt.py`) weigeren te draaien zonder `--toch`. `SESSIE.md` verwijst naar §9.
- Vlekken (Jordi: "Er komen heel vaak vlekken, dat is niet de bedoeling", daarna over de vlekkenstap: "vlekken weghalen resulteert nu vaak in grote effen vlakken. Bij capykart verdwijnen de ogen weer. Dit kan echt niet. Kijk vooral hoe de andere generaties pokemon iconen gevormd worden. Ogen en mond indien een pokemon deze heeft mogen nooit ontbreken"): vlekkenstap en een bandenstap geprobeerd en weggehaald (effen vlakken). Meting op 1027 in-game iconen (ICOON_WERKWIJZE §3b): echte iconen hebben juist veel kleine toonstukjes (mediaan 34 %), maar binnen één kleurfamilie per deel; vlekken = een toon van een andere familie in een deel. Proef Capykart: houtschaduw 158,62,54 van rood 10 naar bruin 6 → vlekken weg, oog blijft. Regel in §0 nr. 14–15 en stap 3; `half_icoon.py` stopt zonder gezichtstabel (`ogen`, of `geen_gezicht` met reden).
- Keurrondes 2–4 voor Capykart, Hauntflare en Blobble. Capykart m6: houtschaduw op lijn 15 in plaats van rood, dus planklijnen zonder vlekken; rasterfase [0,1] voor een los oog. Hauntflare m4: wenkbrauwvakken nagemeten, keurder 6/10. Blobble m5: oog- en mondvakken nagemeten, kopschaduw in roze 10. `maak_varianten.py` telt een `donker`-vak pas als OK bij index 14/15. Lessen in ICOON_WERKWIJZE §0 nr. 14 en §4 stap 7: tinten op 14/15 nalopen, vakken zijn x1/y1-exclusief, keurdervoorstellen eerst nameten, geen vlekkenreparatie terugdraaien. Vel voor Jordi: `docs/concept/sprites/icoon_pijplijn/vel_jordi_16dec.png`.
- Jordi 16 dec: "Capykart prima" → `capykart/icoon/af/` = m6 (oud in `af/oud_voor_16dec/`). Hauntflare: rechteroog "lekt" → m5 in rasterfase f10, pupillen in het wit. Blobble: "grotere ogen dan in het model, geen neus, een gekke mond" → m6 met 1-px ogen, neus- en mondvak gaf in alle fasen gekras; gestopt na 6 rondes, keuze aan Jordi. Correcties als §0 nr. 16 en 17 in ICOON_WERKWIJZE.
- Jordi 16 dec over Hauntflare m5 en Blobble m6: "Allebei goed" → `hauntflare/icoon/af/` en `blobfish_fase2/icoon/af/`. Wachtrij: 35 van 137 af.
- `maak_varianten.py`: een pupil moet aan minstens 2 kanten wit naast zich hebben (vangt het "lekkende" Hauntflare-oog; f01 nu WEG, m5 komt identiek terug). ICOON_WERKWIJZE §7: proef van maak_varianten/pupil afgerond met Jordi's akkoord ("Ze zijn niet perfect, maar dat hoeft niet"); grens van de front-route (dunne gezichtslijnen) vastgelegd.

### [v0.0.1055] - Iconen: 7 kandidaten zonder Gemini-ronde (16 dec)
- Volgens `docs/lessen/ICOON_WERKWIJZE.md`, alleen soorten zonder Gemini-ronde. Route `front` (half_icoon via maak_varianten, gezichtstabel + nagelopen kleurtabel, Jordi's batch H-punten meegenomen): Wagogogon m2, Rowmate m2, Grainglass m2, Lunacrim m3, Regiaqua m2. Route `kijkhoek` met vastgelegd model (o_naar_icoon): Kudoro k2, Yakuray k3.
- Keurder-agent (3 rondes): Wagogogon 6,5, Regiaqua 6,5, Rowmate 6, Grainglass 6, Lunacrim 6, Kudoro 6, Yakuray 6 → kandidaat. Vel `icoon_pijplijn/vel_jordi_16dec_b.png`. Niet in `af/` zonder Jordi's akkoord.
- Vastgelopen: Curiqui (ogen in het masker en de spiraalstaart overleven de reductie niet; pal2 heeft geen cyaan, pal4 maakt het lijf grijsblauw) en Sunperor (oog en lijfschaduw delen één brontint; smal, snavelklodder). Beide hebben een ander model of een andere route nodig.
- `maak_varianten.py`: rasterfasen die bij een 64 px brede front 33 px worden, worden overgeslagen (Wagogogon, Rowmate).

### [v0.0.1056] - Iconen: Kudoro en Grainglass af, Jordi's punten verwerkt (16 dec)
- Jordi: "Kudoro en Grainglass goed" → `icoon/af/` (Kudoro k2, Grainglass m2). "Overall best prima!"
- Nieuwe regels in ICOON_WERKWIJZE §0: nr. 18 genoeg schaduw / geen effen deel, nr. 19 losse delen blijven los, nr. 20 patronen zoals de officiële iconen.
- Reparaties: Rowmate m3 (kano licht/schaduw 7/6), Wagogogon m3 (geest meer schaduw, donker wagonmetaal 14), Lunacrim m5 (donkere kant 14), Regiaqua m5 (braillepunten 1 px los, zoals Regirock/Regice/Registeel), Yakuray k4 (4 gelogde fixes: lijn tussen de koppen).
- Curiqui en Sunperor geparkeerd (Jordi: "Die hebben wss een andere aanpak nodig. Ronde 3 voor curiqui is wel best aardig"), verder in een nieuw gesprek.

### [v0.0.1057] - Iconen: Rowmate, Wagogogon, Regiaqua, Lunacrim af; Yakuray vastgelopen (16 dec)
- Jordi akkoord op het vel na de reparaties; Lunacrim: "Rechtse lunacrim" (m5, grijze schaduwkant). In `icoon/af/`: Rowmate m3, Wagogogon m3, Regiaqua m5, Lunacrim m5. Wachtrij: 41 af.
- Jordi over Yakuray k4: "Rechterkop is te vroeg afgekapt en die linker is ook nog niet in verhouding" → ICOON_WERKWIJZE §0 nr. 21. k5–k7 (verdikken uit, donker_deel 0.75) hielpen niet; vastgelopen, keuze bij Jordi.

### [v0.0.1058] - Iconen: Yakuray af (16 dec)
- Jordi: "K5 is het netst, doordat de binnenlijnen er nog zijn. Ik weet dat ik die eerder afkeurde, maar hij is beter dan de rest" → Yakuray k5 (verdikken uit) in `icoon/af/`. Wachtrij: 42 af. Geparkeerd voor een nieuw gesprek: Curiqui, Sunperor.

### [v0.0.1059] - Iconen: eerst zonder Gemini (16 dec)
- Jordi: "Noteer dat we gaan proberen zoveel mogelijk zonder Gemini te doen eerst" → ICOON_WERKWIJZE §5 en de plakopdracht in §9.

### [v0.0.1060] - Iconen: Curiqui en Sunperor, nieuwe modellen nodig (16 dec)
- Jordi: "Curiqui en Sunperor iconen maken. Let op de juiste aanpak en de definitie in de iconen." Branch `claude/adoring-hawking-6qw51g` gemerged.
- Curiqui k5 (o_naar_icoon, exacte 2×) en m1 (natief raster → half_icoon via maak_varianten, oogvakken `licht`): kop verwassen, masker en spiraal weg; masker/ogen/snuit zijn in het model 1–2 px dunne lijnen.
- Sunperor: model h_r3a vraagt factor 2,6 (geen hele factor), daardoor geen binnenlijnen (0,017 tegen 0,16 in-game) en oog = lijfschaduw.
- Prompts voor nieuwe kijkhoekmodellen (gelijk aan h_r2b/h_r3a + gezicht uit grote vlakken in pixels + figuur op 2× icoonmaat voor een exacte 2×2-reductie): `icoon_pijplijn/prompts/CURIQUI_SUNPEROR_16dec.md`. Geldt als proef (§7) op deze 2 soorten.

### [v0.0.1057] - Iconen: alle pogingen Curiqui en Sunperor op één vel (16 dec)
- Jordi: "Nonsens, je zou van elk model een icoon moeten kunnen bouwen. Toon alle opties" · "Alles wat je al geprobeerd had bedoel ik he" · "Niet opnieuw" → ICOON_WERKWIJZE §0 nr. 18.
- Vel `icoon_pijplijn/vel_curiqui_sunperor_alle.png`: Curiqui k0–k5, m1 (4 fasen); Sunperor nov (graphics_proef icoon, r2, r3 A–D, r4), k0–k3. Een per ongeluk gestarte nieuwe reeks opties is weer verwijderd.

### [v0.0.1058] - Iconen: Curiqui af, Sunperor opnieuw (16 dec)
- Jordi: "K3 curiqui." → `nachtaap_fase3/icoon/af/` (k3, kijkhoek h_r2b, o_naar_icoon) + BRON.md; wachtrij bijgewerkt.
- Sunperor: Jordi's punten in ICOON_WERKWIJZE §0 nr. 19. From scratch op h_r3a: s1–s2 (lagere `donker_deel`, k 2,3): binnenlijnen terug (0,10–0,13), lijf nog effen. Jordi wijst nov_r4 aan als dichtst bij; welke onderdelen van die methode gelden is open (botst met §0 nr. 1, 2, 5, 14).

### [v0.0.1059] - Iconen: Sunperor s3–s5 (16 dec)
- Na Jordi's punt over effen vlakken: kleurladder per deel (lijf 6/14, buik 9/8, kuif 13/10, rand 12/11, snavel 2/1). Keurder: s5 5,5, s5b 5, s4 5, s4b 4,5; geen haalt B, oog en masker zwak; nov_r4 blijft beter in gezicht en kuifrand. Vastgelopen na 5 rondes; vel `icoon_pijplijn/vel_sunperor_s.png`.

### [v0.0.1060] - Iconen: Jordi bepaalt de lat (16 dec)
- Jordi: "Vanaf nu ga ik bepalen wat de lat is, jij kan dat niet betrouwbaar. Toon alle versies die je net gemaakt hebt" → ICOON_WERKWIJZE §0 nr. 20. Vel met alle 12 Sunperor-versies van vandaag (s1–s5b): `icoon_pijplijn/vel_sunperor_s_alle.png`.

### [v0.0.1061] - Iconen: Sunperor af (16 dec)
- Jordi: "S3b, alleen er zit nog een wit vlak tussen staf en hoofd, daar hoort gewoon niks te zitten" → s3b met 4 pixelfixes (ingesloten achtergrond, x11 rij 13–16 leeg) in `koningstiran/icoon/af/`. Wachtrij bijgewerkt.

### [v0.0.1062] - Iconen: Sunperor s6 (16 dec)
- Jordi: "Verleng de staf zodat de vleugel die vast houdt en zorg dat de linker poot terugkomt en er iets van het kleurpatroon in de kroon terug komt" → s6: kroonpatroon uit de s5b-reductie, staf verlengd tot de vleugel, linker poot terug. Vel `icoon_pijplijn/sunperor_s6.png`.

### [v0.0.1063] - Iconen: Sunperor s7 in af (16 dec)
- Jordi over s6: "De kroon is minder goed geworden, de rest goed" → s7: kroon weer als s3b, staf tot de vleugel en linker poot uit s6; in `koningstiran/icoon/af/`.

### [v0.0.1064] - Iconen: alle versies tonen, naar main (16 dec)
- Jordi: "Zo is hij goed, alles naar main pushen. Noteer ook dat in volgende gesprekken mij alle versies worden getoond, want ik merk dat Claude vaak teveel wil aanpassen en die daardoor slechter wordt" → ICOON_WERKWIJZE §0 nr. 21 en een vaste regel in CLAUDE.md; Stand van zaken: 37 van 137 iconen af.
### [v0.0.1061b] - Iconen: wachtrij-routes hersteld, batch zonder Gemini gestart (16 dec)
- `wachtrij.py`: de lijsten voor route 1, voorwerp, rond, draai en de lijnen stonden nog op de nummers van 28 nov; door de later toegevoegde soorten (Tillegs, Harvestilt, Stellet, Supernyx, Singulord) kregen o.a. Mr. Prime, Jynx, Dustly, Solclipse en Volugo ten onrechte route 1. Nu via de namen; Solclipse = `front`, Dustly = `rond`.
- Zonder Gemini (§5): Solclipse, Dustly, Gengas, Cuychu ronde 1 (`<soort>/icoon/m*`).
- Jordi over Solclipse: "Oy0 ox0 alles ok is de beste en sindsdien wordt elke versie daarna steeds slechter" → ICOON_WERKWIJZE §0 nr. 22; Solclipse m5 = m1 in fase oy0 ox0.
- Keurder: Solclipse m5, Dustly m5, Gengas m1 en Cuychu m2 kandidaat (alle 6/10; Cuychu na één reparatie: ooglap 49,41,57 → 14, zodat het oog zichtbaar wordt). Vel: `icoon_pijplijn/vel_jordi_16dec_d.png`.
- Jordi: "Toon de diverse rondes van de pokemon. Jij kan dat niet betrouwbaar kiezen welke de beste is" → ICOON_WERKWIJZE §0 nr. 23; vellen `icoon_pijplijn/rondes_{solclipse,dustly,gengas,cuychu}_16dec.png` (alle rondes, alle fasen).
- Jordi op de rondesvellen: Solclipse af (m1, fase oy0 ox0, `solrock_evo/icoon/af/`). Dustly: "heeft bij geen enkele goede ogen" (niet af). Gengas "de 2e" en Cuychu "de laatste": navraag welk plaatje.
- Gengas af (m1, rood kader = fase oy0 ox1, `gengas/icoon/af/`). Cuychu m3 = m1 fase oy1 ox1 + rood oogpuntje op Jordi's verzoek; ter goedkeuring (`cuyby_evo/icoon/m3_vs_m1_8x.png`).
- Jordi: "Cuychu is goed" → `cuyby_evo/icoon/af/` (m1 fase oy1 ox1 + rood oogpuntje). Wachtrij: 45 af. Prompts gesprek 2 (Bandolingo, Coathief, Vigiloot, Nocticue, Moonkey) opnieuw gegenereerd voor Jordi.
- Dustly af (m7, fase oy1 ox0): oogvakken nagemeten zodat de pupil uit het model komt (Jordi: "Dustly heeft geen pupillen en de oogvormen kloppen niet", daarna "Oy1 ox0 voor dustly is goed"). Les in ICOON_WERKWIJZE §4 stap 7.
- Jordi: "Frontsprites worden de modellen tenzij het echt niet anders kan" → ICOON_WERKWIJZE §0 nr. 29. Bandolingo, Coathief, Vigiloot, Nocticue, Moonkey en Curiqui ronde 1 op de front (`<soort>/icoon/f1/`).
- Keurder gesprek 2 (filter): reparaties Vigiloot f2 (lijf grijs 2/1) en Nocticue f2 (pupil 15). Vellen met alle rondes en fasen: `icoon_pijplijn/rondes_{bandolingo,coathief,vigiloot,nocticue,moonkey,curiqui}_16dec.png`.

### [v0.0.1065] - Iconen: batch achteraan de lijst, frontsprite als model (16 dec)
- Jordi: "Ga verder met de volgende iconen. We laten Gemini zoveel mogelijk achterwege. Frontsprites als model" en "Pak achterin de sprite lijst" → ICOON_WERKWIJZE §0 nr. 28. Werk van de andere iconensessie (affectionate-cray) samengevoegd; hun §0-punten 18–23 hernummerd tot 22–27.
- Route `front` (maak_varianten) voor Mamallpa (m1–m4), Pumakay (m1–m3), Kunturay (m1–m3), Hitmonchan, Hitmonlee, Poliwrath, Poliwhirl (m1), Jynx en Mr. Prime (m1–m2). NOTITIES per soort; vellen `icoon_pijplijn/rondes_<soort>_16dec.png`. Keuring loopt; nog niets in `af/`.
- Keurder ronde 1 verwerkt (alleen benoemde reparaties): Hitmonchan m2 (facetlijn 31,82,129 -> 4 tegen grijze spikkels; rechteroog telt daardoor in het script als WEG, wel donkerblauw zichtbaar), Mr. Prime m3 (linkeroogvak strak `donker` [29,16,31,20]). Vel met alle rondes en fasen: `icoon_pijplijn/vel_jordi_achteraan_16dec.png`. Open punten voor Jordi: Mamallpa-ogen gaan op in de gezichtslijnen, Kunturay-kop deelt zijn tint met de vuurpunten, Jynx-haar grijs 14 (geen donkerbruin in pal5).

### [v0.0.1066] - Iconen: Pumakay en Jynx af, oogreparaties (17 dec)
- Jordi: "Er zitten bij alle goede tussen, op 1 ding na. De ogen ontbreken telkens." Keuzes: Mamallpa m4 f00, Pumakay m3 f10 (af: "de enige met goede ogen"), Kunturay m1 f00, Hitmonchan m2 f00, Hitmonlee m1 f00, Poliwrath m1 f00, Poliwhirl m1 f00, Jynx m2 f00 (af: "prima ogen, niet super, maar goedgekeurd"), Mr. Prime m3 f00. ICOON_WERKWIJZE §0 nr. 29.
- `half_icoon.py`: optioneel `oog_vrij` (rond het oog wint de deelkleur uit het model, niet de lijn) en `oog_15` (donker oog wordt 15), in proef. Oogvarianten per soort in Jordi's fase: `icoon_pijplijn/vel_jordi_ogen_17dec.png`.

### [v0.0.1067] - Iconen: ogen vertalen zoals Game Freak (17 dec)
- Jordi: "Kunturay m4 is de enige die een pupil heeft"; daarna: "Nee niet hetzelfde oog als kunturay, je vertaalt de ogen naar een icoon zoals dat bij andere sprites gebeurt" (ICOON_WERKWIJZE §0 nr. 30). Studie van officiële front/icoon-paren; nieuwe oogmodus `gf` in `half_icoon.py` (proef). Nieuwe rondes: Mamallpa m7, Hitmonchan m6, Hitmonlee m5, Poliwrath m4, Poliwhirl m4, Mr. Prime m7 (vel `icoon_pijplijn/vel_jordi_ogen_gf_17dec.png`); tussenpogingen met het Kunturay-oog op `vel_jordi_pupil_17dec.png`.

### [v0.0.1068] - Iconen: Hitmons en Mr. Prime af, ogen per soort (17 dec)
- Hitmonchan (m6 f00), Hitmonlee (m5 f00) en Mr. Prime (m7 f00) af (Jordi: "De hitmons en Mr prime ok").
- ICOON_WERKWIJZE §0 nr 31: geen eenduidige oogregel, per soort vertalen naar het officiële icoon van een vergelijkbaar oog.
- `half_icoon.py`: pupilvak kan pupilkleuren uit het model meekrijgen (6e element), zodat een donkerdere omlijning niet als pupil telt.
- Nieuwe rondes: Poliwhirl m5, Poliwrath m5/m6, Mamallpa m8/m9; alle versies op `icoon_pijplijn/vel_jordi_ogen_per_soort_17dec.png`.

### [v0.0.1069] - Iconen: Poliwrath af, oogreparaties Poliwhirl en Mamallpa (17 dec)
- Poliwrath (m6 f00) af (Jordi: "Poliwrath m6 f00.").
- Poliwhirl: m1 f00 rechteroog opnieuw (m6 pupilkleuren, m7 + wit, m8 glans); Mamallpa: m8 f00 linkeroog opnieuw (m15 gespiegeld aan het rechteroog, m13/m14 zonder oog_vrij links). Alle versies op `icoon_pijplijn/vel_jordi_ogen_per_soort2_17dec.png`.

### [v0.0.1070] - Iconen: Poliwhirl en Mamallpa af (17 dec)
- Poliwhirl regional (m6 f00) en Mamallpa (m15 f01) af (Jordi: "Poliwhirl m6 f00. Mamallpa m15 f01"). WACHTRIJ: 55 van 137 af.

### [v0.0.1071] - Iconen: Bandolingo, Coathief, Vigiloot, Moonkey af (17 dec)
### [v0.0.1071] - Iconen: Kunturay af (17 dec)
- Kunturay (m4 f00) af (Jordi: "Rechts" bij m1 f00 / m4 f00). Alle soorten achteraan de lijst uit deze sessie zijn af. WACHTRIJ: 56 van 137 af.

### [v0.0.1072] - Les: na een samenvatting stoppen (17 dec)
- ICOON_WERKWIJZE §0 nr 32: na een samenvatting geen nieuwe soorten beginnen, volgende soorten in een nieuw gesprek (Jordi: "Nee want met een samenvatting gaat het fout"); nieuwe ronde eerst met een pixelvergelijking op verschil controleren.

### [v0.0.1073] - Iconen: Bandolingo, Coathief, Vigiloot, Moonkey af (17 dec)
### [v0.0.1066] - Iconen: Bandolingo, Coathief, Vigiloot, Moonkey af (17 dec)
- Merge van `main` (Curiqui en Sunperor af in een ander gesprek) en van het iconenwerk achterin de lijst (happy-planck); mijn §0-regel "front is het model" staat nu als nr. 29 naast nr. 28.
- Jordi op de rondesvellen: "Bandolingo linksboven" (f1 oy0 ox0), "Coathief ook de rood omlijnde" (f1 oy0 ox0), "Vigiloot 2e van links grijs" (f2 oy0 ox1), "Moonkey meest rechtse" (f1 oy1 ox1) → `icoon/af/`.
- Nocticue: "2e van links, maar moet betere binnenlijnen, zoals andere sprites uit andere gens" → f3–f5 met meer lijnen (lijn_min 1, lijn_L 35, beide); vel `icoon_pijplijn/rondes_nocticue_17dec.png`.

### [v0.0.1072] - Icoon: Nocticue af (17 dec)
- Jordi op het rondesvel: "2e van boven links perfect" → ronde f2 (front als model, pal2), fase oy0 ox0, in `nachtaap/icoon/af/`. De rondes f3–f5 met meer binnenlijnen zijn niet gekozen. Wachtrij: 53 van 137 af.

### [v0.0.1073] - Iconen gesprek 2: rondes Tillegs, Harvestilt, Kiskiddo, Hummlet, Soulibri (17 dec)
- Front als model (§0 nr. 28–29), eerste kleurtabel per soort, 4 rasterfasen per ronde. Tillegs f1–f2 (f2 lijn_min 3), Harvestilt f1–f3 (pal5, pal0, crème buik + lijn_min 3), Kiskiddo f1–f2 (f2 geel 9/8 i.p.v. oranje), Hummlet f1, Soulibri f1 (pal2) en f2 (pal0). Vellen `icoon_pijplijn/rondes_<soort>_17dec.png`; Jordi kiest.

### [v0.0.1074] - Icoon: Tillegs af; Kiskiddo en Harvestilt minder effen (17 dec)
- Tillegs af: f1 fase oy0 ox1 (Jordi: "Tillegs boven 3e van links is de enige die ik goed kan keuren").
- Jordi: "Kiskiddo is gewoon weer een effen vlak, totaal niet zoals de iconen die we al deden. Zelfde voor harvestilt." Oorzaak: de eerste kleurtabel was niet nagelopen (stap 3: 2–3 tonen per deel). Kiskiddo f3–f5 en Harvestilt f4–f6 met nagelopen tabellen; vellen `rondes_<soort>_17dec_b.png`.

### [v0.0.1075] - Iconen: weer volgens alle stappen (17 dec)
### [v0.0.1067] - Icoon: Nocticue af (17 dec)
- Jordi op het rondesvel: "2e van boven links perfect" → ronde f2 (front als model, pal2), fase oy0 ox0, in `nachtaap/icoon/af/`. De rondes f3–f5 met meer binnenlijnen zijn niet gekozen. Wachtrij: 53 van 137 af.

### [v0.0.1068] - Iconen gesprek 2: rondes Tillegs, Harvestilt, Kiskiddo, Hummlet, Soulibri (17 dec)
- Front als model (§0 nr. 28–29), eerste kleurtabel per soort, 4 rasterfasen per ronde. Tillegs f1–f2 (f2 lijn_min 3), Harvestilt f1–f3 (pal5, pal0, crème buik + lijn_min 3), Kiskiddo f1–f2 (f2 geel 9/8 i.p.v. oranje), Hummlet f1, Soulibri f1 (pal2) en f2 (pal0). Vellen `icoon_pijplijn/rondes_<soort>_17dec.png`; Jordi kiest.

### [v0.0.1069] - Icoon: Tillegs af; Kiskiddo en Harvestilt minder effen (17 dec)
- Tillegs af: f1 fase oy0 ox1 (Jordi: "Tillegs boven 3e van links is de enige die ik goed kan keuren").
- Jordi: "Kiskiddo is gewoon weer een effen vlak, totaal niet zoals de iconen die we al deden. Zelfde voor harvestilt." Oorzaak: de eerste kleurtabel was niet nagelopen (stap 3: 2–3 tonen per deel). Kiskiddo f3–f5 en Harvestilt f4–f6 met nagelopen tabellen; vellen `rondes_<soort>_17dec_b.png`.

### [v0.0.1070] - Iconen: weer volgens alle stappen (17 dec)
- Jordi: "Maar ook bij hummlet en soulibri", "Je volgt de goede aanpak niet meer". In ICOON_WERKWIJZE §0 nr. 30: front als model is geen kortere weg, stap 1–9 blijven (ik had NOTITIES, het nalopen van de kleurtabel, zelf kijken naast echte iconen en de keurder overgeslagen).
- NOTITIES (stap 1) voor Kiskiddo, Harvestilt, Hummlet, Soulibri; nagelopen kleurtabellen Hummlet f2 en Soulibri f3 (pal2) / f4 (pal0); stap-6-vellen `icoon_pijplijn/stap6_<soort>_17dec.png` naast echte iconen; keurder loopt. Kiskiddo (5 rondes) en Harvestilt (6) zitten op of over de grens van 5 rondes: Jordi beslist.
- Keurder (stap 7): kandidaten Hummlet f2 oy0ox0, Soulibri f3 en f4 (alle fasen); Kiskiddo en Harvestilt geen. Gerichte reparaties van de keurder gemaakt (boven de grens van 5 rondes, dus alleen ter keuze voor Jordi): Kiskiddo f6 (voorste vleugel 7), Harvestilt f7 (donkerrood 6; linkeroog blijft WEG). Eén vel met alle versies: `icoon_pijplijn/vel_gesprek2_alle_rondes_17dec.png`.

### [v0.0.1071] - Iconen: Hummlet en Soulibri af; Kiskiddo en Harvestilt vastgelopen (17 dec)
- Jordi: "Hummlet en Soulibri linksonder en de rest is gewoon niet goed" → Hummlet f2 oy0 ox0, Soulibri f4 (pal0) oy0 ox0 in `af/`.
- Kiskiddo ("heeft nergens een goed oog") en Harvestilt ("nog steeds te plat"): vastgelopen met de front als model; staat in hun NOTITIES.
- Kiskiddo en Harvestilt liggen voorlopig (Jordi: "Laat ze voorlopig liggen"); Stand van zaken bijgewerkt.

### [v0.0.1073] - Iconen: gnome-lijn, rondes voor Jordi (17 dec)
- Merge van de iconenbranches happy-planck en affectionate-cray (ICOON_WERKWIJZE §0: hun nr. 29–30 zijn nu nr. 33–34).
- Gnomini, Gnomad, Gnometrotter Rock/Ice/Grass via de front als model (§0 nr. 28/33), `geen_gezicht` (ogen onder de muts, geen mond; de neus gaat via de gewone reductie). Paletten: pal0 voor Gnomini, Gnomad, Rock (lavendel muts, roze lijf 11/10, broek 12/9); pal4 voor Ice en Grass.
- Keurder: Ice/Grass f1 magenta lijf (pal4 index 8) → f2 (roze 7/13: oranje vlekken) → f3 (alle roze 7: effen) → Ice f4 in pal0, Grass f4 met donkerste blad op 4 tegen grijze spikkels.
- Alle rondes en fasen op `docs/concept/sprites/icoon_pijplijn/rondes_gnome_17dec.png`; Jordi kiest.

### [v0.0.1074] - Iconen: gnome-lijn af (17 dec)
- Jordi: "Gnomini helemaal rechts, de rest linksboven". Gnomini f1 oy1 ox1; Gnomad, Gnometrotter Rock, Ice en Grass f1 oy0 ox0 (Ice en Grass dus de pal4-ronde f1). In `icoon/af/` met config en BRON.md; wachtrij bijgewerkt (70 van 137 af).

### [v0.0.1069] - Iconen: Poliwrath af, oogreparaties Poliwhirl en Mamallpa (17 dec)
- Poliwrath (m6 f00) af (Jordi: "Poliwrath m6 f00.").
- Poliwhirl: m1 f00 rechteroog opnieuw (m6 pupilkleuren, m7 + wit, m8 glans); Mamallpa: m8 f00 linkeroog opnieuw (m15 gespiegeld aan het rechteroog, m13/m14 zonder oog_vrij links). Alle versies op `icoon_pijplijn/vel_jordi_ogen_per_soort2_17dec.png`.

### [v0.0.1070] - Iconen: Poliwhirl en Mamallpa af (17 dec)
- Poliwhirl regional (m6 f00) en Mamallpa (m15 f01) af (Jordi: "Poliwhirl m6 f00. Mamallpa m15 f01"). WACHTRIJ: 55 van 137 af.

### [v0.0.1071] - Iconen: Bandolingo, Coathief, Vigiloot, Moonkey af (17 dec)
### [v0.0.1073] - Iconen: Bandolingo, Coathief, Vigiloot, Moonkey af (17 dec)
- Merge van `main` (Curiqui en Sunperor af in een ander gesprek) en van het iconenwerk achterin de lijst (happy-planck); mijn §0-regel "front is het model" staat nu als nr. 29 naast nr. 28.
- Jordi op de rondesvellen: "Bandolingo linksboven" (f1 oy0 ox0), "Coathief ook de rood omlijnde" (f1 oy0 ox0), "Vigiloot 2e van links grijs" (f2 oy0 ox1), "Moonkey meest rechtse" (f1 oy1 ox1) → `icoon/af/`.
- Nocticue: "2e van links, maar moet betere binnenlijnen, zoals andere sprites uit andere gens" → f3–f5 met meer lijnen (lijn_min 1, lijn_L 35, beide); vel `icoon_pijplijn/rondes_nocticue_17dec.png`.

### [v0.0.1072] - Icoon: Nocticue af (17 dec)
- Jordi op het rondesvel: "2e van boven links perfect" → ronde f2 (front als model, pal2), fase oy0 ox0, in `nachtaap/icoon/af/`. De rondes f3–f5 met meer binnenlijnen zijn niet gekozen. Wachtrij: 53 van 137 af.

### [v0.0.1073] - Iconen gesprek 2: rondes Tillegs, Harvestilt, Kiskiddo, Hummlet, Soulibri (17 dec)
- Front als model (§0 nr. 28–29), eerste kleurtabel per soort, 4 rasterfasen per ronde. Tillegs f1–f2 (f2 lijn_min 3), Harvestilt f1–f3 (pal5, pal0, crème buik + lijn_min 3), Kiskiddo f1–f2 (f2 geel 9/8 i.p.v. oranje), Hummlet f1, Soulibri f1 (pal2) en f2 (pal0). Vellen `icoon_pijplijn/rondes_<soort>_17dec.png`; Jordi kiest.

### [v0.0.1074] - Icoon: Tillegs af; Kiskiddo en Harvestilt minder effen (17 dec)
- Tillegs af: f1 fase oy0 ox1 (Jordi: "Tillegs boven 3e van links is de enige die ik goed kan keuren").
- Jordi: "Kiskiddo is gewoon weer een effen vlak, totaal niet zoals de iconen die we al deden. Zelfde voor harvestilt." Oorzaak: de eerste kleurtabel was niet nagelopen (stap 3: 2–3 tonen per deel). Kiskiddo f3–f5 en Harvestilt f4–f6 met nagelopen tabellen; vellen `rondes_<soort>_17dec_b.png`.

### [v0.0.1075] - Iconen: weer volgens alle stappen (17 dec)
- Jordi: "Maar ook bij hummlet en soulibri", "Je volgt de goede aanpak niet meer". In ICOON_WERKWIJZE §0 nr. 30: front als model is geen kortere weg, stap 1–9 blijven (ik had NOTITIES, het nalopen van de kleurtabel, zelf kijken naast echte iconen en de keurder overgeslagen).
- NOTITIES (stap 1) voor Kiskiddo, Harvestilt, Hummlet, Soulibri; nagelopen kleurtabellen Hummlet f2 en Soulibri f3 (pal2) / f4 (pal0); stap-6-vellen `icoon_pijplijn/stap6_<soort>_17dec.png` naast echte iconen; keurder loopt. Kiskiddo (5 rondes) en Harvestilt (6) zitten op of over de grens van 5 rondes: Jordi beslist.
- Keurder (stap 7): kandidaten Hummlet f2 oy0ox0, Soulibri f3 en f4 (alle fasen); Kiskiddo en Harvestilt geen. Gerichte reparaties van de keurder gemaakt (boven de grens van 5 rondes, dus alleen ter keuze voor Jordi): Kiskiddo f6 (voorste vleugel 7), Harvestilt f7 (donkerrood 6; linkeroog blijft WEG). Eén vel met alle versies: `icoon_pijplijn/vel_gesprek2_alle_rondes_17dec.png`.

### [v0.0.1076] - Iconen: Hummlet en Soulibri af; Kiskiddo en Harvestilt vastgelopen (17 dec)
- Jordi: "Hummlet en Soulibri linksonder en de rest is gewoon niet goed" → Hummlet f2 oy0 ox0, Soulibri f4 (pal0) oy0 ox0 in `af/`.
- Kiskiddo ("heeft nergens een goed oog") en Harvestilt ("nog steeds te plat"): vastgelopen met de front als model; staat in hun NOTITIES.
- Kiskiddo en Harvestilt liggen voorlopig (Jordi: "Laat ze voorlopig liggen"); Stand van zaken bijgewerkt.

### [v0.0.1077] - Iconen gesprek 3: Kiskiddo en Harvestilt opnieuw zonder Gemini, Picapau en Picaraio (17 dec)
- Merge van het iconenwerk van happy-planck en affectionate-cray; §0-punten van affectionate-cray hernummerd tot 32–33, changelogversies tot 1071–1076.
- Jordi: "Nee kiskiddo en harvestilt ga je zonder Gemini doen, dat ging fout doordat de methode niet goed werd toegepast" → ICOON_WERKWIJZE §0 nr. 34. Kijkhoekfiche voor Harvestilt teruggedraaid.
- Kiskiddo f7/f8: het zwarte masker telde als lijn en slokte het oog op; masker nu 14 (`geen_lijn`), oog 15 met strak vak (`gf` / `pupil`).
- Harvestilt f8–f13: rood lijf in drie tonen zoals Scizor/Krabby (pal0 10/6/14, pal5 13/10/14), ogen `gf` of `pupil`.
- Picapau f1 (pal0) en f2 (pal3), Picaraio f1/f2 (pal0) met front als model, NOTITIES per soort. Vel: `icoon_pijplijn/vel_gesprek3_alle_rondes_17dec.png`; keurder loopt.
- Keurder: Kiskiddo f7 (alle fasen) en f8 (f00, f10) kandidaat; Picapau f1/f2 alle fasen; Picaraio f1 f00/f01/f11; Harvestilt geen (plat of grijze vlek, linkeroog weg). Reparaties van de keurder: Harvestilt f14/f15 (rood 11/7/6, rechteroogvak breder), Picaraio f3 (vleugel 11/7/6). Alle versies op `vel_gesprek3_alle_rondes_17dec.png`; Jordi kiest.

### [v0.0.1078] - Iconen: Kiskiddo, Harvestilt, Picapau en Picaraio af (17 dec)
- Jordi: "Kiskiddo 2e van linksboven, harvestilt 2e van linksboven, picapau 3e van linksboven, picaraio linksonder, maar zitten kleine gaten in de voelsprieten en staart" → Kiskiddo f7 oy0 ox0, Harvestilt f8 oy0 ox0, Picapau f1 oy0 ox1, Picaraio f3 oy0 ox0 in `icoon/af/`.
- Picaraio: gaten in de 1-px krullijnen en het staartkoord dicht met fixes in lijnkleur 15 op de blokken waar het model één lijnpixel had (f4); ICOON_WERKWIJZE §0 nr. 35. Vel: `icoon_pijplijn/af_gesprek3_17dec.png`.
### [v0.0.1079] - Iconen: Kunturay af (merge van happy-planck) (17 dec)
- Kunturay (m4 f00) af (Jordi: "Rechts" bij m1 f00 / m4 f00). Alle soorten achteraan de lijst uit deze sessie zijn af. WACHTRIJ: 56 van 137 af.

### [v0.0.1080] - Les: na een samenvatting stoppen (17 dec)
- ICOON_WERKWIJZE §0 nr 32: na een samenvatting geen nieuwe soorten beginnen, volgende soorten in een nieuw gesprek (Jordi: "Nee want met een samenvatting gaat het fout"); nieuwe ronde eerst met een pixelvergelijking op verschil controleren.

### [v0.0.1073] - Iconen: Bandolingo, Coathief, Vigiloot, Moonkey af (17 dec)
- Merge van `main` (Curiqui en Sunperor af in een ander gesprek) en van het iconenwerk achterin de lijst (happy-planck); mijn §0-regel "front is het model" staat nu als nr. 29 naast nr. 28.
- Jordi op de rondesvellen: "Bandolingo linksboven" (f1 oy0 ox0), "Coathief ook de rood omlijnde" (f1 oy0 ox0), "Vigiloot 2e van links grijs" (f2 oy0 ox1), "Moonkey meest rechtse" (f1 oy1 ox1) → `icoon/af/`.
- Nocticue: "2e van links, maar moet betere binnenlijnen, zoals andere sprites uit andere gens" → f3–f5 met meer lijnen (lijn_min 1, lijn_L 35, beide); vel `icoon_pijplijn/rondes_nocticue_17dec.png`.

### [v0.0.1074] - Icoon: Nocticue af (17 dec)
- Jordi op het rondesvel: "2e van boven links perfect" → ronde f2 (front als model, pal2), fase oy0 ox0, in `nachtaap/icoon/af/`. De rondes f3–f5 met meer binnenlijnen zijn niet gekozen. Wachtrij: 53 van 137 af.

### [v0.0.1075] - Iconen gesprek 2: rondes Tillegs, Harvestilt, Kiskiddo, Hummlet, Soulibri (17 dec)
- Front als model (§0 nr. 28–29), eerste kleurtabel per soort, 4 rasterfasen per ronde. Tillegs f1–f2 (f2 lijn_min 3), Harvestilt f1–f3 (pal5, pal0, crème buik + lijn_min 3), Kiskiddo f1–f2 (f2 geel 9/8 i.p.v. oranje), Hummlet f1, Soulibri f1 (pal2) en f2 (pal0). Vellen `icoon_pijplijn/rondes_<soort>_17dec.png`; Jordi kiest.

### [v0.0.1076] - Icoon: Tillegs af; Kiskiddo en Harvestilt minder effen (17 dec)
- Tillegs af: f1 fase oy0 ox1 (Jordi: "Tillegs boven 3e van links is de enige die ik goed kan keuren").
- Jordi: "Kiskiddo is gewoon weer een effen vlak, totaal niet zoals de iconen die we al deden. Zelfde voor harvestilt." Oorzaak: de eerste kleurtabel was niet nagelopen (stap 3: 2–3 tonen per deel). Kiskiddo f3–f5 en Harvestilt f4–f6 met nagelopen tabellen; vellen `rondes_<soort>_17dec_b.png`.

### [v0.0.1077] - Iconen: weer volgens alle stappen (17 dec)
- Jordi: "Maar ook bij hummlet en soulibri", "Je volgt de goede aanpak niet meer". In ICOON_WERKWIJZE §0 nr. 34: front als model is geen kortere weg, stap 1–9 blijven (ik had NOTITIES, het nalopen van de kleurtabel, zelf kijken naast echte iconen en de keurder overgeslagen).
- NOTITIES (stap 1) voor Kiskiddo, Harvestilt, Hummlet, Soulibri; nagelopen kleurtabellen Hummlet f2 en Soulibri f3 (pal2) / f4 (pal0); stap-6-vellen `icoon_pijplijn/stap6_<soort>_17dec.png` naast echte iconen; keurder loopt. Kiskiddo (5 rondes) en Harvestilt (6) zitten op of over de grens van 5 rondes: Jordi beslist.
- Keurder (stap 7): kandidaten Hummlet f2 oy0ox0, Soulibri f3 en f4 (alle fasen); Kiskiddo en Harvestilt geen. Gerichte reparaties van de keurder gemaakt (boven de grens van 5 rondes, dus alleen ter keuze voor Jordi): Kiskiddo f6 (voorste vleugel 7), Harvestilt f7 (donkerrood 6; linkeroog blijft WEG). Eén vel met alle versies: `icoon_pijplijn/vel_gesprek2_alle_rondes_17dec.png`.

### [v0.0.1078] - Iconen: Hummlet en Soulibri af; Kiskiddo en Harvestilt vastgelopen (17 dec)
### [v0.0.1071] - Iconen: Hummlet en Soulibri af; Kiskiddo en Harvestilt vastgelopen (17 dec)
- Jordi: "Hummlet en Soulibri linksonder en de rest is gewoon niet goed" → Hummlet f2 oy0 ox0, Soulibri f4 (pal0) oy0 ox0 in `af/`.
- Kiskiddo ("heeft nergens een goed oog") en Harvestilt ("nog steeds te plat"): vastgelopen met de front als model; staat in hun NOTITIES.
- Kiskiddo en Harvestilt liggen voorlopig (Jordi: "Laat ze voorlopig liggen"); Stand van zaken bijgewerkt.

### [v0.0.1081] - Iconen: batch achteraan, deel 2 (17 dec)
- Merge van het iconenwerk uit happy-planck (Mamallpa, Kunturay en anderen af) en affectionate-cray. Changelogsecties van affectionate-cray hernummerd naar v0.0.1073–1078, en hun §0-regels in ICOON_WERKWIJZE naar nr. 33–34. WACHTRIJ: 65 van 137 af.
- Volgende 10 soorten achteraan in de lijst, met de front als model: Ludicolo, Lombre en Lotad (gaucho), Oricorio samba, tango en cumbia, Altaria en Swablu (onweerswolk), Vileplume en Gloom (regional). Per soort NOTITIES, gezichtstabel en kleurtabel, plus 1–3 rondes (m1–m3).
- Keurder: kandidaten Ludicolo m3 f00, Lotad m3 f00, samba m2 f00, tango m1 f00, cumbia m1 f10, Vileplume m2 f00 en Gloom m1 f11. Lombre, Altaria en Swablu hebben geen kandidaat. Alle versies staan op `icoon_pijplijn/vel_jordi_achteraan2_17dec_a.png` en `_b.png` (script `rondes_vel.py`).

### [v0.0.1082] - Iconen: Oricorio tango en cumbia af; les effen vlakken (17 dec)
- Jordi: "tango meest linkse, Cumbria 3e van links" → tango m1 f00 en cumbia m1 f10 in `icoon/af/`. WACHTRIJ: 67 van 137 af.
- Jordi over de rest: "De r3st is weer allemaal de verkeerde methode. Effen vlakken zonder definitie of schaduw." Vastgelegd als ICOON_WERKWIJZE §0 nr. 37 (in deze tak eerst nr. 35): geen deel meer in één toon, en geen binnenlijnen meer weglaten. Heeft een palet geen donkere tint voor de hoofdkleur, dan een ander palet kiezen in plaats van het deel effen te maken.

### [v0.0.1083] - Iconen: Oricorio samba af; effen vlakken nooit goed (17 dec)
- Oricorio samba: m1 f01 in `icoon/af/` (Jordi: "Samba m1 bedoel ik", "Ja"). WACHTRIJ: 68 van 137 af.
- Nieuwe hoofdregel bovenaan ICOON_WERKWIJZE en in CLAUDE.md (Jordi: "maak als een van de belangrijkste regels dat effen vlakken gewoon nooit goed zijn").

### [v0.0.1084] - Iconen: zeven soorten opnieuw, zonder effen vlakken (17 dec)
- Ludicolo, Lombre, Lotad, Altaria, Swablu, Gloom en Vileplume opnieuw (Jordi: "Doe allemaal meteen"). Per deel een ladder van 2–3 tonen, verdeeld naar het aantal pixels per tint (`v2.py`-aanpak in de configs). Ronde v2: donkere tinten als binnenlijn 14. De keurder vond dat niet meer effen, maar wel ruis (19–46 % index 14, officieel mediaan 14 %). Ronde v3: alleen echte lijnen 14.
- Meting tegen 995 officiële iconen: grootste vlak van één kleur mediaan 10 %, p90 22 % van het icoon (vorige afgekeurde ronde: Vileplume m2 49 %, nu 6–11 %).
- Alle versies op `icoon_pijplijn/vel_jordi_achteraan2_17dec_c.png`, `_d.png` en `_e.png`.

### [v0.0.1085] - Iconen: Ludicolo, Altaria, Swablu, Vileplume af (17 dec)
- Jordi: "Ludicrous midden links" (Ludicolo m5 f00), "Altaria boven links" (m5 f00), "Swablu boven rechts" (m3 f11), "Vileplume linksboven" (m3 f00) → `icoon/af/`. WACHTRIJ: 72 van 137 af.
- Lombre en Lotad: "weer geen pupillen. Wel midden aanhouden" → m5 met drie oogvarianten (m7–m9). Gloom: "nog steeds te weinig definitie" → m7/m8 met meer binnenlijnen (lijn_min 1). Alle versies op `icoon_pijplijn/vel_jordi_achteraan2_17dec_f.png`.

### [v0.0.1086] - Iconen: Lotad af, pupil Lombre (17 dec)
- Lotad (gaucho) m8 f01 → `icoon/af/` (Jordi: "Lotad m8 f01"). WACHTRIJ: 73 van 137 af.
- Lombre: "m5 f01 ogen zijn goed, er moet alleen een pupil in" → m10 (rechteroogvak zonder de donkere rand, zodat de pupil uit het model in het wit valt) en m11 (zelfde met gf). Vel `icoon_pijplijn/vel_jordi_lombre_pupil_17dec.png`.

### [v0.0.1087] - Iconen: Lombre en Gloom af (17 dec)
- Lombre (gaucho) m10 f01 (Jordi: "Lombre goed") en Gloom (regional) m6 f01 (Jordi: "Gloom m6 f01") → `icoon/af/`. De tien soorten van deze batch zijn af. WACHTRIJ: 75 van 137 af.

### [v0.0.1088] - Iconen: rondes Capybarrel, Hornlet, Impalar, Globsnail, Clionice (17 dec)
- Front als model (ICOON_WERKWIJZE §0 nr. 28, 32–34), stappen 1–7: NOTITIES, palet, kleurtabel nagelopen, `maak_varianten.py`, stap 6 (`icoon_pijplijn/stap6_gesprek7_17dec.png`), keurder.
- Capybarrel f1–f2 (pal5), Hornlet f1–f4 (pal5; f4 = keurderreparatie crème oogring), Impalar f1–f2 (pal3, hoorns blauw), Globsnail f1–f4 (pal3; f4 = duplicaat van f2), Clionice f1–f2 (pal3).
- Vel met alle rondes en fasen voor Jordi: `icoon_pijplijn/vel_gesprek7_alle_rondes_17dec.png` (per soort ook `rondes_<soort>_17dec.png`). Nog niets af.

### [v0.0.1089] - Iconen: Capybarrel, Hornlet, Impalar, Globsnail, Clionice af (17 dec)
- Jordi op `icoon_pijplijn/vel_gesprek7_alle_rondes_17dec.png`: "Capybarrel 2 2e rij, hornlet 2 3e rij, impalar 3 2e rij, globsnail 3 bovenste, clionice links bovenste" → Capybarrel f2 f00, Hornlet f3 f00, Impalar f2 f01, Globsnail f1 f01, Clionice f1 f00 (telling met de front als eerste, zoals bij Kiskiddo/Picapau) → `icoon/af/`. Controlevel: `icoon_pijplijn/af_gesprek7_17dec.png`.
- Wachtrij: 74 van 137 af.
### [v0.0.1078] - Iconen: Kiskiddo, Harvestilt, Picapau en Picaraio af (17 dec)
- Jordi: "Kiskiddo 2e van linksboven, harvestilt 2e van linksboven, picapau 3e van linksboven, picaraio linksonder, maar zitten kleine gaten in de voelsprieten en staart" → Kiskiddo f7 oy0 ox0, Harvestilt f8 oy0 ox0, Picapau f1 oy0 ox1, Picaraio f3 oy0 ox0 in `icoon/af/`.
- Picaraio: gaten in de 1-px krullijnen en het staartkoord dicht met fixes in lijnkleur 15 op de blokken waar het model één lijnpixel had (f4); ICOON_WERKWIJZE §0 nr. 35. Vel: `icoon_pijplijn/af_gesprek3_17dec.png`.
### [v0.0.1075] - Les: kleurreparaties kosten definitie (17 dec)
- Jordi bevestigt f1 voor Gnometrotter Ice en Grass: "F1, want per f gaat er steeds meer definitie weg". Vastgelegd als ICOON_WERKWIJZE §0 nr. 35.
### [v0.0.1077] - Iconen gesprek 3: Kiskiddo en Harvestilt opnieuw zonder Gemini, Picapau en Picaraio (17 dec)
- Merge van het iconenwerk van happy-planck en affectionate-cray; §0-punten van affectionate-cray hernummerd tot 32–33, changelogversies tot 1071–1076.
- Jordi: "Nee kiskiddo en harvestilt ga je zonder Gemini doen, dat ging fout doordat de methode niet goed werd toegepast" → ICOON_WERKWIJZE §0 nr. 34. Kijkhoekfiche voor Harvestilt teruggedraaid.
- Kiskiddo f7/f8: het zwarte masker telde als lijn en slokte het oog op; masker nu 14 (`geen_lijn`), oog 15 met strak vak (`gf` / `pupil`).
- Harvestilt f8–f13: rood lijf in drie tonen zoals Scizor/Krabby (pal0 10/6/14, pal5 13/10/14), ogen `gf` of `pupil`.
- Picapau f1 (pal0) en f2 (pal3), Picaraio f1/f2 (pal0) met front als model, NOTITIES per soort. Vel: `icoon_pijplijn/vel_gesprek3_alle_rondes_17dec.png`; keurder loopt.
- Keurder: Kiskiddo f7 (alle fasen) en f8 (f00, f10) kandidaat; Picapau f1/f2 alle fasen; Picaraio f1 f00/f01/f11; Harvestilt geen (plat of grijze vlek, linkeroog weg). Reparaties van de keurder: Harvestilt f14/f15 (rood 11/7/6, rechteroogvak breder), Picaraio f3 (vleugel 11/7/6). Alle versies op `vel_gesprek3_alle_rondes_17dec.png`; Jordi kiest.

### [v0.0.1079] - Iconen: batch achteraan, deel 2 (17 dec)
- Merge van het iconenwerk uit happy-planck (Mamallpa, Kunturay en anderen af) en affectionate-cray. Changelogsecties van affectionate-cray hernummerd naar v0.0.1073–1078, en hun §0-regels in ICOON_WERKWIJZE naar nr. 33–34. WACHTRIJ: 65 van 137 af.
- Volgende 10 soorten achteraan in de lijst, met de front als model: Ludicolo, Lombre en Lotad (gaucho), Oricorio samba, tango en cumbia, Altaria en Swablu (onweerswolk), Vileplume en Gloom (regional). Per soort NOTITIES, gezichtstabel en kleurtabel, plus 1–3 rondes (m1–m3).
- Keurder: kandidaten Ludicolo m3 f00, Lotad m3 f00, samba m2 f00, tango m1 f00, cumbia m1 f10, Vileplume m2 f00 en Gloom m1 f11. Lombre, Altaria en Swablu hebben geen kandidaat. Alle versies staan op `icoon_pijplijn/vel_jordi_achteraan2_17dec_a.png` en `_b.png` (script `rondes_vel.py`).

### [v0.0.1080] - Iconen: Oricorio tango en cumbia af; les effen vlakken (17 dec)
- Jordi: "tango meest linkse, Cumbria 3e van links" → tango m1 f00 en cumbia m1 f10 in `icoon/af/`. WACHTRIJ: 67 van 137 af.
- Jordi over de rest: "De r3st is weer allemaal de verkeerde methode. Effen vlakken zonder definitie of schaduw." Vastgelegd als ICOON_WERKWIJZE §0 nr. 35: geen deel meer in één toon, en geen binnenlijnen meer weglaten. Heeft een palet geen donkere tint voor de hoofdkleur, dan een ander palet kiezen in plaats van het deel effen te maken.

### [v0.0.1081] - Iconen: Oricorio samba af; effen vlakken nooit goed (17 dec)
- Oricorio samba: m1 f01 in `icoon/af/` (Jordi: "Samba m1 bedoel ik", "Ja"). WACHTRIJ: 68 van 137 af.
- Nieuwe hoofdregel bovenaan ICOON_WERKWIJZE en in CLAUDE.md (Jordi: "maak als een van de belangrijkste regels dat effen vlakken gewoon nooit goed zijn").
### [v0.0.1073] - Iconen: gnome-lijn, rondes voor Jordi (17 dec)
- Merge van de iconenbranches happy-planck en affectionate-cray (ICOON_WERKWIJZE §0: hun nr. 29–30 zijn nu nr. 33–34).
- Gnomini, Gnomad, Gnometrotter Rock/Ice/Grass via de front als model (§0 nr. 28/33), `geen_gezicht` (ogen onder de muts, geen mond; de neus gaat via de gewone reductie). Paletten: pal0 voor Gnomini, Gnomad, Rock (lavendel muts, roze lijf 11/10, broek 12/9); pal4 voor Ice en Grass.
- Keurder: Ice/Grass f1 magenta lijf (pal4 index 8) → f2 (roze 7/13: oranje vlekken) → f3 (alle roze 7: effen) → Ice f4 in pal0, Grass f4 met donkerste blad op 4 tegen grijze spikkels.
- Alle rondes en fasen op `docs/concept/sprites/icoon_pijplijn/rondes_gnome_17dec.png`; Jordi kiest.

### [v0.0.1082] - Iconen: ster-pseudo-lijn, rondes voor Jordi (17 dec)
- Merge van het iconenwerk uit relaxed-faraday, youthful-johnson en youthful-dijkstra. ICOON_WERKWIJZE §0 hernummerd: nr. 36 (na een samenvatting stoppen), 37 (kleurreparaties na f1), 38 (effen vlakken). WACHTRIJ: 77 van 137 af.
- Stellet, Supernyx en Singulord met de front als model, NOTITIES, gezichtstabel (ogen `licht`, zonder pupil volgens de ontwerpregel van de lijn) en nagelopen kleurtabel. Stellet m1 pal3 / m2 pal2; Supernyx m1 pal0 / m2 pal2, m3/m4 met `geen_lijn` op de donkerpaarse hoofdkleur (telde als lijn: grijze klodders); Singulord m1 pal3, m2 `geen_lijn`, m3 + `lijn_min` 3 (spiraal leesbaar).
- Keurder: kandidaten Stellet m1 f00/f01, Supernyx m4 f00/f10, Singulord m3 f00/f01. Alle rondes en fasen: `icoon_pijplijn/rondes_ster_pseudo_17dec.png`; naast echte draken: `stap6_ster_pseudo_17dec.png`. Jordi kiest.

### [v0.0.1083] - Iconen: Stellet en Singulord af (17 dec)
- Jordi: "Stellet linksboven", "Singulord onderste rij 2e van rechts" → Stellet m1 f00, Singulord m3 f10 in `icoon/af/` (config + BRON.md). WACHTRIJ: 79 van 137 af. Supernyx: keuze nagevraagd (3e rij van het vel of 3e Supernyx-rij).

### [v0.0.1088] - Iconen gesprek 11: rondes en keuring Alphyena, Bibuilder, Sunova, Krickestro, Volugo, Batango (17 dec)
- Merge van main en `magical-sagan` (Stellet, Singulord, gnome-lijn; ICOON_WERKWIJZE §0 nr. 37–38); WACHTRIJ zonder de afgeronde rijen.
- Per soort stap 1–7 van ICOON_WERKWIJZE met de front als model: NOTITIES (oude route 2-notities bewaard als `NOTITIES_route2_oud.md` bij Alphyena en Bibuilder), palet, nagelopen kleurtabel (geen effen delen: Alphyena-manen 14/1 i.p.v. 15, Bibuilder bruin 7/6/14 zoals Bibarel), ogen per soort zoals het officiële icoon van de pre-evolutie (Mightyena geel+rood, Bibarel wit+pupil, Sunflora dichte ooglijn, Kricketune/Emolga donker oog met glans).
- Rondes: Alphyena m1, Bibuilder m1, Sunova m1 (pal3) en m2 (pal4), Krickestro m1–m4 (rood: roze, effen, magenta, zalm), Volugo m1, Batango m1–m2 (vleugel 64,64,82 → 14 na keurder).
- Keurder: kandidaten Alphyena m1 f01/f00/f10, Bibuilder m1 f10/f11, Sunova m1 alle fasen, Krickestro m4 f01/f11, Volugo m1 alle fasen; Batango geen (linkeroog plakt in het model tegen de buitenrand; m2 f01/f11 5,5).
- Vel voor Jordi met alle rondes en fasen: `icoon_pijplijn/vel_gesprek11_17dec.png` (per soort ook `rondes_<soort>_17dec.png`). Jordi: "2e is vetter voor wormhole, event horizon ook goed" → variant B is nu de Wormhole; Event Horizon r2 goedgekeurd.

### [v0.0.1089] - Iconen gesprek 11: keuzes Jordi, Volugo en Sunova gerepareerd (17 dec)
- Af (Jordi: "Alphyena 2, bibuilder 1, krickestro 2e van links onderste rij, batango rechtsonder"): Alphyena m1 f01, Bibuilder m1 f00, Krickestro m4 f01, Batango m2 f11 in `icoon/af/` (config + BRON.md). WACHTRIJ opnieuw gegenereerd (90 van 137 af).
- §0 nr. 39 (Jordi: "volugo zie je geen ogen"; "sunova moeten beide ogen zoals de linker linksonderin").
- Volugo m2 (strak pupilvak) en m3 (modus gf); keurder: m3 f10 en m2 f11, klacht niet zeker opgelost.
- Sunova m3 (= m1 f00) en m4 (= m2 f00) met het linkeroog op de plek van het rechteroog (3 gelogde fixes; het rechteroog is in het model alleen lijnkleur); keurder: m3 (7).
- Vel: `icoon_pijplijn/vel_gesprek11_reparaties_17dec.png`.

### [v0.0.1090] - Iconen gesprek 11: Sunova af, Volugo-oog als masker (17 dec)
- Sunova m4 af (Jordi: "Sunova rechts").
- §0 nr. 40 (Jordi: "volugo nergens ogen. Je moet dat masker met een witte punt erin namaken"): Volugo m4/m5 met het oog als donker masker met witte punt (modus glans). Keurder: m5 f10 het dichtst bij (6), m4 f00 (5,5); 5 rondes bereikt, Jordi beslist. Vel `icoon_pijplijn/rondes_volugo_masker_17dec.png`.

### [v0.0.1091] - Iconen gesprek 11: Volugo-oog naar het model (17 dec)
- Jordi: "Ik zie geen ogen", "Kijk naar het model": het oog = witte ring met zwart pupilmasker en witte punt. Volugo m6/m7 (glans-vak om het pupilmasker vóór het pupil-vak om de ring). Keurder: m7 f11 (7). Vel `icoon_pijplijn/rondes_volugo_pupilmasker_17dec.png`.

### [v0.0.1092] - Iconen gesprek 11 af: Volugo (17 dec)
- Volugo m7 f11 af (Jordi: "Doe maar rechtsonder, minst slecht"). Gesprek 11 compleet: Alphyena, Bibuilder, Sunova, Krickestro, Volugo, Batango. ICOON_WERKWIJZE §0 nr. 40 aangevuld met wat werkte (glans-vak strak om het pupilmasker vóór het pupil-vak om de ring). WACHTRIJ opnieuw; CLAUDE.md stand bijgewerkt.
### [v0.0.1088] - Iconen gesprek 4: rondes Axolaunch, Pyrowyrm, Sipmate, Flytron, Buzzquito (17 dec)
- Merge van main en het iconenwerk van magical-sagan; ICOON_WERKWIJZE §0: "effen vlakken" blijft nr. 37, "kleurreparaties na f1" wordt nr. 38.
- Front als model (§0 nr. 28/32/34), stap 1–7 per soort: NOTITIES, palet, nagelopen kleurtabel, 4 rasterfasen, stap-6-vel naast Wooper/Seviper/Pumpkaboo/Ninjask/Yanmega/Vespiquen (`icoon_pijplijn/stap6_gesprek4_17dec.png`), keurder.
- Axolaunch f1–f3, Pyrowyrm f1–f3 (f3 = reparatie: karmijn op 14 gaf grijze vlakken), Sipmate f1–f2, Flytron f1, Buzzquito f1–f2. Keurderkandidaten: Axolaunch f1 f10, Pyrowyrm f3 f11 (grens), Sipmate f2 f10, Flytron f1 f10, Buzzquito f2 f10/f11.
- Alle versies op `icoon_pijplijn/vel_gesprek4_alle_rondes_17dec.png`; Jordi kiest.

### [v0.0.1089] - Iconen gesprek 4: Buzzquito af, oogreparaties (17 dec)
- Jordi: "Sipmate 2, buzzquito rechtsonder. De rest heeft geen goede ogen". Buzzquito af (f2 oy1 ox1) in `vlieglijn_fase2/icoon/af/`.
- ICOON_WERKWIJZE §0 nr. 39: ogen per soort nalopen tegen een officieel icoon vóór het vel, ook als script en keurder "ja" zeggen.
- Oogreparaties: Axolaunch f4 (gf), Pyrowyrm f4 (gf) en f5 (links licht, rechts gf), Flytron f2 (meest). Keurder: Axolaunch f4 f00, Flytron f2 f00; Pyrowyrm geen nieuwe kandidaat (f5 f11 = f3 f11). Vel `icoon_pijplijn/vel_gesprek4_ogen_17dec.png`.
- Sipmate: wacht op welke fase van ronde 2.
### [v0.0.1088] - Iconen gesprek 10: rondes Glyptot, Glyptitan, Hitmongroove, Krassault, Skinguin, Dundragoon (17 dec)
- Merge van het iconenwerk uit magical-sagan (Stellet en Singulord af; ICOON_WERKWIJZE §0 nr. 37–38).
- Front als model (§0 nr. 28, 32, 34), alle stappen 1–9: NOTITIES met gezichtstabel per soort, nagelopen kleurtabel, zelf gekeken (effen.py/lijnen.py), keurder.
- Paletten: pal5 (Glyptot, Glyptitan, Hitmongroove), pal0 (Krassault, zoals Octillery/Scizor), pal1 (Skinguin, zoals Delibird), pal3 (Dundragoon).
- Rondes: Glyptot m1–m4 (schild effen tot m4: lijfgrijs 85 op 14), Glyptitan m1–m2 (m2: donkerste schildbruin op 14, zoals Torkoal), Hitmongroove m1, Krassault m1–m3 (m3: binnenlijn 72,16,32 op 14), Skinguin m1–m4 (m2/m4 rode schaduw op 14, m3/m4 strakker oogvak), Dundragoon m1.
- Keurder: kandidaten Glyptot m4 f00/f11, Glyptitan m2 f11, Hitmongroove m1 f10, Dundragoon m1 f00/f01. Krassault (te druk) en Skinguin (effen rood of grijze vlekken; pal1 heeft geen tweede donkerrood) geen kandidaat.
- Alle rondes en fasen op `docs/concept/sprites/icoon_pijplijn/vel_gesprek10_alle_rondes_17dec.png`; Jordi kiest.

### [v0.0.1089] - Iconen: Glyptitan, Krassault, Skinguin, Dundragoon af; Glyptot-oog (17 dec)
- Jordi: "Glyptitan 1.2, krassault rechtsonder, skinguin 4.3, dundragoon rechtsonder" → Glyptitan m1 f01, Krassault m3 f11, Skinguin m4 f10, Dundragoon m1 f11 in `icoon/af/`. WACHTRIJ: 90 van 137 af.
- Jordi: "Glyptot mist een goed oog, hitmongroove is uberhaupt niet zo goed" → ICOON_WERKWIJZE §0 nr. 39. Glyptot m5: oog `gf` (pupil + glans zoals Game Freak); keurder: kandidaat m5 f10. Vel `icoon_pijplijn/vel_glyptot_oog_17dec.png`. Hitmongroove wacht op Jordi's punt.
### [v0.0.1084] - Iconen: Lotad af, pupil Lombre (17 dec)
- Lotad (gaucho) m8 f01 → `icoon/af/` (Jordi: "Lotad m8 f01"). WACHTRIJ: 73 van 137 af.
- Lombre: "m5 f01 ogen zijn goed, er moet alleen een pupil in" → m10 (rechteroogvak zonder de donkere rand, zodat de pupil uit het model in het wit valt) en m11 (zelfde met gf). Vel `icoon_pijplijn/vel_jordi_lombre_pupil_17dec.png`.

### [v0.0.1085] - Iconen gesprek 3: Kiskiddo en Harvestilt opnieuw zonder Gemini, Picapau en Picaraio (17 dec)
- Merge van het iconenwerk van happy-planck en affectionate-cray; §0-punten van affectionate-cray hernummerd tot 32–33, changelogversies tot 1071–1076.
- Jordi: "Nee kiskiddo en harvestilt ga je zonder Gemini doen, dat ging fout doordat de methode niet goed werd toegepast" → ICOON_WERKWIJZE §0 nr. 34. Kijkhoekfiche voor Harvestilt teruggedraaid.
- Kiskiddo f7/f8: het zwarte masker telde als lijn en slokte het oog op; masker nu 14 (`geen_lijn`), oog 15 met strak vak (`gf` / `pupil`).
- Harvestilt f8–f13: rood lijf in drie tonen zoals Scizor/Krabby (pal0 10/6/14, pal5 13/10/14), ogen `gf` of `pupil`.
- Picapau f1 (pal0) en f2 (pal3), Picaraio f1/f2 (pal0) met front als model, NOTITIES per soort. Vel: `icoon_pijplijn/vel_gesprek3_alle_rondes_17dec.png`; keurder loopt.
- Keurder: Kiskiddo f7 (alle fasen) en f8 (f00, f10) kandidaat; Picapau f1/f2 alle fasen; Picaraio f1 f00/f01/f11; Harvestilt geen (plat of grijze vlek, linkeroog weg). Reparaties van de keurder: Harvestilt f14/f15 (rood 11/7/6, rechteroogvak breder), Picaraio f3 (vleugel 11/7/6). Alle versies op `vel_gesprek3_alle_rondes_17dec.png`; Jordi kiest.

### [v0.0.1088] - Iconen gesprek 3: rondes Chiselcub, Mosaguar, Pitaling, Pitaleap, Pitarex (17 dec)
- Merge van `youthful-dijkstra` (iconenwerk); ICOON_WERKWIJZE §0: daar nr. 32 en 35 hier als nr. 36 (na een samenvatting stoppen) en nr. 37 (effen vlakken), zodat de nummers 32–35 van main blijven.
- Front als model, alle stappen 1–9 (§0 nr. 28, 32, 33). Welp en steenjaguar delen `steenmozaiek/`: eigen submappen `icoon/welp/` en `icoon/steenjaguar/`; `wachtrij.py` kijkt ook naar `icoon/<frontnaam>/af`. Nieuw hulpscript `icoon_pijplijn/rondes_vel.py` (rondesvel per soort).
- Rondes: Chiselcub f1–f4 (pal0), Mosaguar f1–f5 (pal2), Pitaling f1–f4, Pitaleap f1–f5, Pitarex f1–f4 (pal1); keuzes per ronde in de NOTITIES.
- Keurder: kandidaten Chiselcub f4 f10/f00, Pitaling f4 f00/f10 en f2 f00, Pitarex f4 f00/f10; Mosaguar en Pitaleap vastgelopen na 5 rondes (oog in de muil, resp. rug effen of grijs). Vel: `icoon_pijplijn/vel_gesprek3_alle_rondes_jaguar_pitahaya_17dec.png`; Jordi kiest.

### [v0.0.1089] - Iconen: Chiselcub, Mosaguar, Pitaling, Pitaleap en Pitarex af (17 dec)
- Jordi: "2.2, 2.2, 3.4, 3.4, 1.4" (ronde.kolom) → Chiselcub f2 oy0 ox1, Mosaguar f2 oy0 ox1, Pitaling f3 oy1 ox1, Pitaleap f3 oy1 ox1, Pitarex f1 oy1 ox1, in `icoon/af/` (welp en steenjaguar: `steenmozaiek/icoon/{welp,steenjaguar}/af/`). Vel: `icoon_pijplijn/af_gesprek3_jaguar_pitahaya_17dec.png`.
- Drie keuzes waren door de keurder afgewezen (Mosaguar f2, Pitaleap f3, Pitarex f1): Jordi bepaalt de lat (§0 nr. 20).
### [v0.0.1088] - Iconen gesprek 5: Impyre en Blasphlamous, rondes voor Jordi (17 dec)
- Merge van magical-sagan (Stellet en Singulord af); ICOON_WERKWIJZE §0: "effen vlakken" blijft nr. 37, "kleurreparaties na f1" wordt nr. 38.
- Impyre en Blasphlamous met de front als model (§0 nr. 28, 32, 34), NOTITIES, gezichtstabel per soort (Impyre wit oog met pupil zoals Mankey/Sneasel, Blasphlamous rood oog in zwart zoals Absol/Houndoom), pal5 met nagelopen kleurtabel.
- Impyre m1 (ogen pupil: linkeroog weg), m2 (ogen gf), m3 (links gf). Blasphlamous m1 (lijf effen in lijnkleur, hoorns weg), m2 (lijf geen lijn), m3 (+ hoorns 6/14).
- Keurder: kandidaten Impyre m2 f00/f01/f11 en m3 f01; Blasphlamous m3 f00/f01/f11. Alle rondes en fasen: `icoon_pijplijn/rondes_vuurduivel_17dec.png`; Jordi kiest.

### [v0.0.1089] - Icoon: Blasphlamous af (17 dec)
- Jordi: "Blasphlamous rechtsonder" → m3 f11 in `vuurduivel_fase2/icoon/af/` (config + BRON.md).
### [v0.0.1075] - Les: kleurreparaties kosten definitie (17 dec)
- Jordi bevestigt f1 voor Gnometrotter Ice en Grass: "F1, want per f gaat er steeds meer definitie weg". Vastgelegd als ICOON_WERKWIJZE §0 nr. 35.

### [v0.0.1082] - Iconen: Bootoo en de Lanymph-lijn, rondes voor Jordi (17 dec)
- Merge van het iconenwerk uit youthful-dijkstra en youthful-johnson; ICOON_WERKWIJZE §0 hernummerd tot nr. 38 (na een samenvatting stoppen = 32, effen vlakken = 36, kleurreparaties na f1 = 38).
- Bootoo, Lanymph, Pupoodle, Purrpillar: front als model (§0 nr. 33), stap 1–7 (NOTITIES, palet, kleurtabel, 4 fasen, eigen controle, keurder). Rondes: Bootoo m1 (pal2 paars) en m2 (pal3 blauw); Lanymph m1 (grijs), m2 (bruin, vlekken), m3 (oogvakken strak, glimlicht); Pupoodle m1–m3 (glans/pupil/gf); Purrpillar m1.
- Keurder: kandidaten Bootoo m1 f01/f00, m2 f00/f01; Lanymph m1 f11 (m3 na de reparatie); Pupoodle en Purrpillar geen kandidaat (ogen/neus liggen in het model tegen de omtrek; beste Pupoodle m1 f10, Purrpillar f01).
- Vel met alle rondes: `docs/concept/sprites/icoon_pijplijn/rondes_bootoo_lanymph_17dec.png`; buren: `buren_bootoo_lanymph_17dec.png`. Wacht op Jordi.

### [v0.0.1083] - Iconen: Bootoo en de Lanymph-lijn af (17 dec)
- Jordi: "Bootoo 2e bovenste rij, lanymph eerste onderste rij, pupoodle m3 f10, purrpillar links".
- Af in `icoon/af/` (icon.png 32×64, icon_anim.gif, config, BRON.md): Bootoo m1 f01 (pal2), Lanymph m3 f00 (pal5), Pupoodle m3 f10 (pal2), Purrpillar m1 f00 (pal2). Wachtrij: 81 van 137 af.
### [v0.0.1084] - Icoon: Supernyx af; ster-pseudo-lijn klaar (17 dec)
- Jordi: "M3 f10" → Supernyx m3 f10 in `icoon/af/`. Daarmee hebben Stellet, Supernyx en Singulord alle drie een icoon. WACHTRIJ: 80 van 137 af.

### [v0.0.1090] - Iconen: alle afgeronde iconen samen in main (17 dec)
- Jordi: "En al het andere dat af is". Samengevoegd: lucid-pascal (Buzzquito, gnome-lijn, Stellet, Singulord), gallant-cannon (Glyptitan, Krassault, Skinguin, Dundragoon), confident-shannon (pitahaya-lijn, steenjaguar-lijn), blissful-goodall (Blasphlamous), beautiful-shannon (Bootoo, poedelmot-lijn), magical-sagan (Supernyx).
- Conflicten: changelogsecties van alle branches behouden; `WACHTRIJ.md` opnieuw gegenereerd; ICOON_WERKWIJZE §0: regels van parallelle gesprekken samengevoegd en doorgenummerd (37 effen vlakken, 38 kleurreparaties na f1, 39 ogen nalopen vóór het vel, 40 oog "OK" kan toch geen goed oog zijn; in de branch van gesprek 10 heette 40 nog 39).
- Wachtrij: 107 van 137 af.

### [v0.0.1090] - Icoon: Glyptot af; Hitmongroove-verhoudingen (17 dec)
- Jordi: "Glyptot linksonder moet het witte oog omringd worden deels met zwart, dan is die goed" → m6 = m5 f00 + 2 fixes in 15 rechts en onder de glans (waar het model zwart heeft) → `glyptodon/fase1/icoon/af/`. ICOON_WERKWIJZE §0 nr. 40. Vel `icoon_pijplijn/vel_glyptot_m6_17dec.png`.
- Jordi: "bij hitmongroove klopt het helemaal niet de verhoudingen" → §0 nr. 41. Het icoon is 31 px hoog, de wachtrij vraagt 24 (C5 gemist); gevraagd wat er precies niet klopt.

### [v0.0.1091] - Icoon Hitmongroove opnieuw (17 dec)
- Jordi: "Begin gewoon opnieuw". Front als model, één uniforme factor naar de wachtrijhoogte 24 via `o_naar_icoon.py`: n1 (verdikt, 25 px) en n2 (24 px). Keurder: geen kandidaat (hoofd wordt een platte wig, ogen zonder wit, geen mond). De oogvakreparatie gaf geen verschil. Alle versies (m1 en n1–n2) op `icoon_pijplijn/vel_hitmongroove_opnieuw_17dec.png`.

### [v0.0.1092] - Icoon: Hitmongroove af (17 dec)
- Jordi: "M1 f11, de nieuwe zijn nog slechter" → Hitmongroove m1 f11 in `hitmontop_evo/icoon/af/`. Les in ICOON_WERKWIJZE §0 nr. 41: verkleinen van de front met een factor boven 2 kost het gezicht; de exacte 2×-reductie blijft de route. Gesprek 10 is af (alle zes soorten).
### [v0.0.1088] - Iconen gesprek 8: guaraná- en sneeuwmonster-lijn, rondes voor Jordi (17 dec)
- Merge van de iconentak magical-sagan (gnome-lijn, Stellet, Singulord) in deze tak; conflict in ICOON_WERKWIJZE §0 opgelost (kleurreparaties = nr. 37, effen vlakken = nr. 38; verwijzing in CLAUDE.md bijgewerkt), wachtrij opnieuw gegenereerd (86 van 137 af).
- Guaraneye (m1–m5), Guarangle (m1–m6), Sloshie (m1–m3), Saunowman (m1–m5), Yetitowel (m1–m4): front als model, stappen 1–7, NOTITIES en configs per soort in `<soort>/icoon/`; keuringen in `guarana/icoon/KEURING_17dec.md` en `sneeuwmonster/icoon/KEURING_17dec.md`.
- Oogvakken van de guaraná-lijn strakker gemeten: met de zwarte hoekpixels van de omlijning erin verdween de pupil (zelfde zwart).
- Alle versies op `icoon_pijplijn/vel_jordi_gesprek8_17dec.png` (per soort ook `rondes_<naam>_17dec.png`); Jordi kiest.

### [v0.0.1089] - Iconen: Guaraneye en Guarangle af; gezicht sneeuwmonster-lijn naar verhouding (17 dec)
- Jordi: "Guaraneye 4e rij 3, guarangle 4e rij 2" → Guaraneye m4 f10 en Guarangle m4 f01 in `icoon/af/` (wachtrij: 88 van 137 af).
- Jordi over de sneeuwmonster-lijn: "alles goed behalve ogen en gezicht, die zijn niet goed naar verhouding geschaald" → ICOON_WERKWIJZE §0 nr. 39; `half_icoon.py` kreeg `ogen_raster` (gezichtsvak = halve modelmaat op het 2×2-raster, rest van het oog via oog_vrij). Nieuwe rondes m<n>g voor Sloshie (m1g–m3g), Saunowman (m1g–m5g) en Yetitowel (m1g–m4g); gemeten: ogen op doelmaat in alle fasen.
- Keurder op de g-rondes; reparatie m<n>h (Sloshie m1h/m3h: glans uit het echte oog; Yetitowel m1h/m3h/m4h: oogvak = pupilrij). Alle versies van de lijn op `icoon_pijplijn/vel_jordi_sneeuwmonster_gezicht_17dec.png`.

### [v0.0.1090] - Iconen: sneeuwmonster-lijn af (17 dec)
- Jordi: "Sloshie laatste 2e rij, saunowman 2e in de 8e rij, yetitowel 1e, 2e rij" → Sloshie m1g f11, Saunowman m4g f01, Yetitowel m1g f00 in `icoon/af/` (wachtrij: 91 van 137 af; gesprek 8 klaar).
### [v0.0.1088] - Iconen gesprek 9: hoatzin-, zandloper- en terreurvogel-lijn, rondes voor Jordi (17 dec)
- Merge van `main` en het iconenwerk uit magical-sagan (Stellet, Singulord, gnome-lijn); WACHTRIJ: rijen die daar af zijn uit de gesprekken gehaald, ICOON_WERKWIJZE met §0 nr. 37 (kleurreparaties) en nr. 38 (effen vlakken); CLAUDE.md verwijst naar nr. 38.
- Stinkling, Hoatoxin, Brainglass, Mainglass, Pecklith en Terroraxe met de front als model, stappen 1–7: NOTITIES per soort, gezichtstabel per soort naar het officiële icoon van een soort met zo'n oog (Spearow/Pidgeot: donker; Murkrow: rood oog `meest`; Haunter: `pupil`; Brainglass `glans`), kleurtabel nagelopen (Hoatoxin-oog rood 13 i.p.v. roze, Pecklith-lijfschaduw 14 i.p.v. 15).
- m2 Brainglass/Mainglass: zand 204,156,70 van 8 naar 6 (stap 6: hoofdkleur werd citroengeel). m2 Stinkling (53,56,64 → 14) en Terroraxe (106,99,92 → 1) op aanwijzing van de keurder (lijf/snavel waren effen).
- Keurder: kandidaten Stinkling m2 f00/f01/f11, Hoatoxin m1 f00/f10, Brainglass m2 f00/f10/f11, Mainglass m2 alle fasen, Pecklith m1 f01/f10/f11, Terroraxe m2 alle fasen. Alle rondes: `icoon_pijplijn/vel_gesprek9_alle_rondes_17dec.png`; rapport `icoon_pijplijn/keurder_gesprek9_17dec.md`. Wacht op Jordi.

### [v0.0.1089] - Iconen gesprek 9: ogenronde (17 dec)
- Jordi: "Terroraxe 2.3, mainglass 2.4 zijn de enige met goede ogen" (Terroraxe m2 f10, Mainglass m2 f11). Vastgelegd als ICOON_WERKWIJZE §0 nr. 39: goede ogen = pupil 15 met een lichte pixel ernaast, los van de lijnen; heeft het model een lichte kant aan het oog, dan een `pupil`-vak.
- m3 met `pupil`-vakken: Stinkling (zwart oog + grijze ring; oud vak lag 1 px naast), Hoatoxin (rode iris + pupil + blauwe ring), Pecklith (gele iris + pupil). Keurder: oog goed bij alle drie; kandidaten Stinkling m3 alle fasen, Hoatoxin m3 f00/f01/f10, Pecklith m3 f01/f10/f11.
- Brainglass: m3 (`oog_vrij`) veranderde de ogen niet; m4 (`pupil`) liet de pupil wegvallen. Geen goed oog na 4 rondes; Jordi beslist op het vel.
- Vel met alle versies: `icoon_pijplijn/vel_gesprek9_alle_rondes_17dec_b.png`.

### [v0.0.1090] - Iconen: hoatzin-, zandloper- en terreurvogel-lijn af (17 dec)
- Jordi: "Stinkling linksonder, hoatoxin tweede bovenste rij, brainglass linksbovenin, pecklith linksboven. Dan hebben we ze allemaal he"; na navraag: "Hoatoxin was de tweede van links van de bovenste rij ... terroraxe en mainglass allebei linkse van deze". In `icoon/af/` (resp. `hoatzin/icoon_fase1/af/`): Stinkling m3 f00, Hoatoxin m1 f01, Brainglass m1 f00, Mainglass m2 f11, Pecklith m1 f00, Terroraxe m2 f10.
- `wachtrij.py`: twee soorten in één map (hoatzin fase 1/2, steenjaguar-welp) krijgen hun status uit de eigen map `icoon_<naam>`; daardoor staat Chiselcub ook goed op af. WACHTRIJ: 93 van 137 af, open 44 in 9 gesprekken (nummering opnieuw berekend).
- Les in ICOON_WERKWIJZE §5: hoe Jordi's keuze op een rondesvel te lezen.

### [v0.0.1090] - Iconen gesprek 4 af (17 dec)
- Jordi: "Sipmate 2e van links 2e rij, axolaunch onderste rij f10, pyro 2e rij meest links. Flytron bovenste rij, 2e van rechts" → Sipmate f2 oy0 ox1, Axolaunch f4 oy1 ox0, Pyrowyrm f2 oy0 ox0, Flytron f1 oy1 ox0, in `icoon/af/` met config en BRON.md. Wachtrij bijgewerkt.

### [v0.0.1090] - Icoon: Impyre af (17 dec)
- Jordi: "Tweede icoon bovenste rij" → m1 f01 (ogen pupil) in `vuurduivel_fase1/icoon/af/` (config + BRON.md). Vuurduivel-lijn af. WACHTRIJ opnieuw gegenereerd: 88 van 137 af.
### [v0.0.1088] - Iconen gesprek 12: rondes Ledinaut, Salticonda, Kadabra/Alakazam/Rufflet regional, Harpiary (17 dec)
- Merge van `origin/main` en de iconentak magical-sagan (gnome-lijn, Stellet, Singulord af; ICOON_WERKWIJZE §0 nr. 37 kleurreparaties, nr. 38 effen vlakken). WACHTRIJ: 86 van 137 af.
- Front als model (§0 nr. 28, 32–34), stap 1–7 per soort, NOTITIES per soort. Rondes: Ledinaut f1 pal0 / f2 pal2 / f3 pal0 rood; Salticonda f1 pal3; Kadabra f1–f4 (ogen `donker`, zwart deel grijs, `oog_vrij`); Alakazam f1–f2; Rufflet f1–f2 (vleugel 12/11); Harpiary f1 pal0, f2 pal3, f3/f4 met borstschaduw.
- Keurder + herkeuring: kandidaten Ledinaut f1 f00, Salticonda f1 f11, Kadabra f3 f00/f01 (één oog zichtbaar, zoals officieel; linkeroog ligt in het model tegen de omtrek), Alakazam f2 f11, Rufflet f2 f01, Harpiary f1–f4. Alle versies op `icoon_pijplijn/vel_gesprek12_alle_rondes_17dec.png`; Jordi kiest.

### [v0.0.1093] - Iconentakken samengevoegd naar main (17 dec)
- Gemerged: main, gallant-cannon (gesprek 10), festive-darwin (sneeuwmonster-lijn), confident-bohr (hoatzin-, zandloper-, terreurvogel-lijn), lucid-pascal (gesprek 4), intelligent-babbage (revert dubbel werk), confident-shannon, blissful-goodall (vuurduivel-lijn), beautiful-shannon (Bootoo, Lanymph-lijn), magical-sagan (Supernyx), sleepy-thompson (gesprek 12 rondes).
- ICOON_WERKWIJZE §0: correcties uit parallelle gesprekken samengevoegd zonder dubbelen en hernummerd 37–46 (gesprek 11: nr. 41–42; factorregel gesprek 10, eerder "nr. 41", is nu nr. 44).
- `wachtrij.py`: beide conventies voor twee soorten in één map (`icoon_<naam>/af` en `icoon/<frontnaam>/af`). Steenmozaiek heeft de welp dubbel (`icoon_welp/af` en `icoon/welp/af`, twee sessies).
- WACHTRIJ opnieuw: 131 van 137 af; open alleen gesprek 12 (6 soorten, wacht op Jordi).

### [v0.0.1094] - Dubbel welp-icoon opgeruimd
- Steenjaguar-welp (Chiselcub): oudere `steenmozaiek/icoon_welp/` (r6, 15 dec) verwijderd; `steenmozaiek/icoon/welp/af/` (Jordi's keuze "2.2", gesprek 3) blijft (Jordi: "Rechts uiteraard").

### [v0.0.1095] - Eén naamlijst; overzichten compacter
- Aanleiding (Jordi, 17 dec): "Hoe kan het dat sommige gesprekken nog steeds niet de committed pokemon namen gebruiken?" en "Ik probeer zelf de namen ook te onthouden, dus wil die 100% blijven gebruiken vanaf nu". Oorzaak: CLAUDE.md zei nog 41 keer "naam open", de namen stonden verspreid over gedateerde blokken in POKEMON.md en 17 SPEC's waren verouderd.
- Nieuw: `docs/concept/NAMEN.md`, de enige naamlijst (137 soorten: naam, type, werkomschrijving, spritepad; vier secties zoals het overzichtsvel). `sprites/showcase/maak_vel.py` leest die lijst nu in (het vel komt pixel voor pixel gelijk uit).
- 117 SPEC's beginnen met de naam (of namen van de lijn); alle "naam open"/"werknaam open" bij benoemde soorten vervangen (SPEC's, POKEMON.md, IDEEEN.md). Uitzondering: de ability-naam van Silicobra (regional) is echt nog open.
- CLAUDE.md: nieuwe vaste regel "Namen: 100% de vastgelegde namen"; Stand van zaken van ±37 KB naar een korte versie met namen en rollen (starters, regional birds, pseudo's, legendaries) en verwijzingen. De oude tekst staat als naslag in `docs/concept/sprites/STAND_ARCHIEF.md`. Twee Gemini-lessen daaruit naar `docs/lessen/GEMINI.md`.
- POKEMON.md: de werknamen-blokken (7 nov–8 dec) zijn verplaatst naar `NAAMVOORSTELLEN.md` → "Geschiedenis"; POKEMON.md verwijst naar NAMEN.md.
- TODO.md → Ontwerpen: afgeronde lijnen eruit (met namen in één regel), verouderde "namen open"/"fase 2 open" weg. CONCEPT.md-index: NAMEN, NAAMVOORSTELLEN, DEX-, techniek- en spritebestanden erbij. AGENTS.md: noem de soort in elke opdracht bij de naam uit NAMEN.md.

### [v0.0.1096] - Battle sim: raamwerk als aparte ROM (17 dec)
- Jordi: "Ga het raamwerk voor een battle Sim bouwen. Beetje pokemon showdown achtig, maar volledig vanuit de emerald engine. Dit wordt een aparte rom, maar de data van de pokemon, battle engine etc is altijd volledig gelijk aan de main game."
- `make battlesim -j8` → `pokeemerald-sim.gba` uit dezelfde bron (`-DBATTLE_SIM=1`, eigen objectmap `build/emerald-sim`, `make tidysim`). Alles van de sim in `src/battle_sim.c`; haakjes in `main_menu.c` (na de titel naar het sim-menu), `title_screen.c` (geen Quickstart), `debug.c` (`GetDebugAiTrainer` geeft de sim-tegenstander; de sim gebruikt de debug-gevechtsroute) en `battle_script_commands.c` (geen EXP in de sim).
- Hoofdmenu: Random Singles/Doubles, Team Singles/Doubles, Play again, Team Builder, Level (As built/50/100), AI (Smart/Smart+Predict/Basic), Save. Random teams: 6 eindvormen (zonder restricted/mythical), 2 STAB-aanvallen, competitief item, 84 EV's.
- Team Builder: 6 teams in pc-box 1–6 (geen nieuwe save-data). Soort, level, item, ability, nature, 4 moves (alleen leerbaar), EV's/IV's per stat, shiny; frontsprite, typeblokjes, BST, move-info en berekende stats in het infovak.
- Types als gekleurde typeblokjes zoals in de game-menu's (Jordi).
- Ungrounded-teams als tegenstander (Jordi: Stadium-pool, 113 trainers): `tools/grounded/battle_sim_teams.py`, bron `src/data/battle_sim/ungrounded.party`; ontbrekende soorten vervangen door een vergelijkbare (types + BST), header bij elke build opnieuw uit de huidige data (Cosmic e.d. volgt vanzelf).
- Getest in mGBA: menu, random gevecht, teambouwer, team tegen RED (vervangingen Roserade/Oricorio/Seismitoad), terug naar het menu na het gevecht. Hoofdgame bouwt ook.
- Uitleg en volgende stappen: `docs/battle_sim/BATTLE_SIM.md`.

### [v0.0.1097] - Battle sim: testgevecht van begin tot eind (17 dec)
- Random Singles lv 100 helemaal uitgespeeld in mGBA (Garbodor, Pelipper, Espeon, Garchomp, Conkeldurr, Baxcalibur tegen Cooltrainer Sam): 5 wissels na flauwvallen, uitslag verloren, terug in het sim-menu met "Last battle: lost". Geen crash of assert; FU-mechanics (acid rain, Lager Lagoon, Cold Shoulder) werken.
- Bevindingen (nog niet aangepast): na verlies "You gave ¥3000 to the winner…" (geld heeft in de sim geen nut); random sets geven onbruikbare moves (Belch zonder bes, statusmoves naast Assault Vest).
- Testscript `tools/grounded/battle_sim_test.py`; overzicht `docs/battle_sim/testgevecht_17dec.png`.

### [v0.0.1098] - Battle sim: geen geld, nettere random sets (18 dec)
- Geen geld meer in de sim (Jordi: "Prima"): bij winst geen "You got ¥…", bij verlies geen "You gave ¥…" en geen whiteouttekst (`Cmd_getmoneyreward` en `BS_JumpIfNoWhiteOut` met `BATTLE_SIM`). Na winst zegt de tegenstander "Good battle!" in plaats van een leeg tekstvak.
- Random sets: geen moves die zonder voorwaarde of partner niet werken (Belch, Last Resort, Snore, Sleep Talk, Dream Eater, Natural Gift, Spit Up/Swallow, Synchronoise, Helping Hand, Ally Switch, After You, Fling, Steel Roller, Aurora Veil, Burn Up-achtigen, Shell Trap, Recycle, Stuff Cheeks, Teatime); een set met statusmoves krijgt geen Assault Vest of Choice-item.
- Getest: 2 gevechten verloren en 2 gewonnen (HP van de tegenstander op 1 gezet), telkens zonder geldtekst terug in het menu. Hoofdgame bouwt ook.

### [v0.0.1099] - Klaar = naar main; documentatie gelijkgetrokken
- Jordi (18 dec): "merge naar main en doe alle drie de punten, zorg er ook voor dat ik niet meer handmatig hoef te zeggen telkens dat het naar main gaat als iets klaar is". v0.0.1095 (NAMEN.md) staat op `main`.
- CLAUDE.md → Bouwen en testen: nieuwe regel "Klaar = naar `main`": afgerond werk zelf mergen naar `main` en pushen, zonder te vragen en zonder PR (eerst `main` binnenhalen, nooit force-pushen). Afronden en Sessies aangepast; AGENTS.md: `main` is de bron (oude `master`-lessen uit Ungrounded samengevoegd).
- CLAUDE.md gelijkgetrokken: `master` → `main` (bestaat alleen nog); versies "nu 0.0.x (skelet), daarna 0.8.x …"; ROM-ruimte nu ±17,9 MB vrij (laatste meting in STAND_TECHNIEK) in plaats van de Ungrounded-cijfers (kostenregels blijven).
- Naslag apart: `KRITIEK_RONDE1`, `KEURING_RONDE5`, `BLINDTEST_RONDE7`, `PROMPT_NACHTAAP_FASE3` → `docs/concept/sprites/naslag/`; `RETRO_*` → `docs/lessen/naslag/`; verwijzingen bijgewerkt. `SPRITE_PLAN.md` heeft een naslagkop (geldend: SPRITE_KERN + SPRITE_WERKWIJZE).
- Korte SPEC (wegwijzer met naam bovenaan) voor de mappen zonder SPEC: Palpaca, Nocticue, Cuyby, Cuychu, glitch-lijn (Missingraph., Errorlog, Malhydra), Grimer (regional), Muk (regional).

### [v0.0.1100] - Frame 2 per script: batch E (18 dec)
- Jordi: "Ga werken aan de frame 2 voor alle pokemon waarvan je denkt geen Gemini nodig te hebben". Controle: alle 64 bestaande script-frame 2's (batch A–D, Gumfish, Hexpress) hebben nog exact de huidige front als frame 1. Ontbraken: de 8 soorten die na 27 nov af kwamen; alle 8 per script gedaan.
- `graphics_proef/frame2/batch_e/` (script `batch_e.py`, `animids.txt`, vel `batch_e_vel.png`, per soort anim_front 64×128 + gif; `raster.py` = front op 10× met coördinaten):
  - Tillegs: voorvleugel slaat omhoog (achtervleugel niet: draaien kostte zijn binnenlijn), `ANIM_V_SLIDE`.
  - Harvestilt: lijf zakt 2 px door de knieën, `ANIM_V_SQUISH_AND_BOUNCE`.
  - Stellet: vliesvleugel slaat omhoog, `ANIM_V_SLIDE`. Supernyx: vleugels omhoog + vonken naar buiten, `ANIM_V_SLIDE`. Singulord: scherven 1 px naar buiten, `ANIM_V_SHAKE`.
  - Pumakay: alleen de staarten zwiepen (twijfel: viervoeter; een echte pose wordt Gemini), `ANIM_V_SLIDE`.
  - Yakuray: beide koppen 1 px omhoog, geestenstaart wappert, `ANIM_V_SLIDE`.
  - Mamallpa: alles boven de rokbanden 2 px omhoog (rek op rij 48; rij 45 gaf strepen onder de hand), `ANIM_V_SHAKE`.
- Daarmee heeft elke soort die per script kan een frame 2; de rest (G) wacht op de Gemini-pakketten.

### [v0.0.1101] - Frame 2 per script goedgekeurd (18 dec)
- Jordi keurde per animatiesoort één gif ("Als ik 1 soort goed keur is de hele batch goed"; "alle 7 goedgekeurd. Top."): alle script-frame 2's in `graphics_proef/frame2/batch_a`–`batch_e` zijn af (72 soorten), ook de soorten die eerder als zwak golden.
- Nog zonder frame 2: 60 soorten (categorie G, via Gemini) + Sunperor (alleen een kandidaat uit de proefserie; gaat via de opknapronde).

### [v0.0.1102] - Frame 2: bewegingswensen voor Gemini (18 dec)
- Jordi: "Picapau kan je laten springen, gnomini en gnomad op en neer laten waggelen. Terroraxe lijn ook een soort sprong. De rest eens dat die vetter kunnen" en "Met Gemini, dus die komen nog". Vastgelegd in `graphics_proef/PLAN.md` voor de frame 2-prompts.

### [v0.0.1103] - Frame 2: Sunperor goedgekeurd, sprongen en waggelen per script (18 dec)
- Jordi: "Ja, Sunperor goedgekeurd" → proefserie-kandidaat naar `graphics_proef/frame2/af/sunperor_anim_front.png` (frame 1 = huidige front); animatie voorlopig `ANIM_V_SLIDE`.
- Jordi: "Die andere kan je alvast maken toch? Picapau enzo" → per script in `frame2/batch_e/`: Picapau (afzet: lijf 2 px gestrekt, staart mee) en Pecklith (lijf 2 px gestrekt) met `ANIM_V_JUMPS_SMALL`; Terroraxe (poten 2 px opgetrokken) met `ANIM_V_JUMPS_BIG`; Gnomini en Gnomad (rechtervoet 2 px van de grond) met `ANIM_BOUNCE_ROTATE_TO_SIDES_SMALL` (hupsend kantelen).
- `frame2/f2lib.py`: engine-simulatie van `ANIM_V_JUMPS_SMALL/BIG` en `ANIM_BOUNCE_ROTATE_TO_SIDES(_SMALL)` erbij (nagerekend uit `src/pokemon_animation.c`).

### [v0.0.1104] - Frame 2: batch E goedgekeurd, Gemini-prompts voor de rest (18 dec)
- Jordi: "Goedgekeurd" (Picapau, Pecklith, Terroraxe, Gnomini, Gnomad). Alle frame 2's per script zijn af.
- `graphics_proef/pakketten/FRAME2_GEMINI.md`: de frame 2-prompts van de 55 open soorten op één plek (uit de pakketten, met bijlagepad; bijlagen gecontroleerd tegen de huidige fronts; Abra regional zonder open mond, want het ontwerp heeft geen mond). Prompts in de chat gegeven.

### [v0.0.1105] - Frame 2: werkpagina voor de telefoon (18 dec)
- Jordi werkt vanaf zijn telefoon en heeft de bijlagen nodig: pagina https://claude.ai/artifact/HMPWWuqrgTrXTC3ckawBZu met per soort de 8×-bijlage, de prompt (kopieerknop) en een vinkje "af" (de 55 soorten uit `pakketten/FRAME2_GEMINI.md`).

### [v0.0.1106] - Frame 2: Soulibri was al af (18 dec)
- Jordi: "Soulibri was al af toch?" Ja: `kolibrie/af/anim_front.png` (19 nov, "uitstekend, frame 1 en 2 zijn klaar"). Van de Gemini-lijst en de telefoonpagina gehaald; nog 54 soorten open. Gecontroleerd: geen andere open soort heeft al een frame 2 bij de huidige front (alleen oude rondes en referenties).

### [v0.0.1107] - Spritebestanden heten naar de Pokémon (18 dec)
- Jordi: "De namen van de images zijn ook nog niet allemaal de pokemon namen". De eindsprites in `af/` van 95 soorten zijn hernoemd naar de naam uit `NAMEN.md` (198 bestanden met hun `_8x`/keuring-bijbestanden, bv. `hoatzin/af/hoatzin_fase2.png` → `hoatoxin.png`, `pachamama/af/pachamama.png` → `mamallpa.png`, `oricorio_dansen/samba/af/samba.png` → `oricorio_samba.png`). Cuyby en Cuychu hadden hun eindsprite alleen in een rondemap: kopie als `cuyby/af/cuyby.png` en `cuyby_evo/af/cuychu.png`. Icoonsubmappen mee: `hoatzin/icoon_fase1` → `icoon_stinkling`, `steenmozaiek/icoon/welp` → `icoon/chiselcub`, `icoon/steenjaguar` → `icoon/mosaguar`.
- Alle verwijzingen bijgewerkt (NAMEN.md, SPEC's, icoonconfigs en -rapporten, frame 2-lijsten, scripts); CHANGELOG en `docs/ungrounded/` niet. Controle: geen verwijzing meer naar een oude naam; overzichtsvel gelijk aan vóór het hernoemen (opnieuw opgeslagen, de oude versie liep een paar pixels achter); WACHTRIJ per soort gelijk (131 van 137).
- Fout uit v0.0.1095 hersteld: `icoon_pijplijn/wachtrij.py` las de soorten nog uit `maak_vel.py` en crashte; leest nu NAMEN.md.
- Regel in NAMEN.md + CLAUDE.md: eindsprite heet `<naam>.png` (kleine letters, `_`; regionale vormen `<soort>_regional.png`); mapnamen blijven werknamen.

### [v0.0.1108] - Cries Gnome-lijn, ronde 1 (18 dec)
- Jordi: "Late we cries maken voor de Gnomini lijn." Vijf cries in `docs/concept/cries/gnome/` (Gnomini, Gnomad, Gnometrotter Rock/Grass/Ice), Jordi's woorden en de opbouw in `docs/concept/cries/README.md`.
- Nieuw: `tools/grounded/fu_cries.py` (cries synthetiseren: harmonischen onder klinkerformanten, gevormde ruis, galm; 8-bit 13379 Hz). Nog niet in de ROM.

### [v0.0.1109] - Cries Gnome-lijn, ronde 2 (18 dec)
- Jordi over r1: "Ik vind ze een beetje teveel ruis klinkend, plus de stemmen zijn echt mensen stemmen en niet genoeg pokemon cries". r1 naar `cries/gnome/r1/`; r2 in `cries/gnome/r2/`: FM-creature-stem in plaats van klinkerformanten, geen ademruis of ruisgalm, getoonde lagen (steenkloppen, krakjes/tinkels; bladgeritsel korter en zachter).
### [v0.0.1110] - Frame 2: Gemini batch 01 (starterlijnen) goedgekeurd (18 dec)
- Jordi stuurde de eerste Gemini-frame 2's (batch 01, de starterlijnen). Omgezet met `frame2/gemini/batch_01/rooster64.py` (vast raster van 64 cellen op de 2000 px-uitvoer) en `omzet.py` (kleuren naar het palet van de front, witte achtergrond naar index 0); frame 1 blijft de huidige front.
- Goedgekeurd (Jordi: "Ja, de andere zeven zijn goedgekeurd"): Palpaca, Llamauler, Cholucha, Bandolingo, Coathief, Nocticue, Moonkey; naar `frame2/af/` (animatie voorlopig `ANIM_V_SLIDE`).
- Vigiloot: eerste versie te statisch (Jordi: "Ik vind eigenlijk alleen vigiloot te statisch, misschien moet meer bewegen dan alleen zijn arm"); vergelijkingsvel met echte Gen 3-frame 2's in `batch_01/gen3_voorbeelden.png`. Tweede versie afgekeurd (Jordi: "Nu zijn de klauwen geen koevoeten meer en blijft de staande pose toch hetzelfde. Dit vind ik niks"); nieuwe prompt volgt.

### [v0.0.1111] - Frame 2: nieuwe prompts Vigiloot, Kiskiddo, Princadee (18 dec)
- Jordi: "Ja die was teveel hetzelfde" (de stand van Vigiloot) en "Kiskiddo en Princadee hebben ook een nieuwe prompt nodig. Daar verandert alleen de snavel". De drie prompts in `pakketten/FRAME2_GEMINI.md` vragen nu om beweging door het hele lijf (geen "stay exactly where they are" meer); bij Vigiloot staan de koevoetklauwen er met naam in.

### [v0.0.1112] - Frame 2: Hummlet, Picaraio, Lanymph, Chiselcub, Mosaguar goedgekeurd (18 dec)
- Gemini-frame 2's omgezet in `frame2/gemini/batch_02/` (zelfde `rooster64.py` + `omzet.py`); alle vijf op het raster van de front.
- Goedgekeurd (Jordi: "de andere vier goedgekeurd"; Picaraio na de animatiekeuze); naar `frame2/af/`.
- Picaraio (Jordi: "Picaraio mag ook bewegen in de animatie", "Picaraio mag meer golven zoals vliegende pokemon doen"): `ANIM_V_SLIDE_WOBBLE` (de animatie van Pelipper: op en neer deinen en kantelen). Gekozen uit twee (Jordi: "die eerste het beste"); de andere was `ANIM_FIGURE_8` (Fearow, liggende acht met spiegelen). Beide nu nagebootst in `f2lib.py`.

### [v0.0.1113] - Frame 2: Kiskiddo, Princadee, Vigiloot goedgekeurd (18 dec)
- Gemini-resultaten van de nieuwe prompts (beweging door het hele lijf) omgezet in `frame2/gemini/batch_03/`.
- Princadee: oog en het stuk boven het oog uit frame 1 teruggezet, 1 rij lager zoals de kop (Jordi: "Princadee heeft een ander oog"; "kan je de onderkant van de kuif ook fixen?" / "Dus boven het oog dat stuk"); `oog_princadee.py`.
- Goedgekeurd (Jordi: "Alle drie goedgekeurd"); naar `frame2/af/`. Stand: 15 van de 54 Gemini-soorten af, 39 open.

### [v0.0.1114] - Frame 2: nieuwe prompts Impyre en Blasphlamous (18 dec)
- Jordi: "De eerste mag wat meer voorover gebogen, zodat het lijkt alsof die een sprongetje maakt. Blasphlamous speelt met de vlam in zijn hand en zweeft op en neer". Beide prompts in `pakketten/FRAME2_GEMINI.md` herschreven.

### [v0.0.1115] - Frame 2: Pitaling-lijn en Gnometrotter (3 vormen) goedgekeurd (18 dec)
- Gemini-frame 2's van Pitaling, Pitaleap, Pitarex en Gnometrotter (Ice, Grass, Rock) omgezet in `frame2/gemini/batch_04/`; alle zes op het raster van de front, geen losse pixels.
- Goedgekeurd (Jordi: "Deze zijn goed imo"); naar `frame2/af/`. Stand: 21 van de 54 Gemini-soorten af, 33 open.

### [v0.0.1116] - Frame 2: Impyre en Blasphlamous goedgekeurd (18 dec)
- Gemini-resultaten van de nieuwe prompts omgezet in `frame2/gemini/batch_05/`. Impyre buigt voorover, met in het spel twee kleine sprongen (`ANIM_V_JUMPS_SMALL`); Blasphlamous speelt met de vlam en zweeft langzaam op en neer (`ANIM_V_SLIDE_SLOW`, nu ook nagebootst in `f2lib.py`).
- Goedgekeurd (Jordi: "Ja"); naar `frame2/af/`. Stand: 23 van de 54 af, 31 open.

### [v0.0.1117] - Frame 2: Capybarrel, Hornlet, Impalar, Kudoro, Yetitowel, Stinkling, Hoatoxin, Skinguin goedgekeurd (18 dec)
- Gemini-frame 2's omgezet in `frame2/gemini/batch_06/` (Skinguin herkend door vergelijking met alle fronts). Capybarrel, Hornlet, Impalar en Kudoro zijn subtiel (alleen de mond).
- Goedgekeurd (Jordi: "Alle acht goedgekeurd"); naar `frame2/af/`. Stand: 31 van de 54 af, 23 open.

### [v0.0.1118] - Frame 2: nieuwe prompt Alphyena (18 dec)
- Jordi: "Alphyena wil ik een prompt waar die op beide voorpoten staat en een typische hyena giechel doet qua gelaat". Prompt in `pakketten/FRAME2_GEMINI.md` herschreven.
- PLAN.md: Capybarrel, Hornlet, Impalar en Kudoro (subtiel) later eventueel meer beweging (Jordi: "Kunnen altijd nog in de toekomst aangepast worden").

### [v0.0.1119] - Frame 2: nieuwe prompt Bibuilder (18 dec)
- Jordi: "Bibuilder mag een prompt waar die het potlood de lucht in gooit, indien mogelijk". Prompt in `pakketten/FRAME2_GEMINI.md` herschreven (de oude sprak van een "wooden beam").

### [v0.0.1120] - Frame 2: nieuwe prompt Krickestro (18 dec)
- Jordi: "Krickestro mag ook een nieuwe prompt, die moet een dirigenten beweging maken, dus dat stokje zijwaarts bewegen en met het lichaam ook mee zoals een echte dirigent". Prompt in `pakketten/FRAME2_GEMINI.md` herschreven.

### [v0.0.1121] - Frame 2: Gemini batch 07, Poliwag per script, 14 nieuwe prompts (18 dec)
- Jordi: "Ok ik heb de rest nu volledig gedaan. Ik stuur de afbeeldingen mee die goed zijn". Omgezet en in `frame2/af/` (`ANIM_V_SLIDE`): Ludicolo (gaucho), Bibuilder, Alphyena, Silicobra (regional), Krickestro, Salticonda, Poliwhirl (regional), Poliwrath (regional). Omzetting in `frame2/gemini/batch_07/`.
- Harpiary zat bij de bijlagen, maar Jordi vraagt er een nieuwe prompt voor ("spreidt beide vleugels. De linker was niet goed duidelijk in de Gemini optie"); niet in `af/`.
- Poliwag (regional) per script (Jordi: "Poliwag kan je zelf doen, op en neer laten bewegen"): lijf zakt 2 px, `ANIM_V_SQUISH_AND_BOUNCE` (`frame2/batch_e/batch_e.py`).
- Nieuwe prompts in `pakketten/FRAME2_GEMINI.md` naar Jordi's suggesties: Abra (possum), Kadabra en Alakazam (mond dicht, kaart), Rufflet (huppeltje), Harpiary (beide vleugels), Oricorio cumbia/tango/samba (dansmove), Lombre (knokkels kraken), Mr. Mime (jab met lijf mee), Mr. Prime (bartitsu), Jynx (vleugels laag), Hitmonchan (Shoryuken), Kunturay (flappen).
- Kunturay: de legendary birds in de repo gebruiken geen waggel-animatie (Articuno/Ho-Oh `ANIM_GROW_VIBRATE`, Zapdos `ANIM_FLASH_YELLOW`, Moltres `ANIM_V_SQUISH_AND_BOUNCE_SLOW`, Lugia `ANIM_GROW_IN_STAGES`); keuze zodra frame 2 er is.
- Stand: 40 van 54 Gemini-soorten af, 14 open.

### [v0.0.1122] - Frame 2: Gemini batch 08 (18 dec)
- Jordi: "Deze zijn goed". In `frame2/af/`: Abra (regional), Kadabra (regional), Rufflet (regional), Harpiary, Oricorio (tango), Oricorio (samba), Lombre (gaucho), Mr. Mime (regional). Omzetting in `frame2/gemini/batch_08/`.
- Abra: "Abras staart moet het uiteinde alleen een punt zijn": de krul loopt nu uit in één pixel (oude versie `abra_regional_stompe_staart.png`).
- Kadabra: "Kadabras snor is weg": snuit met snor (rijen 23–29) uit frame 1 teruggezet, 2 px naar rechts zoals de kop (oude versie `kadabra_regional_zonder_snor.png`).
- Lombre (gaucho): "2 keer zijn vuisten tegen elkaar slaat voordat die dus naar frame 1 terug gaat": eigen frametabel `FRAME(0,6) FRAME(1,10) FRAME(0,6) FRAME(1,10) FRAME(0,1)` (staat in `af/animids.txt`); `f2lib.render_gif` kreeg de optie `reeks` om zo'n frametabel als gif te tonen.
- Kunturay: Jordi vroeg "rood en daarna goud laten gloeien"; proef-gifs (alleen gloeien, en gloeien + waggelen) gestuurd. Kan alleen met een eigen animatie (`GlowColor` twee keer na elkaar); inbouwen zodra Kunturay in de ROM zit.
- Stand: 48 van 54 af; open: Alakazam (regional), Oricorio (cumbia), Mr. Prime, Jynx (regional), Hitmonchan (regional), Kunturay.

### [v0.0.1123] - Frame 2: Gemini batch 09, Hitmonchan-shoryuken, nieuwe prompts Alakazam en Oricorio (cumbia) (18 dec)
- In `frame2/af/`: Mr. Prime, Jynx (regional), Hitmonchan (regional), Kunturay. Omzetting in `frame2/gemini/batch_09/`.
- Hitmonchan (regional), Jordi: "mag je een soort van shoryuken animatie van maken, dat die ook echt draait en hoger gaat (deels uit beeld) met sneeuwvlokken (indien dat kan)". Proef: frame 2 draait één keer om de lengteas (spiegelt halverwege, kan met affine zoals Figure8), stijgt 52 px tot deels boven de schermrand en valt terug; versie met en zonder sneeuwvlokken (`hitmonchan_regional_shoryuken*.gif`, script `batch_09/hitmonchan_shoryuken.py`). Vlokken = eigen sprites in eigen code; inbouwen zodra de soort in de ROM zit.
- Nieuwe prompts in `pakketten/FRAME2_GEMINI.md`: Alakazam (regional) ("die blijft teveel in dezelfde pose, die mag veel meer met zijn lichaam richting camera") en Oricorio (cumbia) ("mag ook een meer gedraaide pose, zodat het een echte danspas is").
- Stand: 52 van 54 af; open: Alakazam (regional), Oricorio (cumbia); animatiekeuzes Kunturay en Hitmonchan.

### [v0.0.1124] - Frame 2: zonneflits-proef Kunturay (18 dec)
- Jordi: "Bij Kunturay vind ik de kleuren goed, is het mogelijk om er nog een soort gouden cirkel met rood erin vanuit het midden te laten vergroten als een soort van zonne flash". Proef: tijdens de gouden gloed groeit een rode schijf met gouden rand vanuit het midden en vervaagt; versie achter en voor de vogel (`frame2/af/kunturay_zon_achter.gif`, `kunturay_zon_voor.gif`, script `batch_09/kunturay_zon.py`). In de game: eigen sprite of BG-effect, eigen code; inbouwen zodra Kunturay in de ROM zit.

### [v0.0.1125] - Frame 2: animatie Kunturay gekozen (18 dec)
- Jordi: "Achter met waggel". Kunturay: rood en daarna goud gloeien, zonneflits (rode cirkel met gouden rand) groeit achter de vogel, met waggel (`ANIM_H_SLIDE_WOBBLE`). Gif `frame2/af/kunturay_zon_achter_waggel.gif`, vastgelegd in `frame2/af/animids.txt`; inbouwen (eigen code) zodra Kunturay in de ROM zit.

### [v0.0.1126] - Frame 2: animatie Hitmonchan gekozen, rugsprites simpel (18 dec)
- Jordi: "Hitmonchan met sneeuwvlokken". Hitmonchan (regional): shoryuken met sneeuwvlokken (`frame2/af/hitmonchan_regional_shoryuken_vlokken.gif`), vastgelegd in `frame2/af/animids.txt`; inbouwen (eigen code) zodra de soort in de ROM zit.
- Jordi: "Voor de backsprites laten we het simpel houden": rugsprites alleen met de standaard `backAnimId`-bewegingen (drie varianten per nature), geen eigen effecten. Kyogre heeft in de repo al `BACK_ANIM_SHAKE_GLOW_BLUE`.

### [v0.0.1127] - Rug-animatie Kunturay (18 dec)
- Jordi: "Legendaries uitzondering. Dus Kunturay krijgt wederom de rood goud gloed met het zon effect". Rugsprites blijven simpel, behalve legendaries; Kunturay krijgt op de rug dezelfde rood-goud gloed met zonneflits als op de front (vastgelegd in `graphics_proef/PLAN.md` en `frame2/af/animids.txt`). Inbouwen zodra Kunturay en zijn rugsprite in de ROM zitten.

### [v0.0.1128] - Frame 2: proef-animaties Pumakay en Yakuray (18 dec)
- Jordi: "Voor de front sprite zou ik Pumakay een groene en daarna paarse gloed willen geven en wat rondvliegende blaadjes. Yakuray krijgt een blauwe gloed en daarna een grijze met een grijs mistig effect daarna". Proef-gifs in `frame2/legendaries/` (`pumakay_legend.gif`, `yakuray_legend.gif`, script `legend_anim.py`): gloed zoals de engine (`GlowColor`), 7 blaadjes die om Pumakay cirkelen (achterlangs achter de sprite), mist als geditherde grijze wolkjes rond het onderlijf die opkomen en wegtrekken. Effecten = eigen code; inbouwen zodra de soorten in de ROM zitten.

### [v0.0.1129] - Frame 2: Yakuray-mist dikker, Mamallpa open (18 dec)
- Jordi: "De mist bedekt heel het lichaam en dikker. Mogelijk dat ik frame 2 nog anders wil later." Mist in `frame2/legendaries/legend_anim.py`: 22 wolken over het hele lijf, op het hoogtepunt dicht (alleen bij opkomen/wegtrekken geditherd).
- Mamallpa: "moeten we ook iets mee maar geen inspiratie"; voorstellen in de chat, keuze open (`frame2/af/animids.txt`).

### [v0.0.1130] - Frame 2: Yakuray schudt (18 dec)
- Jordi: "Yakuray mag ook schudden". In de proef schudt Yakuray zijwaarts (3 px, het tempo van `ANIM_H_SHAKE`) zolang de blauwe en grijze gloed duren; daarna komt de mist (`frame2/legendaries/legend_anim.py`).

### [v0.0.1131] - Frame 2: Gemini batch 10 (alle 54 af), proef Mamallpa (18 dec)
- Jordi: "hier de laatste twee": Alakazam (regional) en Oricorio (cumbia) omgezet (`frame2/gemini/batch_10/`) en in `frame2/af/`. Frame 2 is nu af voor alle 54 Gemini-soorten (en alle script-soorten).
- Mamallpa, Jordi: "1 en 2 samen voor Mamallpa": proef-gif `frame2/legendaries/mamallpa_legend.gif` (script `legend_anim.py`): gloed in goud, groen en blauw (de kleuren van Kunturay, Pumakay en Yakuray); bij de laatste trilt de grond en schieten sprieten met bloempjes op rond de voeten. Eigen code; inbouwen zodra Mamallpa in de ROM zit.

### [v0.0.1132] - Vergelijking regi-animaties (18 dec)
- Jordi: "Toon ook zo de gifs van alle regis naast elkaar, incl de onze, ter vergelijking". `frame2/legendaries/regis_vergelijk.gif` (script `regis_vergelijk.py`): Regirock, Regice, Registeel, Regigigas, Regieleki, Regidrago met hun engine-animatie en frametabel uit species_info (niet-GBA sprites, zoals onze ROM), naast Regiaqua en Regicosmo (frame 2 uit batch B). Regigigas, Regieleki en Regidrago staan uit in `species_enabled.h`; Regieleki en Regidrago hebben in de expansion maar één frame.
- `f2lib.py`: animaties `ANIM_CIRCULAR_STRETCH_TWICE`, `ANIM_GROW_VIBRATE`, `ANIM_H_SLIDE_SLOW` toegevoegd.

### [v0.0.1133] - Regiaqua en Regicosmo: creatievere beweging (proef) (18 dec)
- Jordi: "Akkoord, doen we voor nu nog geen gloed" (regi's) en "Onze regis kan je misschien wel nog iets creatiever de armen bij Aqua en de planeten bij Cosmo laten bewegen". Ook genoteerd: later misschien andere poses voor bestaande Pokémon via Gemini ("nu niet aan de orde").
- Proeven in `frame2/legendaries/` (script `frame2/batch_b/regis_creatief.py`, frametabel 2x wisselen zoals Regirock/Registeel): Regiaqua met drie armvarianten (`regiaqua_omhoog`, `regiaqua_wervel` (linker arm omhoog, rechter omlaag, mee met de wervel), `regiaqua_binnen`); Regicosmo A: manen 30 graden verder in frame 2 (`regicosmo_30`), B: doorlopende baan rond de planeet (`regicosmo_baan.gif`, eigen code met de manen als losse sprites). Keuze bij Jordi.

### [v0.0.1134] - Keuze Regiaqua en Regicosmo (18 dec)
- Jordi: "1 voor aqua en 2 voor cosmo". Regiaqua: frame 2 = armen omhoog (beide armen 8 px hoger, 25 graden naar buiten), frametabel 2x wisselen; `batch_b/batch_b_f2.py` (functie `regiaqua`) maakt nu deze versie, `batch_b/regiaqua_anim_front.png` + gif bijgewerkt. Regicosmo: de manen draaien doorlopend om de planeet (eigen code, losse sprites; `legendaries/regicosmo_baan.gif`). Beide vastgelegd in `batch_b/animids.txt`.

### [v0.0.1135] - Frame 2 helemaal af (18 dec)
- Jordi: "Pumakay, Yakuray en Mamallpa zijn goed zo". Hun eigen animaties zijn goedgekeurd (`frame2/af/animids.txt`). Daarmee heeft elke soort een frame 2 en is elke animatie gekozen. Eigen code (gloed, zonneflits, blaadjes, mist, bloemen, baan van de manen, shoryuken met sneeuwvlokken) komt erin zodra de soorten in de ROM zitten.

### [v0.0.1136] - Iconen gesprek 12: vijf keuzes van Jordi af (17 dec)
- Jordi op `icoon_pijplijn/vel_gesprek12_alle_rondes_17dec.png`: "Ledinaut linksmidden, salticonda 2e, kadabra 3e 2e rij, alakazam laatste middelste rij, rufflet 2e 2e rij, harpiary 2e laatste rij. Fix nog wel ff de schaduwen etc" → Ledinaut f2 f00, Salticonda f1 f01, Kadabra regional f2 f10, Rufflet regional f2 f01, Harpiary f4 f01 in `icoon/af/` (config + BRON.md; kolom met de front telt niet mee).
- Alakazam regional nog open: het vel heeft maar twee Alakazam-rijen (f1, f2), "middelste rij" is navragen. Schaduwreparatie: §0 nr. 47, eerst navragen wat Jordi bedoelt.
- WACHTRIJ: 136 van 137 af.

### [v0.0.1137] - Iconen: Alakazam regional af, schaduwrondes (17 dec)
- Jordi: "Alakazam is de onderste" → Alakazam regional f2 f11 in `icoon/af/`. WACHTRIJ: 137 van 137 af.
- Jordi: "Bij ledinaut en salticonda zijn de kleuren/schaduwen goed. De rest is te plat." → ICOON_WERKWIJZE §0 nr. 47. Schaduwrondes s1–s4 (alleen de kleurtabel, zelfde fase als gekozen) voor Kadabra, Alakazam, Rufflet (regional) en Harpiary (s1–s3); vel `icoon_pijplijn/vel_gesprek12_schaduw_17dec.png`. Wacht op Jordi.

### [v0.0.1138] - Iconen: schaduwrondes gekozen; alle 137 iconen af (17 dec)
- Jordi: "Kadabra en alakazam 4. Rufflet 2. Harpiary 1" → Kadabra regional s4 f10, Alakazam regional s4 f11, Rufflet regional s2 f01, Harpiary s1 f01 in `icoon/af/` (config + BRON.md bijgewerkt).
- Keurder (ter info): Kadabra s4 6,5; Alakazam s3 6,5 (s4 6); Rufflet s3 6,5 (s2 5); Harpiary s3 6,5 (s1 6).
- Party-iconen: 137 van 137 af.

### [v0.0.1139] - Stand van zaken: iconen voorlopig klaar, volgende prioriteit battle simulator (17 dec)
- Jordi over de iconen: misschien later nog verder, voor nu genoeg.
- Nieuwe prioriteit in `TODO.md` bovenaan: battle simulator met test fights voor alle nieuwe Pokémon (frame 2, rug, stats, movesets).

### [v0.0.1140] - Legendary-trio-thema: schets 1 (18 dec)
- Muziek weer opgepakt voor het thema van Kunturay, Pumakay en Yakuray: folk/power metal met elektrische gitaar voorop en Andes-fluiten (quena, zampoña) en bombo eronder, 168 bpm, E-mineur. Schets van 30 s: intro van 11,4 s voor de cutscene (wind en quena, ruimte voor de kreet, gitaar van ver, zampoña-hoquetus, C–D–Em-klappen, invliegen) en de hoofdmelodie. Song 617 `MUS_FU_VS_TRIO` (`tools/grounded/fu_themes.py trio`), preview `docs/concept/muziek/previews/fu_vs_trio.mp3`.
- Gedeelde instrumentenset `fu`: elektrische gitaren op 29 (overdrive-lead), 30/31 (distortion hoog/laag) en rock-kick/-snare op drumnoot 63/64, allemaal vanilla Emerald-samples (geen extra ROM).
- Jordi's wensen letterlijk in `docs/concept/MUZIEK.md` (Besloten). Trionaam: voorstellen in de chat, nog niet gekozen.

### [v0.0.1141] - Eigen send-out-animaties in de game en de battle sim (18 dec)
- Jordi: "Alle animaties mag je gaan toevoegen in de game en de battle simulator. Sowieso lopen deze altijd parallel." De battle sim is dezelfde bron (`make battlesim -j8`), dus alles zit in beide ROM's.
- Nieuwe animatie-id's in `include/pokemon_animation.h` / `src/pokemon_animation.c` (onderaan, blok "Fully Ungrounded"):
  - `ANIM_FU_KUNTURAY`: rood daarna goud gloeien (64 tikken per kleur), zonneflits (rode schijf met gouden rand, affine van straal 4 tot 64) achter de vogel, met waggel (H_SLIDE_WOBBLE). Ook als rug: `BACK_ANIM_FU_KUNTURAY` (legendaries-uitzondering).
  - `ANIM_FU_PUMAKAY`: groen daarna paars gloeien + 7 blaadjes die in een ellips om de Pokémon vliegen (voor/achter wisselt).
  - `ANIM_FU_YAKURAY`: blauw daarna grijs gloeien met schudden, daarna dikke grijze mist (14 wolken over het hele lijf, geditherd bij opkomen/wegtrekken).
  - `ANIM_FU_MAMALLPA`: goud, groen, blauw gloeien; bij blauw trilt de grond en schieten 11 sprieten op met gele bloempjes.
  - `ANIM_FU_REGICOSMO`: manen draaien een heel rondje om de planeet (3 s), met V_SLIDE; tijdens de baan staan planeet en manen als losse sprites op de plek van de Pokémon.
  - `ANIM_FU_SHORYUKEN` (Hitmonchan regional): draait om de lengteas en gaat omhoog tot deels uit beeld, met sneeuwvlokken.
- Effectsprites in `graphics/pokemon_anim_fx/` (gemaakt met `docs/concept/sprites/graphics_proef/frame2/maak_fx.py`, kleuren/getallen uit de goedgekeurde proefscripts). Effecten alleen in gevechten; in het summary-scherm alleen gloed/beweging. Eén eigen OBJ-palet, tiles en palet worden vrijgegeven als het laatste effect weg is.
- Getest in echte wilde gevechten met tijdelijke stand-ins (Mew, Machamp, Alakazam, Pikachu, Gengar, Dragonite; Mewtwo voor de rug): alle zes werken. Stand-ins niet gecommit.
- Pokémon Sprite Visualizer (debug) kent de nieuwe id's.
- **Nog te doen zodra de soorten in de ROM staan** (Kunturay, Pumakay, Yakuray, Mamallpa, Regicosmo, Hitmonchan regional, Lombre, Regiaqua bestaan nog niet als soort): per soort `.frontAnimId`, `.backAnimId` (Kunturay `BACK_ANIM_FU_KUNTURAY`) en de frametabellen uit `frame2/af/animids.txt` en `frame2/batch_b/animids.txt` (Hitmonchan: `FRAME(0,6) FRAME(1,36) FRAME(0,1)`). Regicosmo's planeet/manen komen uit `regicosmo/af/regicosmo.png`: na een wijziging van die sprite `maak_fx.py` opnieuw draaien.
### [v0.0.1142] - Battle! Mamallpa: schets v1 in zes varianten (18 dec)
- Richting met Jordi bepaald (plechtig + mysterieus, later een beetje warm; huayno-puls; zampoña's/sikuri voorop;
  fluitintro zoals Ho-Oh's thema): `docs/concept/MUZIEK.md` → Battle! Mamallpa.
- `tools/grounded/mamallpa_theme.py`: songs 618–623 (`MUS_FU_VS_MAMALLPA_{SIKURI,KOPER,QUENA}_{B,EIND}`), voicegroup `fu`.
  Opgenomen met batchrec: 0 overlopen, piek 94–101. Previews: `docs/concept/muziek/previews/fu_mamallpa_*.mp3`.
### [v0.0.1143] - Battle! Trainer: onderzoek + drie schetsen (18 dec)
- Jordi: "Tijd voor de eerste reguliere trainer battle theme van de nieuwe game. Doe research naar kenmerken van battle themes over de jaren heen in alle pokemon games. We doen licht pan Latino invloeden qua instrumentatie, maar echt heel licht [...]". Antwoorden op de vragen: up-tempo salsaritme ("Beetje zoals Mario kart heeft gedaan in Dry Bones Burnout"), lead op synth-koper, heldhaftig-dreigend, eerst 2–3 korte schetsen.
- Onderzoek in `docs/concept/muziek/TRAINER_BATTLE.md`: gemeten aan de vanilla-MIDI's (Emerald-trainer 198 bpm, intro 10 maten, loop 64 maten ±78 s, bas in doorlopende 8en, melodie maar ±0,7 aanslag per tel = halve tijd; alles rond C met bII), kenmerken per generatie, eisen om het nummer na honderden gevechten nog leuk te vinden.
- Drie schetsen (`tools/grounded/fu_trainer_battle.py`, songs 624–626 `MUS_FU_VS_TRAINER_A/B/C`, previews `docs/concept/muziek/previews/fu_vs_trainer_*.mp3`): A D-mineur 192 bpm (Pokémon-drums + salsapercussie), B A-mineur 188 bpm (puurder salsa, mambo), C F-majeur 196 bpm (Gen 3-drive, salsa-break).
- Gedeelde set `fu`: vanilla hoorn (60), strijkers (48), pauken (47) en de Emerald-PSG-blokgolven (4, 6) erbij (geen extra ruimte).

### [v0.0.1144] - Volgorde na frame 2 vastgelegd (18 dec)
- Jordi: "Eerst cries, ruggen en dan stats, movesets, abilities etc". In `TODO.md` (bovenaan) en Stand van zaken. Eigen animaties per soort aanzetten komt daarna.

### [v0.0.1145] - Trionaam: Realm Trio (18 dec)
- Jordi kiest "Realm Trio" voor Kunturay, Pumakay en Yakuray (Mamallpa los). In NAMEN.md (Groepsnamen), POKEMON.md en de Stand van zaken.

### [v0.0.1146] - Realm Trio-thema: schets 2 + quena zonder vibrato (18 dec)
- Jordi over schets 1: "Het is niet mooi. Ik hoor er geen andes in. De fluiten zijn vals en het deuntje klinkt best wel vergelijkbaar met alles uit ungrounded".
- Oorzaak vals gemeten: de quena-sample (FluidR3-dwarsfluit + shakuhachi) had ingebouwde vibrato van ±10–14 cent. Nieuwe quena op de panfluitklank (±2 cent). Dit verandert ook de quena in Altiplano, Wild gevecht, La Paz en de Mamallpa-schetsen.
- Schets 2 (`fu_themes.py trio`, song 617): melodie E-mineur-pentatonisch met huayno-frasering, akkoorden alleen uit natuurlijk mineur, charango-rasgueo, bombo legüero, chajchas, zampoña's in kwarten (sikuri), minder power metal; fluiten verdubbelen de gitaar niet meer. Previews `fu_vs_trio_v1.mp3` en `fu_vs_trio_v2.mp3`.

### [v0.0.1147] - Ruggen: legendary-animaties en Gemini-werkbank (18 dec)
- Jordi: "De andere non regi legendaries krijgen hetzelfde effect bij de rug als bij de voorkant, zoals kunturay". Nieuwe rug-animaties `BACK_ANIM_FU_PUMAKAY`, `BACK_ANIM_FU_YAKURAY` en `BACK_ANIM_FU_MAMALLPA` (gebruiken dezelfde functie als de front; ook in de sprite-visualizer). Aanzetten per soort zodra de soort in de ROM zit; posities van de effecten dan nakijken. Regiaqua en Regicosmo houden een simpele rug.
- Werkbank voor de ruggen (Jordi: "een in app applicatie ... waar ik makkelijk de afbeeldingen en prompts per soort kan copy pasten heen en terug"): https://claude.ai/artifact/BN2R9rgnEVmdzYsTcvvkQb. Alle 137 soorten per batch, front en prompt kopiëren, Gemini-resultaten per soort terugplakken (opslag in de pagina, Claude leest ze uit), status en notitie per soort. Bron in `graphics_proef/gereedschap/rug_werkbank/`. 12 soorten hebben nog geen rugprompt (lijst in `OVERDRACHT.md`).

### [v0.0.1148] - Battle! Mamallpa v2: sikuri, zonder synths (18 dec)
- Jordi: "Sikuri klinkt het beste. Maar mag nog iets gepolijster, iets natuurlijker, wat minder synths op de achtergrond. Het ritme is uitstekend".
- `mamallpa_theme.py` maakt alleen nog de sikuri-varianten (618–619): PSG-arpeggio en -wind weg, chajchas als shaker-sample, zampoña's met frase-boog, kleine verschillen in sterkte en aanzet; slagwerk ongewijzigd. Previews `fu_mamallpa_sikuri_{b,eind}_v2.mp3`.

### [v0.0.1149] - Battle! Mamallpa v3: zonder crashes, climax met koor (18 dec)
- Jordi: "de trillingen op bijv 8-9 sec, 12 sec en daarna 28-29 seconden zijn vervelend. Hij mag ook nog wat meer opbouwen naar een climax vanaf ongeveer 40 seconden, met wat meer koren, wat epischer, dat stuk is iets te stil".
- De trillingen waren de crash-bekkens: weg. Koor (vanilla 'aah', nieuw in de fu-set als programma 52) zwelt aan vanaf 36 s; C-deel met koor, sterkere zampoña's en vanaf 52 s de volle huayno-puls als climax. Previews `fu_mamallpa_sikuri_{b,eind}_v3.mp3`.

### [v0.0.1150] - Realm Trio-thema: schets 3 (18 dec)
- Jordi over v2: "wat je eigenlijk consistent heel vaak met dit soort nummers doet is de melodie laten bepalen door 1 enkel instrument, bijvoorbeeld door een fluitje eerder, nu door een gitaar achtige synth die daardoor helemaal niet meer als gitaar klinkt, waardoor het teveel chiptune is en niet goed een muzikaal nummer, de intro tot aan 12 seconden vind ik wel vet".
- Intro (0–12 s) ongewijzigd. Vanaf de hoofdmelodie een band: gitaar + zampoña samen op de melodie, twee gitaren in tertsen, powerchords uit twee gitaren, slot tutti; geen gitaarvibrato meer; zampoña's 6 cent lager gestemd (pitch bend) tegen zweving. Preview `fu_vs_trio_v3.mp3`. Les in `docs/lessen/MUZIEK.md`.

### [v0.0.1151] - Werkbank ruggen: goedgekeurde eruit, 12 nieuwe prompts (18 dec)
- Jordi: "ruggen die al goedgekeurd zijn hoeven niet nog eens opnieuw, die mogen weg uit de werkbank. Tillegs etc die nog geen rug hebben moeten er wel in". Batch 01 (Palpaca, Llamauler, Cholucha, Bandolingo, Coathief, Vigiloot, Nocticue, Moonkey) uit de werkbank; nu 129 soorten.
- Rugprompts (sjabloon v3) geschreven voor Tillegs, Harvestilt, Sunperor, Zapacha, Gumfish, Hexpress, Stellet, Supernyx (`pakketten/batch_17/`) en Singulord, Pumakay, Yakuray, Mamallpa (`pakketten/batch_18/`), met 8×-fronts. Sunperor, Gumfish en Hexpress hadden alleen een proefrug volgens het oude sjabloon (`graphics_proef/kandidaat/`), niet goedgekeurd.

### [v0.0.1152] - Rugprompts alleen in de werkbank (18 dec)
- Jordi: "zet de prompts in de werkbank, niet hier". Uitzondering op "prompts altijd in de chat" vastgelegd in CLAUDE.md en `graphics_proef/OVERDRACHT.md`.
### [v0.0.1153] - Battle! Trainer ronde 2 (18 dec)
- Jordi over ronde 1: "ik vind eigenlijk geen enkele goed. Je doet eigenlijk consistent nummers maken waar 1 toon vrijwel de hele melodie bepaalt waardoor het heel eentonig en chiptune achtig klinkt, de salsa variant klinkt vrijwel volledig als Keccles zn theme, dus dat moeten we niet doen". Latijnse kleur: "maak een paar variaties, het moet heel licht zijn, zodat het wel een battle theme achtig iets blijft".
- Gemeten: in `mus_vs_trainer` wisselen de twee melodiesporen elke 4–8 maten van instrument en spelen ze de melodie in twee klanken tegelijk (les in `docs/lessen/MUZIEK.md`).
- Ronde 2 (`tools/grounded/fu_trainer_battle.py`, songs 624–626, previews `docs/concept/muziek/previews/fu_vs_trainer_*.mp3`): één nieuw nummer (E-mineur + bII, 192 bpm, 40 s loop), melodie per frase op strijkers/orgel/trompet/hoorn/piano, in drie lichte kleuren: A percussie, B Andes (charango + bombo), C latin rock (gitaar).
- Vanilla orgel (17) toegevoegd aan de `fu`-set.

### [v0.0.1154] - Realm Trio-thema: studie legendary-thema's + schets 4 (18 dec)
- Jordi over v3: "ik vind nog steeds dat 1 toon teveel de melodie bepaalt, er komt uiteindelijk wel meer in, maar het is bij veel van de nummers die je maakt hetzelfde, bestudeer hoe andere originele legendary themes dat doen, zoals de dogs, groudon, deoxys etc". Kanto-vogels niet; Rayquaza en Groudon zijn hetzelfde nummer (Jordi).
- Studie `docs/concept/muziek/LEGENDARY_STUDIE.md` + meetscript `tools/grounded/legendary_studie.py`: melodie traag in 2–4 sporen tegelijk, beweging in ostinato's/arpeggio's; bij ons was de melodie het drukste spoor.
- Schets 4 (`fu_themes.py trio`): intro identiek; daarna melodie als blok (quena + 2 gitaren in kwarten), zampoña-hoquetus als ostinato, bas-/bombo-ostinato. Preview `fu_vs_trio_v4.mp3`.

### [v0.0.1155] - Cosmic-werk van 4–8 dec alsnog op main (18 dec)
- Jordi: "Ja, zet het op main". Het Cosmic-werk stond alleen op de branch `claude/focused-planck-h4qh4b` (daar v0.0.1022–1027, nummers die op main voor ander werk gebruikt zijn); git weigerde te mergen (geschiedenis niet meer verbonden), dus per commit overgezet. Wat nu op main staat:
  - `TYPE_COSMIC` (20; Stellar → 21), typetabel zoals besloten (andere matchups onveranderd), typeblokje/badge (eigen palet OBJ 12), TM-schijf; soorten Clefairy-lijn, Staryu/Starmie, Lunatone/Solrock, Baltoy/Claydol, Beldum-lijn, Deoxys, Sigilyph, Elgyem-lijn, Minior, Dottler/Orbeetle; 13 moves naar Cosmic (Swift, Moonblast, Meteor Mash, Meteor Beam, Implosion, Laser Beam, Gravity, Lunar Dance, Moonlight, Lunar Blessing, Trick Room, Cosmic Power, Comet Punch); Cosmic Gem, Cosmic Plate, Arceus-Cosmic.
  - Deoxys en Arceus aan (`species_enabled.h`).
  - Datol Berry (`ITEM_DATOL_BERRY`, Cosmic-resistberry) met eigen dadelpalm-boom; resistberry-popupje toont de berrynaam (fix in `battle_move_resolution.c`).
  - `docs/concept/COSMIC.md` met alle besluiten (o.a. geen Z-/Max-moves, Megas of Tera; Fairy-nerf en Minior-buff van de takenlijst).
- Battle sim: typeblokjes laden nu ook het Cosmic-palet (`OBJ_PLTT_ID(12)`, 4 paletten, zoals summary/dexnav). Getest in de sim: Clefairy toont Fairy + Cosmic, andere blokjes ongewijzigd; random battle loopt.
- Niet meegenomen van die branch: stap 8 (Frontier, Contests, Union Room enz. eruit), volgers en de zes slapende systemen eruit, ruilen. Die wachten op main nog op Jordi.
- `make -j8` en `make battlesim -j8` bouwen. ROM vrij ±17,7 MB.
- Jordi: "test ook of alle cosmic moves het gewenste effect hebben". Nieuw testbestand `test/battle/grounded/cosmic_moves.c` (17 tests): alle 13 moves zijn Cosmic; typetabel (4x tegen Beldum, SE/NVE, Fairy-immuniteit, resists en zwaktes van Cosmic), STAB 1,5x; per move het effect (Swift mist niet tegen +6 ontwijking, Moonblast Sp. Atk omlaag, Meteor Mash Attack omhoog, Meteor Beam laden + Sp. Atk, Comet Punch 2–5 keer, Cosmic Power, Moonlight, Lunar Blessing, Lunar Dance, Trick Room, Gravity). ASSUME's in `laser_beam.c` en `implosion.c` op Cosmic gezet (anders werden ze overgeslagen). Alles PASS: eigen 17 + Cosmic Power, Laser Beam 3, Implosion 3, Moonlight 3, Trick Room 4, Lunar Dance 4, Swift 3, Gravity 1 (3 upstream-TO_DO's).

### [v0.0.1156] - Gymbesluit van 9 dec alsnog op main: Bug gym 6, Cosmic gym 8 (18 dec)
- Jordi: "gymbesluit mag naar main". Het besluit stond alleen op branch `ccr-63151573-50vfx8` (daar v0.0.1046/1048/1050). Overgenomen in `CONCEPT.md` (Cosmic krijgt een gym + huidige gymvolgorde: 1 Ground, 2 Ice, 3 Fire, 4 Dragon, 5 Poison, 6 Bug, 7 Grass, 8 Cosmic; Dark zonder gym, plek open), een kopnotitie in `REGIO.md` en `ROUTEPLAN.md`, TODO en Stand van zaken.
- Stap 8 van branch `claude/focused-planck-h4qh4b` blijft eraf (Jordi: "stap 8 is niet boeiend voor nu").

### [v0.0.1157] - Realm Trio-thema: schets 5, gesampelde band (18 dec)
- Op voorstel van Jordi ("misschien ... vetter ... als we gaan samplen, zoals ... area zero"; tempo "iets aan de lage kant"): na de intro (0–12 s, ongewijzigd) speelt een buiten de ROM gerenderde band als samples, 172 bpm (intro 160).
- Nieuw: `tools/grounded/trio_mix.py` (rendert 12 maten met fluidsynth/FluidR3 + pedalboard: dubbele ritmegitaren L/R, twin lead in tertsen, bas, drumstel, taiko, panfluit, zampoña; knipt in 6 samples `fu_trio_mix_l0..2`/`r0..2`, 11025 Hz; `--preview` voor een hifi-wav).
- `fu_samples.py`: programma's 100–105 (de mix-samples). `fu_themes.py`: `Arr.tempo_changes` (tempowissel midden in een nummer); hook van schets 4 vervangen (staat in git).
- Previews `fu_vs_trio_v5.mp3` en `fu_vs_trio_v5_bandmix_hifi.mp3`. Gemeten: 0 overlopen, piek 78/127, max −9,1 dB.

### [v0.0.1158] - Realm Trio schets 5b: kwaliteitstest samples (18 dec)
- Jordi over v5: de geluidskwaliteit "zakt compleet weg" vanaf de sample. Bandsamples nu op 21024 Hz en zonder DPCM (`trio_mix.py` `OUT_RATE`, `fu_samples.py` slaat `fu_trio_mix*` over in de DPCM-lijst). Preview `fu_vs_trio_v5b.mp3`. Muziek ongewijzigd; Jordi vond die "super generiek", nieuwe richting wacht op hem.

### [v0.0.1159] - Muziekles: nooit 1 geluid de hele melodie (18 dec)
- Jordi: "in elk gesprek gaat telkens hetzelfde fout, elke keer als je een nummer genereert laat je 1 stuk geluid de hele melodie bepalen". Letterlijk bovenaan `docs/lessen/MUZIEK.md` gezet, met verwijzing in de lessentabel van CLAUDE.md.

### [v0.0.1160] - Mappingfase en regiokaarten (9–15 dec) alsnog op main (18 dec)
- Jordi: "ja, zet de mappingfase en regiokaarten ook op main". Stond alleen op branch `ccr-63151573-50vfx8`; per commit overgezet (gymbesluit stond er al sinds v0.0.1156). Niet meegenomen: "verouderde naam open opgeschoond" (namen staan nu in NAMEN.md) en de les over maak_vel.py. De oude secties:
- **Mappingfase gestart: overzicht en voorstellen (9 dec)** (was v0.0.1034)
  - Nieuw: `docs/concept/MAPPING.md`: wat er al gepland is (gyms, hoofdpad, vaste plekken), tilesets per gebied (wat er ligt, wat nog zelf moet: koloniaal, Inca-steen, zoutvlakte/spoor), voorstel om plekken samen te smelten tot verzonnen plekken met 1–3 inspiratiebronnen (±18 nederzettingen i.p.v. ±45 iconen), 10 suggesties voor extra locaties. Alles voorstel, niets besloten.
- **Mapping: suggesties extra locaties geschrapt (9 dec)** (was v0.0.1035)
  - `MAPPING.md` §5 vervallen. Jordi: "We gaan niet zuid Amerika nabouwen. Dus die suggesties kunnen we niks mee, want dan gaan we juist meer zuid Amerika nabouwen."
- **Mapping: Jordi's schets van het begin (9 dec)** (was v0.0.1036)
  - `MAPPING.md` §0: Jordi's schets letterlijk vastgelegd (La Paz-beginstad met teleféricos, sneeuwbergen, route naar jungle en zoutvlaktes, treinkerkhof breder als schroothoop, Atacama-stadje met krater-vallei en Cosmic-hints richting de ruimte (late game, Earthbound/Starmen-stijl), later meer sneeuw en een cactuswoestijn, Cuzco-stad met ruïnes en de deels geblokkeerde route naar Victory Road). Niet definitief.
- **Mapping: gymplanning blijft, backtracken leuk houden (9 dec)** (was v0.0.1037)
  - `MAPPING.md` §0: Jordi: gymplanning blijft vergelijkbaar; backtracken moet leuk blijven en niet te lineair voelen. Voorstellen Claude (beginstad als hub, teleférico-lijnen per terugkeer, nooit dezelfde weg terug, zichtbaar-maar-onbereikbaar, veranderende wereld, doelen over meerdere bezoeken).
- **Mapping: meerdere routes naar een plek (9 dec)** (was v0.0.1038)
  - `MAPPING.md` §0: Jordi: "meerdere routes gaan maken om op een plek te komen, dat je niet 80% dezelfde route hoeft af te leggen voor 20% nieuw."
- **Mapping: reactie op de backtrack-voorstellen; vaste plekken losser (9 dec)** (was v0.0.1039)
  - `MAPPING.md` §0: Jordi's reactie op voorstellen 1–6 letterlijk; beginstad is geen hub; na gym 3 bijv. via een andere route terug. Vaste plekken worden losser (ook als kop in `REGIO.md`).
- **Mapping: ontwerpprincipes goed/niet goed (9 dec)** (was v0.0.1040)
  - `MAPPING.md` (bovenaan) en `docs/lessen/KAARTEN.md`: Jordi's goed (optionele routes Hoenn/Unova, Chargestone, Fiery Path, Shoal Cave, off the beaten path) en niet goed (Sun/Moon-stijl, rechte-lijn-dungeons, niet hoeven nadenken, gebouwen waar je niet in kan).
- **Mapping: originele plekken die de tilesets toelaten (9 dec)** (was v0.0.1041)
  - `MAPPING.md` §4b: 14 voorstellen voor originele plekken op basis van de bestaande tilesets, plus wat ontbreekt.
- **Brainstorm plekken en dungeons (9 dec)** (was v0.0.1042)
  - `IDEEEN.md`: Jordi's ideeën (wolkendungeon met donderwolken-paletswaps, industriële facility met kapotte machines en zuurbaden/atomic, psychic tempel met veranderende layout, Magicant-achtige fairy wereld) + techniek + voorstellen Claude (corrupte glitchzone, spooktrein-dungeon, tijd-stilstand-ruïne, omgekeerde wereld, krimpen).
- **Glitch city, spooktrein-dungeon en krimpwereld positief ontvangen (9 dec)** (was v0.0.1043)
  - `IDEEEN.md`: Jordi vindt glitch city, de spooktrein-dungeon en de krimpwereld (vgl. Mario Land 2) goede ideeën.
- **Mapping: schatting omvang en vergelijking (9 dec)** (was v0.0.1044)
  - `MAPPING.md` §6a: ±19–25 steden/dorpen, ±40–55 routes, ±30 dungeons; vergeleken met Kanto t/m Unova.
- **Besluit: alleen gymsteden naar een echte stad (9 dec)** (was v0.0.1045)
  - Jordi: niet-gymplekken worden niet meer naar een stad vernoemd; vast: enorme waterval (Iguazú als inspiratie) en de Galápagos; de rest vrij. Vastgelegd in `MAPPING.md`, `REGIO.md`, `KAARTEN.md`, Stand van zaken.
- **Regioschets v1 (9 dec)** (was v0.0.1051)
  - `docs/concept/regioschets1.png` + `tools/concept/regioschets.py`: schema van de hele regio (blokjes en lijnen, werktitels). Uitleg in `MAPPING.md` §8 (wat van Jordi is, wat Claude plaatste).
- **Regiokaart v4 (9 dec)** (was v0.0.1052)
  - `docs/concept/regiokaart4.png` / `regiokaart4_namen.png` + `tools/concept/regiokaart4.py`: vorm van v3, plaatsen en routes volgens de regioschets, korte werktitels, nieuwe dungeons voorlopig neergezet (*), spooktrein als rails. `MAPPING.md` §9, `REGIO.md`, Stand van zaken bijgewerkt.
- **Reactie op regiokaart v4 (15 dec)** (was v0.0.1053)
  - `MAPPING.md` §9: Jordi vindt v4 "een best goede basis, mooie startlocatie ook" (de plek op de kaart).
- **Regiokaart v5: gekrompen naar de maat van de game (15 dec)** (was v0.0.1054)
  - v4 (48×28) past niet op het GBA-scherm; de kaart in de game is 28×15 vakken. Jordi: "liever krimpen voor het overzicht".
  - `tools/concept/regiokaart5.py` → `docs/concept/regiokaart5.png` en `regiokaart5_namen.png`: vormen blijven in v4-coördinaten en worden ongelijkmatig omgerekend (begin houdt meer ruimte); plekken en routes met de hand op het raster; Galápagos vergroot; legenda v5.
  - `MAPPING.md` §10 (wat nog nodig is voor de game), `REGIO.md`, Stand van zaken.

### [v0.0.1161] - Cries Gnome-lijn, ronde 3 (18 dec)
- Jordi over r2: "ik ben geen fan van de stem sample, klinkt echt uncanny, nog steeds te menselijk, niet als andere pokemon cries". r3 (`cries/gnome/r3/`) bouwt de stemmen uit bestaande cries (Makuhita, Impidimp, Hatenna, Morgrem, Bonsly, Hariyama, Grimmsnarl): knippen, toonhoogte, stapelen. Gnomini in A/B. Lagen Rock/Grass/Ice uit r2.
### [v0.0.1162] - Battle! Trainer ronde 3: gelaagd (18 dec)
- Jordi over ronde 2: "Elk nummer dat je maakt blijft telkens hetzelfde doen, 1 toon die de hele melodie bepaalt en continu aanwezig is. [...] in de hoenn battle theme, zijn er de hoorns die 1 melodie spelen, maar die worden telkens ondersteund door een lekkere percussie, 1 andere melodie op de achtergrond en op momenten zelfs keyboards, een baslijn, wat jij doet vanaf 5 seconden is telkens 1 dominante lijn aan geluid, met wat lichte percussie, dan stopt die, de volgende dominante lijn met wat lichte percussie, dat maakt het heel erg budget". Verder: moderne games = meerdere instrumenten samen op de melodie, maar "dat hoeft niet eens per se, gezien je met gen 3 geluiden werkt"; "dan heb je meer aan mijn gen 1 t/m 3 feedback, tenzij dat echt niet lukt, dan moeten we gaan samplen". Volledig in `docs/concept/muziek/TRAINER_BATTLE.md` §9.
- Gemeten in `mus_vs_trainer`: 5–7 sporen tegelijk actief; bas altijd 8 noten per maat; pauken ±2,5 per maat; PSG als tweede lijn/pad.
- Ronde 3 (`tools/grounded/fu_trainer_battle.py`, songs 624–626, previews `fu_vs_trainer_*.mp3`): zelfde melodie (nu met meer beweging), nieuw arrangement: melodie trompet + hoorn, tweede melodie strijkers, orgel/piano op momenten, lopende bas, pauken/toms/snare met ghost notes, PSG-arpeggio en -pad; in elke maat ≥ 6 lagen. Elk instrument een eigen spoor. Kleuren A percussie, B Andes, C latin rock.
- `fu`-set: vanilla tom (117) erbij. Lessen in `docs/lessen/MUZIEK.md` (gelaagde textuur; melodie = meerdere instrumenten).


### [v0.0.1163] - Bron: battle theme-tutorial (18 dec)
- Door Jordi aangeleverde MuseScore-tutorial (DaforLynx, deel 1: opbouw) als tekst in `docs/concept/muziek/bronnen/battle_theme_tutorial_musescore.txt`.

### [v0.0.1164] - Cries Gnome-lijn: knipmethode gestopt (18 dec)
- Jordi over r3: "tja dit is gewoon makuhita"; over bestaande cries knippen en stapelen: "nee stop met deze methode". Vastgelegd in `docs/concept/cries/README.md`; volgende aanpak open.

### [v0.0.1165] - Cries Gnome-lijn, ronde 4: synth-motiefje (18 dec)
- Op Jordi's vraag om een eigen suggestie: geen stem meer, maar een kort synth-motiefje per soort (Gnomini "bwo-HUP!", Gnomad lager met extra stap, Gnometrotter hu-hu-hey-ho als marsje) met houten tikje; `cries/gnome/r4/`, `r4()` in `fu_cries.py`.

### [v0.0.1166] - Cries Gnome-lijn, ronde 5: helderder, Rock met gebrokkel (18 dec)
- Jordi over r4: "stuk beter, misschien iets te dof nog? En bij rock hoor je iets te weinig gebrokkel". r5 (`cries/gnome/r5/`): helderder filter, Rock-laag met vallende steentjes erbij en harder gemengd.

### [v0.0.1167] - Cries Gnome-lijn, ronde 6: Rock-gebrokkel los van het ritme (18 dec)
- Jordi: "het gebrokkel bij rock mag afwijken van het ritme, gewoon wat gebrokkel los op de achtergrond van rotsen die breken". `cries/gnome/r6/gnometrotter_rock.wav`: willekeurig gebrokkel + losse breuken, geen kloppen op de tel.

### [v0.0.1168] - Cries Gnome-lijn goedgekeurd (18 dec)
- Jordi: "goedgekeurd"; "zet ze nog niet in de rom", "maar wel goed in de repo". Eindversies in `docs/concept/cries/gnome/af/` (Gnomini, Gnomad, Gnometrotter Grass/Ice uit r5, Rock uit r6). Stappen om ze later in de ROM te zetten staan in `docs/concept/cries/README.md`.

### [v0.0.1169] - Lessen cries vastgelegd (18 dec)
- Jordi: "ja doe maar". Nieuw `docs/lessen/CRIES.md` (wat werkt/niet werkt uit de Gnome-rondes, werkwijze); rij in de lessentabel van CLAUDE.md.

### [v0.0.1170] - Cries starters, ronde 1 (prototype-batch) (18 dec)
- Jordi: "ik stel voor dat jij er een batch maakt als prototype en dat ik ga kijken wat ik ervan vind". Cries voor de drie starterlijnen (Palpaca, Llamauler, Cholucha, Bandolingo, Coathief, Vigiloot, Nocticue, Moonkey, Curiqui) in `docs/concept/cries/starters/r1/`, nieuw script `tools/grounded/fu_cries_starters.py` (synth-motiefje zoals de Gnome-lijn, typelaag erachter). Luisterpagina https://claude.ai/artifact/AtdwbWtuv9vdCFDzqU2KgU. Nog niet in de ROM.

### [v0.0.1171] - Battle! Mamallpa v4: melodie wisselt van instrument (18 dec)
- Jordi: "de fluit draagt de hele melodie, dat lijkt een typisch claude dingetje te zijn, want dat is niet iets dat pokemon themes normaal hebben".
- Gemeten in de Emerald-legendary- en gevechtsthema's: de melodie wisselt elke 4–8 maten van instrument, fluit hooguit ±10%. Nieuw: `tools/grounded/melodie_check.py` (wie draagt de melodie) en een les bovenaan `docs/lessen/MUZIEK.md`.
- v4: A hoorn + strijkers (hoorn en strijkers nu ook in de sikuri-versie), A2 zampoña's, C koor + strijkers, warm deel charango-tremolo; zampoña's verder als hoquetus-begeleiding. Ritme en slagwerk ongewijzigd. Previews `fu_mamallpa_sikuri_{b,eind}_v4.mp3`.

### [v0.0.1172] - Battle! Trainer ronde 4: van scratch, rond een rolkaart (18 dec)
Jordi: "en begin gewoon van scratch he" / "dat werkt beter dan aanpassen". `tools/grounded/fu_trainer_battle.py`
helemaal opnieuw: D-mineur (Eb als bII), 188 bpm, nieuwe melodieën, akkoorden, baslijn en intro (4 maten), loop 40 maten
(51 s). De melodie verhuist: A trompet (hoorn antwoordt) → strijkers; B strijkers lang + PSG tegenmelodie; C **geen
melodie** (basriff, pauken, koperstoten, PSG-riff); D PSG-duet + piano; E hoorn, trompet erbij als climax.
Songs 624–626 (A percussie, B Andes, C latin rock). Metingen: 0 overlopen, piek 79–81/127, RMS ±2200–2650.
Previews in `docs/concept/muziek/previews/`; rolkaart in `docs/concept/muziek/TRAINER_BATTLE.md` §12; les in `docs/lessen/MUZIEK.md`.

### [v0.0.1173] - Cries starters, ronde 2: elke soort een eigen klankbron (18 dec)
- Jordi over r1: "allemaal slecht ... waardoor vrijwel elke cry hetzelfde klinkt". Ronde 2 in `docs/concept/cries/starters/r2/` (`r2`-functies in `tools/grounded/fu_cries_starters.py`): per soort een eigen bron (wah-zaag, balk met rasp, koper-FM, piepjes, snuif + squeal, purr-snauw, fluit-hoot, ringmod-woo, hinnik-trilling). Les in `docs/lessen/CRIES.md`.

### [v0.0.1174] - Cries starters, ronde 3: het geluid van het dier (18 dec)
- Jordi: "wat pokemon doet is vaak een beetje geluiden namaken als de inspiratie" (les bovenaan `docs/lessen/CRIES.md`). Ronde 3 in `docs/concept/cries/starters/r3/` met Jordi's punten per soort (`docs/concept/cries/README.md`); Moonkey ongewijzigd.

### [v0.0.1175] - Cries starters, ronde 4: Curiqui, Cholucha, Coathief (18 dec)
- Jordi over r3: "de rest vind ik prima". `docs/concept/cries/starters/r4/`: Curiqui hinnik + space-laag erachter, Cholucha wordt gedurende de cry zwaarder, Coathief met hoorbare snatch.

### [v0.0.1176] - Cries starters, ronde 5: Cholucha, Coathief A/B, Curiqui (18 dec)
- Jordi over r4: "cholucha cry wordt iets te zwaar en net te vroeg afgekapt, ik hoor geen snatch (misschien gebruik je het verkeerde geluid) en het gefonkel komt te laat". `docs/concept/cries/starters/r5/`: Cholucha minder zwaar en langer, Coathief A (yoink) en B (zwiep, met stabiel filter: het oude filter ontplofte boven ±3 kHz), Curiqui fonkeling vanaf het begin.

### [v0.0.1177] - Cries starters, ronde 6: Curiqui langer (18 dec)
- Jordi: "ja de zwiep, curiqui cry is nog wat te kort, cholucha prima". Gekozen: Coathief B (r5), Cholucha r5. `docs/concept/cries/starters/r6/curiqui.wav`: hinnik 1,7 s i.p.v. 1,1 s.

### [v0.0.1178] - Cries starters goedgekeurd (18 dec)
- Jordi: "Ja naar af". Eindversies in `docs/concept/cries/starters/af/` (Palpaca, Llamauler, Bandolingo, Vigiloot, Nocticue, Moonkey uit r3; Cholucha r5; Coathief r5-B; Curiqui r6). Nog niet in de ROM. Les in `docs/lessen/CRIES.md`.

### [v0.0.1179] - Cries batch 2, ronde 1 (18 dec)
- Jordi: "volgende batch cries". Cuyby, Cuychu, Tillegs, Harvestilt, Kiskiddo, Princadee, Sunperor, Zapacha in `docs/concept/cries/batch2/r1/` (script `tools/grounded/fu_cries_batch2.py`, per soort het geluid van het echte dier + typelaag; beschrijving in `docs/concept/cries/README.md`). Luisterpagina: https://claude.ai/artifact/S7Qd6MZQD9h7moCrrHdLep. Nog niet in de ROM.

### [v0.0.1180] - Cries batch 2, ronde 2: eigen melodie per soort (18 dec)
- Jordi: "op zich prima, maar ze maken bijna allemaal dezelfde melodie?". `docs/concept/cries/batch2/r2/`: Cuyby, Cuychu, Princadee, Sunperor, Zapacha met elk een eigen ritme en toonverloop; Kiskiddo, Tillegs, Harvestilt blijven r1. Les in `docs/lessen/CRIES.md`.

### [v0.0.1181] - Cries batch 2, ronde 3: Cuyby en Cuychu minder vogel (18 dec)
- Jordi: "allemaal prima, al vind ik cuyby en cuychu iets teveel als vogels klinken". `docs/concept/cries/batch2/r3/`: zelfde melodie, nu een nasale knaagdier-piep met ruwe ondertoon i.p.v. een fluit. Les in `docs/lessen/CRIES.md`.

### [v0.0.1182] - Cries batch 2, ronde 4: Cuyby kleiner (19 dec)
- Jordi: "cuyby is wat té voor een early route knaagdier". `docs/concept/cries/batch2/r4/cuyby.wav`: korter, twee kleine treetjes, minder ruw. Les in `docs/lessen/CRIES.md`.

### [v0.0.1183] - Battle! Trainer gestopt na ronde 4 (19 dec)
- Jordi: "het nummer is veel te snel", "stop maar even"; alleen de intro (tot 5 s) is goed. Feedback letterlijk in `docs/concept/muziek/TRAINER_BATTLE.md` §13, les in `docs/lessen/MUZIEK.md`. Eerst verder vanuit de doorbraak bij Battle! Mamallpa.

### [v0.0.1184] - Cries legendaries, ronde 1 (19 dec)
- Jordi: "begin achteraan met een aantal pokemon cries maken". Achteraan NAMEN.md: Regiaqua, Regicosmo, Kunturay, Pumakay, Yakuray, Mamallpa in `docs/concept/cries/legendaries/r1/` (script `tools/grounded/fu_cries_legendaries.py`; elk een eigen klankbron én eigen ritme; Regi's houden de digitale piepfamilie; beschrijving in `docs/concept/cries/README.md`). Nieuw: `tools/grounded/fu_cries_pagina.py` bouwt de luisterpagina uit NAMEN.md + wav's. Luisterpagina: https://claude.ai/artifact/39PzjKbmSJTo3JQALfyVkh. Nog niet in de ROM.

### [v0.0.1185] - Cries batch 2, ronde 5: Cuyby meer cavia (19 dec)
- Jordi: "het klinkt nog niet genoeg als een cavia he, mag nog korter". `docs/concept/cries/batch2/r5/cuyby.wav` (0,5 s): twee korte wheeks die laag inzetten en steil omhoog glijden.

### [v0.0.1186] - Cries batch 2 goedgekeurd (19 dec)
- Jordi: "goed zo, zet batch 2 naar af". Eindversies in `docs/concept/cries/batch2/af/`: Cuyby (r5), Cuychu (r3), Kiskiddo, Tillegs, Harvestilt (r1), Princadee, Sunperor, Zapacha (r2). Nog niet in de ROM.

### [v0.0.1187] - Cries voortaan ook in de chat (19 dec)
- Jordi: "zet ze hier in de chat, en doe in de instructies vermelden dat dit voortaan altijd moet". Regel in `CLAUDE.md` (Vaste regels) en `docs/lessen/CRIES.md`: elke ronde cries als wav in het chatbericht, naast de luisterpagina.

### [v0.0.1188] - Mamallpa: `_b` gekozen; instructie melodie verdelen (19 dec)
- Jordi: "b is helemaal goed". Battle! Mamallpa = song 618 (`MUS_FU_VS_MAMALLPA_SIKURI_B`).
- Jordi: "leg me uit hoe je nu tot deze doorbraak bent gekomen [...] ik wil dat je daar namelijk een instructie over schrijft, zodat ik niet telkens dezelfde resultaten krijg". Nieuw: `docs/lessen/MUZIEK_MELODIE.md` (stappen, meting met `melodie_check.py`, controlelijst, Mamallpa v4 als voorbeeld); verwijzingen in CLAUDE.md, `docs/lessen/MUZIEK.md` en de muziekagent-brief.

### [v0.0.1189] - Cries legendaries, ronde 2: Yakuray en Mamallpa (19 dec)
- Jordi: "yakuray mag meer hissend nog, en dan dubbel, dat je echt duidelijk hoort dat die twee koppen heeft, vind m wat zwakjes, mamallpa is wel grappig want klinkt bijna als een soort console start up, maar mag nog iets meer almighty klinken". `docs/concept/cries/legendaries/r2/`: Yakuray twee koppen na elkaar en dan samen, elk met eigen sis; Mamallpa inslag + koperakkoord + diepe tempelklokken. Details in `docs/concept/cries/README.md`.

### [v0.0.1190] - Cries legendaries: vijf goedgekeurd, Yakuray ronde 3 (19 dec)
- Jordi: "ik vind yakuray nog erg zwakjes klinken, de rest is goed. Yakuray klinkt meer als een soort van bubbel pokemon, niet als een enorme legendarische spookhydra". `docs/concept/cries/legendaries/af/`: Regiaqua, Regicosmo, Kunturay, Pumakay (r1), Mamallpa (r2); nog niet in de ROM. `legendaries/r3/yakuray.wav`: twee brullende koppen i.p.v. holle toon en bellen. Les in `docs/lessen/CRIES.md`.

### [v0.0.1191] - Realm Trio-thema: schets 6 met de melodie-aanpak (19 dec)
- Jordi: "Pas deze aanpak ook toe op het Realm Trio-thema". Volgens `docs/lessen/MUZIEK_MELODIE.md`: intro ongewijzigd, daarna noten (geen gesampelde band meer) met per deel een andere melodiedrager (hoorn + strijkers → twin-gitaar → zampoña's + koor → laatste refrein een octaaf hoger), gitaren als motor, melodie trager. `fu_themes.py trio`, song 617, master -V092. Preview `fu_vs_trio_v6.mp3`.
- `melodie_check.py` telt PSG-ruis (shaker, wind) niet meer als melodie.
- De bandsamples van v5 (programma's 100–105, `fu_trio_mix_*`) zitten nog in de instrumentenset maar worden niet meer gebruikt; opruimen als Jordi v6 kiest.

### [v0.0.1192] - Realm Trio-thema: feedback op schets 6 (19 dec)
- Jordi: "ok de methodiek klopt, maar ik weet niet of ik fan ben van dit nummer, ik begin binnenkort wel opnieuw". Methodiek (`MUZIEK_MELODIE.md`) bevestigd; het trio-thema wacht tot Jordi opnieuw begint.

### [v0.0.1193] - Cries batch 3, ronde 1 (19 dec)
- Jordi: "tijd voor de volgende batch cries". Volgende acht in NAMEN.md na batch 2: Hummlet, Soulibri, Picapau, Picaraio, Pupoodle, Purrpillar, Lanymph, Bootoo in `docs/concept/cries/batch3/r1/` (script `tools/grounded/fu_cries_batch3.py`; elk een eigen klankbron en eigen ritme; beschrijving in `docs/concept/cries/README.md`). Nieuw: bandbegrensde oscillatoren tegen teruggevouwen gesis (les in `docs/lessen/CRIES.md`). Luisterpagina: https://claude.ai/artifact/RfQd5MsFYE5HD1E6wXwuCc. Nog niet in de ROM.

### [v0.0.1194] - Cries legendaries af; regional forms geen nieuwe cries (19 dec)
- Jordi: "helemaal goed, noteer dat regional forms geen nieuwe cries krijgen, behalve de dustly lijn, want dat zijn geen regional forms". Yakuray r3 naar `docs/concept/cries/legendaries/af/`: alle zes legendaries af, nog niet in de ROM. Regel in `docs/lessen/CRIES.md`, `docs/concept/cries/README.md` en Stand van zaken.

### [v0.0.1195] - Cries: Salticonda, Harpiary, Mr. Prime, DJ Rotom krijgen eigen cries (19 dec)
- Op de vraag of deze vier (eigen naam, in het blok Regional forms van NAMEN.md) een nieuwe cry krijgen, Jordi: "Ja eigen cries". Vastgelegd in `CLAUDE.md`, `docs/lessen/CRIES.md` en `docs/concept/cries/README.md`.

### [v0.0.1196] - Cries batch 4, ronde 1: midden van NAMEN.md (19 dec)
- Jordi: "we gaan meer cries bouwen, ga ongeveer in het midden verder". Nieuwe batch: Sloshie, Saunowman, Yetitowel, Stinkling, Hoatoxin, Grainglass, Brainglass, Mainglass; script `tools/grounded/fu_cries_batch4.py`, wav's in `docs/concept/cries/batch4/r1/`, luisterpagina https://claude.ai/artifact/VKSWWwZTHN2hsgHX4VvUoC. Per soort eigen klankbron en ritme (sneeuwknerp + koude puf; emmer + stoom + zucht; brul + ho-ho-ho; hese kwaakjes; sis + krakende kras + zuur; glasklopjes + glasharmonica; barst + "?" + "!"; zandhoos + djinn-zwiep). Niet beluisterd, alleen spectrogram. Nog niet in de ROM.

### [v0.0.1197] - Cries: Evolutions of existing Pokémon, ronde 1 (19 dec)
- Jordi: "Tijd om cries te bouwen, ga verder met de nieuwe evolutions van bestaande pokemon". Veertien cries (Hitmongroove, Krassault, Shuppetto, Skinguin, Dundragoon, Alphyena, Bibuilder, Sunova, Krickestro, Solclipse, Lunacrim, Volugo, Batango, Ledinaut) in `docs/concept/cries/evos/r1/`, script `tools/grounded/fu_cries_evos.py`; per soort een eigen klankbron en ritme (overzicht in `docs/concept/cries/README.md`); bandbegrensde zaag/blokgolf (les batch 3). Niet beluisterd, nog niet in de ROM.
- Luisterpagina: https://claude.ai/artifact/3yE5BPTzxAcS7PnjiJgb1s
- `fu_cries_pagina.py` vindt nu ook sprites van namen als "Hitmongroove" (Hitmontop).

### [v0.0.1198] - Cries batch 3, ronde 2 (19 dec)
- Jordi over r1 (letterlijk in `docs/concept/cries/README.md`): gebrom bij Hummlet/Soulibri, Soulibri langer, Picapau/Picaraio qua vorm meer Pikachu/Raichu, Pupoodle cozy schuifelend in de vacht, Purrpillar kruiperiger en viezer, Lanymph lang en meer fairy-cryptid, Bootoo mysterieuzer, hoger en zachter. `docs/concept/cries/batch3/r2/`, script `fu_cries_batch3.py` (`*2()`-functies). Luisterpagina bijgewerkt.

### [v0.0.1199] - Cries Evolutions of existing Pokémon, ronde 2: motief van de voorganger (19 dec)
- Jordi over r1: "volgen ze ook het principe van dat ze uit een evolutie voortkomen? Ze hoeven niet allemaal hetzelfde te zijn, maar bijv Alphyena zou beetje het idee van Poochy -> mighty moeten volgen en krickestro zou zo tof zijn als we de delelewhoop orchestraal en groter en vetter maken bijv".
- Ronde 2 (`docs/concept/cries/evos/r2/`, `fu_cries_evos.py`, `SOORTEN2`): alle veertien volgen nu het ritme en toonverloop van de cry van hun voorganger (gemeten, nagebouwd met eigen klanken, niets geknipt). Krickestro: Kricketunes "de-le-le… whoop" als orkest (strijkers, koper, pauken, bekken). Alphyena: Poochyena-blaf → Mightyena-snauw → gegiechel en whoop. Overzicht per soort in `docs/concept/cries/README.md`; les in `docs/lessen/CRIES.md`. Niet beluisterd, nog niet in de ROM.

### [v0.0.1200] - Cries Evolutions of existing Pokémon, ronde 3: remixen; Sunova en Lunacrim af (19 dec)
- Jordi over r2: o.a. "Sunova is gewoon goed", "Lunacrim versie 1 goed" → `docs/concept/cries/evos/af/`; "Pak het geluid erbij van Kricketune en remix die echt orchestraal"; Hitmongroove "een remix ... van de hitmontop cry maar dan beetje samba achtig en een stuk langer" (alle punten letterlijk in `docs/concept/cries/README.md`).
- Ronde 3 (`evos/r3/`, nieuw script `tools/grounded/fu_cries_evos3.py`): twaalf cries; Hitmongroove, Krassault, Dundragoon, Alphyena, Krickestro, Solclipse en Ledinaut zijn remixen op de echte cry van de voorganger (phase vocoder, toonhoogte, lagen die de gemeten melodie volgen); Shuppetto lager/langer, Skinguin een skiafdaling, Bibuilder volgt Bidoof en Bibarel, Volugo langer glijden, Batango fruitvampier (hap, slurp, gekrijs). Les in `docs/lessen/CRIES.md`. Niet beluisterd, nog niet in de ROM.

### [v0.0.1201] - Cries batch 4, ronde 2: alles behalve Sloshie (19 dec)
- Jordi: "ik vind alleen sloshie goed", met punten per soort (letterlijk in `docs/concept/cries/README.md`). `docs/concept/cries/batch4/r2/` (`fu_cries_batch4.py`, `saunowman2()` t/m `mainglass2()`): Saunowman korte lome "ow" + gloeistenen; Yetitowel hetzelfde naar het extreme; Stinkling korte krgrghhrgh's; Hoatoxin meer gifgebubbel; Grainglass/Brainglass/Mainglass lopend zand dat per fase aanweziger wordt, met kort glasgeluidje, gloeilamp-ting en genie-effecten (Mainglass 3,1 s). Luisterpagina bijgewerkt.

### [v0.0.1202] - Cries batch 3, ronde 3: Picapau, Picaraio, Purrpillar (19 dec)
- Jordi: "purrpillar moet die kreet aan het einde weg, dat moet gewoon viezig gerommel alleen zijn, picapau en raio zijn minder goed, de goede dingen die je deed zijn weg en hoor er nog steeds geen pikachu of raichu in". `docs/concept/cries/batch3/r3/`: spechten terug op de r1-basis met een herkenbaardere Pikachu/Raichu-vorm (medeklinkers + klinkers als filter); Purrpillar alleen gerommel. Les in `docs/lessen/CRIES.md`.

### [v0.0.1203] - Cries batch 4, ronde 3 (19 dec)
- Jordi over r2 (letterlijk in `docs/concept/cries/README.md`). `docs/concept/cries/batch4/r3/` (`saunowman3()` t/m `mainglass3()` in `fu_cries_batch4.py`): Saunowman en Yetitowel gloeistenen langer; Stinkling dunne krgkrg-keelklikjes; Grainglass zand zachter en langer; Brainglass tekenfilm-idee (fluitje omhoog + pling met fonkeltjes); Mainglass zonder djinn-toon, met wervelende magie-belletjes. Les in `docs/lessen/CRIES.md` (geen zaag-"uhhhhuuuh" als hoofdtoon). Luisterpagina bijgewerkt.

### [v0.0.1204] - Cries Evolutions of existing Pokémon, ronde 4; Skinguin af (19 dec)
- Jordi over r3: "Skinguin goed" → `docs/concept/cries/evos/af/`. Overige punten letterlijk in `docs/concept/cries/README.md`.
- Ronde 4 (`evos/r4/`, `tools/grounded/fu_cries_evos4.py`): Hitmongroove met volle batucada, Krassault met doorlopend rupsbandgerol, Shuppetto zakt aan het eind spookachtig snel weg, Dundragoon zonder hoog eindje, Bibuilder met de echte Bidoof/Bibarel na de tikken, Krickestro met een rijker orkest (strijkers in akkoorden, fluiten, klarinetten, hoorns, trompetten), Solclipse langer, Batango vleerhond i.p.v. vogel, Ledinaut met de Ledian-cry als ruggengraat. Alphyena en Volugo (r3) wachten. Niet beluisterd, nog niet in de ROM.

### [v0.0.1205] - Cries batch 3, ronde 4: Picapau en Picaraio gemeten op Pikachu en Raichu (19 dec)
- Jordi: "ben je maar wat aan het doen met picapau en raio of ben je het echt aan het baseren op de chu's?" / "ja dat was het hele idee". r2/r3 kwamen uit het geheugen (anime-stem). `docs/concept/cries/batch3/r4/`: toonverloop gemeten op de echte cries in de repo en in de spechtklank nagebouwd (meting in `docs/concept/cries/README.md`). Les in `docs/lessen/CRIES.md`.

### [v0.0.1206] - Cries batch 4 goedgekeurd (19 dec)
- Jordi: "zet batch 4 naar af". `docs/concept/cries/batch4/af/` = Sloshie (r1), Hoatoxin (r2), Saunowman, Yetitowel, Stinkling, Grainglass, Brainglass, Mainglass (r3). Nog niet in de ROM.

### [v0.0.1207] - Cries batch 3 goedgekeurd (19 dec)
- Jordi: "zet batch 3 naar af". Eindversies in `docs/concept/cries/batch3/af/`: Hummlet, Soulibri, Pupoodle, Lanymph, Bootoo (r2), Purrpillar (r3), Picapau, Picaraio (r4). Nog niet in de ROM.

### [v0.0.1208] - Cries Evolutions of existing Pokémon: tien af, ronde 5 voor de laatste vier (19 dec)
- Jordi over r4: "de rest is goed" → `docs/concept/cries/evos/af/`: Hitmongroove, Krassault, Dundragoon, Solclipse, Batango (r4), Skinguin, Alphyena, Volugo (r3), Sunova (r2), Lunacrim (r1). Nog niet in de ROM.
- Ronde 5 (`evos/r5/`, `tools/grounded/fu_cries_evos5.py`): Krickestro zonder Kricketune zelf, zijn gemeten noten nagespeeld door strijkers en blazers (x1,3); Shuppetto met een veel enger einde (harde afbreuk, achterstevoren aanzwellen, valse drieklank die de diepte in zakt, fluisterlach); Bibuilder bouwt door tot het einde; Ledinaut zonder geratel (fout in `rek()` gerepareerd: gaatjes tussen frames bij sterk uitrekken). Lessen in `docs/lessen/CRIES.md`. Niet beluisterd.

### [v0.0.1209] - Cries batch 5, ronde 1: Globsnail t/m Blobble (19 dec)
- Jordi: "Tijd voor de volgende groep cries". Volgende drie lijnen in NAMEN.md: Globsnail, Clionice, Cryomet, Chiselcub, Mosaguar, Gumfish, Blobble in `docs/concept/cries/batch5/r1/` (script `tools/grounded/fu_cries_batch5.py`; per lijn een motief uit het echte geluid: zingend ijs, jaguar-zaagroep, winegum-boing; beschrijving in `docs/concept/cries/README.md`). Luisterpagina: https://claude.ai/artifact/5H8sVGemM9UkGPPAv1HsoE. Nog niet in de ROM.

### [v0.0.1210] - Cries Evolutions of existing Pokémon: Shuppetto en Bibuilder af, ronde 6 voor Krickestro en Ledinaut (19 dec)
- Jordi over r5: "Krickestro hoor je nog steeds amper een orchestra erin, alsof er geluiden wegvallen? Ledinaut is echt een teringbende, daar moet je opnieuw beginnen, andere 2 goed". Shuppetto en Bibuilder (r5) naar `docs/concept/cries/evos/af/` (twaalf van de veertien af).
- Ronde 6 (`docs/concept/cries/evos/r6/`, `tools/grounded/fu_cries_evos6.py`): een sampler met de echte sc88pro-orkestsamples van de game (strijkers, trompet, hoorn, tuba, fluit, hobo, pizzicato, pauk, bekken, klokkenspel, buisklok) in plaats van zelfgebouwde synthklanken.
  - Krickestro: Kricketunes noten nagespeeld door fluit, hobo, pizzicato en strijkers, hoorns en tuba eronder, whoop op strijkers en trompetten, slot C groot tutti (4,2 s).
  - Ledinaut: helemaal opnieuw; Ledians motief drie keer groeiend met het orkest mee, heroïsch kosmisch slotakkoord (3,7 s).
- Luisterpagina bijgewerkt; les in `docs/lessen/CRIES.md`. Nog niet in de ROM.

### [v0.0.1211] - Cries batch 6, ronde 1: Wagogogon t/m Rowmate (19 dec)
- Jordi: "ga verder met de volgende batch cries, startend bij wagogogon" (snelheid van de geest uit de cry: Wagogogon een roestige kar die te snel gaat met een kinderlijk lachende geest, Hexpress hels en gevaarlijk, het gaat fout, ghouls erbij). Negen soorten (Mate-lijn heel): Wagogogon, Hexpress, Pitaling, Pitaleap, Pitarex, Axolaunch, Pyrowyrm, Sipmate, Rowmate. Script `tools/grounded/fu_cries_batch6.py`, wav's in `docs/concept/cries/batch6/r1/`, uitleg per soort in `docs/concept/cries/README.md`. Luisterpagina https://claude.ai/artifact/1GaMdsd3NtjyP9rWCcnCVi. Niet beluisterd, nog niet in de ROM.

### [v0.0.1212] - Cries Evolutions of existing Pokémon: ronde 7 voor Krickestro en Ledinaut (19 dec)
- Jordi over r6: "ledinaut moet niet zo orkestraal, moet meer heroisch, hoeft ook niet per se een namaak van ledian te zijn. Krickestro bijna goed, doe toch maar het tempo van kricketune aanhouden en dan idd die finish erna".
- Ronde 7 (`docs/concept/cries/evos/r7/`, `tools/grounded/fu_cries_evos7.py`): Krickestro op het tempo van Kricketune, met de whoop en het slot van r6 erna; Ledinaut zonder orkest, als heldenroep (opmaat, sprong, lange noot met vibrato, powerakkoorden, drums, kosmische staart) in drie varianten: A synth-koper, B elektrische gitaar uit de game, C als A met een Ledian-tjirpje vooraf.
- `fu_cries_pagina.py`: varianten op de luisterpagina met `Naam@bestand`. Nog niet in de ROM.

### [v0.0.1213] - Cries batch 5, ronde 2 (19 dec)
- Jordi over r1: Globsnail meer ijsslak (kruipend, slimy, sneeuwvlokken) en Clionice trekt dat door, Cryomet desastreuzer, Chiselcub "alsof zijn cry ook gechiseld wordt", Mosaguar minder twinkly en mozaïek dat klakt terwijl hij loopt, Blobble een "ultieme splashende chagrijnige pudding" die landt. Ronde 2 in `docs/concept/cries/batch5/r2/` (Gumfish r1), `fu_cries_batch5.py`; details in `docs/concept/cries/README.md`. Luisterpagina bijgewerkt. Niet beluisterd; nog niet in de ROM.

### [v0.0.1214] - Cries Evolutions of existing Pokémon: alle veertien af (19 dec)
- Jordi over r7: "Krickestro goed, Ledinaut variant met de gitaar". Krickestro (r7) en Ledinaut (r7-B) naar `docs/concept/cries/evos/af/`; daarmee zijn alle veertien Evolutions of existing Pokémon af. Nog niet in de ROM.

### [v0.0.1215] - Cries batch 6, ronde 2 (19 dec)
- Jordi over r1 (letterlijk in `docs/concept/cries/README.md`). `docs/concept/cries/batch6/r2/` (`wagogogon2()` t/m `rowmate2()` in `fu_cries_batch6.py`): Wagogogon en Hexpress met roest (knarsen, schrapen, doffe klonken) en snelheid (razend ritme, gierende as, rijwind/voorbijrazen), Wagogogon met een luide juichende cartoon-geest; Pitahaya-lijn rauwer draak + fruit/plant (squish, pitjes, rank); Axolaunch sputtert als een sterretje; Pyrowyrm = gillende keukenmeid + harde explosie, niets erna; Rowmate tegen zware stroming in. Sipmate prima (r1). Niet beluisterd, nog niet in de ROM.

### [v0.0.1216] - Cries batch 5, ronde 3 + Scrapstack (19 dec)
- Jordi over r2: "allemaal precies dezelfde kritieken, niks beter", "maak het gewoon beter", "nee voor allemaal" (geen bestaande cries als basis), "een slak is slijmerig, kruiperig", pudding "plakkerig", "en je bent scrapstack vergeten". Ronde 3 in `docs/concept/cries/batch5/r3/` (Gumfish r1): elke soort een eigen stem waar het materiaal zelf in zit, plus Scrapstack (roestige kras-stem, schroot). `fu_cries_batch5.py`; details in `docs/concept/cries/README.md`, les in `docs/lessen/CRIES.md`. Luisterpagina bijgewerkt. Niet beluisterd; nog niet in de ROM.

### [v0.0.1217] - Cries batch 6, ronde 3 (19 dec)
- Jordi over r2 (letterlijk in `docs/concept/cries/README.md`): Pitahaya-lijn goed. `docs/concept/cries/batch6/r3/` (`fu_cries_batch6.py`, `drift()` = roestig driften als wielflens-gil): Wagogogon en Hexpress opnieuw als één helder verloop met een drift-gil, Hexpress zonder de losse lagen; Axolaunch dooft uit i.p.v. afgekapt; Pyrowyrm luider, Rowmate zachter. Niet beluisterd, nog niet in de ROM.

### [v0.0.1218] - Cries regionaal, ronde 1: Dustly-lijn, Harpiary, Mr. Prime, DJ Rotom, Salticonda (19 dec)
- Jordi: "volgende groep cries, begin van achter, vanaf de dustly lijn". Alle zeven regionale soorten met een eigen cry in `docs/concept/cries/regionaal/r1/` (script `tools/grounded/fu_cries_regionaal.py`; evoluties volgen het gemeten motief van Gastly/Haunter/Gengar, Rufflet, Mr. Mime en Silicobra/Sandaconda; DJ Rotom scratcht de echte Rotom-cry). Uitleg per soort in `docs/concept/cries/README.md`. Luisterpagina https://claude.ai/artifact/LqvkWUQqcRmZcRSzZAzYMv. Niet beluisterd, nog niet in de ROM.

### [v0.0.1219] - Cries batch 5, ronde 4 (19 dec)
- Jordi over r3: Cryomet "valse gillende keukenmeid, stap achteruit", Chiselcub te licht (echt in steen hakken), Mosaguar klinkt als kloppen op een deur, Globsnail/Clionice en Blobble nog steeds geen slijmerig gekruip, Scrapstack "een hoop roestig afval dat op een hoop gesmeten wordt". Ronde 4 in `docs/concept/cries/batch5/r4/` (Gumfish r1), `fu_cries_batch5.py`; details in `docs/concept/cries/README.md`. Luisterpagina bijgewerkt. Niet beluisterd; nog niet in de ROM.

### [v0.0.1220] - Cries batch 6: vuurwerk af, Rowmate r4, geluidsproef roestig driften (19 dec)
- Jordi: "Vuurwerk duo is af" → Axolaunch, Pyrowyrm (r3) in `docs/concept/cries/batch6/af/`. Rowmate r4 = r1 voorop met stroming en sleep eronder. Wagogogon/Hexpress gestopt; eerst een geluidsproef "roestige wielen die driften over een roestig spoor" in `batch6/drift_proef/` (A flens-gil, B schuren, C krakende assen, D alles). Niet beluisterd.

### [v0.0.1221] - Cries regionaal: Salticonda af, ronde 2 voor de rest (19 dec)
- Jordi over r1 (letterlijk in `docs/concept/cries/README.md`): Salticonda goed → `docs/concept/cries/regionaal/af/`.
- Ronde 2 (`docs/concept/cries/regionaal/r2/`, `fu_cries_regionaal.py`): Dustly-lijn opnieuw als hemellichamen (klankwolken, whistlers, radio-uitbarstingen, ruimtegalm; Gengas met buisklokken); Harpiary een octaaf lager; Mr. Prime als correcte heer (tik, "ahum", keurige cadans op hobo en strijkers); DJ Rotom een volle live mix met veel meer scratches en een 808-bas. Luisterpagina bijgewerkt, les in `docs/lessen/CRIES.md`. Niet beluisterd, nog niet in de ROM.

### [v0.0.1222] - Cries batch 5, ronde 5 (19 dec)
- Jordi over r4: "Slakken prima", Mosaguar "prima voor nu"; Cryomet "nog veel desastreuzer [...] alsof die heel hard door de lucht vliegt en er geen terugweg is, maar houd de basis", Chiselcub "nog steeds niet genoeg chisel steen geluid", Blobble "nog steeds niet plakkerig, pudding, plop-achtig genoeg". Ronde 5 in `docs/concept/cries/batch5/r5/` (alleen deze drie nieuw), `fu_cries_batch5.py`; details in `docs/concept/cries/README.md`. Luisterpagina bijgewerkt. Niet beluisterd; nog niet in de ROM.

### [v0.0.1223] - Cries batch 6: Rowmate goed, drift-proef 2 (19 dec)
- Jordi: "rowmate ok, b is het meeste driften maar nog niet genoeg, en die percussie klopt niet" / "het driften moet scherper klinken als metaal dat met metaal schuurt". Proef 2 in `docs/concept/cries/batch6/drift_proef2/` (B2–B6, zonder tikkende klonken; B5/B6 = metaal op metaal, `metaalschuur()` in `fu_cries_batch6.py`). Niet beluisterd.

### [v0.0.1224] - Cries batch 6: drift-proef 3 (19 dec)
- Jordi: "het is meer wind dan echt metaal op metaal" / "door dat op en neer gaan". Proef 3 in `docs/concept/cries/batch6/drift_proef3/` (M1–M5): geen zwaaien, bijna geen ruis; getoonde krijs en zoemende rasp. Niet beluisterd.

### [v0.0.1225] - Cries regionaal, ronde 3 (19 dec)
- Jordi over r2 (letterlijk in `docs/concept/cries/README.md`). Ronde 3 (`docs/concept/cries/regionaal/r3/`, `fu_cries_regionaal.py`): Dustly-lijn giftiger en fouter (valse klankwolken, zure zweem, gifbellen, wegzakkende slotjes); Harpiary lager en van staal; Mr. Prime één cry in plaats van een muziekje (A hobo, B Mr. Mimes eigen cry trager); DJ Rotom een nette remix op de tel. Luisterpagina bijgewerkt, lessen in `docs/lessen/CRIES.md`. Niet beluisterd, nog niet in de ROM.

### [v0.0.1226] - Cries batch 5, ronde 6; vier af (19 dec)
- Jordi over r5: "blobble mag korter en nog wat overdrevener, cryomet ietsje korter, chiselcub goed". Ronde 6 in `docs/concept/cries/batch5/r6/`: Cryomet 4,4 s (was 5,3), Blobble korter (1,9 s) en overdrevener. In `docs/concept/cries/batch5/af/`: Globsnail, Clionice, Mosaguar (r4), Chiselcub (r5). Luisterpagina bijgewerkt. Niet beluisterd; nog niet in de ROM.

### [v0.0.1227] - Cries batch 6, ronde 5: Wagogogon en Hexpress met de M2-drift (19 dec)
- Jordi: "2 het beste, werk daar maar mee, de rest klinken als vogels". `docs/concept/cries/batch6/r5/` (`wagogogon5()`, `hexpress5()`): drift en rollen als zoemende rasp van metaaltikjes, geen klonken. Jordi daarna: "nog steeds niet helemaal tevreden, maar ik denk gewoon dat je dit niet kan". Niet beluisterd.

### [v0.0.1228] - Cries batch 5 goedgekeurd (19 dec)
- Jordi: "zet batch 5 naar af". `docs/concept/cries/batch5/af/` = Gumfish (r1), Globsnail, Clionice, Mosaguar, Scrapstack (r4), Chiselcub (r5), Cryomet, Blobble (r6). Nog niet in de ROM.

### [v0.0.1229] - Cries regionaal, ronde 4: Harpiary, Mr. Prime B, DJ Rotom (19 dec)
- Jordi over r3 (letterlijk in `docs/concept/cries/README.md`). Ronde 4 (`docs/concept/cries/regionaal/r4/`): Harpiary als scherpe, sterke roofvogelkreet met staal; Mr. Prime B strakker bijgesneden; DJ Rotom met een doorlopende boom-bap-beat en elke klank op de tel. Dustly-lijn (r3) wacht nog op een reactie. Niet beluisterd, nog niet in de ROM.

### [v0.0.1230] - Cries batch 6, ronde 6: Wagogogon en Hexpress razen voorbij (19 dec)
- Jordi over r5 (letterlijk in `docs/concept/cries/README.md`). `docs/concept/cries/batch6/r6/` (`doppler()`, `wagogogon6()`, `hexpress6()`): één voertuig dat met echte doppler langs je heen raast; Wagogogon met een schaterende geest, Hexpress als dodemansrit. Niet beluisterd.

### [v0.0.1231] - Cries regionaal, ronde 5: Harpiary, Mr. Prime, DJ Rotom (19 dec)
- Jordi over r4 (letterlijk in `docs/concept/cries/README.md`). Ronde 5 (`docs/concept/cries/regionaal/r5/`): Harpiary krijst als Braviary, metallic (A Braviary's cry bewerkt, B eigen klank langs Braviary's gemeten lijn); Mr. Prime B met Mr. Mimes cry langzamer; DJ Rotom remixt vanaf tel 1, 4 s. Niet beluisterd, nog niet in de ROM.

### [v0.0.1232] - Cries batch 6, ronde 7: Wagogogon chaotischer, Hexpress scheurt voorbij (19 dec)
- Jordi over r6 (letterlijk in `docs/concept/cries/README.md`). `docs/concept/cries/batch6/r7/` (`wagogogon7()`, `hexpress7()`): Wagogogon met haperende rasp, willekeurig bonkende planken en slingeren, duidelijker "ha-ha-ha"; Hexpress langer met een hardere climax (dichterbij en sneller langs, luchtstoot bij het passeren). Niet beluisterd.

### [v0.0.1233] - Cries batch 7, ronde 1: Flytron t/m Cosmodome (19 dec)
- Jordi: "tijd voor cries, vanaf rowmate" (de soorten erna). `docs/concept/cries/batch7/r1/` (`tools/grounded/fu_cries_batch7.py`): Flytron, Buzzquito, Impyre, Blasphlamous, Sputnot, Orbiwatch, Cosmodome; evoluties volgen het motief van de voorganger. Jordi: "cosmodome krijgt de langste cry in de game", "hij moet langer dan cetitan": 5,7 s (Cetitan 4,01 s, Cryomet 4,44 s). Luisterpagina https://claude.ai/artifact/FMP5wj4TBqoyHkRL3PE5Ga. Niet beluisterd, nog niet in de ROM.

### [v0.0.1234] - Cries regionaal: Harpiary, Mr. Prime en DJ Rotom af (19 dec)
- Jordi over r5: "harpiary a maar, dj rotom is nu echt heel goed, mr prime ook prima" → `docs/concept/cries/regionaal/af/` (harpiary, mr_prime, dj_rotom; Salticonda stond er al). Dustly-lijn (r3) wacht nog. Nog niet in de ROM.

### [v0.0.1235] - Cries batch 6, ronde 8 (19 dec)
- Jordi: "ik hoor het gegrind van het metaal niet goed genoeg bij wagogogon, hexpress mag 3,5 sec duren". `docs/concept/cries/batch6/r8/`: Wagogogon met het metaalgegrind naar voren (twee grindende wielen, bonken en rommel zachter); Hexpress 3,5 s met een minder zachte aanloop. Niet beluisterd.

### [v0.0.1236] - Cries batch 6 goedgekeurd (19 dec)
- Jordi: "zet batch 6 naar af". `docs/concept/cries/batch6/af/` = Wagogogon, Hexpress (r8), Pitaling, Pitaleap, Pitarex (r2), Axolaunch, Pyrowyrm (r3), Sipmate (r1), Rowmate (r4). Nog niet in de ROM.

### [v0.0.1237] - Cries regionaal: Dustly-lijn af, alle zeven af (19 dec)
- Jordi: "dustly lijn is goed, zet naar af" → Dustly, Hauntflare, Gengas (r3) in `docs/concept/cries/regionaal/af/`. Daarmee zijn alle zeven regionale cries af (met Salticonda, Harpiary, Mr. Prime, DJ Rotom). Nog niet in de ROM.

### [v0.0.1238] - Cries batch 7, ronde 2 (19 dec)
- Jordi over r1 (letterlijk in `docs/concept/cries/README.md`). `docs/concept/cries/batch7/r2/` (`flytron2()` t/m `cosmodome2()` in `fu_cries_batch7.py`): Flytron niet meer afgekapt, Buzzquito echt muggengezoem, Impyre als vuurduiveltje (duivelse snik-lach + vuur), Blasphlamous kwaad zonder lach met luid vuur, Cosmodome als zwerm zendende Sputnots (5,2 s). Sputnot/Orbiwatch r1. Niet beluisterd.

### [v0.0.1239] - Cries batch 8, ronde 1: Stellet t/m Kudoro (19 dec)
- Jordi: "volgende groep cries, vanaf stellet". `docs/concept/cries/batch8/r1/` (`tools/grounded/fu_cries_batch8.py`): Stellet, Supernyx, Singulord, Capybarrel, Capykart, Huacasa, Hornlet, Impalar, Kudoro (negen, zodat de impala-lijn heel blijft). Per lijn een motief uit de inspiratie (ster → supernova → zwart gat; capibara-klikspinnen; pututu-schelphoorn; dikdik-zikfluit → impala-snuifgrom → kudu-blaf + kudu-hoorn). Luisterpagina https://claude.ai/artifact/RAQuDKJ9XXfPasgX71SBt8. Niet beluisterd, nog niet in de ROM.

### [v0.0.1240] - Cries batch 7, ronde 3 (19 dec)
- Jordi over r2 (letterlijk in `docs/concept/cries/README.md`): Flytron goed. `docs/concept/cries/batch7/r3/` (`buzzquito3()` t/m `cosmodome3()`): Buzzquito als robotmug, Impyre geniepig, Blasphlamous duivelser (drie stemmen met tritonus), Cosmodome netjes en dan rogue (tot 24 zenders, 5,6 s). Niet beluisterd.

### [v0.0.1241] - Cries batch 7, ronde 4 (19 dec)
- Jordi over r3 (letterlijk in `docs/concept/cries/README.md`). `docs/concept/cries/batch7/r4/` (`buzzquito4()`, `blasphlamous4()`, `cosmodome4()`): Buzzquito als "bzzzzt" langs je oor, Blasphlamous met hellevuur en donkere galm, Cosmodome chaotisch met geluiden die er niet horen (5,1 s). Flytron r2, Impyre r3, Sputnot/Orbiwatch r1. Niet beluisterd.

### [v0.0.1242] - Cries batch 8, ronde 2 (19 dec)
- Jordi over r1 (letterlijk in `docs/concept/cries/README.md`). `docs/concept/cries/batch8/r2/` (`*2()` in `fu_cries_batch8.py`): Stellet-lijn opnieuw als creepy ruimtedraak (keelrochel, valse akkoorden, haperende krijs, shepard-toon); Capybarrel rolt hulpeloos weg; Capykart: vallende blokjes en mushroom-boost; Huacasa: 3,4 s huayno met onze eigen zampoña's, charango en bombo; Impalar en Kudoro als echte keelgrommen en koedoeblaffen. Hornlet = r1. Niet beluisterd.

### [v0.0.1243] - Cries batch 7, ronde 5 (19 dec)
- Jordi over r4 (letterlijk in `docs/concept/cries/README.md`). `docs/concept/cries/batch7/r5/` (`buzzquito5()`, `cosmodome5()`): Buzzquito als echte mug (dunne fluittoon die langs je oor vliegt), Cosmodome luider en chaotischer (5,2 s). Niet beluisterd.

### [v0.0.1244] - Cries batch 9, ronde 1: Missingraph. t/m Glyptitan (19 dec)
- Jordi: "begin met de laatste cry ronde, missingraph. tot glyptitan"; tijdens het werk: "pecklith en terroraxe mogen echt krijsen", "de missingraph. lijn moeten allemaal echt heel glitchy klinken". `docs/concept/cries/batch9/r1/` (`tools/grounded/fu_cries_batch9.py`): Missingraph., Errorlog, Malhydra (gecorrumpeerde GBA-stem: hangen, toonsprongen, achterstevoren, uitvallers; lach die zich kopieert en crasht), Guaraneye, Guarangle (krakende liaan als stem + ogen die opengaan), Pecklith, Terroraxe (harde seriema-krijs + stenen bijlsnavel), Glyptot, Glyptitan (gordeldier-snuffelen en knorren, hol schild). Luisterpagina https://claude.ai/artifact/XFLGvRRnyDqHudbVyvNrK7. Niet beluisterd, nog niet in de ROM. Hiermee heeft elke soort uit NAMEN.md een eerste cry.

### [v0.0.1245] - Cries batch 7, ronde 6 (19 dec)
- Jordi over r5: Cosmodome "ietsje zachter [...] verder perfect", Buzzquito "net niet irritant mug genoeg qua toon". `docs/concept/cries/batch7/r6/` (`buzzquito6()`, `cosmodome6()`): Buzzquito hoger en schriller, Cosmodome = r5 ±20% zachter. Niet beluisterd.

### [v0.0.1246] - Cries batch 8, ronde 3 (19 dec)
- Jordi over r2 (letterlijk in `docs/concept/cries/README.md`). `docs/concept/cries/batch8/r3/` (`*3()` in `fu_cries_batch8.py`): ster-lijn episch en razendsnel (zware laag, doppler-passage, lichtstreep); Capykart met een tweetakt-kartmotortje dat blipt, boost krijgt, schakelt en wegrijdt; Huacasa met meer quena/zampoña; Impalar een octaaf lichter. Niet beluisterd.

### [v0.0.1247] - Cries batch 7: Flytron en Cosmodome af, Buzzquito ronde 7 (19 dec)
- Jordi: "cosmodome goed" (en eerder "flytron goed") → `docs/concept/cries/batch7/af/` (Flytron r2, Cosmodome r6). Buzzquito "nog steeds niet muggengezoem, misschien moet die iets langer": `batch7/r7/` A (klank r6) en B (zoemeriger), allebei ±2,3 s zeuren vóór de steek. Niet beluisterd, nog niet in de ROM.

### [v0.0.1248] - Cries batch 9, ronde 2 (19 dec)
- Jordi over r1 (letterlijk in `docs/concept/cries/README.md`). **Af (`docs/concept/cries/batch9/af/`):** Guaraneye, Guarangle, Pecklith, Glyptot, Glyptitan. `docs/concept/cries/batch9/r2/` (`*2()` in `fu_cries_batch9.py`): de hele Missingraph.-lijn opnieuw uit computergeluiden (stappenmotor van het diskettestation als stem, harde schijf, modem, pc-speaker, BIOS-foutcode, met de corruptie erdoorheen); Terroraxe krijst nu echt (A naar het verloop van Archeops' krijs, B drie krijsen). Niet beluisterd.

### [v0.0.1249] - Cries batch 7: Buzzquito ronde 8 (19 dec)
- Jordi: "B, nu mag je die iets elektrischer maken en dan zijn we er". `docs/concept/cries/batch7/r8/` (`buzzquito8()`): r7 B met lichte elektrische brom, hoogspanning en vonkjes eronder. Niet beluisterd.

### [v0.0.1250] - Cries batch 8, ronde 4 (19 dec)
- Jordi over r3 (letterlijk in `docs/concept/cries/README.md`); Impalar r3 goed. `docs/concept/cries/batch8/r4/` (`*4()` in `fu_cries_batch8.py`): ster-lijn zonder zoete klanken, door metalige kamfilters en ringmodulatie; Capykart met een fysiek opgebouwd motortje en backfires; Huacasa met steendreunen, stenen klakken en gruis. Niet beluisterd.

### [v0.0.1251] - Cries batch 7 goedgekeurd (19 dec)
- Jordi: "Batch 7 naar af". `docs/concept/cries/batch7/af/` = Flytron (r2), Buzzquito (r8), Impyre (r3), Blasphlamous (r4), Sputnot, Orbiwatch (r1), Cosmodome (r6, langste cry van de game). Nog niet in de ROM.

### [v0.0.1252] - Cries batch 9, ronde 3: Terroraxe (19 dec)
- Jordi over r2 (letterlijk in `docs/concept/cries/README.md`). `docs/concept/cries/batch9/r3/` (`terroraxe3()`): Terroraxe met de krijs van Moltres (A) of Ho-Oh (B) als basis, lager, korter en droog (geen legendary), stenen bijlsnavel. Missingraph.-lijn: eerst een referentie aan Jordi gevraagd. Niet beluisterd.

### [v0.0.1253] - Cries batch 8: acht af, Singulord ronde 5 (19 dec)
- Jordi: "stellet lijn goed, singulord mag nog terugkomen aan het eind, alsof die door zwarte gaten heen reist zelf, de rest goed". `docs/concept/cries/batch8/af/` = Stellet, Supernyx, Capykart, Huacasa (r4), Capybarrel, Kudoro (r2), Hornlet (r1), Impalar (r3). Singulord r5 (`batch8/r5/`): verdwijnt, wordt door een wormgat ingezogen en raast er opnieuw uit, 4,7 s (< Cosmodome). Niet beluisterd, nog niet in de ROM.

### [v0.0.1254] - Cries batch 9, ronde 4: Missingraph.-lijn en Terroraxe (19 dec)
- Jordi over r3 (letterlijk in `docs/concept/cries/README.md`): geen cries overnemen; Missingraph. = elektrisch vastslaande computer, evoluties virusachtiger en creepy (trojan). `docs/concept/cries/batch9/r4/` (`*4()` in `fu_cries_batch9.py`): Missingraph. slaat vast in een brommende, knetterende lus; Errorlog: de lus gaat vanzelf lachen; Malhydra neemt alles over en valt dan in één klap weg. Terroraxe: eigen ruwe krijs, gemeten even ruw als Moltres/Ho-Oh (A één lange krijs, B drie). Les over Terroraxe in `docs/lessen/CRIES.md` gecorrigeerd. Niet beluisterd.

### [v0.0.1253] - Cries batch 8: Singulord ronde 6 (19 dec)
- Jordi: "het mag nog iets meer klinken als het king crimson geluidseffect uit jojos bizarre adventure", "dat wormgat geluid is tof maar het mag nog net iets meer". `docs/concept/cries/batch8/r6/singulord.wav` (`singulord6()`): wormgat van r5 + tijdsprong (omgekeerde galm, flanger, bandvertraging, harde knip), stilte, terugkeer; 5,05 s (< Cosmodome). Effect uit het geheugen, niet gemeten; niet beluisterd.

### [v0.0.1254] - Cries batch 8: Singulord ronde 7 (19 dec)
- Jordi: "hij mag korter, maar het zijn vooral meer poefjes nu, maar ze mogen korter en meer impact hebben". `docs/concept/cries/batch8/r7/singulord.wav` (`singulord7()`): wormgat, tijdsprong en terugkeer kort, elk met een harde inslag; 4,3 s. Niet beluisterd.

### [v0.0.1255] - Cries batch 9, ronde 5: Missingraph.-lijn; Terroraxe af (19 dec)
- Jordi over r4 (letterlijk in `docs/concept/cries/README.md`). **Af:** Terroraxe (r4-A). `docs/concept/cries/batch9/r5/` (`*5()` in `fu_cries_batch9.py`): Missingraph. en Errorlog geordend i.p.v. willekeurig (vaste ritmes, één verloop); Malhydra houdt zijn r4-begin en blijft daarna crashen tot het eind (lussen stapelen, zakken, in één klap weg). Niet beluisterd.

### [v0.0.1256] - Cries batch 8: Singulord ronde 8 (19 dec)
- Jordi: "je doet steeds meer dreunen, maar het moeten er niet meer worden, de impact moet groter", "ja en meer bas ertussen", "alsof je een zwart gat in vliegt en dan weer uit". `docs/concept/cries/batch8/r8/singulord.wav` (`singulord8b()`): erin (alles vertraagt en duikt, bas zwelt aan, harde knip), één klap, eruit (toon schiet omhoog, raast weg), doorlopende bas; 4,5 s. Niet beluisterd.

### [v0.0.1257] - Cries batch 8: Singulord ronde 9 (19 dec)
- Jordi: "de impact moet in en uit met diepe bas ertussen". `docs/concept/cries/batch8/r9/singulord.wav` (`singulord9()`): klap erin, diepe bas in het gat, klap eruit; 4,5 s. Niet beluisterd.

### [v0.0.1258] - Cries batch 9, ronde 6: Errorlog (19 dec)
- Jordi over r5 (letterlijk in `docs/concept/cries/README.md`). `docs/concept/cries/batch9/r6/` (`errorlog6()`): de crash loopt door tot het eind, de lach zit erin als sprongen omlaag van de vastgeslagen lus. Missingraph. en Malhydra blijven r5. Niet beluisterd.

### [v0.0.1258] - Cries batch 8: Singulord ronde 10 (19 dec)
- Jordi: "KLAP IN / BASSSSS / KLAP UIT", "nu doe je dreun, dreun klap in, dreun dreun". `docs/concept/cries/batch8/r10/singulord.wav` (`singulord10b()`): passage zonder zware laag, droge klap in, luide bas van 50 Hz met boventonen, droge klap uit; 3,2 s. Niet beluisterd.

### [v0.0.1259] - Cries batch 9 af (19 dec)
- Jordi: "niet wat ik bedoel maar heb voor nu geen betere suggesties, commit maar". `docs/concept/cries/batch9/af/`: Missingraph. (r5), Errorlog (r6), Malhydra (r5), Terroraxe (r4-A) en de vijf uit r1. Missingraph.-lijn voorlopig (later opnieuw als Jordi een betere richting heeft). Nog niet in de ROM.

### [v0.0.1260] - Cries batch 8: Singulord ronde 11 (19 dec)
- Jordi: "klap 1 [...] zodra dat intro stuk klaar is" (intro goed), "dan bas en klap uit is het einde". `docs/concept/cries/batch8/r11/singulord.wav`: intro uit r10, klap in op 1,9 s, bas, klap uit als einde; 3,3 s. Niet beluisterd.

### [v0.0.1261] - Cries batch 8: Singulord ronde 12 (19 dec)
- Jordi: "nu is de klap in en klap uit helemaal weg". `docs/concept/cries/batch8/r12/singulord.wav`: grote klappen (krak + middengebied, geen sub), bas zachter en inhoudend rond de klappen; 3,5 s. Niet beluisterd.

### [v0.0.1262] - Cries batch 8: Singulord ronde 13 (19 dec)
- Jordi: "pak ronde 5 erbij, daar heb je een dreun waar je in gaat, maar dan een paar kleine dreuntjes tussendoor, daar moet je met bas in blijven en dan dezelfde dreun eruit, en dan allebei iets harder". `docs/concept/cries/batch8/r13/singulord.wav` (`singulord13()`, gebouwd uit de r5-wav zelf): r5 tot en met de dreun erin (×1,35), de kleine dreuntjes van r5 met bas eronder, dezelfde dreun eruit (×1,35); 4,05 s. Niet beluisterd.

### [v0.0.1263] - Cries batch 8: Singulord ronde 14 (19 dec)
- Jordi over r13: "de dreun zit tussen 1 en 2 seconden in, daarna komen er nog allemaal kleine dreunen" (r13 had de verkeerde dreun gepakt). `docs/concept/cries/batch8/r14/singulord.wav` (`singulord14()`, uit de r5-wav): dreun erin = r5 1,15–1,9 s (×1,35), de kleine dreunen van r5 tot 3,6 s met bas eronder, dezelfde dreun eruit (×1,35); einddreun en stilte van r5 weg; 4,25 s. Niet beluisterd.

### [v0.0.1264] - Cries batch 8: Singulord ronde 15 (19 dec)
- Jordi over r14: "nee geen kleine dreunen godverdomme", "in en uit". `docs/concept/cries/batch8/r15/singulord.wav` (`singulord15()`, uit de r5-wav): r5 tot 1,9 s met de dreun erin (×1,35), daarna alleen bas, dezelfde dreun eruit (×1,35, piek 3,0 s); 3,45 s. Niet beluisterd.

### [v0.0.1265] - Cries batch 8: Singulord ronde 16 (19 dec)
- Jordi over r15: "prima, maar je kapt hem nu te vroeg af en die eind dreun is raar". `docs/concept/cries/batch8/r16/singulord.wav` (`singulord16()`): als r15, maar de dreun eruit is r5 1,15–2,6 s (met zijn hele uitklink, lange fade) en de bas klinkt mee uit; 4,25 s. Niet beluisterd.

### [v0.0.1266] - Cries batch 8: Singulord ronde 17 (19 dec)
- Jordi over r16: "die moet juist gespiegeld klinken, niet precies hetzelfde zijn", "want je gaat dus uit het zwarte gat en niet nogmaals erin". `docs/concept/cries/batch8/r17/singulord.wav` (`singulord17()`): als r16, maar de dreun eruit is de dreun erin achterstevoren (zwelt aan naar de klap op ±3,5 s), bas loopt mee tot de klap; 3,95 s. Niet beluisterd.

### [v0.0.1267] - Cries batch 8: Singulord ronde 18 (19 dec)
- Jordi over r17: "ja maar je kapt hem nu net te vroeg af". `docs/concept/cries/batch8/r18/singulord.wav` (`singulord18()`): als r17 tot en met de klap eruit; daarna een uitklink (laag deel van de dreun + bas, tot ±4,4 s) i.p.v. de fade van 0,2 s; 4,7 s (< Cosmodome). Niet beluisterd.

### [v0.0.1268] - Cries batch 8: Singulord ronde 19 (19 dec)
- Jordi over r18: "ok bijna perfect, de bas die is nu nog net te consistent, die vertraagt en komt heel kort stil te staan, voordat die weer versnelt en je het zwart gat uit gaat". `docs/concept/cries/batch8/r19/singulord.wav` (`singulord19()`, nieuwe `bas_varispeed()`): als r18, maar de bas remt af (50 → 15 Hz, golving mee), staat ±0,15 s stil en versnelt tot 85 Hz bij de klap eruit; 4,7 s. Niet beluisterd.

### [v0.0.1269] - Cries batch 8: Singulord ronde 20 (19 dec)
- Jordi over r19: "nu zwakt de bas te snel af, vrijwel meteen". `docs/concept/cries/batch8/r20/singulord.wav` (`singulord20()`): als r19, maar de bas blijft vol tot vlak voor de stilstand, remt geleidelijk af (50 → 22 Hz), staat rond 2,75 s ±0,1 s stil en versnelt dan tot de klap; 4,7 s. Niet beluisterd.

### [v0.0.1270] - Cries batch 8: Singulord ronde 21 (19 dec)
- Jordi over r20: "nu klopt het einde weer niet meer". `docs/concept/cries/batch8/r21/singulord.wav` (`singulord21b()`): bas remt af en staat kort stil als in r20, versnelt terug naar 50 Hz (niet meer door tot 85 Hz); vanaf 3,25–3,35 s overvloeien in de r18-wav, dus klap eruit en uitklink zijn letterlijk r18; 4,7 s. Niet beluisterd.

### [v0.0.1271] - Cries batch 8 af: Singulord (19 dec)
- Jordi over r21: "prima, nog niet perfect, maar dit duurde veel te lang". `docs/concept/cries/batch8/af/singulord.wav` = r21. Daarmee is batch 8 (Stellet t/m Kudoro) helemaal af. Nog niet in de ROM.

### [v0.0.1272] - Alle cries af (19 dec)
- Jordi: "alle cries af". Elke soort heeft een goedgekeurde cry in `docs/concept/cries/*/af/`; nog niet in de ROM. TODO, README en Stand van zaken bijgewerkt; volgende stap volgens Jordi's volgorde: ruggen.

### [v0.0.1273] - Ruggen: eerste test werkbank, prompts Cuyby en Tillegs verbeterd (19 dec)
- Eerste vier Gemini-ruggen via de werkbank (Curiqui, Cuyby, Cuychu, Tillegs): plakken en uitlezen werkt.
- Cuyby (Jordi: "oren kloppen niet"): de prompt noemde "two small round pink ears"; de front heeft twee kleine oortjes dicht bij elkaar bovenop, één zwart en één oranjebruin, met roze binnenkant. Prompt + AVOID aangepast.
- Tillegs (Jordi: "hoofd klopt niet?"): de prompt kwam uit de SPEC (vleugels als deken, groot hoofd) in plaats van uit de front (kleine ronde beige kop met één groot omringd oog, vleugels hoog in een V). Prompt + AVOID aangepast.

### [v0.0.1274] - Werkbank: af verdwijnt uit de lijst; knippen mag bij alle ruggen (19 dec)
- Jordi: "kun je zorgen dat zodra ik iets op af zet dat ze weggehaald worden uit de werkbank voor het overzicht?" Soorten op "af" staan niet meer in de batches, wel onder de nieuwe tab Af (terugzetten kan daar).
- Jordi: "Anders mag je die gewoon bij knippen he, dat geldt voor alle rugsprites". In `graphics_proef/OVERDRACHT.md` (stap 5).

### [v0.0.1275] - Ruggen: eerder goedgekeurde eruit, prompts Cuyby en Princadee (19 dec)
- Jordi: "Zapacha hadden we al af toch? Sunperor had ik die ook niet eerder gedaan?" Klopt: Zapacha-rug af sinds v0.0.528 (`viscacha/rug/af/`), Sunperor-, Gumfish- en Hexpress-rug goedgekeurd als kandidaat (v0.0.946–950, `graphics_proef/kandidaat/`; Jordi toen: "dit is beide prima"). Alle vier uit de werkbank (GOEDGEKEURD in `maak_data.py`); de melding in v0.0.1151 dat ze niet goedgekeurd waren was fout.
- Op af gezet door Jordi: Curiqui, Cuychu, Harvestilt, Kiskiddo, Tillegs.
- Cuyby (Jordi: "Hij is een heel ander dier geworden, kijk de lichaamsvorm"): prompt nu "perfectly round ball ... no visible neck and no visible legs", fringe als rokje; AVOID hamster-/cavialijf.
- Princadee (Jordi: "de vleugel komt niet uit het lichaam op een goede manier, je ziet nu de binnenkant en dat zou niet horen"): prompt: de opgeheven vleugel groeit uit de schouder en we zien de buitenkant; AVOID binnenkant, vleugel op de verkeerde plek.
- Eigen controle Harvestilt: de gekozen rug heeft 6 poten (front 8); voorgelegd aan Jordi.

### [v0.0.1276] - Harvestilt: 6 poten (19 dec)
- Jordi: "Harvestilt heeft in beide sprites 6 poten". Klopt: `hooiwagen/af/harvestilt.png` heeft 6 poten; mijn melding (v0.0.1275) kwam uit de verouderde SPEC-regel over 8 poten. Rug blijft af. SPEC kreeg bovenaan de poten-regels de stand; rugprompt batch 17 naar zes poten.

### [v0.0.1277] - Ruggen: Picapau en Picaraio gecontroleerd (19 dec)
- Picapau (Jordi: "klopt die wel biologisch gezien? ... Vooral verbinding nek en lichaam"): nek klopt (ronde vogel zonder zichtbare nek, zoals de front; kop een kwartslag gedraaid is voor vogels niets). Wel fout: de staart wijst naar rechts, dezelfde kant als de blik; van achteren hoort hij naar de kijker/linksonder te wijzen. Prompt aangepast (staart naar linksonder, AVOID staart naar rechts); keuze bij Jordi.
- Picaraio (Jordi: "de kuif klopt niet"): de prompt zei "crest of curved tufts", de front heeft een korte stekelige kuif van een paar scherpe punten rechtop. Prompt + AVOID (lange gebogen plukken/sprieten) aangepast. Stippen op de vleugelrug: logisch (witte stippen op de bovenkant van de vleugel, zoals bij spechten); voorstel houden.

### [v0.0.1278] - Ruggen: Princadee-vleugel bruin, Picaraio kop van de front (19 dec)
- Princadee (Jordi: "de vleugel aan de buitenkant is bruin zoals de rug, probeer dat nog eenmaal"): prompt noemt nu de buitenkant van de opgeheven vleugel donkerbruin zoals de rug (banden zitten aan de binnenkant); AVOID gekleurde banden op die vleugel.
- Picaraio (Jordi: "kan jij dat niet fixen door de hoofdvorm te spiegelen ... en die erop te plakken?"): `graphics_proef/rug_werk/picaraio/kop_plakken.py`: Gemini-rug natief 63×63 (pitch 16, zelfde schaal als de front), oude kop en kuif weg, kop van de front (x 9–27, y 1–19, zonder staartkoord) gespiegeld erop (verschuiving −6, +9). Resultaat in de werkbank onder "Verwerkt door Claude".

### [v0.0.1279] - Ruggen: nieuwe Picaraio-prompt, Purrpillar geknipt
- Picaraio (batch_03): kuif opnieuw beschreven zoals op de front: één hoge, smalle, donker roestbruine kuif recht omhoog vanaf het voorhoofd boven de snavel, met één punt. AVOID: losse stekels op de kruin, kuif achter op de kop, korte kuif. Het geplakte gespiegelde hoofd is afgekeurd en uit de werkbank gehaald.
- Purrpillar: Gemini-resultaat omgezet (natief 63×63) en geknipt tot 52 en 46 rijen (rug_werk/purrpillar/); ook geknipt vult hij het kader nog (±61 breed), beide versies in de werkbank.

### [v0.0.1280] - Ruggen: Picaraio-kuif geplakt, vijf prompts verbeterd
- Picaraio: kuif van de front gespiegeld en op het nieuwe Gemini-resultaat geplakt (rug_werk/picaraio/kuif_plakken.py, kuif_52_13.png); de oude kuif is weg, de kop-omlijning onder de kuif loopt nu over in kuifkleur zoals op de front.
- Purrpillar: Jordi koos de versie die het meest geknipt is (46 rijen, gekozen_knip46.png); in de werkbank op af.
- Prompts: Bootoo (kop maar een klein beetje gedraaid, vooral achterkant van de kop), Clionice (staartvin aan het linkeruiteinde, tegenover de kop), Cryomet (compositie als de front, gespiegeld: rotsblok groot rechtsonder, staart naar linksboven), Princadee (vleugel vast hoog op de linkerschouder, rug loopt door in de vleugel), Pupoodle (twee korte rechtopstaande voelsprieten, alleen de punten iets naar buiten).

### [v0.0.1281] - Picaraio: voelsprieten
- Correctie: met "voelsprieten" bedoelt Jordi de twee dunne zwarte lijnen die op de front van de kop naar achteren buigen en in een krulletje eindigen (geen kuif, geen staart). De geplakte kuif van v0.0.1280 is teruggedraaid.
- Prompt (batch_03): de voelsprieten erin; ze staan niet meer bij AVOID (daar nu: sprieten ontbreken, dik/gekleurd, recht omhoog).
- Ook de voelsprieten van de front gespiegeld en op het tweede Gemini-resultaat geplakt (rug_werk/picaraio/sprieten_plakken.py, sprieten_54_18.png), als alternatief in de werkbank.

### [v0.0.1282] - Ruggen: 30 af, alles in één map
- De 18 soorten die Jordi in de werkbank op af zette omgezet naar 64×64 in het frontpalet, onderkant y 63: Blobble, Chiselcub, Curiqui, Cuyby, Cuychu, Globsnail, Harvestilt, Hummlet, Kiskiddo, Lanymph, Mosaguar, Picapau, Pitaling, Purrpillar (46 rijen), Scrapstack, Soulibri, Tillegs, Wagogogon (`graphics_proef/rug_af/`, script `bouw.py`, Gemini-bronnen in `gemini/`).
- De 12 eerder goedgekeurde ruggen (batch 01, Zapacha, Sunperor, Gumfish, Hexpress) als kopie in dezelfde map; samen 30. README in `rug_af/`; OVERDRACHT en Stand van zaken bijgewerkt.

### [v0.0.1283] - Sunperor-rug afgeknipt
- Jordi: "je moet deze wel afknippen ongeveer halverwege het lichaam". `rug_af/sunperor.png` = sunperor_rug_v2 tot en met rij 49 (midden van het lijf), onderkant op y 63. Ongeknipt en een knip tot en met rij 52 in `rug_af/varianten/`.
- Analyse ruggen bijgesteld na Jordi: Mamallpa is niet dun, regional forms was speculatie, Scrapstack heeft juist veel kleine onderdelen (en het oog verdween netjes).

### [v0.0.1284] - Open rugprompts gecontroleerd
- Jordi: "controleer de openstaande rugprompts tijdens de pauze". Alle 107 open prompts (batch 02–18) naast de front gecontroleerd; 61 aangepast in Body plan/AVOID (ontbrekende onderdelen zoals de vlammenhaar van Blasphlamous, de snor van Krickestro, het vlies van Stellet; kleuren zoals Pyrowyrm en Stinkling; aantallen zoals Capybarrel; AVOID-punten die op de front staan, zoals de neus van Sipmate, de armstompjes van Sloshie, de vleugel van Stellet; eenzijdige onderdelen met een vaste kant). Pupoodle: sprieten crème met grijsbeige binnenkant.
- Kantregel: spiegelen (front links → rug rechts), vastgelegd in `docs/lessen/GEMINI.md`. Open vragen voor Jordi in `graphics_proef/OVERDRACHT.md` (Hitmongroove, Hitmonlee, Princadee e.a.). Werkbank bijgewerkt.

### [v0.0.1285] - Rugprompts Hitmongroove en Hitmonlee (regional): rustige pose
- Jordi koos "Rustige pose". Body plan van beide rugprompts beschrijft nu alleen een rechtop gehurkte houding van achteren (zoals de Gen 3 Hitmonlee-rug), zonder handstand/omhaal; AVOID verbiedt nu handstand/ondersteboven resp. omhaal/hoog geheven been i.p.v. rechtop staan. Werkbank bijgewerkt (versie 1797684178-59da).

### [v0.0.1286] - Ruggen: Clionice, Cryomet, Pitarex af; knipvoorstellen en vier prompts
- Werkbank-af omgezet naar `graphics_proef/rug_af/` (Gemini-beeld in `gemini/`, natief in `nat/`, `bouw.py`): Clionice, Cryomet, Pitarex. Nu 33 ruggen af.
- Bootoo, Pitaleap, Pyrowyrm ("stukje onderkant knippen"): twee knipversies per soort als claude-beeld in de werkbank (Bootoo/Pyrowyrm 52 en 46 rijen, Pitaleap 44 en 38 rijen).
- Prompts aangepast op Jordi's notities: Princadee met beide vleugels gevouwen ("pose met de vleugel niet gespreid") en het oog zoals op de front (zwart in het zwarte masker, één wit glimpje, geen wit oogwit/rood oog); Pupoodle zonder konijnenoren (vergelijking "like a rabbit's ears" weg, korte insectenvoelers); Axolaunch: vuurpijl is het grootste deel, lijf een dunne band eromheen; Picaraio: staartkoord één open lijn vanaf het lijf naar de bliksem, geen gesloten ring. Werkbank bijgewerkt (versie 1797685097-9d2d).
- Picaraio heeft geen kuif (Jordi: "echt nog nooit gehad"); het bruine puntje naast de kop op de front is de achterste vleugel. Kuif uit de rugprompt, AVOID "a crest, tuft or spike of feathers on the head". Werkbank versie 1797685232-5a71.

### [v0.0.1287] - Ruggen: 8 erbij (41 af), witfout in bouw.py hersteld, prompts Rowmate en Buzzquito
- Omgezet naar `graphics_proef/rug_af/`: Princadee, Flytron, Impyre, Sipmate (werkbank-af); Bootoo (46 rijen), Pitaleap (38), Pyrowyrm (46) volgens Jordi's keuze; Blasphlamous geknipt halverwege de staartvlam (Jordi: "verder goed"). Werkbankstatus van Bootoo/Pitaleap/Pyrowyrm op af gezet, Blasphlamous-knip als claude-beeld erbij.
- Bootoo: de kruinlijn viel half weg (Jordi), omdat Gemini de kruin op de beeldrand zette; een grijze lijnrij erboven gezet.
- Fout gevonden in `rug_af/bouw.py`: alle wit > 225 telde als achtergrond, ingesloten witte vlakken > 8 px werden transparant. Daardoor waren lijfdelen weggevallen bij Purrpillar, Lanymph, Globsnail, Curiqui, Soulibri en Cryomet. Nu alleen zuiver wit (min > 251) als achtergrond, Globsnail houdt ingesloten wit (glimlicht). Alle werkbankruggen opnieuw gebouwd; de rest veranderde niet of nauwelijks.
- Prompts: Rowmate (alles van de kijker af, boot én figuurtje naar rechtsboven, figuurtje achterin, twee rietjes per hand zoals op de front); Buzzquito (naald onder het vizier, vier vleugels dicht bij elkaar omhoog naar linksboven zoals op de front). Werkbank versie 1797685467-0a72.

### [v0.0.1288] - Ruggen: Picaraio en Pupoodle af (43)
- Picaraio eindelijk goed (Jordi: "ok picaraio is nu eindelijk goed, alleen moet afgeknipt worden tot halverwege het donderschokje, dat betekent dat elke sprite mogelijk is, zolang we maar voldoende itereren"): geknipt na rij 52 van het natieve raster (bliksem geel y 48–56), geknipte versie als claude-beeld in de werkbank. Pupoodle (zonder konijnenoren) af. Beide in `graphics_proef/rug_af/`; 43 ruggen af.

### [v0.0.1289] - Ruggen: 51 af, Rowmate gerepareerd, Sputnot-prompt, lessen
- Omgezet naar `graphics_proef/rug_af/`: Axolaunch, Buzzquito, Gnomad, Gnomini, Gnometrotter (gras, ijs, rots). Picaraio en Blasphlamous (geknipt) in de werkbank op af gezet (Jordi: "goed geknipt").
- Rowmate (Jordi: "als je het rietje weg kan halen in de hoofd van de kano is die goed imo, plus het oog moet zwart buitenkant wit pupil"): rietje in de herbrand weg, oog omgedraaid; met de hand op de 64×64, als claude-beeld in de werkbank, `HAND` in `bouw.py`.
- Sputnot ("de locatie van de strepen is niet goed"): prompt beschrijft nu de twee lijnen van de front (één van boven naar beneden door de twee knopjes, één rond het midden) en twee staafjes per knopje. Werkbank versie 1797685948-12af.
- Lessen van vandaag in `docs/lessen/GEMINI.md` (onderaan): achtergrond alleen zuiver wit en op gekleurde achtergrond controleren, rand-omlijning, onderdeel op de front volgen (kuif), geen dier-vergelijkingen, alleen plakken wat Jordi noemt, knippen halverwege een onderdeel meten, pose versimpelen is Jordi's keuze, handreparaties beschermen, itereren tot het goed is. Stand van zaken bijgewerkt.

### [v0.0.1290] - Rowmate-rug: gat in de herbrand dicht
- Jordi: "de voorkant van de kano nu niet helemaal netjes afgerond, waar het rietje zat, zit nu een gat". Het rietje liep over de achterrand van de herbrand; bij het weghalen verdween die rand (x 35–40, y 25–27). Grijze achterrand met zwarte lijn erboven teruggezet in de stijl van het stuk ernaast. `rug_af/rowmate.png`, in de werkbank als v2 naast v1.

### [v0.0.1291] - Ruggen: avondbatch afgekeurd, acht prompts aangepast, Singulord geknipt
- Jordi: "Echt een verschrikkelijke batch, alles wat fout kon gaan, ging fout, plus meer". Prompts aangepast, alleen op Jordi's notities:
  - Capybarrel ("Geen staart en de kont is enorm"): kort staartje (nopje), kleine kont achter het grotere vat; "no tail" eruit.
  - Capykart ("Achterkant van de kart is opeens het lichaam van de capybara"): dier ligt OP de kart, achterkant van de kart is hout met twee wielen.
  - Cosmodome ("Verkeerd om, de grootste bol moet vooraan zitten"): grootste bol aan de voorkant (rechtsboven, van de kijker af), kleinere bol vooraan bij de kijker.
  - Huacasa ("hij is niet gedraaid, de hoge kant zou juist de achterkant moeten zijn"): omgedraaid, hoge deel met puntjes = achterkant dichtbij, lage voorkant met deur van de kijker af.
  - Orbiwatch ("alleen het gezicht is weggepoetst, maar dit is geen achterkant"): helemaal omgedraaid, achterkant van de capsule naar de kijker, groot zonnepaneel nu links.
  - Sputnot ("nu staan de stukken strepen de verkeerde kant op"): lijn van boven naar beneden buigt naar rechts, evenaar boogt omhoog.
  - Stellet ("Staart klopt niet, lichaam te groot, vleugel anders en zit veel te hoog"): klein lijf, kleine vleugel net achter de kop (niet hoger dan het midden van de kop), staartvin als halve maan met twee punten.
  - Supernyx ("helemaal niet in verhouding? Lijkt super dik"): verhoudingen van de front, compact lijf, vleugels groter dan het lijf.
- Singulord ("Zou het zwart gat effect niet aan beide kanten van de buik moeten? Zo niet, prima, maar halverwege de buik afknippen"): op de front zit het zwarte gat alleen aan de buikkant; geknipt na rij 43 (romp y 33–53). In `rug_af/` (52) en als claude-beeld in de werkbank. Werkbank versie 1797707313-11b7.

### [v.0.0.1292] - Ruggen: goede batch, 63 af
- Af en omgezet naar `graphics_proef/rug_af/` (ongeknipt): Guaraneye, Guarangle, Hornlet, Impalar, Kudoro, Malhydra, Saunowman, Sloshie, Yetitowel. Witte soorten (Sloshie-lijn) gecontroleerd op groen: lijfwit blijft staan.
- Errorlog ("als je die beetje halverwege de glitch pixel arm afknipt, dan is die helemaal prima"): `KNIP` 34 (knip na y 50; arm y 34–62 in nat).
- Missingraph. ("knip die ong 10 pixels onder de nek af en het is prima"): `KNIP` 38 (nek y 36, knip na y 46).
- Werkbank: van beide drie knipvarianten als claude-beeld (de middelste staat in `rug_af/`); Singulord en Rowmate v2 op af (Jordi: "singulord akkoord"; Rowmate "niet perfect, maar voor nu goed").
- Totaal 63 ruggen af; nog niet in de ROM.

### [v.0.0.1293] - Ruggen: Huacasa, Sputnot, Supernyx af; knipkeuzes
- Af en omgezet: Huacasa (beeld dat Jordi in de chat plakte), Sputnot, Supernyx. Sputnot en Orbiwatch in `GEEN_GATEN` (witte glans werd anders transparant).
- Knippen op Jordi's keuze: Errorlog 53 (`KNIP` 37), Missingraph. 8 px onder de nek (`KNIP` 36).
- Werkbank: Capybarrel ("relatief hoog afknippen") drie knipvarianten; Orbiwatch ("als je deze kan spiegelen is die denk ik goed toch?") gespiegelde versie.
- Prompts aangepast: Cosmodome ("voorste bol is wel te groot": voorste bol maar iets groter dan de rest), Stellet ("staart klopt niet en vleugel zit wederom te hoog en teveel naar links": vleugel midden op de rug, lager dan de kop; staartvinnetje onderaan, punten naar beneden zoals op de front), Capykart ("alleen de kart rider zelf is capykart": dier zit ín de houten kart, de hele achterkant is hout).
- Les (Jordi): kleurfouten mag Claude altijd zelf fixen; dat is het enige.
- Orbiwatch gespiegeld af (Jordi: "orbiwatch gespiegeld keur ik goed"); nieuw in `bouw.py`: `SPIEGEL`.
- Capybarrel af: geknipt na y 44 (`KNIP` 38) en met de hand het oog van de front erin (gespiegeld, alleen die 4 pixels; Jordi: "kan je het oog van capybarrel nog vervangen door het echte oog en dan 44"); in `HAND`. Errorlog en Missingraph. in de werkbank op af.
- Totaal 68 ruggen af; nog niet in de ROM.

### [v.0.0.1294] - Ruggen: lastige prompts specifieker
- Op Jordi's verzoek ("blijf de prompts beter maken, helemaal voor de sprites die niet goed gaan, geef specifieke instructies hoe die beter kunnen worden"), elk gemeten aan de front:
  - Stellet: vleugelbasis midden op het witte lijf, hoogste punt niet boven de bovenkant van het lijf (lager dan het oog), tip net buiten de omtrek; staartvin klein (zo groot als een voet), strak tegen de onderkant linksonder, wijst naar links en iets omlaag met twee korte punten zoals op de front. Mijn vorige "staart wijst omlaag" klopte niet met de front en is eruit.
  - Cosmodome: maten van de bollen (elk zo breed als twee buisdelen, grootste hooguit 1,5× de kleinste, geen bol groter dan een vijfde van het beeld); zinsfout in de prompt hersteld.
  - Capykart: indeling van onder naar boven (onderste helft houten achterkant met planken en twee wielen, geen vacht onder de schouders, blokkentoren links vooraan, rechts alleen kop, nek en schouders van de rijder, riem over de schouders in het hout).
  - Volugo: "ears like a rabbit" in AVOID vervangen door "long upright ears" (geen dier in de prompt).

### [v.0.0.1295] - Ruggen: Stinkling af; Capykart en Stellet opnieuw
- Stinkling af en omgezet (ongeknipt). Totaal 69.
- Capykart ("Beter, maar de kart is achterop te hoekig, hoort ronder"): achterkant van de kart rond en bol zoals op de front, geen rechte randen of hoeken (ook in AVOID).
- Stellet ("Gaat weer fout, niet het juiste perspectief"; "stellet moet je echt heel duidelijk het perspectief beschrijven, de vleugel moet dus niet te hoog zitten en de achterkant is effen blauw"): perspectief uitgeschreven (recht van achter en iets boven, buik en voorpootjes onzichtbaar, vooral achterkant van de kop), rug effen blauw zoals de kop (lichte kleur alleen op de buik), vleugel midden op de rug en lager dan de kop.
- Cosmodome af (Jordi: "als die niet aan de bal vast zitten, dan is het resultaat goed"): op de front zitten de twee zonnepanelen bij de grote bol aan de buis net achter de bol (rechts duidelijk; links verdwijnt de voet achter de bol, op dezelfde hoogte), niet aan de bol zelf. Totaal 70.

### [v.0.0.1296] - Ruggen: lekkere ronde, 79 af; Stellet herschreven
- Af en omgezet (ongeknipt): Brainglass, Grainglass, Mainglass, Capykart, Glyptot, Glyptitan, Pecklith, Terroraxe. Brainglass en Grainglass kwamen met een verkeerde pitch uit `natief.py` (51×50 en 63×93); opnieuw met pitch 16.
- Hoatoxin ("ik ben alleen nog niet helemaal fan van die frons boven het hoofd, kan je die gewoon hoofdkleur geven? dan is die prima"): de zwarte frons boven het oog met de hand in de kopkleur (6 pixels), in `HAND`; in de werkbank op af.
- Stellet ("geen armen meer, lichaam klopt niet qua kleur, vleugel is wederom te vleermuis, staart is teveel zeedier, schrijf nu aub een keer een betere prompt"): prompt helemaal herschreven, per onderdeel genummerd: kop, lijf in het lichte wit-blauw van de front (niet felblauw), twee armpjes zichtbaar aan beide kanten, één kleine gladde puntige vleugel zonder botten of geschulpte rand, korte dikke landdierstaart met een klein inkepinkje aan het eind (geen staartvin), voeten. Mijn eerdere "front paws NOT visible" haalde de armen weg; "fin"/"crescent" maakte er een zeedier van.
- Totaal 79 ruggen af; nog niet in de ROM.

### [v.0.0.1297] - Ruggen: 83 af; knipvarianten, Stellet met de originele vleugel, Hitmongroove-prompt
- Af en omgezet (ongeknipt): Krassault, Krickestro, Skinguin, Sunova.
- Knipvarianten in de werkbank ("Hoog genoeg afknippen"): Alphyena 38/43/48, Bibuilder 38/42/46/50 (staart moet zichtbaar blijven), Dundragoon 38/43/48, Shuppetto 46/50/54 ("iets meer afknippen"; weer op bezig tot de keuze).
- Stellet ("kan je de glimlach weghalen en de vleugel vervangen door de originele vleugel gespiegeld, de positie klopt wel"): glimlach in de kopkleur, Gemini-vleugel weg (lijf aangevuld), de vleugel uit de front gespiegeld op dezelfde plek in drie maten (1×, 1,5×, 2×) om uit te kiezen.
- Hitmongroove ("het hoofd klopt niet ... liever wel de goede pose, maar als dat niet kan iig het juiste ontwerp"): prompt herschreven per onderdeel; handstand van achteren blijft, het hoofd = rond glad bruin hoofd met de kleine ronde oortjes van de front, geen knobbels of naden.
- Totaal 83 ruggen af; nog niet in de ROM.

### [v.0.0.1298] - Ruggen: 87 af; Stellet-prompt opnieuw opgemeten
- Geknipt en af: Shuppetto 46, Dundragoon 43, Alphyena 43, Bibuilder 42 rijen (Jordi).
- Stellet: de vleugelvarianten (front-vleugel 1×, 1,5×, 2× erop geplakt) afgekeurd ("allemaal belachelijk slecht ... een kleine vleugel helemaal uitrekken"); weggehaald uit de werkbank. Prompt nog eens helemaal opnieuw, nu per onderdeel opgemeten op de front: geen mond; vleugel = één klein plat vaantje, ±¾ van de kopbreedte en ±½ van de kophoogte, breder dan hoog, aanzet op de bovenrug net achter de nek, top op ooghoogte (lager dan de kop), naar links (gespiegeld), rechte bovenrand met felblauwe rand naar één scherpe punt, kort haakje aan de onderrand, glad lichtblauw vlak zonder lijnen, botten of schulpranden.
- Lessen in `docs/lessen/GEMINI.md`: nooit een onderdeel opschalen; probleemgevallen per onderdeel opmeten.
- Controle naast de front (Jordi: "super accuraat zijn"): vleugel is ±¾ van de kophoogte (niet ½), hoogste punt net boven het oog, bovenrand loopt duidelijk schuin omlaag naar de punt (die bijna zo laag zit als de aanzet), onderrand met één klein trapje.

### [v.0.0.1299] - Ruggen: 94 af; Hitmongroove- en Volugo-prompt opgemeten
- Af en omgezet (ongeknipt): Abra (regional), Batango, Ledinaut, Salticonda, Silicobra (regional), Solclipse, Stellet (Jordi: "niet perfect, maar goed genoeg").
- Lunacrim ("Hoog afknippen om hem goed te maken, ong net onder de kleine rots rechts"): knipvarianten 30/32/34/36 rijen in de werkbank.
- Hitmongroove ("de hoofdvorm klopt niet, heeft 2 bulten en niet de man bun"): vorm is niet iets wat ik betrouwbaar met de hand fix, dus nieuwe prompt. De twee bulten kwamen uit mijn eigen prompt ("small round ears"; de front heeft geen oren). Nu: rond glad bruin hoofd zonder oren, met één klein knotje (±¼ van de kopbreedte) met een dun wit bandje op de kruin, die naar links wijst omdat hij ondersteboven staat; het enige bultje op het hoofd.
- Volugo ("Klopt niks van, vleugelvorm, grootte gezicht en oren, masker"): prompt helemaal opnieuw, per onderdeel opgemeten en gespiegeld: één grote V; rechts boven het hoofd de brede rechte driehoeksvleugel met de punt bijna recht omhoog, links de lange smalle rechte vleugel naar de hoek linksboven, beide geel met een donkergrijze band en zwarte lijn aan de buitenrand (geen kromme/vinvormige vleugels); klein donker lijf met staartstompje links; klein rond donkergrijs hoofd (±¼ van de hoogte); één lang smal puntig effen donkergrijs oor; wit rond masker (dikke witte ring zo breed als het hoofd) met één zwart oog.

### [v.0.0.1300] - Ruggen: 97 af; Dustly-knipvarianten
- Af en omgezet (ongeknipt): Kadabra (regional), Alakazam (regional), Hauntflare.
- Dustly ("Ongeveer 30% van de onderkant afknippen, anders klopt ie niet"): varianten 38/41/44 rijen (±35/30/25% eraf) in de werkbank.
- Stand werkbank: 36 soorten nog nooit geprobeerd (o.a. alle legendaries), 4 bezig (Hitmongroove, Volugo, Lunacrim, Dustly).

### [v.0.0.1301] - Ruggen: 99 af
- Lunacrim 36 en Dustly 41 rijen geknipt (Jordi: "lunacrim 36, dustly 41"); in de werkbank op af.

### [v.0.0.1302] - Ruggen: Grimer en Muk (regional) uit de werkbank
- Grimer (regional) en Muk (regional) hebben al een rug in de ROM (`graphics/pokemon/grimer/hoenn/back.png`, `muk/hoenn/back.png`, uit Ungrounded); Jordi: "vanzelfsprekend" → in GOEDGEKEURD van `maak_data.py`, weg uit de werkbank (nu 123 soorten). Gecontroleerd: geen andere regional form in de werkbank heeft al een eigen rug in de ROM.

### [v.0.0.1303] - Ruggen: 105 af; Volugo- en Gengas-prompt
- Af en omgezet (ongeknipt): Oddish (regional), Gloom (regional), Vileplume (regional), Rufflet (regional), Harpiary, Hitmongroove.
- Volugo (werkbank: "Gezicht kleuren kloppen niet, oogmasker"; chat: "oogmasker bij Volugo lukt wederom niet, voor de rest best prima"): alleen het gezicht in de prompt opnieuw, opgemeten op de front: kop en gezicht heel donkergrijs (bijna zwart, niet lichtgrijs); oog = één effen zwart ovaal met één wit glimpuntje; daaromheen een dikke witte ring (masker/zwembril) met lichtblauwgrijze schaduw, aan de achterkant van de kop open, onder het oog doorlopend in een wit vlekje op de snuitpunt. AVOID: wit oogwit met pupil, zwarte ring/een "0" als oog, lichtgrijs gezicht.
- Gengas ("De manen zijn nog niet in de juiste vorm, plus het patroon op Gengas klopt niet"; chat: "gengas moeten de manen beter en het patroon op het hoofd"): prompt per onderdeel opgemeten en gespiegeld: patroon = onregelmatige wolkige vlekken als een gasplaneet (grote lichtroze vlek boven, gebroken golvende donkere banden die uitlopen, kleinere lichte vlekken met rafelranden), geen ringen/spiraal/schietschijf; manen = twee lage, rafelige gaspluimen (±¼ van de balhoogte), breed aan de basis, uitlopend in 1 pixel dunne slierten; rechts de hogere met twee slierten naar links, links de lagere bredere met een zijwaartse sliert; geen gladde kegels, hoorns of kattenoren.

### [v.0.0.1304] - Ruggen: 112 af; Claydol met rechte lijn
- Af en omgezet (ongeknipt): Altaria (regional), Baltoy (regional), Pincurchin (regional), Swablu (regional), Oricorio (cumbia), Oricorio (samba), Oricorio (tango). Jordi: "gaat lekker".
- Claydol (regional) ("Rode lijn mag recht horizontaal lopen op midden van het hoofd, verder klopt de hoek niet goed"): met de hand (kleurwerk) de schuine rode lijn in de kopkleuren gezet en een rechte lijn van 2 rijen midden op het hoofd getrokken, van rand tot rand, tussen de bolletjes; in de werkbank als claude-beeld, bestand in `rug_af/wacht/` (HAND) tot Jordi akkoord geeft. Prompt ook aangepast (één rechte horizontale lijn, geen V/schuin/trapjes).

### [v.0.0.1305] - Ruggen: 117 af; Volugo- en Starmie-prompt
- Af en omgezet: Claydol (regional) (Jordi: "Die van Claude is niet goed, laten we die van Gemini aanhouden omdat de hoek beter klopt"; de nieuwe Gemini-versie met rechte lijn, handversie weg), Gengas, Lotad (gaucho), Lombre (gaucho), Staryu (regional) gespiegeld ("Spiegelen, dan is die goed"; `SPIEGEL`).
- Lotad (gaucho): het witte oog werd bij de omzetting als gat gezien (transparant) → `GEEN_GATEN`, opnieuw gebouwd.
- Volugo ("hoofd is nu goed, maar de vleugels en lengte van het lichaam kloppen niet, de vleugels zijn niet wingsuit achtig meer"): mijn prompt zei "small body"; nu: lang slank lijf (±⅔ van de breedte) van het hoofd rechtsonder tot het staartstompje links, witte streep langs de onderkant; de gele vliezen zijn een wingsuit, over de hele lengte aan het lijf vast (nek tot staart), niet uit één punt.
- Starmie (regional) ("de achterkant op de frontsprite zou je meer aan de voorkant moeten zien op de backsprite ipv andersom"): prompt opnieuw: op de rug zit de goudkleurige koekster vóór (zelfde maat, gedraaid), de geglazuurde ster erachter (achterkant = effen gebakken deeg, geen glazuur/spikkels/juweel) met zijn punten tussen die van de voorste.

### [v.0.0.1306] - Ruggen: 127 af, Volugo en Starmie opnieuw
- Tien ruggen af en omgezet (`rug_af/`): DJ Rotom, Hitmonchan (regional), Hitmonlee (regional), Jynx (regional), Ludicolo (gaucho), Mr. Mime (regional), Mr. Prime, Poliwag, Poliwhirl en Poliwrath (regional). Totaal 127.
- Volugo (Jordi: "Nu klopt het oog weer niet"): oog opgemeten op de front: zwart ovaaltje midden op de kop (niet op de snuitpunt), dunne witte ring die achteraan open is (C-vorm) en vooraan doorloopt in de witte snuitpunt.
- Starmie (regional) (Jordi: "Er zijn twee lagen van het koekje en die moeten dus andersom zijn qua voorkant achterkant"): Gemini nam de omtrek van de front over. Prompt beschrijft nu per laag de puntrichting: vooraan de oranjebruine koekster met chocoladestukjes, punt OMLAAG; erachter de punten van de geglazuurde ster (achterkant, licht deeg), waarvan er één recht omhoog bovenaan in het midden steekt.

### [v.0.0.1307] - Soorten in de game: taakverdeling
- Overzicht van alles wat een soort nodig heeft om in de game te komen, met per onderdeel wie het doet (Jordi, 20 dec): `TODO.md` → "Soorten in de game zetten". Een nieuw gesprek per lijn.
- Hitmonchan (regional) is puur Ice (Jordi: "Hitmonchan is puur Ice"); SPEC en IDEEEN.md bijgewerkt.
- Shiny-vellen opnieuw aan Jordi getoond; voetafdrukken: keuze tussen bestaande hergebruiken of uitzetten.

### [v.0.0.1308] - Gevechtspositie, shiny's ronde 2, voetafdrukproef, ontbrekende animaties
- **Gevechtspositie** voor alle 137 soorten berekend (`graphics_proef/positie/`, `positie.tsv` + `vel.png`): yOffset = lege rijen onder de sprite (zelfde regel als de expansion), 25 zwevers met een hoogte naar vergelijkbare Gen 3-soorten. Nog niet in de ROM; 10 soorten wachten op hun rug.
- **Shiny's ronde 2** (`shiny/vel_ronde2.png`): Jordi's punten (Bootoo oog wit en bek geel, Bandolingo-lijn opnieuw, Gnome-lijf, Capybara, Impala, Lotad sterker) en recepten voor de 8 soorten van na 27 nov (o.a. Pumakay, Yakuray, Mamallpa). Script gerepareerd (`slugs.py`, NAMEN.md als bron) en `SPLIT` voor Bootoo's oog/bek. Bij meerdere keuzes geldt A (Jordi).
- **Voetafdrukken:** proefvel met 5 soorten, bestaand hergebruikt naast eigen (`graphics_proef/voetafdruk/`).
- **Animaties:** vijf soorten (Cuyby, Cuychu, Zapacha, Soulibri, Gengas) hadden een frame 2 van vóór de batches maar nooit een animatie-id; voorstel toegevoegd aan `frame2/af/animids.txt`. De eerdere telling "133" telde oude werknamen mee.

### [v.0.0.1309] - Shiny's gekozen, voetafdrukken vergeleken
- Shiny's: Jordi koos "bandolingo lijn en gnomini B, de rest A"; alle 137 gekozen paletten in `graphics_proef/shiny/af/` (Bootoo's ROM-sprite heeft de indexsplitsing nodig).
- Voetafdrukken: vergelijkingsvel met 40 bestaande Gen 1–3-afdrukken (`graphics_proef/voetafdruk/vergelijk.png`).

### [v.0.0.1310] - Voetafdrukken voor alle soorten
- Jordi: "maak maar footprints voor iederen". Alle 137 afdrukken gemaakt (`graphics_proef/voetafdruk/af/`), in Gen 3-stijl met handgetekende sjablonen per vorm en maat; soorten zonder poten krijgen, zoals in Gen 3, geen afdruk. Overzicht `vel.png`, vergelijking met bestaande afdrukken `vergelijk.png`. Nog niet in de ROM.

### [v.0.0.1311] - Eigen sporen voor soorten zonder poten
- Jordi: "eigen sporen, maar zoals pokemon dat zelf ook doet, bijv de schroef bij magnemite etc". De 42 soorten zonder poten krijgen een teken van een eigen kenmerk (o.a. Hexpress rails, Scrapstack wiel, Orbiwatch zonnepaneel, Krassault zuignappen, DJ Rotom muzieknoot, Lunacrim sikkel), met de hand in `graphics_proef/voetafdruk/tekens.py`; vel `sporen.png`. Nu hebben alle 137 soorten een afdruk.

### [v.0.0.1312] - Afdrukken pootloze soorten opnieuw: wat de grond raakt
- Jordi over de eigen sporen: "Dit zijn soms meer iconen dan voetafdrukken?" en "Rails is toch geen voetafdruk?"; regel bevestigd ("Ja want dat is bij alle pokemon zo"): de afdruk is het deel dat de grond raakt, geen spoor en geen icoon. De 42 opnieuw getekend (wielen van onderen, bodem van kano/kalebas/zandloper, buikschubben, zuignappen, onderkant van slijk; echte zwevers een klein teken zoals Regice/Claydol). Eerste versie in `tekens_v1.py`.

### [v.0.0.1313] - Afdrukken: wielen als lijnen, rupsbanden, voeten
- Jordi: "wielen laten geen wielafdruk achter maar een lijn, krassault ook, daar moeten rupsband afdrukken zijn. Jynx heeft gewoon voeten etc". Wagogogon, Hexpress, Capykart en Scrapstack (wiel) nu lijnen; Krassault rupsbandafdrukken; Jynx (regional) en Sipmate (ook zichtbare voetjes) voeten. Vorige versie in `tekens_v2.py`.

### [v.0.0.1314] - Uitgangspunten stats, abilities en movepools
- Jordi's antwoorden op de vragen vóór het ontwerpen van stats/abilities/moves vastgelegd in `TODO.md` ("Soorten in de game zetten"): nut voor de hele game (eerder pieken mag, maar meenemen naar de League moet kunnen, zoals Emolga in Gen 5), machtsniveau per soort, eerst de nieuwe soorten, voorlopig geen hidden abilities, movepools zoals de Hoenn-soorten in Ungrounded, TM-compat op de Ungrounded-TM-lijst, Cosmic-moves eerst.

### [v.0.0.1315] - Eerste nieuwe Cosmic-moves gekozen
- Jordi keurt Stardust (special 40, kans op accuracy −1) en Shooting Star (fysiek 40, +1 priority) goed; vastgelegd in `docs/concept/COSMIC.md`. Nog niet in de code.

### [v.0.0.1316] - Eclipse wordt Cosmic
- Jordi: "Eclipse wordt ook cosmic", keuze A: Eclipse (Solrock/Lunatone) is nu Rock/fysiek als Atk hoger is, anders **Cosmic**/special (was Psychic); ×1,5 op het eigen moment van de dag blijft. Beschrijving en test bijgewerkt.

### [v.0.0.1317] - 11 nieuwe Cosmic-moves in de code
- Stardust (sp 40, 30% acc −1, PP 30), Shooting Star (fys 40, +1 priority, PP 30), Wormhole (sp 70, wisselt, PP 20), Solar Flare (Scald als Cosmic, PP 15), Space Junk (eigen hazard naast Stealth Rock, schade naar Cosmic-effectiviteit, PP 20), Pulsar (sp 20 ×2–5, PP 20), Gamma Burst (sp 150/90, opladen, PP 5), Orbit (fys 50, Speed +1, PP 20); signatures Orbital Strike (Sputnot-lijn, sp 90, raakt altijd, ook in Fly/Dig/Dive, PP 10), Docking (Sputnot-lijn, heelt 50% + Def +1, PP 10), Event Horizon (Singulord-lijn, sp 90, doelwit kan niet wisselen zolang de gebruiker staat en verliest 1/8 per beurt, PP 10).
- Nieuwe effecten `EFFECT_SPACE_JUNK`, `EFFECT_ORBITAL_STRIKE`, `EFFECT_DOCKING`, `EFFECT_EVENT_HORIZON`; AI kent Space Junk (als Stealth Rock) en Docking (als heal). Tests: `test/battle/grounded/cosmic_moves_2.c` (37, allemaal geslaagd).
- Animaties voorlopig hergebruikt (Swift, Meteor Mash, Rapid Spin, Signal Beam, Hyperspace Hole, Flamethrower, Hyper Beam, Stealth Rock, Draco Meteor, Shift Gear, Dark Void) in `data/battle_anim_scripts_fu_a/b/c.s`; eigen animaties volgen.
- Keuzes van de agent (open): Docking faalt helemaal onder Heal Block (ook de Def +1); Magic Guard voorkomt de 1/8 van Event Horizon; een Ghost onder Event Horizon kan wisselen maar krijgt de 1/8 wel als hij blijft.

### [v.0.0.1318] - Eigen animaties voor de 11 Cosmic-moves
- Alle nieuwe Cosmic-moves hebben een eigen animatie (drie agents, `data/battle_anim_scripts_fu_a/b/c.s`, `src/battle_anim_fu_a/b/c.c`), met een kosmisch palet (`fu_cosmic.pal`) en nieuwe graphics (`space_junk.png`, `fu_reticle.png`, `fu_dock_module.png`, `fu_accretion_disk.png`):
  - Stardust: sterrenstof waait naar het doelwit en fonkelt na. Shooting Star: omhoog uit beeld, duikt als vallende ster in. Orbit: cirkelt twee keer om het doelwit en slaat toe. Pulsar: vuurtoren-bundels en een puls per treffer.
  - Wormhole: draaiend wormgat met vervorming. Solar Flare: boog van gloeiend plasma. Gamma Burst: sterrenhemel, schermflits en dikke straal. Space Junk: afval zweeft naar de overkant; bij inwisselen vliegt het afval op de Pokémon af.
  - Orbital Strike: vizier met lock-on, daarna een straal recht van boven. Docking: een module koppelt bovenop de gebruiker, daarna herstel en metaalglans. Event Horizon: zwart gat met accretieschijf zuigt het doelwit aan; eigen korte animatie aan het eind van de beurt.
- Gekeken in beide richtingen; geen lekkende sprites in `all_anims.c` (beperkt tot de eigen moves). GIF's zijn naar Jordi gestuurd.

### [v.0.0.1319] - Ruggen: legendaries, Volugo/Starmie/Regicosmo opnieuw
- Vier ruggen af en omgezet: Mamallpa, Pumakay, Yakuray, Regiaqua. Totaal 131.
- Volugo (Jordi: "oog/oogmasker klopt wederom niet"): prompt beschrijft nu het hoofd uit de ronde die Jordi goed vond (rond, ±1/5 van de breedte, vrij van de rand, groot zwart oog in een dikke witte ring van ±3/4 kopbreedte). Plus handversie in de werkbank: dat hoofd op het lijf en de vleugels van de laatste ronde.
- Starmie (regional) (Jordi: "flinke hallucinatie qua vorm, links onder het midden klopt kleur/vorm niet, en dat middelste stuk is ook een beetje gek hoe het bovenin afkapt"): stap voor stap: één regelmatige ster op zijn kop (oranjebruin, chocoladestukjes), daarachter dezelfde ster rechtop waarvan alleen vijf gelijke lichte puntjes uitsteken; tien punten om en om, bovenaan een lichte punt.
- Regicosmo (Jordi: "De planeten zitten verkeerd, de voeten hoeven niet in beeld, de rest zit te hoog"): posities opgemeten en gespiegeld; planeet laag en onderaan afgesneden, de twee rotsen eronder (voeten) buiten beeld, de vier andere naast de planeet op middenhoogte.
- Kunturay: "Waarom is die kaal?" voorgelegd aan Jordi (kop of rug?).

### [v.0.0.1320] - Ruggen: Kunturay-kop
- Kunturay (Jordi: "De kop is kaal"): de prompt zei zelf "bald red head" en verbood een kuif. Nu beschreven naar de front (en Gemini r7): grote vlezige kroonkam van een mannetjescondor bovenop de kop, twee à drie blokkige lobben, ±half zo hoog als de kop, zelfde karmijnrood; geen veren op de kop.

### [v.0.0.1321] - Ruggen: 134 af, alleen Starmie nog open
- Af en omgezet: Kunturay (kroonkam), Regicosmo (plaatsing klopt nu) en Volugo (Jordi: "weer mislukt, we doen wel jouw versie, ondanks dat die ook niet perfect is": de handcollage met de kop uit de ronde "hoofd is nu goed"). Kleurfixes: Kunturay witte gaatjes tussen de veerpunten transparant, Regicosmo lichte pixels in de planeetrand donker. Regicosmo: natief raster gaf 52 breed, met pitch 15,9–16,1 opnieuw.
- Starmie (regional) (Jordi: "Hij is goed nu, maar de pose klopt niet, kijkt niet naar rechtsboven"): vorm ongewijzigd; camera/houding toegevoegd: driekwart, van achter-links, naar rechtsboven gedraaid, linker punten dichterbij en groter, rechter verder weg en korter, geen platte symmetrische ster.

### [v.0.0.1322] - Ruggen: alle 137 af
- Starmie (regional) af: resultaat p2 (Jordi: "pak p2 maar ondanks dat het probleem niet opgelost is"; de houding naar rechtsboven lukte niet, de vorm wel).
- Daarmee alle 137 ruggen af: 135 in `graphics_proef/rug_af/`, Grimer en Muk (regional) hebben hun Ungrounded-rug al in de ROM. Sunperor stond in de werkbank nog op "bezig" maar was al af; rechtgezet. Nog niet in de ROM.

### [v.0.0.1323] - Event Horizon en Wormhole ronde 2
- Jordi: "event horizon en wormhole vind ik niet super mooi. Wormhole te paars misschien? Event horizon mag voor de pokemon en meer in het midden en wat vetter".
- Event Horizon: het gat staat nu vóór de Pokémon, midden op het doelwit en groter; het doelwit krimpt draaiend weg, het gat klapt dicht met flits en schokgolf. Eindebeurt-animatie in dezelfde lijn. Fout uit ronde 1 opgelost (de trektaak stopte op frame 1).
- Wormhole: twee varianten zonder overheersend paars. A (zwaartekrachtlens, nachtblauw veld, ijsblauwe spiraal) staat in de code; B (sterrentunnel) als `gBattleAnimMove_Wormhole_B` in `data/battle_anim_scripts_fu_b.s` (wisselen = `@` weghalen bij de `goto` onder `gBattleAnimMove_Wormhole::`). Jordi: "2e is vetter voor wormhole, event horizon ook goed" → variant B is nu de Wormhole; Event Horizon r2 goedgekeurd.

### [v.0.0.1324] - Signatures Solclipse, Lunacrim en Ledinaut gekozen
- Jordi: "Solclipse Totality goed, zolang die maar zoals reflect werkt, zelfs na switches dus. Crimson Moon goed, Hero Dive ook goed". Vastgelegd in `docs/concept/COSMIC.md`; code en animaties volgen.

### [v.0.0.1325] - Lore Palpaca vastgelegd
- Jordi's lore van Palpaca (vriendschappelijk boksen, sterke schedels, rangorde op snelheid en kracht, ook gerespecteerd door Llamauler, populair bij mensen en op merch) letterlijk in `docs/concept/POKEMON.md` (Fighting: lamoïden-lijn).
- Voorstellen Pokédex (Engels, Gen 3-maat: max. 4 regels van ±42 tekens), keuze open:
  - A: "PALPACA spar for hours every day in\nfriendly bouts. Their skulls are so thick\nthat even a clean blow to the head does\nthem no harm."
  - B: "Disciplined and good-natured, PALPACA love\nto box with one another. The fastest and\nstrongest earn the respect of the whole\nherd, and even of LLAMAULER."
  - C: "Crowds gather to watch PALPACA box. The\nbest fighters are so popular that their\nfaces appear on all sorts of merchandise."
  - Categorie: "Spar Pokémon" (nog vrij in de repo; "Boxing" is Crabrawler).

### [v.0.0.1326] - Pokédex Palpaca gekozen
- Jordi kiest entry B en de categorie "Sparring Pokémon" (categorieën mogen dubbel, zoals de vele Mouse Pokémon). Vastgelegd in `docs/concept/POKEMON.md`; komt in de ROM zodra Palpaca erin gaat.

### [v.0.0.1327] - Palpaca in de ROM (eerste eigen soort)
- `SPECIES_PALPACA`, National Dex nr. 1026 (na Pecharunt), schakelaar `P_FAMILY_PALPACA`; data in het nieuwe `src/data/pokemon/species_info/fu_families.h`.
- In de ROM: front + frame 2 (`ANIM_V_SLIDE`), rug (`BACK_ANIM_CONCAVE_ARC_SMALL`), icoon (palet 0), shiny, voetafdruk, cry, gevechtspositie; Pokédex: Sparring Pokémon, entry B (namen in gewone schrijfwijze zoals de rest van de dex), 0,7 m / 18,5 kg (voorstel), in de A–Z-, lengte- en gewichtslijsten. Catch rate 45, EXP 62, Medium Slow, Field, 20 cycli.
- **VOORLOPIG** (in overleg, later): base stats, ability (nu Iron Fist), moves (nu Tackle/Growl), geslachtsverhouding (nu 87,5% mannelijk), evolutie naar Llamauler. Afspraak (Jordi, 20 dec): eerst alle soorten zo in de ROM, daarna stats/abilities/moves.
- Getest in de emulator: wild gevecht (front, rug), team, samenvatting (ook shiny), vangen + Pokédex-pagina. `make -j4` en `make battlesim` bouwen. Vrij: ±17,0 MB.
- Recept voor de volgende soorten in `docs/lessen/CODE.md`.

### [v.0.0.1328] - Totality, Crimson Moon en Hero Dive in de code
- **Totality** (Solclipse; Cosmic, status, PP 10): werkt als Reflect op jouw kant, ook na wissels; supereffectieve treffers tellen als neutraal; 5 beurten (8 met Light Clay); Brick Break, Psychic Fangs, Raging Bull en Defog halen het weg, Infiltrator negeert het, Court Change wisselt het. Animatie: maan schuift voor de zon, diamantringflits, corona, goudoranje schild.
- **Crimson Moon** (Lunacrim; Cosmic, special 90/100, PP 10): heelt 50% van de schade, ×1,5 's nachts. Animatie: bloedrode maan, rode stralen, rood licht terug naar de gebruiker.
- **Hero Dive** (Ledinaut; fysiek 100/100, PP 10, contact): +1 priority als het doelwit onder 1/3 HP zit. Type voorlopig Cosmic (vraag aan Jordi). Animatie: omhoog uit beeld, ster in de lucht, duik met lichtspoor en gouden vuist.
- Tests `test/battle/grounded/cosmic_moves_3.c`.

### [v.0.0.1329] - Hero Dive Cosmic, animatie ronde 2
- Jordi: "hero dive cosmic, de animatie mag veel vetter". Type Cosmic bevestigd. Nieuwe animatie (±3,5 s): opladen met gouden ringen, lancering uit beeld, ruimte-achtergrond met razende sterren, lock-on-ster en ring om het doelwit, duik als gouden komeet met vlammende staart, impactframe (zwart veld, wit doelwit), grote flits, explosies, schokgolven en spattende sterren, salto terug. De gouden vuist is eruit (werd een bruin blok in goud).

### [v.0.0.1330] - Alle eigen soorten in de ROM
- Afspraak (Jordi, 20 dec): eerst alle soorten technisch in de ROM, daarna stats/abilities/moves. Gedaan voor alle 137 soorten uit NAMEN.md: 135 via de nieuwe generator `tools/grounded/fu_soorten.py` (Palpaca omgezet), Grimer en Muk (regional) zaten er al in.
- 104 soorten met een eigen dexnummer (1026 Palpaca t/m 1129 Mamallpa), Gnometrotter met drie vormen; 29 regionale vormen op het dexnummer en de cry van hun basissoort (`SPECIES_<BASIS>_REGIONAL`, Oricorio `_CUMBIA/_TANGO/_SAMBA`, Lotad-lijn `_GAUCHO`, `SPECIES_ROTOM_DJ`).
- Per soort: front + frame 2 met de gekozen animatie, rug, icoon, shiny, voetafdruk, cry (104 eigen), gevechtspositie (opnieuw gemeten, nu met de ruggen van Volugo, Starmie (regional) en de legendaries); eigen animaties aan voor Kunturay, Pumakay, Yakuray, Mamallpa (ook rug), Regicosmo en Hitmonchan (regional).
- Families weer aan: Mime-lijn, Delibird, Poochyena (Jordi eerder: "moet terug"), Sunkern en Emolga (nodig voor Sunova, Volugo en Batango). Cries van Jynx, Hitmonlee en Hitmonchan aan voor hun regionale vorm (de soorten zelf blijven uit).
- **VOORLOPIG** (gemarkeerd in `fu_families.h`): stats, abilities (plaatshouder Ball Fetch), moves, geslacht, catch rate/EXP/EV/groei/egg groups, Pokédex (categorie, maten, tekst), evoluties. Nog niet: regionale vormen als vorm in de Pokédex, kleurvarianten, overworld-sprites.
- Getest: zes gevechten met eigen rug tegen eigen front (Kunturay/Pumakay, Yakuray/Mamallpa, Regicosmo/Regiaqua, Hitmonchan (regional)/Gnometrotter (Ice), Oricorio (cumbia)/DJ Rotom, Volugo/Starmie (regional)). `make -j4` en `make battlesim` bouwen. Vrij: ±15,0 MB. Overzicht: `docs/concept/SOORTEN_IN_ROM.md`.

### [v.0.0.1331] - Ruggen opnieuw bekeken: Kunturay, afgeknipte ruggen, grootte
- **Kunturay:** de goedgekeurde rug is links te ver afgeknipt (de linkervleugel ontbrak al in het Gemini-beeld). Nieuwe rugprompt in de werkbank (hele vleugel in beeld, alleen de onderkant afgeknipt, kader zoals Dragonite: Jordi "dragonite klopt volledig"); status weer open. Oude prompt bewaard in `pakketten/batch_16/PROMPTS.md`. Omzetten zodra het nieuwe beeld er is (`rug_af/bouw.py kunturay`, daarna `HAND` voor Kunturay schrappen).
- **Sterk afgeknipte ruggen:** vel `rug_af/afgeknipt_vel.png` (front | Gemini-beeld | rug nu) voor Swablu (regional), Dustly, Pitaleap, Altaria (regional), Picaraio, Oricorio (cumbia), Buzzquito, Yakuray, Skinguin, Hitmonchan (regional), Lunacrim; Jordi kiest welke opnieuw moeten.
- **Grootte rug vs front:** gemeten bij gen 1–3 (385 soorten): de rug is bijna altijd groter (oppervlak mediaan 1,34×, p90 1,85×, max 2,49× bij Togepi). Alleen Cuyby (3,46), Baltoy (regional) (3,01), Oddish (regional) (2,76), Hummlet (2,64), Swablu (regional) (2,61) en Glyptot (2,56) gaan daarboven. Jordi: "back sprites kunnen groter zijn dan front sprites, dus cuyby enzo hoeven niet te veranderen"; wil hij er later toch een kleiner: "evt de onderkant eraf knippen" (`KNIP`). A/B-proef (Jordi: "doe een a/b test met cuyby en de anderen"): `rug_af/ab/vel.png`, A = rug nu, B = onderkant eraf tot ≤ 1,85× de front (Cuyby 34, Baltoy (regional) 32, Oddish (regional) 36, Hummlet/Swablu (regional)/Glyptot 39 rijen; `ab_knip.py`); wacht op Jordi. Kleinere versies met een grover raster (`rug_af/klein.py`, `klein/vel.png`) alleen als naslag.
- `rug_af/bouw.py` heeft nu een functie `bouw()` (zelfde uitkomst, gecontroleerd op alle 135 ruggen). `meet.py` en `fu_soorten.py` opnieuw gedraaid: geen wijzigingen.

### [v.0.0.1332] - Hero Dive goedgekeurd
- Jordi: "hero dive goed nu". Alle nieuwe Cosmic-moves en hun animaties zijn daarmee goedgekeurd.

### [v.0.0.1332] - Zwevers Errorlog, Malhydra en Missingraph.; shiny-vastloper ANIM_V_SHAKE_H_SLIDE
- Jordi: "errorlog mag wat hoger zweven", "malhydra en missingraph. ook indien dat nog niet was". In `graphics_proef/positie/zwevers.py`: Errorlog 10, Missingraph. 8, Malhydra 8 (meet.py kapt Malhydra af op 4: hoger raakt de bovenrand). positie.tsv opnieuw gemeten, `fu_soorten.py` opnieuw gedraaid.
- Bug gerepareerd: `Anim_VerticalShakeHorizontalSlide` (en _Slow/_Fast) eindigde met x2 = ±1; `TryShinyAnimAfterMonAnim` wacht op x2 == 0, dus een shiny Hexpress of Errorlog liet het gevecht vastlopen (gevonden via de TIMEOUT in `test/battle/front_anim.c`). Nu zetten de drie varianten x2/y2 op 0 aan het eind.
- Gecontroleerd: alle 135 eigen soorten als shiny wild gevecht in de testomgeving slagen; front_anim slaagt.

### [v.0.0.1333] - Grimer en Muk (regional): nieuwe frame 2, shiny en icoon
- Vergeleken met de Ungrounded-versies in de ROM: frontsprites waren pixel voor pixel gelijk; frame 2, shiny (olijfgroen → paars) en icoon verschilden. Jordi: "rechts" (de nieuwe).
- `graphics/pokemon/{grimer,muk}/hoenn/`: anim_front.png (frame 2 uit `frame2/batch_d` en `batch_b`), shiny.pal (`shiny/af/`), icon.png (`*_hoenn/icoon/af/`). Animatie ANIM_V_SQUISH_AND_BOUNCE met FRAME(0,10) FRAME(1,15) FRAME(0,10), zoals gekozen in `animids.txt`. De rug blijft de Ungrounded-rug.

### [v.0.0.1334] - Ruggen in een gevecht bekeken: knippen, afgekapte zijkanten
- Jordi: afgeknipte ruggen "kan ik pas zien als ze in een battle zitten". Gevechtsscreenshots met mGBA (`rug_af/gevecht/run.py`: per soort een debugscript `givemon` + `setwildbattle SPECIES_PALPACA` + `dowildbattle`, screenshot bij het actiemenu; vel met `gevecht/vel.py`).
- **Onderkant geknipt (`KNIP` in `bouw.py`):** Hummlet 39, Glyptot 39 rijen ("hummlet en glyptot prima"); B was bij Cuyby, Baltoy en Oddish te veel ("knip je teveel af"), in een gevecht gekozen uit mildere varianten (`gevecht/ab_gevecht.png`): Cuyby 54, Baltoy (regional) 48, Oddish (regional) 42 ("cuyby en baltoy de 2e en oddish de 4e"). Gevechtspositie opnieuw gemeten, `fu_soorten.py` gedraaid.
- **Swablu (regional):** links én rechts afgekapt → nieuwe rugprompt in de werkbank (hele breedte, alleen de onderkant mag eraf), status open. Herbruikbaar: `pakketten/nieuwe_kader.py batch_NN "Soort" "reden"`.
- **Afgekapte zijkanten:** regel (Jordi): links of rechts afkappen mag niet, onder maakt niet uit. Gemeten (opvulkleur tegen de linker- of rechterrand): 46 ruggen, 19 duidelijk (≥ 8 px), 27 met een klein stukje; alleen rechts: Orbiwatch (15 px) en Malhydra (3 px). Alle 46 in een gevecht op `gevecht/afgekapt_gevecht.png`; Jordi kiest welke terug naar de werkbank gaan.
- `make -j4` en `make battlesim` bouwen.

### [v.0.0.1335] - 26 ruggen opnieuw in de werkbank, knipvoorstellen, bovenrand
- Jordi over de 46 links/rechts afgekapte ruggen: goed zijn Poliwag, Poliwhirl en Poliwrath (regional), Lanymph, Missingraph., Claydol (regional), Saunowman, Gnometrotter (Ice), Purrpillar, Malhydra, Flytron, Rowmate, Alakazam (regional). Te fixen met knippen: Yakuray, Harvestilt, Glyptot, Rufflet (regional), Krassault ("misschien ook"); voorstellen in een gevecht op `rug_af/gevecht/knip_zijkant.png` (A, tussenversie en precies boven de randpixels).
- "De rest moet opnieuw en mag de werkbank in": 26 rugprompts aangepast met `pakketten/nieuwe_kader.py` (hele breedte in beeld, alleen onder mag eraf; oude prompt blijft als "Rug (oud)"), status open: Dustly, Pitaleap, Oricorio (cumbia), Picaraio, Orbiwatch, Mamallpa, Pyrowyrm, Pupoodle, Gnometrotter (Rock), Gnometrotter (Grass), Buzzquito, Hitmonlee en Hitmonchan (regional), Bibuilder, Yetitowel, Skinguin, Solclipse, Regiaqua, Cosmodome, Blobble, Sputnot, Lunacrim, Altaria (regional), Shuppetto, Regicosmo, Gloom (regional). Met Kunturay en Swablu (regional) staan er 28 open.
- **Bovenrand:** Yetitowel is ook bovenaan afgeknipt. In de rug zelf raakt geen enkele soort de bovenrand (bouw.py schuift alles naar onder), dus gemeten in de Gemini-beelden: 17 raken de bovenrand. 6 staan al in de werkbank; de 11 andere in een gevecht op `gevecht/bovenkant_gevecht.png` (Alphyena, Batango, Bootoo, Claydol (regional), Gengas, Krickestro, Kudoro, Ledinaut, Mainglass, Malhydra, Wagogogon).

### [v.0.0.1336] - Ruggen: Orbiwatch- en Pyrowyrm-prompt
- Orbiwatch (Jordi: "hoofdvorm zit verkeerd om, het hoge stuk zou juist aan onze kant moeten zitten, de voelsprieten zitten lager op het hoofd"): prompt zegt nu dat het hoge deel van de capsule (de achterkant) aan onze kant zit en lager wordt naar de verre kant, en dat de voelsprieten lager op de capsule zitten, niet op het hoogste punt.
- Pyrowyrm (Jordi: "De staart is niet meer verbonden"): prompt volgt het lijf als één doorlopend geheel van kop tot raket; de staart loopt zonder gat of knoop over in de raket.
- Live alleen deze twee prompts in de werkbank aangepast (de live prompts van een andere sessie, met "or top" in de AVOID-regel, blijven staan; die staan nog niet in de repo).

### [v.0.0.1337] - 19 nieuwe ruggen omgezet, knippen gekozen
- Nieuwe Gemini-ruggen (Jordi: "ik heb alles wat Gemini me liet maken tot mijn daglimiet gehit was toegevoegd") omgezet met `bouw.py`: Kunturay, Swablu (regional), Altaria (regional), Bibuilder, Blobble, Buzzquito, Dustly, Gnometrotter (Grass), Gnometrotter (Rock), Lunacrim, Oricorio (cumbia), Picaraio, Pitaleap, Pupoodle, Shuppetto, Skinguin, Solclipse, Sputnot, Yetitowel. Oude beelden in `rug_af/gemini/oud/` en `nat/oud/`.
- Onderkant geknipt (Jordi: "alle drie de meest linkse geknipte versies zijn goed"): Yakuray 56, Hitmonlee (regional) 54, Cosmodome 36 (`KNIP`).
- Gevechtsvellen: `rug_af/gevecht/nieuw_gevecht.png` (oud | nieuw) en `knip_gekozen.png`. Nog een klein randje links (zoals in het Gemini-beeld): Bibuilder, Yetitowel, Gnometrotter (Rock), Swablu (regional), Shuppetto.
- Nog open in de werkbank: Alphyena, Gengas, Hitmonchan (regional), Kudoro, Ledinaut, Mainglass, Mamallpa, Regiaqua, Regicosmo, Wagogogon, Orbiwatch, Pyrowyrm.
- `meet.py` en `fu_soorten.py` opnieuw gedraaid; game en battle sim bouwen.

### [v.0.0.1338] - Lore Llamauler en Cholucha; bespreking stats Palpaca-lijn
- Jordi's lore van Llamauler en Cholucha letterlijk in `docs/concept/POKEMON.md` (Fighting: lamoïden-lijn), met de stand van de bespreking.
- Stats (Jordi: "Stats voorstel vind ik goed"): Palpaca 60/70/58/25/52/45 (310), Llamauler 80/95/75/30/70/55 (405), Cholucha 100/125/95/35/90/80 (525) (HP/Atk/Def/SpA/SpD/Spe). Nog niet in de ROM. Bulk Cholucha (HP×Def 9500, HP×SpD 9000) net onder Swampert (10450/10450), boven Incineroar (8550/8550).
- Open: ability (één voor de hele lijn; voorstellen Rock Head, Inner Focus, Stamina of een nieuwe "Hard Headed"), Jab (A 30 + volgende punch ×1,5; B 20 met +1 prioriteit + volgende punch kritiek; ×2-versie is over twee beurten maar +30 power), geslacht (Cholucha als vrouwtje: 87,5% vrouwelijk, 50/50 of alleen vrouwtjes evolueren).
- Voorstellen Pokédex (keuze open):
  - Llamauler A: "Where PALPACA mostly box, LLAMAULER also\nkick, grab and grapple. They love to\nwrestle and know remarkably complex\nholds."
  - Llamauler B: "Stoic and gentle, LLAMAULER harm no one\nunless provoked. If annoyed, they spit as\na warning. Those who keep their distance\nare spared a takedown."
  - Cholucha A: "CHOLUCHA see fighting as an art. Every\nleap and dive is performed with flair,\nfor they are performers as much as they\nare wrestlers."
  - Cholucha B: "Though proud, CHOLUCHA are never hostile.\nRespected by every LLAMAULER, they are\nformidable when they must defend\nthemselves."
  - Categorieën (vrij in de repo): Llamauler "Grappler" of "Takedown"; Cholucha "Luchadora", "Showboat" of "Wrestling" (al van Hawlucha; dubbel mag).

### [v.0.0.1339] - 19 nieuwe ruggen goedgekeurd
- Jordi over de 19 nieuwe ruggen en de drie knippen in het gevecht (`rug_af/gevecht/nieuw_gevecht.png`, `knip_gekozen.png`): "Alles goed".

### [v.0.0.1340] - Palpaca-lijn: stats, geslacht en Pokédex in de ROM
- In `fu_data.json` en de ROM (generator opnieuw gedraaid): stats Palpaca 60/70/58/25/52/45, Llamauler 80/95/75/30/70/55, Cholucha 100/125/95/35/90/80; geslacht van de hele lijn 87,5% vrouwelijk (Jordi: "we doen het wel omdraaien"); Llamauler entry B + categorie Grappler, Cholucha entry A + categorie Luchadora.
- Besloten: Jab = de oude versie (volgende punch-move dubbele power); nog in de code te bouwen. Ability: één voor de hele lijn, Stamina in beeld. Vastgelegd in `POKEMON.md`.
- `make -j4` en `make battlesim` bouwen. Vrij: ±15,0 MB.

### [v.0.0.1341] - Lore Bandolingo-lijn; voorstellen stats, ability en Pokédex
- Jordi's lore van Bandolingo, Coathief en Vigiloot letterlijk in `docs/concept/POKEMON.md` (Dark: coati-lijn).
- Voorstel stats (HP/Atk/Def/SpA/SpD/Spe, zelfde totalen als de Palpaca-lijn): Bandolingo 45/60/45/35/40/85 (310), Coathief 65/90/60/40/55/95 (405), Vigiloot 80/120/70/45/85/125 (525). Snelle fysieke Dark-lijn; Vigiloot ligt naast Weavile (70/120/65/45/85/125) met meer HP. Tegenhanger van de trage Palpaca-lijn.
- Voorstel ability (één voor de hele lijn): A Pickpocket (stelen), B Tough Claws (de klauwen als USP), C een nieuwe die beide combineert (bijv. contactaanval steelt het item als de gebruiker er geen heeft). Bestaand idee in POKEMON.md: ability die een gestolen item aan de partner geeft.
- Voorstellen Pokédex (keuze open):
  - Bandolingo A: "Bandolingo scavenge and fiddle with\nanything they find. Their claws help them\nrun, leap, climb and grab, but their\nhabits are rather predictable."
  - Bandolingo B: "Quick and nimble, Bandolingo know no\nother life than scavenging and stealing.\nTheir claws are made for running,\nleaping, climbing and grabbing alike."
  - Coathief A: "Everyone thinks Coathief are cute, but\ntheir gangs cause utter chaos, stealing\nfood from people and Pokémon alike."
  - Coathief B: "Coathief fear nothing. Their gangs pick\nfights with strong Pokémon, and though\nthey often overestimate themselves,\ntheir numbers carry them far."
  - Vigiloot A: "Rarely seen, Vigiloot steal from the rich\nto give to the poor, people and Pokémon\nalike. Once you spot one, the pack on its\nback is already full."
  - Vigiloot B: "Calculating and cunning, Vigiloot move\nin the shadows. They look after weak\nPokémon that cannot fend for themselves,\nwhich makes them hugely popular."
  - Categorieën: Bandolingo "Scavenger"; Coathief "Gang" of "Bandit"; Vigiloot "Vigilante".

### [v.0.0.1342] - Lore Nocticue-lijn; voorstellen stats, Pokédex en ability
- Jordi's lore van Nocticue, Moonkey en Curiqui letterlijk in `docs/concept/POKEMON.md` (Psychic: nachtaap-lijn).
- Voorstel stats (HP/Atk/Def/SpA/SpD/Spe; zelfde totalen als de Palpaca-lijn, nadruk op HP en SpD, lage Atk): Nocticue 55/35/45/60/65/50 (310), Moonkey 70/45/60/80/85/65 (405), Curiqui 95/60/80/100/110/80 (525).
- Voorstellen Pokédex (keuze open):
  - Nocticue A: "Nocticue can stare for hours without\nblinking. Though unsettling, it is gentle\nand rushes to heal anyone nearby who has\nbeen lightly hurt."
  - Nocticue B: "It looks adorable, yet something about it\nfeels off. It may stand motionless for\nhours, but springs into action the moment\nsomeone nearby gets hurt."
  - Moonkey A: "Moonkey are only seen at night. When the\nmoon is half full, they appear out of\nnowhere to search for injured Pokémon.\nTheir healing almost never fails."
  - Moonkey B: "Moonkey roam only by night. Under a half\nmoon they become visible as they search\nfor wounded Pokémon. Those they find are\nalmost always healed."
  - Curiqui A: "A true magician, Curiqui can conjure any\nplant out of thin air. Using its psychic\npowers, it climbs through the sky on\nvines and trees of its own making."
  - Curiqui B: "Curiqui are gifted healers. From the\ngoodness of their hearts, they give away\nhealing herbs conjured out of thin air."
  - Categorieën: Nocticue "Staring" of "Uncanny"; Moonkey "Half Moon" of "Night Healer"; Curiqui "Magician" of "Herbalist".
- Ability (één voor de lijn, zoals bij de Palpaca-lijn): kandidaten uit de repo Regenerator ("Restores HP upon switch."), Natural Cure ("Heals status upon switch."), Triage ("Healing moves have priority."), Healer ("May cure ally's status.", alleen nuttig in dubbelgevechten).
- Vraag aan Jordi: wat bedoelt hij met "offensief echt afhankelijk van hun materialen" (mechanisch, zoals een item of een veldeffect, of alleen lore)?

### [v.0.0.1343] - Palpaca-lijn: Jab, Showstopper, Flying Press
- Besloten (Jordi): Jab wordt de eerste eigen Fighting-move van Palpaca ("Doe maar Jab maar geen 40 power"), Showstopper wordt de signature van Cholucha, Flying Press komt in de learnset, Rock Head "goed icm submission". In `POKEMON.md`. Learnset ronde 2 voorgelegd (meer status-moves, Counter voor de hele lijn, alle grappling-moves).

### [v.0.0.1344] - Palpaca-lijn: status-moves en learnset ronde 3
- Jordi kiest Block voor Llamauler, Coaching, Curse, Follow Me en Amnesia voor Cholucha, Water Gun (spuuggrap) bij Palpaca in de lv 10–19; Comet Punch (Cosmic) en Karate Chop erin. Learnset ronde 3 als concept in `POKEMON.md`.

### [v.0.0.1345] - Palpaca-lijn: Stamina en Rock Head
- Jordi: "Stamina en Rock Heaed". Hele lijn: Stamina (slot 1) en Rock Head (slot 2), in `fu_data.json` en de ROM. `make -j4` en `make battlesim` bouwen.

### [v.0.0.1346] - Nocticue-lijn: Pokédex, categorie en abilities in de ROM; nieuw statvoorstel
- Gekozen (Jordi): Pokédex Nocticue A, Moonkey A, Curiqui A; categorieën Staring, Half Moon, Herbalist; abilities Triage en Healer ("Triage en Healer als abilities"). In `fu_data.json` en de ROM (generator opnieuw gedraaid).
- Stats afgekeurd (Jordi: "100 sp atk is te hoog [...] dan klopt het niet dat sp atk de 1 na hoogste stat is"; "vergelijkbaar met de chansey line, maar dan niet zo overdreven"). Ter vergelijking uit de repo: Happiny 100/5/5/15/65/30, Chansey 250/5/5/35/105/50, Blissey 255/10/10/75/135/55.
- Nieuw voorstel (HP/Atk/Def/SpA/SpD/Spe): Nocticue 80/20/40/40/75/55 (310), Moonkey 100/30/50/55/100/70 (405), Curiqui 130/35/65/70/135/90 (525). Nog niet in de ROM.
- Jordi: "als die offensief te zwak wordt, is het niet leuk om een playthrough te doen, maar uiteraard kunnen we ook moves toevoegen zoals grass knot die minder afhankelijk zijn van stats" (in `POKEMON.md`, voor de moves).
- Jordi: "en curiqui moet een signature move krijgen" (in `POKEMON.md`).

### [v.0.0.1347] - Bandolingo-lijn: stats, ability en Pokédex in de ROM
- Jordi: "Pickpocket, stats goed, bandolingo B, coathief A, Vigiloot B. Coathief Bandit, de rest goed".
- In `fu_data.json` en de ROM (generator opnieuw gedraaid): ability Pickpocket voor de hele lijn; stats Bandolingo 45/60/45/35/40/85, Coathief 65/90/60/40/55/95, Vigiloot 80/120/70/45/85/125 (HP/Atk/Def/SpA/SpD/Spe); categorieën Scavenger, Bandit, Vigilante; Pokédex Bandolingo B, Coathief A, Vigiloot B (teksten in v0.0.1341). Vastgelegd in `POKEMON.md`.
- Nog voorlopig: geslacht, moves, lengte/gewicht.

### [v.0.0.1348] - Bandolingo-lijn: voorstellen tweede ability en signature Vigiloot
- Jordi: "2 abilities moeten, vigiloot moet een signature move krijgen".
- Tweede ability (voorstel): A Tough Claws (de klauwen), B Unburden (snelheid na itemverlies), C Super Luck ("berekenend").
- Signature Vigiloot (voorstel, namen vrij in de repo): A **Smash and Grab** (Dark, 70, contact: steelt het item en wisselt daarna, het oude idee "graaien en wegwezen"); B **Share the Loot** (Dark, 80, contact: steelt het item; de gewonde partner met de laagste HP herstelt 1/4); C **Night Heist** (Dark, 80, contact: kritiek gegarandeerd in de eerste beurt dat Vigiloot in het veld staat: "als je ze ziet is het vaak al te laat").

### [v.0.0.1349] - Cuyby-lijn: lore
- Lore van Cuyby en Cuychu (Jordi) letterlijk in `docs/concept/POKEMON.md` → Cavia; verwijzing in beide SPEC's. "Sielo" komt nergens voor; navragen.

### [v.0.0.1350] - Nocticue-lijn: stats in de ROM
- Jordi: "Stats zijn goed, zet ze in de ROM". Nocticue 80/20/40/40/75/55, Moonkey 100/30/50/55/100/70, Curiqui 130/35/65/70/135/90 (HP/Atk/Def/SpA/SpD/Spe) in `fu_data.json` en de ROM (generator opnieuw gedraaid).
- `make -j4` en `make battlesim` bouwen.

### [v.0.0.1351] - Regionaam Sielo terug in main
- De regionaam **Sielo** (Jordi, 4 dec, v0.0.1018) stond alleen op de losse branch `claude/focused-planck-h4qh4b`, die een andere geschiedenis heeft en nooit in `main` kwam. Overgezet naar `REGIO.md`, CLAUDE.md en de Cuyby-lore in `POKEMON.md`; les in `docs/lessen/AGENTS.md`.
- Nog na te lopen: wat er verder alleen op die branch staat (v0.0.1018–v0.0.1027: o.a. volgers en zes systemen eruit, ruilen, Cosmic-type, Datol Berry, Minior-buff/Fairy-nerf). Veel daarvan is later op `main` opnieuw gedaan.

### [v.0.0.1352] - Branch van 27 nov–8 dec nagelopen
- `claude/focused-planck-h4qh4b` (afgesplitst ±27 nov, laatste commit 8 dec) vergeleken met `main`. Al op `main`: Cosmic, Deoxys/Arceus, Datol Berry, popupfix, Minior/Fairy (v0.0.1155), nu ook Sielo. Achterhaald: de icoonproeven van 28–29 nov (nu `ICOON_WERKWIJZE.md`) en "echte plaatsnamen als werknamen" (regels van 9 dec).
- Alleen op die branch: stap 8 + 8d, volgers en de zes slapende systemen, Keccles' partnerteam, Hoenn-ruilen, debugmenu "Battle test" (v0.0.1015–1021; Jordi 18 dec: "stap 8 is niet boeiend voor nu") en `docs/concept/STAPPENPLAN.md` (voorstel Claude, fases tot de beta). Stand van zaken in CLAUDE.md gecorrigeerd: stap 8 is besloten, niet open.

### [v.0.0.1353] - Bandolingo-lijn: Super Luck als tweede ability
- Jordi: "super luck". In `fu_data.json` en de ROM: Pickpocket / Super Luck voor Bandolingo, Coathief en Vigiloot. Game en battle sim bouwen.
- Signature Vigiloot nog open; Jordi: "pokemon moves hebben nooit meer dan 2 woorden toch?" (wel: o.a. High Jump Kick, Roar of Time, Make It Rain, Double Iron Bash; max. 16 tekens).

### [v.0.0.1354] - Nocticue-lijn: learnset ronde 1 en signature-voorstellen Curiqui
- Concept learnset en drie voorstellen voor de signature van Curiqui (Herbal Gift, Vine Swing, Wild Growth) in `docs/concept/POKEMON.md`; nog niets gekozen.
- Opgemerkt: Triage geeft in deze code alleen moves met `healingMove` +3 prioriteit (Heal Pulse wel; Absorb, Giga Drain, Pollen Puff niet).

### [v.0.0.1355] - Nocticue-lijn: Herbal Gift gekozen, learnset ronde 2
- Signature Curiqui: Herbal Gift (Jordi: "Herbal Gift akkoor"); Grass, status, doelwit of gebruiker heelt 50% en wordt van zijn status genezen. Nog in de code te bouwen.
- Ronde 1 afgekeurd (feedback letterlijk in `POKEMON.md`). Ronde 2 in `POKEMON.md`: Nocticue staren en licht helen, Moonkey nacht/maan (Stardust, Dazzling Gleam, Moonblast, Cosmic Power, Recover), Curiqui alleen Grass-moves waarbij planten ontstaan; met drie builds.
- Les in `docs/lessen/TRAINERS.md`: learnsets vanuit lore en builds.

### [v.0.0.1355] - Share the Loot (signature Vigiloot)
- Jordi: "Share the Loot prima, maar is dat niet wat dubbelop met Pickpocket?" → nieuwe versie: "Share the Loot zo, met healen van de bank".
- `MOVE_SHARE_THE_LOOT` / `EFFECT_SHARE_THE_LOOT`: Dark, 80 power, 100%, 15 PP, fysiek, contact. Slaat het item van het doelwit weg (zelfde regels als Knock Off, ook Sticky Hold; zonder de ×1,5); Vigiloot houdt het niet. Daarna herstelt de Pokémon met de laagste HP-verhouding uit het eigen team 1/4 van zijn max. HP, ook als die op de bank zit ("X got a share of the loot!"). Geen item weggeslagen = geen heal; niemand gewond = alleen het wegslaan. Animatie: Knock Off (+ Wish-heal bij een actieve Pokémon).
- Tests in `test/battle/move_effect/share_the_loot.c` (3/3 geslaagd). Game en battle sim bouwen. Nog niet in de learnset van Vigiloot (learnsets in overleg).

### [v.0.0.1356] - Nocticue-lijn: learnset ronde 3
- Jordi: "Waarom leert alleen Nocticue psychic? Zorg dat dit consistenter is. Calm Mind, Stored Power goed. Curiqui leert ook opeens moves niet meer die moonkey wel leert. Grassy Terrainn ook erbij, verder niks weg".
- Ronde 3 in `docs/concept/POKEMON.md`: elke move van een eerdere fase op hetzelfde level in de volgende fase; Moonkey en Curiqui voegen alleen toe. Niets weggehaald.
- Frenzy Plant eruit (Jordi: "En ik mis nog een echt sterke cosmic move bij Curiqui, ipv frenzy plant, want daar heb je niks aan"); kandidaten Meteor Beam, Gamma Burst, Implosion in `POKEMON.md`.

### [v.0.0.1357] - Nocticue-lijn: Gamma Burst; level 0-moves
- Curiqui lv 56 Gamma Burst (Jordi: "Gamma Burst erbij").
- In `docs/lessen/TRAINERS.md`: Jordi: "level 0 moves heel gebruikelijk zijn gweorden in de latere gens, je kan vanuit het menu move relearnen".

### [v.0.0.1358] - Curiqui: level 0-moves (voorstel)
- Jordi: "Geef Curiqui ook wat level 0 moves". Voorstel in `POKEMON.md`: bij de evolutie Herbal Gift, Magical Leaf, Leech Seed en Ingrain (eerst lv 38, 41 en 48); Grass Knot 44, Grassy Terrain 52 en Gamma Burst 56 blijven.

### [v.0.0.1359] - Bandolingo-lijn: learnset ronde 1
- Concept learnset (Bandolingo, Coathief, Vigiloot) met drie builds voor Vigiloot in `docs/concept/POKEMON.md`; nog niets in de ROM.

### [v.0.0.1360] - Cuyby-lijn: voorstellen stats, ability en Pokédex
- Voorstel stats (HP/Atk/Def/SpA/SpD/Spe), tweefasige Normal-lijn: Cuyby 55/30/50/30/45/50 (260; Lechonk 254, Bidoof 250); Cuychu 100/70/115/45/95/45 (470; vergeleken met vanilla Linoone/Furret, fout: in de repo zijn Linoone 485, Furret 465, Oinkologne 489, Bibarel 410, Zigzagoon 285). Cuyby zwak in gevechten; Cuychu traag en stevig door de vacht.
- Ability (twee slots, zoals bij de Palpaca-lijn; kandidaten uit de repo): Cute Charm ("May infatuate on contact.") bij het schattige uiterlijk; Fluffy ("Halves contact, heat hurts."), Fur Coat ("Halves physical damage.", erg sterk) of Overcoat ("Blocks weather and powder.") bij de vacht van Cuychu; Keen Eye ("Accuracy can't be lowered.") bij de ogen die door de vacht kijken; Run Away ("Enables a sure getaway.") bij gevechten ontlopen.
- Voorstellen Pokédex (keuze open):
  - Cuyby A: "Cuyby roam freely through towns, for\nthey are peaceful by nature. Few trainers\nhave the heart to battle one once it\nlooks up at them."
  - Cuyby B: "Small, sweet and gentle, Cuyby are\nadored wherever they live. Poor fighters,\nthey avoid most battles with their cute\nlooks alone."
  - Cuychu A: "Its messy coat shields it from attacks\nand harsh weather alike. In dry grass,\nCuychu is easily mistaken for a haystack."
  - Cuychu B: "Its long fur covers its eyes, yet Cuychu\nsees just fine: its eyes are trained to\npeer through and past the strands."
  - Categorieën: Cuyby "Guinea Pig" of "Cuddle"; Cuychu "Haystack" of "Shaggy".
- Open: type Cuychu (Normal of Normal/Grass, POKEMON.md), evolutielevel.

### [v.0.0.1361] - Curiqui: lv 1-moves (voorstel)
- Jordi: "Of lvl 1 moves bedoel ik, lvl 0 is bij evolutie toch? alleen herbal gift". Bij de evolutie alleen Herbal Gift; Magical Leaf 38, Leech Seed 41, Ingrain 48 terug. Voorstel lv 1: Moonlight, Aromatherapy, Jungle Healing, Lunar Blessing, Helping Hand, Trick.

### [v.0.0.1362] - Bandolingo-lijn: learnset ronde 2
- Jordi: "allemaal goed, maar het zijn hele korte learnsets". Ronde 2 houdt alles op hetzelfde level en vult aan (Bandolingo 21, Coathief 33, Vigiloot 46 moves) in `docs/concept/POKEMON.md`; nog niet in de ROM.

### [v.0.0.1363] - Zes fysieke Cosmic-moves in de code
- Jordi koos sterk "Re-Entry is vet, Moonfall ook en Supernova" en midden "Barycenter, Liftoff en Gravity Assist"; Cosmic sterk tegen snelle Pokémon "via de moves" (geen typeregel).
- Re-entry (120/100, contact, 1/3 terugslag, 10% brandwond, ontdooit, PP 15), Moonfall (100/85, hoge crit, PP 5), Supernova (130/100, contact, eigen Def/Sp. Def −1, PP 5), Gravity Assist (80/100, contact, schade met de Speed van het doelwit (incl. stages) i.p.v. eigen Atk; nieuw `EFFECT_GRAVITY_ASSIST`, PP 10), Barycenter (70/100, contact, ruilt Speed na een treffer; nieuw `MOVE_EFFECT_SPEED_SWAP`, PP 10), Liftoff (75/100, contact, doelwit zweeft 3 beurten zoals Telekinesis; nieuw `MOVE_EFFECT_TELEKINESIS`, PP 15). Tests `cosmic_moves_4.c` (13, allemaal geslaagd). Animaties voorlopig hergebruikt; eigen animaties volgen.

### [v.0.0.1364] - Bandolingo-lijn: learnset in de ROM
- Jordi: "je bent alleen niet consistent, bandolingo kan moves leren die coathief niet kan leren, etc. Dat moet nog erbij, verder alle keuzes prima". Learnsets voluit per fase in `POKEMON.md`; elke fase heeft alle moves van de vorige op hetzelfde level, Beat Up (evolutie Coathief) staat bij Vigiloot op lv 1. Bandolingo 21, Coathief 33, Vigiloot 46 moves.
- In `fu_data.json` (`levelUp`), `gen_9.h` en `all_learnables.json`. Evoluties nog voorlopig (lv 16/36). Game en battle sim bouwen.
- Jordi: "En geef Vigiloot ook lvl 1 moves, noteer ook dat we dat voor elke final evo doen": regel in `docs/lessen/TRAINERS.md`; voorstel lv 1-moves Vigiloot volgt.

### [v.0.0.1365] - Cuyby-lijn: stats, abilities en Pokédex in de ROM
- Jordi: "Cute Charm en FLuffy", "Cuyby B", "Cuychu A", "Cuychu mag naar 490".
- Cuyby 55/30/50/30/45/50 (HP/Atk/Def/SpA/SpD/Spe, 260; voorstel, geen opmerking van Jordi); Cuychu 105/75/120/45/100/45 (490; verdeling Claude: het voorstel van 470 met +5 HP/Atk/Def/SpD).
- Beide: Cute Charm (slot 1) en Fluffy (slot 2). Dex-teksten Cuyby B en Cuychu A, in `fu_data.json` en de ROM.
- Open: categorie (Cuyby "Guinea Pig"/"Cuddle", Cuychu "Haystack"/"Shaggy"), type Cuychu (Normal of Normal/Grass), evolutielevel, moves.
- `make -j8` en `make battlesim -j8` bouwen.

### [v.0.0.1366] - Jab en Showstopper in de code
- **Jab** (`MOVE_JAB`, `EFFECT_JAB`): Fighting, fysiek, 30 power, 100 acc, 30 PP, contact, punch. Na een rake Jab ("Palpaca is setting up a combo!") doet de volgende move die de gebruiker gebruikt dubbele power als het een punch-move is. Het effect geldt voor precies die ene volgende move en vervalt daarna altijd (ook bij een niet-punch of een status-move); wisselen of flauwvallen wist het (volatile `jabCombo`). Een gemiste/geblokte Jab zet geen combo. Een move die niet gebruikt wordt (verlamd, slaapt, terugdeinzen) gebruikt de combo niet op. Jab na Jab: de tweede Jab is zelf een punch en doet dus 60. Multi-hit (Comet Punch): elke treffer dubbel; omzetten naar alleen de eerste treffer = `FU_JAB_ELKE_TREFFER` op FALSE in `src/battle_util.c` (open voor Jordi).
- **Showstopper** (`MOVE_SHOWSTOPPER`, `EFFECT_SHOWSTOPPER`, signature Cholucha): Fighting, fysiek, 80 power, 100 acc, 10 PP, contact. x1,5 als de vorige move die de gebruiker sinds het inwisselen gebruikte een andere was; geen bonus als eerste move na het inwisselen of na Showstopper zelf (volatile `showstopperPrev`).
- Animaties (`data/battle_anim_scripts_fu_g.s`, `src/battle_anim_fu_g.c`): Jab = korte stap naar voren, rode bokshandschoen, klein inslagje, het doelwit schokt, daarna licht de gebruiker kort goud op met een sterretje (±0,9 s). Showstopper = lichten uit, schijnwerper op de gebruiker, confetti en applaus, pose; hoge sprong uit beeld, flits in de lucht, duik op het doelwit (sprong/duik/inslag/salto van Hero Dive, zonder komeet), witte flits, gouden schokgolven en sterretjes, het doelwit wordt platgedrukt, salto terug onder applaus (±3,3 s). GIF's (speler- en tegenstanderkant): `docs/concept/moves/jab/jab.gif`, `docs/concept/moves/showstopper/showstopper.gif`.
- Getest: `test/battle/grounded/fu_jab_showstopper.c` (9 tests: waarden, punch dubbel, niet-punch/status-move geen bonus en combo weg, wissel wist de combo, mis = geen combo, Comet Punch elke treffer, Showstopper met/zonder vorige andere move, wissel reset). `cosmic_moves_3.c` (Hero Dive) blijft slagen. `make` en `make battlesim` bouwen. Nog niet in learnsets.

### [v.0.0.1367] - Palpaca-lijn: learnset en evoluties in de ROM
- Jordi: "learnset is goed, zet hem in de rom". Learnset ronde 3 (zie `POKEMON.md`) voor Palpaca, Llamauler en Cholucha in `fu_data.json` en de ROM, met Jab (lv 3) en Showstopper (evolutiemove Cholucha). Jab verdubbelt alle treffers van een multi-hit punch (Jordi: "Alle treffers").
- Cholucha krijgt op lv 1 ook Taunt, Block en Circle Throw (Jordi: "Level 1 moves bedoel ik"); Taunt staat niet meer op lv 39.
- Evoluties: Palpaca → Llamauler lv 16, Llamauler → Cholucha lv 36. `fu_soorten.py` kent nu het veld `evolutions`.
- Bij het mergen met main (fysieke Cosmic-moves gebruikten al `fu_e`/`fu_f`) zijn de animatiebestanden van Jab en Showstopper hernoemd naar `battle_anim_scripts_fu_g.s`, `src/battle_anim_fu_g.c`, `include/battle_anim_fu_g.h`.

### [v.0.0.1368] - Nocticue-lijn: learnsets en Herbal Gift in de ROM
- Jordi: "Goed, in de ROM". Learnsets van Nocticue, Moonkey en Curiqui (ronde 3 + lv 1-moves van Curiqui) in `fu_data.json` en de ROM; evolutiemoves op lv 0 (Moonkey Moonlight, Curiqui Herbal Gift).
- **Herbal Gift** (`MOVE_HERBAL_GIFT`, `EFFECT_HERBAL_GIFT`): Grass, status, 10 PP, doelwit gebruiker of partner; heelt 1/2 en geneest de status; faalt bij volle HP zonder status; healing move (Triage +3). AI gebruikt hem bij lage HP of een status. Animatie voorlopig Jungle Healing. Test: `test/battle/grounded/herbal_gift.c` (5/5).
- `make -j4` en `make battlesim` bouwen. Vrij: ±15,0 MB.

### [v.0.0.1368] - Cuyby-lijn: categorie en type
- Jordi: "Guinea Pig en Haystack, cuychu normal, maar krijgt wel wat grass moves". Categorieën in de ROM; Cuychu blijft puur Normal (stond al zo). Grass-moves komen bij de movepool.
- `make -j8` en `make battlesim -j8` bouwen.

### [v.0.0.1369] - Vigiloot: lv 1-moves; coverage Bandolingo-lijn
- Jordi: "allemaal": Vigiloot leert op lv 1 ook Bestow, Comeuppance, After You, Quick Guard en Fake Tears (51 moves). In de ROM; game en battle sim bouwen.
- Coverage (typetabel uit de repo): de level-up-aanvalstypes (Dark, Normal, Steel, Flying, Bug, Ghost) raken 9 types supereffectief en geen enkel type of dubbeltype resist ze allemaal. Zwakke plek Fairy: alleen Metal Claw (50) raakt die supereffectief. TM-opties voor later (Ungrounded-TM-lijst): Close Combat/Brick Break, Poison Jab, Iron Head, Stone Edge, Play Rough.

### [v.0.0.1370] - Ruggen: consistentiecontrole
- Jordi: animaties van Jab en Showstopper goed. Vraag: kloppen de ruggen van Palpaca en Cholucha? Nee: oppervlak rug/front 0,84 en 0,73 (Llamauler 1,35; gen 1–3 mediaan 1,32). Batch 01 (eerste ruggen) is met een oudere omzetting gemaakt en Gemini tekende ze klein; ook op het echte raster van het Gemini-beeld blijft het 1,09 en 0,88.
- Alle ruggen gemeten en per lijn in een gevecht gezet (`rug_af/gevecht/consistentie_lijnen.png`, `meet_consistentie.py`): in 24 lijnen is een evolutie kleiner dan de vorm ervoor. Oorzaak: elke rug los in Gemini gemaakt; de grootte volgde Gemini, niet de front. Les in `docs/lessen/GRAPHICS.md`. Wacht op Jordi.

### [v.0.0.1371] - Lore Kiskiddo-lijn
- Jordi's lore voor Kiskiddo, Princadee en Sunperor letterlijk in `docs/concept/POKEMON.md` (Koningstiran-lijn). Pokédex-entries en categorieën liggen als voorstel A/B bij Jordi.

### [v.0.0.1372] - Bandolingo-lijn: Fairy-coverage via TM's
- Jordi: "Later met TM's". Vastgelegd in `POKEMON.md` (kandidaten Poison Jab, Iron Head, Close Combat/Brick Break, Stone Edge, Play Rough); Stand van zaken bijgewerkt.

### [v.0.0.1373] - Nocticue-lijn: evoluties
- Jordi: "16 en 34". Nocticue → Moonkey op lv 16, Moonkey → Curiqui op lv 34 (`fu_data.json`, ROM).

### [v.0.0.1374] - Cuyby evolueert op level 20
- Jordi: "Level 20". `EVO_LEVEL, 20` Cuyby → Cuychu in `fu_data.json` en de ROM. `make -j8` en `make battlesim -j8` bouwen.

### [v.0.0.1375] - Kiskiddo-lijn: Pokédex en categorieën
- Jordi: "Kiskiddo B messenger, Princadee A, Sunperor B sun king". Categorieën Messenger, Crown Prince en Sun King met de gekozen entries in `fu_data.json` en de ROM (`fu_soorten.py`); tekst ook in `docs/concept/POKEMON.md`.

### [v.0.0.1376] - Cuyby-lijn: learnset concept ronde 1
- Concept learnset Cuyby (21 moves) en Cuychu (41) met drie builds in `docs/concept/POKEMON.md` → Cavia; nog niet in de ROM.

### [v.0.0.1377] - Animaties fysieke Cosmic-moves ronde 1
- Eigen animaties voor Re-entry (omhoog, close-up met hitteschild, inslag, verkoold terug), Moonfall (maanbrok valt uit een sterrenhemel), Supernova, Gravity Assist, Barycenter (dubbelster om een lichtend middelpunt, Speed-stromen kruisen) en Liftoff (`data/battle_anim_scripts_fu_e/f.s`, nieuwe graphics `fu_moon_chunk.png`, `fu_heat_shield.png`).
- Jordi: Re-entry, Moonfall en Barycenter goed ("verder vind ik ze tof"; Re-entry: "bij re-entry is het niet heel erg"). Gravity Assist en Liftoff: "graag zonder dat de sprite van plek verandert, dat ziet er met de rug gek uit"; Supernova: "graag zonder dat de sprite beweegt, dat ziet er gek uit omdat de onderkant dan duidelijk geknipt eruit ziet". Ronde 2 loopt.

### [v.0.0.1378] - Bandolingo-lijn: evoluties lv 17 en 37
- Jordi: "level 17 en 37". Bandolingo → Coathief op lv 17, Coathief → Vigiloot op lv 37 (`fu_data.json` `evolutions`, generator opnieuw gedraaid). Game en battle sim bouwen.

### [v.0.0.1379] - Cuyby-lijn: learnset concept ronde 2
- Feedback Jordi verwerkt (Leech Seed, Ingrain, Last Resort weg; Cuychu niet meer elk level een move; meer coverage: Ice Fang, Thunder Fang, Crunch, Super Fang). Cuyby 20, Cuychu 42 moves in `docs/concept/POKEMON.md`; nog niet in de ROM.

### [v.0.0.1380] - Herbal Gift: eigen animatie
- Jordi: "Maak een eigen animatie voor Herbal Gift". `gBattleAnimMove_HerbalGift` in `data/battle_anim_scripts_fu_h.s`: achtergrond kleurt groen, wortels groeien uit het niets rond Curiqui, bloemen en bladeren dwarrelen rond, genezende bolletjes, genezingsbellen en glinsters op het doelwit. Bestaande bouwstenen (Ingrain, Floral Healing, Aromatherapy); `CreateIngrainRoots`, `CreateIngrainOrbs` en `FloralHealingSpores` zijn nu globaal.
- GIF: `docs/concept/moves/herbal_gift/herbal_gift.gif` (±7 s). Nieuw hulpmiddel `tools/grounded/maptools/movegif.py` (move-animatie in een echt gevecht als GIF opnemen).
- `make -j4` en `make battlesim` bouwen; Herbal Gift-tests 5/5.
- Jordi: "zorg dat het ongehoorzaam ding nooit meer gebeurt in tests". `testrom.py` zet nu vóór elk debugscript alle acht badges (ook `movegif.py` en `run.py` gaan daardoorheen); les in `docs/lessen/TESTEN.md` aangescherpt (lv ≤ 10 was niet genoeg).

### [v.0.0.1381] - Kiskiddo-lijn: abilities
- Jordi: "Drought is wel prima, voor de rest abilities goed". Kiskiddo Keen Eye/Frisk, Princadee Keen Eye/Intimidate, Sunperor Drought in `fu_data.json` en de ROM. Evolutie Princadee → Sunperor zodra Princadee de signature move van Sunperor leert (lv 45); die move moet nog ontworpen worden (`POKEMON.md`).

### [v.0.0.1382] - Palpaca-lijn: TM-compatibiliteit
- Jordi: "ja" op de TM-lijst. Palpaca, Llamauler en Cholucha: Drain Punch, Brick Break, Bulk Up, Close Combat, Taunt, Fake Out, Earthquake, Dig, Rock Tomb, Stone Edge, High Horsepower, Poison Jab, Knock Off, Iron Head, Wild Charge, Toxic, Hidden Power, Sunny Day, Rain Dance, Protect, Return, Double Team, Facade, Secret Power, Rest, Substitute, Strength, Rock Smash. Automatisch erbij: Dim Mak (via Drain Punch), Rolling Thunder (Cholucha, via High Jump Kick) en tutor-moves uit de learnset (Body Slam, Counter, Seismic Toss).
- `fu_data.json` kent nu het veld `tm`; `fu_soorten.py` zet daarmee `all_learnables.json` (level-up + egg moves + TM's). `make -j4` en `make battlesim` bouwen.

### [v.0.0.1383] - Kiskiddo evolueert op level 18
- Jordi: "je suggestie voor kiskiddo evo was goed". Kiskiddo → Princadee op lv 18 in `fu_data.json` en de ROM.

### [v.0.0.1384] - Cuyby-lijn: learnset in de ROM
- Jordi: "Zet hem in de ROM". Learnset ronde 2 (Cuyby 20, Cuychu 43 regels: Cotton Guard bij de evolutie op lv 0 en op lv 1) in `fu_data.json` en de ROM. Egg moves nog leeg. Op de vraag over graven: geen Dig ("dan is die prima").
- `make -j8` en `make battlesim -j8` bouwen.

### [v.0.0.1385] - Supernova, Gravity Assist en Liftoff ronde 2
- Alle drie opnieuw zonder dat de Pokémon-sprites bewegen (alleen de korte schud van het doelwit). Supernova: rode zon achter de gebruiker, instorting tot een kern die als witte bol naar het doelwit schiet en ontploft, gebruiker grauw van uitputting. Gravity Assist: een komeet (de vaart van de gebruiker) slingert twee keer om het doelwit en knalt erop. Liftoff: lanceerring, ontsteking met lanceerrook en een lichtstraal omhoog, daarna schuift de ruimte naar beneden zodat het doelwit lijkt op te stijgen en zwevend blijft hangen.
- Alle drie ronde 2 goedgekeurd (Jordi, 20 dec: "allemaal prima").

### [v.0.0.1386] - Details Cosmic-moves bevestigd
- Docking onder Heal Block, Event Horizon met Magic Guard/Ghost en contact van Shooting Star en Orbit blijven zoals gebouwd (Jordi: "Die keuzes zijn goed zo"); vastgelegd in `COSMIC.md`.

### [v.0.0.1387] - Cuyby-lijn: egg moves en TM-compatibiliteit
- Jordi: "fix maar vast". Voorstel van Claude, meteen in de ROM (aanpasbaar):
  - Egg moves: Present, Teatime, Copycat, Endure, Sweet Scent, Cotton Spore.
  - TM/HM's (Cuyby en Cuychu): Toxic, Hidden Power, Sunny Day, Rain Dance, Protect, Return, Double Team, Facade, Secret Power, Rest, Substitute, Hyper Beam, Bullet Seed, Earthquake, Thunder Wave, Light Screen, Reflect, Baton Pass, U-turn, Play Rough, Fake Out, Cut, Strength, Rock Smash. Geen Dig (cavia's graven nauwelijks).
- `make -j8` en `make battlesim -j8` bouwen.

### [v.0.0.1388] - Ruggen: kopgrootte, 13 soorten opnieuw in de werkbank
- Jordi: "het gaat dan ook om grootte van het hoofd", "vergelijk dat met sprites die niet door ons gemaakt zijn". Vel front | rug van onze lijnen (`rug_af/gevecht/kop_ons.png`) en echte gen 3-lijnen (`kop_echt_gen3.png`). In Gen 3 is de rug een vergroting van de front; zoom (√ oppervlak rug/front) echte lijnen: eerste vorm 1,05–1,51, laatste vorm meestal 0,90–1,14.
- "Alle te kleine opnieuw", "de te grote ook": 13 nieuwe rugprompts met een vaste kopgrootte t.o.v. de front en een Gen 3-kader (`pakketten/nieuwe_zoom.py`; oude prompt blijft als "Rug (oud: grootte)"). Groter: Palpaca (1,4×), Cholucha (1,3×), Coathief (1,25×), Moonkey (1,6×), Sunperor, Blasphlamous, Pyrowyrm, Singulord (1,2×), Hexpress (1,3×), Supernyx (1,15×). Kleiner: Cuyby (1,4×), Stellet en Pitaling (1,35×).
- Werkbank bijgewerkt; de zes batch 01-/proefseriesoorten uit `GOEDGEKEURD` in `maak_data.py`, status van de andere zeven weer open. Live prompts van een andere sessie (Buzzquito, Gnometrotter Rock/Grass, Sputnot, Orbiwatch, Cosmodome) ongewijzigd gelaten.
- De B-varianten (Cholucha, Coathief, Moonkey opnieuw omgezet) vallen af (Jordi).

### [v.0.0.1389] - Herbal Gift: animatie korter (ronde 2)
- Jordi: "is 7 seconden niet net wat te lang?" (r1: animatie ±6 s, GIF ±7 s). Ronde 2 ±1,8 s: kortere wortels die tegelijk opkomen, minder bloemen/bladeren, genezende bolletjes eruit, bellen en glinsters overlappen. In de ROM.
- GIF's: `docs/concept/moves/herbal_gift/herbal_gift_r1.gif` en `herbal_gift_r2.gif`.

### [v.0.0.1390] - Ruggen: Gen 3-voorbeelden uit de 13 nieuwe prompts
- Jordi: "de enige bron die we aanleveren is de front sprite, dus daar kan gemini niks mee". De zin "Framed like <Gen 3-soort>'s back sprite" uit de 13 nieuwe rugprompts gehaald (pakketten, `nieuwe_zoom.py` en de werkbank); de kopgrootte t.o.v. de front blijft. Les in `docs/lessen/GEMINI.md`. Nog 34 open prompts noemen Dragonite (`nieuwe_kader.py`, Kunturay); niet gewijzigd.

### [v.0.0.1391] - Cuyby-lijn af
- Jordi over egg moves en TM-lijst: "Nee, prima zo". Cuyby-lijn volledig in de ROM.

### [v.0.0.1392] - movegif.py: hele animatie opnemen
- Jordi: "dit is niet de hele gif toch?" / "gezien er al van alles hangt aan het begin". `movegif.py` wachtte na het kiezen van de move tot ±1 s op een doelkeuze zonder op te nemen; nu neemt hij elk frame op vanaf de keuze en meldt de duur van de animatie.
- Opnieuw opgenomen: Herbal Gift r1 7,4 s, r2 2,9 s (eerder te kort gemeten als ±6 en ±1,8 s). R2 staat in de ROM.

### [v.0.0.1393] - Ruggen: Dragonite uit alle open prompts
- Jordi: "dragonite heeft die geen referentie van, dus dat moet eruit". "framed like Dragonite's back sprite" uit alle 35 open rugprompts gehaald (werkbank, pakketten, `nieuwe_kader.py`); les in `GEMINI.md` aangepast.

### [v.0.0.1394] - Herbal Gift: animatie ronde 2 gekozen
- Jordi: "Ronde 2". De animatie van 2,9 s blijft in de ROM.

### [v.0.0.1395] - Kiskiddo-lijn: stats, Magic Guard en Crown Flare
- Jordi: "Stats goed, Magic Guard en crown flare". Stats Kiskiddo 45/60/40/35/35/70, Princadee 70/90/65/90/65/105, Sunperor 95/80/90/125/105/75; Sunperor Drought/Magic Guard (`fu_data.json`, ROM).
- Nieuwe move **Crown Flare** (`MOVE_CROWN_FLARE`, signature Sunperor): Fire, special, 80 power, 100 acc, 10 PP, verhoogt altijd de Sp. Atk van de gebruiker. Animatie tijdelijk die van Fiery Dance.
- Princadee leert Crown Flare op lv 45 (rest van de learnset nog `// VOORLOPIG`) en evolueert in Sunperor zodra hij hem kent (`IF_KNOWS_MOVE`, zoals Yanmega). `fu_soorten.py` kent nu een vierde veld in `evolutions` (voorwaarde).
- Tests `test/battle/grounded/fu_crown_flare.c` (4/4): waarden, Sp. Atk +1, evolutie Princadee alleen met Crown Flare, Kiskiddo op lv 18.

### [v.0.0.1396] - Zapacha: lore en voorstellen
- Lore van Jordi letterlijk in `POKEMON.md` (nieuwe sectie Zapacha).
- Voorstellen voor categorie, Pokédex en abilities erbij; nog niet in de ROM (wacht op Jordi's keuze).

### [v.0.0.1396] - Bandolingo-lijn helemaal compleet
- Jordi: "maak alles compleet voor de bandolingo lijn" en "en noteer dat dit vanaf nu telkens gebeurt" (regel in `docs/lessen/TRAINERS.md` en de Stand van zaken).
- Geen `// VOORLOPIG` meer bij Bandolingo, Coathief en Vigiloot: geslacht 87,5% mannelijk, catch rate 45, EXP 62/142/265, EV Speed 1/2/3, Medium Slow, Field, 20 cycli, 0,4 m / 4,5 kg, 0,8 m / 16,0 kg, 1,2 m / 38,0 kg (Pokédex-schaal als bestaande soorten van die lengte).
- Egg moves: Baby-Doll Eyes, Tickle, Sand Attack, Last Resort, Super Fang, Yawn. 32 TM's/HM's voor de hele lijn (lijst in `POKEMON.md`), o.a. Poison Jab, Iron Head en Play Rough tegen Fairy.
- Game en battle sim bouwen.

### [v.0.0.1397] - Ruggen: Singulord minder geknipt, Blasphlamous-staart
- Singulord: rug geknipt op 54 rijen i.p.v. 42 (Claude koos, Jordi: "Singulord mag jij kiezen"): meer lijf in beeld, maat 1,04× de front (echte Gen 3-eindvormen 0,90–1,14). In `rug_af/`, `bouw.py` (KNIP) en `graphics/pokemon/singulord/back.png`; uit de werkbank (status af).
- Blasphlamous: kop was qua grootte goed (lage meting kwam door het knippen), maar "de vlam zit niet vast aan het uiteinde van de staart" (Jordi) → blijft in de werkbank; prompt met een TAIL-alinea (staart één doorlopende lijn tot in de vlam) en de kop even groot als op de front.

### [v.0.0.1398] - Bandolingo-lijn goedgekeurd
- Jordi over de technische waarden, egg moves en TM's: "yes". De lijn is af.

### [v.0.0.1399] - Nocticue-lijn: voorstel TM's, egg moves, lengte/gewicht
- Jordi: "laten we dat doen". Voorstel in `docs/concept/POKEMON.md` (nachtaap-lijn); nog niets in de ROM.

### [v.0.0.1400] - Nocticue-lijn: TM's, egg moves en lengte/gewicht in de ROM
- Jordi: "Goed, in de ROM". TM's (hele lijn 23, Curiqui + Laser Beam, Energy Ball, Bullet Seed, Solar Beam), egg moves Nocticue (Mean Look, Baby-Doll Eyes, Heal Bell, Future Sight, Encore), lengte/gewicht (0,3 m/1,8 kg; 0,7 m/9,5 kg; 1,3 m/32,0 kg) in `fu_data.json` en de ROM. Daarmee is de lijn qua data af.
- `make -j4` en `make battlesim` bouwen.

### [v.0.0.1401] - Palpaca-lijn compleet
- Jordi: "nu palpaca lijn compleet maken". Geen `// VOORLOPIG` meer bij Palpaca, Llamauler en Cholucha (regel in `docs/lessen/TRAINERS.md`).
- Llamauler/Cholucha: catch rate 45, EXP 142/265, EV Attack 2/3, Medium Slow, Field, 20 cycli (Palpaca had dit al: 62, Attack 1). Lengte/gewicht 0,7 m / 18,5 kg, 1,7 m / 115,0 kg, 1,9 m / 140,0 kg (Pokédex-schaal als bestaande soorten van die lengte). Lichaamskleur Llamauler bruin, Cholucha wit.
- Egg moves Palpaca: Double Kick, Stomp, Stockpile, Spit Up, Fire Punch, Bullet Punch, Vacuum Wave. Besluiten in `POKEMON.md` (lamoïden-lijn).

### [v.0.0.1402] - Zapacha: categorie, Pokédex en abilities
- Jordi: "Static, dex A, Static/Electric Surge". Categorie Static, Pokédex A, abilities Static / Electric Surge in de ROM en de battle sim (`fu_data.json`).

### [v.0.0.1403] - Zapacha: technische velden, voorstel stats en learnset
- In de ROM (Claude, naar Emolga/Pachirisu): 50% vrouwelijk, catch rate 200, EXP 150, EV Speed 2, Medium Fast, Field, 20 cycli, 0,4 m / 4,0 kg (Pokédex-schaal als Bandolingo).
- Voorstel stats (A 60/55/55/115/95/70, B 60/80/60/110/80/60), learnset, TM's en egg moves in `POKEMON.md` (Zapacha); wacht op Jordi.

### [v.0.0.1404] - Kiskiddo-lijn compleet
- Jordi: "Thunderbolt ipv focus blast". Learnset ronde 2 + lv 1-coverage voor Sunperor (Energy Ball, Scorching Sands, Thunderbolt, Shadow Ball, Dazzling Gleam) in `fu_data.json` en de ROM: Kiskiddo 26, Princadee 45 (evolutie Flame Wheel), Sunperor 70 (evolutie Mystical Fire). Voluit in `docs/concept/POKEMON.md`.
- Lijn helemaal compleet (geen `// VOORLOPIG` meer): TM-compat, egg moves Kiskiddo, geslacht, catch rate, EXP/EV, groei, egg group, lengte/gewicht en Pokédex-schaal.
- `make` en `make battlesim` bouwen; Crown Flare- en evolutietests 4/4.

### [v.0.0.1405] - Conflictmarkeringen in pokedex_orders.h weg
- Bij het mergen van v0.0.1404 kwamen conflictmarkeringen in `src/data/pokemon/pokedex_orders.h` op main (Zapacha en de Kiskiddo-lijn tegelijk). Markers weg, `fu_soorten.py` opnieuw gedraaid; `make` bouwt. Les in `docs/lessen/AGENTS.md`.

### [v.0.0.1406] - Zapacha: special
- Jordi: "Special goed punt". Besluit en nieuw statvoorstel (60/50/50/115/100/65) in `POKEMON.md`; stats nog niet in de ROM.

### [v.0.0.1407] - Zapacha: rol in-and-out
- Jordi: "Terreinen zetten en weg met volt switch zie ik wel zitten", "Echt een in and out pokemon". In `POKEMON.md`.

### [v.0.0.1408] - Crown Flare: eigen animatie; Focus Blast-TM voor Sunperor
- Jordi: "Focus Blast mag wel als Tm en ja voor crown flare". Sunperor kan de Focus Blast-TM leren (`fu_data.json`).
- Eigen animatie `gBattleAnimMove_CrownFlare` (`data/battle_anim_scripts_fu_h.s`, alleen bestaande sprites): achtergrond zonne-oranje, de gebruiker licht goud op, de kroon laait op in drie steeds bredere vlammengolven, daarna drie vuurballen naar het doelwit. De gebruiker blijft staan. GIF `docs/concept/moves/crown_flare/crown_flare_r1.gif` (2,2 s).
- `make` en `make battlesim` bouwen; Crown Flare-tests slagen.

### [v.0.0.1409] - Crown Flare-animatie goedgekeurd
- Jordi: "Prima". Animatie ronde 1 van Crown Flare blijft zoals hij is; de Kiskiddo-lijn is daarmee helemaal af.

### [v.0.0.1410] - Zapacha compleet
- Jordi: "Charge Beam, Nuzzle ook erbij nog graag. Thunderbolt mis ik nog", "Eerie impulse en grass knot. Sp atk 100".
- Stats 60/50/50/100/65/115 (HP/Atk/Def/SpA/SpD/Spe), learnset (Volt Switch lv 22, Electric Terrain 25, Rising Voltage 43, Thunderbolt 46), TM's en egg moves in de ROM en de battle sim. Geen `// VOORLOPIG` meer.
- Learnset: 1 Thunder Shock · 1 Tail Whip · 4 Quick Attack · 7 Charge · 9 Nuzzle · 11 Thunder Wave · 13 Bite · 16 Double Team · 19 Charge Beam · 22 Volt Switch · 25 Electric Terrain · 28 Electro Ball · 31 Agility · 33 Eerie Impulse · 34 Detect · 37 Scary Face · 38 Grass Knot · 40 Discharge · 43 Rising Voltage · 46 Thunderbolt.

### [v.0.0.1411] - Tillegs-lijn: technische velden
- Tillegs en Harvestilt: catch rate 255/90, EXP 52/158, EV Tillegs Speed 1, Medium Fast, egg group Bug, 15 cycli (naar Kricketot/Surskit/Nincada en Kricketune/Masquerain). Lore en de rest in overleg (`POKEMON.md` → Tillegs-lijn).

### [v.0.0.1412] - Zapacha: geen signature move
- Jordi: "Prima, geen eigen move voor nu". Genoteerd in `POKEMON.md`.

### [v.0.0.1413] - Hummlet-lijn: lore Hummlet
- Lore van Hummlet (Jordi, letterlijk) en de inspiratie van Soulibri samengevat in `POKEMON.md` → Hummlet-lijn. Vleugelslag voorgesteld: 200 keer per seconde.

### [v.0.0.1414] - Tillegs-lijn: categorie, Pokédex, abilities, evolutie
- Jordi: "Evolutie lvl 22", "Crane fly en harvestman, B en A lore", "Tillegs A ability". Tillegs: Crane Fly, Intimidate / Rattled, Pokédex B, evolueert op lv 22 in Harvestilt, EV HP 1 (Jordi: "speed EV ook beetje gek"). Harvestilt: Harvestman, Pokédex A. Beide 50% vrouwelijk; 1,1 m / 3,0 kg en 3,0 m / 85,0 kg.
- Open: stats, Long Reach + nieuwe unieke ability voor Harvestilt, iets unieks voor Tillegs, learnset (`POKEMON.md` → Tillegs-lijn).

### [v.0.0.1415] - Bootoo: lore
- Lore van Bootoo (Jordi, letterlijk) in `POKEMON.md` → Bootoo, met voorstellen voor categorie, Pokédex (gerucht of werkelijkheid) en abilities.

### [v.0.0.1416] - Hummlet-lijn: lore Soulibri en voorstellen
- Lore van Soulibri (Jordi, letterlijk) en voorstellen voor categorie, abilities, stats, evolutie, geslacht en lengte/gewicht in `POKEMON.md` → Hummlet-lijn.

### [v.0.0.1417] - Chiselcub-lijn: lore en technische velden
- Lore van Chiselcub en Mosaguar (Jordi, letterlijk) in `POKEMON.md` → Chiselcub-lijn, met voorstellen voor categorie, Pokédex, abilities, stats, evolutie en lengte/gewicht.
- Chiselcub en Mosaguar: catch rate 190/90, EXP 56/170, Medium Fast, 15 cycli (naar Rockruff/Lycanroc). In de ROM.

### [v.0.0.1418] - Harvestilt: nieuwe ability Plowshare
- Jordi: "Harvestilt Plowshare goede idd. Soort defog bij binnenkomst. Alleen grassy terrain blijft staan", "Geen extra tillegs move".
- Nieuwe ability **Plowshare** (`ABILITY_PLOWSHARE`, "Defogs the field on entry."): bij binnenkomst "Harvestilt plowed up the field!" en het Defog-effect, behalve dat Grassy Terrain blijft staan (`gPlowshareClearing` in `TryDefogClear`); niets op te ruimen = geen popup. Harvestilt: Long Reach / Plowshare.
- Test `test/battle/grounded/fu_plowshare.c` (3 tests geslaagd); `make` en `make battlesim` bouwen.

### [v.0.0.1419] - Chiselcub-lijn: categorie, Pokédex, abilities, stats Mosaguar
- Jordi: "Catch rate niet lager. Rock Cub en Stone Idol. Regenerator en Rock Head beide. Mosaguar 115 speed en 125 def, 95 atk, 70 spdef. Snelle wall is wel eens leuk. Beide b pokedex entry".
- Chiselcub: Rock Cub, Regenerator / Rock Head, Pokédex B. Mosaguar: Stone Idol, Regenerator / Rock Head, Pokédex B, stats 80/95/125/45/70/115 (HP/Atk/Def/SpA/SpD/Spe, 530), EV Defense 2. Catch rate blijft 190/90.
- Open: stats Chiselcub, learnset, evolutie, geslacht, lengte/gewicht, egg group (`POKEMON.md` → Chiselcub-lijn).

### [v.0.0.1420] - Bootoo: categorie en Pokédex
- Jordi: "Pokedex A, Soul Gazer. Shadow Tag goed maar misschien een nieuwe unieke ability". Bootoo heet nu in de ROM categorie Soul Gazer, met Pokédex A (het gerucht van tien jaar ongeluk).
- Voorstellen voor een nieuwe unieke ability (Ill Omen, Soul Stare, Infinity Maw) in `POKEMON.md` → Bootoo; abilities nog open.

### [v.0.0.1421] - Tillegs-lijn: stats
- Jordi: "Stats prima, tidy up ook". Tillegs 60/60/55/30/45/25, Harvestilt 105/120/100/40/85/40 (HP/Atk/Def/SpA/SpD/Spe), EV Harvestilt Atk 2. In de ROM en de battle sim. Learnset ronde 2 (met Rock Tomb i.p.v. Leech Life/Rapid Spin) in `POKEMON.md`; extra Bug-moves voorgesteld.

### [v.0.0.1422] - Hummlet-lijn: categorie, Pokédex, evolutie
- Jordi: "Hummingbird en messenger", "Pokedex beide A", "Evo 26 in de nacht", Soul-Heart voor Soulibri (niet te sterk), geen Punk Rock, geen Speed Boost, Soulibri hogere BST en special sweeper.
- In de ROM: Hummlet (Hummingbird, stats 40/30/35/60/45/85) evolueert op lv 26 's nachts in Soulibri (Messenger); Pokédex A; 50% vrouwelijk; 0,2 m / 0,5 kg en 0,6 m / 2,0 kg; catch rate 190/45, EXP 55/172, EV Speed 1 / Sp. Atk 2, Medium Fast, Flying, 15 cycli.
- Open: abilities, Soulibri-stats, learnset, TM's, egg moves.

### [v.0.0.1423] - Chiselcub-lijn: stats Chiselcub, evolutie, geslacht
- Jordi: "Chiselcub stats goed, evolutie lv 30, 50% vrouwelijk". Chiselcub 50/60/60/30/40/50 (HP/Atk/Def/SpA/SpD/Spe, 290), EV Defense 1, evolueert op lv 30 in Mosaguar; beide 50% vrouwelijk.
- Open: learnset, TM's, egg moves, lengte/gewicht, egg group (`POKEMON.md` → Chiselcub-lijn).
### [v.0.0.1424] - Picapau-lijn: lore en technische velden
- Lore van Jordi voor Picapau en Picaraio letterlijk in `POKEMON.md` (nieuwe sectie Picapau-lijn), met voorstellen voor categorie, Pokédex, abilities, stats, evolutie en egg group (keuze open).
- In de ROM en de battle sim (naar Pikachu/Raichu): catch rate 190/75, EXP 112/243, Medium Fast, 10 cycli (`fu_data.json`).

### [v.0.0.1425] - Hummlet-lijn: abilities
- Jordi: "Abilities A". Hummlet Early Bird / Infiltrator, Soulibri Soul-Heart / Infiltrator. In de ROM en de battle sim.
- Soul-Heart-berekening voor de Soulibri-stats in `POKEMON.md` → Hummlet-lijn.

### [v.0.0.1426] - Chiselcub-lijn: lengte/gewicht en egg groups
- Jordi: "Ja, mineral ook". Chiselcub 0,5 m / 40,0 kg, Mosaguar 1,4 m / 180,0 kg; egg groups Field/Mineral. Open: learnset, TM's, egg moves.

### [v.0.0.1427] - Bootoo: nieuwe ability-voorstellen
- Jordi: Ghost-moves doen Bootoo al niets (Soul Stare vervalt). Uitleg Shield Dust/Covert Cloak tegenover Ill Omen, en nieuwe voorstellen (Soul Gaze, Ill Fate, Haunting Stare) in `POKEMON.md` → Bootoo.

### [v.0.0.1428] - Chiselcub-lijn: voorstel learnset
- Voorstel learnset, TM's en egg moves voor Chiselcub en Mosaguar in `POKEMON.md` → Chiselcub-lijn; wacht op Jordi.

### [v.0.0.1429] - Tillegs-lijn compleet
- Jordi: "Akkoord" (extra Bug-moves Fury Cutter, Pollen Puff, Skitter Smack, Steamroller; TM's; egg moves). Learnsets, TM-compat en egg moves van Tillegs en Harvestilt in de ROM en de battle sim; geen `// VOORLOPIG` meer. Lijsten in `POKEMON.md` → Tillegs-lijn.

### [v.0.0.1430] - Soulibri: stats; learnset-concept
- Jordi: "Speed 120". Soulibri 70/45/60/125/80/120 (HP/Atk/Def/SpA/SpD/Spe, 500) in de ROM en de battle sim.
- Learnset Hummlet/Soulibri concept ronde 1 in `POKEMON.md` → Hummlet-lijn (nog niet in de ROM).
### [v.0.0.1431] - Picapau-lijn: categorie, Pokédex, Picaraio-abilities, evolutie
- Jordi: "Storm Chaser, Drizzle en Lightning Rod, Thunder Stone, Flying/Field, woodpecker, pokedex entries allebei B". In de ROM en de battle sim: categorie Woodpecker / Storm Chaser, Pokédex B voor beide, Picaraio Drizzle / Lightning Rod, Picapau → Picaraio met een Thunder Stone, egg group Flying/Field, Picapau 0,4 m (zoals Pikachu). Weer-uitleg (opwaartse luchtstroom → regen en bliksem) in `POKEMON.md`.

### [v.0.0.1432] - Mosaguar: extra move-voorstellen
- Jordi: geen Diamond Storm, learnset verder goed. Voorstellen voor extra Mosaguar-moves in `POKEMON.md` → Chiselcub-lijn.

### [v.0.0.1433] - Nocticue- en Cuyby-lijn: technische velden, lijnen compleet
- Jordi: "Ja, vul ze maar in". Nocticue-lijn: 87,5% mannelijk, catch rate 45, EXP 62/142/265, EV Sp. Def 1/2/3, Medium Slow, Field/Human-Like, 20 cycli, Pokédex-schaal.
- Cuyby-lijn: 50% vrouwelijk, catch rate 255/127, EXP 55/170, EV HP 1 / Defense 2, Medium Fast, Field, 15 cycli, 0,3 m / 2,0 kg en 1,0 m / 60,0 kg.
- Beide lijnen zonder `// VOORLOPIG` in de ROM en de battle sim.

### [v.0.0.1434] - Hummlet-lijn compleet
- Jordi over de learnset: "Lijkt goed zo te zien". Learnsets Hummlet en Soulibri (ronde 1), TM-compat en egg moves (Heal Bell, Sweet Kiss, Haze, Mirror Move, Uproar, Quick Attack) in de ROM en de battle sim. Geen `// VOORLOPIG` meer; lijsten in `POKEMON.md` → Hummlet-lijn.
### [v.0.0.1434] - Picapau-lijn: abilities Picapau, stats Picaraio, learnsetvoorstel
- Jordi: "Picapau Static en Lightning Rod, Picaraio stats A". In de ROM en de battle sim: Picapau Static / Lightning Rod; Picaraio 70/105/65/70/70/120 (HP/Atk/Def/SpA/SpD/Spe), EV Speed 2. Drizzle blijft (regen via windstromen).
- Learnset ronde 1 met regen-moves (Thunder, Hurricane, Rain Dance; Electro Shot bewust weggelaten) en balansafweging in `POKEMON.md`.



### [v.0.0.1435] - Bootoo: nieuwe ability Ill Omen
- Jordi: "Ill Omen naast Shadow Tag". Bootoo: Shadow Tag / Ill Omen.
- Nieuwe ability **Ill Omen** (`ABILITY_ILL_OMEN`, "Foes lose all added effects."): moves van tegenstanders van Bootoo krijgen geen bijeffecten (zoals Sheer Force ze schrapt, maar dan bij de tegenstander en zonder extra kracht), ook niet bij Bootoo's partner of op de aanvaller zelf (Flame Charge); gegarandeerde effecten blijven. `IsIllOmenActiveAgainst` in `SetMoveEffect`.
- Test `test/battle/grounded/fu_ill_omen.c` (3 tests geslaagd); `make` en `make battlesim` bouwen.

### [v.0.0.1436] - Chiselcub-lijn compleet: learnset, TM's, egg moves
- Jordi: "Fangs, Agility en Stone Axe erbij, rest niet".
- Chiselcub: 1 Scratch · 1 Harden · 4 Rock Throw · 7 Sharpen · 10 Bite · 13 Rollout · 16 Rock Tomb · 19 Fury Swipes · 22 Rock Polish · 25 Crunch · 28 Rock Slide · 34 Rock Blast · 38 Stone Edge · 42 Head Smash. Egg moves: Double-Edge, Sucker Punch, Wide Guard, Endure.
- Mosaguar: 0 Accelerock · 1 Accelerock, Quick Attack, Ancient Power, Fire Fang, Thunder Fang, Ice Fang · de moves van Chiselcub op dezelfde levels · 31 Iron Defense · 33 Stone Axe · 36 Body Press · 40 Stealth Rock · 44 Agility.
- TM's: Toxic, Hidden Power, Sunny Day, Rain Dance, Protect, Return, Double Team, Facade, Secret Power, Rest, Substitute, Taunt, Reflect, Iron Head, Earthquake, Dig, Brick Break, Sandstorm, Stealth Rock, Rock Tomb, Stone Edge, Snarl, Bulk Up, Swords Dance, Knock Off, Play Rough, U-turn, Fake Out, High Horsepower, Overkill, Cut, Strength, Rock Smash; Mosaguar ook Hyper Beam en Heavy Slam.
- Pokédex-schaal als Rockruff en Houndoom. Lijn helemaal compleet (geen `// VOORLOPIG`).

### [v.0.0.1437] - Globsnail-lijn: lore en eerste voorstellen
- Lore van Globsnail, Clionice en Cryomet (Jordi, letterlijk) in `POKEMON.md` → Globsnail-lijn.
- Voorstellen (open): categorie, Pokédex, abilities, stats, evolutie.

### [v.0.0.1438] - Bootoo: Ill Omen zonder critical hits
- Jordi, op de vraag of Ill Omen ook critical hits moet tegenhouden: "Dat wordt teveek denk ik". Ill Omen blijft alleen bijeffecten blokkeren (geen codewijziging).

### [v.0.0.1439] - Bootoo: voorstellen stats
- Drie statvoorstellen (special trapper, stilstaande muur, gemengd) in `POKEMON.md` → Bootoo.

### [v.0.0.1440] - Mosaguar: Psychic Fangs
- Jordi: "Psychic fangs ook". Mosaguar leert Psychic Fangs op lv 47.
### [v.0.0.1441] - Picapau-lijn: learnsets, stats Picapau, maten, geslacht
- Jordi: "Learnset goed, Picapau stats prima, maten en geslacht ook". In de ROM en de battle sim: learnsets (Picapau 17 moves, Picaraio 22 met Rain Dance bij de evolutie, Thunder 37, Hurricane 43), Picapau 45/60/40/40/40/90, 0,4 m / 3,0 kg en 1,0 m / 16,0 kg, 50% vrouwelijk. TM's en egg moves voorgesteld in `POKEMON.md`.

### [v.0.0.1442] - Picapau-lijn: Machine Learning uit het TM-voorstel
- Jordi: "Machine Learning vind ik niet passen". Alleen het voorstel in `POKEMON.md` aangepast; TM's en egg moves nog niet in de ROM.


### [v.0.0.1443] - Pupoodle-lijn: lore en voorstellen
- Lore van Pupoodle, Purrpillar en Lanymph (Jordi, letterlijk) in `POKEMON.md` → Pupoodle-lijn. Technische velden in de ROM en de battle sim (catch rate 255/120/45, EXP 39/72/178, Medium Fast, 15 cycli, naar de Caterpie-lijn). Voorstellen voor categorie, Pokédex, abilities, stats, evoluties, egg group en maten wachten op Jordi.

### [v.0.0.1444] - Bootoo: stats
- Jordi: "Gemengd en dan naar 510. Speed 55 houden". Bootoo 90/95/85/95/90/55 (HP/Atk/Def/SpA/SpD/Spe, 510). In de ROM.

### [v.0.0.1445] - Bootoo: voorstel learnset
- Learnset ronde 1 (26 moves) en builds in `POKEMON.md` → Bootoo; nog niet goedgekeurd.
### [v.0.0.1446] - Picapau-lijn compleet: TM's en egg moves
- Jordi: "Rest is goed, egg moves ook". In de ROM en de battle sim: TM's (32, Picaraio ook Hyper Beam; zonder Machine Learning) en egg moves Fury Attack, Charm, Feather Dance, Encore. Picapau-lijn helemaal compleet.

### [v.0.0.1447] - Bootoo: learnset ronde 2 (Flying-moves)
- Jordi: "Hij mag wel wat flying moves". Voorstel ronde 2 met Peck, Pluck, Air Cutter, Aerial Ace, Roost, Air Slash, Brave Bird, Hurricane in `POKEMON.md` → Bootoo.

### [v.0.0.1448] - Bootoo: learnset ronde 3 (ogen)
- Jordi: meer met de ogen, Body Slam, Bite en Bug Bite eruit. Voorstel ronde 3 in `POKEMON.md` → Bootoo.

### [v.0.0.1449] - Pupoodle-lijn: keuzes Jordi
- Jordi: "Puppy Larva, Sting Fluff en Cryptid. ABA BAB B B". In de ROM en de battle sim: categorieën, Pokédex (Pupoodle A, Purrpillar B, Lanymph A), abilities (Shield Dust / Ball Fetch; Static / Fluffy; Misty Surge / Serene Grace), Lanymph 85/40/90/95/115/75 met EV Sp. Def 3, Pupoodle → Purrpillar op lv 18. Purrpillar → Lanymph (level-up op de tepuis) wacht op het tepui-gebied.

### [v.0.0.1450] - Bootoo: technische velden, voorstel TM's en egg moves
- Crunch blijft (Jordi). Technische velden in de ROM: 50% vrouwelijk, catch rate 75, EXP 170, EV Atk 1 + SpA 1, Medium Fast, Flying, 25 cycli, 0,6 m / 7,0 kg.
- Voorstellen TM's en egg moves in `POKEMON.md` → Bootoo.

### [v.0.0.1451] - Globsnail-lijn: categorie, Pokédex, abilities, evolutie
- Jordi: "Ja Cryomet, Snow Globe, Cracked Globe en Comet, Pokédex beide B" · "De twee ervoor A." · "24/44 goed".
- In de ROM: categorie Snow Globe (Globsnail) en Comet (Cryomet); Pokédex B voor alle drie; Globsnail Shell Armor / Ice Body, Clionice Ice Body / Thick Fat; Globsnail → Clionice lv 24 → Cryomet lv 44; 50% vrouwelijk.
- "Cracked Globe" is 13 tekens (max 12): nog open. Cryomet krijgt een nieuwe ability (voorstellen open).

### [v.0.0.1452] - Gumfish-lijn: lore en voorstellen
- Lore van Gumfish en Blobble (Jordi, letterlijk) in `POKEMON.md` → Gumfish-lijn. Technische velden in de ROM en de battle sim (catch rate 190/75, EXP 58/164, Medium Fast, 20 cycli, naar Barboach/Whiscash). Voorstellen voor categorie, Pokédex, abilities, stats, evolutie, egg group en maten wachten op Jordi.

### [v.0.0.1453] - Bootoo compleet
- Jordi: "Ja, alles goed, zet het in de ROM". Learnset (37 moves):
  1 Astonish · 1 Growl · 4 Leer · 6 Peck · 7 Night Shade · 10 Foresight · 12 Confuse Ray · 14 Fake Tears · 15 Mean Look · 17 Pluck · 18 Glare · 21 Ominous Wind · 23 Spite · 24 Air Cutter · 25 Hypnosis · 27 Shadow Sneak · 29 Aerial Ace · 30 Hex · 31 Miracle Eye · 32 Scary Face · 34 Mind Reader · 36 Disable · 37 Roost · 38 Crunch · 40 Hyper Voice · 42 Curse · 43 Air Slash · 44 Dream Eater · 45 Eerie Spell · 46 Shadow Ball · 48 Grudge · 50 Double-Edge · 52 Poltergeist · 53 Brave Bird · 55 Perish Song · 57 Hurricane · 58 Boomburst
- TM's (37): Defog, Calm Mind, Toxic, Hidden Power, Sunny Day, Taunt, Hyper Beam, Light Screen, Protect, Rain Dance, U-turn, Return, Psychic, Shadow Ball, Double Team, Reflect, Brave Bird, Nasty Plot, Facade, Secret Power, Rest, Trick Room, Dark Pulse, Shadow Siphon, Weather Ball, Snarl, Roost, Thunder Wave, Will-O-Wisp, Tailwind, Hex, Substitute, Baton Pass, Knock Off, Jump Scare, Updraft; HM Flash.
- Egg moves: Destiny Bond, Pain Split, Feather Dance, Haze, Imprison.
- Bootoo is compleet (geen `// VOORLOPIG`). `make` en `make battlesim` bouwen.

### [v.0.0.1454] - Pupoodle-lijn: stats, egg group, maten, catch rate
- Jordi: "Stats goed, Bug/Field, maten goed, catch rate 25". In de ROM en de battle sim: Pupoodle 50/45/45/30/40/40 (EV HP 1), Purrpillar 70/40/80/50/80/35 (EV Defense 2), Bug/Field, 50% vrouwelijk, 0,4 m / 3,0 kg, 0,6 m / 5,0 kg, 1,1 m / 12,0 kg, catch rate Lanymph 25.
- Voorstel learnset, TM's en egg moves in `POKEMON.md` → Pupoodle-lijn.

### [v.0.0.1455] - Clionice: categorie Broken Globe
- Jordi: "Broken Globe". In de ROM en de battle sim. Ability Cryomet: richting perpetual motion ("niks hem tegenhoudt"), voorstellen open.

### [v.0.0.1456] - Scrapstack-lijn: lore, evolutie Scrapstack, voorstellen
- Lore van Scrapstack, Wagogogon en Hexpress (Jordi, letterlijk) in `POKEMON.md` → Scrapstack-lijn.
- In de ROM en de battle sim: Scrapstack evolueert vanaf lv 15 in Wagogogon met een Ghost-type in het team (Jordi). Technische velden naar de Honedge-lijn: catch rate 180/90/45, EXP 65/157/250, Medium Fast, 20 cycli.
- Voorstellen (categorie, Pokédex, abilities, stats, egg group, geslacht, maten) in `POKEMON.md`; evolutie Wagogogon → Hexpress (aantal stat-verhogingen) nog open.

### [v.0.0.1457] - Gumfish-lijn: categorie, Pokédex, abilities, stats Blobble
- Jordi: "Gummy en Grumpy" · "B en B" · "Allebei Unaware en Blobble Oblivious, Gumfish Limber. Stats A."
- In de ROM en de battle sim: categorie Gummy / Grumpy, Pokédex B voor beide, Gumfish Limber / Unaware, Blobble Oblivious / Unaware, Blobble 120/70/100/60/100/30 (EV HP 2).

### [v.0.0.1458] - Lanymph: grotere learnset (voorstel)
- Jordi: "Lanymph mag veel meer moves leren" en "En de prikkelige moves zijn purrpillar only". Voorstel ronde 2 in `POKEMON.md` → Pupoodle-lijn.

### [v.0.0.1459] - Lanymph: learnsetvoorstel ronde 3
- Jordi: "Tri Attack is niet logisch. Nuzzle ook Purrpillar only. Geef Lanymph nog een late level cosmic move". Tri Attack eruit, Nuzzle alleen Purrpillar, Lanymph lv 59 Lunar Blessing (`POKEMON.md` → Pupoodle-lijn).

### [v.0.0.1460] - Scrapstack-lijn: categorieën en abilities Wagogogon
- Jordi: "Joyride, Ghost Train, Speed Boost en Rock Head". In de ROM en de battle sim: categorie Wagogogon Joyride, Hexpress Ghost Train; Wagogogon Speed Boost / Rock Head.
- Voorstellen evolutie Wagogogon → Hexpress en signature move in `POKEMON.md` → Scrapstack-lijn.

### [v.0.0.1461] - Gumfish-lijn: stats Gumfish, evolutie, egg groups, maten
- Jordi: "Gumfish stats goed, lv 30, Water 1/Water 2, maten prima".
- In de ROM en de battle sim: Gumfish 60/50/65/40/50/45 (EV Def 1), evolutie lv 30, Water 1/Water 2, 0,3 m / 2,5 kg en 1,2 m / 90,0 kg.

### [v.0.0.1462] - Gumfish-lijn: voorstel learnset, TM's, egg moves
- Voorstellen in `POKEMON.md` → Gumfish-lijn; nog niet in de ROM.

### [v.0.0.1463] - Pupoodle-lijn compleet: learnsets, TM's, egg moves
- Jordi: "Lunar Blessing goed, zet alles maar in de game, gamma burst nog echt late level".
- Pupoodle: 1 Tackle · 1 String Shot · 1 Growl · 4 Baby-Doll Eyes · 7 Bug Bite · 10 Helping Hand · 13 Echoed Voice · 16 Play Nice. Egg moves: Covet, Tickle, Howl, Rage Powder, Sticky Web.
- Purrpillar: 0 Nuzzle · Pupoodle-moves · 18 Fairy Wind · 21 Struggle Bug · 24 Draining Kiss · 27 Pin Missile · 30 Charm · 33 Cotton Guard · 36 Spiky Shield · 39 Bug Buzz.
- Lanymph: 0 Misty Terrain · 1 Safeguard, Lucky Chant, Wish, Gust, Confusion, Sleep Powder, Stun Spore, Aromatic Mist · Purrpillar-moves zonder Nuzzle, Pin Missile, Spiky Shield · 20 Psybeam · 23 Silver Wind · 26 Aromatherapy · 27 Hypnosis · 29 Extrasensory · 32 Moonlight · 35 Strange Steam · 36 Dazzling Gleam · 40 Air Slash · 44 Wonder Room · 46 Moonblast · 48 Magic Room · 50 Quiver Dance · 53 Hurricane · 56 Healing Wish · 59 Lunar Blessing · 64 Gamma Burst.
- TM's: hele lijn Toxic, Hidden Power, Sunny Day, Rain Dance, Protect, Return, Double Team, Facade, Secret Power, Rest, Substitute, Dig; vanaf Purrpillar Play Rough, Dazzling Gleam, Thunder Wave, Light Screen, Reflect, Bug Buzz, Pollen Haze, Baton Pass; Lanymph ook Calm Mind, Psychic, Stored Power, Energy Ball, Giga Drain, Shadow Ball, Hyper Beam, Solar Beam, Tailwind, Updraft, Roost, Weather Ball, Trick Room, U-turn, Fly, Flash.
- Lijn helemaal compleet (geen `// VOORLOPIG`); evolutie Purrpillar → Lanymph (level-up op de tepuis) wacht op het tepui-gebied.

### [v.0.0.1464] - Cryomet: Perpetual Motion en stats
- Jordi: "Perpetual Motion met effect 1, stats C, alleen fysiek en special power omgewisseld".
- Nieuwe ability **Perpetual Motion** (`ABILITY_PERPETUAL_MOTION` = 331, "Nothing can stop it."): Speed kan niet omlaag door tegenstanders (ook Sticky Web), paralyse halveert zijn Speed niet, flincht niet (zoals Inner Focus), kan niet vastgezet worden (Mean Look, Shadow Tag, Arena Trap, binding; ook vluchten uit wilde gevechten) en hazards doen niets.
- Cryomet: Perpetual Motion (tweede slot leeg, vraag open), stats 100/90/90/55/130/70 (535).
- Test `test/battle/grounded/fu_perpetual_motion.c` (4 tests geslaagd); `make` en `make battlesim` bouwen.

### [v.0.0.1465] - Scrapstack-lijn: evolutie lv 50, Reckless, Derail en Full Steam
- Jordi: "Doe maar lvl 50 en reckless ipv rock head voor beide. Derail voor Wagogogon en Hexpress en Hexpress leert dan nog Full Steam". In de ROM en de battle sim: Wagogogon → Hexpress lv 50; beide Speed Boost / Reckless.
- Nieuwe moves: Derail (Ghost, fysiek, 120, ⅓ terugslag) en Full Steam (Steel, fysiek, kracht naar snelheidsverschil zoals Electro Ball); animaties voorlopig geleend (Head Charge, Steel Roller).
- Voorstel learnset ronde 1 (botsmoves, Jordi: "Alle moves die razendsnel tegen iemand aan botsen zijn mogen erin") in `POKEMON.md` → Scrapstack-lijn.

### [v.0.0.1466] - Globsnail-lijn: stats, learnset, TM's, egg moves
- Jordi: "1 blijft daarbij, 2 ook goed, bouw maar learnset". Cryomet alleen Perpetual Motion. Globsnail 50/40/75/45/55/20, Clionice 70/50/90/75/80/45.
- Learnsets (Globsnail 15, Clionice 18, Cryomet 30 moves; Frost Breath en Icicle Spear als evolutiemove), TM's, egg moves (Curse, Stockpile, Spit Up, Swallow, Amnesia, Endure) en technische velden (naar de Swinub-lijn) in de ROM. Lijst in `POKEMON.md` → Globsnail-lijn.
- Open: egg groups, lengte/gewicht.

### [v.0.0.1467] - Gumfish-lijn compleet: geslacht, learnsets, TM's, egg moves
- Jordi: "50% goed, learnset, TM's en egg moves ook".
- In de ROM en de battle sim: 50% vrouwelijk; Gumfish 1 Tackle · 1 Water Gun · 4 Defense Curl · 8 Aqua Jet · 12 Rollout · 16 Bubble Beam · 20 Amnesia · 24 Bounce · 28 Body Slam · 32 Aqua Tail · 36 Double-Edge · 40 Hydro Pump; Blobble 0 Yawn + dezelfde moves + 33 Stockpile/Spit Up/Swallow · 38 Slack Off · 42 Body Press · 46 Curse.
- TM's: Toxic, Hidden Power, Rain Dance, Hail, Protect, Return, Double Team, Facade, Secret Power, Rest, Substitute, Scald, Ice Beam, Blizzard, Icy Wind, Weather Ball, Super Splash, Seltzer Surge, Cold Shoulder, Surf, Waterfall, Dive, Strength, Rock Smash; Blobble ook Hyper Beam, Earthquake, Heavy Slam, Sludge Bomb. Egg moves: Soak, Haze, Mud Sport, Tickle, Mist, Belly Drum.
- Lijn compleet (geen `// VOORLOPIG`).

### [v.0.0.1468] - Pitaling-lijn: lore en technische velden
- Lore van Pitaling, Pitaleap en Pitarex (Jordi, letterlijk) in `docs/concept/POKEMON.md` → Pitaling-lijn.
- In de ROM en de battle sim: catch rate 235/120/45, EXP 42/102/255, Medium Slow, 20 cycli (naar Bounsweet/Steenee/Tsareena).
- Voorstellen voor categorie, Pokédex, abilities, stats, evolutie, egg groups, geslacht en maten liggen bij Jordi.

### [v.0.0.1469] - Globsnail-lijn: Rollout, Cryomet Flame Charge/Flare Blitz/Earthquake
- Jordi: "Ik mis Rollout in de learnset, acid armor, cryomet mag nog flame charge, flare blitz, earthquake".
- Rollout op lv 10 bij Globsnail, Clionice en Cryomet; Cryomet leert Flame Charge op lv 1 (is geen TM) en kan TM Flare Blitz en Earthquake leren. Acid Armor zat er al in (lv 16).

### [v.0.0.1470] - Blobble: extra moves
- Jordi: "Prima, doe allemaal maar". In de ROM en de battle sim: Blobble leert 1 Glare, 1 Sweet Scent, 1 Flail, 1 Chilling Water, 31 Spite, 35 Stomping Tantrum, 37 Torment, 44 Acid Armor; TM's Snarl en Taunt erbij.

### [v.0.0.1471] - Blobble: geen signature move
- Jordi: "Geen signature move, zoals Zapacha". Gumfish-lijn daarmee helemaal af.

### [v.0.0.1472] - Globsnail-lijn: maten
- Jordi: "300kg, verder alles prima". Globsnail 0,4 m / 12,0 kg, Clionice 0,9 m / 30,0 kg, Cryomet 2,2 m / 300,0 kg. Open: egg groups.

### [v.0.0.1473] - Axolaunch-lijn: lore, technische velden, voorstellen
- Lore van Axolaunch en Pyrowyrm (Jordi, letterlijk) in `POKEMON.md` → Axolaunch-lijn.
- In de ROM en de battle sim: catch rate 220/65, EXP 74/177, Medium Slow, 20 cycli (naar Litleo/Pyroar).
- Voorstellen categorie, Pokédex, abilities, stats, evolutie, egg group, geslacht en maten in `POKEMON.md` (open).

### [v.0.0.1474] - Globsnail-lijn compleet: egg groups
- Jordi: "Amorphous/Water 1". Egg groups Amorphous/Water 1 voor alle drie. Lijn helemaal compleet (geen `// VOORLOPIG`).

### [v.0.0.1475] - Derail en Full Steam: eigen animaties; learnset Scrapstack-lijn ronde 2–4
- Jordi: "1 nee en ja maak nieuwe animaties voor de moves". Eigen animaties r1 (`data/battle_anim_scripts_fu_i.s`, `src/battle_anim_fu_i.c`): Derail (groene spookvlammen, high-speed-achtergrond, spookvuur naar het doelwit, roestig schroot, roestrode terugslag) en Full Steam (stoomstoten, roetgrijze snelheid, stoomwolk, staalsplinters). GIF's in `docs/concept/moves/derail/r1/` en `full_steam/r1/`.
- Learnset-voorstellen ronde 2–4 (status-moves, Gyro Ball, Accelerock, Steamroller, Smokescreen alleen Hexpress lv 1, Gear Grind bij de evolutie, Derail lv 34; Jordi: "Metal claw is onzin, welke klauwen?") in `POKEMON.md`. Jordi: "Nee astonish is geen evo move": alleen Gear Grind bij de evolutie, Astonish op lv 17.

### [v.0.0.1476] - Pitaling-lijn: categorie, Pokédex, stats Pitarex
- Jordi: "Dragonfruit, Thicket, Guardian; Pokédex B voor alle drie." · "stats B".
- In de ROM en de battle sim: categorie Dragonfruit / Thicket / Guardian; Pokédex B; Pitarex 85/120/95/70/80/80 (530), EV Attack 3.
- Nieuwe voorstellen voor abilities (één set voor de hele lijn, met Surge Surfer voor gras) en evolutielevels (Gible/Axew) in `POKEMON.md`.

### [v.0.0.1477] - Mate-lijn: technische velden en voorstellen
- Sipmate en Rowmate: catch rate 190/75, EXP 56/168, Medium Fast, 20 cycli (naar Petilil/Lilligant) in `fu_data.json` en de ROM.
- Voorstellen (categorie, Pokédex, abilities, stats, evolutie, egg groups, maten) in `docs/concept/POKEMON.md` → Mate-lijn; wachten op Jordi.

### [v.0.0.1478] - Battletests eigen soorten
- Battletests van de 29 complete soorten (Palpaca t/m Blobble): elk lv 50 tegen zichzelf, screenshot, video met cries en één beurt; GIF's van Jab, Showstopper, Share the Loot, Herbal Gift en Crown Flare. Alles werkt (geen vastlopers); Cholucha verloor zijn beurt-test, Lanymph zet Wonder Room.
- Nieuwe tool `tools/grounded/maptools/sendoutvideo.py` (gevechtsvideo met geluid). Cries-README: cries zitten al in de ROM.

### [v.0.0.1479] - Impyre-lijn: technische velden
- In de ROM en de battle sim: Impyre/Blasphlamous catch rate 120/45, EXP 66/175, Slow, 20 cycli (naar Houndour/Houndoom). Sectie in `POKEMON.md` → Impyre-lijn; lore van Jordi volgt.

### [v.0.0.1480] - Flytron-lijn: technische velden
- Naar Joltik/Galvantula (Bug/Electric, 2 fases): catch rate 190/75, EXP 64/165, Medium Fast, 20 cycli. In de ROM en de battle sim. Voorstellen (categorie, abilities, stats, evolutie, egg group, geslacht, maten) in de chat; lore en Pokédex wachten op Jordi.

### [v.0.0.1481] - Schaduwen: echte Gen 3-regel
- Jordi: "Schaduw zit telkens niet goed. Midden van het lijf" en daarna "Ik wil liever de echte gen 3 regel". `B_ENEMY_MON_SHADOW_STYLE` van `GEN_LATEST` naar `GEN_3` (`include/config/battle.h`): alleen zwevende vijanden (`enemyMonElevation` > 0) krijgen een klein schaduwtje in het midden; lopende Pokémon geen schaduw. Geldt voor alle soorten. Gecontroleerd in een gevecht voor alle 135 eigen soorten.

### [v.0.0.1482] - Scrapstack-lijn: learnsets in de ROM, animaties goedgekeurd
- Jordi: "Prima". Animaties Derail en Full Steam r1 goedgekeurd. Learnsets in de ROM en de battle sim:
  - Scrapstack: 1 Tackle · 1 Harden · 4 Rock Throw · 8 Metal Sound · 12 Smack Down · 16 Rollout · 20 Iron Defense · 25 Gyro Ball · 30 Rock Slide · 35 Heavy Slam · 40 Explosion.
  - Wagogogon: 0 Gear Grind · 1 Tackle · 1 Harden · 1 Rock Throw · 1 Metal Sound · 1 Smack Down · 16 Quick Attack · 17 Astonish · 18 Flame Charge · 19 Accelerock · 20 Rollout · 21 Confuse Ray · 22 Shadow Sneak · 24 Aqua Jet · 25 Gyro Ball · 26 Rapid Spin · 27 Scary Face · 28 Take Down · 29 Steamroller · 30 Flame Wheel · 31 Will-O-Wisp · 32 Iron Head · 33 Screech · 34 Derail · 36 Agility · 37 Shift Gear · 38 Zen Headbutt · 39 Curse · 40 Spin Out · 41 Autotomize · 42 Wild Charge · 43 Destiny Bond · 44 Wave Crash · 45 Iron Defense · 46 Double-Edge · 48 Flare Blitz.
  - Hexpress: 0 Full Steam · 1 Smokescreen · 1 Gear Grind + Wagogogon op dezelfde levels + 52 Head Charge · 54 Brave Bird · 56 Supercell Slam · 58 Headlong Rush · 60 Steel Roller · 62 Head Smash · 64 Giga Impact · 66 Extreme Speed.
- Voorstel TM's en egg moves in `POKEMON.md` → Scrapstack-lijn.

### [v.0.0.1483] - Axolaunch-lijn: categorie, Pokédex, stats Pyrowyrm
- Jordi: "Andere vorm is puur pokedex." · "Sparkler en firework" · "B en A" · "Pyrowyrm B".
- In de ROM en de battle sim: categorie Sparkler / Firework; Pokédex Axolaunch B, Pyrowyrm A; Pyrowyrm 75/110/60/95/70/90 (500), EV Attack 2.
- Open: abilities ("Levitate en Pixilate": verdeling nagevraagd), signature move, rest van de lijn.

### [v.0.0.1484] - Showcase-dubbelgevecht; tests Perpetual Motion
- Showcase-video (emulator, niet in de repo): Princadee + Curiqui (+ Harvestilt) tegen wilde Cryomet + Bootoo, met Crown Flare, Stardust, Herbal Gift, Moonfall, Gravity Assist, Ill Omen, Plowshare en Intimidate.
- Zeven nieuwe tests in `test/battle/grounded/fu_perpetual_motion.c` (melding en ability-popup bij een geblokkeerde Speed-daling: enkel, dubbel, wild, met Ill Omen ernaast, hele showcase-volgorde): allemaal geslaagd.
- **Open:** in de emulatorrun van de showcase bleef Scary Face op Cryomet stil (geen popup, geen melding; Speed bleef wel gelijk), terwijl dezelfde volgorde als test wel de melding geeft. (Opgelost in v.0.0.1485: Herbal Gift-bug.)

### [v.0.0.1485] - Herbal Gift: bug met stille moves opgelost, volle HP zoals Recover
- **Oorzaak stille Scary Face (geen Perpetual Motion-melding):** het script van Herbal Gift deed `copybyte gBattlerAttacker, gBattlerTarget`. Na een geslaagde heling op de partner ruimde de move-afhandeling daardoor de lijst "doelen al gehad" van de partner op in plaats van die van de gebruiker. De volgende move uit het vak van Curiqui (ook van een ingewisselde Pokémon, hier Harvestilt) sloeg zijn doel dan stil over. Regel weggehaald; de meldingen gebruiken al de juiste naam.
- **Volle HP (Jordi: "Herbal Gift zou bij full health als recover moeten werken"):** zonder status bij volle HP nu "<naam>'s HP is full!" zoals Recover, in plaats van "But it failed!".
- Tests: `herbal_gift.c` bijgewerkt + nieuwe test (volgende move uit hetzelfde vak raakt zijn doel); faalde vóór de fix, slaagt nu. Alle Herbal Gift- en Perpetual Motion-tests slagen.


### [v.0.0.1486] - Perpetual Motion: melding bij binnenkomst
- Jordi: "Perpetual Motion mag ook een soort mold breaker melding vooraf". Bij binnenkomst nu ability-popup + "<naam> can't be stopped!" (zelfde route als Mold Breaker, `B_MSG_SWITCHIN_PERPETUAL_MOTION`). Tekst sluit aan op de beschrijving "Nothing can stop it."; andere tekst kan.
- Test toegevoegd in `fu_perpetual_motion.c`; alle tests slagen.

### [v.0.0.1487] - Ruggen 21 dec: Palpaca, Coathief, Cuyby, Sunperor, Cholucha
- Nieuwe Gemini-ruggen omgezet die Jordi op af zette: Palpaca, Coathief, Cuyby (KNIP 54 vervalt), Sunperor (Jordi's opmerking in de werkbank: "Staf zit aan de verkeerde kant en de vleugel is ook anders opeens"; wel op af gezet).
- Cholucha (Jordi: "Op het oog na is die goed, kan jij dat aanpassen of gaat dat fout?"): oog met de hand uit de front gespiegeld (12 pixels, `HAND` in `bouw.py`).
- Nieuwe prompts in de werkbank: Hexpress ("Hij is niet gedraaid", "daar is gewoon het gezicht weggehaald"), Moonkey ("hoofdvorm, lichaam is niet bollig genoeg en de maan lijkt vgm ook niet"), Wagogogon ("Perspectief klopt niet, wagen verkeerd om, hand verkeerd, achterkant geest verkeerd"); oude prompts bewaard als "Rug (oud: Jordi 21 dec afgekeurd)".
- Vel in een gevecht: `rug_af/gevecht/21dec/vel.png`.

### [v.0.0.1488] - Cholucha-rug goedgekeurd
- Jordi over de rug met het oog uit de front: "Cholucha goed". Status af in de werkbank.

### [v.0.0.1489] - Ruggen 21 dec (2): Pitaling, Pyrowyrm, Blasphlamous
- Nieuwe Gemini-ruggen omgezet: Pitaling (af), Pyrowyrm (af; Jordi's opmerking in de werkbank: "De staart is niet meer verbonden"; KNIP 46 vervalt), Blasphlamous (Jordi: "De staart is hier weer niet helemaal verbonden met de vlam, kan jij dat fixen?": staartvlam met de hand 2 px naar rechts op de staartkrul, `HAND`; KNIP 41 vervalt).
- Zoom rug/front per lijn gemeten (`meet_consistentie.py`): Palpaca 1,25, Cholucha 1,09, Coathief 1,13, Cuyby 1,40, Sunperor 1,12, Pitaling 1,14, Pyrowyrm 1,06, Blasphlamous 1,00: allemaal binnen de echte Gen 3-lijnen.
- Orbiwatch (Jordi: "Zelfde issue weer, hoofdvorm klopt niet, staat verkeerd om"): niet omgezet.
- Vel in een gevecht: `rug_af/gevecht/21dec/vel2.png`.

### [v.0.0.1490] - Ruggen 21 dec (3): Kudoro, nieuwe prompts
- Kudoro omgezet (af; hele hoogte in beeld). Zoom 0,95.
- Proef in een gevecht (`rug_af/gevecht/21dec/vel3.png`, nog niet omgezet): Hexpress (Jordi: "Prima nu, alleen de wielen missen nu dat geestrook"), Moonkey (Jordi: "strepen zijn er maar 2 ipv 3, en de halve maan lijkt vanuit dit perspectief niet goed"), Stellet (Jordi: "Klopt het oog goed vanuit dit perspectief?"), Wagogogon ongeknipt en geknipt na 52 en 46 rijen (Jordi: "Als je deze een gedeelte afknipt klopt die denk ik wel ... klopt die dan qua grootte?").
- Nieuwe prompts in de werkbank: Hexpress (wielen met de groene geestrook zoals op de front), Alphyena (Jordi: "Twijfel of de neus compleet is": neus raakt de rechterrand, staart de linker), Mainglass (Jordi: "Het glas bovenin klopt niet"), Supernyx (Jordi: "opeens een nek, hoofd kleiner dan buik, staart opeens groter"; de oude prompt vroeg zelf om een nek, dat is eruit). Oude prompts bewaard.

### [v.0.0.1491] - Scrapstack-lijn: abilities Scrapstack, Pokédex, genderloos
- Jordi: "weak armor/defeatist, scrapstack pokedex B, wagogogon B en hexpress B" · "genderloos". In de ROM en de battle sim: Scrapstack Weak Armor / Defeatist; Pokédex B voor alle drie; hele lijn genderloos.

### [v.0.0.1492] - Flytron-lijn: lore, abilities, geslacht
- Lore van Flytron en Buzzquito (Jordi, letterlijk) in `POKEMON.md` → Flytron-lijn.
- Jordi: "De hele lijn is 75% vrouw" · "Compoundeyes/Static en Poison Touch/Static". In de ROM en de battle sim: 75% vrouwelijk, Flytron Compound Eyes / Static, Buzzquito Poison Touch / Static.
- Jordi: "Beide zijn meer fysiek dan special". Nieuwe voorstellen voor fysieke stats en Pokédex-teksten (open).

### [v.0.0.1493] - Axolaunch-lijn: Levitate / Pixilate
- Jordi: "beide soorten krijgen leveitate en pixilate". In de ROM en de battle sim: Axolaunch en Pyrowyrm Levitate / Pixilate.
- Open: special of fysiek voor Pyrowyrm, evolutielevel en stats Axolaunch.

### [v.0.0.1494] - Ruggen 21 dec (4): Blasphlamous, Alphyena, prompts Orbiwatch/Stellet/Wagogogon
- Blasphlamous: de verschoven vlam gaf geen verschil (Jordi: "ik zie bij blasphlamous geen verschil ... staart is niet verbonden"); nu het staarteind (krul + vlam) gespiegeld uit de front overgenomen (Jordi: "ja met spiegelen is blasphlamous goed"). `HAND`, status af.
- Alphyena omgezet met het beeld uit de werkbank (Jordi: "alphyena keur ik alsnog goed"); de neus-prompt is weer weg, KNIP 43 vervalt.
- Pyrowyrm: Jordi: "pyrowyrm is juist wel goed".
- Nieuwe prompts in de werkbank: Orbiwatch (Jordi: "klopt het hoofd niet en hij staat altijd verkeerd om, dat kan er beter, accurater beschrijven": liggende cilinder met platte uiteinden in plaats van een bol of ei, en echt omgedraaid, niet gespiegeld), Stellet (Jordi: "te klein": kop 1,7× in plaats van 1,35×), Wagogogon (Jordi: "moeten opnieuw"; rug van de geest niet slijmerig). Hexpress opnieuw met de wielenprompt van v0.0.1490.
- Vel: `rug_af/gevecht/21dec/vel4.png`.

### [v.0.0.1495] - Axolaunch-lijn: stats Axolaunch, evolutie lv 35
- Jordi: "axolaunch naar 370 dan ja". In de ROM en de battle sim: Axolaunch 55/50/45/90/55/75 (370), EV Sp. Atk 1; Axolaunch → Pyrowyrm lv 35.

### [v.0.0.1496] - Pyrowyrm special
- Jordi: "pyrowyrm B" (B gespiegeld). In de ROM en de battle sim: Pyrowyrm 75/95/60/110/70/90 (500), EV Sp. Atk 2.

### [v.0.0.1497] - Ruggen 21 dec (5): Hexpress, Moonkey, prompts Orbiwatch/Stellet/Wagogogon
- Hexpress en Moonkey omgezet (beide af in de werkbank). Vel: `rug_af/gevecht/21dec/vel5.png`.
- Orbiwatch: de cilinderprompt was fout (Jordi: "voorkant hoort bol te zijn, achterkant platter, voelsprieten zaten wel goed alleen hij is niet gedraaid, betere accurate prompt aanleveren"). Nieuwe prompt: bolle voorkant met het oog wijst van ons af naar rechtsboven, de plattere achterkant naar ons; voelsprieten zoals in de vorige prompt.
- Stellet (Jordi: "Staart klopt niet en weer te klein? Betere prompt?"): grootte nu in beeldbreedte (±80%), staart precies naar de front beschreven (kort, schuin omhoog naar links, eind met twee puntjes omhoog; geen sikkel of vin).
- Wagogogon (Jordi: "pak de rug sprite die licht afgekapt was erbij, die was echt bijna goed, kijken we of gemini die kan fixen"): bewerkprompt die het oude Gemini-beeld (`rug_af/gemini/wagogogon.png`) als bijlage neemt en alleen de afgeknipte punt bovenaan laat afmaken; het beeld staat in de werkbank bij Wagogogon.

### [v.0.0.1498] - Flytron-lijn: categorie, stats Buzzquito, evolutie, maten, Pokédex
- Jordi: "Robofly en Stinger, stats B, lv 30, maten prima pokedex flytron A en buzzquito B". In de ROM en de battle sim: categorie Robofly / Stinger; Buzzquito 70/110/80/55/60/105 (480), EV Attack 2; Flytron → Buzzquito lv 30; 0,3 m / 2,0 kg en 1,0 m / 6,5 kg; Pokédex Flytron A, Buzzquito B.
- Open: stats Flytron, egg group, learnsets, TM's, egg moves.

### [v.0.0.1499] - Axolaunch-lijn: egg groups, geslacht, maten
- Jordi: "Amorphous/Fairy, 50% en maten prima, behalve dat pyrowyrm 20kg mag zijn".
- In de ROM en de battle sim: Amorphous/Fairy, 50% vrouwelijk, Axolaunch 0,4 m / 3,0 kg, Pyrowyrm 3,5 m / 20,0 kg; Pokédex-schaal als Litwick en Dragonair.

### [v.0.0.1499] - Scrapstack-lijn: Scrap Heap, stats Hexpress, TM's en egg moves
- Jordi: "Scrap Heap, stats Hexpress A, TM's en egg moves goed, def en sp def mag + 10 bij hexpress, sp atk 10 omlaaag en attack ook 10 omlaag". In de ROM en de battle sim: categorie Scrapstack Scrap Heap; Hexpress 75/115/90/45/80/120 (525, EV Atk 1 + Spe 2); TM's (19 voor alle drie, 11 extra voor Wagogogon/Hexpress, Hyper Beam alleen Hexpress); egg moves Self-Destruct, Metal Burst, Spikes, Block.

### [v.0.0.1500] - Ruggen: Gengas en Supernyx nieuw, nieuwe prompts, knipproeven
- Gengas en Supernyx: nieuwe Gemini-ruggen omgezet (af in de werkbank), in de ROM en de battle sim.
- Nieuwe rugprompts in de werkbank (oude bewaard):
  - Mainglass: de twee glazen dingen staan nu goed beschreven, een zandloper in de ene schouder en een scheikundige kolf met zand in de andere (de vorige prompt sprak ten onrechte van twee zwevende zandlopers naast het hoofd; fout van Claude).
  - Ledinaut: twee vleugels (de vorige prompt sprak van één vleugel).
  - Orbiwatch: kort en compact, "draai hem een halve slag om", alleen de achterkant van het hoofd beschreven.
  - Wagogogon: de bewerkprompt is weg; het oude beeld in de ROM is goed (Jordi), alleen de onderkant nog knippen.
- Proefvel `rug_af/gevecht/22dec/vel.png`: Hitmonchan (regional) nieuw zonder fix en met twee oog/mond-fixen (A, B), Wagogogon en Hexpress ongeknipt en met drie knipvarianten. Wacht op Jordi's keuze; nog niet in de ROM.

### [v.0.0.1501] - Ruggen: omzetfout aan de boven-/linkerrand hersteld, Hexpress geknipt, Wagogogon af
- **Omzetfout hersteld** (`gereedschap/natief.py`): het pixelraster begon pas bij de eerste gevonden grens, waardoor een rij of kolom die de boven- of linkerrand van het Gemini-beeld raakte wegviel. Wagogogon verloor zo de omlijning van zijn punt en leek in de game afgeknipt, terwijl het Gemini-beeld heel is (Jordi: "de bovenkant is in game wel afgeknipt", "hoe kan dat").
- 41 ruggen opnieuw opgebouwd met de verloren rand terug: alleen pixels erbij aan de boven- of linkerkant, verder niets veranderd (ruggen met een handreparatie en afwijkende omzettingen overgeslagen).
- Wagogogon: het oude beeld is goed (Jordi), nu met omlijning op de punt; af in de werkbank.
- Hexpress: onderkant geknipt, knipvariant 2 (Jordi: "hexpress knipvariant no 2"), zodat hij niet boven het tekstvak zweeft.
- Vel: `rug_af/gevecht/22dec/vel2_rand.png`.

### [v.0.0.1502] - Ruggen: Ledinaut, Mamallpa, Regicosmo; prompts Mainglass en Orbiwatch
- Ledinaut (twee vleugels) en Mamallpa: nieuwe Gemini-ruggen omgezet (af in de werkbank), in de ROM en de battle sim.
- Regicosmo: nieuw Gemini-beeld; de bol in het midden was niet rond en is vervangen door de ronde bol uit de front, zonder ogen (Jordi: "Kan je dat niet fixen met wat handig copy paste werk?"). Grootte: zoom 0,93, binnen de Gen 3-marge voor een laatste vorm (0,90–1,14), maar aan de kleine kant (Regiaqua 1,09, Kunturay 1,02).
- Stellet: een poging om de staart uit de front over te nemen staat op het vel. Die oogt blokkerig, omdat de staart uit de front 1,5× vergroot moest worden. Nog niet in de ROM.
- Nieuwe rugprompts (oude bewaard):
  - Mainglass: zandloper links en kolf rechts in beeld, zoals in de front; van elk zit de onderste helft in de schouder.
  - Orbiwatch: de antennes wijzen naar de speler (naar ons toe, omhoog en naar links), niet weg naar rechtsboven.
- Vel: `rug_af/gevecht/22dec/vel3.png`.

### [v.0.0.1503] - Ruggen: Hitmonchan (regional), Mainglass, Orbiwatch; prompts Stellet en Regicosmo
- Hitmonchan (regional), Mainglass en Orbiwatch: nieuwe Gemini-ruggen omgezet (af in de werkbank), in de ROM en de battle sim. Orbiwatch wordt niet meer gespiegeld (Jordi: "De panelen zijn verkeerd om, maar prima, laten we gewoon doen dat Orbiwatch zijn panelen kan bewegen zoals Porygon zijn voeten beweegt").
- Nieuwe rugprompts (oude bewaard):
  - Stellet: armen zonder klauwen; één staart, geen tweetand, geen dolfijn (Jordi). De vorige prompt vroeg zelf om "two tiny points" aan het eind van de staart.
  - Regicosmo: groter, de planeet ongeveer twee derde van de beeldbreedte en hoog in beeld (Jordi: "Regicosmo weer te klein?"). De vorige prompt zette hem laag en op de halve breedte. In de ROM blijft de versie met de ronde bol uit de front.
- Vel: `rug_af/gevecht/22dec/vel4.png`.

### [v.0.0.1504] - Mate-lijn: lore en voorstellen ronde 2
- Lore Sipmate en Rowmate (Jordi, letterlijk) in `POKEMON.md` → Mate-lijn.
- Voorstellen ronde 2 (categorie, Pokédex, abilities, stats, evolutie, signature-idee) op basis van de lore; wachten op Jordi.

### [v.0.0.1505] - Impyre-lijn: lore en voorstellen
- Lore van Impyre en Blasphlamous (Jordi, letterlijk) in `POKEMON.md` → Impyre-lijn.
- Voorstellen categorie, Pokédex, abilities, stats, evolutie, gehoorzaamheid Blasphlamous, egg groups, geslacht en maten in `POKEMON.md` (open).

### [v.0.0.1506] - Ruggen: Stellet af (mond rechtgezet), prompt Regicosmo met voeten
- Stellet: nieuwe Gemini-rug (één staart, geen klauwen) omgezet. De mond is met de hand rechtgezet: van de glimlach is een rechte lijn gemaakt (Jordi: "Alleen de mond is teveel een lach nu, licht fixen"). Staat in HAND, in de ROM en de battle sim.
- Regicosmo: het nieuwe beeld met alles in beeld haalt zoom 0,98; de versie in de ROM 0,93. Hij blijft klein, omdat de manen aan de zijkanten de breedte vullen. Nieuwe prompt: de voeten (lichtbruine en donkergrijze steen onder de planeet) komen wel in beeld (Jordi: "Dan moeten de voeten wel gewoon in beeld"). In de ROM blijft de versie met de ronde bol uit de front.
- Vel: `rug_af/gevecht/22dec/vel5.png`.

### [v.0.0.1507] - Flytron-lijn: stats Flytron, egg group
- Jordi: "Flytron stats prima, egg group Bug". In de ROM en de battle sim: Flytron 40/60/65/30/45/70 (310), EV Speed 1; egg group Bug voor beide.
- Voorstel learnsets, TM's en egg moves in `POKEMON.md` → Flytron-lijn (open).

### [v.0.0.1508] - Scrapstack-lijn helemaal compleet: stats, egg group en maten
- Jordi: "Ja alle vier goed".
- Scrapstack: stats 45/40/65/25/45/20 (HP/Atk/Def/SpA/SpD/Spe), EV 1 Defense, 0,6 m / 45 kg.
- Wagogogon: stats 60/95/65/45/55/100, EV 2 Speed, 1,2 m / 150 kg.
- Hexpress: 3,2 m / 520 kg.
- Egg group Mineral voor de hele lijn; Pokédex-schaal overgenomen van soorten met dezelfde lengte (Brionne, Salazzle, Reshiram).
- Geen `// VOORLOPIG` meer: de lijn is helemaal compleet. Game en battle sim bouwen.

### [v.0.0.1509] - Derail en Full Steam getest van de vijandkant
- `movegif.py` kreeg de optie `--vijand`: de wilde tegenstander gebruikt de move en alleen die animatie wordt opgenomen.
- Derail (Hexpress en Wagogogon als vijand) en Full Steam (Hexpress als vijand): alles gaat de goede kant op (spookvuur, scherven en stoom van de vijand naar de speler, terugslag op de vijand), geen vastlopers, kleuren kloppen en worden na afloop hersteld.
- GIF's: `docs/concept/moves/derail/r1/derail_vijand_*.gif`, `docs/concept/moves/full_steam/r1/full_steam_vijand_hexpress.gif`.

### [v.0.0.1510] - Mate-lijn: abilities, Pokédex, stats Rowmate
- Jordi: "Rowmate support. hospitality en swift swim. Sipmate Vital Spirit / Hustle. Sipmate B pokedex, Rowmate A pokedex" · "stats mogen wel naar 505".
- In de ROM en de battle sim: Sipmate Vital Spirit / Hustle + Pokédex B; Rowmate Hospitality / Swift Swim + Pokédex A, stats 100/60/90/85/100/70 (505), EV Special Defense 2.

### [v.0.0.1511] - Ruggen: Regicosmo af, alle ruggen af
- Regicosmo: nieuwe Gemini-rug met voeten in beeld omgezet, zoom 1,17 (was 0,93). Gewoon omgezet, dus niet meer in HAND. In de ROM en de battle sim.
- Alle 129 ruggen in de werkbank staan op af; alle 137 ruggen zitten in de ROM.
- Nog open: Orbiwatch beweegt zijn panelen zoals Porygon zijn voeten (Jordi, 21 dec), te doen bij de animaties.
- Vel: `rug_af/gevecht/22dec/vel6.png`.

### [v.0.0.1512] - Pitaling-lijn: Jungle Runner / Grass Pelt, stats Pitaling en Pitaleap
- Jordi: "tangling hair slaat nergens op want ze hebben geen haren. Jungle Runner en Grass Pelt, en ja dat is goed".
- Nieuwe ability **Jungle Runner** (`ABILITY_JUNGLE_RUNNER`): Speed ×1,5 op Grassy Terrain; ook in de AI (profiteert van Grassy Terrain); test `test/battle/grounded/fu_jungle_runner.c`.
- In de ROM en de battle sim: hele lijn Jungle Runner / Grass Pelt; Pitaling 50/55/45/40/45/60 (EV Speed 1), Pitaleap 65/80/60/50/55/100 (EV Speed 2).

### [v.0.0.1513] - Flytron-lijn compleet: learnsets, TM's, egg moves
- Jordi: "Learnsets, TM's en egg moves prima, zet alles erin". In de ROM en de battle sim: learnsets Flytron (17) en Buzzquito (23), TM's en egg moves (Fell Stinger, Screech, Metal Sound, Electroweb, Skitter Smack, Feint). Lijn helemaal compleet (geen `// VOORLOPIG`).

### [v.0.0.1514] - Impyre-lijn: categorie, Pokédex, abilities, evolutie
- Jordi: "Mischief, Archfiend, Pokédex B, Prankster/Flash Fire, Moxie/Defiant. Level 32 evolutie. gehoorzaamheid blijft alleen lore". "Field/Human Like. 75% mannelijk."
- In de ROM en de battle sim: categorie Mischief / Archfiend, Pokédex B, Impyre Prankster / Flash Fire, Blasphlamous Moxie / Defiant, Impyre → Blasphlamous lv 32, Field/Human-Like, 25% vrouwelijk.
- Voorstellen signature move Blasphlamous in `POKEMON.md` (open).

### [v.0.0.1514] - Gnome-lijn: technische velden en voorstellen
- Gnomini, Gnomad en Gnometrotter (Rock/Ice/Grass): catch rate 190/90/45, EXP 59/133/253, Medium Slow, 20 cycli, Pokédex-kleur roze, in de ROM en de battle sim.
- Voorstellen voor evolutie, stats, abilities, geslacht en maten in `docs/concept/POKEMON.md` → Gnome-lijn; lore wacht op Jordi.

### [v.0.0.1514] - Grand Finale: signature move Pyrowyrm
- Jordi: "Grand Finale voor Pyrowyrm wel goede en ja eigen animatie".
- Nieuwe move Grand Finale (Fairy, special, 150, 90%, 5 PP; daarna een beurt afkoelen zoals Hyper Beam) in de game en de battle sim; test in `test/battle/grounded/fu_grand_finale.c`.
- Eigen animatie r1 (`data/battle_anim_scripts_fu_j.s`, `src/battle_anim_fu_j.c`, drie vuurwerksprites): nachthemel, drie vuurpijlen met barsten in goud/rood/roze, finale met drie grote barsten, flits, vonkenregen. GIF: `docs/concept/moves/grand_finale/r1/`.
- Nog niet in een learnset (level open).

### [v.0.0.1514] - Mate-lijn: categorie, stats Sipmate
- Jordi: "Gourd en Paddler. Sipmate is al prima, 55 kg niet wat veel voor een houten kano, water en planten? Geen signature move".
- In de ROM en de battle sim: categorie Gourd / Paddler; Sipmate 50/45/50/55/45/60 (305), EV Speed 1. Geen signature move. Gewicht Rowmate: nieuw voorstel 20,0 kg (open).

### [v.0.0.1522] - Stinkling-lijn: technische velden en voorstellen
- Stinkling/Hoatoxin: catch rate 190/60, EXP 66/168, Medium Fast, 20 cycli (naar Stunky/Skuntank).
- Voorstellen voor categorie, abilities, stats, evolutie, egg group en maten in `POKEMON.md` → Stinkling-lijn; lore wacht op Jordi.
- Hersteld: door merges stonden zes soorten dubbel in `fu_data.json`; de oude regels van Flytron en Buzzquito wonnen, waardoor hun learnsets, TM's en egg moves (v.0.0.1513) uit de code waren. Dubbele regels weg, soorten opnieuw gegenereerd.

### [v.0.0.1515] - Sputnot-lijn: technische velden, voorstellen
- In de ROM en de battle sim: catch rate 45, EXP 60/147/300, groeisnelheid Slow, 40 cycli (zoals de andere pseudo's).
- Voorstellen voor stats, abilities, evolutie, categorie en maten staan in `docs/concept/POKEMON.md` → Sputnot-lijn; lore wacht op Jordi.

### [v.0.0.1516] - Pitaling-lijn: evolutie lv 32 en 48
- Jordi: "level 32 en 48". In de ROM en de battle sim: Pitaling → Pitaleap lv 32, Pitaleap → Pitarex lv 48.

### [v.0.0.1517] - Stellet-lijn: technische velden en voorstellen
- Stellet, Supernyx en Singulord: catch rate 45, EXP 60/144/300, Slow, 40 cycli (naar de Gible-lijn).
- Voorstellen voor categorie, stats, abilities (o.a. nieuw Gravity Well of Accretion), evolutie en maten staan in `POKEMON.md` → Stellet-lijn.
- Lore van Jordi (21 dec) letterlijk vastgelegd, met Pokédex-voorstellen A/B per fase; keuzes wachten op Jordi.

### [v.0.0.1518] - Blasphlamous: signature move Calamity
- Jordi: "Blasphlamous is special, maar niet super snel, wel bulky." "doe calamity" "en dan 90 power".
- Nieuwe move Calamity (Fire, special, 90, 100%, 10 PP, 30% kans op brand, verlamming of bevriezing zoals Tri Attack; animatie voorlopig Infernal Parade) in de ROM en de battle sim; test `test/battle/grounded/fu_calamity.c`. Nog niet in de learnset.
- Voorstellen vervanger Moxie (Grim Neigh) en special/bulky stats in `POKEMON.md` → Impyre-lijn (open).

### [v.0.0.1516] - Glyptot-lijn: technische velden en voorstellen
- Glyptot en Glyptitan: catch rate 45, EXP 72/182, Medium Fast, 30 cycli (naar Tyrunt/Tyrantrum) in de ROM.
- Voorstellen voor eigen ability, stats, evolutie, categorie, egg group, geslacht en maten staan in `docs/concept/POKEMON.md` → Glyptot-lijn; wachten op Jordi.

### [v.0.0.1517] - fu_data.json: dubbele soorten na merge hersteld
- Bij het samenvoegen met main stonden Impyre, Blasphlamous, Sipmate, Rowmate, Flytron en Buzzquito dubbel in `fu_data.json` (de oudste regel won, waardoor de learnsets van de Flytron-lijn uit de ROM vielen). Per soort samengevoegd tot één regel; geen waarden verloren. Les in `docs/lessen/AGENTS.md`.

### [v.0.0.1519] - Ruggen: Regiaqua (gemist beeld) en controle op alle ruggen
- Regiaqua: het werkbankbeeld van 21 dec 20:23 (af, vuisten binnen beeld) was niet omgezet. In de ROM zat nog het oude beeld, rechts afgekapt (Jordi: "rechts afgekapt"). Nu omgezet, zoom 0,96. In de ROM en de battle sim. Vel: `rug_af/gevecht/22dec/vel7.png`.
- Orbiwatch: de panelen hoeven niet te bewegen zoals Porygon zijn voeten (Jordi: "dat is puur het idee").
- Dubbele controle op alle ruggen (Jordi: "dubbel check alles"), met het nieuwe script `gereedschap/rug_werkbank/controle.py`. Het volgt elke rug van de werkbank (laatste resultaat) via `gemini/` en de bouw naar `rug_af/` en de ROM. Uitkomst: 0 fouten.
  - Drie bewuste uitzonderingen: Wagogogon (oud beeld gekozen), Volugo (handcollage gekozen), Huacasa (beeld uit de chat).
  - Errorlog, Malhydra en Scrapstack hebben een ander palet dan de front, en worden daarom bij het kopiëren omgezet.
  - Totaal 137 ruggen: 135 in `rug_af/` plus Grimer en Muk.
- Vastgelegd zodat dit niet meer gemist wordt: `OVERDRACHT.md` (werkwijze + controle), les in `docs/lessen/GRAPHICS.md`, Stand van zaken in CLAUDE.md.

### [v.0.0.1520] - Hornlet-lijn: technische velden en voorstellen
- Technische velden Hornlet, Impalar en Kudoro (naar de Tinkatink-lijn): catch rate 190/90/45, EXP 59/133/253, Medium Slow, 20 cycli. In de ROM en de battle sim.
- Voorstellen categorie, abilities, stats, evolutie, egg group, maten en signature-idee in `POKEMON.md` → Hornlet-lijn (open; lore volgt van Jordi).

### [v.0.0.1521] - Grand Finale: animatie goedgekeurd, lv 64
- Jordi: "helemaal goed, lvl 64 idd". Animatie r1 goedgekeurd; Pyrowyrm leert Grand Finale op lv 64 (in het learnset-voorstel; de learnset zelf staat nog niet in de ROM).

### [v.0.0.1522] - Capybarrel-lijn: technische velden en voorstellen
- In de ROM en de battle sim: Capybarrel en Capykart catch rate 255/90, EXP 55/161, Medium Fast, 20 cycli (naar Skwovet/Greedent).
- Eerdere besluiten en voorstellen (categorie, abilities, stats, evolutie, egg group, geslacht, maten) in `POKEMON.md` → Capybarrel-lijn; keuze open.
- `fu_soorten.py` stopt nu als een soort dubbel in `fu_data.json` staat met verschillende waarden (na een merge won stil de laatste).

### [v.0.0.1523] - Missingraph.-lijn: technische velden en voorstellen
- Missingraph., Errorlog en Malhydra: catch rate 190/60/30, EXP 65/163/268, Medium Fast, 20 cycli (naar Magnemite/Magneton/Magnezone); Missingraph. grijs in plaats van bruin in de Pokédex. In de ROM en de battle sim.
- Voorstellen categorie, Pokédex, abilities, stats, evolutie, egg group en maten in `POKEMON.md` → Missingraph.-lijn (open).

### [v.0.0.1516] - Guaraneye-lijn: technische velden en voorstellen
- Guaraneye en Guarangle: catch rate 120/60, EXP 62/166, Medium Fast (naar Phantump/Trevenant), in de ROM en de battle sim.
- Voorstellen categorie, abilities (met een nieuwe: Caffeine Kick), stats, evolutie, egg groups, geslacht en maten in `POKEMON.md` → Guaraneye-lijn; wachten op Jordi, net als de lore.

### [v.0.0.1517] - Pecklith-lijn: technische velden en voorstellen
- Pecklith en Terroraxe: catch rate 45/45, EXP 71/177, Medium Fast, 30 cycli (naar Archen/Archeops). In de ROM en de battle sim.
- Voorstellen categorie, abilities, stats, evolutie, egg group, geslacht en maten in `POKEMON.md` → Pecklith-lijn (open); lore en Pokédex wachten op Jordi.

### [v.0.0.1518] - Pecklith-lijn: lore, categorie, abilities, evolutie, stats Pecklith, maten
- Lore van Pecklith en Terroraxe (Jordi, letterlijk) in `POKEMON.md` → Pecklith-lijn. Jordi: "Je voorstellen zijn goed, lvl 35 evolutie, sharpness, moxie ook".
- In de ROM en de battle sim: categorie Big Beak / Terror Bird; Pecklith Sharpness / Rock Head, 50/85/45/30/40/70 (320), EV Attack 1; Terroraxe Sharpness / Moxie; Pecklith → Terroraxe lv 35; Flying, 12,5% vrouwelijk; 0,6 m / 12,0 kg en 2,5 m / 180,0 kg.
- Voorstellen Pokédex, learnset, TM's en egg moves in `POKEMON.md`; stats Terroraxe nog open.

### [v.0.0.1521] - Pecklith-lijn helemaal compleet: stats Terroraxe, Pokédex, learnsets, TM's, egg moves
- Jordi: "Pecklith A, Terroraxe B, verder goed ja".
- In de ROM en de battle sim: Pokédex Pecklith A, Terroraxe B; Terroraxe 75/130/70/45/65/125 (510), EV Attack 2; learnsets, TM's en egg moves zoals voorgesteld (`POKEMON.md` → Pecklith-lijn).
- Geen `// VOORLOPIG` meer: de lijn is helemaal compleet.

### [v.0.0.1524] - Stellet-lijn: Gravity Well en Accretion, stats, Pokédex en evoluties
- Jordi: "A, A, B, protostar en ja, singulord A. Gravity Well en Accretion allebei en Gravity Well voor de hele lijn, Stellet ook Illuminate, 33 en 55, de rest prima".
- Nieuwe abilities **Gravity Well** (Speed van tegenstanders −1 bij binnenkomst; hele lijn) en **Accretion** (Cosmic-moves doen niets en genezen 1/4 HP; Singulord), ook in de AI; tests `test/battle/grounded/fu_gravity_well.c` en `fu_accretion.c`.
- In de ROM en de battle sim: Protostar / Supernova / Black Hole, Pokédex-teksten, stats 300/420/600, evolutie lv 33 en 55, Dragon, 50%, maten (Singulord 999,9 kg). Supernyx tweede ability Flame Body.
- Voorstel learnsets, TM's en egg moves in `POKEMON.md` (open).
- `fu_data.json` op `main` hersteld (achtergebleven conflictmarkers uit een merge).

### [v.0.0.1525] - Sloshie-lijn: technische velden en voorstellen
- Sloshie, Saunowman en Yetitowel: catch rate 255/120/45, EXP 58/144/265, Medium Slow, 20 cycli (naar Spheal/Sealeo/Walrein). In de ROM en de battle sim.
- Voorstellen categorie, abilities, stats, evolutie, egg groups, geslacht, maten en signature-idee in `POKEMON.md` → Sloshie-lijn (open); lore en Pokédex wachten op Jordi.

### [v.0.0.1526] - Mate-lijn: evolutie, maten, egg groups
- Jordi: "20 kg goed, lv 26, rest prima".
- In de ROM en de battle sim: Sipmate → Rowmate lv 26; Grass/Water 1; 50% vrouwelijk; 0,4 m / 4,0 kg en 1,5 m / 20,0 kg (Pokédex-schaal naar soorten met dezelfde lengte). Alleen de moves staan nog als `// VOORLOPIG`.
- Voorstel learnsets, TM's en egg moves in `POKEMON.md` → Mate-lijn (open).

### [v.0.0.1527] - Glyptot-lijn: nieuwe ability Carapace, lore, evolutie lv 35
- Jordi: "Carapace want Brace zou echt te sterk worden" · "Level 35 evolutie, verder prima" · "Glyptitan mag een van de hoogste defense stats in de game hebben, meer de A build".
- Nieuwe ability **Carapace** (`ABILITY_CARAPACE`): halve schade van Fighting en Ground (Mold Breaker gaat erdoorheen); test `test/battle/grounded/fu_carapace.c`. Beide fases.
- In de ROM en de battle sim: evolutie lv 35; Glyptot 65/60/105/30/70/25 (355), EV Defense 1; maten 0,7 m / 60 kg en 1,8 m / 900 kg.
- Lore letterlijk vastgelegd; voorstellen stats Glyptitan, Pokédex, learnset, TM's en egg moves in `POKEMON.md` → Glyptot-lijn.

### [v.0.0.1528] - Grainglass-lijn: technische velden, lore en voorstellen
- Grainglass, Brainglass, Mainglass: catch rate 200/100/50, EXP 58/130/245, Medium Slow, 20 cycli (naar Solosis/Duosion/Reuniclus). In de ROM en de battle sim.
- Lore van Grainglass, Brainglass en Mainglass (Jordi, letterlijk) en voorstellen ronde 2 (categorie, Pokédex, abilities, stats, evolutie, egg groups, geslacht, maten, signature move) in `POKEMON.md` → Grainglass-lijn; keuzes wachten op Jordi.

### [v.0.0.1529] - Hornlet-lijn: lore en voorstellen ronde 2
- Lore van Hornlet, Impalar en Kudoro (Jordi, letterlijk) in `POKEMON.md` → Hornlet-lijn.
- Voorstellen Pokédex en abilities op basis van de lore; wachten op Jordi. Alleen documenten.

### [v.0.0.1530] - Blasphlamous: Competitive
- Jordi: "Competitive goede idd". In de ROM en de battle sim: Blasphlamous Moxie / Competitive (Defiant eruit).
- GIF van de geleende Calamity-animatie (Infernal Parade): `docs/concept/moves/calamity/geleend/`.

### [v.0.0.1531] - Guaraneye-lijn: lore en voorstellen ronde 2
- Lore van Guaraneye en Guarangle (Jordi, letterlijk) in `POKEMON.md` → Guaraneye-lijn.
- Voorstellen ronde 2 op basis van de lore (vervangt ronde 1); wachten op Jordi.

### [v.0.0.1532] - Axolaunch-lijn compleet: learnsets, TM's, egg moves
- Jordi: "ja, zet ze maar in de ROM".
- In de ROM en de battle sim: Axolaunch 1 Ember · 1 Fairy Wind · 4 Baby-Doll Eyes · 8 Disarming Voice · 12 Flame Charge · 16 Echoed Voice · 20 Fire Spin · 24 Draining Kiss · 28 Flame Burst · 32 Mystical Fire · 36 Hyper Voice · 40 Lava Plume · 44 Agility · 48 Alluring Voice; Pyrowyrm 0 Overheat + dezelfde moves + 52 Heat Wave · 56 Misty Explosion · 60 Boomburst · 64 Grand Finale.
- TM's: Calm Mind, Toxic, Hidden Power, Sunny Day, Light Screen, Protect, Dazzling Gleam, Solar Beam, Psychic, Shadow Ball, Double Team, Reflect, Flamethrower, Fire Blast, Nasty Plot, Facade, Secret Power, Rest, Will-O-Wisp, Tailwind, Heat Wave, Substitute, Baton Pass, Weather Ball, Flash; Pyrowyrm ook Hyper Beam, Dragon Pulse, Fly. Egg moves: Wish, Heal Bell, Charm, Sweet Kiss, Spotlight, Amnesia.
- Lijn helemaal compleet (geen `// VOORLOPIG`).

### [v.0.0.1533] - Gnome-lijn: lore, stats, abilities Gnometrotter, alleen mannelijk
- Jordi: "Eens met evolutie methode A", "Eens met de A stats. Eens met omgeving meenemen, dan brengt gras pollen. We doen alleen mannelijk". Lore letterlijk in `docs/concept/POKEMON.md` → Gnome-lijn.
- In de ROM en de battle sim (HP/Atk/Def/SpA/SpD/Spe): Gnomini 50/50/50/30/50/40, Gnomad 75/75/70/40/65/60, Gnometrotter Rock 90/110/125/50/80/50, Ice 90/125/85/50/75/80, Grass 100/95/95/60/95/60; Sand Stream / Snow Warning / Pollen Season met Own Tempo in slot 2; Gnomini → Gnomad lv 20.
- Gnomad → Gnometrotter (2000 stappen, vorm naar plek) wacht op de gebieden. Voorstellen categorie, Pokédex, learnsets, TM's en egg moves staan klaar.

### [v.0.0.1534] - Stinkling-lijn: lore en Pokédex-voorstellen
- Lore van Jordi letterlijk vastgelegd in `POKEMON.md` → Stinkling-lijn, met Pokédex-voorstellen A/B per fase; keuzes wachten op Jordi.

### [v.0.0.1535] - Missingraph.-lijn: categorie, Pokédex, evolutie
- Jordi: "Glitch, bug virus idd. pokedex A, B A" · "28 en daarna level 40 met nog een errorlog".
- In de ROM en de battle sim: categorie Glitch / Bug / Virus, Pokédex-teksten, Missingraph. → Errorlog lv 28, Errorlog → Malhydra lv 40 met nog een Errorlog in het team.
- Voorstellen nieuwe ability (hele lijn), nieuwe stats en signature move Glitch City in `POKEMON.md` → Missingraph.-lijn (open).

### [v.0.0.1536] - Sputnot-lijn: lore, stats, abilities, evolutie
- Jordi: "Cosmodome is niet snel nee, trage special tank goede, abilities goede suggestie. 30 en 55 goed. Beacon, Satellite, Station".
- In de ROM en de battle sim: Sputnot 40/35/65/70/55/35 (300), Orbiwatch 60/50/90/100/75/45 (420), Cosmodome 85/70/125/135/115/70 (600) (HP/Atk/Def/SpA/SpD/Spe); Levitate / Download; evolutie lv 30 en 55; genderloos, Mineral, maten.
- Voorstellen Pokédex, learnset, TM's en egg moves in `docs/concept/POKEMON.md` → Sputnot-lijn.

### [v.0.0.1537] - Sloshie-lijn: lore en voorstellen ronde 2
- Lore van Sloshie, Saunowman en Yetitowel (Jordi, letterlijk) in `POKEMON.md` → Sloshie-lijn.
- Voorstellen Pokédex, abilities en signature move op basis van de lore (open).

### [v.0.0.1538] - Mate-lijn helemaal compleet: learnsets, TM's, egg moves
- Jordi: "Learnset goed, TM's en egg moves ook prima".
- In de ROM en de battle sim: learnsets Sipmate (tot lv 40 Hydro Pump) en Rowmate (lv 0 Flip Turn; Helping Hand, Aqua Ring, Grassy Terrain op lv 1; Life Dew, Pollen Puff, Hydro Steam, Strength Sap, Wish, Water Spout), TM's (Rowmate ook Ice Beam, Super Splash, Waterfall), egg moves Synthesis, Soak, Ingrain, Refresh, Grass Whistle, Mist.
- Geen `// VOORLOPIG` meer: de lijn is helemaal compleet.

### [v.0.0.1539] - Glyptot-lijn: stats Glyptitan
- Jordi: "Stats Glyptitan akkoord". In de ROM en de battle sim: 105/75/180/40/90/30 (HP/Atk/Def/SpA/SpD/Spe, 520), EV Defense 2.

### [v.0.0.1540] - Hornlet-lijn: Pokédex
- Jordi: "nee we gaan geen nieuwe sprites maken voor nu, later mogelijk wel, pokedex A, B, A en een signature move steel met zwaarden ok".
- In de ROM en de battle sim: Pokédex-teksten van Hornlet, Impalar en Kudoro.
- Voorstellen naam signature move, learnset, TM's en egg moves in `POKEMON.md` → Hornlet-lijn (open).

### [v.0.0.1543] - Stinkling-lijn: Pokédex, abilities, stats, evolutie
- Jordi: "A, B, C akkoord, corrosion ook idd, akkoord".
- In de ROM en de battle sim: Stinkbird / Plague Mask, Pokédex A / B, Stinkling Stench / Poison Point 50/60/45/50/45/65 (315), Hoatoxin Corrosion / Merciless 75/65/65/115/75/105 (500), Stinkling → Hoatoxin lv 32, egg group Flying, 50% vrouwelijk, 0,4 m / 3,5 kg en 1,6 m / 24,0 kg.
- Voorstel learnsets, TM's en egg moves in `POKEMON.md` (open).

### [v.0.0.1541] - Evolutievoorwaarde "soort in het team" telt zichzelf niet mee
- `IF_SPECIES_IN_PARTY` (`src/pokemon.c`) telde de evoluerende Pokémon zelf mee; Errorlog zou zo altijd op lv 40 evolueren. Nu is er echt nog een Errorlog nodig.
- Jordi: "enige probleem is dat je dan 2 errorlog evoluties tegelijkertijd kan hebben". Dat gebeurt niet: evoluties gaan één voor één, dus na de eerste Malhydra heeft de tweede geen andere Errorlog meer (met een derde Errorlog erbij wel).
- Test: `test/battle/grounded/fu_errorlog_evolutie.c` (beide gevallen).

### [v.0.0.1542] - Sputnot-lijn helemaal compleet: Pokédex, learnsets, TM's, egg moves
- Jordi: "laser beam ook op een level, cosmodome draco meteor op lvl 1". Laser Beam op lv 29 (hele lijn), Draco Meteor lv 1 (Cosmodome); de rest zoals voorgesteld.
- Sputnot: 1 Tackle · 1 Supersonic · 4 Thunder Shock · 8 Stardust · 12 Flash · 15 Metal Sound · 18 Charge Beam · 21 Swift · 24 Lock On · 27 Pulsar · 29 Laser Beam · 31 Mirror Shot · 35 Signal Beam · 39 Machine Learning · 43 Flash Cannon · 47 Discharge · 51 Iron Defense · 55 Cosmic Power
- Orbiwatch: 0 Orbital Strike · 1 Tackle · 1 Supersonic · 4 Thunder Shock · 8 Stardust · 12 Flash · 15 Metal Sound · 18 Charge Beam · 21 Swift · 24 Lock On · 27 Pulsar · 29 Laser Beam · 31 Mirror Shot · 33 Uproar · 35 Signal Beam · 37 Agility · 39 Machine Learning · 41 Wormhole · 43 Flash Cannon · 45 Space Junk · 47 Discharge · 49 Zap Cannon · 51 Iron Defense · 53 Solar Flare · 55 Cosmic Power
- Cosmodome: 0 Docking · 1 Draco Meteor · 1 Orbital Strike · 1 Gravity · 1 Confuse Ray · 1 Heal Block · 1 Tackle · 1 Supersonic · 4 Thunder Shock · 8 Stardust · 12 Flash · 15 Metal Sound · 18 Charge Beam · 21 Swift · 24 Lock On · 27 Pulsar · 29 Laser Beam · 31 Mirror Shot · 33 Uproar · 35 Signal Beam · 37 Agility · 39 Machine Learning · 41 Wormhole · 43 Flash Cannon · 45 Space Junk · 47 Discharge · 49 Zap Cannon · 51 Iron Defense · 53 Solar Flare · 55 Cosmic Power · 58 Steel Beam · 62 Trick Room · 66 Gamma Burst · 70 Explosion
- TM's en egg moves in `docs/concept/POKEMON.md` → Sputnot-lijn. In de ROM en de battle sim; geen `// VOORLOPIG` meer.

### [v.0.0.1540] - Stellet-lijn helemaal compleet: learnsets, TM's, egg moves
- Jordi: "wel supernova" en "ja supernova op 33, de rest is goed".
- In de ROM en de battle sim: Supernyx leert Supernova en Solar Flare bij de evolutie (lv 33), Singulord Event Horizon (signature) bij de evolutie (lv 55); overige learnsets, TM's en egg moves zoals voorgesteld (`POKEMON.md` → Stellet-lijn).
- Geen `// VOORLOPIG` meer: de lijn is helemaal compleet.

### [v.0.0.1544] - Glyptot-lijn: Shell Armor, Pokédex en moves
- Jordi: "AKKOORD". In de ROM en de battle sim: tweede ability Shell Armor (beide fases), Pokédex Glyptot A en Glyptitan B, learnsets, TM's en egg moves (lijst in `POKEMON.md` → Glyptot-lijn).
- Nog open: categorie, egg group en geslacht.

### [v.0.0.1545] - Gnome-lijn compleet + signature move Trail Mix
- Jordi: "Overal de eerste optie, rest akkoord, en ja gespot, doe nog een signature move voor alle gnometrotters, soort secret power/weather ball idee".
- Gnomini, Gnomad en Gnometrotter (Rock/Ice/Grass): categorie, Pokédex, abilities, egg groups, maten, learnsets, TM's en egg moves in de ROM en de battle sim (geen `// VOORLOPIG`).
- Nieuwe move Trail Mix (Gnometrotter, bij de evolutie): fysiek, 50 power, met weer 100; type en 20% bijeffect hangen af van het weer (geen: Fairy, Attack −1; zand: Rock, Accuracy −1; sneeuw: Ice, bevriezen; Pollen Haze: Grass, verlammen; zon: Fire, branden; regen: Water, Speed −1; Acid Rain: Poison, vergiftigen). Animatie r1 in `docs/concept/moves/trail_mix/r1/`; tests in `test/battle/grounded/fu_trail_mix.c`.

### [v.0.0.1546] - Glyptot-lijn helemaal compleet: categorie, egg group, geslacht
- Jordi: "Alle drie goed". In de ROM en de battle sim: categorie Armored / Bulwark, egg group Field, 12,5% vrouwelijk.
- Geen `// VOORLOPIG` meer: de lijn is helemaal compleet.

### [v.0.0.1547] - Stinkling-lijn helemaal compleet: learnsets, TM's, egg moves
- Jordi: "learnsets, TM's en egg moves akkoord, geen Fly".
- In de ROM en de battle sim: learnsets Stinkling (16) en Hoatoxin (25), TM's (18/26, geen Fly) en egg moves (Pluck, Fake Tears, Toxic Spikes, Parting Shot, Feather Dance). Geen `// VOORLOPIG` meer.

### [v.0.0.1547] - Huacasa: technische velden, Pokédex, stats, learnset: compleet
- Technische velden naar Snorlax: catch rate 25, EXP 189, Slow, 40 cycli (in de ROM en de battle sim).
- Jordi: "Temple, A, Arena Trap, Solid Rock, sp atk hoog en def hoog. Veel HP, die 530 build goed en speed 15, moet een van de traagste pokemon in de game zijn".
- In de ROM en de battle sim: categorie Temple, Pokédex A, Arena Trap / Solid Rock, stats 120/50/140/125/80/15 (HP/Atk/Def/SpA/SpD/Spe, 530), EV Defense 2.
- Jordi: "Ja, alles goed, maak Huacasa compleet". Ook in de ROM en de battle sim: genderloos, egg group Mineral, 5,2 m / 900,0 kg (Pokédex-schaal als Stakataka), learnset (20 moves), 34 TM's/HM's, egg moves Wide Guard, Grudge, Spite en Imprison.
- Geen `// VOORLOPIG` meer: Huacasa is compleet. De static encounter zelf komt bij de kaarten.

### [v.0.0.1548] - Blasphlamous: Right of Might, stats, maten, animatie Calamity r1
- Jordi: "grim neigh is alleen voor paarden, dus moet je een nieuwe maken, calamity nieuwe animatie", "en de rest akkoord", "blasphlamous A".
- Nieuwe ability Right of Might (Sp. Atk +1 na een KO, zoals Grim Neigh; test `test/battle/grounded/fu_right_of_might.c`): Blasphlamous Right of Might / Competitive.
- Stats Impyre 55/40/50/75/55/55, Blasphlamous 95/60/85/115/90/65 (HP/Atk/Def/SpA/SpD/Spe), EV Sp. Atk 1/2; maten 0,5 m / 8,0 kg en 1,8 m / 95,0 kg.
- Eigen animatie Calamity r1 (`data/battle_anim_scripts_fu_l.s`, `src/battle_anim_fu_l.c`), GIF in `docs/concept/moves/calamity/r1/`.
- In de ROM en de battle sim.

### [v.0.0.1549] - Jungle Runner: Speed ×2
- Jordi: "Ja, zet Jungle Runner op ×2". Jungle Runner (Pitaling-lijn) verdubbelt nu de Speed op Grassy Terrain, zoals Surge Surfer op Electric Terrain; test bijgewerkt.

### [v.0.0.1550] - Hornlet-lijn helemaal compleet, signature move Twin Blades
- Jordi: "Alles overnemen" en "en bouw een animatie". Categorie, abilities, stats, evolutie, egg group, geslacht, maten, learnsets, TM's en egg moves van Hornlet, Impalar en Kudoro in de ROM en de battle sim (waarden in `POKEMON.md` → Hornlet-lijn).
- Nieuwe move Twin Blades (Kudoro; Steel, fysiek, 90, 100%, 15 PP, hogere critkans, snijdend), test `test/battle/grounded/fu_twin_blades.c`.
- Eigen animatie r1 (`data/battle_anim_scripts_fu_twin_blades.s`, `src/battle_anim_fu_twin_blades.c`): twee hoornzwaarden rijzen op, kruisen in een groet en houwen een X door het doelwit. GIF's: `docs/concept/moves/twin_blades/r1/`.

### [v.0.0.1551] - Sloshie-lijn: stats, Storm Drain, evolutie en Sauna Session
- Jordi: "Sauna Session zorgt ervoor dat Yetitowel fully healed en beide kanten in slaap vallen, trage fysieke beuker akkoord, 20 en 38 ook, egg group A en gesalcht en maten ook" · "doe dan maar storm drain voor de yeti lijn".
- In de ROM en de battle sim: Sloshie 290, Saunowman 405, Yetitowel 110/125/95/65/85/50 (530); evolutie lv 20 en 38; Mineral/Human-Like, 50% vrouwelijk, maten; hele lijn Storm Drain.
- Nieuwe move Sauna Session (`EFFECT_SAUNA_SESSION`, Fire, status, 5 PP), ook in de AI; test `test/battle/grounded/fu_sauna_session.c`. Animatie voorlopig geleend van Rest; nog niet in een learnset.

### [v.0.0.1552] - Capykart: nieuwe ability (werknaam Rocket Start)
- Jordi: "Capykart krijgt een +1 attack boost voor elke priority move die die gebruikt, nieuwe ability".
- `ABILITY_ROCKET_START` in de game en de battle sim: Attack +1 na elke priority-move die hij uitvoert (ook bij een misser en bij Protect; niet als hij niet kan bewegen). Straight Line telt alleen de eerste keer op rij, want daarna heeft hij geen prioriteit. Test: `test/battle/grounded/fu_rocket_start.c`.

### [v.0.0.1553] - Trail Mix wordt Hiking Trail: type naar de vorm van Gnometrotter
- Jordi: "Hiking Trail is grappiger, en dan animatie, het idee was meer dat die per type verandert van de gnometrotter, dus of rock of ice of grass" · "niet afhankelijk van weer of omgeving".
- Hiking Trail: fysiek, vast 90 power, 100 accuracy, 10 PP. Rock-vorm: Rock, 20% Accuracy −1; Ice-vorm: Ice, 10% bevriezen; Grass-vorm: Grass, 20% verlammen. Het movemenu toont het juiste type.
- Animatie r2 per vorm (`docs/concept/moves/hiking_trail/r2/`; r1 = de oude weerversie); tests in `test/battle/grounded/fu_hiking_trail.c`.

### [v.0.0.1554] - Guaraneye-lijn: Caffeine Kick, Decoy Drop met eigen animatie, stats en Pokédex
- Jordi: "decoy drop goed en A voor beide, lvl 32, caffeine kick als enige ability, bouw animatie voor decoy drop".
- Guaraneye 45/60/50/35/50/65, Guarangle 90/105/90/50/85/70 (HP/Atk/Def/SpA/SpD/Spe); categorie Overripe / Menacing; Pokédex; evolutie lv 32.
- Nieuwe ability Caffeine Kick (beide, enige ability): slaapt nooit (ook niet door Yawn of Rest) en krijgt Speed +1 bij elke binnenkomst.
- Nieuwe move Decoy Drop (Grass, fysiek, 70, 100%, 20 PP; daarna wisselen zoals U-turn). Tests in `test/battle/grounded/fu_decoy_drop.c`.
- Eigen animatie r1 (`data/battle_anim_scripts_fu_decoy_drop.s`, `src/battle_anim_fu_decoy_drop.c`): vijf vruchten vallen, stuiteren, openen hun oog, vier springen op het doelwit en spatten open, de vijfde blijft als lokaas liggen. GIF's van beide kanten: `docs/concept/moves/decoy_drop/r1/`.
- Voorstel learnset, TM's en egg moves in `POKEMON.md` → Guaraneye-lijn (open).

### [v.0.0.1555] - Twin Blades: animatie r1 goedgekeurd
- Jordi: "ja heel tof". Alleen documenten.

### [v.0.0.1556] - Hoatoxin zonder Updraft
- Jordi: "updraft vind ik niet logisch nee". De TM kwam er automatisch bij (regel voor soorten met Tailwind of Air Slash); Hoatoxin is nu uitgezonderd, in de game en de battle sim.
- Stinkling kreeg zo ook Acid Rain, Overkill en Disco Inferno, buiten de goedgekeurde TM-lijst om; ook uitgezonderd.

### [v.0.0.1557] - Missingraph.-lijn: Type Error, stats en Glitch City met eigen animatie
- Jordi: "Type Error, snelle special Malhydra, Glitch City als statusmove, bouw een animatie voor glitch city en ga goed los".
- Nieuwe ability Type Error (Missingraph., Errorlog, Malhydra): elke aanval van en op hem is neutraal, ook waar normaal een immuniteit is; Stealth Rock en Space Junk doen 1/8.
- Nieuwe statusmove Glitch City (Bug, 10 PP): vijf beurten lang staat de typetabel voor iedereen op zijn kop; nog een keer gebruiken zet hem uit. Met AI.
- Animatie r1 (`docs/concept/moves/glitch_city/r1/`): de achtergrond raakt vanaf Malhydra kapot, wordt een kapotte stad, en klapt samen met een tabel van typeblokjes op zijn kop. Zolang de move duurt blijven er kapotte blokken in de achtergrond staan.
- Stats 288/416/544, genderloos, Mineral, maten en EV's in de ROM en de battle sim. Nog open: learnsets, TM's, egg moves.
- Tests in `test/battle/grounded/fu_glitch_city.c`.

### [v.0.0.1558] - Pitaling-lijn: egg groups, geslacht, maten; voorstel learnset
- Jordi: "Grass/Dragon, 50% en maten prima, kom met de learnset".
- In de ROM en de battle sim: egg groups Grass/Dragon, 50% vrouwelijk, 0,4 m / 4,0 kg, 1,3 m / 28,0 kg, 2,4 m / 160,0 kg.
- Voorstel learnsets, TM's en egg moves in `POKEMON.md` → Pitaling-lijn (open).

### [v.0.0.1559] - Calamity: animatie r2 (korter)
- Jordi: "ja is iets aan de lange kant". Calamity-animatie van 5,8 naar 2,9 s: drie vuurballen in plaats van rondcirkelende dwaallichten, twee golven paarse helvlammen, snellere fades en flitsen. GIF in `docs/concept/moves/calamity/r2/`.

### [v.0.0.1560] - Eigen soorten krijgen precies hun goedgekeurde TM-lijst
- Jordi: "harvestilt moet pollen haze behouden, voor de rest allemaal akkoord".
- Automatisch toegevoegde TM's weg: Disco Inferno (13 soorten), Updraft (8), Lager Lagoon en Vintage Spill (Gumfish, Blobble, Sipmate, Rowmate), Dim Mak (Palpaca, Llamauler, Cholucha), Rolling Thunder (Hornlet, Impalar, Kudoro), Pollen Haze (Tillegs, Pupoodle, Flytron).
- Gebleven en in de lijst gezet: Pollen Haze (Harvestilt, Gnometrotter Grass), Rolling Thunder (Cholucha), Cold Shoulder (Gnometrotter Ice). Return blijft via de algemene lijst.
- `make_teachables.py`: soorten met een `tm`-lijst in `fu_data.json` slaan de automatische regels voortaan over. In de game en de battle sim.

### [v.0.0.1560] - Grainglass-lijn compleet + signature move Time Stop
- Jordi: "mainglass traag, A ok als abilities, time stop ok, bouw een animatie, 25 en 45 ok".
- Nieuwe move Time Stop (Psychic, special, 40, 100%, 10 PP, prioriteit +3; alleen de eerste beurt, het doelwit verliest zijn beurt) in de game en de battle sim; test in `test/battle/grounded/fu_time_stop.c`.
- Eigen animatie r1 (`data/battle_anim_scripts_fu_time_stop.s`, `src/battle_anim_fu_time_stop.c`, sprites uit `docs/concept/moves/time_stop/maak_gfx.py`). GIF's: `docs/concept/moves/time_stop/r1/`.
- In de ROM: abilities van de hele lijn, evolutie lv 25 en 45, stats Mainglass 90/60/85/125/95/55.
- Learnsets van de hele lijn in de ROM (Jordi: "brainglass en mainglass moeten meer moves, die passen bij hun lore", daarna "Learnsets goed"): Grainglass 12, Brainglass 27, Mainglass 39 moves; Time Stop op lv 12, Psyshock en Wish bij de evolutie. Lijst en redenen: `POKEMON.md` → Grainglass-lijn.
- Jordi, 21 dec: "animatie goed, rest ook akkoord, maak de lijn compleet". Animatie r1 goedgekeurd; ook in de ROM en de battle sim: categorieën Timekeeper / Brainstorm / Djinn, Pokédex, stats Grainglass 45/30/65/65/55/35 en Brainglass 60/40/60/100/75/45, egg groups Amorphous/Mineral, 50% vrouwelijk, 0,4 m / 6,0 kg, 1,0 m / 18,0 kg en 2,2 m / 120,0 kg, TM's en egg moves. Geen `// VOORLOPIG` meer.

### [v.0.0.1561] - Sauna Session: eigen animatie (r1); Sloshie-lijn categorie, Pokédex en Thick Fat
- Jordi: "Maak de animatie" · "categorie A ja, pokedex akkoord, thick fat ook".
- Animatie Sauna Session r1: stapel stenen valt neer en gaat gloeien, houten lepel giet water op, stoom vult het hele veld, iedereen kleurt warm; battlers blijven op hun plek (`src/battle_anim_fu_sauna_session.c`, GIF's in `docs/concept/moves/sauna_session/r1/`).
- Sloshie-lijn: Snowman / Sauna / Sauna Yeti, Pokédex-teksten, tweede ability Thick Fat voor de hele lijn. Learnset, TM's en egg moves volgen.

### [v.0.0.1562] - Hiking Trail: eigen animatie met een pad en een landschap per vorm (r3)
- Jordi: "de animaties vind ik niet goed, passen niet echt bij hiking trail, moetn eigenlijk een soort pad vormen en de achtergrond moet veranderen".
- De achtergrond verandert in een canyon (Rock), ijsgrot (Ice) of groene heuvels (Grass); een pad (stapstenen, ijsschotsen, zandgrond met gras) groeit naar het doelwit, schoenafdrukken lopen eroverheen, klap met brokken of bladeren.
- `data/battle_anim_scripts_fu_k.s`, `src/battle_anim_fu_k.c`, padstukken uit `tools/grounded/maptools/fu_trail_art.py`; GIF's in `docs/concept/moves/hiking_trail/r3/`.

### [v.0.0.1563] - Pitaling-lijn: learnset-voorstel ronde 2
- Jordi: "leap en rex iets meer moves". Voorstel ronde 2 voor Pitaleap en Pitarex in `POKEMON.md` → Pitaling-lijn (open).

### [v.0.0.1564] - Sunova: technische velden en voorstellen
- Catch rate 45, EXP 255, Medium Slow, egg group Grass, 50% en 20 cycli in de ROM en de battle sim.
- Voorstellen ronde 1 (categorie, Pokédex, abilities, stats, evolutie, maten, signature move) in `POKEMON.md` → Sunova (open).

### [v.0.0.1565] - Shuppetto: technische velden en voorstellen
- Technische velden naar Banette in de ROM en de battle sim: catch rate 45, EXP 248, EV Attack 3, Fast, 25 cycli, vriendschap 35, Amorphous, 50% vrouwelijk.
- Voorstellen ronde 1 (categorie, Pokédex, stats, abilities, evolutie, signature move, maten) in `POKEMON.md` → Shuppetto; wachten op Jordi.

### [v.0.0.1566] - Guaraneye-lijn helemaal compleet: learnsets, TM's, egg moves, maten
- Jordi: "Alles akkoord". Animatie Decoy Drop r1 goedgekeurd.
- Guaraneye: 1 Astonish · 1 Leer · 4 Vine Whip · 8 Wrap · 12 Leech Seed · 16 Bullet Seed · 20 Scary Face · 24 Shadow Sneak · 28 Shadow Claw · 32 Seed Bomb · 36 Sucker Punch · 40 Synthesis · 44 Phantom Force.
- Guarangle: 0 en 1 Decoy Drop · tot lv 32 gelijk aan Guaraneye · 35 Glare · 39 Sucker Punch · 43 Grav Apple · 47 Synthesis · 51 Phantom Force · 55 Strength Sap · 60 Power Whip.
- Egg groups Grass/Amorphous, 50% vrouwelijk, 0,5 m / 3,0 kg en 1,9 m / 48,0 kg; TM's en egg moves in `POKEMON.md`. Geen `// VOORLOPIG` meer; game en battle sim bouwen.

### [v.0.0.1567] - Hiking Trail goedgekeurd
- Jordi: "Hiking Trail is goed" (90 power, bijeffecten per vorm, animatie r3). Gnome-lijn: alleen de evolutie Gnomad → Gnometrotter wacht nog op de gebieden.

### [v.0.0.1568] - Glitch City: extra melding
- Jordi: "nee houd glitch city wel, dat is grappig, maar doe er nog een melding bij". De kapotte achtergrond blijft staan zolang de move duurt; bij het aanzetten komt er na "Type matchups were turned upside down!" een tweede melding: "The battlefield is stuck in Glitch City!".

### [v.0.0.1569] - Dundragoon: Dragon Rush-evolutie, technische velden en voorstellen
- In de ROM en de battle sim: catch rate 45, EXP 182, Medium Fast, Field, 50% vrouwelijk (naar Dudunsparce en Dunsparce), Pokédex-kleur geel in plaats van roze.
- Jordi: "hij evolueert zodra die een dragon move leert" en "Dragon Rush op lv 35". Dunsparce leert Dragon Rush op lv 35 en evolueert dan in Dundragoon.
- Voorstellen voor categorie, abilities, stats en maten in `POKEMON.md` → Dundragoon (open).

### [v.0.0.1570] - Pitaling-lijn helemaal compleet: learnsets, TM's, egg moves
- Jordi: "Ja, zet learnset, TM's en egg moves erin".
- Pitaling: 1 Tackle · 1 Leafage · 4 Sweet Scent · 8 Fake Tears · 12 Razor Leaf · 16 Leech Seed · 20 Grassy Terrain · 24 Breaking Swipe · 28 Syrup Bomb · 32 Seed Bomb · 36 Teeter Dance · 40 Grav Apple · 44 Power Whip.
- Pitaleap: 0 Grassy Glide · Pitaling t/m 32 · 33 Bite · 35 Agility · 36 Double Hit · 38 Dragon Claw · 40 Trop Kick · 41 Leaf Blade · 43 Scale Shot · 44 Sucker Punch · 46 Crunch · 47 Power Whip · 50 Dragon Dance.
- Pitarex: 0 Dragon Tail · alles van Pitaleap · 48 Wide Guard · 50 Zen Headbutt · 52 Strength Sap · 53 Iron Tail · 55 Slam · 56 Dragon Hammer · 58 Wood Hammer · 59 Outrage · 62 Head Smash · 65 Spiky Shield.
- TM's: Toxic, Bullet Seed, Hidden Power, Sunny Day, Protect, Giga Drain, Solar Beam, Return, Dig, Brick Break, Double Team, Facade, Secret Power, Rest, Substitute, Energy Ball, Swords Dance, Dragon Claw, Dragon Pulse, Wood Hammer, Knock Off, Rock Tomb, Taunt, Fake Out, Cut, Strength, Rock Smash; vanaf Pitaleap U-turn, Dragon Dance, Dragon Rush, Iron Head; Pitarex ook Hyper Beam, Earthquake, Stone Edge, High Horsepower, Heavy Slam.
- Egg moves (alle drie): Covet, Ingrain, Synthesis, Spiky Shield, Needle Arm, Strength Sap.
- Lijn helemaal compleet (geen `// VOORLOPIG`). Game en battle sim bouwen.

### [v.0.0.1571] - Krickestro: technische velden en voorstellen
- Groeisnelheid, egg group, geslacht en broedtijd gelijk aan Kricketot/Kricketune; catch rate 45, EXP 225, lichaamskleur rood. In de ROM en de battle sim.
- Voorstellen voor categorie, abilities, stats, evolutie, maten en signature move in `POKEMON.md` → Krickestro (open).

### [v.0.0.1572] - Lunacrim: technische velden en voorstellen ronde 1
- Technische velden in de ROM en de battle sim: catch rate 45, EXP 260, Fast, 25 cycli.
- Voorstellen voor categorie, abilities, stats, evolutie en maten in `POKEMON.md` → Lunacrim (open).

### [v.0.0.1573] - Sunova: stats, abilities, evolutie en Pokédex
- Jordi: "akkoord, BST naar 540 en een cosmic attacking move die profiteert van mega sol".
- In de ROM en de battle sim: Sunstar, Pokédex-tekst, Mega Sol / Heliotropism, stats 95/75/75/140/105/50 (540), 1,5 m / 12,0 kg, EXP 270, EV Sp. Atk 3; Sunflora evolueert bij een level-up terwijl hij Solar Beam kent.
- Voorstellen voor de Cosmic-aanval (Solar Storm, Zenith, Daybreak), learnset en TM's in `POKEMON.md` → Sunova (open).

### [v.0.0.1574] - Alphyena: technische velden en voorstellen
- Jordi: "alphyena". Technische velden in de ROM en de battle sim: catch rate 45, EXP 260, Medium Fast, 15 cycli, 100% vrouwelijk (besloten op 22 nov).
- Voorstellen (categorie, Pokédex, stats, abilities, evolutie, maten, signature-idee) in `POKEMON.md` → Alphyena (open).

### [v.0.0.1575] - Alphyena: evolutie, stats, abilities en Bone Crusher met eigen animatie
- Jordi: "Nee alleen vrouwelijke Mightyena evolven naar Alphyena op lvl 42. Bone Crusher goed en een stat upgrade over mightyena, maar zelfde build. Intimidate en Moxie".
- Vrouwelijke Mightyena evolueert op lv 42; stats 95/120/75/65/80/95 (530, HP/Atk/Def/SpA/SpD/Spe); Intimidate / Moxie.
- Nieuwe move Bone Crusher (Fighting, fysiek, 85, 100%, 10 PP, bijtmove, 20% Defense −1) in de game en de battle sim; test in `test/battle/grounded/fu_bone_crusher.c`.
- Eigen animatie r1: een bot voor het doelwit barst bij de eerste beet en breekt bij de tweede doormidden. GIF's van beide kanten in `docs/concept/moves/bone_crusher/r1/`.
- Voorstel learnset en TM's in `POKEMON.md` → Alphyena (open).

### [v.0.0.1578] - Dundragoon: categorie, abilities, stats en maten
- Jordi: "Overige overnemen". In de ROM en de battle sim: Lazy Dragon, Serene Grace / Comatose, 130/115/85/70/80/40 (HP/Atk/Def/SpA/SpD/Spe), EV HP 2, 2,6 m / 160,0 kg.
- Voorstel learnset en TM's in `POKEMON.md` → Dundragoon (open).

### [v.0.0.1576] - Calamity: animatie r3 (r1, alleen sneller)
- Jordi: "maar je hebt nu dingen geschrapt, hij moest alleen sneller". Alles van r1 terug (vier dwaallichten, drie golven paarse helvlammen, vier vlammen, drie flitsen), alleen sneller: 3,7 s (r1 5,8 s). Eigen snellere dwaallicht-sprite `gFuLFastWispOrbSpriteTemplate` in `src/battle_anim_fu_l.c`. GIF in `docs/concept/moves/calamity/r3/`. Les in `docs/lessen/CODE.md`.

### [v.0.0.1577] - Krassault: Artillery, Double Barrel met eigen animatie, stats en evolutie
- Jordi: "Alle A-opties akkoord"; "en bouw animatie voor dubbel barrel"; lore: "Krassault is the ultimate underwater weapon. It goes to war with whole tribes of other water Pokemon and takes it completely seriously. It has a whole array of different weapons it can fire".
- Stats 110/85/105/135/80/25 (540; HP/Atk/Def/SpA/SpD/Spe), categorie Artillery, 2,0 m / 180 kg, 50% vrouwelijk, Water 1/Water 2.
- Octillery evolueert in Krassault bij een level-up als hij Flash Cannon kent (lv 46, of eerder met de TM).
- Nieuwe ability Artillery (bal- en bommoves x1,3), daarnaast Sniper.
- Nieuwe move Double Barrel (Steel, special, 2x 60, 100%, 10 PP) met eigen animatie r1 (`docs/concept/moves/double_barrel/r1/`): elk schot uit een ander tentakelkanon, het tweede zwaarder.
- Tests in `test/battle/grounded/fu_krassault.c`. `movegif.py` kan nu langer doornemen (`--na N`) voor moves die vaker raken.
- Voorstel Pokedex, learnset en TM's in `POKEMON.md` -> Octillery-evolutie (open).

### [v.0.0.1579] - Missingraph.-lijn helemaal compleet: learnsets, TM's en egg moves
- Jordi: "Moves akkoord". Learnsets, TM's en egg moves van Missingraph., Errorlog en Malhydra in de ROM en de battle sim (lijst in `POKEMON.md` → Missingraph.-lijn). Malhydra leert Glitch City bij de evolutie, Errorlog Signal Beam.
- Geen `// VOORLOPIG` meer in de lijn.

### [v.0.0.1580] - Sauna Session heelt nu iedereen die in slaap valt
- Jordi: "We doen ook dat beide gehealed worden. Zodat je het iets strategischer moet gebruiken".
- Wie door Sauna Session in slaap valt, heelt ook helemaal; wie wakker blijft (Protect, Substitute, Insomnia, al een andere status) niet. De AI gebruikt hem alleen graag als hij er zelf meer HP mee wint dan de tegenstander. Beschrijving en tests aangepast.

### [v.0.0.1581] - Krickestro: ability Maestro en evolutie op lv 38
- Jordi: "maestro vind ik leuk, level 38", "als signature move wil ik een echte orkest concert maestro achtige move"; lore in `POKEMON.md`.
- Nieuwe ability Maestro: geluidsmoves rekenen met Attack in plaats van Sp. Atk (ook met de Attack-stages). Krickestro heeft Technician / Maestro, categorie Maestro. Test `test/battle/grounded/fu_maestro.c`.
- Kricketune evolueert op lv 38 in Krickestro.
- Drie voorstellen voor de concertmove en een Pokédex-tekst in `POKEMON.md` → Krickestro (open).

### [v.0.0.1582] - Dundragoon compleet: learnset, TM's en Pokédex
- Jordi: "akkoord, dundragoon is na al het dromen over kunnen vliegen met de kleine vleugels erin geslaagd om ook daadwerkleijk te kunnen vliegen, manifesteren werkt dus".
- Learnset (Yawn bij de evolutie; Snore en Sleep Talk werken altijd met Comatose; tot lv 64 Giga Impact), 35 TM's/HM's en Pokédex-tekst in de ROM en de battle sim. Geen `// VOORLOPIG` meer.

### [v.0.0.1583] - Alphyena compleet: categorie, Pokédex, maten, learnset, TM's
- Jordi: "Alles akkoord, overal A". Animatie Bone Crusher r1 goedgekeurd.
- Clan Leader, Field, 1,5 m / 82,0 kg; Pokédex: "She leads the clan, and no Mightyena dares to defy her. Her sly laughter is often the last thing her prey hears."
- Learnset: 0 en 1 Bone Crusher · 1 Pack Howl, Ice Fang, Fire Fang, Thunder Fang, Crunch, Tackle, Thief, Howl · 4 Sand Attack · 7 Bite · 12 Echoed Voice · 15 Sucker Punch · 18 Hone Claws · 21 Yawn · 24 Poison Fang · 28 Confuse Ray · 32 Jaw Lock · 35 Parting Shot · 38 Snarl · 41 Taunt · 46 Play Rough · 50 Psychic Fangs · 54 Beat Up · 58 Close Combat.
- TM's: alles van Mightyena plus Close Combat, Bulk Up, Knock Off, Jump Scare. Geen `// VOORLOPIG` meer; game en battle sim.

### [v.0.0.1584] - Calamity: animatie goedgekeurd
- Jordi: "nee prima, houd maar zo". Calamity-animatie r3 goedgekeurd. Impyre-lijn: nog open zijn de naam Right of Might, learnsets, TM's en egg moves.

### [v.0.0.1585] - Volugo en Batango: technische velden en voorstellen ronde 1
- Jordi: "volugo". Technische velden van beide in de ROM en de battle sim: catch rate 45, Medium Fast, Field, 50% vrouwelijk (zoals Emolga), Pokédex-kleur geel (Volugo) en zwart (Batango) in plaats van bruin.
- Voorstellen (naast elkaar of op een rij, categorie, abilities, stats, maten, signature moves) in `POKEMON.md` → Volugo en Batango (open).

### [v.0.0.1586] - Capykart: Full Throttle, alleen aanvallen
- Jordi: "Full Throttle, ik bedoel met priority moves, priority attacks zoals quick attack, hij krijgt ook een signature move".
- Rocket Start heet nu **Full Throttle** (`ABILITY_FULL_THROTTLE`); alleen aanvallen met prioriteit geven Attack +1, statusmoves zoals Protect niet meer. Test: `test/battle/grounded/fu_full_throttle.c`.
- Voorstellen signature move in `POKEMON.md` → Capybarrel-lijn (open).
- `fu_soorten.py` laat ongewijzigde sprites en cries met rust: een herbouw na een datawijziging duurt nu enkele seconden in plaats van ±85.

### [v.0.0.1587] - Naslag: hoe officiële regional forms werken
- Gemeten over 57 officiële regional forms wat gelijk blijft en wat verandert, als voorbereiding op Silicobra (regional) en de andere vormen: `docs/lessen/TRAINERS.md` → Regional forms. Geen wijzigingen in de game.

### [v.0.0.1588] - Dragon Rush-TM later uitdelen (documenten)
- Jordi: "akkoord, we zorgen gewoon voor een latere distributie van dragon rush". Dunsparce mag TM95 leren; de TM komt later in de game (`TODO.md`).
- Test voor de evolutie van Dunsparce: `test/battle/grounded/fu_dundragoon.c`.

### [v.0.0.1589] - Skinguin: technische velden, stats, ability en evolutie
- Jordi: "categorie ski, slush rush als enige, snelheid eerst, level 35, maar pas met een water move (bijv aqua jet)".
- In de ROM en de battle sim: categorie Ski, alleen Slush Rush, stats 70/115/70/55/65/125 (HP/Atk/Def/SpA/SpD/Spe, 500), EV Speed 2; groeisnelheid Fast, egg groups Water 1/Field, 50% vrouwelijk, 20 cycli, catch rate 45, EXP 175.
- Delibird evolueert vanaf lv 35 als hij een Water-move kent; daarvoor leert hij nu Aqua Jet op lv 20.
- Nieuwe signature move Ski Jump (Jordi: "akkoord met ski jump A", "en bouw animatie"): Ice, fysiek, 100%, 10 PP, power 40 tot 150 naar hoeveel sneller hij is dan het doelwit. Test in `test/battle/grounded/fu_ski_jump.c`.
- Eigen animatie r1 (`data/battle_anim_scripts_fu_ski_jump.s`, `src/battle_anim_fu_ski_jump.c`, sprites uit `docs/concept/moves/ski_jump/maak_gfx.py`): sneeuwwolk, schans van sneeuw en ijs, de skier is het party-icoon van de gebruiker. GIF's: `docs/concept/moves/ski_jump/r1/`.
- Jordi: "learnset, tm's en maten akkoord, pokedex over de kilometershoge bergen". Learnset (23 regels, negen statusmoves), 28 TM's/HM's, 1,3 m / 45,0 kg en de Pokédextekst in de ROM en de battle sim; Skinguin is compleet (geen `// VOORLOPIG`). Lore en besluiten in `POKEMON.md` → Skinguin.

### [v.0.0.1590] - Bibuilder: Foundation, Demolition, stats, evolutie en Pokédex
- Jordi: "Overal A met Demolition" · "Lore is dat Bibuilder de voorman is in hele groepen van Bibarels en dat hij ontzettend goed is in het regelen van de bouw en ervoor zorgt dat het altijd perfect lukt".
- Stats 95/115/85/55/80/75 (HP/Atk/Def/SpA/SpD/Spe, 505); categorie Builder; Pokédex naar de lore; Water 1/Field, 50%, 1,6 m / 95,0 kg.
- Bibarel → Bibuilder: 10× Beaver Dam gebruiken, daarna een level omhoog.
- Nieuwe ability Foundation: bij elke binnenkomst ligt de eerste laag van de Beaver Dam er al. Tweede ability Unaware.
- Nieuwe move Demolition (Water, fysiek, 60, 100%, 10 PP): sloopt zijn eigen dam, +30 power per laag. Tests in `test/battle/grounded/fu_demolition.c`.
- Eigen animatie r1 (`data/battle_anim_scripts_fu_demolition.s`, `src/battle_anim_fu_demolition.c`), GIF's in `docs/concept/moves/demolition/r1/`.
- In de game en de battle sim. Nog open: learnset en TM's (voorstel in `POKEMON.md` → Bibuilder).

### [v.0.0.1591] - Sauna Session: een andere status houdt niemand meer wakker
- Jordi: "dus idd alleen protect, substitute, insomnia niet, dan geberut er niks. en eens met dat Yetitowerl vast slaapt en de anderen niet".
- Een burn, paralysis of gif wordt vervangen door slaap (zoals bij Rest) en wie al slaapt, heelt ook. Yetitowel slaapt een vast aantal beurten, de rest de gewone willekeurige duur.

### [v.0.0.1592] - Hitmongroove: technische velden en nieuwe ability Rhythmic
- Jordi: "Hitmongroove wil ik een ability geven die een +1 stat boost geeft bij elke sound move, ik denk +1 speed, erg leuk in double battles naast iemand die hyper voice doet ofzo, die kan je rhythmic noemen, signature move meer suggesties".
- Nieuwe ability Rhythmic (`ABILITY_RHYTHMIC` = 343, "Sound moves raise Speed."): Speed +1 na elke sound move die iemand op het veld gebruikt (hijzelf, partner of tegenstander). In de game en de battle sim; test `test/battle/grounded/fu_rhythmic.c`.
- Technische velden in de ROM en de battle sim (naar Hitmontop): catch rate 45, EXP 182, Medium Fast, 25 cycli, alleen mannelijk, Human-Like, kleur bruin.
- Voorstellen (stats, evolutie, maten, categorie) en vijf nieuwe ideeën voor de signature move in `POKEMON.md` → Hitmongroove (open).

### [v.0.0.1593] - Batucada: signature move van Hitmongroove met eigen animatie (r1)
- Jordi: "nee rhythmic is de enige ability, batucada goed, bouw animatie". Rhythmic is de enige ability van Hitmongroove.
- Nieuwe move Batucada (Ground, fysiek, 75, 100%, 10 PP, sound, raakt beide tegenstanders) in de game en de battle sim.
- Animatie r1: drie trommels met stokken vallen voor de gebruiker neer en spelen een sambaritme, het veld pulseert groen/goud/blauw, muzieknoten en confetti, bij de slotslag barst de grond onder de tegenstanders open. Battlers blijven op hun plek. `data/battle_anim_scripts_fu_batucada.s`, `src/battle_anim_fu_batucada.c`, sprites uit `docs/concept/moves/batucada/maak_sprites.py`, GIF's (beide kanten en een dubbelgevecht) in `docs/concept/moves/batucada/r1/`. Wacht op Jordi.

### [v.0.0.1594] - Hitmongroove: rug lager, lore
- Jordi: "de hitmongroove sprite moet ietsje lager zitten". Rugsprite 5 px lager; `fu_data.json` kan `backPicYOffset` per soort overschrijven.
- Lore van Jordi vastgelegd; voorstellen voor Pokédex, categorie, evolutie en learnset in `POKEMON.md` → Hitmongroove (open).

### [v.0.0.1595] - Double Barrel is een balmove
- Jordi: "artillery hoort dat wel te versterken toch?". Artillery versterkt Double Barrel nu (2x 60 wordt 2x 78); Bulletproof blokkeert hem. Test uitgebreid.

### [v.0.0.1596] - Impyre-lijn helemaal compleet
- Jordi: "akkoord, right of might prima". Learnsets, TM's en egg moves van Impyre en Blasphlamous in de ROM:
  - Beide: 1 Scratch, 1 Ember, 4 Fake Tears, 8 Fire Spin, 12 Snarl, 15 Spite, 18 Incinerate, 22 Torment, 25 Will-O-Wisp, 28 Burning Jealousy, 31 Nasty Plot, 35 Flamethrower, 39 Dark Pulse, 44 Fire Blast. Blasphlamous: Calamity bij de evolutie, 48 Fiery Wrath, 54 Overheat.
  - TM's beide: Toxic, Hidden Power, Sunny Day, Taunt, Protect, Light Screen, Reflect, Thunder Wave, Return, Double Team, Facade, Secret Power, Rest, Substitute, Baton Pass, Flamethrower, Fire Blast, Will-O-Wisp, Heat Wave, Dark Pulse, Snarl, Nasty Plot, Shadow Siphon, Knock Off, Fake Out, Dig, Rock Smash; alleen Blasphlamous Hyper Beam, Focus Blast, Earth Power, Strength.
  - Egg moves: Parting Shot, Memento, Tickle, Copycat.
- Ability-naam Right of Might blijft. Lijn helemaal compleet (geen `// VOORLOPIG`).

### [v.0.0.1597] - Batango: lore en voorstellen ronde 2
- Lore en besluiten van Jordi vastgelegd (lv 35, naast elkaar met Volugo, geen signature move); nieuwe voorstellen voor categorie, Pokédex, abilities, stats, learnset en TM's in `POKEMON.md` → Volugo en Batango (open).

### [v.0.0.1598] - Ski Jump: animatie r1 goedgekeurd
- Jordi: "akkoord, dit vind ik een van de weinige sprites die mag bewegen". Alleen documenten.

### [v.0.0.1599] - Zenith: signature move van Sunova met eigen animatie (r1)
- Jordi: "nee alleen zenith". Starbloom vervalt.
- Nieuwe move Zenith (Cosmic, special, 80, 100%, 10 PP; in de zon 1,5x, met Mega Sol altijd) in de game en de battle sim; test in `test/battle/grounded/fu_zenith.c`.
- Eigen animatie r1 (`data/battle_anim_scripts_fu_zenith.s`, `src/battle_anim_fu_zenith.c`, sprites uit `docs/concept/moves/zenith/maak_gfx.py`), GIF's in `docs/concept/moves/zenith/r1/`.

### [v.0.0.1600] - Volugo: evolutie, stats, lore en Pokédex
- Jordi: "op level 35 en naast elkaar, moeten 2 hele andere pokemon worden qua stats en moves. Reckless/Motor Drive akkoord, Batango anders, signature moves niet nodig."
- In de ROM en de battle sim: Emolga evolueert op lv 35, overdag in Volugo en 's nachts in Batango. Volugo Wingsuit, Reckless / Motor Drive, 70/115/60/60/65/140 (HP/Atk/Def/SpA/SpD/Spe); Pokédex-tekst uit Jordi's lore.
- Voorstellen voor Volugo's learnset en TM's in `POKEMON.md` → Volugo en Batango (open). Batango loopt in een eigen gesprek.

### [v.0.0.1601] - Sunova helemaal compleet: learnset en TM's
- Jordi: "Alles akkoord" (animatie Zenith r1, learnset, TM's).
- Learnset: 0 en 1 Zenith · 1 Morning Sun, Cosmic Power, Stardust, Happy Hour, Pound, Tackle, Growth · 4 Ingrain · 7 Absorb · 10 Mega Drain · 13 Leech Seed · 16 Razor Leaf · 19 Worry Seed · 22 Giga Drain · 25 Bullet Seed · 28 Petal Dance · 30 Pollen Haze · 31 Solar Beam · 34 Double-Edge · 36 Solar Flare · 39 Sunny Day · 41 Weather Ball · 43 Leaf Storm · 47 Synthesis · 50 Petal Blizzard · 56 Gamma Burst.
- TM's: alles van Sunflora plus Laser Beam, Trick Room en Flamethrower. Geen `// VOORLOPIG` meer; game en battle sim.

### [v.0.0.1602] - Ledinaut: technische velden en voorstellen ronde 1
- Groei Fast, egg group Bug, 50% vrouwelijk, 15 cycli (gelijk aan Ledyba/Ledian), catch rate 45, EXP 250 in de ROM en de battle sim.
- Voorstellen voor categorie, abilities, stats, evolutie en maten in `POKEMON.md` → Ledinaut (open).
- Lore (Jordi): "Ledinaut is de ultieme hero onder de Ledyba en Ledian. Zodanig veel gevlogen en geholpen dat die op meerdere planeten bekend is. Als die door de lucht vliegt lijkt het net een shooting star". Voorstel Pokédex, learnset en TM's in `POKEMON.md` (open).

### [v.0.0.1603] - Krassault helemaal compleet: Pokédex, learnset, TM's
- Jordi: "alles akkoord, zet het erin". Double Barrel animatie r1 goedgekeurd.
- Learnset: 0 Double Barrel · 1 Double Barrel, Water Spout, Sludge Bomb, Iron Defense, Acid Spray en de lv 1-moves van Octillery · 12 t/m 62 gelijk aan Octillery · 66 Focus Blast · 70 Hydro Cannon.
- TM's: alles van Octillery + Shadow Ball, Dark Pulse, Dragon Pulse, Dazzling Gleam, Focus Blast, Heavy Slam. Geen eigen egg moves.
- Geen `// VOORLOPIG` meer. In de game en de battle sim.

### [v.0.0.1604] - Lunacrim compleet
- Jordi: "berserk akkoord", "evolutie A idd", "geen extra signature move" (Crimson Moon blijft).
- In de ROM en de battle sim: Lunatone → Lunacrim op lv 40 met Solrock (of Solclipse) in het team; Levitate / Berserk; catch rate 30 en EXP 250, gelijk aan Solclipse. Test: `test/battle/grounded/fu_lunacrim_evolutie.c`.
- Jordi: "Alles overnemen". Blood Moon, 95/55/120/145/105/30 (550, HP/Atk/Def/SpA/SpD/Spe), genderloos, Mineral, 2,0 m / 320,0 kg, Pokédex, learnset (Crimson Moon bij de evolutie, Lava Plume, Heat Wave lv 52, Gamma Burst lv 60, verder alles van Lunatone) en TM's. Geen `// VOORLOPIG` meer.
- Conflictmarkeringen uit `fu_data.json` gehaald (stonden op `main`); waarden van Sunova en Dundragoon gelijk aan de ROM gehouden.

### [v.0.0.1605] - Moves die vaker raken spelen per treffer weer de juiste animatie
- Bij moves die vaker raken bleef de animatiebeurt op 0 staan, dus elke treffer speelde dezelfde variant. Bij Combination waren dat drie linkse jabs; nu linkse jab, rechtse jab en de zware cross met uitval en flits.
- Centraal hersteld in `CancelerMoveAnimation` (`src/battle_move_resolution.c`): de teller loopt na elke animatie op, zoals bij `attackanimation`. In het spel gemeten vóór en na: ook Double Slap, Comet Punch, Fury Attack, Triple Kick, Beat Up, Arm Thrust, Tail Slap, Triple Axel, Dual Wingbeat, Surging Strikes en Counterfeit Ball (nu elke treffer andere ballen) waren stuk en kloppen nu. Othismos gebruikt de animatie van Arm Thrust en gaat dus mee. Double Kick kiest geen variant en was niet stuk.
- Moves met een oplaadbeurt nagemeten (Solar Beam, Solar Blade, Fly, Dig, Dive, Bounce, Sky Attack, Skull Bash, Razor Wind, Phantom Force, Shadow Force, Meteor Beam, Electro Shot, Geomancy, Freeze Shock, Ice Burn, Sky Drop): eerst opladen, dan de aanval, ongewijzigd.
- De omweg in Double Barrel is eruit; die gebruikt nu dezelfde teller.
- GIF's van beide kanten in `docs/concept/moves/combination/`.

### [v.0.0.1606] - Sloshie-lijn compleet: learnsets, TM's en egg moves
- Jordi: "Alles akkoord".
- Learnsets, TM's en egg moves van Sloshie, Saunowman en Yetitowel in de ROM en de battle sim (voluit in `docs/concept/POKEMON.md`). Yetitowel leert Sauna Session bij de evolutie (lv 38). Egg moves: Ice Shard, Freeze-Dry, Mist, Bestow, Flail, Belly Drum.

### [v.0.0.1607] - Krickestro: signature move Concerto
- Jordi: "Concerto lijkt me tof, maak daar een goede animatie bij en zorg dat die iets meer scaled, want nu is die vrij zwak toch? nog geen 90 per beurt".
- **Concerto** (Fairy, special, geluid, 100%, 10 PP): drie beurten achter elkaar 60, 110 en 170 (was voorgesteld als 50/80/130; gemiddeld nu 113). Missen of Protect breekt het concert af. `EFFECT_CONCERTO`, test `test/battle/grounded/fu_concerto.c`.
- Animatie r1 in drie delen: concertzaal, violen → koper → heel orkest met pauken en bekkens; Krickestro dirigeert op de maat. Eigen muziek per deel (songs 627–629, `tools/grounded/fu_concerto.py`), de gevechtsmuziek pauzeert zolang. Opnames in `docs/concept/moves/concerto/r1/`; wacht op Jordi.
- Nieuwe tool `tools/grounded/maptools/movevideo.py`: neemt een move van meerdere beurten op met geluid, van beide kanten.

### [v.0.0.1608] - Shuppetto: Puppet Show en Twin Puppets met eigen animatie r1
- Jordi: "is puppet show niet wat OP? Of hetzelfde als Kangaskhan, dan is het prima, twin puppets ook goed. A prima".
- Nieuwe ability Puppet Show: werkt precies als Parental Bond (tweede klap van 25%, alleen boven de halve HP). Shuppetto: Prankster / Puppet Show.
- Nieuwe move Twin Puppets (Ghost, fysiek, 50, raakt twee keer, 100%, 10 PP; in dubbelgevechten elk doelwit één keer). Stapelt niet met Puppet Show. Tests: `test/battle/grounded/fu_shuppetto.c`.
- Eigen animatie r1: de twee mini-Shuppets van de sprite zakken om beurten aan hun touwtjes en zwaaien tegen het doelwit. GIF's van beide kanten: `docs/concept/moves/twin_puppets/r1/`.

### [v.0.0.1609] - Animatie Sauna Session goedgekeurd
- Jordi: "Animatie goedgekeurd" (r1). De Sloshie-lijn is daarmee helemaal af.

### [v.0.0.1610] - Batango compleet
- Jordi: "fruit vampire en contrary/unaware, akkoord verder, maar nog wat meer status moves". Batango in de game en de battle sim:
  - Fruit Vampire, Contrary / Unaware, 110/50/90/95/110/55 (510, HP/Atk/Def/SpA/SpD/Spe), 1,5 m / 20,0 kg, Pokédex, EXP 179, EV HP 2.
  - Emolga evolueert op lv 35: 's nachts Batango, anders Volugo.
  - Learnset: evolutie Topsy-Turvy; 1 Topsy-Turvy, Confuse Ray, Nuzzle, Tail Whip; 5 Double Team, 10 Quick Attack, 15 Thunder Shock, 18 Shock Wave, 20 Charge, 20 Air Cutter, 25 Acrobatics, 30 Spark, 35 Encore, 36 Yawn, 38 Parabolic Charge, 40 Volt Switch, 41 Eerie Impulse, 43 Slack Off, 45 Light Screen, 47 Giga Drain, 50 Discharge, 53 Air Slash, 55 Strength Sap, 58 Hurricane.
  - TM's: die van Emolga zonder U-turn en Wild Charge, plus Giga Drain, Shadow Ball, Reflect, Trick Room, Hyper Beam en Updraft.
- Een categorienaam mag nu 13 letters zijn (was 12), voor "Fruit Vampire".

### [v.0.0.1611] - Concerto: animatie goedgekeurd
- Jordi: "Animatie goedgekeurd" (r1). Voorstel learnset en TM's van Krickestro in `POKEMON.md` (open). Geen wijzigingen in de game.

### [v.0.0.1612] - Ledinaut compleet: Last Hope, stats, evolutie, learnset, TM's en Pokédex
- Jordi: "Jouw advies overnemen".
- Superhero, 75/130/65/40/110/110 (HP/Atk/Def/SpA/SpD/Spe, 530), 1,7 m / 52,0 kg; Ledian evolueert op lv 38 en leert dan Hero Dive.
- Nieuwe ability Last Hope: Attack +1 als hij binnenkomt in de beurt waarin een teamgenoot is uitgeschakeld of de beurt erna. Tweede ability naast Iron Fist. Test `test/battle/grounded/fu_last_hope.c`.
- Learnset tot lv 64 Supernova (met Shooting Star), TM's van Ledian plus Bulk Up, Close Combat, X-Scissor en Fly; Pokédex naar Jordi's lore. Geen `// VOORLOPIG` meer; game en battle sim.

### [v.0.0.1613] - Bibuilder helemaal compleet
- Jordi: "Alles goed, Foreman". Animatie Demolition r1 goedgekeurd; categorie Foreman.
- Learnset (Demolition bij de evolutie; Bibarel-moves op hetzelfde level, met o.a. Liquidation lv 31, Body Press 40, Hammer Arm 46, Wood Hammer 50, Wave Crash 56) en TM's in de game en de battle sim. Geen eigen egg moves: uit het ei komt Bidoof.

### [v.0.0.1614] - Silicobra (regional) en Salticonda: technische velden en stats Silicobra
- Jordi: "ok noteer dit alvast voor de pokemon die er nog aan komen en daarna kan je met silicobra beginnen, ik weet niet de originele stats, maar ik wil een beetje defensief".
- Silicobra (regional) houdt de originele stats 52/57/75/35/50/46 (HP/Atk/Def/SpA/SpD/Spe): die zijn al defensief.
- Technische velden gelijk aan Silicobra en Sandaconda: catch rate 255 / 120, EXP 63 / 179, EV Defense 1 / 2, Medium Fast, Field/Dragon, 20 cycli, 50% vrouwelijk. In de game en de battle sim.
- Patroon van de officiële regional forms is het uitgangspunt voor alle vormen die nog komen (`docs/lessen/TRAINERS.md`, `TODO.md`).
- Voorstellen ronde 1 in `POKEMON.md` → Silicobra-lijn (open).

### [v.0.0.1615] - Volugo compleet: learnset en TM's
- Jordi: "Volugo akkoord" (stats, learnset, TM's).
- Learnset: 0 Floaty Fall · 1 Floaty Fall · 1 Tailwind · 1 Defog · 1 Detect · 1 Thunder Shock · 4 Quick Attack · 7 Tail Whip · 10 Charge · 13 Spark · 16 Pursuit · 19 Double Team · 22 Shock Wave · 26 Electro Ball · 30 Acrobatics · 34 Light Screen · 36 Agility · 39 Take Down · 42 Wild Charge · 45 U-turn · 48 Updraft · 52 Brave Bird · 56 Double Edge · 60 Extreme Speed · 64 Volt Tackle.
- TM's: Baton Pass, Charge Beam, Cut, Defog, Double Team, Energy Ball, Facade, Flash, Hidden Power, Knock Off, Light Screen, Protect, Rain Dance, Rest, Return, Roost, Secret Power, Solar Beam, Substitute, Tailwind, Taunt, Thunder, Thunderbolt, Thunder Wave, Toxic, U-turn, Volt Switch, Wild Charge, Updraft, Brave Bird, Iron Head, Hyper Beam.
- Egg moves via Emolga. Geen `// VOORLOPIG` meer; game en battle sim.

### [v.0.0.1616] - Volugo: learnset tot lv 35 gelijk aan Emolga
- Jordi: "Trek Volugo gelijk". De moves tot lv 34 kwamen uit een andere Emolga-lijst dan die in de game.
- Learnset nu: 0 Floaty Fall · 1 Floaty Fall · 1 Tailwind · 1 Defog · 1 Detect · 1 Nuzzle · 1 Tail Whip · 5 Double Team · 10 Quick Attack · 15 Thunder Shock · 18 Shock Wave · 20 Charge · 20 Air Cutter · 25 Acrobatics · 30 Spark · 35 Encore · 36 Agility · 39 Take Down · 42 Wild Charge · 45 U-turn · 48 Updraft · 52 Brave Bird · 56 Double-Edge · 60 Extreme Speed · 64 Volt Tackle.
- Weg: Pursuit, Electro Ball en Light Screen (lv 34). Vanaf lv 36 ongewijzigd.

### [v.0.0.1617] - Krickestro compleet: stats, Pokédex, learnset, TM's
- Jordi: "Alles akkoord".
- Stats 90/120/80/60/75/105 (HP/Atk/Def/SpA/SpD/Spe, 530), EV Attack 3, 1,7 m / 45,0 kg; Pokédex: "A true maestro of music. Wherever it goes, it starts orchestrating. It can make any Pokémon sing or play music."
- Learnset: evolutie Concerto · 1 Concerto, Growl, Bide, Struggle Bug, Bug Bite, Disarming Voice · 10 Fury Cutter · 14 Leech Life · 18 Sing · 22 Focus Energy · 26 Slash · 30 X-Scissor · 34 Screech · 42 Play Rough · 46 Bug Buzz · 50 Perish Song · 54 Swords Dance · 58 Hyper Voice · 64 Boomburst.
- TM's: alles van Kricketune plus Play Rough, Dazzling Gleam, U-turn en Snarl. Geen `// VOORLOPIG` meer; game en battle sim.

### [v.0.0.1618] - Solclipse: technische velden en voorstellen
- In de ROM en de battle sim: catch rate 30, EXP 250, Fast, 25 cycli, genderloos, egg group Mineral (de laatste vier van Solrock).
- Voorstellen voor stats, abilities, evolutie, categorie, maten, learnset en TM's in `POKEMON.md` → Solclipse (open).

### [v.0.0.1619] - Solclipse: stats, abilities, evolutie, learnset en TM's
- Jordi: "Alles overnemen". In de ROM en de battle sim: 95/145/120/55/105/30 (HP/Atk/Def/SpA/SpD/Spe), Levitate / Drought, categorie Eclipse, 2,0 m / 310,0 kg.
- Solrock evolueert vanaf lv 40 met een Lunatone of Lunacrim in het team.
- Learnset: Totality bij de evolutie, Orbit lv 1, Barycenter lv 42, Re-Entry lv 64, verder die van Solrock; TM's van Solrock plus Power Gem, Heavy Slam en Laser Beam.
- Lore (Jordi): "aan het einde van zijn levensduur zit en daarom uit elkaar is gebrokkeld en eclipsed, maar dat duurt nog duizenden jaren"; Pokédex-tekst daarnaar. Solclipse is helemaal compleet.

### [v.0.0.1620] - Capykart: Pole Position, lore en Pokédex van de Capybarrel-lijn
- Jordi: "pole position". Nieuwe signature move Pole Position (Normal, fysiek, 55, 100%, 10 PP, +3 priority): gaat vóór Quick Attack en Extreme Speed en geeft Full Throttle +1. Test in `test/battle/grounded/fu_pole_position.c`.
- Eigen animatie r1 (`data/battle_anim_scripts_fu_pole_position.s`, `src/battle_anim_fu_pole_position.c`, sprites uit `docs/concept/moves/pole_position/maak_gfx.py`): startlichten van rood naar groen, de kart (party-icoon) rijdt dwars door het doelwit, finishvlag. GIF's in `docs/concept/moves/pole_position/r1/`.
- Lore van Jordi letterlijk in `POKEMON.md` → Capybarrel-lijn; Pokédexteksten van beide daaruit geschreven, in de ROM en de battle sim.
- Nog open: categorie, overige abilities, stats, evolutie, egg group, maten, learnset, TM's, egg moves.

### [v.0.0.1621] - Hitmongroove: Pokédex, categorie, stats en evolutie
- Jordi: "batcuada goed, B, B, level 42 en A". Animatie Batucada r1 goedgekeurd.
- In de ROM en de battle sim: categorie Rhythm, Pokédex B, stats 65/115/105/35/110/90 (520), Hitmontop → Hitmongroove op lv 42 (test `test/battle/grounded/fu_hitmongroove_evolutie.c`).
- Open: maten, learnset, TM's en Triple Kick voor Hitmontop (`POKEMON.md` → Hitmongroove).

### [v.0.0.1622] - Hitmongroove compleet: maten, learnset, TM's; Triple Kick voor Hitmontop
- Jordi: "Ja" (op maten, learnset, TM's en Triple Kick).
- 1,7 m / 62,0 kg. Learnset: bij de evolutie Batucada · 1 Batucada, Teeter Dance, Triple Kick, Tackle, Feint, Helping Hand, Focus Energy, Fake Out · 4 Quick Attack · 8 Gyro Ball · 12 Detect · 16 Rapid Spin · 20 Triple Kick · 21 Wide Guard, Quick Guard · 24 Sucker Punch · 28 Agility · 32 Dig · 36 Close Combat · 40 Counter · 44 Endeavor · 48 Encore · 52 Drill Run · 56 Swords Dance · 60 Uproar · 64 Victory Dance.
- Hitmontop leert Triple Kick nu ook op lv 20. 33 TM's en tutormoves (`POKEMON.md` → Hitmongroove). Geen `// VOORLOPIG` meer; game en battle sim.

### [v.0.0.1623] - Silicobra-lijn: Brine Battery, stats Salticonda, evolutie
- Jordi: "Akkoord", "Ja brine spray niet nodig" (overal A).
- Nieuwe ability **Brine Battery** (`ABILITY_BRINE_BATTERY`, "Ice and Water charge it."): Ice- en Water-moves doen niets, genezen 1/4 HP en laden hem op, zodat zijn volgende Electric-aanval dubbel doet (ook bij volle HP). De AI kent hem. Test: `test/battle/grounded/fu_brine_battery.c`.
- Silicobra (regional) en Salticonda: Brine Battery / Shed Skin, evolutie lv 32, Salt Snake / Salt Cone, 2,2 m / 10,0 kg en 3,8 m / 90,0 kg; Salticonda 110/75/135/70/95/25 (HP/Atk/Def/SpA/SpD/Spe, 510). Geen signature move. In de game en de battle sim.
- Voorstellen Pokédex, learnsets, TM's en egg moves in `POKEMON.md` → Silicobra-lijn (open).

### [v.0.0.1624] - Capykart: snelle stats en rug iets lager
- Jordi: "De rug sprite mag ietsje lager, snelle versie akkoord". Stats 85/105/85/40/70/115 (HP/Atk/Def/SpA/SpD/Spe, 500); rug in het gevecht 4 px lager.
- Voorstel learnset, TM's en egg moves staat in `POKEMON.md` → Capybarrel-lijn, wacht op Jordi.

### [v.0.0.1625] - Silicobra-lijn: lore
- Lore van Jordi voor Silicobra (regional) en Salticonda vastgelegd, met de technische aanvulling over pekel, zoutkorst en zweven; nieuwe Pokédex-voorstellen in `POKEMON.md` → Silicobra-lijn (open). Alleen documenten.

### [v.0.0.1626] - Silicobra-lijn helemaal compleet: Pokédex, learnsets, TM's en egg moves
- Jordi: "Nee sprite niet veranderen. Het is pokemon lore. [...] Magnet Rise en Salt Cure uitstekend".
- Silicobra (regional): 1 Wrap · 1 Sand Attack · 5 Minimize · 8 Thunder Shock · 10 Brutal Swing · 15 Bulldoze · 18 Spark · 20 Headbutt · 25 Glare · 28 Salt Cure · 30 Dig · 35 Zing Zap · 38 Recover · 41 Mirror Coat · 45 Coil · 50 Earthquake.
- Salticonda (0 = bij de evolutie): 0 Body Press · 0 Magnet Rise · 1 Body Press · 1 Magnet Rise · 1 Iron Defense · 1 Block · 1 Wrap · 1 Sand Attack · 5 Minimize · 8 Thunder Shock · 10 Brutal Swing · 15 Bulldoze · 18 Spark · 20 Headbutt · 25 Glare · 28 Salt Cure · 30 Dig · 35 Zing Zap · 38 Recover · 41 Mirror Coat · 45 Coil · 50 Earthquake · 55 Wild Charge.
- TM's volgens `POKEMON.md` → Silicobra-lijn; egg moves Mud-Slap, Belch, Poison Tail, Yawn. Geen `// VOORLOPIG` meer; game en battle sim.

### [v.0.0.1627] - Shuppetto: stats en evolutie
- Jordi: "Doe toch maar de B stats, voor de rest prima".
- In de ROM en de battle sim: 95/130/95/70/90/50 (HP/Atk/Def/SpA/SpD/Spe, 530), Puppeteer, Pokédex, 1,8 m / 40,0 kg; Banette evolueert op lv 42 met een Shuppet in het team (test `test/battle/grounded/fu_shuppetto_evolutie.c`).
- Voorstel learnset en TM's in `POKEMON.md` → Shuppetto (open).

### [v.0.0.1628] - Realm Trio-thema: nieuwe poging, drie schetsen (22 dec)
- Van scratch, `tools/grounded/trio_theme.py`, songs 630-632 (`MUS_FU_VS_TRIO_A/B/C`): A goedgekeurde intro + nieuw nummer, B tinku in 12/8, C zwaar en breed. Previews `docs/concept/muziek/previews/fu_vs_trio_nieuw_a/b/c.mp3`. Schets 6 (617) blijft staan. Gemeten: 0 overlopen, piek 105-107/127. Wacht op Jordi.

### [v.0.0.1629] - Capybarrel-lijn helemaal compleet
- Jordi: "8px akkoord, maak maar compleet". Rug Capykart 8 px lager; animatie Pole Position r1 blijft zo.
- Barrel / Kart; Own Tempo/Sturdy → Full Throttle/Own Tempo; Capybarrel 60/55/75/30/50/30 (HP/Atk/Def/SpA/SpD/Spe, 300); evolutie bij een level-up met Rollout (lv 28); Field, 50% vrouwelijk; 0,7 m / 45 kg en 1,5 m / 95 kg.
- Learnsets, TM's en egg moves in de ROM en de battle sim (voluit in `POKEMON.md` → Capybarrel-lijn); Capykart leert Pole Position bij de evolutie. Geen `// VOORLOPIG` meer.

### [v.0.0.1630] - Muziekstudie: lagen in de originele Gen 3-gevechtsnummers (22 dec)
- Op verzoek van Jordi (geen nieuwe versies, eerst ontleden): `docs/concept/muziek/LAGEN_STUDIE.md`, tool `tools/grounded/lagen_studie.py`, aanvulling in `docs/lessen/MUZIEK_MELODIE.md`. Alleen documenten en tools.

### [v.0.0.1631] - Abra-lijn (regional): voorstellen ronde 1
- Besluiten van november gebundeld, waarden van het origineel en eerste voorstellen in `POKEMON.md` → Abra-lijn (open). Alleen documenten.

### [v.0.0.1632] - Gevechtsintro Mamallpa r1 (22 dec)
- Jordi: "Bouw een gevechtsintro voor Mamallpa, die duidelijk pas bij haar pachamama status". Nieuwe transitie `B_TRANSITION_MAMALLPA` (`src/data/mamallpa_intro.h`), precies vier maten van haar thema (8,3 s); op de eerste bombo is het beeld wit en begint het gevecht. `BattleSetup_StartLegendaryBattle` kiest bij Mamallpa deze intro + Battle! Mamallpa (song 618).
- Maat 1: de grond klopt en de wereld sluit zich in een chakana (Andeskruis) om de speler. Maat 2: sterrennacht, haar berg groeit uit de aarde (banden in haar eigen palet: sneeuw, rood, roze, oker, turquoise; twee uitlopers als haar armen). Maat 3: nacht → dageraad → dag ("pacha" = wereld én tijd), de banden lichten op, de berg ademt, cantuta's bloeien open. Maat 4: drie treden van de chakana achter de top in goud, groen en blauw (de drie werelden van het Realm Trio, zelfde volgorde als haar gevechtsanimatie), dan licht.
- Invulling van Claude (wacht op Jordi): chakana, melkweg, akkerterrassen, cantuta's en de kleur per wereld. Geen gezicht en geen Pokémon-sprite in beeld.
- Art volledig uit `tools/grounded/mamallpa_intro.py`; opnemen met beeld en geluid: `tools/grounded/maptools/introvideo.py`. Video: `docs/concept/intros/mamallpa/r1/`.
- Gemeten in de emulator: geen weggevallen beelden (alleen tijdens het laden, als het zwart is); kaart en speler staan er na het gevecht weer. Game en battle sim bouwen; ±14,8 MB vrij.

### [v.0.0.1633] - Realm Trio (Kunturay, Pumakay, Yakuray): voorstellen ronde 1
- Besluiten van november gebundeld, zwaktes uit de typetabel en eerste voorstellen (stats, abilities, signature moves, categorie, maten) in `POKEMON.md` → Realm Trio (open). Alleen documenten.

### [v.0.0.1634] - Shuppetto helemaal compleet: learnset en TM's
- Jordi: "learnset en TM's akkoord". In de ROM en de battle sim, geen `// VOORLOPIG` meer; egg moves lopen via Shuppet.
- Learnset: Banette's moves op dezelfde levels, nieuw 0/1 Twin Puppets, 1 Throat Chop, 46 Topsy-Turvy, 50 Spirit Shackle, 54 Foul Play, 64 Poltergeist. TM's: precies die van Banette (35).

### [v.0.0.1635] - Realm Trio: ronde 1 akkoord, lore en nieuwe ability voor Pumakay voorgesteld
- Jordi: "Allemaal goede ideeën, bedenk ook lore"; Pumakay's ability was gelijk aan Armor Tail (Farigiraf). Voorstellen voor ability, lore en Pokédex in `POKEMON.md` → Realm Trio (open). Alleen documenten.

### [v.0.0.1636] - Realm Trio-thema: kern met losse partijen (22 dec)
- Jordi akkoord met de ontleding; variatie in opbouw tussen OST-nummers vastgelegd (`MUZIEK_MELODIE.md`). Kern van een nieuw trio-thema (song 633 `MUS_FU_VS_TRIO_KERN`, `trio_theme.py kern`): twee gelijkwaardige melodieën, eigen basriff, eigen paukenfiguur. Wacht op Jordi.

### [v.0.0.1637] - Abra-lijn (regional): lore en voorstellen ronde 2
- Lore van Jordi voor Abra, Kadabra en Alakazam vastgelegd; voorstellen voor abilities, een signature move met kaarten en Pokédex in `POKEMON.md` → Abra-lijn (open). Alleen documenten.

### [v.0.0.1638] - Lotad-lijn (gaucho): voorstellen ronde 1
- Uitgangspunt uit de repo, technische velden en voorstellen voor stats, abilities, evolutie, signature Malambo, categorie, maten en lore in `POKEMON.md` → Lotad-lijn (open). Alleen documenten.

### [v.0.0.1639] - Staryu-lijn (regional): voorstellen ronde 1
- Besluiten van november gebundeld, waarden van het origineel en eerste voorstellen (abilities, stats, evolutie, categorie, signature move) in `POKEMON.md` → Staryu-lijn (open). Alleen documenten.

### [v.0.0.1640] - Dustly-lijn: vergeleken met Toedscool en Wiglett, voorstellen ronde 1
- Gemeten wat gelijk blijft tussen Tentacool/Toedscool en Diglett/Wiglett (`docs/lessen/TRAINERS.md` → Convergente soorten). Voorstellen voor stats, abilities, evolutie, categorie, maten en Pokédex in `POKEMON.md` → Dustly-lijn (open). Alleen documenten.

### [v.0.0.1641] - Poliwag-lijn (regional): voorstellen ronde 1
- Besluiten van november gebundeld, waarden van het origineel, zwaktes uit de typetabel en eerste voorstellen plus lore in `POKEMON.md` → Poliwag-lijn (open). Alleen documenten.

### [v.0.0.1642] - Oddish-lijn (onderwater): voorstellen ronde 1
- Uitgangspunt uit de repo, technische velden en voorstellen voor stats, abilities, evolutie, signature Deep Vent, categorie, maten en lore in `POKEMON.md` → Oddish-lijn (open). Alleen documenten.

### [v.0.0.1643] - Hitmonlee en Hitmonchan (regional): voorstellen ronde 1
- Jordi: "dit worden 2 glass cannons". Eerdere besluiten gebundeld, waarden van het origineel en eerste voorstellen in `POKEMON.md` → Hitmonlee en Hitmonchan (open). Alleen documenten.

### [v.0.0.1644] - Rufflet-lijn (regional): voorstellen ronde 1
- Besluiten van november gebundeld, waarden van het origineel en eerste voorstellen voor Rufflet (regional) en Harpiary in `POKEMON.md` → Rufflet-lijn (open). Alleen documenten.

### [v.0.0.1645] - Baltoy-lijn (regional): voorstellen ronde 1
- Besluiten van november gebundeld, waarden van het origineel, zwaktes uit de typetabel en eerste voorstellen (abilities, stats, categorie, maten, signature Petrify, lore) in `POKEMON.md` → Baltoy-lijn (open). Alleen documenten.

### [v.0.0.1646] - Oricorio-dansen (samba, tango, cumbia): voorstellen ronde 1
- Uitgangspunt uit de repo, technische velden, zwaktes en voorstellen voor stats, abilities, nectars en dansmoves in `POKEMON.md` → Oricorio-dansen (open). Alleen documenten.

### [v.0.0.1647] - Jynx (regional): voorstellen ronde 1
- Besluiten van november gebundeld, waarden van het origineel en voorstellen voor stats, abilities, signature Siren Song, categorie, maten, lore en Pokédex in `POKEMON.md` → Jynx (regional) (open). Alleen documenten.

### [v.0.0.1648] - Pincurchin (regional): voorstellen ronde 1
- Besluiten van november gebundeld, waarden van het origineel, zwaktes en eerste voorstellen (stats, abilities, signature move, categorie, maten) in `POKEMON.md` → Pincurchin (regional) (open). Alleen documenten.


### [v.0.0.1649] - Regiaqua en Regicosmo: stats, abilities en signature moves
- Lore samen met de andere Regi's (Jordi: "Toffe ideeën"): Regiaqua komt uit de draaikolk die ontstond toen Regigigas de continenten versleepte; Regicosmo is het origineel waar de anderen naar gemaakt zijn. Jordi over de stats: "akkoord met de stats"; over signature moves: "Dan kan het wel".
- In de ROM: stats (HP/Atk/Def/SpA/SpD/Spe) Regiaqua 80/200/100/50/100/50, Regicosmo 80/50/100/200/100/50; categorie Trench / Orrery; maten en technische velden.
- Nieuwe abilities: Maelstrom (contact = vast in een draaikolk, zoals Whirlpool) en Celestial Body (contactmoves halve schade). Beide Regi's hebben ook Clear Body.
- Nieuwe moves: Crush Depth (Water, fysiek, 80, verlaagt altijd Defense) en Alignment (Cosmic, special, 130, raakt twee beurten later), met eigen animaties r1 (`docs/concept/moves/crush_depth/r1/`, `docs/concept/moves/alignment/r1/`); de planeten van Alignment komen uit het model van Regicosmo.
- Voorstellen voor learnsets, TM's en Pokédex in `POKEMON.md`. Vijf nieuwe tests (`fu_regis.c`) slagen; game en battle sim bouwen; ±14,8 MB vrij.
- `movevideo.py` neemt nu meerdere moves tegelijk op uit één ROM.

### [v.0.0.1650] - Mime-lijn (Mr. Mime regional → Mr. Prime): voorstellen ronde 1
- Besluiten van november gebundeld, waarden van het origineel, zwaktes uit de typetabel en eerste voorstellen (stats, abilities, evolutie, signature Bartitsu, categorie, maten, lore) in `POKEMON.md` → Mime-lijn (open). Alleen documenten.

### [v.0.0.1651] - DJ Rotom: voorstellen ronde 1
- Uitgangspunt uit de repo, technische velden, zwaktes en voorstellen voor stats, abilities, eigen move Bass Drop, Key Item Boombox, learnset, TM's en Pokédex in `POKEMON.md` → DJ Rotom (open). Alleen documenten.

### [v.0.0.1652] - Gevechtsintro Mamallpa r2: de berg is Mamallpa (22 dec)
- Jordi over r1: "Hij is prachtig, alleen misschien dat we iets doen waarin we duidelijk kunnen maken dat de berg Mamallpa is. Misschien ogen die openen, of barsten die vormen zodat het duidelijk is dat de berg beweegt, of iets anders". Voorstel Claude (barsten, armen, sneeuw, ogen): "Ja akkoord, denk je dat je het genoeg op Mamallpa kan doen lijken?"
- Maat 1–3 ongewijzigd. Vanaf het eind van maat 3: gloeiende barsten langs haar eigen omtrek, het gesteente brokkelt van onder naar boven af, haar armen komen omhoog, de sneeuw glijdt van haar kap, en in de schaduw gaan haar ogen langzaam open. De chakana staat als stralenkrans achter haar hoofd. Nog steeds 8,3 s.
- Zij is niet hertekend: het gekozen model (`gemini_gekozen_r7.png`) 1:1 op zijn eigen raster (199 breed). Afwijking: het gezicht ligt in de schaduw en de lijnen onder de neus zijn weg (Claude; de eindsprite heeft daar ook een ander gezicht).
- Emulator: geen weggevallen beelden in beeld, kaart en speler na het gevecht goed. Game en battle sim bouwen; ±14,8 MB vrij. Video: `docs/concept/intros/mamallpa/r2/`.

### [v.0.0.1653] - Abra-lijn (regional): Prankster, stats, evoluties en Pokédex
- Jordi: "Prankster bedoelde ik, rest akkoord met Pick a Card. Prankster enige ability ook voor Kadabra." Pick a Card vervalt ("te zwak en te random").
- In de ROM en de battle sim: Abra 45/20/35/90/60/65 (315), Kadabra 45/35/40/105/65/115 (405), Alakazam 60/50/60/115/90/130 (505, HP/Atk/Def/SpA/SpD/Spe); lv 16 en 37; Drifter / Apprentice / Charlatan; maten en technische velden van het origineel; Pokédex.
- Voorstellen ability Abra, signature met kaarten, learnsets, TM's en egg moves in `POKEMON.md` → Abra-lijn (open).

### [v.0.0.1654] - Realm Trio-thema: versie D, compleet nummer uit de kern (22 dec)
- Jordi: "Het is lastig om echt goed te horen hoe het klinkt als het geen geheel is". Song 634 `MUS_FU_VS_TRIO_D` (`trio_theme.py d`): goedgekeurde intro + per deel een andere samenstelling, laatste refrein een octaaf hoger. 0 overlopen, piek 120/127. Preview `fu_vs_trio_nieuw_d.mp3`. Wacht op Jordi.

### [v.0.0.1655] - Battle! Trainer, ronde 5: twee melodieën tegelijk (schetsen A en B)
- Jordi: "Doe een nieuwe poging voor een trainer battle theme". Van scratch (`tools/grounded/fu_trainer_battle.py`); alleen de goedgekeurde intro (tot 5 s) blijft, met aan het eind een roffel naar het nieuwe tempo.
- Loop langzamer dan ronde 4 (188 bpm): **A** (song 624) 141 bpm, 75 s; **B** (song 625) dezelfde noten op 160 bpm, 66 s. Song 626 (oude C) weg.
- Volgens `LAGEN_STUDIE.md`: steeds twee zelfstandige melodieën tegelijk, eigen basriff, twee delen zonder leidende melodie, per deel een andere bezetting. Verdeling per deel in `docs/concept/muziek/TRAINER_BATTLE.md` §14; previews `fu_vs_trainer_a/b.mp3`.
- Xylofoon (13) en pizzicato (45) in de `fu`-set (vanilla-samples); `Arr.start_bpm` voor een intro in een ander tempo.

### [v.0.0.1656] - Staryu-lijn (regional): ronde 1 in de ROM, voorstellen ronde 2
- Jordi: "Akkoord, het zijn echte koekjes". In de ROM en de battle sim: Well-Baked Body / Natural Cure, Staryu 45/45/65/70/60/55 (340), Starmie 80/50/100/115/105/70 (520, HP/Atk/Def/SpA/SpD/Spe), evolutie met een Shiny Stone, categorie Cookie / Iced Cookie, maten en technische velden van het origineel.
- Voorstellen voor Pokédex, learnsets en TM's in `POKEMON.md` → Staryu-lijn (open).

### [v.0.0.1657] - Dustly-lijn helemaal compleet
- Jordi: "Stats wil ik B, verder alles akkoord". In de ROM en de battle sim, geen `// VOORLOPIG` meer: Dustly 40/35/40/100/45/50, Hauntflare 60/50/60/115/65/55, Gengas 80/65/75/130/80/70 (HP/Atk/Def/SpA/SpD/Spe); evolutie lv 25/37; Levitate met Stench / Flame Body / Afterglow; Dust Cloud / Newborn Star / Failed Star; Pokédex, maten, egg group Mineral.
- Nieuwe ability **Afterglow** (Gengas): moves x1,3 in de eerste beurt op het veld, ook na terugwisselen (2 tests, geslaagd).
- Learnsets, TM's en egg moves van Claude (`POKEMON.md` → Dustly-lijn); Jordi mag nog wijzigen.

### [v.0.0.1658] - Poliwag-lijn (regional): Cinnabar, Quicksilver, stats en evoluties
- Jordi: "Poison Touch en Cinnabar. Akkoord met A verder". Hele lijn Poison Touch / Cinnabar (nieuwe ability: wie hem met een Fire-aanval raakt is zwaar vergiftigd). Poliwrath 85/125/80/50/75/95 (510); Poliwag en Poliwhirl zoals het origineel. Evoluties lv 25 en Ice Stone; Tadpole / Harlequin / Harlequin.
- Nieuwe move Quicksilver (Poison, fysiek, 40, 100%, 20 PP, +1 priority, vuistmove) met eigen animatie r1 (`docs/concept/moves/quicksilver/`), wacht op Jordi.
- Voorstellen ronde 2 (Pokédex, learnsets, TM's, egg moves) in `POKEMON.md` → Poliwag-lijn. Getest: `test/battle/grounded/fu_cinnabar.c`.

### [v.0.0.1659] - Lotad-lijn (gaucho): ronde 1 in de ROM, signature Malambo
- Jordi: "Alles overnemen, lore is ook akkoord.  Stevige beuker". In de ROM en de battle sim: Lotad 50/45/45/25/50/25, Lombre 75/95/70/35/60/45, Ludicolo 100/120/95/40/80/65 (HP/Atk/Def/SpA/SpD/Spe), Own Tempo / Intimidate → Dancer / Intimidate, lv 14 en Sun Stone, Pampas Weed / Hothead / Laid-Back, 4,0 / 40,0 / 75,0 kg, EV's Attack 1/2/3, verder de technische velden van het origineel.
- Nieuwe move **Malambo** (Ground, fysiek, 80, 100%, 10 PP, dansmove, Speed +1) met eigen animatie r1 (`docs/concept/moves/malambo/r1/`) en tests (`fu_malambo.c`).
- Voorstellen ronde 2 (Pokédex, learnsets, TM's, egg moves) in `POKEMON.md` → Lotad-lijn (open).

### [v.0.0.1660] - Realm Trio in de ROM: Kunturay, Pumakay en Yakuray
- Jordi: "Nooit supereffectief voor Pumakay, lore klopt, bouw maar". In de ROM en de battle sim: stats (600), categorie (Upper World / Living World / Underworld), maten, Pokédex en technische velden.
- Nieuwe abilities: **Upper Realm** (tegenstanders kunnen hun stats niet verhogen), **Living Realm** (Pumakay en zijn partner worden nooit supereffectief geraakt), **Lower Realm** (tegenstanders kunnen geen HP herstellen, ook niet met items). De AI houdt er rekening mee.
- Nieuwe signature moves: **Sunfall** (Fire, fysiek 100, telt ook als Flying), **Reclaim** (Grass, special 90, plant Leech Seed), **Undertow** (Ghost, special 90, houdt 4 à 5 beurten vast). Animaties ronde 1 in `docs/concept/moves/{sunfall,reclaim,undertow}/r1/`, wachten op Jordi.
- Learnsets en TM's staan er voorlopig in (`// VOORLOPIG`), voorstel in `POKEMON.md` → Realm Trio.
- Tests: `test/battle/grounded/fu_realm_trio.c`, alle geslaagd.

### [v.0.0.1661] - Oddish-lijn (onderwater): Hydrothermal, stats en evoluties
- Jordi: "Hydrothermal. Fire stone. Verder A, signature move too much idd". Nieuwe ability **Hydrothermal** (Vileplume; regen versterkt zijn Fire-moves ×1,5 in plaats van ze te halveren; test `fu_hydrothermal.c`), AI ziet regen als voordeel.
- In de ROM en de battle sim: stats gelijk aan het origineel (320 / 395 / 505), Swift Swim / Run Away → Stench / Flame Body → Hydrothermal / Flame Body, lv 21 en Fire Stone, categorie Seaweed / Lava Lump / Sea Vent, maten en technische velden. Geen signature move.
- Pokédex, learnsets, TM's en egg moves staan als `// VOORLOPIG` in de ROM (`POKEMON.md` → Oddish-lijn, ronde 2).

### [v.0.0.1662] - Baltoy-lijn (regional): ronde 1 in de ROM, Petrify opnieuw
- Jordi: "Prima, petrify is wel erg zwak. Naam goed idee, maar move moet iets anders doen". Stats, abilities, evolutie, categorie, maten en technische velden in de ROM en de battle sim (`fu_data.json`); Pokédex-teksten voorlopig, learnsets volgen.
- Drie nieuwe voorstellen voor Petrify in `POKEMON.md` → Baltoy-lijn (open).

### [v.0.0.1663] - Regiaqua en Regicosmo compleet, met gevechtsintro
- Jordi: "Ja regiaqua b, bouw nog de gevechts intro zoals de andere regis en de regi theme". Animaties van Crush Depth en Alignment r1 goedgekeurd.
- Learnsets, TM's en Pokédex van beide in de ROM en de battle sim (Regiaqua versie B); geen `// VOORLOPIG` meer. Lijn compleet.
- Gevechtsintro: dezelfde transitie als Regirock, Regice en Registeel (`B_TRANSITION_REGIAQUA`, `B_TRANSITION_REGICOSMO`), met hun eigen zeven stippen (opgemeten uit de frontsprite) in hun eigen stipkleur, op Battle! Regi (`MUS_VS_REGI`). Start via `special StartRegiBattle`; ook in het debugmenu.
- Opnames: `docs/concept/intros/regis/r1/`; patronen naast de andere Regi's: `docs/concept/intros/regis/voorbeeld.png`. ±14,7 MB vrij.

### [v.0.0.1664] - Pincurchin (regional): data in de ROM, nieuwe ability Contact Mine
- Jordi: "480 bst, contact mine en toxic debris. Lore mag jij doen, verder A". Stats 70/110/120/75/90/15 (HP/Atk/Def/SpA/SpD/Spe), Contact Mine / Toxic Debris, Sea Mine, 0,5 m / 15,0 kg, geen signature move.
- **Contact Mine** (nieuw): het eerste contact kost de aanvaller 1/3 van zijn max HP; na wisselen weer scherp. De AI houdt er rekening mee.
- Lore, Pokédex, learnset (16 moves), 25 TM's en 4 egg moves (`POKEMON.md` → Pincurchin (regional)).

### [v.0.0.1665] - Jynx (regional): stats, Siren Song en Smoochum in de ROM
- Jordi: "Ja Jynx mag best een buff dus dat is prima. Punk Rock past qua naam niet. Siren Song goed". Stats 75/55/60/125/90/100 (505) en de technische velden van het origineel.
- Nieuwe move **Siren Song** (Dark, special, 80, 100%, 10 PP, geluidsmove; het doel kan niet meer wisselen of vluchten) met eigen animatie r1: twee slierten noten zweven naar het doelwit, cirkelen eromheen en sluiten zich (`docs/concept/moves/siren_song/r1/`).
- Smoochum staat weer aan en evolueert op lv 30 in deze Jynx; de gewone Jynx blijft eruit (`FU_JYNX`).
- Voorstellen ronde 2 (ability, learnset, TM's) in `POKEMON.md` → Jynx (regional).

### [v.0.0.1666] - Dustly-lijn: learnsets, TM's en egg moves akkoord
- Jordi: "Akkoord". Niets veranderd in de ROM; alleen documenten.

### [v.0.0.1667] - Poliwag-lijn (regional) helemaal compleet
- Jordi: "Animatie, lore, learnsets, TM's en egg moves akkoord". Pokédex, learnsets, TM's en egg moves in de ROM en de battle sim, geen `// VOORLOPIG` meer; animatie van Quicksilver (r1) goedgekeurd.

### [v.0.0.1668] - Lotad-lijn (gaucho) helemaal compleet
- Jordi: "Akkoord" op ronde 2 en de Malambo-animatie. In de ROM en de battle sim, geen `// VOORLOPIG` meer: Pokédex, learnsets, TM's en egg moves.
- Lotad: 1 Astonish, Growl · 3 Mud-Slap · 6 Bullet Seed · 9 Sand Attack · 12 Headbutt · 15 Bulldoze · 18 Leech Seed · 21 Sunny Day · 24 Stomp · 27 Seed Bomb · 30 Synthesis · 33 Dig · 36 Take Down · 42 Earthquake.
- Lombre: 0 Fake Out · 1 Fake Out, Low Kick, Taunt, Astonish, Growl · 3 Mud-Slap · 6 Bullet Seed · 9 Sand Attack · 12 Headbutt · 15 Bulldoze · 16 Low Sweep · 18 Leech Seed · 20 Swagger · 21 Sunny Day · 22 Storm Throw · 24 Stomp · 26 Knock Off · 27 Seed Bomb · 30 Synthesis · 32 Stomping Tantrum · 33 Dig · 35 Drain Punch · 36 Take Down · 39 Scary Face · 42 Earthquake · 45 Close Combat.
- Ludicolo: 0 Malambo · 1 Malambo, Teeter Dance, Slack Off, Body Slam, Fake Out, Low Kick, Taunt, Astonish, Growl · 3 Mud-Slap · 6 Bullet Seed · 9 Sand Attack · 12 Headbutt · 15 Bulldoze · 16 Low Sweep · 18 Leech Seed · 20 Swagger · 21 Sunny Day · 22 Storm Throw · 24 Stomp · 26 Knock Off · 27 Seed Bomb · 30 Synthesis · 32 Stomping Tantrum · 33 Dig · 35 Drain Punch · 36 Take Down · 39 Scary Face · 42 Earthquake · 45 Close Combat · 50 Superpower · 54 Victory Dance · 60 Headlong Rush.
- TM's Lotad 19, Lombre 28, Ludicolo 30 (ook Hyper Beam en Disco Inferno); egg moves Counter, Flail, Tickle, Teeter Dance.

### [v.0.0.1669] - Pincurchin (regional): helemaal compleet
- Jordi: "Akkoord, Pincurchin is compleet" (lore, Pokédex, learnset, TM's en egg moves). Alleen documenten.

### [v.0.0.1670] - Gevechtsintro Mamallpa r3: de berg verandert vloeiend (22 dec)
- Jordi over r2: "Hoe de berg Mamallpa wordt gaat misschien iets te haperend. Is daar iets aan te doen of zeg je dat wordt lastig".
- Oorzaak: de berg wisselde in blokken van 8×8 pixels. Nu gaat het per pixel: een grillige, gloeiende rand trekt van de voet naar de top en daarachter komt Mamallpa tevoorschijn. Ook de barsten groeien per pixel. Volgorde, muziek en lengte (8,3 s) zijn gelijk gebleven.
- Hersteld uit r2: bij de blauwe puls bleven er rode vierkantjes op haar kraag en rechterzij.
- Techniek: 325 tiles met 10 mengpaletten, 18.250 pixels op een tijdlijst (±60 KB). Emulator: geen weggevallen beelden in beeld, kaart na het gevecht goed. Video: `docs/concept/intros/mamallpa/r3/`.

### [v.0.0.1671] - Mime-lijn (regional): ronde 1 in de ROM, signature Bartitsu
- Jordi: "Allemaal A. Benadruk in de lore dat het extreme gentleman zijn misschirn wel te veel. En Mime jr code niet aanpassen. In sielo alleen wordt die deze vorm".
- In de ROM en de battle sim: Mr. Mime (regional) 60/95/75/60/80/90 en Mr. Prime 80/120/85/60/95/80 (HP/Atk/Def/SpA/SpD/Spe), Technician / Filter, Shadowboxer / Gentleman, maten, technische velden, Mr. Mime → Mr. Prime lv 42.
- Mime Jr. met Mimic wordt in Sielo deze Mr. Mime (`REGION_SIELO`); zijn bestaande evoluties zijn ongewijzigd.
- Nieuwe move Bartitsu (Fighting, fysiek, 80, 100%, 10 PP, `EFFECT_BARTITSU`): rekent met de hoogste Attack van gebruiker en doelwit, elk met zijn eigen Attack-stages. Eigen animatie r1 met de wandelstok (`docs/concept/moves/bartitsu/r1/`). Tests slagen.
- Voorstellen ronde 2 (Pokédex, learnsets, TM's) in `POKEMON.md` → Mime-lijn (open).

### [v.0.0.1672] - Mime-lijn (regional): Pokédex, learnsets en TM's in de ROM
- Jordi: "Mr Prime iets meer moves". Zes extra voor Mr. Prime: Coaching, Circle Throw, Slack Off (lv 1), Psycho Cut (54), Parting Shot (57), Swords Dance (64, ook TM).
- Pokédex, learnsets en TM's van ronde 2 in de ROM en de battle sim; geen `// VOORLOPIG` meer. Egg moves lopen via Mime Jr.

### [v.0.0.1673] - Jynx (regional): Oblivious / Forewarn
- Jordi: "Oblivious" (in plaats van Punk Rock). In de ROM en de battle sim.

### [v.0.0.1674] - Mime-lijn (regional) helemaal compleet: animatie Bartitsu goedgekeurd
- Jordi: "Akkoord" op animatie r1 van Bartitsu. Alleen documenten.

### [v.0.0.1675] - Abra-lijn (regional) helemaal compleet: Pick a Card, Sturdy, movesets
- Jordi: "Pick a Card is goed, maar alle 4 de kaarten hebben een ander side effect naast de damage. Abra gewoon Sturdy".
- Nieuwe move **Pick a Card** (`MOVE_PICK_A_CARD`, signature Alakazam): Dark, special, 90, 100%, 10 PP. Schade altijd gelijk; harten heelt de helft van de schade, schoppen flinch, klaver verwart, ruiten Sp. Def -1. Test `test/battle/grounded/fu_pick_a_card.c`; animatie r1 in `docs/concept/moves/pick_a_card/r1/`.
- Abra: Sturdy. 1 Endure · 1 Sleep Talk · 5 Astonish · 10 Thief · 15 Snarl.
- Kadabra (0 = bij de evolutie): 0 Confusion · 1 Confusion · 1 Kinesis · 1 Teleport · 1 Snarl · 18 Psybeam · 21 Thunder Wave · 23 Taunt · 27 Dazzling Gleam · 30 Recover · 33 Psychic · 36 Dark Pulse · 40 Trick · 43 Encore · 46 Nasty Plot.
- Alakazam: 0 Pick A Card · 1 Pick A Card · 1 Confusion · 1 Kinesis · 1 Teleport · 1 Barrier · 1 Encore · 1 Snarl · 18 Psybeam · 21 Thunder Wave · 23 Taunt · 27 Dazzling Gleam · 30 Recover · 33 Psychic · 38 Dark Pulse · 42 Trick · 46 Nasty Plot · 50 Parting Shot · 54 Skill Swap · 58 Future Sight · 62 Transmutation.
- TM's volgens `POKEMON.md` → Abra-lijn; egg moves Encore, Barrier, Fake Tears, Switcheroo, Memento. Geen `// VOORLOPIG` meer; game en battle sim.

### [v.0.0.1676] - Staryu-lijn (regional) helemaal compleet
- Jordi: "Akkoord" op ronde 2. In de ROM en de battle sim: Pokédex, learnsets en TM's; geen `// VOORLOPIG` meer. Geen egg moves (genderloos).
- Staryu: 1 Tackle, Harden · 4 Fairy Wind · 7 Rapid Spin · 8 Confuse Ray · 12 Sweet Scent · 16 Swift · 24 Psybeam · 28 Dazzling Gleam · 32 Light Screen · 36 Power Gem · 40 Psychic · 44 Mystical Fire · 48 Recover · 52 Misty Terrain · 56 Strange Steam.
- Starmie: 0 Decorate · 1 Decorate, Cosmic Power, Psyshock, Take Down · verder gelijk aan Staryu · 60 Future Sight.

### [v.0.0.1677] - Oddish-lijn (onderwater) helemaal compleet
- Jordi: "Eruption past goed". Pokédex, learnsets (Vileplume Eruption lv 64), TM's en egg moves definitief in de ROM en de battle sim, zoals voorgesteld in `POKEMON.md` → Oddish-lijn; Jordi mag nog wijzigen. Geen `// VOORLOPIG` meer.

### [v.0.0.1678] - Regi-intro r2: symmetrische stippen
- Jordi: "De rondjes zijn niet mooi symmetrisch, de sprite staat in een angle he". De patronen van Regiaqua en Regicosmo staan nu recht van voren: elke rij gespiegeld rond het midden van het scherm, rijen op gelijke afstand. Opnames `docs/concept/intros/regis/r2/`, vergelijking `voorbeeld.png` (r1: `voorbeeld_r1.png`).

### [v.0.0.1679] - Baltoy-lijn (regional): Petrify in de ROM, learnsets en TM's voorgesteld
- Jordi koos C: Petrify (signature Claydol (regional)) is Rock, special, 80, 100%, 10 PP, 30% kans op verlamming. Eigen animatie r1 (steen kruipt over het doelwit, grijs beeld, klap), van beide kanten opgenomen: `docs/concept/moves/petrify/r1/`.
- Learnsets (voorlopig) en TM's van Baltoy en Claydol in de ROM en de battle sim; voorstel in `POKEMON.md` → Baltoy-lijn (open).

### [v.0.0.1680] - Baltoy-lijn (regional) helemaal compleet
- Jordi: "Akkoord met alles, maak de Baltoy-lijn compleet". Petrify-animatie r1, Pokédex, learnsets en TM's van Baltoy en Claydol zijn definitief; geen `// VOORLOPIG` meer in de ROM en de battle sim. Geen egg moves (genderloos).

### [v.0.0.1681] - Gevechtsintro Mamallpa: terug naar r2 (22 dec)
- Jordi over r3: "Niet beter en de berg is nu minder mooi vooraf al. Gewoon de vorige pakken dan?" Code en graphics staan weer precies op r2; r3 blijft alleen als video bewaard (`docs/concept/intros/mamallpa/r3/`).

### [v.0.0.1682] - Oricorio-dansen (samba, tango, cumbia) compleet, drie nieuwe nectars
- Jordi: "Allemaal A en lore is aan jou. Baseer je op de andere oricorio". In de ROM en de battle sim, geen `// VOORLOPIG` meer: stats en technische velden als de andere vier; Dancer met Chlorophyll (samba), Intimidate (tango) of Swift Swim (cumbia); Pokédex-teksten van Claude.
- Nieuwe items Green, Black en Blue Nectar (eigen kleuren): alle zeven vormen wisselen onderling. Getest in de emulator (Baile → samba, tango → cumbia; op de eigen vorm geen effect). Nog niet te vinden in de wereld.
- Learnset van de andere Oricorio's plus Petal Dance lv 52 (samba) en Aqua Step lv 28 (cumbia); TM's plus Giga Drain/Solar Beam/Energy Ball, Snarl/Dark Pulse/Knock Off en Scald/Surf; egg moves gelijk.

### [v.0.0.1683] - Hitmonlee en Hitmonchan (regional): ronde 1 in de ROM, Bicycle Kick en Ice Breaker, Tyrogue terug
- Jordi: "A, nieuwe ability is overkill? Gewoon bestaande. Signature moves wel prima Glassblown en sculpture"; lore vastgelegd in `POKEMON.md`. Glass cannons met het totaal van het origineel (455): Hitmonlee 45/140/40/35/60/135 (Reckless / Unburden), Hitmonchan 50/145/45/35/65/115 (Iron Fist / Inner Focus).
- Nieuwe moves met eigen animatie r1 (wachten op Jordi): **Bicycle Kick** (Fire 130, 90%; halve HP kwijt bij een misser) en **Ice Breaker** (Ice 110; eigen Defense -1; een slaande ijskubus, zoals zijn vuist).
- Tyrogue staat weer in de ROM en evolueert op lv 20 naar Hitmonlee (regional), Hitmonchan (regional) of Hitmontop. `FU_TYROGUE_HITMONLEE_HITMONCHAN` is gesplitst in `FU_TYROGUE` (aan) en `FU_HITMONLEE_HITMONCHAN` (uit).
- Pokédex, learnsets en TM's voorgesteld (ronde 2, open).

### [v.0.0.1684] - DJ Rotom in de ROM, Boombox, en de Rotom-apparaten gerepareerd
- Jordi: "Zoals de andere Rotom, qua ability en geen signature move. Flash Cannon". Stats 50/65/107/105/107/86 (HP/Atk/Def/SpA/SpD/Spe), Levitate, Plasma, 0,3 m / 0,3 kg, learnset en TM's van Rotom. Eigen cry (`CRY_ROTOM_DJ`) en hij zweeft nu. Pokédextekst nog `// VOORLOPIG`.
- Nieuw Key Item Boombox (₽3000): Rotom wordt DJ Rotom en leert Flash Cannon; nog eens gebruiken maakt er weer gewone Rotom van. Icoon: `tools/grounded/rotom_appliance_icons.py`.
- **Bug opgelost:** Microwave Oven, Washing Machine, Refrigerator, Electric Fan en Lawn Mower gaven sinds de expansion-update wel de move, maar niet de vorm. In de emulator getest met Boombox en Lawn Mower.

### [v.0.0.1685] - Revelation Dance kleurt per type
- Jordi: "Ja, kleur Revelation Dance per type". De bloemen, bollen, golf, klap en ring nemen de kleur van het type van de move aan (`src/battle_anim_fu_revelation_dance.c`); Normal houdt het oude geel. Opgenomen met alle zeven Oricorio's en met de tegenstander als gebruiker: `docs/concept/moves/revelation_dance/r1/`.

### [v.0.0.1686] - Pick a Card: power 90 naar 80
- Jordi: "Verlaag de power maar naar 80". De vier bijeffecten blijven gelijk; animatie r1 goedgekeurd.

### [v.0.0.1687] - Jynx (regional) helemaal compleet
- Jordi: "Allemaal akkoord, zet maar in de ROM". Learnset, TM's (32), categorie Siren, 1,4 m / 32,0 kg en Pokédex in de ROM en de battle sim, geen `// VOORLOPIG` meer; animatie r1 van Siren Song goedgekeurd. Egg moves lopen via Smoochum.

### [v.0.0.1688] - Mamallpa: begonnen (technische velden)
- Jordi: "Mamallpa bouwen". In de ROM en de battle sim: catch rate 3, EXP 340, EV's 3 Sp. Atk, Slow, genderloos, geen eieren.
- Voorstellen ronde 1 (stats, ability, signature move, categorie, maten, lore, Pokédex, learnset, TM's) in `docs/concept/POKEMON.md` → Mamallpa; wachten op Jordi. Al die waarden staan nog als `// VOORLOPIG` in de ROM.

### [v.0.0.1689] - Petrify: ontbrekende sectieregel, `make check` linkt weer
- `data/battle_anim_scripts_fu_petrify.s` miste `.section script_data`; de testbuild brak daardoor bij het linken. Animatie ongewijzigd.

### [v.0.0.1690] - Realm Trio helemaal compleet
- Jordi: "Akkoord" op de animaties (Sunfall, Reclaim, Undertow), learnsets en TM's van Kunturay, Pumakay en Yakuray. Geen `// VOORLOPIG` meer.

### [v.0.0.1691] - Gevechtsintro's voor Kunturay, Pumakay en Yakuray (r1)
- Jordi: "Bouw nu een gevechtsintro voor alle 3". Drie eigen intro's van 6 seconden op hun thema (`MUS_FU_VS_TRIO_D`): `B_TRANSITION_KUNTURAY`, `B_TRANSITION_PUMAKAY`, `B_TRANSITION_YAKURAY`, automatisch bij `BattleSetup_StartLegendaryBattle`. In de game en de battle sim-build.
- Kunturay komt boven de wolken uit de zon en duikt brandend; bij Pumakay groeit een kale mijn terug tot bos; bij Yakuray loopt de kaart onder water en gaat de poort van de onderwereld open.
- Code `src/data/realm_intro.h`, art `tools/grounded/realm_intro.py`, video's in `docs/concept/intros/<naam>/r1/`. Wacht op Jordi.

### [v.0.0.1692] - Realm Trio-thema: versies E en F (22 dec)
- E (song 635 `MUS_FU_VS_TRIO_E`): de stukken van D met doorlopende bas en pauken, na Jordi over D: "Het zijn leuke stukken, maar het voelt niet echt als een geheel meer". Afgekeurd: "Aan het einde van de intro komt er dus een stuk elektrische gitaar maar die kapt gelijk af naar alleen een baslijn. Dat is een beetje een drop teasen die uitblijft. Schrap alles na de intro en begin opnieuw".
- F (song 636 `MUS_FU_VS_TRIO_F`, `trio_theme.py f`): intro ongewijzigd, alles daarna nieuw; het gitaarloopje van de intro landt direct in een vol gitaarrefrein. 0 overlopen, piek 115/127. Preview `fu_vs_trio_nieuw_f.mp3`. Wacht op Jordi.

### [v.0.0.1693] - Rufflet-lijn (regional): Harpiary met Iron Talons in de ROM, lore en Pokédex
- Jordi: "Harpiary moet een unieke build tov Braviary zijn, maar idd zelfde stat totaal. Verder prima, bedenk jij maar lore". In de ROM en de battle sim: Keen Eye / Sheer Force → Tough Claws / Stakeout, lv 34, Eaglet / Iron Talon, maten, technische velden, lore en Pokédex.
- Stats Harpiary nu een trage, gepantserde beuker: 80/135/115/40/85/55 (HP/Atk/Def/SpA/SpD/Spe, 510). Stats, learnsets, TM's en egg moves staan als `// VOORLOPIG` (`POKEMON.md` → Rufflet-lijn).
- Nieuwe signature **Iron Talons** (Steel, fysiek, 65, 100%, 10 PP; dubbele kracht op de helft van de HP of lager; test `fu_iron_talons.c`) met eigen animatie r1: vier stalen klauwen grijpen, en knijpen door als de kracht verdubbelt. Wacht op Jordi.

### [v.0.0.1694] - Presentatie: plan en gevechtsinterface ronde 1 (schetsen)
- Jordi wil de game mooier en origineler maken zonder 3D/60 fps en met zo weinig mogelijk Gemini; besluiten en volgorde in `docs/concept/PRESENTATIE.md` (achtergronden per gebied op basis van onze kaarten, arena's, eigen interface, titelscherm en game-intro).
- Gevechtsinterface ronde 1: drie richtingen als schets (`docs/concept/interface/r1/`): A weefsel, B strak donker, C Emerald opgefrist. Wacht op Jordi; nog niets in de code.

### [v.0.0.1695] - Bicycle Kick r2: Hitmonlee blijft stilstaan
- Jordi: "Bicycle kick liever met een stilstaande hitmonlee". Hij springt niet meer zelf; zijn schoppende been (uit zijn frontsprite) haalt om op het doelwit en trekt een boog van vuur. Opnames: `docs/concept/moves/bicycle_kick/r2/`.

### [v.0.0.1696] - Gevechtsintro's Realm Trio r2: zonder de Pokémon in beeld
- Jordi: "De sprites in de intros zien er klunzig uit" / "Nee de sprites überhaupt moeten eruit". Kunturay, Pumakay en Yakuray zijn uit hun intro's; de wereld, het licht, een schaduw (Kunturay) en ogen (Pumakay, Yakuray) doen het werk.
- Video's `docs/concept/intros/<naam>/r2/`. Wacht op Jordi.

### [v.0.0.1697] - Battle! Trainer, ronde 6: het hele nummer uit de intro gevormd
- Jordi over ronde 5: "Na de intro lijkt het een heel ander nummer te worden"; "te whimsical. Net Banjo game muziek [...] niet echt trainer battles".
- Intro van 4 naar 10 maten: de eerste 4 ongewijzigd, dan een tweede slagwerklijn (2 maten) en trompetten in akkoorden op het intromotief (4 maten), daarna het hoofdthema.
- Alle delen komen uit de intro (motief, groove, loop); één tempo; alleen klanken uit de intro plus trombone. **A** (624) 188 bpm, **B** (625) 172 bpm. Opbouw en tijden: `docs/concept/muziek/TRAINER_BATTLE.md` §16.

### [v.0.0.1698] - Rufflet-lijn (regional) helemaal compleet
- Jordi: "Close Combat wel, verder prima". Harpiary leert Close Combat via TM; stats, learnsets, TM's en de animatie van Iron Talons akkoord. In de ROM en de battle sim, geen `// VOORLOPIG` meer.

### [v.0.0.1699] - Hitmonlee en Hitmonchan (regional): helemaal compleet
- Jordi: "Animaties goedgekeurd, rest akkoord, zet maar in de ROM". Pokédex, learnsets (Bicycle Kick en Ice Breaker op lv 44) en TM's (29 en 31) in de ROM en de battle sim; Tyrogue op lv 20 en de maten akkoord. Egg moves via Tyrogue.

### [v.0.0.1700] - Gevechtsinterface: richting B gekozen, ronde 2 (type en font, schetsen)
- Jordi: "Ik houd van kleur dus vind die zwarte tof." Drie manieren om het type te tonen (symbool per knop, naamplaatje, symbool + inforegel) en drie fonts (huidig, vet, vette hoofdletters) in `docs/concept/interface/r2/`. Nog niets in de code.

### [v.0.0.1701] - Gevechtsinterface: eigen, donkere interface in de ROM
- Jordi: "Ja, bouw het symbool plus inforegel met die fontmix, a wel het netst he qua font".
- **Actiemenu:** vier gekleurde knoppen op een rij (Battle, Pokémon, Bag, Run); links/rechts (of omhoog/omlaag) erdoorheen, B naar Run blijft.
- **Moves:** elke knop in de kleur van het type met het typesymbool; erboven een inforegel met type, categorie, power, effectiviteit (groen/rood) en PP (kleurt bij weinig PP). Nieuw symbool voor Cosmic (ringplaneet).
- **Healthboxes:** donkere vakken tegen de schermrand, HP-balk van 48 naar 96 pixels, exp-balk over de hele onderrand, status tussen naam en level. In dubbelgevechten wisselt Start nog steeds tussen balk en cijfers.
- Berichten, ja/nee, level-up en move-info (L) in dezelfde stijl; ook evolutie, ei uitbroeden en ruilen (zelfde tekstvak).
- **Font:** vet op de knoppen, het gewone font voor de rest. Omschakelen: `FU_BUTTON_FONT_BOLD` in `include/fu_battle_ui.h`; beide in `docs/concept/interface/r3/knopfont_vet_en_dun.png`.
- Code: `src/fu_battle_ui.c`; graphics en fonts uit `tools/grounded/gevechtsinterface.py`. Geldt ook voor de battle sim.

### [v.0.0.1702] - Gevechtsinterface: dun font op de knoppen
- Jordi: "Nee vet is juist minder netjes voor mijn gevoel". `FU_BUTTON_FONT_BOLD` staat nu op `FALSE`: overal het gewone font (a).

### [v.0.0.1703] - Revelation Dance per type goedgekeurd
- Jordi: "Akkoord". De Oricorio-dansen zijn helemaal af. Alleen documenten.

### [v.0.0.1704] - Gevechtsinterface: L schakelt alle move-info
- Jordi: "Het moet slim blijven en zeker niet dubbelop", "Ik zou die hele balk dan triggerable willen maken. Dat wanneer je die info niet nodig hebt dat je het clean kan maken", "zodra je dan op l hebt gedrukt verdwijnt ook de l move info op dat moment".
- **Standaard dicht:** alleen de vier moveknoppen, nu hoger zodat ze de hele strook vullen.
- **L:** inforegel (type, categorie, power, effectiviteit, PP) en het vak met accuracy en uitleg verschijnen samen, het L-knopje verdwijnt meteen. Nog eens L (of B) maakt alles weer schoon. Categorie en power staan niet meer dubbel; het vak is een rij lager.
- A kiest de move nu ook als de info open staat (eerst sloot A alleen het vak). In dubbelgevechten blijft de inforegel dan staan bij het kiezen van een doel, met de effectiviteit per doel.
- Beeld: `docs/concept/interface/r3/L_dicht_en_open.png`.

### [v.0.0.1705] - Mamallpa: voorstellen ronde 2
- Jordi: "Three realms ook meh, laten we iets meer de Pachamama lore kant op gaan". Nieuwe voorstellen voor ability, signature move, lore en Pokédex in `POKEMON.md` → Mamallpa. Alleen documenten.

### [v.0.0.1706] - DJ Rotom compleet, en DJ Rotoms jukebox in het startmenu
- Jordi: "Pokedex A, want hij wil zeker requests." Tekst A is definitief; DJ Rotom heeft geen `// VOORLOPIG` meer.
- **Jukebox** (JUKEBOX in het startmenu): DJ Rotom danst op de maat, met een dansvloer die per tel van kleur wisselt en een equalizer die de echte geluidskanalen volgt. 131 nummers in zes categorieën (Sielo, Battles, Towns, Routes, Places, Events); A speelt of stopt, B gaat terug en zet de muziek van de kaart weer aan.
- Nummers kunnen achter een flag ("???"), nog nergens gebruikt. Nieuw nummer: regel in `tools/grounded/jukebox.py`. Details en open vragen: `docs/concept/PRESENTATIE.md`.
- Startmenu met negen regels past nu in beeld (vak zonder witruimte boven en onder).
- Ungrounded nagekeken: de Rotom-apparaten werken daar wel; de fout ontstond pas door een latere expansion-versie. Niets gewijzigd.

### [v.0.0.1707] - Jukebox speelt door tijdens het rondlopen
- Jordi: "Ja laat doorspelen tijdens rondlopen, platen vinden in de wereld, maar werken we pas later uit, voor nu alles beschikbaar."
- Een gekozen nummer blijft spelen na het sluiten van de jukebox: ook na warps, op de fiets en bij surfen. Gevechten en scènes houden hun eigen muziek; daarna begint het nummer opnieuw. Stoppen in de jukebox zet de muziek van de kaart weer aan.
- Platen vinden staat in `TODO.md` voor later.

### [v.0.0.1708] - Mamallpa: compleet
- Jordi: "Reap and Sow en Return to Earth, rest akkoord, behalve het effect van return to earth, voelt wat zwakjes voor een Arceus type Pokemon". Alle akkoord bevonden data in de ROM en de battle sim; geen `// VOORLOPIG` meer.
- Nieuwe ability **Reap and Sow** (`ABILITY_REAP_AND_SOW`): wie haar met een aanval raakt verliest 1/4 van de schade die hij deed, ook zonder contact.
- Nieuwe move **Return to Earth** (`EFFECT_RETURN_TO_EARTH`), met een sterker effect dan het voorstel: Ground, special, 120, raakt ook Flying-types en zwevers; na een KO heelt ze 1/2 van haar HP en komt een uitgeschakelde teamgenoot terug met 1/2 HP. Effect en animatie r1 (`docs/concept/moves/return_to_earth/r1/`) wachten op Jordi. De AI kent beide gevolgen.
- Tests: `test/battle/grounded/fu_mamallpa.c`.

### [v.0.0.1709] - Menu's: schetsen ronde 1
- Jordi over de gevechtsinterface: "Ja ziet er netjes uit, goed gecentreerd, niks buiten het scherm. Ik ben tevreden." En: "We gaan pokedex, bag etc ook allemaal een andere layout geven, het moet echt als een nieuwe game voelen".
- Schetsen op 240x160 met de echte fonts, sprites en iconen: startmenu, tas, team en Pokédex in twee layouts, Pokédexpagina (info en stats) en statusscherm. Elk scherm heeft de kleur van zijn knop. `docs/concept/interface/menus_r1/` (`vel_1.png`, `vel_2.png`). Nog niets in de code.

### [v.0.0.1710] - Mamallpa: Return to Earth zonder heal, rug iets lager
- Jordi: "too much for return to earth, doe maar alleen de revive en geen heal. Mamallpa klein beetje naar beneden nog". Return to Earth geeft na een KO alleen nog een uitgeschakelde teamgenoot terug met 1/2 HP; is er geen, dan is het een gewone aanval. De rugsprite staat 4 pixels lager, zodat hij niet meer boven het tekstvak zweeft.

### [v.0.0.1711] - Gevechtsintro's Realm Trio r3: schaduwen en een inzoom
- Jordi over r2: "De achtergronden zijn top, het idee met de schaduw van Kunturay is top, alleen het mist iets. De ogen passen niet echt." Richting: "een stuk achtergrond (...) waar dingen gebeuren, bijv de vlammen bij Yakuray en dat er dan een schaduw of een extreme inzoom ofzo is naar een gevechtstransitie", zonder "assets die knullig getekend zijn en niet lijken".
- Achtergronden gelijk, ogen eruit. Kunturay: zijn schaduw schiet over de wolken naar de zon. Pumakay: stap voor stap groeit het bos naar je toe, dan valt zijn schaduw erover. Yakuray: blauwe vlammen gaan een voor een aan en werpen zijn schaduw in de poort.
- Slot bij alle drie: extreme inzoom, de schaduw in. Schaduwen = omtrek van de gekozen modellen.
- Nog steeds 6 seconden op het thema. Video's in `docs/concept/intros/<naam>/r3/`.

### [v.0.0.1712] - Mamallpa: animatie en rug goedgekeurd
- Jordi: "Ik bedoelde de rug, animatie is goed zo". Return to Earth r1 en de lagere rug zijn definitief; Mamallpa is af. Alleen documenten.

### [v.0.0.1713] - Gevechtsintro's Realm Trio goedgekeurd
- Jordi over r3: "Ja super nice".

### [v.0.0.1714] - Sielo-muziek: vier nummers afgekeurd, Altiplano zonder intro
- Jordi: "alleen altiplano na 9 sec, Keccles en Mamallpa zijn goed". La Paz, Samba, Reggaeton Gang en Battle! Wild Sielo zijn uit de jukebox (songs staan nog in de ROM, nergens gebruikt).
- Altiplano (612) begint nu meteen bij het goede deel: de intro van 4 maten is eruit, de rest is noot voor noot gelijk.

### [v.0.0.1715] - Startmenu in de nieuwe stijl
- Jordi: "Start 2 is heerlijk intuïtief, pokedex 1, uiteindelijk ook area, cry etc etc". Later: "Base stats tabblad zeker in pokedex", "Knowledge is power".
- **Startmenu** is nu een strook onderin met acht gekleurde knoppen (4x2), bestuurd met alle vier de richtingen: Pokédex, Pokémon, Bag, PokéNav / naam, Save, Options, Jukebox. Exit is weg: B en Start sluiten het menu al.
- **Debugmenu:** open het startmenu en druk op **Select** (stond eerst als regel bovenaan). De testtools zijn aangepast.
- Code: `src/start_menu.c`; gedeeld tekengereedschap van gevecht en menu's in `src/fu_ui.c`. Beeld: `docs/concept/interface/menus_r1/start_in_de_game.png`.

### [v.0.0.1716] - Vier afgekeurde Sielo-nummers uit de ROM
- Jordi: "Haal die vier ook helemaal uit de ROM". La Paz, Samba, Reggaeton Gang en Battle! Wild Sielo zijn weg (MIDI's, constanten, songtabel en de code in `fu_themes.py`). Songnummers 613–616 zijn vrij; de andere nummers houden hun nummer. De gedeelde instrumenten blijven.

### [v.0.0.1717] - Realm Trio-thema: versie G, de roep van de intro als hoofdthema (22 dec)
- Jordi over F: "Nee, het wordt nog steeds een ander nummer". Daarna: "De melodie in de eerste 4 seconden. Die mag het worden, maar dan gespeeld door elektrische gitaar, meer instrumenten etc. En we bouwen het nummer op zoals we afgesproken hebben, dus rijker, niet 1 instrument die alles bepaalt".
- Song 637 `MUS_FU_VS_TRIO_G` (`trio_theme.py g`): intro ongewijzigd, alles daarna uit de zampoña-roep; tweede melodie 73% van de tijd aanwezig. 0 overlopen, piek 120/127. Preview `fu_vs_trio_nieuw_g.mp3`. Wacht op Jordi.

### [v.0.0.1718] - Kaartprototypes ronde 1: zes plekken in één gebouwenstijl
- Beelden (nog niet in de ROM) van Startstad, Hoogvlakte, Zoutvlakte met schroothoop, Sneeuwbergen, Woestijndorp en Ruïnestad: `docs/concept/kaarten/proto1/`.
- Alle gebouwen komen uit Emerald; per streek andere dak- en muurkleuren. Voorstel voor een eigen Sielo-Center en -Mart met pannendak. Overzicht: `gebouwen.png`.
- Nieuw getekend: zoutkorst, rails, Inca-muur, sneeuw op daken. Budget per kaart geteld: Startstad gebruikt nog te veel paletten.
- Les van Jordi over de oude mock-ups van La Paz/altiplano: gebouwen niet consistent en de bergen kloppen niet met het perspectief. Afgekeurd, staat in `docs/lessen/KAARTEN.md`.
- Bouwscripts: `tools/concept/kaarten/`.

### [v.0.0.1719] - Pokédex in de nieuwe stijl, met stats-tabblad
- Jordi: "pokedex 1, uiteindelijk ook area, cry etc etc", "Base stats tabblad zeker in pokedex", "Knowledge is power".
- **Lijst:** grote sprite met nummer en types links, zeven rijen met icoon en balletje rechts. Links/rechts = een pagina, Start = naar het einde of het begin, Select = zoeken. Omhoog/omlaag vasthouden scrolt steeds sneller; de grote sprite laadt pas als je stilstaat.
- **Pagina per Pokémon** met tabbladen Info, Stats, Area, Cry, Size en Colors.
- **Stats:** zes balken, totaal, abilities en de evoluties met icoon en methode (ook "Lv35 day" / "Lv35 night"). Ook zichtbaar als je de soort alleen gezien hebt; een evolutie die je nog niet zag is een "?".
- Area, Cry, Size, Colors en de pagina na het vangen in dezelfde stijl. Het zoekscherm heeft alleen nieuwe kleuren, de indeling is nog de oude.
- **Bug opgelost (bestond al):** bij soorten zonder kleurvarianten kon Colors "???" tonen voor een gewone, gevangen Pokémon.
- Code: `src/fu_pokedex.c`, haakjes in `src/pokedex.c` (`FU_POKEDEX`). `FuPx` in `src/fu_ui.c` tekent nu per tegelrij en is veel sneller. Beeld: `docs/concept/interface/menus_r1/pokedex_in_de_game.png`.

### [v.0.0.1720] - Swablu-lijn (regional): begonnen
- Technische velden van het origineel overgenomen (catch rate 255 / 45, Erratic, Flying/Dragon, 50%, EXP, EV) en evolutie op lv 30, in de game en de battle sim.
- Voorstellen ronde 1 (stats, abilities, signature Storm Front, categorie, maten) in `POKEMON.md` → Swablu-lijn; wacht op Jordi.

### [v.0.0.1721] - Battle! Trainer, ronde 7: eerst de intro
- Jordi: "dat stuk tussen 2 en 4 sec moet meer herhalen, laten we daar eerst op focusen". Twee intro's van 14 maten: A (624) herhaalt de groove vier keer, B (625) trompetmotief + groove vier keer.
- Nieuwe vaste regel (Jordi): "als er geluid wegvalt heeft het dus geen zin om het toe te voegen, we bouwen voor de gba". `Arr.strict` stopt nu bij elke weggevallen noot; beide intro's hebben er 0.

### [v.0.0.1722] - Kaartprototypes ronde 2: Watervalstad in twee stijlen
- Jordi over ronde 1: "ik vind dit saai en vanilla". Nieuwe plattegrond met vier hoogtes, drie watervallen, bruggen en een lagune, twee keer gebouwd: met Emerald-tegels en in een volledig eigen tekenstijl (ook Center, Mart en gym). Plus dezelfde eigen tegels als hoogland, sneeuw en nacht.
- Alleen beelden (`docs/concept/kaarten/proto2/`), niet in de ROM; wacht op Jordi. De eigen stijl is nog te groot voor een tileset (1478 tegels, 29 paletten; grens 1024 en 13).

### [v.0.0.1723] - Realm Trio-thema: versie H, spannender akkoorden (22 dec)
- Jordi over G: "Beter. Alleen nu is de akkoordprogressie te veilig. De eerste lijn klopt, maar de rest is daarna net teveel hetzelfde voor de 3 lijnen erna (of noem je dat maten)".
- Song 638 `MUS_FU_VS_TRIO_H` (`trio_theme.py h`): lijn 1 van het thema gelijk, lijn 2-4 nieuwe melodie en akkoorden (Am-F, Dm-Bb, C-D), middendeel in G-mineur, klimmende canon. 0 overlopen, piek 116/127. Preview `fu_vs_trio_nieuw_h.mp3`. Wacht op Jordi.

### [v.0.0.1724] - Battle! Trainer, ronde 8: euforische blazers en de hoofdmelodie
- Jordi koos intro A: "hij hoeft maar 1 keer te herhalen en dan moeten de blazers wat meer euforisch zijn en hoger en dan begint de hoofd melodie".
- Song 624: groove één keer herhaald, blazers in majeur (Bb–C–F–A7, tot F6), daarna 16 maten hoofdmelodie. 0 weggevallen noten.

### [v.0.0.1725] - Swablu-lijn (regional): compleet, met Storm Front
- Jordi: "Trage special tank Altaria, rest akkoord. Lore gaat vooral in het verschil qua wolken met origineel. Bouw animatie van de move. Verder goed".
- Swablu 60/30/60/55/75/45, Static / Fluffy, Static Bird; Altaria 100/60/105/115/105/55, Static / Levitate, Thunderhead (HP/Atk/Def/SpA/SpD/Spe).
- Nieuwe move **Storm Front** (`MOVE_STORM_FRONT`, signature Altaria): Dragon, special, 80, 100%, 10 PP, daarna regen. Animatie r1 in `docs/concept/moves/storm_front/r1/`, test `test/battle/grounded/fu_storm_front.c`.
- Swablu: 1 Peck · 1 Growl · 3 Thunder Shock · 6 Sing · 9 Charge · 12 Disarming Voice · 15 Mist · 18 Shock Wave · 21 Round · 24 Thunder Wave · 27 Refresh · 30 Air Slash · 33 Cotton Guard · 37 Discharge · 41 Safeguard · 45 Hurricane · 49 Thunder.
- Altaria: 0 Storm Front · 1 Storm Front · 1 Cotton Guard · 1 Roost · 1 Thunder Shock · 1 Charge · 1 Sing · 1 Peck · 1 Growl · 12 Disarming Voice · 15 Mist · 18 Shock Wave · 21 Round · 24 Thunder Wave · 27 Refresh · 30 Air Slash · 34 Cotton Spore · 38 Discharge · 42 Hyper Voice · 46 Hurricane · 50 Dragon Pulse · 54 Thunder · 58 Perish Song · 64 Draco Meteor.
- Pokédex, TM's en egg moves: `POKEMON.md` → Swablu-lijn. Game en battle sim.

### [v.0.0.1726] - Negen Pokémon Centers in de eigen stijl
- Jordi: "Zelf denk ik dat er in een eigen stijl veel meer potentie zit om buiten de lijntjes te kleuren. Maak eens een aantal pokemon centers. Paar kleiner, paar groter, verschillende ontwerpen."
- Dorpje, Treinwagon, Missiepost, Hoogland, Paalwoning, Berghut, Schip, Grote stad, Bolgebouw (`docs/concept/kaarten/proto2/pokemon_centers.png`, `tools/concept/kaarten/centers.py`). Alleen beelden; Jordi legt ze aan een maat voor.

### [v.0.0.1727] - Tas in de nieuwe stijl: raster met itemiconen
- Jordi: "Oja verkeerd, alle 3 2" (Start 2, Tas 2, Team 2) en "Itemcategorie met l en r switchen als extra mogelijkheid zou lekker zijn ook".
- **Raster van 6 x 3** met iconen en aantallen, vijf vakiconen bovenin, naam en omschrijving onderin. Bij TM's staan type, power, accuracy en PP er altijd bij.
- **Bediening:** L/R wisselt van vak bij elke knoppeninstelling; links/rechts aan de rand van het raster doet dat ook. Select pakt een item op en zet het op het gekozen vakje, Start sorteert, B sluit (geen "Close bag"-regel meer).
- Geldt overal: veld, gevecht, verkopen in de winkel, item geven vanuit het team.
- Yes, No, Cancel, Use, Give, Toss en Register staan nu in de hele game in gewone letters in plaats van hoofdletters.
- Code: `src/fu_bag.c`, haakjes in `src/item_menu.c`; vakiconen via `tools/grounded/tas_tabs.py`. Beeld: `docs/concept/interface/menus_r1/tas_in_de_game.png`.

### [v.0.0.1728] - Altiplano: nieuwe mix (22 dec)
- Jordi: "Het klinkt best oké, maar soms komt er een gekke distortion in, plus sommige noten worden soms vals. Het moet zeker zo relaxed blijven klinken".
- **Distortion:** het windgeluid (ruiskanaal) onder het middendeel (34–51 s) was laag gerommel, half zo sterk als de fluit; eruit.
- **Vals:** de vibrato op lange fluittonen sloeg ±1 halve toon uit (gemeten; nu ±13 cent), de tweede zampoña speelde een F# die niet in de toonsoort zit (speelt nu akkoordtonen), en twee gitaarloopjes hadden een G# tegen een A-mineurakkoord.
- **Mix:** tweede stem heeft geen gaten meer (22 noten vielen weg; nu 0 in alle partijen, `strict`), bas en hoge quena in het slotdeel iets zachter, instrumenten iets verder uit elkaar in stereo. Melodie, tempo en akkoorden zijn gelijk. Piek 92/127, niets overlopen.
- Previews: `fu_altiplano_v2.mp3` en `fu_altiplano_oude_mix.mp3`. Wacht op Jordi.

### [v.0.0.1729] - Battle! Trainer, ronde 9: alleen het stukje op 6-7 seconden
- Jordi: "Laten we puur even dat doen en alles erna nog laten", "Want het nummer wordt te euforisch". De euforische blazers en hoofdmelodie van ronde 8 zijn er weer uit.
- "een typisch pokemon battle ding, dat er 2 lijnen zijn en dan die tweede net wat hoger afsluit": de herhaling is gelijk aan de eerste lijn, alleen het slot van de blazers is hoger. A (624) D D D, B (625) D E F. 0 weggevallen noten.

### [v.0.0.1730] - Altiplano: A/B-test met intro (22 dec)
- Jordi over v2: "V2 is zeker goed. Hij begint alleen wat te abrupt. Vind je hem perfect of zou je nog iets willen toevoegen? Zo ja. A b test".
- **A:** intro van 4 maten (8,6 s): nylongitaar alleen, dan bas, charango en bombo erbij, opmaat van de zampoña. Hij speelt één keer; de loop slaat hem over.
- **B:** dezelfde intro, plus strijkers en een antwoordende nylongitaar in het middendeel. In beide 0 weggevallen noten.
- Alleen previews (`fu_altiplano_v3_a.mp3`, `fu_altiplano_v3_b.mp3`); in de ROM zit nog v2. Wacht op Jordi.

### [v.0.0.1731] - Battle! Trainer, ronde 10: verder op intro 9a
- Jordi: "9a is perfect!", "echt een reguliere trainer battle in gedachten houden, het is dus geen boss fight".
- Song 624: intro 9a + loop van 46 s (A, B, A', C, groove). Elk deel is twee lijnen, de tweede sluit net wat hoger af. 0 weggevallen noten.

### [v.0.0.1732] - Pokémon Centers ronde 2: volume en Emerald-kijkhoek
- Jordi over ronde 1: "Enige kritiek punt is dat ze tov de originele tiles net iets te plat zijn, verder wel mooi", "En soms net wat te smal/puntig", "Plus hoeken vaak onafgemaakt", "Die jij maakt zijn echt volledig front aanzicht en normaal ietsje meer van bovenaf".
- Alle negen opnieuw: dak van boven (achtervlak, nok, voorvlak), lagere muren met schuine zijvlakken, uitstekende ingang, bredere vormen, gesloten randen en een schaduw in de vorm van het gebouw (`docs/concept/kaarten/proto2/pokemon_centers_r2.png`, `tools/concept/kaarten/centers2.py`). Alleen beelden.

### [v.0.0.1733] - Storm Front: nieuwe animatie (r2)
- Jordi over r1: "Ik vind dit een beetje lelijk. Zo'n grote wolk is clumsy. Ik heb liever een paar kleine wolkjes boven de tegenstander die dan samen komen".
- r2: vijf kleine wolkjes ontstaan boven het doelwit, komen samen en worden donker; weerlicht, valwind en regen; daarna lossen ze op. GIF's in `docs/concept/moves/storm_front/r2/`.

### [v.0.0.1734] - Team in de nieuwe stijl: lijst links, de gekozen Pokémon groot rechts
- Jordi: "Oja verkeerd, alle 3 2" (Team 2).
- **Links** zes schuine balken met icoon, naam, HP-balk, status en helditem-teken; **rechts** de gekozen Pokémon groot, met level, HP, types en helditem. Flauwgevallen = rode balk, de Pokémon die je verplaatst krijgt een oranje rand, die van een partner zijn blauw.
- **Bediening:** omhoog/omlaag loopt rond door de lijst, B sluit (geen Cancel-knop meer). Wisselen: de iconen glijden langs elkaar in plaats van dat de vakken het beeld uit schuiven.
- Vragen staan rechts in de kop; alleen meldingen krijgen nog een vak onderin. Bij TM's en stenen staat Able!/Not able/Learned onder de naam.
- Geldt overal: veld, gevecht (enkel en dubbel), items, TM's, een half team kiezen, en het voorstellen van een partner.
- Teksten van het teamscherm en de statnamen (Max HP, Attack, Sp. Atk, ...) in gewone letters.
- Opgelost: Select (hele team genezen) liep in de code door naar het wisselen van partnerteam; er ontbrak een `break`.
- Code: `src/fu_party.c`, haakjes in `src/party_menu.c`. Beeld: `docs/concept/interface/menus_r1/team_in_de_game.png`.

### [v.0.0.1735] - Statusscherm in de nieuwe stijl: alles op één beeld
- Laatste van de menu's uit ronde 1 (na startmenu, Pokédex, tas en team), volgens de schets `stat.png`.
- **Altijd in beeld:** de Pokémon, level met EXP-balk, status, types, ability, helditem en de vier moves in hun typekleur met PP.
- **Vier tabbladen** met links/rechts of L/R: Stats (balken op basis van het level: vol = base stat 180), IVs (S t/m F), EVs, Info (nummer, nature met wat hij doet, waar gevangen, OT, EXP tot het volgende level, wat de ability doet). Stats die door de nature stijgen zijn rood, die dalen blauw.
- **A** = moves bekijken (power, accuracy, categorie, uitleg) en verplaatsen; **Start** = move opnieuw leren; **Select** op het Info-tabblad = hernoemen; omhoog/omlaag = volgende Pokémon.
- Een nieuwe move leren: de nieuwe move staat boven de vier oude, in hetzelfde scherm.
- Weg: de contestpagina en het aantal ribbons. Markeringen (pc) staan er alleen als er een gezet is.
- Geldt overal: veld, gevecht, wilde Pokémon (L), pc, move relearner.
- Code: `src/pokemon_summary_screen.c` opnieuw opgebouwd (4887 → ±2050 regels), `FuTypeButton` in `src/fu_ui.c`. Beeld: `docs/concept/interface/menus_r1/status_in_de_game.png`.

### [v.0.0.1736] - Proef: eigen trainers en overworld Huacasa
- Twee proeftrainers met front (64×64) en overworld (9 frames): Gids en Marktvrouw (`docs/concept/sprites/trainers_proef/`). Voorbeelden, geen vaste klassen.
- Overworld Huacasa r1, 147×141 px, slapend en wakker, verkleind uit het goedgekeurde model (`docs/concept/sprites/tempel/overworld/r1/`).
- Oordeel van Jordi over de Pokémon Centers r2 vastgelegd. Alleen beelden, niets in de ROM.

### [v.0.0.1737] - Huacasa overworld frontaal, oordeel over de trainers
- Overworld Huacasa r2 recht van voren, 148×145 px, uit de muurvlakken van het goedgekeurde model (`docs/concept/sprites/tempel/overworld/r2/`).
- Zelfgetekende proeftrainers: "niet goed" (Jordi). Gemini-prompts voor front en overworld klaargezet (`docs/concept/sprites/trainers_proef/PROMPTS.md`). Alleen beelden, niets in de ROM.

### [v.0.0.1738] - Storm Front: keuzevel voor de wolkjes
- Jordi over r2: "Nee vind de wolken niet mooi". Vier bestaande wolken, omgekleurd, in een gevechtsbeeld: `docs/concept/moves/storm_front/wolkkeuze/wolkkeuze.png`. Nog niets gewijzigd in de ROM.

### [v.0.0.1739] - Huacasa overworld r3: helemaal van voren
- Deur, latei, ogen, puntgevels, bovenste laag en bergwand zonder schuine diepte (`docs/concept/sprites/tempel/overworld/r3/`). Alleen beelden, niets in de ROM.

### [v.0.0.1740] - Storm Front: animatie r3 met de wolk van Sauna Session
- Jordi: "Sauna Session, maar ik wil dat de wolken niet eerst buitenkant ontstaan, gewoon erboven". Drie wolkjes ontstaan boven het doelwit, schuiven samen en worden donker; weerlicht, valwind, regen; daarna vallen ze uiteen in pluisjes. GIF's in `docs/concept/moves/storm_front/r3/`.

### [v.0.0.1741] - Huacasa overworld r5 en Paalwoning r3
- Huacasa op pixelmaat gebouwd, steen voor steen, van voren en van bovenaf gezien (`docs/concept/sprites/tempel/overworld/r5/`); r4 is de tussenversie.
- Paalwoning r3 van bovenaf gezien (`docs/concept/kaarten/proto2/paalwoning_r3.png`). Alleen beelden, niets in de ROM.

### [v.0.0.1742] - Battle! Trainer, ronde 11: hoofdmelodie niet meer vals
- Jordi: "Hoofdmelodie is dissonant en klinkt daardoor vals", "de start vanaf 8 sec is echt vals". Beide melodielijnen herschreven met alleen akkoordtonen; de rest is gelijk gebleven.
- Nieuwe tool `tools/grounded/dissonantie.py`: noemt per maat elke botsende samenklank over alle sporen. Hoofdmelodie van 8% naar 0%.

### [v.0.0.1743] - Pc-scherm in de eigen stijl
- **Pc (boxen) in de donkere stijl** (Jordi: "Pc prima"), kleur teal. Links de sprite, naam, level, geslacht, typesymbolen, ability, nature en item; markeringen alleen als er een gezet is. Beeld: `docs/concept/interface/menus_r1/pc_in_de_game.png`.
- **Keuzemenu in het veld** is een balk met knoppen: Move Pokémon, Store, Withdraw, Move items, See ya!.
- **Box-achtergronden** zijn nu zestien kleuren van dezelfde box in plaats van plaatjes ("Color" in het boxmenu; de namen Forest, City enz. zijn gebleven). Een nieuwe save begint met veertien verschillende kleuren.
- **Sneller:** L/R wisselt altijd van box (niet bij knoppeninstelling L=A); sluiten met B of Close zonder "weet je het zeker".
- **Bugfix:** "Item" in het menu van een Pokémon met een item sloot de hele pc (een ontbrekende `break`); het item komt nu gewoon in je hand.
- Teksten in gewone letters en korter; markeringsvenster ook donker (geldt ook in de PokéNav, daar niet getest).
- Getest in de emulator: alle vijf de keuzes, boxen bladeren, teamlade, verplaatsen, meerdere tegelijk, items geven/pakken/uitleg, kleur, naam, markeren, loslaten, heen en terug naar statusscherm en tas. Niet getest: mail, de "kies een Pokémon"-stand.
- Code: `src/pokemon_storage_system.c`, graphics uit `tools/grounded/pc_scherm.py`.

### [v.0.0.1744] - Huacasa overworld r6 (A/B), Paalwoning goedgekeurd
- Ronde bergwand achter Huacasa weg: A met hoekige rotswand, B zonder rots (`docs/concept/sprites/tempel/overworld/r6/`).
- Paalwoning r3 goedgekeurd. Alleen beelden, niets in de ROM.

### [v.0.0.1745] - Storm Front: animatie r4 zonder regen
- Jordi: "De regen is alleen niet logisch, lijkt een water aanval daardoor". Regen uit de animatie gehaald en de lichtblauwe windstrepen paars gemaakt. Het effect van de move is gelijk gebleven (na de schade begint het te regenen). GIF's in `docs/concept/moves/storm_front/r4/`.

### [v.0.0.1746] - Realm Trio-thema: versie I, logische akkoorden (22 dec)
- Jordi over H: "Nee ik vind het gek klinken. 1e lijn is telkens goed en dan gaat het een onlogische kant op. Instrumentatie is wel prima, dus het is nu de akkoorden. Het is te willekeurig".
- Song 639 `MUS_FU_VS_TRIO_I` (`trio_theme.py i`): lijn 1 en instrumentatie gelijk; lijn 2-4 Am D, G C, Am Bm-D, alles in E-mineur. 0 overlopen, piek 115/127; nog 18 slagwerk-/begeleidingsnoten die wegvallen. Preview `fu_vs_trio_nieuw_i.mp3`. Wacht op Jordi.

### [v.0.0.1747] - Huacasa overworld r7: naar Jordi's foto
- Grasterrassen in een bocht, ruw stapelwerk en dakloze huisjes, recht van voren en van bovenaf gezien (`docs/concept/sprites/tempel/overworld/r7/`). Alleen beelden, niets in de ROM.

### [v.0.0.1748] - Altiplano v4: B met intro, zonder hapering en ruis (22 dec)
- Jordi over de A/B-test: "Hij hapert op 7 seconden, verder B goed. Beide wel veel ruis op de achtergrond".
- **Hapering:** in de intro werden de noten vlak vóór elke tel afgekapt, waardoor het 14 keer bijna stilviel (het sterkst rond 7 s). De gitaar en bas klinken nu door: 0 keer.
- **Ruis:** vooral een ruiswaas in de staart van de bombo (nu 8,5 dB lager), daarnaast compressie op nylongitaar, charango en hoge fluit en ademruis op lange fluittonen. Elf schone samples in de gedeelde set (22, 23, 27, 74, 76, drum 65/66); de oude blijven, dus Mamallpa en de rest zijn ongewijzigd. Shaker zachter, geheel iets harder (piek 110/127).
- Versie B zit nu in de ROM: intro van 8,6 s die één keer speelt, strijkers en antwoordende nylongitaar in het middendeel. 0 weggevallen noten. Preview `fu_altiplano_v4.mp3`. Wacht op Jordi.

### [v.0.0.1749] - Battle! Trainer, ronde 12: 0:08 en 0:38 lager
- Jordi: "Vanaf 8 sec klinkt het gewoon irritant hoog, 28 sec en ertussen veel beter, maar 38 sec komt die hoge irritante toon weer terug."
- De hoge trompet in die twee delen ligt een octaaf lager; de rest is gelijk gebleven. Nieuwe meettool `tools/grounded/schel.py`.

### [v.0.0.1750] - Pc-wallpapers terug, herontworpen
- Jordi: "De pc wallpapers in de box hoeven niet weg, die waren leuk, kunnen we wel herontwerpen". De effen kleuren uit v0.0.1743 zijn weer weg.
- **Zestien nieuwe wallpapers** op de oude thema's: Forest, City, Desert, Savanna, Crag, Volcano, Snow, Cave, Beach, Seafloor, River, Sky, Polka-Dot, Pokécenter, Machine en Simple. De hele box is nu één scène; de vakjes zijn een iets donkerder versie ervan. Boxen 1 t/m 14 beginnen elk met een andere.
- Het boxmenu zegt weer "Wallpaper".
- Beeld: `docs/concept/interface/menus_r1/pc_wallpapers_r1.png` (in de game). Getest: bladeren, kiezen, terug uit het statusscherm.
- Code: scènes in `tools/grounded/pc_wallpapers.py`, omgezet door `pc_scherm.py` (max 256 tegels per stuk; nu hoogstens 229).

### [v.0.0.1751] - Realm Trio-thema: versie J, thema 2x, andere fase, terug (22 dec)
- Jordi over I: "Betere melodie maar is nu weer gek dat het continu van instrumenten switcht maar niet van melodie, dat moet misschien wat minder. Dus twee keer dat doen en naar de andere fase van het nummer en terugkeren oid, wat doen andwre nummers?".
- Vorm van de Gen 3-gevechtsnummers nagemeten (`tools/grounded/vorm_studie.py`, uitkomst in `LAGEN_STUDIE.md`).
- Song 640 `MUS_FU_VS_TRIO_J` (`trio_theme.py j`): thema altijd op gitaar, 2x, dan hoorn en zampoña's met eigen melodieën, dan 2x een octaaf hoger; lus naar het hoorndeel. 0 overlopen, piek 115/127; nog 13 slagwerk-/begeleidingsnoten die wegvallen. Preview `fu_vs_trio_nieuw_j.mp3`. Wacht op Jordi.

### [v.0.0.1752] - Huacasa overworld r8: mos zoals op de gevechtssprite
- Terrassen weer van steen; A met evenveel mos als de sprite, B iets meer (`docs/concept/sprites/tempel/overworld/r8/`). Alleen beelden, niets in de ROM.

### [v.0.0.1753] - Huacasa overworld r9: voorste rij rechter
- Alleen de voorste terrasrij heeft minder bocht (`docs/concept/sprites/tempel/overworld/r9/`). Alleen beelden, niets in de ROM.

### [v.0.0.1754] - Storm Front: animatie r5, de wolk zelf raakt
- Jordi over r4: "En nu lijkt het niet op water? Wat is eigenlijk hetgeen dat de schade veroorzaakt in deze aanval?" en daarna "De wolk zelf klinkt het meest logisch toch".
- De windstrepen zijn weg. De wolkjes komen samen boven het doelwit, de wolk weerlicht, komt iets omhoog, stort op het doelwit en spat uiteen in kleine wolkjes. GIF's in `docs/concept/moves/storm_front/r5/`.

### [v.0.0.1755] - Altiplano v4 goedgekeurd (22 dec)
- Jordi: "Ik vind deze goed". Alleen documentatie; v4 zat al in de ROM.

### [v.0.0.1756] - Battle! Trainer, ronde 13: elk deel een nieuwe melodie
- Jordi: "dezelfde melodie de hele tijd door andere instrumenten. Vergelijk dat met de hoenn en frlg trainer battles hoe zij een nummer opbouwen".
- Vergeleken met `tools/grounded/opbouw.py` (nieuw): Hoenn en FRLG brengen steeds nieuwe melodieën met een andere begeleiding. Vanaf 0:28 vier nieuwe delen (strijkers, basriff, orgel, hoorn), daarna keert de intro terug. Lus van 46 naar 69 s, 0 weggevallen noten.

### [v.0.0.1757] - Overworld Huacasa af
- Jordi koos r9 A (mos zoals op de gevechtssprite): `docs/concept/sprites/tempel/overworld/af/`, slapend en wakker. Nog niet in de ROM.

### [v.0.0.1758] - Storm Front goedgekeurd
- Jordi: "Ja, Storm Front is goed zo" (animatie r5). De Swablu-lijn (regional) is daarmee helemaal af.

### [v.0.0.1759] - Realm Trio-thema: versie K, heldhaftiger en lager (22 dec)
- Jordi over J: "Let op hoge tonen later in het nummer, daarnaast vind ik de akkoordprogressie nog net wat te melancholisch voor zon episch cool uitziend goden trio denk ik. Kijk daar eens naar".
- Song 641 `MUS_FU_VS_TRIO_K` (`trio_theme.py k`): vorm van J; Em is het enige mineurakkoord (thema Em C, G D, C D, G C-D), na de intro niets boven B5. 0 wegvallende noten, 0 overlopen, piek 116/127. Preview `fu_vs_trio_nieuw_k.mp3`. Wacht op Jordi.

### [v.0.0.1760] - Pc-wallpapers ronde 2: lichter en ronder
- Jordi over ronde 1: "Vind ze toch minder mooi, beetje te hoekig, te duister".
- Alle zestien opnieuw getekend: overdag, zachte lichte kleuren en ronde vormen (loofbomen, heuvels, wolken, ronde rotsen). De vakjes zijn nu een lichtere versie van de tekening, met rondere hoeken.
- Beeld in de game: `docs/concept/interface/menus_r1/pc_wallpapers_r2.png`; ronde 1 blijft bewaard (`pc_wallpapers_r1.png` en `.py`).

### [v.0.0.1761] - Battle! Trainer, ronde 14: vaste koperstoten, intro uit de lus
- Jordi over ronde 13: hoofdmelodie en 0:18–0:28 "uitstekend", basriff "tof", maar trombone "op random momenten geplaatst", 0:48 "out of place" en "de intro hoeft niet opnieuw bij een loop".
- Koper in de basriff speelt nu elke tweede maat dezelfde stoot (uit de intro); het orgeldeel op 0:48 is geschrapt; de lus (51 s) begint bij de hoofdmelodie. De goedgekeurde delen zijn noot voor noot gelijk; 0 weggevallen noten.

### [v.0.0.1762] - Battle sim afgerond: 29 showcase-teams en een flinke bugronde
- Jordi: "Alles is klaar om de battle simulator af te gaan ronden. Check of alles klopt, of er niks mist, geen obvious bugs zijn. Maak daarna een rijtje test teams voor jezelf en tegenstanders".
- **29 showcase-teams** (17 singles, 12 doubles; lijst in `docs/battle_sim/SHOWCASE_TEAMS.md`): kiezen als eigen team én als tegenstander ("Random showcase" of op naam), of in de Team Builder laden en aanpassen. Bron `src/data/battle_sim/showcase.party`; `tools/grounded/battle_sim_check.py` controleert soort, ability, moves, EV's en items van alle 174 sets.
- **Bugs die ook in de game zelf zaten:**
  - Twee animaties tegelijk op dezelfde Pokémon (bijv. twee K.O.'s in één beurt, of uitgeschakeld worden tijdens een animatie) gaf een blauw crashscherm ("disabled species: 1") of een gevecht dat eeuwig bleef hangen. Een lopende animatie wordt nu eerst afgerond (`EndMonAnimation`).
  - Time Stop liet de game in doubles vastlopen ("Out of sprite slots"). Alle eigen animaties laten nu een deeltje weg als alle 64 sprites op zijn.
- **Bugs in de sim:** de AI speelde doubles zonder doubles-logica en Smart+Predict voorspelde niets; DJ Rotom, de Oricorio-dansen en andere blijvende vormen ontbraken in de bouwer; moves van voorevoluties waren niet te kiezen; random teams konden Purrpillar, Gnomad of een onpassend Choice-item krijgen; "Saved." stond er ook als het opslaan mislukte; afgekapte teksten in het infovak.
- **Nieuw in de sim:** opgeven met Run ("Give up this battle?"), en team- en tegenstanderlijsten bladeren per pagina met L/R.
- **Testscripts:** `battle_sim_autotest.py` (de AI vecht tegen zichzelf en meldt vastlopers) en `battle_sim_animtest.py` (alle move-animaties in doubles, met het aantal sprites). Alle 29 showcase-teams, alle 113 Ungrounded-teams en alle 990 moves gedraaid; geen vastlopers meer. 93 moves mislukten in de testsituatie en hun animatie is dus niet gezien.

### [v.0.0.1763] - Drie nieuwe nummers: bossa nova-dorp, dembow-gevecht en regenachtig oerwoud
- Jordi: "Bouw een bossa nova village theme, een dembow evil team trainer battle en een heel relaxed theme voor een regenachtig oerwoud".
- Songs 613 `MUS_FU_BOSSA_VILLAGE`, 614 `MUS_FU_VS_GANG`, 615 `MUS_FU_RAINFOREST` (`tools/grounded/fu_sfeer.py`), alle drie in de jukebox; nog niet aan kaarten of trainers gekoppeld. Indeling per nummer in `docs/concept/MUZIEK.md`, previews in `docs/concept/muziek/previews/`.
- Zeven nieuwe klanken in de gedeelde set: rhodes, vibrafoon, marimba, kalimba, sologitaar, synthbas en synthpluck.
- Nieuwe meettool `tools/grounded/balans_per_deel.py` (balans per partij zonder test-ROM). 0 wegvallende noten, 0 overlopen. Eerste versies, wachten op Jordi.

### [v.0.0.1764] - Bossa nova-dorp v2 en het kale dembow-ritme
- Bossa nova-dorp herschreven na Jordi's feedback en een vergelijking met de dorpen van Hoenn (`docs/concept/muziek/DORPEN_STUDIE.md`): één motief, dalende bas, stil middendeel. Zelfde instrumenten.
- Nieuw: `MUS_FU_DEMBOW` (616), alleen het dembow-ritme, met drie nieuwe drumklanken die op een kleine speaker hoorbaar zijn (drumkit 67-69).
- Het regenwoudnummer blijft, als thema voor een dorp of stadje in de nacht (jukebox: "Town at Night").
- Nieuwe tool: `tools/grounded/dorp_studie.py`.

### [v.0.0.1765] - Battle! Trainer, ronde 15: hoorn, volle basriff en een climax
- Jordi over ronde 14: "we komen steeds dichterbij"; de lage toon op 0:08 "speelt niet lekker samen met de ander", op 0:38 leken dingen weggevallen, en het slot mag "naar een climax toewerken net voor de restet".
- Lage lijn op 0:08 van trompet naar hoorn; trombone, pauken, toms en bombo terug in de basriff, op vaste plekken; vier nieuwe maten climax op 0:59. Lus 56 s, 0 weggevallen noten.

### [v.0.0.1766] - Realm Trio-thema: versie L, nieuw arrangement (22 dec)
- Jordi over K: "nu wil de elektrische gitaar weer veel te veel doen en dat klinkt onnatuurlijk, omdat het een gitaar sound is die als een soort keyboard/blazer gebruikt wordt en dus niet echt gitaarachtig klinkt, en wederom is het samenspel met de blazers niet zo mooi, het is nog steeds niet echt een legendary theme". Daarna: "nee bedoel meer geen instrument dat heel het nummer wil dragen", "want daar loop ik telkens tegenaan" "als ik iets afkeur", "in ungrounded is dat wel anders", "maar een fluit is mogelijk een beter dragend nummer dan een wiebelende gitaar die geen gitaar is".
- Song 642 `MUS_FU_VS_TRIO_L` (`trio_theme.py l`): per deel andere dragers, geen koper, gitaar alleen riffs. Nieuwe gitaarklanken 32/34/35/36 in voicegroup `fu`. 0 wegvallende noten, 0 overlopen, piek 111/127.
- `tools/grounded/drager_studie.py`: gemeten wie het nummer draagt in goede en afgekeurde nummers (`LAGEN_STUDIE.md`). Preview `fu_vs_trio_nieuw_l.mp3`. Wacht op Jordi.

### [v.0.0.1767] - De winkel in de eigen stijl
- Pc-wallpapers ronde 2 goedgekeurd (Jordi: "veel beter, volgende").
- **Kopen:** raster van twaalf items met de prijs onder elk icoon. Te duur = rode prijs, al in bezit = "Owned". Onderin de uitleg, het aantal in de tas en bij TM's type, Pow, Acc en PP. L/R bladert per scherm.
- **Buy / Sell / See ya!** zijn knoppen in een balk onderin, zoals bij de pc.
- **Minder herhaling:** bij het aantal staan het totaal en je nieuwe saldo; A koopt of verkoopt meteen. De ja/nee-vraag en de wachtteksten zijn weg.
- Je kunt niet meer items kiezen dan er in de tas passen. Premier Balls krijg je nog steeds.
- Geldt ook voor de BP-winkel en de decoratiewinkel. Verkopen gaat via de tas, met dezelfde aantalstrook.
- Code: `src/shop.c`, gedeeld met de tas in `src/fu_item_screen.c`. Beeld: `docs/concept/interface/menus_r1/winkel_in_de_game.png`.

### [v.0.0.1768] - Bossa nova-dorp goedgekeurd, dembow-ritme v2
- Bossa nova-dorp v2 goedgekeurd door Jordi.
- Dembow-ritme (616) opnieuw geproduceerd: heldere, gelaagde drums (acht samples op 21 kHz, drumkit 67-74), galm, wisselende klappen, conga's, roffels, bas en akkoordstoten.

### [v.0.0.1769] - Nieuwe TM-iconen en een assortiment dat leegloopt
- Jordi: de TM's zien er "een beetje lofi" uit. Elk type heeft nu een eigen schijf in de typekleur met het typesymbool in het midden; HM's hebben een gouden ring. Te zien in de winkel, de tas en overal waar een TM-icoon staat. Script `tools/grounded/tm_iconen.py`, drie versies in `docs/concept/interface/menus_r1/tm_iconen_r1.png` (rij 3 en 4 zitten in de ROM).
- Jordi: "zodra die gekocht is verdwijnt die uit het assortiment, zelfde met TMs". Een gekochte TM of key item (zoals de Escape Rope) staat niet meer in de winkel; de Escape Rope is gratis en toont "Free".
- **Bouw:** game en battle sim tegelijk bouwen kon stil halve muziekbestanden opleveren als er nummers gewijzigd waren (gedeelde `.s`). `audio_rules.mk` schrijft nu eerst in de eigen buildmap.

### [v.0.0.1770] - Instrumentenset zonder compressie (22 dec)
- Jordi, na Battle! Mamallpa met en zonder compressie: "ik hoor het vooral goed op 6 sec, dus dan is zonder compressie beter".
- Alle 15 gecomprimeerde samples van de gedeelde set (accordeon, charango, cuica, nylongitaar, quena, supersaw, trombone, zampoña) staan nu ongecomprimeerd in de ROM (+71 KB). Geldt voor alle nummers die ze gebruiken. De vijf dubbele "schone" gitaar- en charangosamples van Altiplano zijn weg (-55 KB); Altiplano klinkt hetzelfde. Keccles heeft een eigen set en is niet veranderd.

### [v.0.0.1771] - Battle! Trainer goedgekeurd (ronde 15)
- Jordi: "ik vind hem voor nu uitstekend". In de jukebox staat nu alleen deze versie, als "Battle! Trainer"; de afgevallen versie B is uit de lijst.
- Of het de trainer- of de gym leader-battle wordt, is nog open. Jordi: "of het echt een trainer battle is of misschien gym leader, moet blijken nadat ik die meermaals gehoord heb, maar het is iig een geslaagde battle theme".

### [v.0.0.1772] - Controle: werken alle moves, Pokémon en abilities?
- Jordi: "werken alle moves, pokemon en abilities?"
- Volledige testset gedraaid (6349 tests: 5494 geslaagd, 219 gefaald). De falers buiten de AI-groep nagelopen: vrijwel allemaal door onze eigen wijzigingen (types, power, uitgezette soorten; Wobbuffet is hier Psychic/Normal en dus immuun voor Ghost). De AI-groep is alleen vergeleken met `main` van vóór de sim-ronde (gelijk).
- **Drie echte bugs, alle drie ook in de game, gerepareerd:**
  - **Move relearner:** de lijst had 60 plekken zonder controle, maar Sunperor heeft 70 level-up moves en Mew/Arceus leren meer dan 60 TM's; dan werd er ander geheugen overschreven. Nu 130 plekken.
  - **Rolling Thunder** raakte een doelwit achter Protect niet meer altijd (de code ontbrak) en kreeg schade van Spiky Shield. Dat bleef onopgemerkt omdat de tests Hitmonlee gebruikten, die uit de ROM is; ze gebruiken nu Hitmontop.
  - **Totality** kon in doubles niet al zijn beelden laden; de eclips wordt nu opgeruimd vóór het schild verschijnt.
- **Nieuwe tests:** elke soort in de ROM met elk van zijn abilities in gevecht (`fu_all_species.c`), en Derail, Full Steam en Petrify, die nog geen test hadden. De animaties van alle moves laden nu volledig in doubles. Acid Rain, Combination en Spinning Backfist worden weer echt getest.

### [v.0.0.1773] - Dembow v3: old-school reggaetonklank
- `MUS_FU_DEMBOW` (616): drogere drums met om de vier maten een andere snare, timbalelijn, bas op het ritme van de klap, eigen riff in D-mineur. Preview `fu_dembow_ritme_v3.mp3`.

### [v.0.0.1774] - TM-iconen: de originele schijf terug, met een schone rand
- Jordi over de schijven met typesymbool: "dit is niet netter, omdat een tm toch een iconisch icoon is". Die zijn uit de ROM.
- Het originele TM- en HM-icoon staat terug. Alleen de rand is opgeruimd: daar zaten lichtgrijze pixels in die op een donkere achtergrond als losse stipjes zichtbaar waren. De schijf en de kleuren per type zijn ongewijzigd.
- Vergelijking: `docs/concept/interface/menus_r1/tm_iconen_r2.png` (origineel, schone rand = in de ROM, schone rand met onze typekleuren).

### [v.0.0.1775] - Testkaarten in de eigen stijl die echt in de game passen
- Vier testkaarten in de eigen stijl van Sielo (`docs/concept/kaarten/proto3/`): spoordorp op een zoutvlakte, paaldorp in de jungle, Inca-terrassenstad en verlaten ruïnes met de slapende Huacasa.
- Nieuwe omzetter (`tools/concept/kaarten/gba.py`): elke kaart blijft binnen 1024 tegels, 13 paletten en 1024 metatiles, en het beeld wordt uit die GBA-bestanden teruggelezen. De watervalstad van ronde 2 gebruikte nog 1478 tegels en 29 paletten.
- Alle vier tijdelijk in de ROM gezet en in de emulator belopen (`emulator.png`); daarbij gevonden en opgelost: speler verdween achter daken, en een dichte zwarte poort. De kaarten staan niet in de ROM.
- Huacasa hoort tussen natuur en andere ruïnes, nooit in een bewoonde stad (Jordi).

### [v.0.0.1776] - Dembow v4: de beat voorop
- `MUS_FU_DEMBOW` (616): riff, strijkers en percussie eruit; alleen de beat en een bas die op de klap zwijgt. Hardere tum, dubbele klap. Preview `fu_dembow_ritme_v4.mp3`.
- Nieuwe tool `tools/grounded/ritme_profiel.py`: meet in een opname of het ritme boven de rest uitsteekt.

### [v.0.0.1777] - TM-icoon van Cosmic netter
- Jordi over de TM-iconen: "3e van boven is het netst, maar cosmic is wat slordiger dan de rest". De derde rij (originele schijf, schone rand) zat al in de ROM.
- Het kleurverloop van Cosmic liep van wit naar bijna zwart; het is nu even zacht als bij de andere types, in donkerblauw. Alleen de TM/HM-kleuren, de typekleur zelf is gelijk. Varianten: `docs/concept/interface/menus_r1/tm_cosmic.png` (vierde = oud, zesde = nu in de ROM).

### [v.0.0.1778] - Realm Trio-thema: versie M, een doorlopend ritme (22 dec)
- Jordi over L: "Ik ben bang dat ik je met heroisch telkens de verkeerde richting op heb gestuurd, want de koren vallen nu ook niet lekker erin, tot aan 24 sec, waar het juist wel weer werkt, maar rond 29 sec wil de fluit denk ik weer iets teveel de melodie dragen, vanaf 34 sec komt een stuk waar ik niet zo fan van ben, de koren die teveel willen doen, daarna komt er een soort banjo ritme in, wat lekker klinkt maar niet past, daarna een soort distorted gitaar die echt als een scheet klinkt, en op 1 onderliggend ritme na is het echt een troep".
- Song 643 `MUS_FU_VS_TRIO_M` (`trio_theme.py m`): opzet zoals Groudon/Kyogre (ontleed in `LAGEN_STUDIE.md`). Voicegroup `fu`: droge pauk op 46. Wat niet paste is geschrapt: 0 wegvallende noten, 0 overlopen, piek 107/127. Preview `fu_vs_trio_nieuw_m.mp3`. Wacht op Jordi.

### [v.0.0.1779] - Realm Trio-thema: versie M ronde 2 (22 dec)
- Jordi: "wat begint op 23 sec mag meteen na de intro komen". Riffdeel 0:12-0:23 eruit, overige noten gelijk (song 643, `fu_vs_trio_nieuw_m2.mp3`). 0 overlopen, piek 115/127. Wacht op Jordi.

### [v.0.0.1780] - Battle! Keccles zonder compressie (22 dec)
- Jordi, na de vergelijking: "ja, zet versie 2 maar op main". De 12 samples van Keccles staan ongecomprimeerd in de ROM (+43 KB); al onze eigen muziek is nu ongecomprimeerd. Gemeten verschil bij Keccles is klein.
- Bouw: een wijziging in `sound/compressed_samples.mk` bouwt het geluid nu altijd opnieuw.

### [v.0.0.1781] - Dembow v5: drums met lijf en breedte
- `MUS_FU_DEMBOW` (616): zelfde ritme, nieuwe drumklank (hardere en langere tum, klap met een lijf, minder schel hoog, brede klaplaag links en rechts). Previews `fu_dembow_ritme_v5_stereo.mp3` en `_mono.mp3`.
- `recaudio.py`/`batchrec.py`: `STEREO=1` neemt op zoals met Sound = Stereo; tot nu toe waren alle previews mono.

### [v.0.0.1782] - Optiescherm in de eigen stijl
- Het optiescherm (`src/option_menu.c`) is helemaal nieuw en donker, zoals de andere menu's. Alle keuzes staan naast elkaar; onderaan staat wat de gekozen stand doet.
- Kader: onderaan staat meteen een voorbeeld. Gevechtsmuziek: met A luister je naar het gekozen nummer; bij het sluiten komt de gewone muziek terug.
- Nieuw bij Text speed: Instant (alle tekst in één keer). Fast blijft de standaard.
- Namen korter en in gewone letters: "Battle scene" heet nu "Animations", "Button mode" heet "Buttons".
- Beeld: `docs/concept/interface/menus_r1/opties_in_de_game.png`.

### [v.0.0.1783] - Realm Trio-thema: versie N, een boog met climax (22 dec)
- Jordi over M ronde 2: "tot 20 sec is het goed en daarna wordt het onsamenhangend, telkens een paar deuntjes gespeeld door andere instrumenten, het is geen samenhangend nummer, het bouwt nergens naar op, voelt niet als een legendary theme". Daarna: "de meeste legendary themes bouwen op naar iets rond de minuut waar er een flinke climax in komt"; "kijk vooral naar deoxys": "die heeft een hoofd melodie, deze ontwikkelt en rond de 50sec-1 minuut komt daar een climax, dan even tot rust, dan hoor je de melodie op een andere manier terugkomen en dan krijg je een soort reset"; "35 sec is idd nog de melodie 1 keer op de climax en dan rond 45 sec de ultieme climax"; "niet kopieren he, ons ritme aanhouden, we hebben al een basis, maar nu moet het een hele theme worden".
- Song 644 `MUS_FU_VS_TRIO_N` (`trio_theme.py n`): tot 0:20 gelijk, daarna loopje, thema dat ontwikkelt, climax 0:45, rust, terugkeer, reset. 0 wegvallende noten, 0 overlopen, piek 118/127. Nieuw: `tools/grounded/boog_studie.py`. Preview `fu_vs_trio_nieuw_n.mp3`. Wacht op Jordi.

### [v.0.0.1784] - Watervalstad in de eigen stijl, nu passend voor de GBA
- De watervalstad van ronde 2 opnieuw gebouwd (`docs/concept/kaarten/proto3/watervalstad.png`): zelfde plattegrond, gebouwen met volume (koloniale pannendaken, zonnegym, Center met klokgevel), 1008 tegels en 13 paletten (was 1478 en 29). In de emulator belopen, niet in de ROM.
- Oevers en eiland grillig in plaats van rechthoekig. Jordi: "dingen té geometrisch maken wordt sws een aandachtspunt" (in de kaartlessen).
- Jordi over de testkaarten: "met deze stijl kunnen we vooruit". Later netter: zoutvlakte ("gekke driehoeken", treinen) en de huisjes bij de ruïnes.

### [v.0.0.1785] - Stereo is de standaard
- Jordi: "ja, maak stereo maar de standaard". Een nieuw spel start met Sound op Stereo in plaats van Mono (`SetDefaultOptions` in `src/new_game.c`). Bestaande saves houden hun eigen instelling; in de opties blijft het te wisselen.

### [v.0.0.1786] - Battle! Gang op de dembow-beat, versie 1
- Jordi over dembow v5: "Ja, bouw het gevecht". Nieuw nummer 645 `MUS_FU_VS_GANG_DEMBOW` (`fu_sfeer.py gang2`): de goedgekeurde beat ongewijzigd, met één motief door alle delen, strijkers, koper, synth, koor, nylongitaar en trompet. Lus 82 s, 0 wegvallende noten, 0 overlopen. Preview `fu_vs_gang_dembow_v1.mp3`. Het oude Battle! Gang (614) blijft staan.

### [v.0.0.1787] - Trainerkaart in de eigen stijl
- De eigen trainerkaart is nieuw (`src/fu_trainer_card.c`): trainer, naam, geld, speeltijd, Pokédex (gevangen en gezien), acht badges (nog niet behaald = donker silhouet) en het team met bewegende iconen.
- A (of links/rechts) draait de kaart om naar de tellers: stappen, wilde en trainergevechten, gevangen, geëvolueerd, uitgebroede eieren, bezoeken aan het Pokémon Center, hoe vaak Splash gebruikt is en de Hall of Fame-tijd. B sluit altijd meteen.
- Sterren blijven, en de kaart verandert nog steeds van kleur per ster: blauw, brons, koper, zilver, goud.
- De kaart van andere spelers (link) gebruikt nog het oude scherm.
- Besluit Jordi: "de muziek keuzes gaan uiteindelijk weg en naar dj rotom, maar laat voor nu staan" (`docs/concept/PRESENTATIE.md`, `TODO.md`).
- Beeld: `docs/concept/interface/menus_r1/trainerkaart_in_de_game.png`.

### [v.0.0.1788] - Realm Trio-thema: versie O, afgemaakte zinnen en een eigen climax (22 dec)
- Jordi over N: "nee, hij is saai, nog steeds onsamenhangend, incompleet, vallen telkens noten weg en er ontstaan motieven die bijna meteen weer stoppen, aan de kale kant ook, vind hem echt nog lang niet goed"; "nja misschien dat ze niet wegvallen, maar ik heb het gevoel dat er ideeen worden gepitched en meteen abandoned"; "en de climax is geen echte climasx"; "het is gewoon dezelfde melodie, lijkt bijna langzamer in een iets andere toon"; "niet dat die nog 1 keer vol erin klapt en daarna overschakelt op een andere melodie die volledig als climax dient voor zo'n vette legendary fight met letterlijke goden".
- Song 646 `MUS_FU_VS_TRIO_O` (`trio_theme.py o`): doorgeschreven thema, tweede thema, hoofdthema nog een keer vol, dan een eigen climaxmelodie (0:57), rust, lus. 0 afgekapte noten in de emulator, piek 117/127. Nieuw: `tools/grounded/maptools/stemcheck.py`. Preview `fu_vs_trio_nieuw_o.mp3`. Wacht op Jordi.

### [v.0.0.1789] - Battle! Gang versie 2: sneller, met een clubriff
- Jordi over versie 1: "ik ben geen fan, het is een melancholisch traag nummer, niet zoals van die oudere reggaeton die je nog in de club zou draaien, voelt ook niet als een battle theme"; "en een fluit toon die weer teveel wil doen".
- Nieuw nummer 647 `MUS_FU_VS_GANG_CLUB` (`fu_sfeer.py gang3`, 104 bpm): dezelfde beat, verder helemaal nieuw: korte noten, synthriff, koper, stops en roffels; `fu_synthpluck` (de fluitachtige toon) eruit. Preview `fu_vs_gang_club_v2.mp3`.
- Nieuwe tool `tools/grounded/energie_studie.py`: tempo, inzetten per seconde en nootlengte vergelijken met Gen 3.

### [v.0.0.1790] - Moonkey is de vaste proefpop in de tests
- Jordi: "zorg dat wobbuffet meer geen vaste proefpop is, maar dat een bulky pokemon zonder immunities dat wordt".
- Alle gevechtstests (827 bestanden) gebruiken nu Moonkey: puur Psychic, geen immuniteiten. Alleen in de test-ROM heeft hij een vaste bulky statlijn en Shadow Tag/Telepathy; de echte Moonkey in de game en de battle sim is niet gewijzigd.
- Vergeleken: Blobble (146 tests nieuw kapot) en Moonkey met zijn echte stats (100 nieuw kapot) vielen af. Met de vaste statlijn slagen er 98 tests meer; falers van 219 naar 146.
- `tools/grounded/proefpop.py` zet na een upstream-merge nieuwe Wobbuffet-tests om.
