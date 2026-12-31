# Gevechtsachtergronden

**Jordi (27 dec):** "Ik wil de achtergronden in fights leuker, mooier en dynamischer maken, wat kunnen we allemaal doen en hoeveel zou het kosten qua geheugen"; daarna: "probeer maar een aantal dingen". Eerder (22 dec): "wil ik zeker doen, gebaseerd ook op onze maps"; over beweging: "leuk zolang het niet teveel afleidt".

## Elke plek een eigen beeld (Jordi, 30 dec)
"Het is vet om de achtergronden zoveel mogelijk uniek te maken, indien we daar de ruimte voor hebbne uiteraard". En over de jungle: "jungle prima, maar je benoemt nu 3 jungles die wel anders zijn toch? of is dat juist dezelfde look".
- **Ruimte:** een achtergrond kost gemeten 4 tot 7 KB in de ROM. Zelfs 50 stuks is ±0,3 MB.
- **Stand:** Liana Drop, Astrazonas en Canopia (Kruinwoud) delen nog een beeld, en Helado Heights en Dientes Blancos (Sneeuwtoppen) ook. De goedgekeurde jungle blijft voor een van de drie; de andere twee krijgen een eigen beeld. Alle andere plekken hebben nog Emerald.
- **Volgende stap (Claude):** schetsen per plek, gebaseerd op onze eigen kaarten, op vellen naast elkaar; pas na Jordi's oordeel in de ROM.

## Ronde 6 (30 dec): zestien nieuwe plekken als schets, wacht op Jordi
**Jordi:** "Nice, dan wil ik echt ontzettend veel backgrounds. Pokemon games draaien om de battles en romhacks die dat dynamisch doen worden vaak zeer goed ontvangen"; "Ja en maak een appje die ik in mijn zijscherm kan zien waar je ze verzamelt"; "waar ik dan ook feedback kan geven". De jungle met de waterval hoort bij Liana Drop (voorstel Claude, Jordi: "Nice").
- **Galerij met feedback:** https://claude.ai/artifact/HDDtJZpKDq1LVj41SDTJWy (bewegend, dag/avond/nacht, met Pokemon ervoor). Bron: `tools/grounded/achtergrond_app/` (`lijst.json` = plekken en versies, `klaarzetten.py` = uitvoer maken). Feedback lezen: verzameling `feedback` in de database van de galerij, per scene een document (oordeel goed/bijna/opnieuw + tekst). Een nieuwe versie krijgt een eigen scenenaam (`kruinwoud_2`) achteraan in `v`; oude versies blijven te zien.
- **Schetsen:** `gevechtsachtergronden/r6/` (`OPDRACHT.md` = de lat, `bouw.py <groep>`). Eerste zestien: bos, hoogte, droog, water, alle in de galerij.
- **Scenenaam en plek:** kruinwoud = Canopia, nevelwoud = Shady Woods, verdronkenwoud = Igapó Forest, sneeuwtoppen = Dientes Blancos, kleurenberg = Painted Mountains, waterval = Garganta Falls, hoogvlakte = Altiplano Trail, bergroute = Nevado Pass, meerroute = Orilla Walk.
- **Keuring (agent):** sterkste waterval, kloven, zeeroute; zwakste hoogvlakte (leest als Noord-Amerikaanse woestijn, lijkt op Pincho Road), meerroute (vijver, geen hoofdmotief) en sneeuwtoppen (den, rotsrand en platform komen samen bij x 95-120; wolkenzee wit op wit). Klein: verre bomen Shady Woods (Nevelwoud) afgekapt, kruinenzee Canopia leest als rots, sterstipjes in de daglucht, regenboog ook 's nachts, verre punt van de vlonder in Igapó Forest (Verdronken woud). Pas aanpassen na Jordi's oordeel.
- **Feedback Jordi (30 dec), Canopia, "bijna":** "Onderkant wolken is 1 rechte lijn, wolken misschien iets onregelmatiger, verder heel tof"; daarna: "check bij allemaal wat betreft de wolken". Acht scenes hebben een versie 2 waarin alleen de wolken anders zijn (`vrij()` in `gevechtsachtergronden.py`): Canopia, Salterra droog en nat, Igapó Forest, Dientes Blancos, Altiplano Trail, Marea Coast, Azul Strait. Salterra (droog en nat) staat met de nieuwe wolken in de ROM (Jordi: "nee bij salterra mogen de wolken ook veranderen"); de andere zes wachten op zijn oordeel.
- **Oordeel Jordi (30 dec, galerij):** goed = Canopia v2, Astrazonas, Shady Woods, Locro Lagoon, Azul Strait v2, Orilla Walk (gras rustiger, niets in de lucht), Salterra, Liana Drop, Helado Heights, Cosmic-gym. Bijna = Igapó Forest, Dientes Blancos, Altiplano Trail, Nevado Pass, Painted Mountains, Dulce Dunes, Pincho Road, Marea Coast, Garganta Falls. Opnieuw = Kloven. "qua concept is het alloemaal uitstekend, vooral detailwerk nog". Zijn letterlijke opmerkingen en de regels die daaruit volgen (tempo, deeltjes per plek, avondzon): `r6/OPDRACHT.md`, "Detailronde".
- **Nieuw in het gereedschap:** `s.zacht` (trage kleurkringen vloeien over) en `s.anders = {1: beeld, 2: beeld}` (eigen beeld voor avond of nacht, bijv. een lage zon; kost alleen de tegels die verschillen).
- **In de ROM (30 dec):** Canopia (v2), Astrazonas, Shady Woods (v2, met avondzon en maan), Locro Lagoon (v2), Orilla Walk (v2) en Azul Strait (v3, ook bij surfen): lijst `R6` in `gevechtsachtergronden.py`. In het gevecht bekeken: `r6/in_game.png`.
- **Ook in de ROM (30 dec, na de detailronde):** Pincho Road (v2), Cumbia Canyon (werktitel Kloven, v2), Dulce Dunes (v2), Marea Coast (v3) en Garganta Falls (v2): `r6/in_game_2.png`.
- **Oordeel Jordi op de rest (30 dec), derde ronde loopt:** Altiplano Trail "waterpoel verandert te snel van kleur, moet gewoon lichtejs op en neer bewegen"; Dientes Blancos "nu zit er een gat tussen de bewegende wolken en de berg, of alles bewegen of iets logisch daar neerzetten"; Painted Mountains (opnieuw) "berg in het midden is een vlek geworden, stenen zijn niet mooi, sowieso is deze hele achtergrond inconsistent, te vlekkerig"; Nevado Pass en Igapó Forest "bijna", zonder tekst (navragen).
- **Ook in de ROM (30 dec, derde ronde):** Altiplano Trail (v4) en Dientes Blancos (v5): `r6/in_game_3.png`.
- **Oordeel Jordi op de laatste drie (30 dec), vierde ronde loopt:** Painted Mountains v3 "veel problemen gefixed, maar nu de vloer nog (oa waar de pokemon op staan, maar ook ernaast) is te effen, plus de bergen lijken nu teveel los, patroon van rainbow is onrealistisch en de lijn sluit niet echt goed aan"; Nevado Pass v2 "bovenop de witte bergen zijn te effen en daardoor niet mooi"; Igapó Forest v3 "Water beweegt helemaal niet meer en de loopbrug is nog steeds niet mooi, beetje vlekkerig en niet consistent qua hout om de brug heen".
- **Vierde ronde, goedgekeurd (Jordi, 30 dec: "ontzettend goed") en in de ROM:** Painted Mountains v4 (doorlopende aardlagen, geen rand, getekende vloer; Jordi over de lijn: "ik bedoelde allebei, de strepen en de rand"), Nevado Pass v3 (sneeuwtoppen met vorm) en Igapó Forest v4 (golfjes, tempo 26; brug in het hout van de platforms).
  In het gevecht bekeken: `r6/in_game_4.png`. Een gevecht begint met openklappen, niet met schuiven: een naad op x 255/0 is dan niet te zien.

## Reeks 2 (30 dec): veertien van de zestien in de ROM
**Jordi:** "fantastisch, door naar de volgende batch". Keuze van Claude: dromerige werelden (Gnometopia, Hormiga Fields, Shroomville, Cloud Concourse; `r6/droom.py`), grotten (Cueva Club, Mirror Cave, Geyser Grotto, The Stargazer; `grot.py`), spannende plekken (Midnight Line, Blackout Bog, Outer Sielo, Station Unknown; `duister.py`) en gyms (Ground, Fire, Bug, Grass; `gym.py`).
- **Versie 1 afgekeurd (Jordi, 30 dec):** "het zijn telkens dezelfde fouten", "heel veel is 2d of vlekkerig, in alle backgrounds", "dat moet gewoon goed zijn vanaf nu, dat hoef ik niet te keuren". Sindsdien geldt "De poort" in `r6/OPDRACHT.md`: Claude keurt elke scene vergroot op volume, vlekken, gelijkheid en echte beweging; wat zakt gaat terug naar de tekenaar en komt niet in de galerij.
- **Oordeel Jordi op versie 2 (30 dec, galerij):** "Uitstekend, dit moet de standaard worden qua kwaliteit". Veertien goed en in de ROM. Bijna: Cueva Club ("De discobal is nog iets te veilig, lukt het om die echt disco te maken? Verder wel goed hoor, lichten mogen denk ik nog wat sneller") en Outer Sielo ("vet, uniek karakter. Mogelijk dat ik die in de toekomst nog wat bizarder wil hebben, maar tof die schaduw, ufo? Die planeet mag nog wat meer bewegen en de kristallen langzaam twinkelen, en misschien af en toe een shooting star oid"); versie 3 loopt.
- **Laatste Pokémon alleen bij de gymleider (Jordi, 30 dec):** "Alleen bij leader lijkt em wel tof". Herkend aan trainerklasse `Leader`; de leiders zelf staan nog niet in de trainerdata, dus tot dan slaat geen enkele zaal om.
- **Filmpjes (`s.film`, 30 dec):** een vak van 8x8-tegels wisselt echt van beeld (stoom, vlammen, bellen, een vallende druppel, wiegende bloemen). Maximaal 8 per scene, samen met de rest 512 tegels tegelijk: vanaf 512 staat de tilemap van het menu (met meer kwamen er zwarte blokken in beeld). Boven de 512 laadt de game filmtegels vanzelf pas als hun beeld aan de beurt is (`stock` in `src/fu_battle_bg.c`); `inpakken` controleert de grens. In de emulator getest. Een gym laadt nu bij de laatste Pokémon ook zijn eigen beeld (`map[1]`).
- **Vellen:** `r6/vel_droom.png`, `vel_grot.png`, `vel_duister.png`, `vel_gym.png`. Niet op onze kaart: de ronde poort in Mirror Cave en de bladplatforms in Hormiga Fields; uit andere zalen van het gymgebouw: mijnpoort (Ground), poort met trom (Bug), beek (Grass).
- **Kiezen in de game:** buiten en onder de grond per mapsec (`sSceneByMapsec`, met `water` als de scene ook op het water klopt), gyms per zaal (`sSceneByGym`, alleen bij trainers).
- **Daarna: alle plekken die nog geen eigen beeld hebben (Jordi, 31 dec: "nee doe maar alle achtergronden, niet alleen een reeks, gewoon door werken tot je alles af hebt wat je in gedachten hebt").** Nageteld tegen `sSceneByMapsec`: 34 plekken, in groepen per tekenaar (Hielo Viejo en Meltwater Cave zitten er sinds 31 dec in):

| Groep | Plekken |
|---|---|
| ijs en hoogte | Hielo Viejo, Meltwater Cave, Poncho Pass, Alto Bay |
| oud volk | Inti Trail, Silent Ruins, Las Ruincas, Temple of Change |
| steen en ruimte | Luna Seca, Mesa Perdida, Machu Pikachu, Placeholder Town |
| spoor en rivier | Riel Road, Rusty Rails, Corriente Walk, Mercanoa |
| kust | Tango Coast, Último Puerto, Puerto Siesta, Islas Curiosas |
| groen | Yerba Road, Malbeca, Chocolago, Copa Cabaña |
| rood en droog | Rocoto Road, San Picante, Terrazul, Buenas Tazas |
| steden | La Caltura, Malos Aires, Rio de Saudade, Switi Moksi City |
| water | onder water, Aguarriba |

**Daarna extra's.** Jordi (31 dec): "ja en ook nog extras"; "dingen die mogelijk nog op de planning staan, sommige in geebouwen waar mogelijk fights kunnen plaats vinden, specifieke voor de legendaries idd". De invulling hieronder is van Claude, uit de bestaande plannen:

| Groep | Beelden |
|---|---|
| legendaries | Mamallpa, Kunturay, Pumakay, Yakuray, Regiaqua, Regicosmo |
| op de planning | Salt Cave, donderwolken van Cloud Concourse, rijdende spooktrein, dood koraal in de diepzee, industriële facility (`DUNGEONS.md`, `IDEEEN_OPEN.md`) |
| Bleb Florp | eigen achtergrond (Jordi, 31 dec: "nog een bleb florp achtergrond ook, daar mag je helemaal los gaan"); hun ringenpatroon, dadaïstisch, zie `VERHAAL.md` en `sprites/dada_team/SPEC.md` |
| in gebouwen | binnen in de Temple of Change, cable station van La Caltura, een café of eetzaal, een gewone woonkamer, schuilplaats van La Banda, kantoor van de corporatie |

**Stand 31 dec:** alle 34 plekken en alle extra's zijn getekend en staan in de galerij; ze wachten op Jordi. Voor de legendaries ligt geen vindplaats vast: die plekken zijn voorstellen van Claude op basis van intro's en Pokédex-teksten. Ook de binnenruimtes, het dode koraal en de twee ideeën voor Bleb Florp zijn invulling van Claude. Bestanden: `gevechtsachtergronden/r6/g3_*.py` met `vel_g3_*.png`.

**Oordeel Jordi (31 dec), letterlijk.** "zit weer veel tussen wat erg vlekkerig is he"; "art direction is goed alleen uitwerkin niet altijd"; "ze worden namelijk van boven tot onder steeds minder goed voor mijn gevoel"; "toffe ideeën, vooral die rijdende trein, dat soort dingen maken de game uniek. Ik zou zeggen, ga voorlopig alleen fixen waarvan je zeker weet dat het zo in de game gaat. Ik denk dat we nog veel mappen moeten aanpassen en dat ik nog wel mijn sausje over wat locaties heen wil doen om het nog unieker te maken, bijv islas curiosas, temple of change, pokemon league etc etc"; "tekenwerk rustiger betekent niet vlekkeriger he".
Dus: een achtergrond van reeks 3 wordt pas afgemaakt als de kaart van die plek klaar is. Nu wel (akkoord Jordi): Dragon Pulse blauw, Hielo Viejo en Meltwater Cave in de game, en de spooktrein en onder water opnieuw getekend (`g4_trein.py`, `g4_water.py`). Onder water (versie 2) is door Jordi goedgekeurd en zit in de ROM en de sim, voor alle duikplekken (`MAP_TYPE_UNDERWATER`). De spooktrein (versie 2) staat in de galerij; die gaat pas de game in als Jordi een plek kiest.

| Plek | Oordeel | Jordi, letterlijk |
|---|---|---|
| Hielo Viejo, Meltwater Cave | goed, **in de ROM en de sim (31 dec)** | |
| Temple of Change | goed, maar hij wil de plek nog aanpassen: wacht | |
| Silent Ruins | bijna, wacht op de kaart | "de boog in het midden en de ruine daar zijn nog niet perfect, maar laat deze maar even, want ik denk dat ik de map en gebouwen hier flink wil aanpassen" |
| Las Ruincas | bijna, wacht op de kaart | "Gebouw achter is nog niet mooi, maar laat maar even voor nu want deze stad is nog niet klaar" |
| Inti Trail | opnieuw | "gebouw in midden, rotsen links, boom links, toren rechts zijn nog niet mooi" |
| Poncho Pass | bijna | "rotsen in midden zijn niet mooi" |
| Alto Bay | opnieuw | "vlekkerig weer, andere stijl dan we hadden goedgekeurd, zie je zelfs in het hout terug" |
| Machu Pikachu (League) | bijna, wacht op de kaart | "Misschien leuk om er een ancient Pikachu beeld aan toe te voegen, maar kunnen we aan Gemini vragen" |
| Luna Seca | bijna | "De radar rechts is tof, maar net te vlekkerig en niet het juiste perspectief. Barst in de rots is ook niet helemaal af en de maan is niet rond" |
| Placeholder Town | bijna, wacht op de kaart | "is nu meer puzzel city dan glitch city, maar laat voor nu maar, want die stad moeten we nog ontwerpen" |
| Mesa Perdida | bijna | "te vlekkerig" |
| Riel Road | bijna | "toren klopt niet helemaal met de rest" |
| Rusty Rails | bijna | "geinig om misschien eens in de zoveel karts een Wagogogon te laten langsrijden, verder is het erg vlekkerig, de tonnen, lampen etc, ook de brug zelf" |
| de rest | bekeken, niet per stuk beoordeeld | |

Los daarvan: Cueva Club en Outer Sielo (versie 3) wachten op Jordi, en de gyms horen bij `GYM_FINALES.md`.

## Ronde 5 (30 dec): Salterra als echte zoutvlakte, in de ROM
**Jordi:** "Salterra lijkt meer op een ijszee dan echt een zoutvlakte? Het is óf die zoutformaties, of hetzelfde met water erin, dit is zoutvlakken in het water, waardoor het ijs lijkt, noorderlicht prima, zolang het beweegt is dat goed". Over de nieuwe versies: "ja salterra veel beter nu, deze mogen elkaar afwisselen, gebaseerd op seizoenen zoals irl"; "ja maar de seizoenen mogen in game sneller lopen dan irl"; "aangezien eimand meestal niet een jaar lang een run doet".
- **Twee versies** (`r5/vel_salterra.png`, in de game: `r5/in_game.png`): droge zoutkorst met ribbels tot aan de horizon, en dezelfde korst met een laagje water waarin de bergen spiegelen.
- **Seizoenen (elke dag een maand: besloten door Jordi, 30 dec; de rest invulling Claude):** elke dag op de klok van de speler is een maand, een jaar duurt 12 dagen. Water van december tot en met april, zoals bij Uyuni: 5 dagen nat, 7 dagen droog. Dag 1 van een nieuw spel is januari, dus nat. Aanpassen: `SIELO_DAYS_PER_YEAR` in `src/grounded_forms.c` (geldt voor de hele game) en `IsSalterraWet` in `src/fu_battle_bg.c`.
- **Noorderlicht Helado Heights:** blijft zoals het in de ROM zit (het beweegt).

## Ronde 4 (30 dec): waterval in de ROM, lucht wacht op Jordi
- **Waterval:** Jordi koos "Breed water, nieuwe poel": het brede gordijn van 27 dec met de poel, het schuim en de kringen van 28 dec. De rots loopt nu door tot in het water en de poel staat los van de cirkel. In de ROM, gevecht en evolutie. Beeld en film: `gevechtsachtergronden/r4/`.
- **Voorstel lucht (niet in de ROM):** `r4/vel_salterra.png` (ronde wolken in plaats van platte strepen; advies: doen) en `r4/vel_helado.png` (gebogen noorderlicht; de keurder en Claude vinden de huidige versie beter; advies: niet doen). Maken: `r4/luchtproef.py`.

## Ronde 3: stijlproef (28 dec): ronde 2 blijft de basis
**Oordeel Jordi (30 dec):** "de silhouetten vind ik niet zo mooi. Ik dnek dat ik nu toch het meest de game tot de limiet vind pushen gek genoeg. Daar zijn de bergen grootser, de bomen het mooist (al is C ook prima) en is de waterval het meest indrukwekkend." ("nu" = het vakje NU, ronde 2.) Dus: ronde 2 blijft, A valt af, C "ook prima" voor de bomen. Nog open uit zijn eerdere oordeel: te rechte lijnen in de lucht en te geometrische vormen.

**Twee watervallen:** het vel toonde de versie van 27 dec; in de game staat sinds 28 dec de versie uit het gesprek "Minder Emerald" (gevecht en evolutie delen een tekening). Naast elkaar: `r3_stijl/waterval_oud_nieuw.png`. Uitkomst: ronde 4.

**Jordi over ronde 2:** "de ideeën zijn goed, maar de graphics zijn nog niet allemaal even consistent, het lijkt soms een niet gedefinieerd genoeg als je snapt wat ik zeg, plus soms te rechte lijnen in de lucht, of teveel geometrische vormen"; "beetje vlekkerig, bijv de boom"; "ja de boom zelf is vlekkerig he als vorm bedoel ik"; "de manier waarop die getekend is bedoel ik vooral"; "maar het is een artstijl keuze"; "die ik niet zoals pokemon vind".

Dezelfde jungle en sneeuwberg in drie tekenstijlen uit echte Pokémon-games (`gevechtsachtergronden/r3_stijl/`, `stijlproef.py`; vel_jungle.png en vel_sneeuw.png). Alleen beelden, niet in de ROM:
- **A silhouetten:** het landschap uit de intro van Emerald; weinig tinten, geen omlijning.
- **B omlijnde trossen:** de bomen van de kaarten; bladtrossen, omlijnde bergen en dennen.
- **C blad voor blad:** de jungle uit de intro van Emerald; losse bladeren met een nerf.

Oorzaak van het vlekkerige in ronde 2: vormen uit ruis (`puffs`, `relief`). In de proef is elke vorm gezet; de lucht heeft golvende overgangen in plaats van een verloop per beeldlijn. Na Jordi's keuze krijgen alle vier de scenes die stijl; de effecten (spiegeling, lichtbundels, noorderlicht, dag en nacht) blijven.

## Ronde 2 (27 dec): opnieuw getekend, op de grens van de GBA, in de ROM, wacht op Jordi
**Jordi:** "Zorg ervoor dat de graphics consistent zijn, dat er geen dingen overlappen en dat de speler echt een wauw gevoel erbij krijgt, gba limieten moeten we gaan opzoeken wat er grafisch allemaal mogelijk is".
Beelden en film: `gevechtsachtergronden/r2/` (ronde 1 ter vergelijking in `r1/`). Ontwerp en effecten zijn van Claude.

| Scene | Waar | Wat je ziet |
|---|---|---|
| **Salterra** | Zoutvlakte, buiten | de vlakte onder een laag water: vulkanen, wolken en sterren spiegelen, de spiegel rimpelt, wolken en spiegeling drijven samen voorbij, zoutkorrels in de wind |
| **Jungle** | Jungleafdaling, Astrazonas (buiten), Canopia | doorzichtige lichtbundels door het bladerdak, vallend water, stromende poel, vallende blaadjes, 's nachts maanlicht en vuurvliegjes |
| **Helado Heights** | Sneeuwbergen, Dientes Blancos | golvend noorderlicht ('s nachts; overdag een wolkensluier), sneeuw, de tegenstander spiegelt in het ijs |
| **Kosmos** | trainers binnen de gebouwen van Astrazonas (dus de Cosmic-gym) | sterrennevel boven een planeet, lampen die rond het glazen platform lopen, spiegeling in het glas; bij de laatste Pokémon van de gymleider kleurt alles van blauw naar rood |

**Vaste regels, zodat alles bij elkaar hoort:** horizon op lijn 48; licht van linksboven; platforms met dezelfde vorm, dikte en schaduw; lucht en grond zijn een kleurverloop, geen strepen; niets staat half achter of voor een platform.

Buitenscenes hebben dag, avond en nacht. Alle scenes kleuren langzaam mee met het weer. De schaduw onder zwevers krijgt de kleur van de grond.

**Niet veranderd:** grotten zonder eigen scene, water, onderwater, legendaries en alle andere plekken houden de achtergrond van Emerald. Moves als Nature Power kijken nog steeds naar de ondergrond, niet naar het beeld. In de battle sim krijgt elk gevecht willekeurig een van alle scenes of de gewone achtergrond.

## Wat de GBA kan, en wat we gebruiken
| Mogelijkheid | Grens | Nu |
|---|---|---|
| Kleuren in de achtergrond | 16 paletten van 15; in een gevecht zijn 2, 3, 4 en 7 van ons, plus 15 voor de ankers | 60 vaste kleuren + 1 kleur die per beeldlijn verandert (echt verloop) |
| Tegels | 512 van 8×8 tegelijk | 310 tot 508 per scene, plus filmtegels die per beeld worden geladen |
| Iets veranderen per beeldlijn (HBlank) | ±270 klokslagen per lijn | kleur, scroll en doorzichtigheid; gemeten: altijd op tijd klaar |
| Doorzichtigheid | één menging tegelijk, gedeeld met moves | bundels en spiegeling; wijkt vanzelf voor een move |
| Sprites | 128, 32 KB tegels | 5 tot 14 extra, 64 bytes tot 2 KB |
| Rekentijd | 60 beeldjes per seconde | gemeten in enkel- en dubbelgevecht: geen beeldje gemist |
| **Nog niet gebruikt** | een extra laag (BG1/BG2 zijn leeg tussen moves), draaien en schalen van sprites | mist of wolken vóór de Pokémon langs, een draaiende planeet, een camerabeweging bij de start |

**Kosten:** zie de changelog; ±5 à 6 KB per scene.

## Ronde 1 (27 dec)
Zelfde vier plekken met zes vaste luchtkleuren, schuivende wolken, water, sneeuw en de kleuromslag. Vervangen door ronde 2; beelden in `gevechtsachtergronden/r1/`.

## Techniek
- Beeld: `tools/grounded/gevechtsachtergronden.py` (±2 s, met voorbeeldmap als argument). Code: `src/fu_battle_bg.c`. Tabel van plek naar scene: `sSceneByMapsec` daar.
- **Nieuwe scene:** functie in het script, naam in `SCENES`, regel in `enum FuBattleBg` (zelfde volgorde) en in `sSceneByMapsec`.
- Elke kleur heeft drie waarden (dag, avond, nacht). Kleur `L` is het verloop: ankers (`helling`) per beeldlijn, max 15, geen twee op dezelfde lijn.
- "Vervangen pixels" in de uitvoer moet laag zijn, anders ontstaan er blokjes. `s.paletten` legt paletten vast.
- **Spiegel zonder extra tegels:** teken de onderkant als omgekeerde bovenkant met eigen kleuren in dezelfde volgorde; de tegels worden dan gedeeld.
- **Banden** (`banden`): lijn, snelheid, rimpeling. Wat boven een bewegende band uitsteekt, breekt; houd wolken binnen hun band.
- **Kleurkring** (`kring`): water, lampen, noorderlicht.
- HBlank-routine in IWRAM, elk beeldje opnieuw aangezet in de VBlank en op lijn 112 weer uit; `FuBattleBg_End` ruimt op na het gevecht. De scanline-DMA blijft van de moves.
- Fades van moves werken op de ankers, dus het verloop doet vanzelf mee; daarvoor bevat het palettenmasker van moves 4, 7 en 15 (`GetBattlePalettesMask`).
- Een move of terrein met een eigen achtergrond zet de scene stil; daarna wordt hij opnieuw getekend. Glitch City gebruikt de gewone achtergrond.
- Testen: zet `gFuBattleBgForce` in het geheugen op het nummer van de scene, vóór het gevecht begint.

## Waterval in de jungle, ronde 2 (28 dec)
Jordi: "de waterval kan beter, vooral hoe het water in de poel valt is niet realistisch". Nu: strengen die naar beneden toe versnellen, een kolkende schuimrand waar het water inslaat, kringen die vanaf die plek over rustig, donkerder water naar buiten lopen, en losse vlokken schuim. De evolutie gebruikt dezelfde achtergronden en houdt ze in beweging (`FuBattleBg_UpdateSceneOnly`).
