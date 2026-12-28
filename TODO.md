# TODO – Pokémon Fully Ungrounded

## Volgende prioriteit: battle simulator (Jordi, 17 dec)
- Jordi: "De volgende prioriteit is een battle simulator maken in de engine met test fights, zodat we alle nieuwe pokemon in actie kunnen zien, hier is nog frame 2 en de backsprite voor nodig en daarnaast stats, movesets etc, aka het leuke werk".
- Stand 17 dec: geen enkele nieuwe soort staat al in de code (geen `SPECIES_*`); fronts en iconen zijn af (137), ruggen alleen batch 01 (8 soorten, `graphics_proef/pakketten/batch_01/af/`), frame 2 deels (`graphics_proef/frame2/`), shiny's wachten.
- **Besluiten (Jordi, 17 dec):** (1) "Dit wordt gewoon een losse rom. We gebruiken de romcode, maar we doen geen overworld. Puur vanuit een menu. Met een aantal pre made teams en de mogelijkheid om zelf teams te maken." (2) "Eerst graphics af" (rug en frame 2 vóór de soorten in de engine komen). (3) Stats/abilities/movesets: "Combinatie van 2 en 3" = Jordi levert zelf en/of geeft per lijn de richting; Claude werkt uit en zet het in de code.
- Techniek: het raamwerk bestaat al (aparte ROM `make battlesim`, zie "Battle sim" hieronder en `docs/battle_sim/BATTLE_SIM.md`); daarop verder bouwen.
- **Volgorde (Jordi, 18 dec):** "Eerst cries, ruggen en dan stats, movesets, abilities etc". De eigen animaties (`ANIM_FU_*`, zit al in de ROM) per soort aanzetten komt daarna ("Dat komt nog").
- **Cries:** alle af (Jordi, 19 dec: "alle cries af"); nog in de ROM zetten zodra Jordi dat zegt.
- Nodig: soorten in de code (species_info, graphics, kreet-plaatshouder), frame 2, rug, stats, types/abilities, movesets/learnsets, en een manier om test fights te starten.

## Routes en dungeons een eigen vorm geven (27 dec): wacht op Jordi
- Plan en volgorde: `docs/concept/kaarten/vergelijking/README.md`. Begin (na akkoord): bouwer uitbreiden, dan Nevado Pass en de Spoortunnel als proef.
- Good Rod en Super Rod liggen nergens in de wereld, terwijl de vindplaatsen ze nodig hebben.

## Keuring kaarten (27 dec)
- Jordi kiest per punt wat we aanpakken (`docs/concept/kaarten/keuring_27dec/README.md`); daarna repareren in de volgorde die daar staat.

## Vindplaatsen (26 dec): open punten
- Jordi bekijkt de verdeling (`docs/concept/VINDPLAATSEN.md`); de aparte lijst staat onderaan dat document.
- Evolutie-items liggen allemaal ergens, voorlopig (27 dec, tabel in zelfde document); vaak maar één exemplaar (King's Rock is voor drie evoluties). Definitieve plekken en de winkel op de bodem van La Caltura volgen met de kaart.
- Twee andere starters zijn na de keuze niet te krijgen.
- Vóór gym 1 (Ground) is er geen enkele Grass- of Ice-Pokémon te vangen, Water alleen met een hengel.
- Levelcurve per plek zodra de kaart vaststaat; Inkapad en Verlaten ruïnes zijn dan veel te laag (lv 34–38).

## Soorten in de game zetten: taakverdeling (Jordi, 20 dec)
Overzicht van alles wat een soort nodig heeft; per punt wie het doet.
- **Claude zelf:** soortnummers (`SPECIES_*`, National Dex na Pecharunt, `species_enabled.h`); evoluties in de code (ook bij de bestaande soort voor de 14 Evolutions of existing Pokémon); catch rate, EXP-opbrengst, EV-opbrengst, groeisnelheid, vriendschap ("gebaseerd op andere pokemon"); egg groups, broedtijd en dergelijke; front, frame 2, rug, icoon en cry in de ROM; plaatsing in gevecht (hoogte/zweven) en Pokédex-schaal (volgt uit de lengte).
- **In overleg:** base stats ("ik geef een soort idee en jij doet een goed voorstel en dan kijken we of het zo klopt"); abilities per Pokémon, misschien nieuwe; moves (level-up, TM/tutor, egg moves; "doen we allemaal samen"), misschien nieuwe; evolutiemethode en level per evolutie (samen); man/vrouw-verhouding ("bepalen we zelf").
- **Pokédex** (categorie, lengte, gewicht, dex-tekst, volgorde): Claude doet een voorstel na de bespreking, in de dialoog; soms komt Jordi eerst met een idee, soms vraagt hij erom.
- **Werkwijze (Jordi, 20 dec, op de vraag of eerst alle soorten de ROM in gaan: "dat kan ook op zich hoor"; "prima"):** eerst alle soorten technisch in de ROM (graphics, cry, nummers, Pokédex) met tijdelijke waarden gemarkeerd `// VOORLOPIG`; daarna stats, abilities en moves samen met de hele dex in beeld; evoluties zodra een hele lijn erin zit. **Alle 137 soorten staan erin** (v0.0.1328, generator `tools/grounded/fu_soorten.py`; overzicht en open punten `docs/concept/SOORTEN_IN_ROM.md`). **Volgende: stats, abilities, moves, Pokédex en evoluties bespreken.**
- **Kleurvarianten** (6 skins per soort, `variant_palettes.h`) hebben de nieuwe soorten nog niet; hoort niet bij de taakverdeling hierboven: later voorleggen.
- **Later / niet nu:** regel voor welke vorm (regionaal of origineel) je tegenkomt ("nog niet belangrijk"); overworld-sprites ("komt later"; zonder sprite krijgt een soort de vervangsprite van de expansion).
- **Shiny's gekozen** (20 dec, `graphics_proef/shiny/af/`). **Voetafdrukken af** (20 dec, `graphics_proef/voetafdruk/af/`). Gevechtspositie berekend (`graphics_proef/positie/`).
- Hitmonchan (regional) is puur Ice (Jordi, 20 dec).
- **Regional forms (Jordi, 22 dec: "noteer dit alvast voor de pokemon die er nog aan komen"):** begin elke vorm vanuit het patroon van de officiële regional forms (`docs/lessen/TRAINERS.md` → Regional forms). Silicobra (regional) → Salticonda is af; daarna de rest van "Regional forms / convergent" in `NAMEN.md`.
- **Uitgangspunten stats/abilities/moves (Jordi, 20 dec):**
  - Elke Pokémon een nut, "voor de hele game het liefst, maar sommige pokemon zullen eerder pieken. Bij evolutions gebeurt dit geleidelijk, maar bijv Zapacha zal niet heel de game even sterk blijven. Desondanks moeten we het wel zo maken dat als je die vet vindt dat je die wel gewoon mee kan nemen naar de pokemon league, beetje zoals Emolga in gen 5".
  - Machtsniveau: "Kijken we per soort, maar ze moeten zeker niet slechter worden dan wat er nu is".
  - Eerst de nieuwe soorten. "Luvdisc hebben we al een niche gegeven. Delibird expres een evolutie bijv".
  - "voorlopig geen hidden abilities, heb nog geen goede methode bedacht hoe dat een leuke mechanic kan zijn" (kern-ability dus in slot 1 of 2).
  - Signature moves/abilities: "ik zal zeker suggesties doen, maar jouw suggesties zijn ook altijd welkom, al zal ik lang niet alles willen".
  - Movepools: "vergelijkbaar met de Hoenn mons in Ungrounded. Baseer TM compability op de huidige TM loadout in Ungrounded". TM's zelf komen later.
  - **TM95 Dragon Rush pas later in de game uitdelen** (Jordi, 21 dec: "we zorgen gewoon voor een latere distributie van dragon rush"): Dunsparce evolueert zodra hij die move kent (zelf op lv 35), dus de TM niet vóór dat punt.
  - Cosmic-moves: "kunnen we nu nog gaan doen vooraf" (`docs/concept/COSMIC.md`).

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

## Ontwerpen (bron: `docs/concept/POKEMON.md` en `IDEEEN.md`; namen: `docs/concept/NAMEN.md`)
Af en van de lijst (met namen): o.a. Flytron → Buzzquito, Rufflet (regional) → Harpiary, vuurwerk-, spooktrein- en Inca-vogellijn, Stinkling → Hoatoxin (originele Poison-lijn), Stellet → Supernyx → Singulord (2e pseudo, Dragon/Cosmic), Tillegs → Harvestilt (early route bug), Sputnot → Orbiwatch → Cosmodome (pseudo), Grainglass → Brainglass → Mainglass, Pecklith → Terroraxe, Glyptot → Glyptitan, Pacha-kwartet (Kunturay, Pumakay, Yakuray, Mamallpa), Sunova; regional: Oricorio-dansen, onderwater-Oddish-lijn, Poliwag-lijn (Ice/Poison), Mr. Mime → Mr. Prime, gaucho-Lotad-lijn.
- **Nieuwe evoluties:** Kecleon → leguaan (Galápagos), Flamigo-evolutie. (Pinsir → tor/kaiju gestopt, 23 nov; zie `docs/concept/sprites/pinsir_evo/SPEC.md`.)
- **Regional forms:** Tiwanaku-Golett/Golurk, Venomoth-vuurvlieg (Electric/Fire), Heliamphora-Bellsprout-lijn, Combee als carpenter bee, Yanma/Yanmega Dragon, yareta/Copiapoa (Rock-Cacnea?), Spheal/Sealeo + zeeleeuw-eindvorm (neiging), Natu/Xatu Nazca-kolibrie (genomineerd), Galápagos-vormen.
- **Nieuwe Pokémon:** Rock/Water-lijn fontein ↔ gargoyle (Jordi, 16 nov; richting open, uitwerking niet forceren), Nazca-astronaut, Golofa-kever, aardappel/maïs-lijn, guácharo, rode oeakari + witgezichtsaki, capibara, Norowara en Kyonpan.
- **Regionale fossielen:** fossiel-items voor Pecklith en Glyptot (naam, vindplaats); besluiten in `IDEEEN.md` → "Regionale fossielen".
- **Dragon (Jordi, 27 nov):** "eigenlijk blijft alleen dragon echt achter, dus dat is nog huiswerk voor mij, maar dat ga ik pas doen als ik een goed idee heb" (telling per lijn in `docs/concept/DEX_IN_ROM.md`). Early route insect: "komt misschien nog later".
- **Brainstorm:** evoluties voor Shuckle, Ninjask, Sableye, Mawile, Manectric, Absol, Glalie; regionale Tropius; nog een Mr. Mime-vorm.
- Geschrapt (Jordi, 23 nov): vicuña → guanaco, carnavalspauw; Fire/Water-Pokémon is gedaan (onderwater-Oddish-lijn). Geschrapt (Jordi, 20 nov): regionale vogel die eindigt als condor, Lanturn-evolutie, brandweerhond-Growlithe, opossum (verwerkt in Abra).

## Wereld minder lineair (Jordi, 26 dec)
- Wacht op Jordi: oordeel over Kruinwoud, regiokaart v6 en de plekken in `docs/concept/WERELDPLAN.md`.

## Trainers uit Ungrounded (Jordi, 27 dec)
- Eruit, "er zal vrijwel niemand opnieuw erin komen"; "Keccles, misschien ikzelf (Sick Blik) en dat zal het wel zijn voor nu", "misschien hier en daar een cameo maar heb niemand in gedachten nog voorlopig". Keccles en Sick Blik (`TRAINER_SICKBLIK_DEV`) staan nog in de code; de plek in de wereld is open.

## Sprites opknappen (Jordi, 24 nov)
- "dundragoon doet dat het beste van alle sprites die we gemaakt hebben, princadee en zapacha ook, zijn helaas nog wel wat meer sprites waar we het niet goed gedaan hebben en die mogelijk verbeterd moeten worden, maar dat is voor een ander moment." Jordi: "skinguin is trouwens ook uitstekend, die 4 lijken het meest alsof ze uit een pokemon game komen". Maatstaf: Dundragoon, Princadee, Zapacha, Skinguin + echte Gen 3 (`anim_front_gba.png`). Ook de Bibarel-evolutie (r19) gaat mee; regels uit `sprites/bibarel_evo/stijl_gen123/STUDIE_BESTE4.md` (alleen overgangen en lijntinten, palet en lijnposities blijven).

## Frame 2 opnieuw (Jordi, 26 dec)
- **Prompts klaar in de Gemini-balie (28 dec)**, alle 89 met zijn eigen woorden; resultaten daar uitlezen: `tools/grounded/gemini_app/README.md`.
- **Pas beginnen als Jordi het zegt**, in een nieuw gesprek ("we gaan ermee aan de slag in een nieuw gesprek zodra ik dat zeg"). In delen: "In 1 keer gaat sws niet lukken vanwege Gemini limieten".
- Jordi bepaalt per Pokémon de houding; Claude stelt er geen voor en zet zijn woorden letterlijk in de Gemini-prompt. Feedback, keuringspagina en regels: `docs/concept/sprites/graphics_proef/frame2/keuze_r2/README.md`; zijn oordeel: `OORDEEL.md` in dezelfde map (89 over, 48 goed). Houdingen: alle 89 ingevuld, `HOUDINGEN.md` daar; werkblad https://claude.ai/artifact/Y8DJ2uEUh4KDHkPHGLi5Eo; uitlezen: README daar.

## Presentatie (Jordi, 22 dec)
- **Jukebox, platen (later, Jordi 22 dec):** "platen vinden in de wereld, maar werken we pas later uit, voor nu alles beschikbaar". Techniek ligt klaar (flag per nummer, `tools/grounded/jukebox.py`).
- **Gevechtsmuziek kiezen naar DJ Rotom (later, Jordi 22 dec):** "de muziek keuzes gaan uiteindelijk weg en naar dj rotom, maar laat voor nu staan". Uit `src/option_menu.c`, naar `src/jukebox.c`.
- Gevechtsinterface zit in de ROM; zelfde stijl voor tas, team en startmenu; eigen titelscherm en game-intro, daarna (na de kaarten) achtergronden per gebied en arena's: `docs/concept/PRESENTATIE.md`.
