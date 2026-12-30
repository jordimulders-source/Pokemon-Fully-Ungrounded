# Exploratie en beloning in Sielo (27 dec)

> Gemeten vóór v.0.0.2197 (tien dorpen in de ROM). Wat daardoor achterhaald is en welke keuzes gelden: `README.md`.

Onderzoek van Claude. **Alle invullingen zijn voorstellen van Claude, Jordi heeft er niets van gekozen.** Zijn opdracht: "je moet continu beloond worden voor exploreren en dat moet zelf dus ook leuk zijn". Coördinaten zijn cellen op de huidige kaart. Items, TM's en Pokémon hieronder zijn nagezocht in de repo.

## 1. Kort oordeel
1. **Er ligt te weinig op te veel grond.** Eén vondst per 668 loopcellen buiten; Hoenn (onze meting) één per 108.
2. **Wat er ligt, zie je niet.** 84% van de items is vanaf het pad niet in beeld. Je zoekt dus niet, je dwaalt. In Hoenn zie je bijna de helft wel liggen, en vraag je je af hoe je er komt.
3. **De vondsten liggen op de verkeerde plek.** De generator (`bouwer.py`) legt items bewust zo ver mogelijk van het pad en van elkaar. Het gevolg: bijna elk item ligt in een lege hoek, en bijna elke toren, grafheuvel, locomotief of reuzenpaddenstoel is decor.
4. **De mensen beloven dingen die niet bestaan.** Er zijn al leuke hints in de teksten (een brommende steen, iets warms achter het huis), maar op drie of vier na leiden ze nergens heen.
5. **Bijna alles is hetzelfde soort vondst:** een losse bal. Geen bessen, geen verborgen items, geen ruil, bijna niemand die iets geeft, één TM, één Pokémon op de kaart.

Meer ballen strooien lost alleen punt 1 op. Kleinere kaarten, vondsten bij de dingen die opvallen, en de hints waarmaken doen meer.

## 2. De telling
Methode: loopcellen die je echt bereikt (BFS over de botsingsdata, richels meegeteld). Vondst = bal, verborgen item, bessenboom, gever of Pokémon op de kaart. "Zichtbaar" = binnen het GBA-scherm vanaf de kortste route tussen twee uitgangen. Grof, maar voor beide spellen gelijk gemeten.

| | Sielo, 41 buitenkaarten | Hoenn, 17 landroutes (Ungrounded) |
|---|---|---|
| loopcellen land | 79.426 | 16.561 |
| vondsten | 134: 133 ballen, 1 gever | 201: 58 ballen, 45 verborgen, 87 bessenbomen, 11 gevers |
| cellen per vondst | **668** (met water) | **108** (met water) |
| stappen tussen twee vondsten | 41 | 19,5 |
| zichtbaar vanaf het pad | 16% | 47% |
| trainers | 61, 1 per 1.302 cellen | 184, 1 per 90 |

- **Ungrounded telt mee:** van de 103 ballen en verborgen items op die Hoenn-routes zijn er 94 uit Emerald zelf. De vondsten zijn dus vooral Emerald; het trainersaantal is wel flink opgehoogd.
- **Heel Sielo:** 207 ballen, 3 gevers (Old Rod, starter, Surf/Dive), 1 Pokémon op de kaart (Dragonair, Canopia (Kruinwoud)), 1 TM (Energy Ball). Nul bessenbomen, verborgen items, ruilers en tutors.
- **De dungeons doen het beter:** 237 cellen per vondst (Hoenn-grotten 98). Ook daar alleen ballen, en 2 trainers in zeven grotten.

**Uitschieters** (cellen per vondst / verste punt van een vondst in stappen): Azul Strait (Zeeroute) 1072/59, Liana Drop (Jungle-afdaling) 1 1018, Locro Lagoon (Rode lagune) 832/90, Marea Coast 828/46, Inti Trail (Inkapad) 1 824/88, Alto Bay (Hoog meer) 803/54, Painted Mountains (Kleurenberg) 680/89, Cloud Concourse (Wolken) 694/**103**. Het best: Kruinen 203, Canopia 286. Drie plekken hebben niets: Cueva Club (Discogrot), Silent Ruins (Verlaten ruïnes), Salterra (Zoutvlakte).

Wel een belangrijke nuance: **Emeralds Route 101 heeft ook nul vondsten en is prima**, omdat hij in 30 seconden voorbij is. Leeg is geen probleem, *lang en leeg* wel.

### Wat er in de ballen zit
- **87 van de 202 gemeten ballen zijn winkelwaar** (11 Hyper Potion, 11 Ultra Ball, 16 Revive of Max Revive).
- **±26 evolutiestenen**, vaak dezelfde (4 Leaf, 4 Moon). Jordi wil ze op de bodem van La Caltura laten verkopen; daarna is een losse steen alleen vroeg nog leuk.
- **De evolutie-items moeten blijven** (King's Rock, Metal Coat, Dragon Scale, een steen per soort: tabel onderaan VINDPLAATSEN). Ze mogen wel verhuizen naar een plek met een reden.
- **±29 verkoopspullen** (Star Piece, Big Mushroom, Nugget).
- **Vrijwel niets waar je team door verandert:** geen Choice-item, Life Orb, Focus Sash, Expert Belt, mint, capsule of bottle cap.

## 3. Wat het spel al kan, en wat het waard is
| Bestaat al in de code | Nu in Sielo | Waard als beloning? |
|---|---|---|
| TM's: 100, oneindig bruikbaar | 1 | **Ja, het meest.** ±84 nog zonder plek (WERELDPLAN houdt er 15 vast); reserveer eerst die van de gyms en winkels |
| Good Rod, Super Rod | **nergens, terwijl VINDPLAATSEN erop rekent** | Ja: opent oude plekken opnieuw. Moet sowieso geplaatst worden |
| Itemfinder (wijst al lopend) | nergens | Ja, vroeg. Werkt pas als er iets verborgen ligt |
| Verborgen items, ook "erop staan" | 0 | Ja, juist op plekken met een reden |
| Bessenbomen (88 bestaande bomen herbruikbaar) | 0 | Klein, maar geeft een plek leven |
| Nectars voor alle zeven Oricorio's | geen | Ja, elk één keer bij de passende dans |
| Boombox (DJ Rotom) | geen | Ja, groot; hoort op een plek met een verhaal |
| Strijditems, mints, Ability Capsule, Bottle Cap | geen | Ja: IV, EV en nature zijn zichtbaar, dus de speler ziet het verschil |
| Ruilen in het spel (tabel staat vol oude soorten) | geen | Ja, vooral om wie er ruilt |
| Pokémon op de kaart | 1 | Ja, sterkste "wat is dát" dat er is |
| Move relearner | gratis in het statusscherm | **Nee**, is al QoL |
| Rare Candy (7 in de wereld) | wel | Klein: niet nodig als je nooit hoeft te grinden |
| Geld en verkoopspullen | ±29 | Matig. Met 63 trainers is geld nu niet makkelijk, maar dat verandert zodra er meer trainers komen |
| Potions, Balls, Revives | 87 | Alleen vóór gym 3 een echte vondst |
| Jukeboxplaten | alles vrij | Later (Jordi: "maar werken we pas later uit") |

Niet als beloning: hidden abilities (besluit), een TM die al ergens ligt, Dragon Rush vroeg (Jordi wil hem laat), Keccles als losse Kecleon-winkelier.

**Klaarliggend materiaal** uit "Open voor Jordi" in VINDPLAATSEN: de twee starters die je niet koos, de fossielen van Pecklith en Glyptot, Huacasa, Unown-letters, Vivillon-patronen, Minior-kleuren. Dat zijn precies dingen waar je de wereld voor in wilt.

## 4. Waarom zoeken elders leuk is
| Voorbeeld | Wat het doet | Les voor Sielo |
|---|---|---|
| Emerald Route 111: je loopt vroeg langs de woestijn, de zandstorm houdt je tegen tot de Go-Goggles | je onthoudt een plek, geen lijstje | enkele grote beloftes, niet tien richeltjes |
| Emerald Route 119: Rare Candy en Leaf Stone ±60–70 stappen diep, verborgen Full Heal 3 stappen van het pad | ver én dichtbij door elkaar | afstand variëren |
| Emerald Route 113: as verzamelen, glasblazer maakt er iets van | de route zelf is het speelgoed | één route in de regio, niet elke |
| Emerald Route 123: huis van de Berry Master aan het eind van een lange route | reden om terug te komen | bessenplek mét bewoner |
| Trick House (Route 110) | dezelfde deur, steeds iets anders | terugkeer met een nieuwe grap |
| Sinnoh: Hallowed Tower met Odd Keystone; Rotom in de tv van het Old Chateau | decor blijkt een Pokémon | torens en locomotieven laten kloppen |
| Kanto: Power Plant pas met Surf, buiten het verhaal om | je vond het zelf | niemand hoeft alles aan te wijzen |
| Rood/Blauw: de vrachtwagen bij de S.S. Anne | er lag niets, iedereen kwam kijken | een raadsel mag leeg zijn |
| Paldea: Gimmighoul op de wachttorens | ding aan de horizon + kleine beloning + uitzicht | werkt, maar daar werd het ook een vast patroon |
| Breath of the Wild: Koroks | wat er *raar* uitziet klopt | steen die niet klopt = kijken |
| Hollow Knight: je hoort een Grub vóór je hem ziet | geluid als hint | cry als aanwijzing in het bos |
| Dark Souls: lift terug naar Firelink | een deur is een prijs | afkorting is ook beloning |
| Outer Wilds | alleen kennis | een hint die drie gebieden later klopt |

## 5. Aanpak: geen systeem
**Eén vraag per vondst: waarom ligt dit hier?** Weet je het antwoord niet, dan ligt het verkeerd. Daar volgt de rest uit:
- **Begin bij wat er al staat.** Als iets opvalt, wil je erheen. Vier van de tien torens hoeven niets te bevatten, maar niet alle tien niets.
- **De grootte volgt het verhaal, niet de afstand.** Een Choice Band naast het pad mag. Een lange omweg met één Potion mag alleen als iemand daar een grap van maakt.
- **Laat de plek kloppen met de vondst.** Een fles in de wijngaard, een Magnet op de schroothoop.
- **Niet elke vondst is een item.** Een zin, een Pokémon die wegkijkt, een deur naar vroeger, een plek met uitzicht.
- **Grappen kosten niets.** Zet ze waar je na moeite op iets groots rekent, en nooit twee keer dezelfde grap.
- **Leeg is een keuze.** In Temple of Change (Psychic tempel), Silent Ruins en Cloud Concourse is stilte de bedoeling. Daar niets neerleggen "om te vullen".
- **Verborgen items alleen met een aanwijzing** (vreemde tegel, zin, spoor). Anders is het lopen met de Itemfinder aan.
- **Geen quotum per kaart.** De lijst hieronder is met opzet scheef: sommige routes krijgen vijf dingen, andere één.

Wat het doet met de cijfers: als de kaarten ongeveer halveren (vergelijk de verslagen over routes en ligging) en er ±80 vondsten bij komen, zit je rond **185 cellen per vondst**. Nog steeds leger dan Hoenn, wel genoeg als de helft in beeld ligt.

## 6. Invulling per gebied
(**V**) = vroeg zien, later pakken. "Niets" is een voorstel, geen vergeten vak.

### Begin en westen
| Gebied | Wat en waar | Hoe je erachter komt |
|---|---|---|
| **Altiplano Trail** (Hoogvlakte) | Twee grafheuvels (43–48,19): in de linker een **Itemfinder**, de rechter is leeg. Hut (68,29): twee bessenbomen en een vrouw die bij je tweede bezoek een Sitrus Berry inpakt | De Itemfinder reageert meteen op een verborgen Nugget bij het meer (67,45): je eerste les zonder uitleg |
| **Nevado Pass** (Bergroute) | (**V**) item op een richel naast de grotmond (65,38), alleen vanaf de tweede verdieping van Mirror Cave (IJsgrot). TM **Rock Tomb** op het eind van de lange westkant (13,9). De toren (29,28) blijft leeg | Je ziet het liggen voor je de grot in gaat |
| **Rocoto Road** (Laguneroute) | Alleen een Charcoal in de as bij de rode poel (60,13) en meer trainers. Gewoon een goede korte route | Je ziet rook |
| **Locro Lagoon** (Rode lagune) | (**V**) drie zouteilanden midden in de lagune (30,32), (49,37), (41,23): op het grootste een Expert Belt. De man die Flamigo's telt komt soms op negentien; de twintigste staat achter de hut (11,20) met zijn kop in het water | Eilanden staan pal in beeld; de teller zelf bestaat al in de tekst |
| **Dulce Dunes (Woestijnroute)** | Van de twee paddenstoelrotsen heeft er één een verborgen Soft Sand (62,21), de andere (43,32) niets. Bij de herbouw een derde erbij, dan kun je echt rondjes lopen | Fausto: "you have been there before". Hij heeft nu nog ongelijk |
| **Luna Seca (Kratervallei)** | De brommende steen (35,28): 's nachts een **Lunatone** (gewoon) die er stilletjes tegenaan zweeft. Overdag niets | Abel zegt al dat hij bromt |
| **Poncho Pass (Hoge pas)** | Steenstapels (28,23), (48,31), (61,41): bij de laatste kun je een steen neerleggen. Er gebeurt niets, tot je op de terugweg ziet dat er een bij ligt. Cueva Club: TM **Disco Inferno** van de beste danser; vier nectars bij vier dansende Oricorio's | Het gebonk achter de rots klopt al, en dat is nu de beste hint van de regio |
| **Riel Road** (Spoorroute) | Rails tot het einde volgen: een handkar die niet meer rijdt met TM **Charge Beam**. In de seintoren (15,28) een luie **Magnemite** als "lamp" | De rails lopen gewoon door waar het pad afslaat |
| **Station Unknown (Schroothoop)** | Rommel doorzoeken: vier hopen, waarvan één **Trubbish**, één Magnet, één niets, één *nog een linkerschoen* (dat zijn er dan vier). In de achterste locomotief (39,33) de **Boombox** | Je hoort daar een deuntje; na afloop is het stil |

### Bergen en meren
| Gebied | Wat en waar | Hoe je erachter komt |
|---|---|---|
| **Orilla Walk** (Meerroute) | **Good Rod** van een visser die nooit iets vangt; vis zelf waar hij staat en je hebt beet. Een slapende **Snorlax** (nu niet los te vinden, alleen Munchlax) op een zijpad (58,31), nooit op de doorgaande weg | Zijn verhaal; Snorlax ligt er gewoon |
| **Alto Bay** | (**V**) het dak van de verdronken stad in het heldere water (naast 35,34). Later met Dive: één kamer, met de bril van de man die hem liet vallen. Hij ziet eindelijk scherp en schrikt van zijn huis; je krijgt Wise Glasses | De bewoners vertellen beide delen al |
| **Painted Mountains** | De bovenste kleurlaag is uitzicht, verder niets. Halverwege een schilder met een **Smeargle** die alleen voor een blauwe Pokémon wil ruilen "omdat het blauw op is" | De schilder staat met zijn rug naar je toe |
| **Cloud Concourse** | (**V**) losse wolk in het zuidoosten (84,69), pas te bereiken als je vanuit Outer Sielo (Ruimte) terugvalt: TM **Roost**. De rest leeg en vooral kleiner: 103 stappen van niets is te veel | Je ziet hem, en daarna val je er zelf op |
| **Pincho Road (Cactuswoestijn)** | Het graf (61,29) is leeg. Isidro groef ernaast, beleefd; een stap verder ligt TM **Dig**. Op een cactus zit iemands hoed: die van Renata, twee gebieden terug. Breng hem en ze geeft een Sharp Beak | Isidro en Renata noemen het nu al |
| **Dientes Blancos (Sneeuwtoppen)** | TM **Icy Wind** achter de hoogste steenstapel (39,14). Eén lange afdaling zonder stop, zonder iets op de bodem, behalve een Delibird die ook is uitgegleden | |
| **Cumbia Canyon (Kloven)** | (**V**) kale eilandjes onderin de rivier (8,60), (58,60), te zien vanaf de brug. Pas later vanaf het water: TM **Stealth Rock** en een sloep die iemand allang heeft opgegeven | Vanaf de brug zie je de sloep |
| **Malbeca (Wijnvallei)** | Het middelste veld (33–48,34–40): wat ligt daar? Een begraven kist met beide namen van de broers erop. Ze krijgen daarna ruzie over de kist. Jij krijgt de fles: Moomoo Milk uit een heel goed jaar | "Did he say anything about the middle field?" |
| **Chocolago (Meren)** | Gooi een Oran Berry in het meer (28,34). Iets zegt "thank you". Dat is alles. Doe het drie keer en er komt een **Feebas** kijken (stond al in dit meer, 4% met de Super Rod) | Het meisje en haar brood |
| **Hielo Viejo (Gletsjer)** | Het schip van Hilario onder het ijs (24–52,46–54), alleen te zien. Ver daarvandaan, op Tango Coast (Kustpad), spoelt zijn scheepsbel aan: een Shell Bell. Hij wil hem niet terug: "Then it is still sinking." | Je herkent de naam op de bel |

### Kust en zee
| Gebied | Wat en waar | Hoe je erachter komt |
|---|---|---|
| **Tango Coast** | De trap naar niets (48,11): je kijkt over de zee en ziet de vuurtoren van Azul Strait. Echt niets. (**V**) eilandje (45,42), met Surf: **Super Rod** en de visser die er twee jaar geleden naartoe zwom | De trap staat al in de tekst |
| **Yerba Road (Watervalroute)** | Achter de fabriek (18,28) TM **Acid Rain** in een lekkende ton. Eén goede vondst, meer niet | Het gras is er een andere kleur |
| **Garganta Falls (Waterval)** | Achter de val: een smalle richel met een kamer (28,24 is nu dicht). Niemand noemt het. Assault Vest | Iedereen die ooit een spel speelde, probeert het |
| **Hormiga Fields (Krimpwereld)** | Alles is te groot, dus de vondst ook: een Big Nugget dat acht cellen beslaat en dat je niet kunt tillen. Op een reuzenbloem (32,40) wel een Big Root van normale maat | |
| **Marea Coast** (Strandroute) | Het geclaimde eilandje (22,36) met Surf: Anibal heeft een bordje geplaatst en één Heart Scale achtergelaten "voor het gemeentehuis". Aangespoelde *rechter*schoen (60,22) → de man op Station Unknown geeft Heavy-Duty Boots | Anibal: "That little island is mine!" |
| **Azul Strait** (Zeeroute) | Zes eilanden met elk precies één bal is het duidelijkste systeem van de regio. Eén vol eiland (vuurtoren, 122,18, met Choice Scarf bovenin), een wrak (24,45) met TM **Super Splash**, en twee eilanden met alleen Pelippers | De vuurtoren zie je vanaf Tango Coast |

### Noorden
| Gebied | Wat en waar | Hoe je erachter komt |
|---|---|---|
| **Temple of Change** | Niets. De obelisken (27,38), (42,42) staan er. Een Natu kijkt je na en draait mee | Het moet stil zijn |
| **Islas Curiosas (Galápagos)** | Een onderzoeker telt vormen en wil een Wingull van het vasteland; hij ruilt een **Corsola**. (**V**) eilandje (58,50) met Surf: één stokoude Torkoal die je niet aanvalt | Hij is de enige bewoner |
| **Placeholder Town (Glitch city)** | Een bal die een Voltorb is. Daarnaast een bal die geen Voltorb is maar dat zegt. TM **Counterfeit Ball** in de derde. Het "verkeerde" blok (17,20) geeft bij elke druk op A een ander zinnetje | De man met de foto |
| **Shady Woods (Nevelwoud)** | Het gat dat naar suiker ruikt klopt al (Gnometopia (Fairy wereld)). Verder een cry in de mist: volg hem naar een open plek (60,57, nu dicht) met een Phantump. Geen item | Je hoort hem |
| **Gnometopia** | Tafeltje (32,23) met één taartje: *je mag het niet opeten*. Pak je het (Sweet Apple), dan is de volgende bewoner beledigd en wil vechten. Laat je het staan, dan krijg je TM **Play Rough** | Er staat een bordje |
| **Blackout Bog (Onweersmoeras)** | TM Thunder is gereserveerd: in de boom waar het steeds inslaat (12,33). Bij de poelen mag een Stunfisk plat op het pad liggen | Zwarte grond om de boom |
| **Mesa Perdida (Tafelberg)** | Iets kleins en roze bij de val (37,28). Twee tellen en weg. Nergens uitleggen, tot Jordi beslist wat er met Mew gebeurt. Verder Weakness Policy op de verste rand (10,43) | De trainer die het zag |

### Jungle en slot
| Gebied | Wat en waar | Hoe je erachter komt |
|---|---|---|
| **Canopia / Kruinen** | Is al goed (Energy Ball, Dragonair, gat door de kruinen). (**V**) twee losse kruinen (30,68), (66,69): een mag een nest hebben (Focus Sash), de andere niet | Zichtbaar van boven |
| **Corriente Walk** (Rivierroute) | Bessentuin van vijf bomen aan de overkant. Niemand thuis, briefje op de deur "take two". Neem je er drie, dan staat er de volgende keer een nieuw briefje: "three" | Het briefje |
| **Igapó Forest (Verdronken woud)** | (**V**) de ladder die pas zin heeft als het water laag staat; boven in de boom (60,20) een Life Orb | "In summer I will need a long ladder" |
| **Liana Drop 1–4** | Korte rusten tussen steile stukken. Eén lege open plek per twee kaarten is genoeg. In deel 4 de holle boom (17,40): roep erin en onder in La Caltura antwoordt later iemand. En de **afkorting** naar je beginstad: de beste beloning van de regio, dus zet er een deur, je moeder of een uitzicht bij | LIGGING.md zegt het ook: "niemand merkt het" |
| **Astrazonas (Diepe jungle)** (stad) | Achter het huis ligt iets warms: een Minior met een kleur die je nergens anders ziet | Het jongetje zegt het al |
| **Inti Trail 1–3** | Knopentouwen in de hutten: elk touw is één Unown-letter, samen het woord van de poort (34,46). Achter de poort Ability Capsule. In deel 2 liggen de hutten geveegd en leeg | Wie de touwen vergelijkt |
| **Silent Ruins** | Zeven lege huizen en **niets**. Geen bal, geen Itemfinder-piep. Dan is een achtste ingang die er eerst niet leek te staan genoeg: Huacasa (plek wacht op Jordi) | Stilte is de hint |
| **Outer Sielo** | De drie ballen eruit, behalve de Meteorite. TM **Laser Beam** bij de hoed die rondzweeft | De hoed |

**Steden** (nu 0–2 vondsten): vooral gevers in huizen, één per twee of drie deuren. **Dungeons:** items blijven, maar de helft in beeld aan de andere kant van de puzzel, en per grot hooguit één keer iets dat geen bal is.

### Lijnen door de regio heen
Weinig, zodat ze bijzonder blijven: de hoed (Poncho Pass ↔ Pincho Road), de schoen (Station Unknown ↔ Marea Coast), de scheepsbel (Hielo Viejo ↔ Tango Coast), de roep in de boom (Afdaling 4 ↔ La Caltura), Mew die je twee keer bijna ziet. Geen logboek dat ze bijhoudt.

## 7. Wat kan wanneer
| | Wat | Hoe |
|---|---|---|
| **Vandaag, zonder tegels of generatorwerk** | winkelwaar in ballen vervangen door TM's en strijditems; teksten laten kloppen; één gever (`geef=`) en één Pokémon op de kaart (`wild=`) per plek; trainers bij (926 nummers vrij) | `sielo_regio.py`, `sielo_inhoud.py`, daarna `sielo_wereld.py`, `debug_zone_warps.py`, `make` |
| **Vandaag, zelfde tegels** | items verplaatsen naar een landmark: vast punt met `it=[(x,y)]` per plek; aantallen in de twee bestanden moeten gelijk blijven | `wereld.py`, `proef7.py` (daar heet het veld ook `it`) |
| **±Tientallen regels in de generator** | verborgen items, "erop staan", bessenbomen, meerdere gevers en Pokémon per kaart, een lezer op toren of steen. Verborgen items kunnen op dichte cellen: je drukt ernaast op A | `sielo_wereld.py`; het spel zelf kan het al; 1.337 flags vrij |
| **Tabel** | ruilen (`src/data/trade.h`), tijd van de dag in een script, reeksen met twee flags | klein werk |
| **Tegels of kaartwerk** | eilandjes van Locro Lagoon en Cumbia Canyon (nu ook met Surf onbereikbaar), kamer achter Garganta Falls, middelste veld, hutten Inti Trail, reuzen-Nugget, losse wolk en kruinen | bij de herbouw meenemen |
| **Echte code of sprites** | fossielen, Unown-letters en Vivillon-patronen vaste plek, laag water, jukeboxplaten; **onze eigen Pokémon als figuur op de kaart** (Volugo, Krassault, Bibuilder en Glyptot hebben nog geen overworldsprite) | later |

Met Surf nu al echt bereikbaar (gemeten): de eilandjes op Tango Coast, Marea Coast en Islas Curiosas, en het wrak op Azul Strait.

**Beste begin (Claude):** 1. hengels plaatsen, want zonder die twee kloppen de vindplaatsen niet; 2. het itemveld in `bouwer.py` niet meer "ver van het pad" laten kiezen; 3. verborgen items en bessen in de generator; 4. vier gebieden als proef die sterk verschillen: Altiplano Trail (vriendelijk vol), Station Unknown (rommelen), Tango Coast (belofte), Silent Ruins (niets).

## 8. Vragen voor Jordi
1. Mogen de twee niet-gekozen starters ergens laat in de wereld te vinden zijn, of krijg je ze op een andere manier?
2. Mag Mew alleen gezien worden, of moet daar iets achter zitten?
3. Silent Ruins echt leeg, met alleen Huacasa?
4. Mag een beloning soms een keuze met gevolg zijn (het taartje)?

**Onzeker:** cijfers voor Onderwater zijn niet gemeten (alleen duikwarps). De halvering in §5 is een aanname. Een Pokémon op de kaart die alleen 's nachts verschijnt is niet getest.
