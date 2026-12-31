# Lessen: Kaarten, tilesets en events

- **Kaartenwerkbank (23 dec):** feedback en aanpassingen van Jordi komen uit de werkbank; vóór je een kaart wijzigt eerst uitlezen (`tools/concept/kaarten/werkbank/README.md`), anders passen zijn aanpassingen niet meer op de nieuwe versie.
- **Regio = inspiratie, geen nabouw (Jordi, 9 dec):** stel bij mapping geen (extra) echte Zuid-Amerikaanse plekken voor; "dan gaan we juist meer zuid Amerika nabouwen".
- **Alleen gymsteden zijn op een echte stad gebaseerd (Jordi, 9 dec);** de rest is vrij (vast wel: enorme waterval à la Iguazú, Galápagos).
- **Zo moet het NIET (Jordi, 22 dec, over de mock-ups van La Paz/altiplano r1–r2):** "die eerste zelfgemaakte kaarten met bergen zijn niet mooi, want daar zijn de gebouwen dus niet consistent. Plus de bergen zien er heel raar uit vanuit het perspectief hoe we op de wereld kijken." Dus: geen bergketen of lucht als horizon op een kaart (bergen = kliffen van bovenaf, zoals in Emerald), en geen gebouwen uit verschillende bronnen door elkaar.
- **Consistentie gaat voor alles (Jordi, 22 dec):** "Het is niet erg om bijv een pokemon center een ander design te geven, maar het moet netjes zijn en alle gebouwen moeten overduidelijk uit dezelfde game komen qua artstijl."
- **Gebouwen in de eigen stijl niet plat of frontaal (Jordi, 22 dec, over Centers ronde 1):** "Enige kritiek punt is dat ze tov de originele tiles net iets te plat zijn, verder wel mooi", "En soms net wat te smal/puntig", "Plus hoeken vaak onafgemaakt", "Die jij maakt zijn echt volledig front aanzicht en normaal ietsje meer van bovenaf". Oorzaak was de vorm, niet te weinig schaduw. Uitwerking in `tools/concept/kaarten/centers2.py`: `dak()` (achtervlak licht en verkort, nokbalk, voorvlak, dikke dakrand), `romp()` (lage muur met schuine zijvlakken), `volume()`/`gevel()` (gevel met een dak naar achteren), `ingang()`, `afwerk()` (sluit open randen). Leg elk ontwerp vergroot naast de Emerald-gebouwen.
- **Ronde 1 was "saai en vanilla" (Jordi, 22 dec):** rechte straten met rijtjes huizen op vlakke stroken, in omgekleurde Emerald-tegels. Techniek voor ronde 2: hoogte per kolom vastleggen (`tools/concept/kaarten/watervalstad.py`), zodat kliffen verspringen en water door de niveaus valt; `controle()` daar toetst of alle deuren bereikbaar zijn. Bij eigen tekeningen meteen tegels en paletten tellen (`tel`/`pak` in `wv_eigen.py`).
- **Prototypes bouwen:** `tools/concept/kaarten/` (stempels uit echte Emerald-kaarten, omkleuren per dak/muur, autotilers voor kliffen/paden, budgettelling). De verwijderde Hoenn-layouts staan nog in de git-geschiedenis (vóór `1279c04da`); de zeven die we gebruiken in `hoenn/`.
- **Goed/niet goed (Jordi, 9 dec):** goed = optionele routes (Hoenn, Unova), originele dungeons (Chargestone, Fiery Path, Shoal Cave), plekken off the beaten path; niet goed = Sun/Moon-stijl, dungeons als één rechte lijn, niet hoeven nadenken waar je heen loopt, gebouwen waar je niet in kan. Details: `docs/concept/MAPPING.md`.

Lees vóór je een kaart, route, grot, stad of tileset bouwt. Opgesplitst uit CLAUDE.md (23 okt); nieuwe lessen hier toevoegen.

- **Bronsheets (Essentials/RMXP):** objecten beginnen vaak een (halve) rij hoger of een kolom anders dan je denkt (sneeuwpophoofd, boomtop, luifel, lantaarn). Zoom per object op pixelniveau in (`grid.py`-achtig) vóór het knippen, en controleer de render op afgekapte koppen/daken. Rode X-vakjes zijn markeringen: leeg laten.
- **Tile-limiet:** Essentials-art ontdubbelt slecht (een gebouw ≈ 50–60 tiles). Een eigen primary + secondary geeft 2×512 tiles en 13 paletten (zie Ashfrost). Onderlaag = grond (gedeeld uit de primary), bovenlaag = object.
- **Kliffen:** afgeschuinde hoeken bij kuilen/terrassen geven rommelige losse klifstukjes; gebruik rechte rechthoeken. Trappen midden in een rechte wand (laat het script dat controleren) en laat het pad tot op elke trap doorlopen (controleer de render op gaten). `cliff_front_b` in de sneeuwset heeft een grotopening; voor hoge wanden gestapelde `cliff_b`-rijen.
- **Deuren:** de deur-tile in de kaart moet precies de tile met deurgedrag uit de tileset zijn (groen huis: (2,3), niet (1,3)); anders loop je over de deur zonder warp.
- **Kaartgrootte wijzigen:** ook `layouts.json` (breedte/hoogte), warps, coord-triggers, heal location, inkomende warps (bijv. Route 136) en NPC-posities bijwerken.
- **Decor uit General** kan op sneeuw als je de graskleuren (palet 1/2, index 12–14) transparant maakt (`_general_metatile(..., nograss=True)`).
- **Coord-triggers** (`coord_events`) vergrendelen de besturing: ook een script dat alleen een geluid speelt moet eindigen met `releaseall`, anders sta je vast.
- **Sootopolis:** het eiland voor de gym is x 27–34, y 32–36; daaromheen is water (collision 0 zegt niets over water, kijk naar het metatile-gedrag 0x10).
- **Onderwater-ingang:** een zwemgat (metatiles 0x265–0x267 / 0x26D–0x26F, `MB_WATER_DOOR`) met een gewone warp naar een bovenwaterkaart werkt; je komt surfend uit als het doel water is. Duidelijker dan een onzichtbaar bovenkomplekje. `render_map.py` wil `<kaart> <uit.png> <y0> <y1>`.
- **Nieuwe kaart:** ook de `scripts.inc` in `data/event_scripts.s` opnemen, anders linkerfout op `*_MapScripts`.
- **Warp-elevation** moet gelijk zijn aan die van de tegel (0 = elke); vanilla-grotplateaus zijn soms elevation 4 (Altering Cave).
- **Kaart op zijn kop** (omgekeerde Sky Pillar, `reverse_pillar.py`): rijen per metatile wisselen + v-flip (bit 11) per tile, `map.bin`-rijen omdraaien, en het gedrag aanpassen (trapdeur 0x60 → zuidpijl, zuidpijl → noordpijl).
- **Object toevoegen aan een kaart met `"object_events": []`:** tekstueel vóór `"warp_events"` invoegen belandt in `connections`; controleer met `json.load`.
- **Zwarte leegte op een kaart:** metatile 0 is niet zwart (layer NORMAL tekent grasbasis op BG3); gebruik Facility-metatile 0x201. Kleine kaarten tonen de border: rondom aanvullen. `build/emerald/data/maps.o` volgt `map.bin`/`border.bin` niet: na een wijziging verwijderen.
- **Max. 128 kaarten per kaartgroep** (`struct WarpData` gebruikt `s8 mapNum`; kaart 128+ laat het spel vastlopen in `CB2_LoadMap2`). `gMapGroup_Dungeons` zit vol (128): nieuwe kaarten in `gMapGroup_Grounded` (achteraan `group_order`).
- **Max. 16 objecten tegelijk op een kaart** (speler incl.); objecten achteraan de lijst verschijnen dan niet (Stadium-arena in doubles).
- **Meteor Falls-wanden** zijn ringen rond de vloer: noord 231/231/23e, west 212/22a/234, oost 210/228/23c, zuid 286, hoeken 213/214 (`Map.rock_tile` in `meteor_falls_ext.py`). In testscripts `additem` i.p.v. `giveitem` (pop-ups blokkeren de debugtest).
- **Sneeuwkliffen:** `cliff_front_b` in de route-set `snow` heeft een grotopening (zwarte gaten); `snowlib` gebruikt `cliff_b`. Decor pas vanaf rij 2 (randbomen overschrijven rij 0–1); terrassen tot onder de bosrand laten doorlopen. `route135.py` maakt de huidige Route 135 niet meer na: niet opnieuw draaien zonder vergelijken.
- **Kaart met twee toestanden** (verzegelde tempel): twee layouts uit één script, kiezen met `setmaplayoutindex` in `ON_TRANSITION`. Vrije flags altijd met `grep FLAG_UNUSED_0x include/constants/flags.h` controleren (de lijsten hieronder kunnen verouderd zijn).
- **Kaarten met `setmaplayoutindex`** (Route 130 Mirage, 131 Sky Pillar, 132 eb/vloed, 111): wijzigingen ook in de andere layout zetten; Route 131 laadt altijd `Route131_SkyPillar`.
- **Verschijnende objecten zonder vaste flag:** `FLAG_TEMP_x` als objectflag, in `ON_TRANSITION` zetten/wissen (Dave in Petalburg/Sootopolis, de zeemijnen).
- **Randen in een vanilla-tileset:** een autotiler die per cel de tegel uit dezelfde 3x3-omgeving in een bestaande kaart kiest (`sootopolis_craters.py`) geeft nette randen zonder handwerk; klifbanden even dik als in het voorbeeld. Stadium-omroepregels max. 3 regels per vak. `testrom.py` draait `make_intro_state.py` met `python3`: los herhalen met `python3.11`.
- **Grotopening in een buitenkaart:** Cave-tegel 0x23c (zuidpijl-warp) op de vloer met 258/259/25a in de wand eronder, niet op zand. Verborgen gat in bomen: de Toadstool-tegels 0x35e–0x361 (Rustboro-set). Emulatortest na een warp: wacht op het mapnummer (`gSaveBlock1Ptr`+5).
- **Kusthoeken in Sootopolis-stijl:** geen eigen hoeken verzinnen; neem exact de tegelcombinaties uit SootopolisCity over (Jordi keurde losse klifblokjes, waterrandjes in de klif en plantjes-tegels 2de/2df af).
- **FRLG-kaart 1-op-1 overnemen** (`spacetime_cave.py`): metatile-raster + botsings-/hoogtebits van FRLG houden, per FRLG-metatile een eigen secondary-tegel ("reskin" naar Emerald-texturen), gedrag op naam vertalen (FRLG-enum → Emerald), daarna laagtype/gedrag patchen. `render_map.py` leidt de tilesetmap af van het symbool (`gTileset_FooBar` → `foo_bar`). Scheuren/teleporttegels 2x2: alleen de bovenste rij als warp.
- **Kaartgroepen:** Spacetime-locaties in `gMapGroup_Spacetime` (sinds v0.9.173); een nieuwe groep = achteraan `group_order` en als laatste sleutel in `map_groups.json`.
- **Sfeereffecten per pixel** (ruïnes, `ruin_beasts.py`): teken een canvas van de hele kaart en knip het in metatiles (`emit()` ontdubbelt); geditherde maskers met laagfrequente ruis geven grillige randen zonder halve tegels. Floats clippen vóór `uint8`, seeds met `zlib.crc32` (niet `hash()`), geen scipy in de container.
- **Bos in General/Petalburg:** grote bomen (0x1D4–0x1E7, kruin 0x1CE/0x1CF) op een raster van 2×2-cellen plannen; een open cel boven een boom krijgt de kruin in zijn onderste rij (geen events daar). Hoenn-boompjes 0x0E/0x0F/0x16/0x17 zijn 1 breed. Emulatortests: teksten met B sluiten (extra A opent ze opnieuw en blokkeert het volgende debugscript).
- **Sombere kaart:** `WEATHER_FOG_*` over een donker eigen palet wordt melkwit; gebruik `WEATHER_SHADE`. Bij `setmaplayoutindex` in `ON_TRANSITION` ook de objectflags daar zetten. Trainers in gangen van 1 breed blokkeren de route voorgoed: zet ze in zijnissen.
- **Cave-tileset is vol** (511/512 tiles sinds v0.9.179): nieuwe grotdecor in een eigen (getinte) secondary. Vrij palet in een tileset: geen metatile gebruikt `pal<<12` (tel `metatiles.bin >> 12`). Decor op water: metatile met laag COVERED (ondergrond onder, object midden). Quest-teller zonder var: vondst-flags tellen met `call_if_set` + `addvar VAR_TEMP_x`.
- **Grote legendary-sprites** vallen over de speler als je ze van de noordkant aanspreekt: zet ze zo dat je ze van opzij of onderen aanspreekt. Bootreis zonder animatie: `fadescreen FADE_TO_BLACK`, `playse SE_M_SURF`, `delay 40`, `warpsilent`.
- **Eigen tilesetanimatie** (draaikolken, `swords_isle.py`): frame 0 op vaste tegelplekken in `tiles.png` (uitsluiten van ontdubbelen), elk frame als 128×8-png, `AppendTilesetAnimToBuffer` naar `NUM_TILES_IN_PRIMARY + plek` in `tileset_anims.c`; gespiegelde tegels draaien de andere kant op. Schuim langs een kust: losse kammetjes, niet per vak (wordt een hek). Metatiles toevoegen aan een gegenereerde secondary: eerst terug naar het basisaantal, dan ontdubbelen.
- **Geanimeerd vuur op de kaart:** `graphics/battle_anims/sprites/fire.png` (8 frames 32×32) werkt als tileset-vuur; vlammen op een boomkruin met een grillige onderrand (recht = "vlammenhoed"). Na wijzigingen in tileset-/animatieplaatjes `touch src/tilesets.c src/tileset_anims.c`.
- **Meer met zwemgrot** (`lakes.py`): General-vijver met `pond_tile()` (vooraf 3x3-opening op de watervorm), Route 120-heuvel met `MB_WATER_DOOR` + een Scorched Slab-kopie op `gTileset_Cave`. Sneeuwset heeft geen bordtegel: sign op een sneeuwpop. Kristallen 0x3A5–0x3A7 alleen op 0x211-vloer.
- **Debug Zone warp** (Utilities): naar elke kaart; na nieuwe kaarten `python3 tools/grounded/debug_zone_warps.py`. Acties met een parameter in `debug.c` moeten in `DebugTask_HandleMenuInput_General` een eigen `else if` krijgen, anders krijgen ze geen `actionParams`.
- **Water op elevation 0 is beloopbaar** (Nothing Island, v1.0): water hoort op elevation 1; met 0 loop je er zonder surfen op. Controle: `waterelev.py`-aanpak (water met botsing 0 en elevation 0 naast beloopbaar land). **Halve bomen** controleer je per kaart met een script (links-/rechterhelft 1d4/1d5, 1dc/1dd, 1e4/1e5 moeten paren vormen), niet alleen op het oog: Jordi vond in Lavender drie plekken na elkaar.
- **Bereikbaarheid in grotten:** reken met objecten (rotsen) én gescheurde vloer (`MB_CRACKED_FLOOR*`, Mach Bike) als blokkade, anders zie je omwegen en fiets-routes over het hoofd (Granite Cave, 13 okt).


## Werkwijzen

### Een route bouwen
Blauwdruk: **Route 135 en 136** (`tools/grounded/archief/maptools/route135.py`, `route136.py`). Bouw elke kaart met een script (vaste seed), nooit met de hand.
- Grootte: gemiddeld of net onder gemiddeld (2400–3200 tiles, bijv. 60×40).
- Hoogteverschillen met `terrace(..., face=...)`; trappen = stenen Hoenn-trap (General 175 links / 207 rechts, 2 breed, per rij in de klifwand), zoals Route 119.
- Randen: vaste Hoenn-randbomen (`hforest`, op sneeuw `htree_*`), ook in `border.bin`. Geen losse overlappende bomen; bomen sluiten aan op bestaande bomen.
- Hoog gras niet direct tegen randbomen; geen halve sprites of onafgemaakte randen (controleer de render op afgekapte daken, kliffen en oevers).
- Watervallen breed in een massieve rotswand (`fall()`).
- Houd events en doorgangen vrij van decor (EVENTS/KEEP-sets) en laat het script de **bereikbaarheid** controleren (deuren, items, trainers, uitgangen).
- Wilde Pokémon: zie "Wilde encounters". Trainers: zie "Trainer parties".
- Verbonden kaarten (connections) moeten dezelfde secondary tileset hebben; anders een warp (zoals Route 136 ↔ Ashfrost).

### Een grot of binnenkaart bouwen
Blauwdruk: **Coldstep Cave** (randen af, geen onafgemaakte sprites) en `Route136_Grotto` (`grotto136.py`). Hergebruik vanilla layouts waar het kan (kopie in een eigen layoutmap, dan aanpassen). Duiken: `setdivewarp` in de map-scripts (zie `Underwater_Route136`).

### Een stad bouwen
- Gebouwen en stadsgrond komen uit de stads-tileset `snow_town` (`python3 tools/grounded/snow_tileset.py --town`; bouwscript `ashfrost.py`). Controleer in de bronsheet waar een gebouw echt begint (sommige daken beginnen halverwege een rij).
- Pokémon Center: `*_PokemonCenter_1F/2F` op de standaard layouts, heal location in `src/data/heal_locations.json`, `setrespawn` in de 1F. Mart en huizen op de vanilla layouts.
- Nieuwe mapsec: `region_map_sections.json`, en op de Town Map (`docs/stand/KAARTEN.md`).

### Nieuwe NPC's en trainers
- Teams en levels: zie "Trainer parties". Teksten: **meteen een placeholder in de toon van dit project** (serieuzer verhaal, droge humor waar het past; zie Toon) (Jordi, 5 okt: "dat mag je voortaan doen"): droog, absurd, donker, self-aware, popcultuur, soms de vierde wand doorbrekend. Lees eerst wat bestaande teksten van Jordi en de humor-entries in de changelog (v0.6.x). Kort houden. Geldt ook voor teksten die subagents schrijven: geef ze deze opdracht mee. Jordi herschrijft wat hij wil via de Dialoogstudio.

### Testen
- `python3 tools/grounded/maptools/testrom.py <scratchmap> "regels script 1" ["regels script 2" ...]` bouwt een test-ROM met tijdelijke debug-scripts (bijv. `warp MAP_X, x, y; waitstate`) en zet `debug.inc` terug. Daarna in Python: `Emu(rom)`, `load(e, intro)`, `debug_script(e, 1)` (`emu.py`). Bouw daarna opnieuw voor een schone ROM.
- **Testgevechten:** altijd met een **Mewtwo lv 100** (Arceus zit sinds v0.0.7 niet meer in de ROM) met Dark Pulse, Psychic, Thunderbolt en Ice Beam (`givemon SPECIES_MEWTWO, 100, move1=MOVE_DARK_PULSE, move2=MOVE_PSYCHIC, move3=MOVE_THUNDERBOLT, move4=MOVE_ICE_BEAM`), tenzij een gevecht een ander soort Pokémon vereist. Zet in het testscript ook **alle badges** aan (`setflag FLAG_BADGE01_GET` t/m `FLAG_BADGE08_GET`), anders luistert Arceus niet.
- Valkuilen: savestates zijn ongeldig na een rebuild; `data/scripts/debug.inc` nooit committen; grote JSON-bestanden (`wild_encounters.json`, `layouts.json`, `map_groups.json`) tekstueel bewerken, niet via `json.dump`; trainer-AI in `trainers.party` met bestaande namen (bijv. `Check Bad Move / Try To Faint`); nieuwe kaarten achteraan hun groep in `map_groups.json` (nieuwe eigen kaarten in `gMapGroup_Grounded`).

### Afronden van een stuk werk
`make -j4` slaagt → changelogsectie → de **stand** bijwerken (`docs/stand/`, kort) → commit en push. Bij een kaart: één render van de hele kaart naar Jordi (plus emulatorbeelden als er iets te zien valt). Geen ROM tenzij gevraagd.
- **Gebouwen: van voren én van bovenaf (Jordi, 22 dec: "te frontaal"):** vloeren, terrassen en daken krijgen echte diepte (12+ px per bovenvlak), muren worden lager; een randje van 3–5 px leest als plat.
- **Gebouw op pixelmaat bouwen, niet een tekening verkleinen (Jordi, 22 dec: "nog teveel een tekening en nog niet genoeg een sprite/een gebouw"):** losse blokken van 8 px hoog met lichtkant, schaduwkant en voeg, dikke lichte dekranden, slagschaduw; geen dunne zwarte lijnen om gladde vlakken. Geldt ook voor Huacasa in de overworld (`huacasa_bouw.py`).
- **Inca-bouw leest westers met rechte banken en nette bakstenen (Jordi, 22 dec: "te hoekig", "te westers"):** ongelijke stapelstenen (`pirca()` in `huacasa_terras.py`), terrassen in een lichte bocht met gras, dakloze huisjes zonder doorlopende lichte daklijst.

### Eigen stijl binnen het GBA-budget (22 dec, `docs/concept/kaarten/proto3/README.md`)
- **Nooit een kaartbeeld tonen dat niet in de game kan (Jordi, 22 dec: "je kan niet dingen maken die niet in de game kunnen, dat slaat nergens op"):** teken met `veld.py`, zet om met `gba.py`; het beeld wordt uit de GBA-bestanden teruggelezen. Budget: 1024 tegels, 13 paletten, 1024 metatiles.
- **Tegels sparen:** objecten op het 8px-raster; textuur alleen in tegels die verder leeg zijn; vaste schaduwvorm op effen grond; graspollen binnen één tegel; varianten door alleen het palet te wisselen (roestige wagon) zijn bijna gratis. Samenvoegen van bijna gelijke tegels pas als laatste (spiegelt anders letters zoals "MART").
- **Botsing:** achter een gebouw hooguit de bovenste rij beloopbaar, anders verdwijnt de speler achter het dak. Alleen de emulator liet dit zien: loop een nieuwe kaart met `rom_test.py beeld … x,y` naar elke deur.
- **Een poort waar je doorheen loopt is open** (pad en speler zichtbaar), geen zwart gat.
- **Huacasa alleen tussen natuur en andere ruïnes, nooit in een bewoonde stad** (Jordi, 22 dec).
- **De stijl van proto3 is de basis (Jordi, 22 dec: "met deze stijl kunnen we vooruit").** Feedback per kaart staat in `proto3/README.md`.
- **Niet té geometrisch (Jordi, 22 dec: "dingen té geometrisch maken wordt sws een aandachtspunt"):** geen perfecte driehoeken (zouthopen), achthoekige eilanden of rechthoekige meren; geef oevers per rij een eigen grens (`OEVER`/`EILAND` in `waterval.py`).
- **Lantaarns en palen naast het pad**, niet erop. Smalle paden: `soort='keienvol'`, anders blijft alleen het midden met steen gevuld en lijkt het een ladder.
- **Bewegend licht = paletwissels (22 dec, `disco.py`):** geef elk licht een unieke plaatshouderkleur, compileer met `gba.py`, zoek die kleuren terug in de paletten en schrijf per stap de echte kleur (`palanim.bin`). Werkt alleen als `afwijkend` 0 is: bij te veel paletten voegt `gba.py` kleuren samen en krijgen lichten een verkeerde kleur. `gba.PROEF=4000` pakt beter in; daarna helpt minder kleurzones of gedeelde donkere tinten.
- **Discokleuren: niet alles op één grondkleur** (Jordi, 22 dec: "niet kleurrijk genoeg"): ook wanden, stenen en rots gekleurd licht geven, niet alleen de lampen.

### Plekken van Sielo (proto4, 22 dec)
- **Dieren op een kaart zijn Pokémon:** nooit een gewoon dier tekenen (flamingo's in de rode lagune → Flamigo). Gebruik `graphics/pokemon/<naam>/overworld.png` via `k.mensen('pokemon/<naam>',x,y,richting)`; het worden objecten, geen tegels, max 16 tegelijk rond de speler (speler en NPC's tellen mee).
- Trek paden met `door()` tot in de trap, anders stoppen ze ervoor. Laat een klif schuin oplopen in de bovenste klif, geen kaarsrechte zijkant.
- Smalle paden: `keienvol`, niet `incavlak` (dat toont dan alleen het gebarsten midden).
- Een stad past alleen met weinig huismodellen met hetzelfde dak en dezelfde trim; letters en kleine details beschermen met `bescherm`, anders verminkt het samenvoegen ze.
- **Lichtvlekken en ander strooiwerk los verdelen** (Jordi, 22 dec: eerst "soms heel veel, soms geen", daarna "moesten juist niet volledig op vaste afstand"): afstand per plek laten wisselen (20–54 px, golvende dichtheid), maar geen kale plekken (`strooi()` in `disco.py`).
- **Gekleurd strooiwerk: buren nooit dezelfde kleur** (Jordi, 22 dec): kleur niet uit hoek of positie rekenen (geeft groepjes), maar per vlek de kleur kiezen die de buren niet hebben, en dat meten (`strooi()` in `disco.py`).
- **Vloertegels in de kijkhoek van de kaart** (Jordi, 22 dec: "out of place [...] qua perspectief"): niet vierkant met een opstaand randje (leest als recht van voren), maar 16×12 met smalle voegen, en een rand met diepte: voorkant bij een podium, achterwand bij een kuil (`dansvloer()` in `disco.py`).
- **Stalagmieten zijn geen driehoeken** (Jordi, 22 dec): stapel ongelijke, afgeronde bobbels (`DRUIP` in `disco.py`).

### Eigen kaarten speelbaar maken (proto5, 22 dec)
- **Volgorde:** `tools/concept/kaarten/spel.py` (tekenen + compileren) → `tools/grounded/maptools/sielo_wereld.py` (in de game) → `looptest.py` (zelf lopen, warps controleren). Teksten, trainers en items alleen in `sielo_inhoud.py`; `data/maps/` van deze kaarten wordt overschreven.
- **Hele wereld opnieuw tekenen als controle (23 dec):** draai `spel.py <map> <plek>` per plek met `xargs -P4` (±1,5 minuut in totaal), daarna `sielo_wereld.py <map>`; zonder inhoudelijke wijziging moet `git diff` leeg zijn. `landschap.py` heeft een eigen kopie van `BIO`: `proef7.py` paste de gedeelde tabel aan (gras uit), waardoor de oude plek gletsjer vastliep.
- **Naadloos aan elkaar = samen compileren:** stapel de kaarten op één canvas (`groep()`), dan delen ze tegels, paletten én metatiles. De grens is dan meestal 1024 metatiles, niet de tegels; los strooiwerk (stenen, gras over een oever) kost de meeste.
- **Hoogtes aan beide kanten van een naadloze rand gelijk houden** (`hoger=1` tilt een hele kaart een niveau op), anders loop je tegen een onzichtbare muur.
- **Marge van 8 cellen rond elke kaart**, gevuld met bomen of rotsen; pijl-warps op de oude rand. Effen randen rechtdoor trekken, niet per 32 pixels herhalen (geeft strepen).
- **In een deur- of grotopening mag niets over de speler heen liggen** (`k.over` uit), anders verdwijnt zijn hoofd als hij ervoor staat.
- Bit 8 en 9 van de metatile-attributen kiezen de kleur van het meebewegende gras (geel, wit); `SetSieloGrassPalette` in `field_effect_helpers.c`.
- 's Nachts is de overworld donker (echte klok): voor beelden overdag de uren in `localTimeOffset` verschuiven.

### Hele regio als beta (proto6, 22 dec)
- **Een plek is één blokje in `wereld.py` + één blok in `sielo_regio.py`**; huizen, borden, mensen en deuren koppelen zichzelf. Niet in `data/maps/` wijzigen. Werkwijze en tabel: `docs/concept/kaarten/proto6/README.md`.
- **`rondreis.py` na elke wijziging aan verbindingen:** loopt alle uitgangen en deuren in een halve minuut af. Test-ROM met `OW_FLAG_NO_TRAINER_SEE` en `WE_FLAG_NO_ENCOUNTER` op vrije flags (daarna config terugzetten).
- Soorten altijd toetsen aan de lijst die echt aanstaat (`species_enabled.h`); vormnamen (`_REGIONAL`, `MIMIKYU_DISGUISED`, `CASTFORM_NORMAL`) verschillen.
- Max 127 kaarten per groep: buitenkaarten en huizen staan in `gMapGroup_SieloWereld` en `gMapGroup_SieloHuizen`.
- `make` nooit via een pijp naar `head`: die breekt de build af en laat halve `.o`-bestanden achter (daarna "undefined reference"); uitvoer naar een bestand schrijven.
- **Feedback op de beta-wereld (Jordi, 22 dec; letterlijk in `proto6/README.md`):** te weinig kleur, vierkante kaarten, overal dezelfde huizenindeling, plat, grotten van één gang, te weinig metroidvania, geen lange routes, geen water-/onderwater-/ruimtegebieden, omgevingen saai. "daar kunnen we juist nu creatiever mee werken nu we niet aan de vaste tilesets vast zitten". Nieuwe plekken dus met `landschap.py` (vrije vorm, hoogtes, eigen blikvanger), niet met de rechthoekige `wereld.py`.
- **Alleen tonen wat past (Jordi, 22 dec: "het moet echt binnen de gba grenzen anders heeft het geen zin"):** altijd `proef7.py <map> <plek> rom` en het beeld uit die data sturen, nooit de losse tekening. Marge: metatiles ≤ 960.
- Metatiles besparen zonder dat je het ziet: grondtextuur alleen in hele lege cellen (`k.zuinig`), bomen alleen op effen grond (`bomen_`), padtextuur per 16 px. Dat scheelt ±35%. Te groot of te gevarieerd: opdelen in overlappende kaarten (`deel=[(y0,y1),..]`), niet versoberen.
- Verbonden kaarten met een eigen tileset kunnen niet naadloos: wisselen met een warp op het overlappende stuk.
- **Textuur is een eis (Jordi, 22 dec: "zijn die kleuren nou opeens super effen?", "texturen zijn wel echt belangrijk", "want definitie zorgt ervoor dat iets mooi eruit ziet"):** grond en paden nooit kaal maken om te besparen. Goedkoop: een patroon van 16×16 (één cel) in randcellen en cellen met een voorwerp kost geen extra metatiles; hele lege cellen krijgen de 32×32-versie (`grond()`, `aarde()` in `veld.py`).
- **Grote plek in delen:** wissel op een trap die in beide delen staat (pijl-warp op de middelste trede, trede erachter dicht); `nieuw7.py` zoekt die trap zelf en controleert de marge. `python3 nieuw7.py <uit.png> <plek>` tekent bereikbaar (groen), surfen (blauw), onbereikbaar (rood).
- **Nieuwe plaatsnaam in `sielo_regio.py`:** ook een `MAPSEC_` nodig in `region_map_sections.json` (tabel zit vrijwel vol: hernoem een ongebruikte), anders pas een fout bij het linken. Daarna altijd `debug_zone_warps.py`.
- **Surfen** kan alleen vanaf hoogte 3 (laagste niveau); water op een hoger vlak is dus decor. **Duiken tussen kaarten van ongelijke maat:** `MAP_SCRIPT_ON_DIVE_WARP` met `getplayerxy` en `setdivewarp` per strook (`dive=` in `sielo_regio.py`).
- `testrom.py` en `bouwtest` geven ook "klaar" als `make` faalt: eerst de foutregels lezen, anders test je de oude ROM.
- **Onderwatermist** (`FogHorizontal_Main`) telt licht op en was gemaakt voor donkere bodems; op een lichte zeebodem spoelt hij de textuur weg. Staat nu op (1, 15). Een kaart met weer dus altijd één keer in de emulator naast het beeld leggen.
- **Een ander kaartdeel "alvast zien" (La Caltura, 24 dec):** de speler ziet maar 5 cellen omhoog en 4 omlaag; zet het lokkertje dus vlak op de rand boven of onder de klif en controleer met een uitsnede van 240×160 vanaf een cel waar je kunt staan (`SCH` in `lacaltura.py`).
- **Bergen als Emerald (La Caltura r2, 24 dec):** hoogtes als contouren over de volle kaartbreedte (`S['hf']`), zijwanden bij een verticale rand (`S['zij']` + `klif()` in `lacaltura.py`), nooit een leeg rotsvlak naast het speelgebied; lucht alleen boven de bovenrand van een top. Huizen op wensplekken laten snappen naar vrije plekken op verschillende y (`zoekplek`), paden met een lichte boog (`zoek`).
- **Gescheiden kaartdelen:** `S['verbod']` voorkomt dat de padzoeker zelf een trap maakt tussen delen die alleen met de kabelkar verbonden zijn.
- **Hoenn-kaarten bekijken:** de clone is ondiep; haal alleen de commit vóór `1279c04da` op (`git fetch --depth 1 --filter=blob:none`, in een aparte map) en render layout + tileset.
- **Deuren (Jordi, 24 dec):** een deur moet een echte, symmetrische opening zijn (geen ramenraster), midden op één cel, met een pad van drie cellen breed tot onder de drempel (`markt.py` → `huisdeur`/`ingang`, `S['erf']` in `landschap.py`). De oude deuren zitten nog in de andere plekken.
- **Paden (Jordi, 24 dec):** een egale klinkerband leest niet als pad; aangestampte aarde in een andere kleur dan de grond, met rafelrand; bestrating alleen op pleinen.
- **Veel spullen binnen het budget:** de echte grens is 1024 losse 8×8-tegels; boven ±1650 getekende tegels verkleuren kleine spullen zichtbaar. Wat hielp: strepen en waar op 8/16 px, grote gebouwen spiegelen (`spiegel()`), één set donkere randen en grijzen (`GELIJK`), padranden per cel in plaats van vloeiend, kabels recht of 1:4/1:8, dezelfde grondcel onder objecten (`effen_grond`), patronen met periode 8 of 16 (nooit 7).
- **Drukke kaart indelen:** eerst grote gebouwen, dan looproutes en deurstroken reserveren, dan pas losse spullen (`plan()` in `lacaltura.py`); de indeling los controleren kost 1 s, een render ruim een minuut.
- **Vol zetten zonder over de tegelgrens te gaan (25 dec):** weinig soorten, veel herhaling. Een spul dat helemaal op open grond staat kost na de eerste keer bijna niets; half over een padrand, wand, gras of ander spul kost elke keer losse tegels. Dus ook de hoogte meetellen bij het plaatsen (`vrijl()`), losse stenen erachter weghalen (`weg()`), en in een drukke kaart alleen soorten herhalen die er al staan (`MID`). Tellen welke cellen maar één keer voorkomen (map.bin) laat zien waar het budget zit.
- **Te veel soorten = verkleuring:** de 13 paletten raken eerder vol dan de tegels; dan worden rode bloemen of parasols groen/oranje.
- **Zet na het opruimen van losse stenen de botsing van geplaatste spullen opnieuw**, en geef brede ronde spullen (fontein) hun volle diepte: anders staat er iemand in het water.
- **Gebouwen (Jordi, 25 dec: "net iets te rechthoekig en saai", "mogen wat meer karakter hebben", "passend bij de omgeving en bij la paz architectuur bijv"):** geen dozen; elk type een eigen omtrek (aanbouw, buitentrap, oven, getrapte top) en een voet van de rots van de omgeving (`rotsvoet`). Bouwstenen in `tools/concept/kaarten/huizen.py`.
- **Deuren zijn dicht en gaan open:** één cel breed, vier standen (`stand` 0–3), zoals `src/field_door.c` ze verwacht. Laten zien met `deurfilm.py` (gif in speltempo en vertraagd), eerst `lacaltura.py` draaien.
- **Tegels samenvoegen sturen:** `gba.BESCHERM` houdt een tegel helemaal vast, maar te veel ervan verschuift de vlekken naar rotsen en vlaggen; voor hele gebouwen `gba.ZACHT` (merk `'zacht'`, gewicht 5) gebruiken. Dakpannen en muurpatronen op 8 px, scheve randen in stappen van 2 px per 16.
- **Kijkhoek opnieuw fout gedaan (Jordi, 25 dec: "je hebt ze nu vooraanzicht gebouwd"):** lees de regels hierboven over frontaal vóór elk nieuw gebouw. Maat: dak of terras minstens zo hoog als de muur, muur ±28 px per verdieping; `schild()`, `vloer()`, `lessenaar()` in `huizen.py`, gevels via `centers2.gevel()`.
- **Deur en opening uit één masker:** `deur()`/`kozijn()` in `huizen.py` gebruiken dezelfde boog; een rechte deur in een boog past nooit. Controle: bij een dichte deur mag geen donkere binnenkant zichtbaar zijn.
- **Losse plaatjes op een kaartbeeld eerst naar de paletten van die kaart omzetten** (`omzet()` in `deurfilm.py`), anders lijkt de kleur af te wijken.
- **Grenzen van een bergkaart (Jordi, 25 dec):** geen lucht achter een gebergte; Emerald sluit af met bergruggen achter elkaar (Mt. Pyre, Mt. Chimney) en lucht hooguit in een hoek boven de top. Zie `hf()` en `grens()` in `lacaltura.py`: rotsen in wisselende breedte (geen rechte rij) en zonder losse schaduw, dat scheelt ±35 metatiles.
- **Plaatsnamen (25 dec):** ongebruikte MAPSEC's in `region_map_sections.json` hebben geen naam meer (nummer en plek blijven, vanwege saves). Een nieuwe plek: naam invullen bij een vrij MAPSEC, en op de regiokaart in `region_map_layout.h` zetten.
- **Gyms (26 dec):** alle gebouwen in `tools/concept/kaarten/gyms.py`; het gedeelde motief zit alleen in `gympoort()`, dus een wijziging daar geldt voor alle acht. Een typeteken op 16 px leest pas goed als pixelplaatje (`tek()`), niet uit losse vormen.
- **Hengels (30 dec):** Old Rod op Altiplano Trail (Hoogvlakte), Good Rod bij de rode lagune, Super Rod bij Alto Bay (Hoog meer); de twee laatste via `HENGELS` in `sielo_inhoud.py` (een bestaande npc geeft een item als je het nog niet hebt).
- **Alleen een tekst of script wijzigen:** zet het in de generator en schrijf dezelfde uitvoer in `data/maps/<Plek>/scripts.inc`; de hele wereld opnieuw maken duurt lang en verandert andere tegelsets.
- **`sielo_wereld.py` overschrijft met de hand verbeterde teksten** in `data/maps/Laguneroute/scripts.inc` en `data/maps/Havenstad/scripts.inc`: na het draaien `git diff data/maps/*/scripts.inc` bekijken en terugzetten.
- **Plaatsnamen (25 dec):** ongebruikte MAPSEC's in `region_map_sections.json` hebben geen naam meer (nummer en plek blijven, vanwege saves). Een nieuwe plek: naam invullen bij een vrij MAPSEC, en op de regiokaart zetten via `PLEK` in `tools/grounded/regiokaart_rom.py` (die schrijft `region_map_layout.h`; niet met de hand).
- **Regiokaart, kleuren (26 dec):** v5 is veel lichter dan die van Hoenn; op de kaart in de game gelden de tabellen `TINT` en `ROUTE`. Oranje en geel nooit donkerder maken door zwart bij te mengen: dat wordt bruin ("bijna poep achtig", Jordi); feller maken in plaats van donkerder. De gloed in de Pokédex telde kaart en gloed op tot boven 16/16 en bleekte uit: samen altijd 16 houden, en een kleur kiezen die op de kaart niet voorkomt.
- **Regiokaart (26 dec):** max. 256 tegels zonder spiegelen (affine, 8bpp); dezelfde tegels werken voor de Pokédex. Vensters rechtsboven dekken de Galápagos af (Town Map: titel nu linksboven). De icoontegels voor `regiokaart*.py` staan in `tools/concept/hoenn_regiokaart/`. Een scherm dat vanuit het teamscherm opent moet zelf `Menu_LoadStdPalAt` doen, anders donkere tekstvakken.
- **Daken en zeilen hebben altijd een nok plus een lichte en een donkere zijkant** (Jordi, 26 dec: "te 2d"): `schild()` en `stro()` in `huizen.py`, `tent()` in `markt.py`. Een rechthoek met strepen leest als een plat vlak.
- **Wat hoger is dan één cel moet minstens een halve cel over de cel erachter vallen**, anders lijkt de speler erop te staan. Schermbeelden: figuren onder de bovenlaag plakken (`poppen(..., boven)`), zoals de game doet.
- **Kabels boven alles:** op die cellen gaat het gebouw naar de onderste laag en de kabel naar de laag over de speler (`leg()` in `lacaltura.py`).
- **Oranje vlekken in grijze rots** komen van tegels samenvoegen op licht alleen; `gba.TINT=.8` laat kleurverschil meetellen (standaard uit).
- **Items en mensen altijd als echte sprite uit de game** (`graphics/object_events/`), nooit zelf tekenen of in de tegels zetten.
- **Hoog gras niet op cellen met klifpixels** (`grasveld()` in `lacaltura.py`, masker `k.rots`). Links en rechts spiegelen (`spiegel`) halveert de tegels van grote gebouwen.
- **Alle assets elke ronde samen met een agent keuren, vóór Jordi iets ziet (Jordi, 26 dec: "controleer alle assets daarop vanaf nu samen met een agent"):** `python3 assets_vel.py <map met kaal_*.png> <uitmap>` maakt een vel met elk voorwerp links zoals getekend en rechts zoals op de kaart; de agent toetst op onaf, 2D, vlek en overlap, ook op de hele kaarten. Herhalen tot er geen zware punten meer zijn.
- **Blind keuren (Jordi, 27 dec: "het moet allemaal goed zijn, niet 80%"):** geef de agent alleen de kaartbeelden, geen uitleg of code, en vraag per voorwerp: wat is dit binnen een seconde, hoort het hier, past de stijl. De keuring van La Caltura r8 vroeg alleen of iets netjes was en miste daardoor alles wat Jordi noemde.
- **Nooit strooien:** aankleding die een script willekeurig verspreidt leest als rommel. Elk voorwerp een reden: bloemen langs een gevel, was en moestuin naast een huis, lantaarns langs een pad, vlag bij een station (`plan()` en `aankleden()` in `lacaltura.py`).
- **Marktwaar:** één soort per kraam, vast aan de zeilkleur, en een vorm met een herkenbare omtrek (losse vruchten in een mand, fles met kurk, geslepen steen). Ronde of ovale vormen met een kern lezen als ei, avocado of pot.
- **Rotsblokken als grens:** kleine keien in rijen of kegels lezen als opgestapelde kogels; grote blokken met af en toe een kleine ernaast niet. Bloemen nooit vlak boven een lantaarn (leest als bloempot op een paal). Dor hoog gras: grondkleur tussen de sprieten, anders een tapijt met harde rand.
- **Geen vlekjes (Jordi, 26 dec: "alles wat je gebruitk moet wel netjes zijn, dus geen vlekjes"):** "PAST" zegt niets over netheid. Kijk naar `samengevoegd` (moet ±0 zijn) en `VLEKKEN` (tegels met zichtbaar andere kleuren) in de uitvoer; te veel = soorten schrappen of tekeningen op het raster van 8 px zetten, nooit laten samenvoegen in voorwerpen (`bewaak()`).
- **Vaste paletten vooraf (`kleurset.py`)** in plaats van ze laten zoeken: elk zeil en elke muur heeft dezelfde opbouw, dus dezelfde vorm in een andere kleur kost geen tegels. Waar twee kleurgroepen in één tegel botsen: `kleurset.pertegel()`.
- **Smalle, hoge of gestapelde spullen als 3D-vorm (Jordi, 30 dec, over cactus en steenstapel: "zijn 2d, perspectief klopt niet"):** `beeldhouw.py` met `fijn=True` geeft ronde toppen, licht en contour vanzelf (`hoogland.py`, ±32 px breed gaat goed); altijd met slagschaduw (`'rond'`), anders zweeft het. Breder getekend dan de dichte cellen: `o.dx=-8`.
- **Volume in kleine spullen:** elk voorwerp een bovenkant (licht) én een voorkant (donkerder), rondom een rand, waar óp een blad in plaats van erin geschilderd. Strepen op een puntdak lopen op alle vlakken naar de punt; horizontale banen op de zijkant maken er een doos van. Groen fruit niet op groen gras.
- **Kabels:** beginnen aan de zijkant van een mast op een eigen balk; de grond onder een kabel vrijhouden van spullen (`bez` in `plan()`), en een muur onder een kabel houdt zijn eigen kleuren (`s.onder`).
- **Grote gebouwen (26 dec):** teken ze als vorm met `ruimtelijk.py` (`Toneel`: doos, cilinder, bol, kabel); licht, schaduw en contour kloppen dan vanzelf. Ronde vormen in de diepte ±0,55 platter. Controleer dat geen pixel de rand van het canvas raakt (afgekapt) en vergelijk een Pokémon als gebouw steeds naast een echte foto: van voren, en alleen het hoofd werkt beter dan het hele lijf.
- **`spel.py` altijd rechtstreeks naar de map schrijven waaruit `sielo_wereld.py` leest:** elke plek heeft ook een submap met tegels; alleen de losse bestanden kopiëren geeft een verhaspelde kaart in de game.
- **Tegels op?** Eerst minder huistypen (en die in de stijl van het grote gebouw), dan pas versiering schrappen (Jordi: de gym gaat voor).
- **Pokémon in een idee of puzzel (26 dec):** eerst `include/config/species_enabled.h` nakijken; Gulpin zit bijvoorbeeld niet in de dex.
- **Grote ronde of organische gebouwen (26 dec):** bouw ze als 3D-volumes met `beeldhouw.py` (sdf, kijkhoek van Emerald, vaste tinten per materiaal) in plaats van plat te tekenen; kijkhoek, schaduw en contour kloppen dan vanzelf. Gezichten, patronen en kleine lijnen daarna per pixel erop. Alle zestien samen kosten ±7 s: meerdere tegelijk met `xargs -P4`.
- **Bovenvlak en voorkant van een sokkel of trede altijd een tint laten verschillen** (`plint()`, `trede()`), anders lijkt een beeld op de achterrand te staan.
- **Gebouw naar een Pokémon:** alleen als de voorkant echt af te leiden is uit sprite en model (Jordi, 26 dec); anders eerst een vooraanzicht.

## Grote natuurkaarten (Canopia (Kruinwoud), 26 dec)
- **Een kaart met eigen tegels kost ±53 KB, geen 5–15** (dat was Ungrounded, met gedeelde tegels). Begroting: `docs/concept/RUIMTEBEGROTING.md`, meten met `tools/grounded/ruimte.py`.
- **Twee lagen die precies boven elkaar liggen:** even grote kaarten, elk gat is een warp naar dezelfde cel eronder. Reken op de kaartdata na dat de losse delen beneden niet verbonden zijn, anders is het gat geen geheim.
- **Kleuren die bewegen (`gba.LEEFKLEUR`)** moeten uniek zijn: lijken ze op een gewone kleur, dan voegt de paletreductie ze samen of gaat iets anders meebewegen.
- **Bruine of groene vlekken in grote kruinen** komen van het samenvoegen van tegels: meer proeven (`PROEF`) en een gewicht op die tegels (`ZACHT`) lost het op.
- **Een uitzicht moet op het scherm passen:** 15×10 tegels. Wat verder dan 5 rijen boven de speler ligt, ziet hij niet; laat hem erheen lopen (landtong).
- **Beloningen controleren op bereikbaarheid zonder Surf**, tenzij Surf de bedoeling is.
- **Pokémon op de kaart:** eigen soorten hebben meestal nog geen overworldsprite en tonen dan de pop; eerst in het spel bekijken.
- **Trainernummers:** sinds 27 dec 926 vrij; `sielo_wereld.py` houdt bestaande nummers vast en deelt vrije uit van hoog naar laag.
- **Regiokaart zoals Hoenn:** alleen steden en dorpen een icoon, wegen als doorlopende banen, geen eigen tekens; elke weg wordt getekend (Jordi, 27 dec); houd een vakje groen tussen twee banen, anders worden ze één oranje vlak.
- **Nieuwe plek op de regiokaart:** rij in `PLEK` van `tools/grounded/regiokaart_rom.py`, dan dat script draaien.
- **Puzzelzalen (26 dec):** teken elke stand van de zaal onder elkaar en compileer ze samen (`gymzaal.py`); de verschillen worden vanzelf `setmetatile`-lijsten. Laat een zoeker over alle standen bewijzen dat je nooit vastloopt, en speel de gevonden oplossing na in de emulator (`zaaltest.py`). Verandert er iets buiten beeld, laat de camera er dan eerst heen gaan.

## Dungeons met een puzzel (26 dec)
- **Jordi over de eerste versie:** "maak alles ook onregelmatiger, elk 'eilandje' heeft dezelfde grootte". Geef elk eiland een eigen maat en vorm, leg ze niet op rijen en kolommen, en zet er losse brokken tussen. Een brug heeft alleen een gedeelde rij of kolom nodig, niet hetzelfde midden.
- **Eerst de oplosser, dan de kaart:** loop alle standen af en eis dat het doel vanuit elke stand haalbaar blijft. Van de eerste ontwerpen liepen er drie vast; dat zie je niet op een plaatje.
- **Basis + alt-tekeningen in één tegelset** kost per dungeon ±25 KB extra en maakt bruggen, poorten en karren zonder losse tegelcode.
- **Een wand eet de onderste twee rijen vloer erboven op** ('rots'-buiten): controleer uitgangen aan de zijkant op de echte botsing (Meltwater Cave (Gletsjergrot) had een uitgang half in de muur).
- **Mensen niet binnen 6 cellen van een grotmond** (zit in `sielo_wereld.py`), anders springt een trainer je bij elke uitgang op de nek.
- **Licht en schemer (26 dec):** teken alles in volle kleur op zes paletten en maak daar zes donkere van; een donkere tegel is dezelfde tegel met een ander palet. Textuur periodiek en voorwerpen op 8 px uitlijnen scheelde ±700 tegels. Laat de controle ook eisen dat elk bord, elke bel en elke doorgang bereikbaar blijft na het versieren (`dakraam.py`).
- **Vlekjes voorkomen (26 dec):** ze ontstaan vooral doordat bijna gelijke tinten per tegel in een ander palet vallen. Maak die tinten eerst in de hele kaart gelijk en verdeel daarna de paletten (`gymzaal.py` doet dit nu zelf). Losse stippen op de vloer, zoals confetti, lezen als vlekjes. Iets wat je in het donker moet vinden, hoort in het heldere palet. Controle: `python3 -B zaal_vel.py <zaal> <uitmap>`.
- **Verse worktree:** eerst `make`, dan pas `sielo_wereld.py`; anders valt `vindplaatsen.py` om.
- **Puzzels met een klok (26 dec):** reken niet alleen de banen door maar ook de echte cellen: het lopen op het plateau maakte van 32 stappen er 152; een andere beginstand bracht het op 40 (`planeten.py`). Zwart nooit als laatste kleur in een vast palet: `gba.py` ziet dat als opvulling.

## Interieurs (27 dec)
- **Niet hetzelfde voorwerp in elke kamer** (één plant stond in drie kamers): geef elke plek een eigen versie (spar, kleipot, vaandel).
- **Gebogen of schuine staven met `buis()` tekenen** (één omlijning voor de hele lijn, `huizen_binnen.py`); losse segmenten wissen elkaars rand en worden rafelig.
- **Interieurs meten vóór kijken:** `kamercheck.py` op 0 (poppetjes, overlap, kleedranden, onbereikbare cellen). Keurders en ik misten samen 126 fouten die een pixelmeting in 2 seconden vindt.
- **Voorwerpen in kamers: eerst `docs/concept/kaarten/ASSET_EISEN.md`.** `assetkeur.py` keurt elk voorwerp, `kamercheck.py` de plaatsing. Met de hand frontaal getekende meubels werden elke ronde afgekeurd; `meubels.py` in één keer goed op de meeste punten.
- **Lijnen horen ook binnen een meubel** (Jordi: "Te overdreven 'zacht'"): om elk onderdeel en op de vouw, in de kleur van de buitenrand. Een opruimfilter voor losse pixels gumt schuine lijnen uit: lijnen altijd overslaan.
- **Een uitzondering in `k.mag` zo smal mogelijk:** "zuster mag" verborg dat de machine over haar gezicht werd getekend.
- **Poké Balls, pc, kaart en Pokémon bestaan al in de game:** eerst daar zoeken, dan pas tekenen.
- **Meubels als volume door één camera (`volume.py`)**, niet los tekenen: dan kan de kijkhoek niet verschillen. Ronde stapels (rok op paspop) lezen als vaas; schuin gedraaide dingen worden onleesbaar: recht van voren zetten.
- **Een berekende dichte cel kan een onbereikbaar gebied verbergen:** onbereikbare lege cellen altijd als fout melden.
- **Niet zelf een symbool verzinnen:** Pokémon-wagen of vaandel = het hoofd uit de echte sprite (`sunflorahoofd()`).
- **Tussen twee voorwerpen minstens 1 px vloer of een duidelijke overlap**; omlijningen die elkaar net raken lopen in elkaar over.
- **Ontwerp een ruimte, vul geen kamer (ronde 3):** losse nette Game Freak-meubels in een lege doos bleven "super saai en simplistisch" (Jordi). Begin met één groot blikvangerstuk, een wand van 48 px met eigen bouwkunst en een vloer die bij de plek hoort.
- **Leg er altijd het Emerald-origineel naast en tel wat erin staat** (Center: pc, balie, geneesmachine, zithoek); minder dan het origineel is een achteruitgang.
- **Controleer het teruggelezen GBA-beeld:** wat achter een figuur staat maar in dezelfde cel als de balie valt, dekt hem af; losse Pokémon als figuur in plaats van als tegels (scheelt paletten).
- **Begin bij Game Freak, niet bij een leeg canvas:** zelfgebouwde meubels gaven elk een eigen kijkhoek en lijn ("lo fi, perspectief klopt niet", Jordi). `echt.py` knipt echte meubels uit de tilesets; `st(naam, h='rood')` zet ze om naar de kleuren van de kamer. Eigen stukken alleen als het niet bestaat, en in dezelfde regels (leiblauwe lijn, groot bovenvlak, smalle voorkant).
- **Vloer weghalen per pixel vergelijken met een lege tegel op dezelfde plek**, en stoppen bij de lijnkleur; op kleur alleen lekt het door open randen. Daarna `sluit()` voor gaten in de rand. Delen met de kleur van de vloer (hoofdeinde van een bed) in `VAST`.
- **Kleuren:** twee of drie hoofdkleuren per kamer, vloer met weinig contrast, kleden met een licht veld. Een kleed is een rechthoek; een ovaal klopt niet in deze hoek.
- **Niets half op een kleed**, een oven of kast tegen de wand, een zitbank met de voorkant naar de kamer, en een muur die de kamer in steekt krijgt een zijkant.
- **Balie:** maximaal 9 px blad boven 17 px voorkant, anders zie je alleen het kapje van de zuster.
- **Vergelijk altijd met echte bladen naast je eigen werk** vóór Jordi het ziet; de vorige ronde is alleen op losse fouten gekeurd, niet op stijl.
- **Een driekwart-sprite op een sokkel is geen standbeeld (Jordi, 26 dec: "niet frontaal"):** beelden als volumes recht van voren bouwen (`pokegebouwen2.py`).
- **Groot gebouw uit de toon? Leg het op een bestaande kaart naast een gym (`pokegebouwen_r2vel.py`).** Wat het verschil maakte: stoep eronder, deur van één cel met kozijn, ramen in het oppervlak (`Vlak`), `beeld(..., fijn=True)` en een tint per plaat (`perplaat`). Tel daarna de paletten: elke extra kleurreeks telt.
- **Onderdeel van een Pokémon op een beeld: pixels van het model overnemen, niet uit buizen en bollen bouwen.** Claydols armen werden zo een staaf met een knop ("lijken bijna penissen", Jordi, 27 dec). Toets elk los silhouet ook op ware grootte op foute associaties.
- **Mos op het 3D-oppervlak leggen** (`mos` in `pokegebouwen.py`: normaal omhoog, binnen een deel), niet vanaf de buitenrand van het silhouet; bovenkanten van smalle wangen overslaan, die lezen als zijkant.

- **Kamers bouw je met `tools/concept/kaarten/binnen.py`** (plattegrond in tekst + meubels als volume); eerst `binnen_r1.py <map> snel` voor de indeling, dan pas omzetten. Uitleg: `docs/concept/kaarten/interieur/README.md`.
- **Bol en smal leest als een ei:** manden, tonnen en stoelen uit volumes waren onherkenbaar; met de hand op pixelmaat getekend (deksel met rand, zitting breder dan de rug) wel goed.
- **Brede spullen naast een zijmuur** schuiven vanzelf 4 px de kamer in; hoge spullen (weefgetouw) blijven onder de 38 px, anders steken ze door de muurrand.
- **Wie achter een balie staat** heeft een ondiepe balie (9 px) nodig en een cel in `k.achter`, anders staat die persoon erop of verdwijnt eronder.

- **Overlap meten op getekende pixels** (`overlap()` in `planeten.py`, `lont.py`, `stoet.py`, `dakraam.py`): elk voorwerp tegen elk ander en tegen muurranden, in alle standen, en laten stoppen. Geef geen uitzondering "hoort bij elkaar" zonder te kijken: zo glipten de zandkegels over hun bak erdoor.
- **Een kale kegel, bol of rechthoek is nog geen ding** (Jordi: "pure driehoeken aan zand"): materiaal, onregelmatige rand, licht- en schaduwkant.
- **Puzzelonderdelen en versiering mogen niet op elkaar lijken**: vloertekens plat, touwkasten hoog, versiering zonder kleur van de puzzel.
- **Kleuren gelijktrekken (`eenpalet`) nooit op kleuren die bewegen of een eigen palet hebben**; de vlekkencontrole ziet die fout niet, want de "getekende" versie heeft hem ook.

## Dungeons met verdiepingen (27 dec)
- **Een dungeon heeft meerdere verdiepingen (Jordi: "dat is bijna altijd in pokemon dungeons")**; laat de puzzel over de verdiepingen heen lopen.
- **Ladders** liggen op beide verdiepingen op ongeveer dezelfde plek (hooguit een paar cellen verschil), anders klopt de grot niet.
- **Kaartgrens:** (breedte+15)*(hoogte+14) ≤ 10240; bij 64 breed passen drie verdiepingen van ±32 rijen met 8 rijen leegte ertussen.
- **Uitgang zo breed als de gang:** controleer dat de warpcellen precies onder de begaanbare cellen liggen; in Mirror Cave (IJsgrot) lagen ze één cel ernaast.
- **Nieuw dorp tussen twee plekken (27 dec):** blokje in `wereld.py` (of eigen kaart in `spel.py`/`nieuw7.py`), regel in `sielo_regio.py` met `v` aan beide kanten aanpassen, MAPSEC (oude ongebruikte hernoemen), Fly in `region_map.c` + `FLAG_VISITED_*`, vak in `regiokaart_rom.py` + `PLACES` in `regiokaart5.py`, regel in `plekken.txt`. Met de hand gemaakte kaarten (`hand=True`) hebben geen itemplekken: geef items via `geef`.
- **Na `sielo_wereld.py` met een verse werkmap** veranderen tegelsets van plekken die je niet aanraakte (paletten net anders verdeeld): zet hun `data/tilesets/sielo/<plek>` én `data/layouts/<Plek>` terug met `git checkout`.
- **Huizen: hooguit 127 per kaartgroep:** dorpen staan in `gMapGroup_SieloDorpen` (`DORPEN` in `sielo_wereld.py`).
- **Test-ROM zonder gevechten:** `WE_FLAG_NO_ENCOUNTER` en `OW_FLAG_NO_TRAINER_SEE` allebei op `FLAG_UNUSED_0x1AF`; `intro.bin` maken met `python3.11`.

## Routes met een eigen vorm (27 dec, vergelijking met Hoenn)
- **Hak een vorm uit een dichte massa** (rots, bos, mist) in plaats van bomen te strooien op een open veld; nooit een klif van rand tot rand en geen dikke boomrand om elke kaart.
- **Meet elke nieuwe route** met `kaartmeting.py` en `tools/concept/kaarten/schetsen/mijd.py`: bocht 1,0, geen verplicht gras, geen verplicht trainerzicht en maat ±75×62 tegelijk = weer dezelfde bak. Sommige routes mogen wel kort en leeg zijn; lang en leeg niet.
- **Eerst een schets in cellen met controle op vastzitten** (`schetsen/kit.py`), dan pas tegels.
- **Leg items waar iets opvalt of in beeld achter een hindernis**, niet zo ver mogelijk van het pad.
- **Geen vast recept per plek** (vondst + beloning + uitzicht + uitgang): dat maakt juist alles gelijk.

## Lessen uit de grote keuring (27 dec, `docs/concept/kaarten/keuring_27dec/`)
- **Na elke nieuwe kaart `keurbeelden.py` draaien en de uitsneden bekijken:** de fouten zaten vooral in wat na het tekenen gebeurt (rand door `zoom()`, laag kwijt in `verruim()`, paletten samengevoegd), niet in de tekening zelf.
- **Een pad of straat die tot de rand doorloopt moet een uitgang hebben**; anders eindigt hij op een onzichtbare muur (Aguarriba (Watervalstad), Mercanoa (Rivierdorp)).
- **Meer dan 13 paletten vragen geeft vlekken:** meten met `keur_vlekken.py`; onder 0,1% zichtbaar anders is goed.
- **Figuren en items niet achter kronen, kramen of kliffen zetten:** de keurbeelden tonen ze op hun echte plek.
- **Keuring met agents:** altijd een tweede agent laten tegenlezen die zelf uitsneden maakt; ongeveer één op de vijf bevindingen werd afgezwakt.
- **Te veel tegels? Samenvoegen op wat je het minst ziet** (`wegkiezen` in `gba.py`, kleurverschil telt mee via `TINT`), niet op volgorde: dat gaf losse kleurblokjes in gebouwen. Iconen als de Poké Ball met `bescherm` buiten schot houden.
- **Een schaduw van een klif of brug valt nooit op water** (`veld.py leg()`).
- **Dicht bos aan de rand moet in het bomenraster van de kaart vallen** (pariteit in `zoom()`), anders zie je een naad.
- **`strooi()` kan een doorgang van één cel breed afsluiten:** na het tekenen de vakken achter elke deur vergelijken met `rondreis.py`; huizen waar een struik voor stond waren al weken onbereikbaar.
- **Items horen aan het eind van een doodlopend pad** (`doodlopend()` in `bouwer.py`).
- **Volgorde naar de ROM:** `spel.py` per groep (vier tegelijk) → `sielo_wereld.py` → `tools/grounded/debug_zone_warps.py`; op een verse checkout eerst een keer `make`, anders valt `vindplaatsen.py` om.
- **Rondreis over de hele wereld:** drie of vier emulators tegelijk met elk een eigen beginkaart, en `VAR_SIELO_STARTER`, `VAR_SIELO_PAS` en `VAR_SIELO_JUNGLE` op 1, anders houden de verhaalpoorten je tegen. "GEEN WEG" in een grot is de puzzel; die test je met `dungeontest.py`.
- **Alleen gyms gewijzigd en toch `sielo_wereld.py` nodig:** eerst alle plekken vers tekenen in een lege werkmap (`spel.py` per plek, vier tegelijk, ±2 min). Dan verandert alleen de gym; een oude werkmap zet oude buitenkaarten terug.
- **Een puzzel moet laten zien wat reageert:** staat iets hoger dan het pad, laat er dan iets van op het pad hangen (De Lont: touwtjes), en geef elk onderdeel een tekst op A.
- **Kleur die verspringt door te weinig paletten:** tegels met die kleur zwaarder laten wegen in `palet_zoeken` (`keren`), zoals het rood van de Poké Ball in `dakraam.py`.
- **Losse spullen in dezelfde kijkhoek als de gebouwen (Jordi, 30 dec: "teveel 2d plaatjes"):** groot bovenvlak, smalle voorkant, schaduw op de grond (ook op plaveisel: `KEI` in `k.ramps`). Rond = banen of ribbels naar één punt bovenop. Kraamwaar staat op een tafelblad waar je op kijkt. Begin bij de tegels van Slateport en Route 109; voorbeelden in `spullen10.py`.
- **Kabelbanen:** bocht via een mast opzij van de rechte lijn (`tussen()`), niet over huizen of vreemde masten; cabineklem precies op één kabel; de twee kabels een veelvoud van 8 px uit elkaar, dan delen ze tegels.

- **Paden minstens 3 rijen van de kaartrand laten afbuigen:** de laatste twee rijen worden in de marge herhaald, dus een padhoek daar geeft losse hoektegels.
- **Dorpen worden vanzelf aangekleed** vanaf zes gebouwen (`dorp.py`; thema via `dorp=` in `wereld.py`). Zit een kaart al vol tegels, neem `krap` of `sober`, anders gaan het embleem van het Center en de letters van de Mart kapot (`zout.sielo_embleem` beschermt ze).
- **`rondreis.py` meldt "FOUT" bij een uitgang waar je dwars overheen kunt lopen** (Rio de Saudade (Strandstad) naar zee): de tester glijdt erlangs. Eerst met losse stappen naar de uitgang lopen voor je de kaart aanpast.

- **Eén voorwerp, één kijkhoek:** bij samengestelde dingen (parasol met tafel en krukjes) elk rond vlak even plat maken. `parasol.py` zet 3D-vormen met één hoek `s` op het scherm; dat kan ook voor andere ronde dingen.
- **Buitenspullen in de hoek van Emerald (Jordi, 30 dec: "dat doet pokemon altijd erg goed"):** leg er altijd een echt voorbeeld naast (parasol Route 109, tafel en stoelen in `House1`). Je kijkt ín een krat, bak of kar: groot bovenvlak, voorkant 4 tot 6 pixels. Een kruk krijgt een effen, platte zitting; een glansplek met verloop maakt er een bal van.
- **Tekening vervangen zonder de kaart te verschuiven:** houd maat én `DING`-hoogte gelijk in `dorp.py`; één rij hoger en het script zoekt overal andere plekken. Vergelijk daarna de botsing van oud en nieuw.
- **Verse container:** `sielo_wereld.py` stopt halverwege (vindplaatsen) als er nog nooit gebouwd is; eerst `make -j4`, dan opnieuw draaien. `spoortunnel` en `ijsgrot` geven ook zonder wijziging een klein verschil: die terugzetten met `git checkout`.

## Berghelling en mijn als één geheel (30 dec, `nevado.py`, `spoortunnel()`)
- **Eén geheel in plaats van tunnels:** teken bij een berg de randen van de plateaus als lijnen over de hele breedte (`hf`), en bij een grot één grote gedeelde ruimte (de put) waar alle zalen aan liggen. Pas daarna paden en spullen.
- **Alleen omlaag:** `landschap.glijbaan()` legt een baan losse aarde in een wand van drie rijen; de rand moet er recht zijn. Omhoog blijkt in de emulator echt niet te kunnen.
- **Wandtegels besparen:** `vastrots=True` plus treden op even kolommen (stenen herhalen per twee cellen): 1396 -> ±1020 metatiles. Een trede nooit hoger dan de wand, anders valt er een gat in de wand.
- **Diepte:** effen bijna zwart en een wand die in drie stappen donkerder wordt. Een patroon van ovalen las als water.
- **Voorwerpen in een grot** automatisch op de dichtstbijzijnde plek met vloer erboven en eronder zetten (`spullen_`), anders staan ze half op een rand.
- **`sielo_wereld.py`:** trainer met `dict(kijk='UP',zicht=4)` achteraan = vaste kijkrichting; `verborgen=[...]` = verborgen items (plekken in `S['verborgen']` of `Dungeon(verborgen=)`); npc met `cry='WOOLOO'` = Pokémon met roep. Dubbele trainernamen geven nu een duidelijke fout.
- **A in de emulator** minstens 6 frames vasthouden bij een voorwerp of verborgen item, anders mist hij.
- **Is een puzzel zwaar genoeg? Meet het (Jordi, 30 dec: "dat je echt ff moet puzzelen"):** laat een domme speler (willekeurig, of altijd wat het meeste opent) spelen en tel zijn keuzes; komt hij er vanzelf, dan is het geen puzzel. In De Planeten won je op elk moment door bij elke pijl te springen.
- **Gymtrainers:** `h['trainer'](...)` in `gymzaal_*`; zicht 1 vanuit een nis of vaste plek, zodat ze nooit de puzzel dichtzetten. Vul in de emulatortest elke beurt de HP aan (`gBattleMons`), anders verliest de testmon soms en lijkt de gym stuk. Geef hem een move die niemand in het team immuun is.
- **Figuren in decor zijn altijd echte Pokémon uit onze game (Jordi, 30 dec: "generieke insecten in een pokemon game kan niet"):** ook op schilden en borden.
- **Waar de speler op staat, hoort in de vloerlaag** (ladders): anders valt het over hem heen.
- **Na een merge kunnen twee trainers hetzelfde nummer hebben:** `sielo_wereld.py` geeft de tweede vanzelf een nieuw.
- **Vlekkerig komt vooral van te veel kleine details** (Jordi, 30 dec: "veel te vlekkerig"): minder en grotere vormen, tintvlakken van minstens 6 pixels, banden als vlak in plaats van als dunne ring. Binnenlijnen niet mee uitgummen. Een patroon (draden, nerven) pas na het opschonen tekenen.
- **Pokémon als figuur op decor (praalwagen, toneel): overworldsprite als object, geen frontsprite in de tegels** (Jordi, 30 dec). Zet hoogte 4 in de cel van de vloer zelf (een object neemt de hoogte van zijn cel over; met 3 knipt de bovenlaag de kop of staart af) en controleer dat op een echt screenshot. Kijk eerst of de sprite van voren leesbaar is; anders opzij zetten.
- **Een bol moet op het scherm een cirkel zijn:** voet en beugel mogen er niets van afhappen of overheen lopen; leg een beugel in het beeldvlak net achter de bol en tel hoogte en breedte in pixels na (Jordi, 30 dec: "de wereldbol is ook niet rond").
- **Gymzaal in volume omzetten (Ice, 30 dec):** voorwerpen in een eigen `<gym>_volume.py` met dezelfde voetmaat als de oude, dan blijven puzzel, botsing en C-code gelijk. Kleine dingen (tot 16 px): twee of drie grote delen, geen hengsels of dunne latten. Een figuur ín ijs: onderlijf blauwer mengen, donkerder ijs rondom en glans over het lijf, nooit over het gezicht. Een slee van 14 px leest als stoel; een kist op glijders wel.
- **Personage is ineens een Ninja Boy met roze haar:** zijn sprite zit alleen in de FireRed-versie. Na nieuwe personages `python3 tools/grounded/maptools/sprite_bestaat.py` (na make); ontbreekt er een, dan in de vier `!IS_FRLG`-blokken van `src/data/object_events/` zetten.
- **IJs (Jordi, 30 dec: "B is met afstand het beste, maar beetje variatie in de vorm nog"):** scheve brok met grote vlakken en witte ribben, zoals de Freeze-animatie (`ice_cube_0.png`), geen doosje met donkere binnenlijnen. Eén bouwvorm, per stuk andere hoekpunten (`BROK` in `ontdooiers_ijs.py`), licht altijd links. Barsten lopen door het ijs, niet door de figuur. Deelt een groep figuren een palet: verdeling zoeken en vastleggen (`GROEP`), anders verschiet een huidskleur.
- **Kaartding dat ook sprite wordt (mijnkar): één bron.** Jordi, 30 dec: "de kar verandert helemaal als je erin zit opeens". `mijnspul.kar()` levert de tegels én `graphics/fu_dungeons/kar.png` (`python3 mijnspul.py rom`). In iets zitten = twee sprites: het geheel achter de speler, de voorwand ervoor, en de speler een paar pixels omhoog. Volgen via de callback van de sprite, niet vanuit een task: dan loopt hij een frame achter.
- **Mijnspullen:** `mijnspul.py` (volume, zelfde camera als de meubels); voorkant een tint donkerder met `voor_`. Een ladder omhoog hoort tegen de wand (eerste vloercel eronder), niet op een los rotsblok. Wissel: het ongebruikte spoor ligt er donker onder.
- **Plaatsnamen in de chat:** altijd de naam uit `docs/concept/LOCATIENAMEN.md` (Switi Moksi City, niet Smeltkroes; Malos Aires, niet Havenstad); de codenaam alleen in code. Jordi (30 dec): "smeltkroes heet sowieso niet meer zo".
- **Stad die geen dorp is (Switi Moksi City, 30 dec):** bestrating tot aan de gevels en gras alleen als park; huizen op een halve cel ertussen in verspringende rijen. Grote gebouwen spiegelen halveert hun tegels. Een stad die niet in één kaart past, splitsen op breed water met een brug: minstens vijf rijen water aan elke kant van de grens.
- **Stad naar een echte plek (Switi Moksi City ronde 2, 30 dec):** begin bij wat iemand ter plekke herkent (straatbeeld, vervoer, markt, oever) en laat een blinde keurder raden welke stad het is. Huizen per cultuur verschillen in vorm, materiaal én kleur; alleen andere daken lijkt "vrij vergelijkbaar". Een symbool zonder functie (reuzenpan) oogt gek: geef het een gebruik.
- **Tegels sparen zonder iets te missen:** palmen, struiken en bomen op gaaf gras of steen zetten, niet over een rand; bijna gelijke kleuren van verschillende gebouwen gelijk maken (`tint` in `switimoksi2.py`); boten en bussen als los figuur. Onderdelen één voor één weglaten en de tegels tellen wijst de dure aan.
- **Elke ronde in een eigen map bewaren**, zodat de vorige ronde naast de nieuwe kan staan; tussenversies hoeven niet op een vel (Jordi, 30 dec).
- **Boten (Jordi, 30 dec: "lijken links afgekapt"):** beide boorden en de onderkant moeten in één punt samenkomen; een rechte verticale streep aan het eind leest als afgesneden (`romp()` in `switi_geb3.py`).
- **Schilddak met diepte:** de nok moet op het scherm hoger komen dan de achterste goot, anders is de omtrek een rechthoek en lijkt het dak plat uitgevouwen.
- **Vuur hoort onder de pan (Jordi, 30 dec: "vuur dat voor de pan komt is ook gek"):** in een stookgat, met de pan erbovenop.
- **Bladerdek hergebruiken:** dezelfde boomkroon op het 8-pixelraster plaatsen kost bijna geen tegels; strepen van een zeil recht en 8 breed houden, schuine strepen kosten er ±50.
- **Spoor waar een trein op komt (31 dec):** 24 px breed (`station.spoor`), niet de 16 px van `zout.rails_h`: onder een wagon van 80 px oogt dat als een lint. Perron aan de onderkant, vijf rijen boven het spoor vrij.
- **Perronvloer:** vierkante platen met rechte voegen; verspringende voegen lezen als een bakstenen muur.
- **Leesbaar bord dat zelf op de kaart staat:** `k.borden+=[...]` in de `na`-functie en `bordtekst` in `sielo_regio.py`.
- **Voorwerpen op een volle kaart:** gebruik `HOUT`, `IJZER` en `ROEST` uit `veld.py` en die inkt (`station.beeld`); eigen tinten kosten paletten, en dan kleurt een achterwand opeens als de vloer.
- **Dorp met een eigen vorm (31 dec, `dorpvorm.py`, `dorpen2.py`):** begin bij één beeld dat uit de plek zelf komt (kopje koffie, sterrenbeeld, kaap) en beschrijf de hoogte per cel in een `hf(W,H)`; daarna pas huizen en paden.
- **De buitenste 8 kolommen en 6 rijen zijn dicht (camera):** een huis met de deur daar is onbereikbaar, terwijl `spel.py` hem goedkeurt. Alleen de looptest (`rondreis.py`) vond dat.
- **Spullen nooit op de cel naast een klif, voor een uitgang of op grond waar je niet komt** (`kliprand`, `uit`, `los` in `dorpvorm.inrichten`); dingen in zee krijgen een schuimrand en alleen waar rondom water is (`boven`).
- **`sh()` geeft ja/nee terug:** hoogtes vergelijken met `np.roll`, anders blijft alles boven hoogte 1 kaal.
- **Hooguit ±100 warps per kaart:** warpnummers 126 en 127 zijn van de engine; brede uitgangen zijn afgekapt op 45 cellen (`gang`).
- **Iets onder water laten zien:** het gewone gebouw in twee kleuren van het water zetten (verzonken stad van Alto Bay); losse streepjes herkende de blinde keurder niet.
- **Kijk bij een bekend gebouw eerst hoe Emerald het doet** (render de echte kaart, lees het effect in `src/field_effect.c`): wat alleen tijdens een animatie bestaat, zoals de ballen in de geneesmachine, hoort niet vast in de kamer. "Te 2D" los je op met ronde en bolle vormen, niet met meer details.
- **Lijn van precies 1 pixel (31 dec):** `rand()` uit `switi_natuur4.py` in plaats van `c.outline()`; die tekent om onderdelen met een eigen rand nog een lijn. Bladerkroon: weinig grote bossen (`dome`), geen losse blaadjes.
- **Dak in één rechte lijn van nok naar goot** (`dakvorm`), daaronder goot, schaduw op de muur, plint en stoep. Een knik naar verticaal leest als afgeknipt.
- **Keuren in de wereld:** een nieuw voorwerp eerst met `switi_proef4.scene` in een stukje echte kaart met schaduw en speler zetten; los op wit zie je zweven niet.
- **Verkoper achter de toonbank** = echte sprite één cel erachter. Markthal: palen tot op de grond, anders hangt het dak.
- **Grondtextuur spaarzaam:** textuur komt alleen in lege cellen; een drukke textuur wordt daardoor een zichtbaar rechthoekig blok.
- **Kier van opzij (31 dec):** een smalle doorgang in een muurtje van boven naar beneden leest pas als doorgang als de muur erboven eindigt met zijn gewone bakstenen voorkant en eronder weer met een nette rand begint. Alleen een donkere strook leek een tegelfout.
- **Voorwerpen achter een laag muurtje:** 8 pixels omhoog zetten, zodat de voet zichtbaar blijft; tussen twee muurtjes past alleen iets van 24 pixels hoog (lage kuip in plaats van vat).
- **Puzzel met een meeloper testen:** de regels ook in de tester zetten en willekeurige handelingen laten doen (`veelvraattest.py wild`), na elke stap stand, objecten en botsing vergelijken. Een kaart met poorten moet de tester uit het geheugen lezen, niet uit `map.bin`.
- **Alleen herstellen wat hij noemt (Switi Moksi City ronde 5, 31 dec):** "afgeknipt" of "net niet het juiste perspectief" is geen opdracht om te herbouwen; pas het bestaande gebouw aan. Een goedgekeurd voorwerp (parasol van La Caltura) nooit opnieuw tekenen: vorm en omlijning kopiëren, alleen de kleuren wisselen.
- **Dak met volume:** achtervlak, nok binnen het dak, hoekkepers, voorvlak en dikke rand (`kap` in `switi_bouw5.py`); de muur moet zo hoog zijn dat ramen en deur onder de dakrand passen.
- **Bladerkroon zonder vlekken:** bollen van achter naar voren, naad van één toon ertussen, eilandjes onder ±30 pixels opvullen (`kroon` in `switi_natuur5.py`). Een vast blaadjespatroon over het hele vlak wordt een ruitjespatroon.
- **Verkeerde pixels door samenvoegen:** bekijk `vlek_*.png` en de tekening naast het resultaat; deuren in `gba.BESCHERM`, gebouwen die in kleur verschillen in `gba.ZACHT`, en een gebouw met te veel kleurreeksen terugbrengen naar die van de kaart.
- **Poetsronde op bevroren voorwerpen (Switi Moksi City ronde 6, 31 dec):** bewaar elk voorwerp als PNG en leg er een laag overheen die alleen herkleurt, met een controle op het silhouet (`switi_poets6.py`). Een plat gebouw krijgt diepte door de wand onder dakrand, balkon en in de bovenkant van het raam één kleurstap donkerder te maken (`donker`); een koepel krijgt drie egale tonen (`bol`).
- **Verkleurde pixels komen vaak van bijna gelijke kleuren:** trek die per kaart gelijk (`GELIJK`) vóór je tegels gaat beschermen; dat scheelde zichtbare fouten; de noordkaart houdt zeven tegels met tien of meer afwijkende pixels.
- **Gladstrijken met de meest voorkomende buurkleur** alleen tussen licht en middentoon; over de naden heen verdwijnen de bladerbossen.
- **Kaart in een ander weer zonder nieuwe tekeningen:** zelfde plek nog eens in `G7` zetten en in `naleg` de kleuren vervangen (`verf()` in `wolkenzones.py`). Nieuwe kaarten in `sielo_regio.py` achteraan zetten, anders verschuiven alle kaartnummers in bestaande saves.
- **Niet zelf een extra kaart of zone verzinnen (Jordi, 31 dec: "lijkt me teveel van het goede"):** bouw wat hij beschrijft; een eigen toevoeging eerst in gewone woorden voorstellen, niet met een zelfbedachte naam.
- **Voertuigen als één vorm tekenen (Jordi, 31 dec, over de bus: "duidelijk wat vakken aan elkaar geplakt ipv een geheeld"):** eerst één omtrek met ronde hoeken en een schuine neus, daarbinnen kleurvlakken zonder zwarte rand; alleen ramen, wielen en bagage krijgen een lijn. Een streep of raamband die over alles doorloopt bindt het geheel.
- **Losse figuren hebben één palet van 15 kleuren:** tel ze vóór je een bus of boot toont.
- **Voorwerp in de wereld laten passen (Jordi, 31 dec, over de bus):** neem de tinten en het glas van de huizen ernaast, en leg de schaduw van iets dat stilstaat in de kaart zelf, zodat de stenen erdoor lopen.
- **Deurrecept (La Caltura, goedgekeurd; `DEUR` in `switi_poets6.py`):** donkere rand rondom ook onderaan, lichte linkerkant, donkere naden, twee dwarslatten, klink van 1x3 binnen één tegel van 8, kozijn met licht en schaduw, drempel breder dan de deur. Dubbele deuren spiegelen scheelt tegels.
- **Verkleurt een detail ondanks `BESCHERM`?** Dan past de kleur niet in het palet van die tegel: kies een kleur die er al in zit (witte klink op een blauwe deur). Meer verlies op gebouwen door nieuwe tegels: hele gebouwen `ZACHT` (`GEBZ`, 3 werkte het best).
