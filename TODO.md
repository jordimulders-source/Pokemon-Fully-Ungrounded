# TODO – Pokémon Fully Ungrounded

Alleen open werk. Afgerond = weg hier en een sectie in `CHANGELOG.md`; hoe iets ervoor staat, staat in `docs/stand/`. Oude, afgeronde lijsten: `docs/stand/TODO_ARCHIEF.md`.

# 1. Kan Claude zelf (van boven naar beneden)
- **Kaarten repareren na de grote keuring** (Jordi, 28 dec: "ga maar los"). Ronde 1 en 2 zijn klaar; volgorde van de rest: huizen (punt 5), plekken die hun naam waarmaken met kliffen en oevers (10, 6, 8), gebouwen met volume (4), figuren (14), rest van de open lijst. Bron: `docs/concept/kaarten/keuring_27dec/README.md`. Dorpsspullen per streek (Jordi, 30 dec, over `spullen10.py`: "is beter, maar niet in alle dorpen, want dit is allemaal regionaal toch"): `dorp.py` gebruikt nu de nieuwe tekeningen in de kijkhoek van Emerald (30 dec, op dezelfde plekken); welke spullen in welke streek horen wacht op Jordi.
- **Switi Moksi City:** staat in de ROM als twee kaarten (Jordi, 31 dec: "prima voor nu"). Details mogen later nog beter; daarna de volgende stad op dezelfde manier, één voor één.
- **Eén artstijl: fouten uit de stijlcontrole** (keuzes gemaakt op 30 dec): schermen eerst (gedeelde kleurentabel, jukebox, ♂, statbalken, knoppenuitleg), dan La Caltura naar natuurstijl A (let op: r10 is op 30 dec "voor nu" goedgekeurd met de ronde keitjes; eerst Jordi vragen), daarna de rest. Bron: `docs/concept/stijlcontrole_28dec/README.md`.
- **Gevechtsachtergronden: elke plek een eigen beeld** (Jordi, 30 dec: "ontzettend veel backgrounds"): 35 scènes in de ROM; hierna reeks 3. Gymleiders als trainer aanmaken met `Class: Leader`, dan werkt de laatste-Pokémon-stand. Zie `docs/concept/GEVECHTSACHTERGRONDEN.md`, ronde 6. De andere zeven gymfinales een voor een (Jordi, 30 dec: "ja bouw de finales maar"), zinnen voor de acht leaders, en geluid bij de barst (`docs/concept/GYM_FINALES.md`).
- **Gevechtsachtergronden reeks 3:** alleen afmaken wat zeker zo de game in gaat (Jordi, 31 dec); is een kaart klaar, dan daarna de achtergrond (oordelen per plek in `docs/concept/GEVECHTSACHTERGRONDEN.md`). Hang de finales van Dragon en Poison aan hun gymkaart zodra die er is (`sSceneByGym` in `src/fu_battle_bg.c`). Bug wacht op de Gemini-ontwerpen.
- **Goedgekeurde modellen een plek geven** (Jordi, 31 dec: "Alle vijf zijn goed"; `docs/concept/sprites/extra_sprites/R9.md`): Dragonite en Hydreigon in De Standbeelden (Dragon-gym), Mosaguar als oud standbeeld (Inti Trail, Silent Ruins), Cosmodome als ruimtestation (Outer Sielo; ingang verbreden van 11 naar 16 pixels), knuffel Cuyby in kinderkamers en op de markt van La Caltura. Plekken zijn voorstellen, behalve de Dragon-gym.
- **Plekken afmaken** (Jordi, 30 dec: "wat ontbreekt moeten we nog aanvullen idd"), samen met de kaartreparaties:
  - **Cloud Concourse (Wolken):** wolkgrot bovenaan de kaart en daarachter de donderwolken staan in de ROM (31 dec, `docs/concept/kaarten/wolkgrot/`). Open: wanneer de grot open is (Jordi: "op momenten dat het dondergedeelte open is"; nu altijd open, dichte versie: `wolkgrot(False)`), en een eigen gevechtsachtergrond voor de donderwolken. Outer Sielo (ruimte) heeft geen ingang meer: komt pas laat in het spel (Jordi).
  - **Vroeg een stukje jungle** bij La Caltura. Let op: het begin van Liana Drop is sneeuw en berg met lv 66-68, dus alleen de trap openzetten werkt niet; er is een eigen klein stukje met lage levels nodig.
  - **Copa Cabaña (Oerwouddorp) op Picapau-stroom:** lampen, roffelpalen en bewoners die erover praten.
  - **Facility** (binnenkant), **Temple of Change (Psychic tempel)** (layout die verandert), **Gnometopia (Fairy wereld)**, **Placeholder Town** en **Hormiga Fields**: het bijzondere ontbreekt nog; zie `docs/concept/IDEEEN_OPEN.md` → "Plekken en dungeons".
- **Battle sim:** volgende stappen in `docs/battle_sim/BATTLE_SIM.md` → "Nog niet".

# 2. Wacht op Jordi
Niet aan beginnen voordat hij heeft gekozen; details per onderwerp in `docs/stand/`.

| Wat | Waar |
|---|---|
| Interieurs ronde 9: Pokémon Center zoals in Emerald (mogen ze de ROM in? ladder als ingang van de boomhut?) | `docs/concept/kaarten/interieur/README.md` |
| Gymfinale van Ground (Salvador): zandloper barst, zaal loopt vol zand | `docs/concept/gevechtsachtergronden/r6/in_game_finale_ground.gif` |
| Bug-gym: vijf praalwagens goedgekeurd (`extra_sprites/R10.md`); dat is genoeg (Jordi, 31 dec), Yanma vervalt; voor de werkplaats losse beelden via de balie (Ledinaut en Combee binnen; Whirlipede ronde 2, Kricketot en de lege ruimte gevraagd), Claude zet ze in de ruimte (`r10/gevecht.py`); daarna dezelfde ruimte met de deuren open en een lege straat | Gemini-balie, groep Modellen (`md-bug-*`) |
| Gymfinale van Ice: wat bedoel je met "ijsvlokken" (scherven ijs of zachte vlokken), en mag de sneeuwtint uit tijdens de finale? Dragon: puls is nu blauw | https://claude.ai/artifact/HDDtJZpKDq1LVj41SDTJWy |
| Spooktrein (versie 2): goed zo, en op welke plek in de game; bij Bleb Florp kiezen tussen voorstel 1 (alles is ingepakt) en 2 (op het plafond) | https://claude.ai/artifact/HDDtJZpKDq1LVj41SDTJWy |
| Gevechtsachtergronden: Cueva Club en Outer Sielo versie 3 (de andere veertien van reeks 2 zijn goed en in de ROM) | https://claude.ai/artifact/HDDtJZpKDq1LVj41SDTJWy |
| Gyms: voorwerpen van de Ice-gym opnieuw als volume (de lat voor de andere vijf?); Dragon: De Standbeelden in steen bouwen (Poison: De Veelvraat staat sinds 31 dec in de ROM, wacht op Jordi); Ground, Bug, Grass en Cosmic zwaarder en met gevechten | `docs/concept/GYMS.md` |
| Gymleaders: team van Siouxsie afmaken (Gengas bij haar of bij Cosmo: Jordi twijfelt); teams verder invullen (README, Teams); overworlds: alle acht af; scène na gym 4: Amara slaat op een gong en opent het wolkenpad (`GYMS.md`, 4); alle acht fronts zijn af | `docs/concept/sprites/gymleaders/README.md` |
| Dungeons: oordeel over de zeven | `docs/concept/kaarten/dungeons/README.md` |
| Gebouwen naar onze Pokémon | `docs/concept/kaarten/pokegebouwen/README.md` |
| Canopia (Kruinwoud), regiokaart v6, nieuwe plekken | `docs/concept/WERELDPLAN.md` |
| Routes en dungeons een eigen vorm: proef Nevado Pass en Rusty Rails (Spoortunnel) staat in de game, Jordi loopt ze; daarna de rest | `docs/concept/kaarten/vergelijking/README.md` |
| Verdeling van de vindplaatsen | `docs/concept/VINDPLAATSEN.md` |
| Levend Sielo spelen: kansen en trek naar smaak? | `docs/concept/ecologie/LIJST.md` |
| Dialoogvak A en plaatsnaam: oordeel; naam ook in grotten? (`docs/concept/interface/visueel_r1/rom/dialoogvak_en_plaatsnaam.mp4`) | `docs/stand/PRESENTATIE.md` |
| Sfeerfilmpjes (GEPAUZEERD door Jordi, 30 dec, tot de kaarten compleet en gekeurd zijn): dan camerahoogte Salterra kiezen (`docs/concept/interface/sfeerbeeld/README.md`) | `docs/stand/PRESENTATIE.md` |
| Opening r6; cactus en steenstapel r2 (`docs/concept/interface/visueel_r1/rom/cactus_steenstapel_oud_nieuw.png`) | `docs/stand/PRESENTATIE.md` |
| Muziek: pitch western-overworld, plek voor het afrobeat-idee, Huacasa r2, discogrot r2, kaseko, uitleg bij het wilde gevecht (31 dec), rijkerproef, genres, trainerintro's, OST-plan | `docs/stand/MUZIEK.md` |
| Extra sprites van Pokémon: 89 taken in de Gemini-balie (53 overworlds, 19 scènes, 17 modellen); overworlds: zes af, Picapau en Kunturay ronde 3 klaar; treinplan met Hexpress (`extra_sprites/R4.md`, onderaan; station staat in de ROM, `docs/concept/kaarten/station/`); oordeel over de dertien beelden van 31 dec (`extra_sprites/R4.md`), de tien van die ochtend (`extra_sprites/R5.md`: Wagogogon recht van opzij, Hexpress wordt een cutscene, niet op de kaart: `R6.md`, die nachtrit zit in de ROM (debugmenu) en moet nog aan een plek in het verhaal, met de binnenkant van de trein; derde lading op maat: `R7.md`, vijf vervolgtaken in de balie) en de modellen (`extra_sprites/modellen/README.md`); ronde 2 staat klaar; weg wat je niet wilt | `docs/concept/sprites/extra_sprites/LIJST.md` |
| Trainers: 60 classes gekozen, 59 prompts in de balie; kleuren Psychic ♀ kiezen; idee nodig voor Pokémaniac, Swimmer en het shirt van de Super Nerd; acht classes met een richting nog zonder prompt; evil teams en belangrijke personages bedenken; Kabouter (front af, overworld nog) | `docs/stand/SPRITES.md` |
| Bleb Florp: plekken in de wereld en teams | `docs/concept/sprites/dada_team/SPEC.md` |
| Open keuzes uit de Hoenn-opruiming | `docs/concept/PLAN_HOENN_ERUIT.md` (bovenaan) |

# 3. Later of op Jordi's teken

## Vindplaatsen (26 dec): open punten
- Jordi bekijkt de verdeling (`docs/concept/VINDPLAATSEN.md`); de aparte lijst staat onderaan dat document.
- Evolutie-items liggen allemaal ergens, voorlopig (27 dec, tabel in zelfde document); vaak maar één exemplaar (King's Rock is voor drie evoluties). Definitieve plekken en de winkel op de bodem van La Caltura volgen met de kaart.
- Twee andere starters zijn na de keuze niet te krijgen.
- Vóór gym 1 (Ground) is er geen enkele Grass- of Ice-Pokémon te vangen, Water alleen met een hengel.
- Levelcurve per plek zodra de kaart vaststaat; Inti Trail (Inkapad) en Silent Ruins (Verlaten ruïnes) zijn dan veel te laag (lv 34–38).

## Trainers uit Ungrounded (Jordi, 27 dec)
- Eruit, "er zal vrijwel niemand opnieuw erin komen"; "Keccles, misschien ikzelf (Sick Blik) en dat zal het wel zijn voor nu", "misschien hier en daar een cameo maar heb niemand in gedachten nog voorlopig". Keccles en Sick Blik (`TRAINER_SICKBLIK_DEV`) staan nog in de code; de plek in de wereld is open.

## Sprites opknappen (Jordi, 24 nov)
- "dundragoon doet dat het beste van alle sprites die we gemaakt hebben, princadee en zapacha ook, zijn helaas nog wel wat meer sprites waar we het niet goed gedaan hebben en die mogelijk verbeterd moeten worden, maar dat is voor een ander moment." Jordi: "skinguin is trouwens ook uitstekend, die 4 lijken het meest alsof ze uit een pokemon game komen". Maatstaf: Dundragoon, Princadee, Zapacha, Skinguin + echte Gen 3 (`anim_front_gba.png`). Ook de Bibarel-evolutie (r19) gaat mee; regels uit `sprites/bibuilder/stijl_gen123/STUDIE_BESTE4.md` (alleen overgangen en lijntinten, palet en lijnposities blijven).

## Frame 2 opnieuw (Jordi, 26 dec)
- **Prompts klaar in de Gemini-balie (28 dec)**, alle 89 met zijn eigen woorden; resultaten daar uitlezen: `tools/grounded/gemini_app/README.md`.
- **Begonnen (30 dec):** 19 van de 89 af en in de ROM (Sunova, Dundragoon, Abra (regional), Mr. Prime, Blasphlamous, Harpiary, Gumfish, Blobble, Scrapstack, Krickestro, Cholucha, Cuychu, Tillegs, Princadee, Sunperor, Moonkey, Picaraio, Lanymph, Bootoo); Llamauler, Bandolingo en Hummlet staan opnieuw in de balie, de rest wacht op Jordi's Gemini-rondes: `frame2/r3/README.md`. In delen: "In 1 keer gaat sws niet lukken vanwege Gemini limieten".
- Jordi bepaalt per Pokémon de houding; Claude stelt er geen voor en zet zijn woorden letterlijk in de Gemini-prompt. Feedback, keuringspagina en regels: `docs/concept/sprites/graphics_proef/frame2/keuze_r2/README.md`; zijn oordeel: `OORDEEL.md` in dezelfde map (89 over, 48 goed). Houdingen: alle 89 ingevuld, `HOUDINGEN.md` daar; werkblad https://claude.ai/artifact/Y8DJ2uEUh4KDHkPHGLi5Eo; uitlezen: README daar.

## Presentatie (Jordi, 22 dec)
- **Jukebox, platen (later, Jordi 22 dec):** "platen vinden in de wereld, maar werken we pas later uit, voor nu alles beschikbaar". Techniek ligt klaar (flag per nummer, `tools/grounded/jukebox.py`).
- **Gevechtsmuziek kiezen naar DJ Rotom (later, Jordi 22 dec):** "de muziek keuzes gaan uiteindelijk weg en naar dj rotom, maar laat voor nu staan". Uit `src/option_menu.c`, naar `src/jukebox.c`.
- Gevechtsinterface zit in de ROM; zelfde stijl voor tas, team en startmenu; eigen titelscherm en game-intro, daarna (na de kaarten) achtergronden per gebied en arena's: `docs/concept/PRESENTATIE.md`.

## Spelmodi en meerdere saves (Jordi, 30 dec)
- Nuzlocke (regelmenu, game houdt alles bij, tabje in het startmenu) en Randomizer (menu vooraf), en meerdere saves: `docs/concept/SPELMODI.md`. Eerst voorleggen: welke regels en welke randomizer-onderdelen.
- **Hard mode** (zelfde document): kampioen die jou kent; mogelijk een zelflerende AI, dan eerst een proef tegen de huidige AI.
- Quick: pas als de teksten van Story af zijn; Claude kort ze dan in.

## Losse punten
- Eigen animaties (`ANIM_FU_*`) per soort aanzetten (Jordi, 18 dec: "Dat komt nog").
- Kleurvarianten (6 skins per soort, `variant_palettes.h`) voor de nieuwe soorten: later voorleggen.
- Regel voor welke vorm (regionaal of origineel) je tegenkomt ("nog niet belangrijk").
- TM95 Dragon Rush pas later in de game uitdelen (`docs/concept/SOORTEN_WERKWIJZE.md`).
- Team voor de Cosmic-gym (gym 8, Cosmo, `docs/concept/COSMIC.md`).
- Coathief: A/B-test kleine kleurreparaties (`docs/concept/sprites/coathief/SPEC.md`).

## Ontwerpen (volledige lijst: `docs/concept/IDEEEN_OPEN.md`; bron: `docs/concept/POKEMON.md` en `IDEEEN.md`; namen: `docs/concept/NAMEN.md`)
Af en van de lijst (met namen): o.a. Flytron → Buzzquito, Rufflet (regional) → Harpiary, vuurwerk-, spooktrein- en Inca-vogellijn, Stinkling → Hoatoxin (originele Poison-lijn), Stellet → Supernyx → Singulord (2e pseudo, Dragon/Cosmic), Tillegs → Harvestilt (early route bug), Sputnot → Orbiwatch → Cosmodome (pseudo), Grainglass → Brainglass → Mainglass, Pecklith → Terroraxe, Glyptot → Glyptitan, Pacha-kwartet (Kunturay, Pumakay, Yakuray, Mamallpa), Sunova; regional: Oricorio-dansen, onderwater-Oddish-lijn, Poliwag-lijn (Ice/Poison), Mr. Mime → Mr. Prime, gaucho-Lotad-lijn.
- **Nieuwe evoluties:** Kecleon → leguaan (Galápagos), Flamigo-evolutie. (Pinsir → tor/kaiju gestopt, 23 nov; zie `docs/concept/sprites/pinsir_evo/SPEC.md`.)
- **Regional forms:** Tiwanaku-Golett/Golurk, Venomoth-vuurvlieg (Electric/Fire), Heliamphora-Bellsprout-lijn, Combee als carpenter bee, Yanma/Yanmega Dragon, Spheal/Sealeo + zeeleeuw-eindvorm (neiging), Natu/Xatu Nazca-kolibrie (genomineerd), Galápagos-vormen.
- **Nieuwe Pokémon:** Rock/Water-lijn fontein ↔ gargoyle (Jordi, 16 nov; richting open, uitwerking niet forceren), yareta als eigen Rock-lijn (23 nov), Golofa-kever, aardappel/maïs-lijn, guácharo, rode oeakari + witgezichtsaki, Norowara en Kyonpan.
- **Regionale fossielen:** fossiel-items voor Pecklith en Glyptot (naam, vindplaats); besluiten in `IDEEEN.md` → "Regionale fossielen".
- **Dragon (Jordi, 27 nov):** "eigenlijk blijft alleen dragon echt achter, dus dat is nog huiswerk voor mij, maar dat ga ik pas doen als ik een goed idee heb" (telling per lijn in `docs/concept/DEX_IN_ROM.md`). Early route insect: "komt misschien nog later".
- **Brainstorm:** evoluties voor Ninjask, Mawile, Manectric en Absol.
- Geschrapt (Jordi, 23 nov): vicuña → guanaco, carnavalspauw; Fire/Water-Pokémon is gedaan (onderwater-Oddish-lijn). Geschrapt (Jordi, 20 nov): regionale vogel die eindigt als condor, Lanturn-evolutie, brandweerhond-Growlithe, opossum (verwerkt in Abra).
