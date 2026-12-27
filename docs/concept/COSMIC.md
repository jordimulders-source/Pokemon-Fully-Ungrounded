# Cosmic: soorten en moves

Matchups en het besluit om het type te maken staan in `CONCEPT.md` (Nieuw type: Cosmic).

> Teruggezet op 4 dec: dit bestand (20 nov) stond alleen op de losse branch `claude/fervent-pascal-pkv07m` en was nooit op main gekomen. De besluiten van na 20 nov staan onderaan ("Later besloten"); waar die afwijken van hierboven geldt het latere besluit. De huidige types komen uit de repo (`src/data/pokemon/species_info/`, `src/data/moves_info.h`).

## Besloten
**Soorten**
- Curiqui (fase 3 nachtaap-lijn): Psychic/Cosmic. Dustly → Hauntflare → Gengas: Cosmic/Poison. IJskomeet (fase 3 sneeuwbolslak): Ice/Cosmic.
- **20 nov (Jordi):** Lunatone en Solrock (Rock/Psychic → Rock/Cosmic), Clefairy-lijn ("akkoord"; Cosmic of Fairy/Cosmic nog open), Elgyem → Beheeyem (Cosmic; Psychic houden nog open), Staryu → Starmie (Water / Water/Cosmic), Sigilyph (Cosmic/Flying), Baltoy → Claydol (Ground/Cosmic; "wordt wel sterk gesuggereerd dat die buitenaards zijn"), Beldum-lijn (Steel/Cosmic).
- **Deoxys** komt officieel in de dex (Jordi, 20 nov). **Minior** ook (Jordi: "vgm al eerder aangegeven dat die erin moest"). Beide staan sinds 20 nov aan in `include/config/species_enabled.h`.

**Moves (Jordi's lijst, 20 nov):** Swift, Moonblast, Meteor Mash, Meteor Beam, Implosion, Laser Beam, Gravity, Lunar Dance, Moonlight, Lunar Blessing, Trick Room, Cosmic Power. Photon Geyser, Prismatic Laser, Hyperspace Hole en Doom Desire: vraag of het legendary-signatures zijn (antwoord hieronder).
- Jordi: "bij status moves maakt het niet uit wat voor type het is, want zit geen STAB op."
- **Jordi (20 nov): "we moeten ook cosmic moves gaan ontwerpen."**

- **20 nov, tweede ronde (Jordi):** Minior per vorm: meteoorvorm Rock/Cosmic, kernvorm Flying/Cosmic ("derde optie uitstekend idee"). Elgyem-lijn puur Cosmic. Deoxys Psychic/Cosmic. Clefairy-lijn Fairy/Cosmic. Comet Punch wordt Cosmic. Nieuwe Cosmic-moves ontwerpen: later.

- **Niet Cosmic (Jordi, 20 nov):** Inkay → Malamar ("hij is niet buitenaards, dus niet veranderen") en Bronzor → Bronzong ("evenals").

## Open: soorten

**Psychic houden of niet (Elgyem-lijn, Deoxys), berekend op de typetabel:**
- Puur Cosmic is zwak voor Poison, Rock, Psychic en Cosmic, resisteert Steel, Fire en Water en is immuun voor Fairy.
- Psychic/Cosmic is zwak voor Bug, Ghost, Dark, Poison, Rock en Cosmic (6 zwaktes), resisteert Fighting, Steel, Fire en Water en is immuun voor Fairy. Psychic doet neutraal.
- Voor Psychic houden:
  - Beheeyem leest en wist herinneringen en Deoxys is in de canon sterk psychisch; dat blijft kloppen.
  - Psychic dekt aanvallend Poison, de zwakte van Cosmic.
  - Psychic- en Cosmic-STAB samen raken veel types hard: Fighting, Poison, Steel, Electric, Fairy en Cosmic.
- Tegen Psychic houden:
  - Jordi wilde juist soorten weghalen bij Psychic.
  - Psychic/Cosmic heeft 6 zwaktes; puur Cosmic heeft er 4.
  - Curiqui is al Psychic/Cosmic. Ook de Baltoy-lijn, Lunatone en Solrock verliezen Psychic.
  - Deoxys: maken we hem puur Cosmic, dan kan Psycho Boost (zijn signature, 140) mee naar Cosmic.

**Extra opties afgewezen (Jordi, 20 nov):** "nee niet doen" voor Natu/Xatu, Espeon/Umbreon, Volcarona, Magnezone, Unown, Celesteela en Orbeetle. Cosmog en Jirachi "alleen als we die gaan toevoegen, maar nog niet van plan".

**Baltoy → Claydol blijft Ground/Cosmic (Jordi, 20 nov: "ik neig naar wel doen"):** niet bevestigd buitenaards (oude kleipop, op aarde gemaakt), maar de Ultra Moon-dex zegt dat zijn makers hem naar iets vormden "dat uit de lucht neerdaalde", en het ontwerp komt van de Jōmon-dogū die in alien-theorieën als "ruimtemannetjes" gelden.

## Open: moves
- **Signatures:** ja. Photon Geyser en Prismatic Laser zijn van Necrozma, Hyperspace Hole van Hoopa en Doom Desire van Jirachi. Geen van die soorten zit in de dex, dus niemand leert ze tenzij we ze uitdelen, bijvoorbeeld aan Deoxys of een eigen ruimte-legendary.
- **Psycho Boost** (Deoxys, Psychic 140) mist nog op de lijst; alleen omzetten als Deoxys puur Cosmic wordt.
- **Implosion** (eigen move uit Grounded, Dark 200, "collapses into a black hole"; gebruiker valt flauw) leren nu Voltorb, Electrode (ook Hisui), Lunatone, Solrock, Dusknoir, Drifblim, Deoxys, Minior, Cosmoem, Necrozma en Darkrai. Wordt hij Cosmic, dan verliezen Voltorb, Electrode, Dusknoir en Drifblim hun Dark-nuke. Zij houden hem gewoon, maar zonder STAB.
- **Laser Beam** (eigen move, Psychic 75, gaat door Protect, schermen en boosts heen).
- **Status:** Jordi heeft gelijk dat het type daar bijna niets uitmaakt. Uitzonderingen: Protean/Libero (de gebruiker krijgt het type van de move) en de kleur en animatie in het menu.

**Gaten in de aanvallende moves:**
- Geen zwakke beginmove (±40); Swift (60) is de zwakste.
- Fysiek alleen Meteor Mash (90, Steel → Cosmic): geen fysieke beginmove en geen sterke fysieke move.
- Special loopt wel op: Swift 60 → Laser Beam 75 → Moonblast 95 → Meteor Beam 120 → Implosion 200.

## Nieuwe Cosmic-moves (ideeën Claude; ontwerpen komt later, Jordi 20 nov)
| Idee | Rol | Voorstel |
|---|---|---|
| Comet Punch (bestaat al, Normal 25 ×2–5) | fysiek, vroeg | **besloten (Jordi 20 nov): wordt Cosmic** |
| Stardust | special, vroeg | 40 kracht, 100%; misschien kans op accuracy omlaag (glinsterend stof) |
| Shooting Star | fysiek, priority | 40 kracht, +1 priority (vallende ster, de Mach Punch van Cosmic) |
| Black Hole | special, middel | 80 kracht, het doelwit kan niet wisselen (zwaartekracht trekt) |
| Solar Wind | special, sterk | 90 kracht, blaast hazards weg aan de kant van de tegenstander |
| Supernova | fysiek, sterk | 120 kracht met terugslag (de fysieke tegenhanger van Meteor Beam) |
| Eclipse | status | verlaagt de accuracy van iedereen op het veld (zon/maan, Inti en Mama Killa) |
| Mayu | status | de "rivier" van de Melkweg uit de Inca-sterrenkunde; idee: geneest een beetje per beurt voor het hele team. Koppeling met de lore van de Gastly-lijn (Mayu, `IDEEEN.md`) |

## Later besloten (na 20 nov; uit `CONCEPT.md`, `IDEEEN.md`, `TODO.md`)
- **21 nov:** Jordi's kandidaten definitief Cosmic; Elgyem-lijn puur Cosmic; Lunatone/Solrock Rock/Cosmic, Baltoy/Claydol Ground/Cosmic, Clefairy-lijn Fairy/Cosmic. Cosmic Power wordt Cosmic.
- **Regionale Baltoy-lijn** Rock/Psychic (Jordi, 21 nov, "denk ik"); de gewone Baltoy-lijn blijft Ground/Cosmic.
- **25 nov:** Dottler en Orbeetle Bug/Cosmic (Jordi: "Dottler en Orbeetle worden trouwens ook cosmic ipv psychic"); dit vervangt "nee niet doen" voor Orbeetle van 20 nov.
- **27 nov:** Minior Cosmic/Flying, geen evolutie, Minior wordt gebufft (hoe: open); dit vervangt de vormsplitsing (meteoor Rock/Cosmic, kern Flying/Cosmic) van 20 nov. Staryu en Starmie (gewone vorm) allebei Water/Cosmic (Jordi: "staryu en starmie normaal worden water/cosmic"); regionale koekjesvorm Staryu Fairy, Starmie Fairy/Psychic.
- **Nieuwe Cosmic-soorten:** satelliet-lijn Cosmic/Steel (pseudo), ster → supernova → zwart gat Dragon/Cosmic (tweede pseudo), Dustly-lijn Cosmic/Poison, Cryomet Ice/Cosmic, Curiqui Psychic/Cosmic, Ledian-evolutie Bug/Cosmic, Sunflora-evolutie Grass/Cosmic, Lunatone-bloedmaan Rock/Cosmic, Solrock-corona (type open), Regicosmo (Cosmic).
- **Moves (Jordi, 4 dec):** "Volgens mij was ik vergeten aan te geven dat Laser Beam ook Cosmic wordt." Laser Beam stond al op Jordi's lijst van 20 nov (hierboven); bevestigd.
- **Code (4 dec, v0.0.1022):** `TYPE_COSMIC` (20, Stellar → 21), typetabel, iconen (eigen palet OBJ 12), alle soorten en moves hierboven omgezet, Cosmic Gem, Cosmic Plate, Arceus-Cosmic (`SPECIES_ARCEUS_COSMIC`; Arceus staat uit). Previews: `sprites/showcase/types/code/`. Keuzes van de agent (open voor Jordi): geen eigen Z-/Max-move (algemene terugval), Hidden Power zonder Cosmic (zoals Fairy), Mega Clefable blijft Fairy/Flying, TM-icoon in de tas waterblauw/leisteen (palet vol), Tera-indicator gebruikt het Normal-plaatje. Nog te doen: berry (naam kiezen).
- **Jordi (6 dec) over de keuzes:** "z-move en max moves komen er niet in. Hidden Power prima, wist niet dat het niet fairy kon worden. Megas komen er niet in, dus hoef je niet te veranderen, tim icoon prima, tera doen we ook niet aan." "Zet Deoxys en Arceus wel erin" (aangezet in `species_enabled.h`). Berry: eerst chirimoya, toen carambola (bestaat al: Starf), daarna **dadel** (Jordi: "dadel is wel tof"); **naam Datol** (Jordi, 6 dec).
- **Items (Jordi, 4 dec):** "Er komt een Cosmic Gem en Plate en we maken ook een nieuwe berry." Arceus krijgt een Cosmic-vorm ("ja arceus ook"). Berry: halveert een supereffectieve Cosmic-aanval (zoals Roseli bij Fairy; Jordi: "ja"); naam: voorstellen Claude (4 dec, open): Caimi (caimito/sterappel, doorsnede is een ster), Aguay (aguaymanto/goudbes in een lampionnetje), Sapot (zwarte sapote, zwart vruchtvlees), Lucuma (lúcuma). Silvally-Memory: niet besproken.
- **Fairy-nerf (Jordi, 4 dec):** "Heb ik nog niks over besloten, komt misschien wel helemaal niet." De typetabel van de andere types blijft zoals hij is.
- **Buffs (Jordi, 4 dec):** "Buffs komen pas veel later aan bod" (o.a. Minior).
- **8 dec (Jordi):** "Minior buff haal maar weg uit de to do lijst, evenals fairy nerf". Beide staan niet meer in `TODO.md` en `STAPPENPLAN.md`.

## Nieuwe Cosmic-moves (20 dec)
- **Goedgekeurd (Jordi: "Stardust en shooting star sws goed"):** Stardust (special, 40/100, 30% kans dat de accuracy van het doelwit 1 trap daalt) en Shooting Star (fysiek, 40/100, +1 priority).
- Jordi: "kom met nog meer vette ideeën gebaseerd op ruimte verschijnselen. Daarnaast wil ik de sputnot lijn 2 signature moves geven, soort satellite shot sws. En de Singulord lijn ook iets". Voorstellen in de chat van 20 dec; keuzes volgen.
- **Eclipse** (eigen move uit Ungrounded, Solrock/Lunatone) wordt Cosmic (Jordi, 20 dec, keuze A): Rock/fysiek of **Cosmic**/special. In de code (v0.0.1316).
- **Gekozen (Jordi, 20 dec):** Wormhole, Solar Flare ("mag precies scald worden"), Space Junk, Pulsar, Gamma Burst, Orbit; Sputnot-lijn: Orbital Strike en Docking (Jordi: "Wordt docking niet te sterk? Of misschien kunnen we daar gewoon in de stats rekening mee houden"); Singulord-lijn: Event Horizon. Zero-G: "is precies Magnet Rise". Specificaties zoals voorgesteld in de chat:
  - Stardust: special 40/100, 30% accuracy doelwit −1. Shooting Star: fysiek 40/100, +1 priority.
  - Wormhole: special 70/100, de gebruiker wisselt daarna (Volt Switch).
  - Solar Flare: Scald met type Cosmic (special 80/100, 30% brandwond).
  - Space Junk: entry hazard, schade bij inwisselen naar Cosmic-effectiviteit (Stealth Rock van Cosmic).
  - Pulsar: special 20/100, 2–5 keer. Gamma Burst: special 150/90, daarna opladen (Hyper Beam). Orbit: fysiek 50/100, eigen Speed +1.
  - Orbital Strike (Sputnot-lijn): ±90, raakt altijd, ook in Fly/Dig/Dive; fysiek of special volgt uit de stats (voorlopig special).
  - Docking (Sputnot-lijn): status, geneest 50% en Def +1.
  - Event Horizon (Singulord-lijn): special ±90, het doelwit kan niet meer wisselen en verliest 1/8 HP per beurt.
- **Signatures Solclipse, Lunacrim, Ledinaut (Jordi, 20 dec):** "Solclipse Totality goed, zolang die maar zoals reflect werkt, zelfs na switches dus. Crimson Moon goed, Hero Dive ook goed".
  - Totality (Solclipse): status; 5 beurten raken moves van de tegenstander jouw kant niet supereffectief (supereffectief wordt neutraal); werkt zoals Reflect: een effect op jouw kant van het veld dat na wissels blijft staan.
  - Crimson Moon (Lunacrim): special 90/100, de gebruiker heelt de helft van de toegebrachte schade, ×1,5 's nachts. (Blood Moon bestaat al: Ursaluna.)
  - Hero Dive (Ledinaut): fysiek 100/100, gaat altijd als eerste als het doelwit onder 1/3 HP zit. Type Cosmic (Jordi, 20 dec: "hero dive cosmic, de animatie mag veel vetter").
- Wormhole: Jordi koos variant B (sterrentunnel, "2e is vetter"); Event Horizon r2 "ook goed".
- **Fysieke Cosmic-moves (Jordi, 20 dec):** gat aan de fysieke kant (na Orbit 50 alleen Meteor Mash). Sterk gekozen: "Re-Entry is vet, Moonfall ook en Supernova":
  - Re-entry: fysiek 120/100, contact, 1/3 terugslag, 10% brandwond (gloeiend door de dampkring; vgl. Flare Blitz).
  - Moonfall: fysiek 100/85, geen contact, hoge crit-kans (maanbrok valt op het doelwit; vgl. Stone Edge).
  - Supernova: fysiek 130/100, contact, daarna Def −1 en Sp. Def −1 van de gebruiker (vgl. Close Combat).
  - Midden: eerste voorstellen (Moon Kick, Nova Punch, Comet Tail, Crater Slam, Rocket Tackle) afgewezen: "allemaal een beetje afgezaagd, we hebben comet punch al, mag iets creatiever".
- **Fysiek midden gekozen (Jordi, 20 dec): "Barycenter, Liftoff en Gravity Assist":**
  - Gravity Assist: fysiek 80/100, contact; schade met de Speed van het doelwit in plaats van de eigen Atk (Foul Play met Speed).
  - Barycenter: fysiek 70/100, contact; na de treffer ruilen gebruiker en doelwit hun Speed-waarde.
  - Liftoff: fysiek 75/100, contact; het doelwit zweeft 3 beurten (alle moves raken het, Ground-moves missen; Telekinesis bij een treffer).
- **Cosmic sterk tegen snelle Pokémon (Jordi, 20 dec):** "Kunnen we Cosmic type sterk maken tegen snelle pokemon"; daarna: "via de moves ja, een regel voor het hele type zou compleet inconsistent zijn met alles wat ooit in pokemon is gedaan, het was meer een conclusie dan een suggestie". Het thema zit dus in de moves (Trick Room, Gravity, Gravity Assist, Barycenter, Liftoff), niet in een typeregel.

### Details van de agents bevestigd (Jordi, 20 dec: "Die keuzes zijn goed zo")
- Docking werkt helemaal niet onder Heal Block (ook geen Def+1).
- Magic Guard voorkomt de 1/8 van Event Horizon; een Ghost kan wegwisselen, maar krijgt de 1/8 als hij blijft staan.
- Shooting Star en Orbit maken contact.

## Verdeling over bestaande Pokémon (27 dec)
Jordi: "cosmic moves mogen op een logische manier verspreid gaan worden onder de al bestaande pokemon". Verdeling van Claude, Jordi mag nog wijzigen. Alleen toegevoegd, niets weggehaald. Signatures (o.a. Orbital Strike, Docking, Event Horizon, Zenith, Hero Dive, Alignment) blijven bij hun eigen soort.

| Pokémon | Nieuw (level) |
|---|---|
| Clefairy | Stardust (6), Comet Punch (20), Moonfall (52) |
| Clefable | Stardust (1), Comet Punch (1), Moonfall (1) |
| Staryu | Stardust (6), Pulsar (28) |
| Starmie | Stardust (6), Pulsar (28), Gamma Burst (64) |
| Solrock | Orbit (18), Solar Flare (34), Barycenter (42) |
| Solclipse | Orbit (18), Solar Flare (34) |
| Baltoy | Orbit (14), Laser Beam (36) |
| Claydol | Orbit (14), Laser Beam (36), Gravity (46) |
| Metang | Comet Punch (30), Liftoff (38) |
| Metagross | Comet Punch (30), Liftoff (38), Barycenter (57) |
| Deoxys Normal | Laser Beam (28), Wormhole (40), Gamma Burst (79) |
| Deoxys Attack | Laser Beam (28), Supernova (79) |
| Deoxys Defense | Laser Beam (28), Space Junk (46) |
| Deoxys Speed | Laser Beam (28), Shooting Star (40) |
| Sigilyph | Stardust (12), Wormhole (42) |
| Elgyem | Stardust (9), Pulsar (16), Laser Beam (28), Wormhole (46) |
| Beheeyem | Stardust (9), Pulsar (16), Laser Beam (28), Wormhole (46) |
| Dottler | Stardust (1) |
| Orbeetle | Stardust (1), Laser Beam (34), Wormhole (42), Gravity (46) |
| Minior | Shooting Star (6), Space Junk (33), Re Entry (47) |
| Ledyba | Shooting Star (17) |
| Ledian | Shooting Star (17) |
| Ledinaut | Shooting Star (17) |
| Sunflora | Solar Flare (36) |
| Volcarona | Solar Flare (50) |
| Magneton | Pulsar (43) |
| Magnezone | Pulsar (43) |
| Porygon2 | Space Junk (30) |
| Porygon Z | Space Junk (30), Wormhole (47) |
| Dusknoir | Wormhole (44) |

Lunatone en de Beldum-basisvorm krijgen niets: Lunatone heeft er al genoeg, Beldum kent alleen Tackle. Abduction en Photon Geyser zijn Psychic, geen Cosmic.
