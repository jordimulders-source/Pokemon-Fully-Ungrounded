# Wereldplan: minder lineair, grotere jungle

**Opdracht van Jordi (26 dec, letterlijk):** "Het is tijd om de map minder lineair te maken, optionele routes, plekken waar je wat moeite moet doen om een goede TM te vinden, of zeldzame pokemon, of andere dingen, puzzels, we moeten de game origineel maken". "Het jungle gebied mag daarnaast massiever, we hebben heel veel woestijn en dingen, maar amper jungle, dat klopt niet. Het moet in het algemeen echt leuk zijn om in de game te exploreren". "en je wordt daarvoor beloond met prachtige natuur ook, we moeten de limieten opzoeken qua mapping van wat de gba aan kan".

**Alles hieronder is een voorstel van Claude; Jordi heeft er nog niets van gekozen.** Uitzondering: de dungeonideeën met een nummer staan in `DUNGEONS.md` en zag Jordi al zitten (22 okt). Alle nieuwe plekken hebben een werktitel. Kaart: `regiokaart6_namen.png` (`tools/concept/regiokaart6.py`). Ruimte: `RUIMTEBEGROTING.md`.

**Regiokaart (Jordi, 27 dec):** "onderaan d emap zijn de iconen wat druk, kunnen we daar iets mee? Die gele vlakken vooral, dat was op de Hoenn map niet toch?" Klopt: Hoenn heeft 16 iconen, alleen steden en dorpen, en geen aparte tekens voor optionele wegen. Eerste vier versies: `regiokaart6_versies.png`. Daarop Jordi: "elke weg moet getekend worden, ik heb wel het gevoel dat we nu dorpjes en minder grote steden missen, of zijn die er uberhaupt nog niet? dan moeten er meer komen". Verwerkt in `regiokaart6_namen.png` (r3): alle wegen getekend, 21 steden en dorpen, grotten en natuurplekken alleen een naam. De ligging wacht op Jordi; de kaart in de game (v5) heeft nog wel een icoon per plek.

## Wat er verandert in cijfers
| | Nu in de ROM | Voorstel |
|---|---|---|
| Plekken (zonder binnenruimtes) | 65 | 76 |
| Verbindingen | 80 | 106 |
| Lussen (een andere weg terug) | 16 | 31 |
| Doodlopende plekken | 9 | 6 |

Gemeten op de echte kaartdata (onderaan `regiokaart6.py`). De gymvolgorde blijft zoals besloten; alleen de weg ertussen wordt vrijer.

## Vier afspraken voor elke optionele plek
**Voorstel (27 dec): loslaten.** Volgens het onderzoek in `kaarten/vergelijking/README.md` is dit juist een recept waardoor plekken op elkaar gaan lijken. Wacht op Jordi.

1. **Een eigen vondst.** Eén ding dat je nergens anders in de game doet. Geen gang met een Poké Ball aan het eind.
2. **Een beloning en een uitzicht.** Een TM, zeldzame Pokémon of iets anders, én een stuk natuur waar het beste van de tegels en paletten in zit.
3. **Een andere uitgang.** Je komt ergens anders uit dan je binnenkwam, of er gaat een kortere weg open.
4. **Een hint vooraf, niet overal.** Soms zie je de plek al liggen, soms vertelt iemand erover, soms vind je hem alleen door te zoeken (Jordi: "niet op elke route").

## Dorpen en kleinere steden
Jordi heeft gelijk: ze waren er bijna niet. Sinds het besluit van 9 dec waren alleen de gymsteden steden; daarnaast bestond alleen Puerto Siesta (Haven). Hoenn heeft 16 steden en dorpen, Sielo nu 11 (La Caltura, acht gymsteden, Machu Pikachu (League), Puerto Siesta). Voorstel: tien erbij. Elk dorp krijgt iets dat je nergens anders vindt. Welke beloning, diensten en namen: open, alles hieronder is een voorstel met werktitels.

| Dorp | Nu | Waar het om draait | Basis |
|---|---|---|---|
| **Malbeca (Wijnvallei)** | kaart met 4 huizen | wijngaarden, gaucho's | bestaande kaart uitbreiden |
| **Chocolago (Meren)** | kaart met 3 huizen | berghutten aan het water, vissen | bestaande kaart uitbreiden |
| **Alto Bay (Hoog meer)** | kaart met 4 huizen | dorp op drijvende eilanden | bestaande kaart uitbreiden |
| **Islas Curiosas (Galápagos)** | kaart met 2 huizen | onderzoekers, zeldzame Pokémon | bestaande kaart uitbreiden |
| **Terrazul (Kloofdorp)** (tussen Cumbia Canyon (Kloven) en Malbeca) | nieuw | huizen op terrassen in de kloofwand | nieuw (de terrassenstad is al Las Ruincas) |
| **Garganta Falls (Waterval)** | kaart zonder huizen | stadje rond de enorme waterval | testkaart `proto3/watervalstad` |
| **Copa Cabaña (Oerwouddorp)** | nieuw | dorp in de bomen, hangbruggen naar de kruinen | paalwoningen `proto2/paalwoning_r3` |
| **Buenas Tazas (Koffiedorp)** (in Shady Woods (Nevelwoud)) | route | koffieterrassen en gekleurde huizen in de mist | nieuw |
| **Mercanoa (Rivierdorp)** | nieuw | markt op boten; begin van de tocht over de rivier | testkaart `proto3/paaldorp` |
| **Último Puerto (Vissersdorp)** | nieuw | afgelegen kust achter de jungle; start van de omweg naar de Overwoekerde stad | nieuw |

Een dorp kost ±53 KB plus ongeveer 2 à 5 huizen; tien dorpen passen ruim.

**Alle tien gebouwd (27 dec, ronde 1; Jordi: "ja voor nu wel, zet maar gewoon wat neer en dan ga ik binnenkort een keer door de game heen lopen en aan geven wat ik verder wil"):** in de ROM, met Pokémon Center, winkel, huizen, Fly en een blauwe stip op de regiokaart. Beeld: `kaarten/dorpen/dorpen_r1.png`. Namen, teksten en cadeaus zijn voorstellen van Claude.
| Dorp | Ligt tussen | Cadeau van een bewoner |
|---|---|---|
| Terrazul | Cumbia Canyon en Malbeca | TM Stealth Rock |
| Aguarriba (Watervalstad) | Yerba Road (Watervalroute) en Garganta Falls | TM Rain Dance, Water Stone |
| Copa Cabaña (op de boomkruinen) | Liana Drop (Jungle-afdaling) en Rio de Saudade | TM Roost |
| Buenas Tazas | Shady Woods en Blackout Bog (Onweersmoeras) | TM Volt Switch, Miracle Seed |
| Mercanoa | Corriente Walk (Rivierroute) en Igapó Forest (Verdronken woud) | TM Scald, Max Revive |
| Último Puerto | doodlopend, ten zuiden van Mercanoa | TM Blizzard, Never-Melt Ice (op het eilandje) |

Nog niet: de boten van de markt in Mercanoa zijn roeiboten langs de steigers, geen varende markt; Alto Bay heeft nog dezelfde eilanden als eerst; Malbeca, Chocolago, Alto Bay en Islas Curiosas hebben nog geen cadeau.

## De jungle: van 4 naar 12 plekken
Nu is de jungle één lijn van Switi Moksi City (Smeltkroes) naar Astrazonas (Diepe jungle). In het voorstel is hij het hart van de kaart, met vier ingangen. Je ruikt er vroeg aan en komt er elke keer dieper in; gym 8 ligt in het midden.

| Plek | Bereikbaar | De vondst | Beloning (voorlopig) | Uitzicht |
|---|---|---|---|---|
| **Canopia (Kruinwoud)** (staat in de ROM, `kaarten/proto8/`) | rond gym 7 | twee lagen die precies boven elkaar liggen: door een gat in de kruinen val je op een plek die je van beneden niet bereikt | TM Energy Ball, Dragonair in het dal | bloesemdal met regenboog, lichtgevend water |
| **Copa Cabaña** | na gym 4, via Liana Drop | dorp op palen en in de bomen; de hangbruggen verbinden het met de kruinen van drie andere plekken | rustpunt en winkel; **de gemeenschap draait op de stroom van Picapau** (Jordi, 30 dec: "Picapau akkoord"; hij roffelt op droog hout uit bliksembomen); ruilt vondsten uit de jungle | avondlicht tussen de huizen |
| **Lianenkloof** | na gym 4, vanaf Cumbia Canyon | lianen slingeren heen en weer; op het goede moment springen bepaalt op welke richel je landt | TM Wood Hammer | kloof vol watervalletjes |
| **Nachtwoud** | na gym 4, vanaf Station Unknown (Schroothoop) | het bladerdak laat geen licht door; planten lichten op waar je loopt en doven weer, dus je onthoudt je pad | Phantump, TM Hex | gloeiend bos |
| **Mierenheuvels** | na gym 6, vanaf Rio de Saudade (Strandstad) | tunnels die van boven te zien zijn: colonnes Durant dragen bladeren en wijzen zo de weg naar de koninginnekamer | TM Bug Buzz | bladerstroom over de hele kaart |
| **Shroomville (Zwammenrijk)** (bestaat, nu doodlopend) | jungle-afdaling | sporen maken je klein of groot genoeg voor een andere gang; krijgt een tweede uitgang naar de Zwartwaterkreek | Shiinotic, TM Pollen Haze | lichtgevende paddenstoelen |
| **Zwartwaterkreek** | na gym 7 | donker water dat alles spiegelt: in de spiegeling zie je paden die boven water verborgen zijn | Dewpider, TM Giga Drain | spiegelbeeld van het bos |
| **Igapó Forest** (bestaat) | na gym 7 | hoog en laag water (DUNGEONS nr. 4): zelfde kaart, twee standen | plekken die alleen in één stand bestaan | varen tussen boomkruinen |
| **Vlindervallei** | na gym 7, vanaf de rivier | Vivillon waaieren uiteen als je rent; loop je stil, dan volgen ze je en openen ze bloemen | Larvesta | vallei die van kleur verandert |
| **Reuzenwortels** | na gym 7 | je loopt ín één boom: door de wortels, de stam en eruit bij de kruin | TM Solar Beam | de grootste boom van de regio |
| **Overwoekerde stad** | na gym 7, eind van de omweg | stad die door het bos is teruggenomen; lichtstralen draaien met spiegelstenen | TM Earth Power | zonlicht door het kapotte dak |
| **Astrazonas** (bestaat, gym 8) | na gym 7 | drie wegen ernaartoe in plaats van één | gym; Zarude dieper in het bos (Jordi, 22 okt: "diep in de jungle") | sterrenhemel in een open plek |

De kruinen van Canopia lopen door tot Copa Cabaña: een bovenwereld waarover je de jungle oversteekt zonder de grond te raken.

## Minder woestijn
- **Pincho Road (Cactuswoestijn) vervalt**; Cumbia Canyon sluiten direct aan op San Picante (Woestijndorp) en worden groen: van zand naar bos in één wandeling.
- De zandkleur op de regiokaart is teruggebracht. Dulce Dunes (Woestijnroute), Poncho Pass (Hoge pas) en Luna Seca (Kratervallei) blijven: samen met gym 3 is dat één duidelijk woestijngebied.

## Buiten de jungle
| Plek of lus | Bereikbaar | De vondst | Beloning (voorlopig) |
|---|---|---|---|
| **Onderstroom** (onder La Caltura naar Alto Bay) | na gym 2 | ondergrondse rivier: je kiest bij elke splitsing het vlot en komt elke keer elders uit | TM Scald, tweede weg naar gym 4 |
| **Stoomgrot** (Locro Lagoon (Rode lagune) ↔ Luna Seca) | rond gym 3 | geisers op een vast ritme tillen je een richel hoger | TM Heat Wave |
| **Drijvende eilanden** op Alto Bay | na gym 4 | eilanden verschuiven tot een pad (DUNGEONS nr. 5) | Feebas |
| **Lijnen in het zand** bij Poncho Pass | na gym 4 | loop een figuur precies na (DUNGEONS nr. 6) | TM Dragon Dance |
| **Painted Mountains (Kleurenberg) ↔ Cloud Concourse (Wolken) ↔ Las Ruincas (Ruïnestad)** | na gym 4 | kleurlagen (DUNGEONS nr. 8); bovenaan loop je boven de wolken verder naar de stad; **Cloud Concourse krijgt meerdere zones en eindigt in donderwolken** met meer Electric en Swablu (regional) (Jordi, 30 dec); **opent doordat** "Amara nadat je haar verslagen hebt met haar hamer op een gong oid slaat en daardoor het wolkenpad opent" (Jordi, 30 dec) | Noibat |
| **Wijnrivier** (Malbeca → Malos Aires (Havenstad)) | na gym 4 | per vlot de rivier af, met drie aanlegplaatsen die je anders niet bereikt; slaat Chocolago en Hielo Viejo (Gletsjer) niet over voor wie alles wil zien | TM Vintage Spill |
| **Bewegende gletsjer** | rond gym 5 | de tunnels liggen na elk bezoek anders (DUNGEONS nr. 7) | TM Blizzard |
| **Blackout Bog** | rond gym 7 | het pad is alleen bij een bliksemflits te zien (DUNGEONS nr. 1) | TM Thunder, Joltik |
| **Silent Ruins (Verlaten ruïnes) ↔ Temple of Change (Psychic tempel)** | na gym 8 | geheime gang tussen twee doodlopende plekken | TM Trick Room |
| **Zoutspiegel** | post-game | de spiegeling klopt niet met de wereld (DUNGEONS nr. 3) | nog open |

TM's komen uit de lijst in `include/constants/tms_hms.h`; Pokémon staan in de dex (`DEX_IN_ROM.md`). Levels en encounters volgen de levelcurve; optionele plekken mogen iets hoger liggen.

## Vrijheid per deel van de game
- **Tot gym 2:** één kleine omweg (Cueva Club (Discogrot)-achtig), zodat je leert dat zoeken loont.
- **Gym 2–4:** twee wegen naar Las Ruincas.
- **Na gym 4:** de kaart klapt open. Westkant jungle, rivier, gletsjer en meer in de volgorde die je zelf kiest.
- **Na gym 6 en 7:** terug naar bekende plekken voor wat toen niet kon (Jordi, 22 okt; het middel is nog open), en de binnenste jungle.

## Technische grenzen
- **Tegels en paletten:** max 1024 metatiles en 13 paletten per kaart. Een kaart als Canopia (88×80) zit daar vlak onder; groter kan alleen in delen.
- **Trainers:** opgeruimd (27 dec), 926 nummers vrij.
- **Mechanieken** die nieuw zijn in code: lianen, volgende vlinders, vlotten, geisers, dovend licht. Lagen, gaten, richels, bewegend water en dag/nacht werken al (`proto8`).

## Voorgestelde volgorde
1. Jordi kijkt naar Canopia en de regiokaart en zegt wat blijft en wat weg kan.
2. Trainernummers opruimen (gedaan, 27 dec).
3. Lussen die geen nieuwe grote kaart kosten (Stoomgrot, Ruïnes ↔ tempel, Painted Mountains ↔ Cloud Concourse, Shroomville).
4. Copa Cabaña, daarna de jungle van buiten naar binnen.
5. Onderstroom, Wijnrivier en de rest buiten de jungle.
