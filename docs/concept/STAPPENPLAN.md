# Stappenplan Pokémon Fully Ungrounded (voorstel Claude, 30 nov)

Regio: **Sielo**, geïnspireerd op Zuid-Amerika, geen nabouw (Jordi, 4 dec; zie `REGIO.md`).

Het hele traject van nu tot de beta (1.0), in fases. **Dit is een voorstel van Claude**, opgebouwd uit wat in de andere documenten besloten is; wat nog open is staat als open punt, niet als besluit. Details staan in de documenten waarnaar verwezen wordt; `TODO.md` blijft de werklijst van het moment.

**Volgorde:** fases 2–3 (Pokémon) en 5–6 (wereld) kunnen deels naast elkaar lopen; een fase hoeft niet helemaal af voordat de volgende begint. Wel vaste afhankelijkheden: Cosmic in de code (fase 4) vóór er Cosmic-soorten in de wereld staan; frontsprites (fase 2) vóór de overige graphics (fase 3, Jordi 5 nov); data per soort (fase 4) vóór die soort in wilde tabellen of teams komt (fase 5); muziek pas als de wereld staat (fase 7).

**Versies (CLAUDE.md):** 0.0.x tijdens het skelet; daarna 0.8.x tot de laatste fase vóór de beta; 0.9 = die laatste fase (hier fase 8); 1.0 = de beta.

---

## Fase 0 – Skelet (grotendeels af)
Af: fork opgeruimd, Spire/Stadium/Casino/Spacetime eruit, expansion 1.17.1, hele Hoenn-wereld eruit, nieuwe start in StartTown, dex teruggebracht (`DEX_IN_ROM.md`).

Nog te doen:
1. ~~**Stap 8: vanilla-systemen**~~ (1 dec: alles eruit, zie `PLAN_HOENN_ERUIT.md` stap 8a–8d).
2. ~~Overgangslaag laten krimpen~~ (1 dec: geen local ids/stubs meer; alleen een paar kaartnamen).
3. ~~Debugmenu "Battle test" en Hoenn-resten~~ (1 dec).
4. ~~Open beslissingen~~ (4 dec: volgersysteem, Forces, Enamorus, Burglar, Safari Zone, visserstoernooi, draaihekken en Keccles' partnerteam eruit). Rest: ingame-ruil 0, zie `TODO.md` → Fase 0.

## Fase 1 – Concept afronden
Alles wat vast moet liggen voordat we kaarten en verhaal bouwen.
1. ~~**Regionaam**~~: **Sielo** (Jordi, 4 dec). `REGIO.md`
2. **Cosmic-type uitwerken:** soorten (kandidaten definitief), Cosmic-moves, plek als gym of E4-lid (alle 8 gyms + 4 E4 zijn nu bezet), Minior-buff, Fairy-nerf. `CONCEPT.md`, `IDEEEN.md`
3. **Open vragen routeplan:** ijsgrotten/Perito Moreno/Mapinguari, Chavín (segment 4 of 7), Nazca, Galápagos vóór of na Colombia, metroidvania-plekken na gym 6 en 7, kampioen. `ROUTEPLAN.md`
4. **Obstakels in plaats van HM's:** welke obstakels, welk middel, na welke badge (Fly na gym 4 staat voorlopig vast). `REGIO.md`
5. **Verhaal uitwerken:** de gangs (welke, hoeveel), de overheid als systeem, de rol van de legendaries, kantelpunten van de protagonist, Keccles als compagnon, het "kleine" einde. Per segment de verhaalmomenten. `VERHAAL.md`
6. **Personages:** gymleiders, E4, kampioen, rivaal(en)?, terugkerende NPC's; trainerklassen per gebied.
7. **Dex definitief:** volgorde van de regionale dex, welke soort op welk segment (vroeg/midden/laat), evolutielevels afgestemd op de gymlevels (gym 1 ±18 … League 80–90). `DEX_IN_ROM.md`, `POKEMON.md`
8. **Speciale mechanieken vastleggen:** vangen zonder gevecht (Galápagos), dungeons met een eigen mechaniek (`DUNGEONS.md`), het verdronken woud met twee toestanden, de rest houses in de jungle.

## Fase 2 – Pokémon-ontwerpen en frontsprites (bezig)
Stand: 125 frontsprites af (overzichtsvel `sprites/showcase/frontsprites_af.png`). Werkwijze: `docs/lessen/SPRITE_KERN.md` + `GEMINI.md`.
1. **Openstaande ontwerpen** uit `TODO.md` → Ontwerpen: o.a. ster-pseudo fase 1–2, hooiwagen, regional forms (Golett/Golurk, Venomoth, Bellsprout, Combee, Yanma, Spheal-lijn, Natu/Xatu, Galápagos-vormen …), nieuwe evoluties (Kecleon, Flamigo), nieuwe lijnen (fontein/gargoyle, Nazca-astronaut, Golofa, aardappel/maïs, guácharo, oeakari/saki …), Dragon-lijn (huiswerk Jordi), brainstormlijst.
2. **Namen** voor de soorten waarvan de naam nog open is (`NAAMVOORSTELLEN.md`).
3. **Opknapronde** van de zwakkere sprites, met Dundragoon, Princadee, Zapacha en Skinguin als maatstaf (Jordi, 24 nov; "voor een ander moment").
4. Klaar als: elke soort in de dex die een nieuwe sprite nodig heeft, heeft een goedgekeurde frontsprite.

## Fase 3 – Overige graphics (gestart 27 nov)
Plan en stand: `sprites/graphics_proef/PLAN.md`, `INVENTARIS.md`. Lat: lichte afwijkingen mogen (Jordi, 27 nov).
1. **Rugsprites** via Gemini-pakketten (batch 01 van 16 af).
2. **Frame 2** (per script voor categorie S, Gemini voor G) + animatiekeuze per soort.
3. **Party-iconen** volgens `docs/lessen/ICOON_WERKWIJZE.md` en `icoon_pijplijn/PLAN.md` (15 af; test B slank, daarna de wachtrij).
4. **Shiny's** (voorstellen voor alle soorten klaar, wachten op Jordi) en **kleurvarianten** (8 paletten per soort: normaal + 6 varianten + shiny; skins-regel).
5. **Overworldsprites** voor legendaries, tempel en statics (`docs/lessen/OVERWORLD_WERKWIJZE.md`); Pokémon in de wereld die alle kanten op kijken.
6. **Trainergraphics:** protagonist man/vrouw (front, back, overworld), Keccles, gymleiders, E4, kampioen, gangleden en trainerklassen.

## Fase 4 – Pokémon en mechanics in de code
1. **Cosmic-type in de code:** eigen typenummer, typetabel (`src/data/types_info.h`), icoon, Hidden Power/Gem/berry, Cosmic-moves; bestaande soorten omzetten (Minior, Staryu/Starmie, Dottler/Orbeetle …).
2. **Nieuwe soorten en regional forms** als echte soorten: stats, types, abilities, learnsets, evolutiemethodes, dex-teksten, namen, kreten (stock-kreten waar het kan), graphics uit fase 2–3. Schakelaars in `include/config/species_enabled.h`.
3. **Nieuwe abilities en moves** die bij de ontwerpen besloten zijn (bijv. Salticonda, glyptodon).
4. **Speciale mechanieken** uit fase 1.8 bouwen (vangen zonder gevecht, dungeonmechanieken, obstakels).
5. Na elke stap `make -j4`; nieuwe `make check`-failures t.o.v. master oplossen.

## Fase 5 – De wereld bouwen, segment voor segment
Per segment uit `ROUTEPLAN.md` (0 La Paz → 1 Uyuni → 2 Cordillera Real → 3 Atacama → 4 Cuzco → 5 middenstuk naar Buenos Aires → 6 Iguazú/Rio → 7 Andes-noord/Galápagos/Paramaribo → 8 Amazone → 9 Inca Trail/Machu Picchu → post-game). Per segment dezelfde stappen:
1. Tilesets (assetbibliotheek `tilesets/`; La Paz + altiplano ronde 2 wacht op Jordi) en kaarten (steden, routes, dungeons), hergebruik waar het kan (`docs/lessen/KAARTEN.md`).
2. Warps, verbindingen, Pokémon Center/Mart/rest houses, heal locations, Fly-punten.
3. Wilde Pokémon per gebied; trainers en teams (gymleider met ace op het besloten level).
4. Verhaalscripts en dialogen voor dat segment (fase 6).
5. Levelcurve meten met `tools/grounded/levelcurve.py` (speler 2–3 levels onder de ace, nooit grinden).
6. Speelbaar testen: alleen warps, scripts en nieuwe mechanics in de emulator; één render per kaart aan het eind.

Daarna: metroidvania-terugkeerplekken (na gym 6 en 7), legendaryplekken (Andes-hart; Zarude in de jungle; Mew in Guyana), post-game (spiegel van Uyuni, El Dorado, boot Rio–Amazone, Chiloé, Paititi).

## Fase 6 – Verhaal, dialogen en trainers (samen met fase 5)
1. Hoofdverhaal per segment uitschrijven en in scripts zetten (toon: als normale Pokémon-games, humor droog en op zijn plek).
2. Keccles als compagnon door de hele game (met zijn intro en thema).
3. Gangs en overheid: gebeurtenissen, gevechten, ontknoping.
4. NPC's, zijquests, dex-teksten; Dialoogstudio voor teksten van Jordi.
5. Kort intro (geen truck/tv), keuze man/vrouw, Mom met haar standaardtekst.

## Fase 7 – Muziek (staat op pauze)
Tot dan vanilla-nummers als plaatshouder. Eigen instrumentenset (`fu_samples.py`), originele nummers in Zuid-/Latijns-Amerikaanse stijlen (`MUZIEK.md`): titel, steden, routes, gevechten (wild, trainer, gym, gang, legendary, E4, kampioen), dungeons; daarna intro's/transities waar gewenst. ROM-ruimte per nummer meten.

## Fase 8 – Balans en afwerking (versie 0.9)
1. Volledige playthrough(s): levelcurve, moeilijkheid (pittig met veel tools), EXP zonder grinden, variatie in teams.
2. Moves en abilities per stuk nalopen; grap-trainers vroeg laag, laat met echt team.
3. QoL-check (`docs/QOL.md`): geen overbodige teksten, ja/nee-vragen of wachttijden.
4. Alle soorten te krijgen; National Dex vanaf het begin.
5. **ROM-ruimte ≥ 512 KB vrij** (nooit < 256 KB).
6. Bugs, tekstafbreking, laatste graphics.

## Fase 9 – Beta (1.0)
ROM bouwen en (op Jordi's verzoek) opleveren. Na de 1.0 komen alleen nog moves/abilities en eventueel extra shinies bij.

---

## Beslissingen die nu bij Jordi liggen
- Ingame-ruil 0 (Farfetch'd Galar, soort staat uit) (fase 0).
- Cosmic-gym of -E4-lid; kampioen (fase 1).
- Open vragen in `ROUTEPLAN.md`; obstakels in plaats van HM's (fase 1).
- Shiny-voorstellen keuren (fase 3); La Paz + altiplano tilesets ronde 2 (fase 5).
