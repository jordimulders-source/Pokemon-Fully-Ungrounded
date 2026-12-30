# Mapping en routeplanning: stand en voorstellen (9 dec)

Start van de mappingfase. Uitgangspunt (Jordi, 9 dec): **"we moeten niet Zuid-Amerika namaken, het moet een inspiratie zijn, zoals Hoenn en Kyushu, Unova en NYC"**: steden en locaties mogen inspiratie hebben, maar we bouwen niet alles waarheidsgetrouw na.
Besloten punten blijven in `REGIO.md`, `ROUTEPLAN.md`, `DUNGEONS.md`; dit bestand is het overzicht plus **voorstellen van Claude (niets besloten)**.

## Besluit (Jordi, 9 dec)
"Vanaf nu gaan we alles wat geen gym stad is niet per direct meer naar een stad vernoemen. Er komt wel een enorme waterval geïnspireerd door Iguazu en er komt idd galapagos. De rest gaan we gewoon doen waar we zelf zin in hebben"
- Vast: de gymsteden (+ League), een enorme waterval (inspiratie Iguazú), de Galápagos.
- **Aanvulling (Jordi, 27 dec):** er moeten meer "dorpjes en minder grote steden" komen; voorstel in `WERELDPLAN.md`.
- Al het andere (Salta, Mendoza, Patagonië, Colombia, Oruro, Arequipa, …) is geen vaste plek meer; §3 (samensmelttabel) en de plaatsnamen in §1 en §6a zijn daarmee achterhaald.

## Ontwerpprincipes mapping (Jordi, 9 dec)
"Ik wil graag de goede dingen uit al bestaande pokemon games halen en daar ook nieuwe dingen bij bedenken."
- **Goed:** "optionele routes in Hoenn en Unova. Originele dungeons zoals Chargestone en Fiery Path, Shoal Cave, plekken off the beaten path"
- **Niet goed:** "Sun/Moon stijl. Dungeons met 1 rechte lijn, niet hoeven nadenken waar je heen loopt, gebouwen waar je niet in kan etc"

## 0. Jordi's schets van het begin (9 dec, "niet definitief", "in het algemeen")
Letterlijk Jordi's woorden, per stuk:
- **Beginstad:** "Het begin stadje is gebaseerd op La Paz. Hoog in de bergen, groot, met telerificos (kunnen we uit Emerald jatten denk ik wel), om zo van niveau naar niveau te gaan. Optie om toegang er tot pas later te geven wanneer je terugkomt, want dat zal meermaals zijn."
- **Eromheen:** "Daaromheen heb je oa sneeuwbergen, een route bergafwaarts de jungle in en richting zoutvlaktes."
- **Treinkerkhof:** "Treinkerkhof wil ik wat breder trekken naar een schroothoop oid."
- "Dan heb je meren, droogte etc."
- **Atacama-stadje en de ruimte:** "Je hebt een kleiner stadje gebaseerd op Atacama en daar komen de eerste hints naar de ruimte, dus een soort krater vallei en een dungeon waar lichte hints naar Cosmic gegeven worden en dat je late game de ruimte in gaat. Beetje Earthbound stijl waar heel geleidelijk de Starmen worden geïntroduceerd."
- **Later bereikbaar:** "Ja kan dan nog richting nog meer besneeuwde bergen en er is nog een verdere met cactus omringde woestijn route, maar daar moet je eerst verder voor komen."
- **Cuzco-stad:** "Dan ga je terug naar het begin en kan je richting een stad gebaseerd op Cuzco. Daar heb je allerlei ruïnes en leeft men tussen stad en het mystieke in. Hier komt uiteindelijk de route richting Victory Road ook (machu picchu), maar die is nog deels geblokkeerd."
- Antwoord op de vraag of besloten plekken losser moeten: "1 ja" (zie open vraag hieronder).

Techniek (Claude): de Emerald-kabelbaan staat nog in de repo (`src/cable_car.c`, `graphics/cable_car/`); dat is een gescripte rit-scène met eigen achtergrond, en de La Paz-tileset r2 heeft al masten, kabels en een station.

Open vragen aan Jordi (nog niet beantwoord):
- ~~"1 ja" op een of-vraag~~: beantwoord, de vaste plekken worden losser (zie hieronder).
- ~~Waar liggen de gyms?~~ Jordi (9 dec): "Ja de gym planning blijft vergelijkbaar. Zoals je ziet is het backtracken, dus dat moeten we leuk houden en ervoor zorgen dat het niet te lineair gaat voelen." (Cordillera Real = de sneeuwbergen naast de beginstad, Jordi kende de naam niet.)

### Backtracken leuk houden: voorstellen Claude (open)
~~De beginstad is in deze schets een hub met spaken.~~ Jordi (9 dec) op de vraag of de beginstad de hub is: "Nee dat is niet zo."
1. **Teleférico-lijnen gaan per terugkeer open** (sluit aan op Jordi's "toegang pas later"): elke keer dat je terugkomt, gaat er een lijn naar een nieuw niveau van de stad open, met nieuwe wijken, winkels en trainers. Terugkomen = een stukje nieuwe stad.
2. **Nooit dezelfde weg terug:** heen over de ene route, terug via een andere (trein, afdaling, grot, kortere weg die je van de andere kant opent). Eenmaal open blijft die verkorting.
3. **Zichtbaar maar onbereikbaar:** op elke route paden, items en grotingangen die je ziet maar pas later kunt bereiken (de "nog meer besneeuwde bergen" en de cactuswoestijn uit de schets). Bij terugkeer heb je het middel.
4. **De wereld verandert tussendoor:** nieuwe NPC's en gebeurtenissen in de stad, de schroothoop die groeit of verandert, andere wilde Pokémon op een route die je al kent (hogere levels, nieuwe soorten), Keccles of het verhaal die iets op een oude plek laten gebeuren.
5. **Doelen die meerdere bezoeken overspannen:** een zijquest of de Cosmic-hints in het Atacama-stadje die bij elke terugkeer een stap verder komen.
- **Reactie Jordi op 1–6 (9 dec):**
  1. "ja, zoals Lumiose City, maar leuker."
  2. "nooit is een groot woord, maar het moet interessant blijven"
  3. "niet op elke route, maar ja dat is wel het idee"
  4. "indien dat mogelijk is"
  5. "nee dat is niet het geleidelijke starmen idee, maar het kan wel zo zijn dat je plekken meermaals moet bezoeken voor de essentie"
  6. "bedoel je met hub het begin stadje? Nee dat is niet zo. Maar bijv wel dat je na gym 3 via een andere route terug gaat dan je heen kwam"
- **Vaste plekken (Jordi, 9 dec):** "Ja de vaste plekken moeten losser worden" (antwoord op de open vraag over "1 ja").
- **Jordi (9 dec):** "Het kan ook zijn dat we meerdere routes gaan maken om op een plek te komen, dat je niet 80% dezelfde route hoeft af te leggen voor 20% nieuw."
6. **Korte stukken:** terug naar de hub kost hooguit één of twee kaarten (Fly komt pas na gym 4), dus verkortingen en een hub in het midden.

## 1. Wat er al gepland is (kort)
- **Gyms:** 1 Ground Uyuni · 2 Ice Cordillera Real · 3 Fire San Pedro (Atacama) · 4 Dragon Cuzco · 5 Poison Buenos Aires · 6 Dark Rio · 7 Grass Paramaribo · 8 Bug diepe jungle · League Machu Picchu (Inca Trail = Victory Road). Fly na gym 4.
- **Hoofdpad (regiokaart v3):** La Paz → altiplano → Uyuni → trein via Oruro → La Paz → Cordillera Real → Lípez → San Pedro → kustwoestijn → Arequipa → Nazca → Cuzco → Atacama (Valle de la Luna) → Humahuaca → Salta → Cafayate → Mendoza → Patagonië → Valdés → Buenos Aires → Iguazú → Florianópolis → Rio → (Fly) Chavín → Quito → Galápagos → Salento → Medellín → Cartagena → Paramaribo → Amazone af (gym 8) · Cuzco → Inca Trail → Machu Picchu.
- **Vaste plekken:** treinkerkhof, Isla Incahuasi, mijn van Potosí (El Tío), Laguna Colorada, Titicaca (Isla del Sol, Uros-puzzel, Wanaku, Tiwanaku), Rainbow Mountain (kleurpuzzel), Iguazú, Galápagos (vangen zonder gevecht), Mew-tepui (Guyana), verdronken woud (twee toestanden), Perito Moreno, Patagonische grotten, Catatumbo.
- **Legendary-plekken:** Inca-trio en Pachamama in het Andes-hart (La Paz/Titicaca/Cuzco); Zarude diep in de jungle.
- **Open vragen uit ROUTEPLAN:** Chavín bij Cuzco of noord, Nazca waar, Galápagos vóór/na Colombia, Patagonische ijsgrotten post-game of niet.

## 2. Het probleem met de huidige kaart
Regiokaart v3 heeft **±45 echte plaatsnamen** en volgt de echte landkaart vrij letterlijk (Nazca, Arequipa, Chavín, Quito, Salento, Medellín, Cartagena, Florianópolis, Salvador, Belém…). Dat is precies het "namaken".
Ter vergelijking: **Hoenn heeft 16 steden/dorpen, 34 routes en ±25 dungeons**. Kyushu zit erin als gevoel (vulkaan, subtropisch eiland, haven), niet als stadsplattegrond. Unova = NYC + omgeving, maar Castelia is "een" wereldstad, niet Manhattan na.

## 3. ~~Voorstel: werkwijze "samensmelten"~~ (achterhaald door het besluit van 9 dec)
- **Elke plek = een eigen, verzonnen plek met 1–3 inspiratiebronnen**, met een eigen (Pokémon-achtige) naam. Echte namen alleen als inspiratielabel in de documenten.
- **Minder nederzettingen, meer natuur** (sluit aan op "veel natuur, minder grote steden"): doel ±20 steden/dorpen/hubs i.p.v. ±45 iconen. Wat wegvalt als stad, wordt een route, dungeon of uitkijkpunt.
- **De geografie mag liegen:** afstanden en volgorde volgen de game (levelcurve, gymvolgorde), niet de echte kaart. Kenmerken worden overdreven of verplaatst zoals in Hoenn.
- **Landsgrenzen bestaan niet** in de game: één regio, geen "Bolivia/Peru". (Gaat ook in tegen de huidige formulering "na Cuzco verlaat je Bolivia/Peru".)

### Concrete samensmeltingen (voorstel)
| Nieuwe plek (werktitel) | Inspiratie | Rol |
|---|---|---|
| Hoge hoofdstad (start) | La Paz + El Alto | blijft zoals besloten: enorm, teleférico |
| Zoutvlaktedorp (gym 1) | Uyuni (+ treinkerkhof, Incahuasi) | blijft |
| **Mijn- en carnavalsstad** | Oruro + Potosí | samen: de Diablada komt echt uit de mijnwerkerstraditie van Oruro (El Tío), dus één stad met mijn én carnaval op de treinlijn |
| IJsgym-dorp / berghut | Cordillera Real, Chacaltaya | blijft (hub, geen grote stad) |
| Woestijnoase (gym 3) | San Pedro de Atacama | blijft |
| **Witte vulkaanstad aan de geoglyfen** | Arequipa + Nazca (+ Huacachina-oase) | één tussenstop op weg naar de Dragon-gym; Nazca-lijnen als dungeon ernaast |
| Inca-hoofdstad (gym 4) | Cuzco | blijft, maar vrij ontworpen |
| **Kloofstad** | Salta + Humahuaca + Cafayate | koloniaal stadje in een gekleurde kloof; één stad i.p.v. drie |
| Wijnstad aan de reuzenberg | Mendoza + Aconcagua | blijft (wijnkelder-tilesets liggen klaar) |
| **Merenstad** | Bariloche (+ Chiloé-sfeer aan de kust) | chalets, meren; Chiloé als eiland/post-game |
| Havenmetropool (gym 5) | Buenos Aires (+ Montevideo) | blijft |
| Watervaldorp | Iguazú | waterval = kaart, dorp = kleine hub |
| Strand-metropool (gym 6) | Rio (+ Salvador, Florianópolis) | Salvador en Florianópolis vervallen als stad; worden kust-routes |
| **Evenaarsstad in het nevelwoud** | Quito + Salento | koffie, waspalmen, "midden van de wereld"; haven naar de Galápagos |
| **Lentestad in het dal** | Medellín | optioneel: weglaten of samenvoegen met de Caribische haven |
| Caribische vestingstad | Cartagena | blijft (felle koloniale gevels) |
| Smeltkroesstad (gym 7) | Paramaribo | blijft |
| Riviermondingsdorp | Belém | post-game-haven |
| Jungle-hubs | rest houses (gym 8-tocht) | blijft |

Dat komt op ±18 nederzettingen plus de eilanden (Galápagos, Titicaca, Chiloé).

## 4. Tilesets per gebied: wat er ligt
Bronnen: eigen sets (`tilesets/eigen/`: Andes-primary, La Paz r2, altiplano r2), Hoenn-secondaries (`bestaand/`), Ekat (`nieuw/ekat/`), DeviantArt (`nieuw/deviantart/`, deels zonder maker).

| Gebied | Gedekt door | Nog nodig |
|---|---|---|
| Hoge hoofdstad | **La Paz r2** (huizen, markt, cholets, kabelbaan, Illimani) | ronde 2 wacht op Jordi; tweede huismodel |
| Altiplano, Lípez | **altiplano r2**, Andes-primary; Lavaridge (hot springs), Fallarbor (as/droog) | geisers, rood lagunewater (palet) |
| Salterra (Zoutvlakte), treinkerkhof | Ekat *Cattle Car* (wagon), Hoenn-spoor ontbreekt | **zoutkorst + spiegel, rails, locomotief: zelf** |
| Mijnstad | Hoenn-grotten, Rusturf; Ekat *Volcano Set* | mijnbalken/rails/karretjes; carnavalsversiering |
| IJsgym, gletsjers | Ungrounded-sneeuwsets, *Gen 3 Snow*, *Snowpoint Temple*, snow_temple, ruin_ice | gletsjerwand (ook Perito Moreno) |
| Atacama, woestijnen | sandstream desert, *Cacti*, *Wild West*, *Egypt*, scorched_slab | maanlandschap (zoutrotsen): omkleuren |
| Inca: Cuzco, Machu Picchu, Inca Trail | *Fall Ruins*, *More Ruins*, ruin_earth/moss, terraces (DeviantArt) | **Inca-muren (veelhoekig), terrassen, trapeziumpoorten: zelf** (grootste gat na koloniaal) |
| Koloniale steden (Cuzco-centrum, kloofstad, Cartagena) | Lavaridge-pannendak als basis | **koloniale gevels/kerk/plein: zelf, één keer, varianten via palet** |
| Wijnstad | *Fall Harvest* (akkers, schuur), *Wine Cellar* (vaten, kelder) | wijngaardrijen (eenvoudig) |
| Patagonië, merenstad | rode herfstbos (DeviantArt), *Outdoor Collection pine trees*, *Buttercup Cottage* | araucaria |
| Grote steden (Buenos Aires, Rio) | *Brick City*, *Skyscraper*, *Idilio*, *Silph City*, *Speakeasy* (tangozaal), coastal city (foxowl23) | Suikerbrood/Christus-achtig landmark (eigen, origineel) |
| Kust, stranden, eilanden | summer beach, *Beach Houses*, tropical mishmash, island_harbor, uncharted_isle, yoshi_beach | — |
| Galápagos, zee | *Coral Tiles*, *Deep Sea*, underwater, shipwreck_shoals | lavastrand met zwarte rotsen (omkleuren) |
| Titicaca | pacifidlog (drijvende huizen → Uros-basis), underwater (Wanaku) | totora-riet, rietboten |
| Jungle, Amazone, verdronken woud | fortree_jungle, mangrove_mire, yoshi_jungle, *Swamp Tiles*, haunted swamp (DeviantArt) | kapokboom, paalwoningen |
| Tepui, Mew-dungeon | *Floating Cliffs*, area_zero_crystal (kristallen), renewal falls | tepuiwand (op kliffen) |
| Psychic/Ghost-dungeons (Chavín, Catatumbo) | ruin-sets, glimwood, chargestone (als basis voor flitsen) | — |
| Interieurs | ruim (Ekat, Hoenn) | — |

**Conclusie:** de natuur is voor ±80 % gedekt; de drie grote zelfbouwklussen zijn **koloniaal**, **Inca-steen** en **zoutvlakte/spoor**. Koloniaal en Inca hebben we elk in 3–4 plaatsen nodig, dus één keer goed maken loont.

## 4b. Originele plekken die de tilesets toelaten (voorstellen Claude, 9 dec, open)
Op vraag van Jordi ("Wat voor originele plekken maken staan onze tilesets toe?"). Sets: Hoenn/Ungrounded-secondaries (`tilesets/bestaand/`), Ekat en DeviantArt (`tilesets/nieuw/`), eigen Andes-sets.
| Plek | Tilesets | Mechaniek/idee |
|---|---|---|
| Lichtgevend paddenstoelenbos | toadstool_hollow, glimwood + glimwood_dying | twee toestanden (levend/stervend): verandert tussen bezoeken |
| Meteorietkrater met kristallen | meteor_space, spacetime_cave/scorched_slab (omkleuren), crystal caverns | Cosmic-hints; kristallen die oplichten |
| De ruimte (late game) | meteor_space (sterrenhemel), ultra_world-/ultra_b-sets, nightmare_facility (paars sci-fi-interieur), area_zero-sets | buitenaards gebied + basis/schip |
| Kristalgrot | area_zero_crystal, crystal cavern (elinthind) | lichtstraal-puzzel |
| Lavapad / hete grot | Volcano Set, scorched_slab, lavaridge | Fiery Path-achtig, later pas helemaal open |
| IJstempel / gletsjergrot | snow, snow_temple, ruin_ice, coronet_snow, Gen 3 Snow, Snowpoint Temple | glijpuzzel op ijs |
| Ruïnes tussen stad en mystiek | ruin_earth/fire/ice/moss, Fall Ruins, More Ruins, Egypt | ruïnedungeons met puzzels |
| Boven de wolken | Clouds (Ekat), sky_pillar_reverse | bergtop boven de wolkengrens |
| Pincho Road (Cactuswoestijn) + spookdorp | sandstream desert, Cacti, Wild West | zandstorm, verlaten dorp |
| Moerasdoolhof in de jungle | mangrove_mire, Swamp Tiles, haunted swamp | waterstand die paden opent/sluit |
| Getijdengrot | underwater, Deep Sea, Coral Tiles, shipwreck_shoals, Costal Cave | Shoal Cave-achtig: eb en vloed |
| Boomtoppendorp / drijvend dorp | fortree_jungle, flower_paradise, pacifidlog | huizen op palen/vlotten, in te gaan |
| Spookbos | Haunted Woods, lavender_haunt | Ghost-gebied |
| Thema-safari's | safari_thunder/fairy/spook | gebied per type |
Ontbreekt nog: schroothoop (alleen Ekat *Cattle Car*-wagons en machines uit rocket/facility), zoutvlakte, koloniaal, Inca-steen.

## 5. Suggesties voor extra locaties: vervallen
Jordi (9 dec): "We gaan niet zuid Amerika nabouwen. Dus die suggesties kunnen we niks mee, want dan gaan we juist meer zuid Amerika nabouwen." Geen extra echte plekken voorstellen.

## 6a. Omvang (schatting Claude, 9 dec; achterhaald: steden = de gymsteden + League, zie Besluit)
Telling op wat besloten of positief ontvangen is (`REGIO.md`, `DUNGEONS.md`, `IDEEEN.md`, §0), vóór samensmelten:
- **Steden/dorpen ±19–25**: begin t/m gym 4 ±6–7, middenstuk naar gym 5 ±4–7, Iguazú–Rio ±2–3, noord t/m Paramaribo ±5–6, jungle 1 + rest houses, League 1.
- **Routes ±40–55**: nergens vastgelegd; geschat op de Hoenn-verhouding (±2 per stad) plus het lange middenstuk.
- **Dungeons/bijzondere gebieden ±30** (waarvan ±3 post-game).
- Vergelijking (bij benadering): Kanto 10 steden/25 routes/±10 dungeons · Johto 10/20/±13 · Hoenn 16/34/±25 · Sinnoh 14/30/±20 · Unova (BW) 14/18/±16.

## 6. Techniek en ruimte
- ±18 nederzettingen + ±45 routes + ±30 dungeons + interieurs ≈ 250–350 kaarten. Max. 128 kaarten per kaartgroep (meer groepen gebruiken).
- 5–15 KB per kaart → ±2–4 MB; er is ±18,4 MB vrij (techniekstand v0.0.9). Ruim genoeg, maar tilesets hergebruiken blijft de regel.

## 7. Voorgestelde volgorde
1. Jordi beslist over §3 (samensmelten, minder iconen).
2. Regiokaart v4 met de nieuwe plekken (`tools/concept/regiokaart3.py` als basis).
3. Per segment een routeplan op kaartniveau (welke kaarten, verbindingen, obstakels), te beginnen met **segment 0–2** (hoofdstad, altiplano, zoutvlakte, mijnstad, Cordillera): daarvoor liggen de meeste tilesets al klaar.
4. Zelfbouw-tilesets in de volgorde waarin ze nodig zijn: zoutvlakte/spoor → Inca → koloniaal.

## 8. Regioschets v1 (9 dec, voorstel Claude)
`regioschets1.png` (`tools/concept/regioschets.py`): schema met blokjes en lijnen van de hele regio; werktitels, geen echte namen. Jordi: "Doe maar de gehele map schetsen. Ook na gym 4".
**Van Jordi (besloten of uit zijn schets):** de gyms en hun volgorde (6 Bug, 8 Cosmic), hoge beginstad met teleféricos, sneeuwbergen/jungle-afdaling/zoutvlaktes eromheen, schroothoop, meren en droogte, Atacama-stadje met kratervallei + Cosmic-hint-dungeon, later de ruimte, later meer sneeuw en een cactuswoestijn, na gym 3 via een andere route terug, Cuzco-stad met ruïnes en de deels geblokkeerde Victory Road, Fly na gym 4, lang middenstuk naar gym 5, enorme waterval oversteken, Galápagos, Mew na gym 7, de jungle in naar gym 8, verdronken woud (twee toestanden), meer met verzonken stad, wolkendungeon, industriële facility, psychic tempel, Magicant-achtige fairy wereld, glitch city, spooktrein, krimpwereld.
**Van Claude (plaatsing, verbindingen):**
- Begin als ring: start → hoogvlakte → gym 1 → rode lagune → gym 3 → terug via een hoge pas (andere route) → start → gym 2. Wolkendungeon boven de Ice-gym, later open.
- Alto Bay (Hoog meer; verzonken stad, drijvende eilanden) en een kleurenberg tussen start en Cuzco-stad; psychic tempel en ruïnes bij Cuzco.
- Middenstuk: cactuswoestijn (gaat na gym 4 open) → gekleurde kloven (met een verbinding terug naar de schroothoop: lus) → wijnvallei → zuidelijke meren → bewegende gletsjer / grotten → kust → gym 5. De industriële facility bij de Poison-gym.
- Na gym 5: waterval → krimpwereld in het subtropisch bos (past bij de Bug-gym) → gym 6; glitch city off the beaten path bij de strandmetropool; spooktrein over een verlaten spoor van de schroothoop naar de waterval (later open, verbindt begin en midden).
- Na gym 6 met Fly naar het noorden: nevelwoud → onweersmoeras → haven (boot naar de Galápagos) → gym 7; fairy wereld als zijpad in het nevelwoud; tafelberg (Mew) na gym 7.
- Jungle: rivier → rest houses → verdronken woud → gym 8; de jungle-afdaling vanaf de beginstad gaat dan open als verkorting terug (lus); kustroute gym 6 – gym 7 pas post-game.
- Open: waar en hoe je de ruimte in gaat; Dark.

## 9. Regiokaart v4 (9 dec)
`regiokaart4_namen.png` / `regiokaart4.png` (`tools/concept/regiokaart4.py`): vorm van v3, plaatsen en routes volgens §8, korte werktitels in plaats van echte namen (Jordi: "Ja, maak regiokaart v4. De nieuwe dungeons mag je ergens neerzetten maar zijn eigenlijk nog onbepaald. Stedennamen aanpassen maar houd het kort"). Nieuwe dungeons met * = voorlopig neergezet. Gyms: La Caltura (Startstad; geen gym), 1 Salterra, 2 Helado Heights (Sneeuwbergen), 3 San Picante (Woestijndorp), 4 Las Ruincas (Ruïnestad), 5 Malos Aires (Havenstad), 6 Rio de Saudade (Strandstad), 7 Switi Moksi City (Smeltkroes), 8 Astrazonas (Diepe jungle), League. De spooktrein rijdt over het oude spoor (rails); de trein Uyuni–Oruro–La Paz uit v3 is eruit.

Reactie Jordi (15 dec): "Ik vind dit een best goede basis, mooie startlocatie ook" ("als in waar op de map"): La Caltura op (20,9), midden op de hoogvlakte.

## 10. Regiokaart v5: maat van de game (15 dec)
- Kan v4 zo naar de game? Nee: de regiokaart in de game toont 28×15 vakken van 8×8 px (`src/region_map.c`, `MAP_WIDTH`/`MAP_HEIGHT`); v4 is 48×28 en past niet op het GBA-scherm (240×160). Keuze tussen krimpen of scrollen; Jordi: "liever krimpen voor het overzicht".
- `regiokaart5.png` / `regiokaart5_namen.png` (`tools/concept/regiokaart5.py`): v4 gekrompen naar 28×15. Niet gelijkmatig: de hoogvlakte (het begin) houdt meer ruimte, zee en randen krimpen meer (`VXP/NXP`, `VYP/NYP` in het script). Zelfde plekken, routes en hoofdpad als v4; plaatsen met de hand op het kleine raster gezet; Galápagos-eilanden vergroot zodat ze blijven bestaan.
- **In de game (26 dec, Jordi: "Zet kaart v5 erin"):** `tools/grounded/regiokaart_rom.py` zet v5 om; beeld uit de game: `kaarten/regiokaart/in_de_game.png`. Van 313 naar 256 tegels (de grens van de GBA): 1,9% van de pixels wijkt af, iconen niet. De kaart zit in de Town Map, Fly, de PokéNav en het gebiedsscherm van de Pokédex.
- **Kleuren (26 dec):** Jordi: "de map lijkt wat overbelicht op bepaalde plekken", "helemaal met die magikarp area", "dan kan de kaart toch ook donkerder toch? belangrijk is dat het goed eruit ziet". Daarna (30 dec), over de routes: "Het ziet er nu bijna poep achtig uit", "de helderheid kan misschien ietsje meer ertussen? Met wel nog het contrast dat er is". In de game zijn de routes fel oranjegeel en ligt de rest tussen `regiokaart5.png` en de eerste donkere versie in (tabellen `TINT` en `ROUTE` in `regiokaart_rom.py`), de gloed in de Pokédex is paars; oud en nieuw: `kaarten/regiokaart/oud_nieuw.png`.
- **Fly:** de elf steden; een stad telt als bezocht zodra je er binnenkomt (`SetCityVisitedFlag`), onbezochte steden zijn grijs.
- **Voorlopig geplaatst door Claude (geen icoon op v5):** Silent Ruins (Verlaten Ruïnes) op (20,3) naast Machu Pikachu (League), Azul Strait op zee tussen Malos Aires en Rio de Saudade (8-14,14), Inti Trail (Inkapad) op (19,5). De ruimte en het zwammenrijk hebben geen eigen vak (destijds nog de naam van de wolken en de jungle-afdaling; nu Outer Sielo en Shroomville). Grotten van v5 = de gletsjergrot. De Facility heeft nog geen kaart: dat vak hoort bij de watervalroute. De post-game kustroute (16-26,14) heeft nog geen naam.
- Een plek verplaatsen of toevoegen: tabel `PLEK` in `regiokaart_rom.py`; een nieuwe Fly-stad ook in `sFlyLocations` en `sMapHealLocations` (`src/region_map.c`).

## Speelbare testkaarten (22 dec)
**De hele regiokaart v5 staat nu als snelle schets in de ROM** (54 plekken, verbonden): `kaarten/proto6/README.md`, overzicht `kaarten/proto6/wereld.png`.

Zeven plekken uit het begin van de regio zijn verbonden en speelbaar in de ROM: zie `kaarten/proto5/README.md`. Volgorde en verbindingen zijn voorlopig.

## Cueva Club (Discogrot; 22 dec)
- **Besloten (Jordi):** "en dit wordt een optioneele"; "ja zat zelf meer te denken aan rond gym 3-4". Dansvloer D, zie `kaarten/disco/README.md`.
- **Plek (Jordi, 22 dec): "Aan de Hoge pas"**, de terugweg van San Picante (gym 3) naar La Caltura.
- **Voorlopig (Claude):** zijingang; wilde Pokémon rond lv 28-32 (ace gym 3 ±30, gym 4 ±36). De kaart van Poncho Pass (Hoge pas) moet nog gemaakt worden.

## La Caltura: drie kaarten in een kloof (23 dec, brainstorm)
- **Jordi (letterlijk):** "die wil ik uit drie maps laten bestaan verbonden met een kabelkar, je komt in het verhaal meermaals daar terug en dan unlock je dus de mogelijkheid om naar een andere plek in de stad te gaan"; "Hier mogen early game best al wat hints voor zijn, plus ik wil dat de gehele stad in een kloof zit, met flink wat hoogteverschillen".
- **Gym: besloten (Jordi, 24 dec): "Geen gym in de stad".** De Ice-gym (gym 2) blijft in Helado Heights.
- **Voorstel Claude (open):** start in het midden; na gym 1 de rand boven (uitgang naar Nevado Pass); na gym 3 kom je via Poncho Pass op de rand aan en gaat de bodem open (uitgang Bajada Path, zelf pas later open).
- **Jordi (24 dec, letterlijk):** "je hebt een kabelkar nodig om de kant op te kunnen waar helado heights is, je kan voordat je de kabelkar naar een ander gedeelte kan pakken wel alvast een stukje zien van de gedeelten waar je nog niet terecht kan komen."
- **Uitwerking Claude, akkoord van Jordi (24 dec: "helemaal akkoord"):** de lijn naar boven gaat na gym 1 open; de weg naar Nevado Pass begint alleen op de rand. Aan de boven- en onderkant van de middenkaart ligt een echt stuk van de rand en de bodem (huizen, bewoners, kabelstation), afgesneden door de kloofwand; op de andere kaart komt datzelfde stuk herkenbaar terug. Boven een opvallend item en beneden een grotingang als lokkertje; van boven zie je het plein waar je begon.
- **Jordi (24 dec, letterlijk):** "We kunnen die markt geaoon een soort outdoor mall maken met spulletjes. Miniaturen echt geen idee wat je bedoelt. Optionele dungeon prima en bodem na gym 3 open akkoord. Daar kan je dan evolutiestenen kopen"
- **Besloten:** outdoor mall met spulletjes (voorgesteld op de rand); het miniaturenidee van Claude vervalt; kleine optionele dungeon op de bodem (de grotingang die je vanaf het begin ziet); de bodem gaat na gym 3 open; evolutiestenen te koop op de bodem (bevestigd door Jordi, 24 dec: "ja").
- **Nog open:** wat er in de mall te koop is; voorstel Claude voor een verhaalmoment op de bodem (de oudste wijk moet wijken voor de corporatie), nog geen reactie.
- **Eerste schets r1 (24 dec, vervallen):** `kaarten/lacaltura/r1/` (`geheel.png`, `rand.png`, `midden.png`, `bodem.png`, `schermen.png`), gemaakt met `tools/concept/kaarten/lacaltura_r1.py`. De hele kloof is één tekening van 60×140, in drie kaarten geknipt die elkaar overlappen; daardoor zie je op de middenkaart echte stukken van de rand (kraam, bewoner, item) en de bodem (grotingang). Alle drie passen binnen het tegelbudget (midden krap: 957 van de 960 metatiles). Nog niet in de ROM, niet in de emulator belopen; plaatsing van huizen en uitgangen is voorlopig (Claude).
- **Jordi over r1 (24 dec, letterlijk):** "De kabelbanen moeten allemaal verbonden worden, plus nog een paar als decoratie, moet wel logisch zijn dat je er niet in kan. De huizen staan idd teveel op een rij. De bergen zijn in een gek perspectief ook. Ik weet niet of de blauwe lucht ernaast daarbij helpt als het gaat om hoe pokemon zoiets doet. Kijk vooral naar al bestaande maps uit emerald op hoge hoogte"; "En het is allemaal te rechtlijning".
- **Bekeken in Emerald (Mt. Chimney, Jagged Pass, Mt. Pyre, Sky Pillar, Sootopolis, Route 114/115):** terrassen lopen door tot de kaartrand (nooit een leeg vlak ernaast); wanden hebben ook zijkanten; blauwe lucht staat alleen achter de bovenrand van een top, nooit naast of onder; huizen verspreid op verspringende terrassen; de kabel gaat van het stationsdak via een mast schuin weg.
- **Schets r2 (24 dec, vervallen; perspectief van de bergen akkoord):** `kaarten/lacaltura/r2/`, `tools/concept/kaarten/lacaltura_r2.py`. Rode lijn (midden-rand) en blauwe lijn (midden-bodem) hebben aan beide kanten een station; twee goederenlijnen met open bakjes vol stenen lopen van kaartrand naar kaartrand zonder station (decoratie). Geen trappen tussen rand, midden en bodem. Past binnen het budget (metatiles 813 / 945 / 864 van 960). Niet in de ROM.
- **Jordi over r2 (24 dec, letterlijk):** "Ja de paden zien er niet echt als paden uit en de kloof is ook te regelmatig"; "Verder wil ik bij het plein met de fontein een groot gebouw hebben"; "De paden stoppen ook niet goed voor de deuren en de deuren lijken sowieso niet altijd een echte opening"; "Ik mis nog echte markten en het is nog niet levendig genoeg gezien we echt los kunnen gaan zonder beperkingen in tilesets"; "En het zou tof zijn als een van de kabelbanen een shortcut naar andere plekken zou kunnen zijn op de map bijv"; "Die mart en pokemon centers hebben dus geen fatsoenlijke deur, dat zijn ramenrasters die niet symmetrisch zijn en niet op een deur kijken".
- **Schets r3 (24 dec, opgevolgd door r4; script `lacaltura_r3.py`):** `kaarten/lacaltura/r3/` (`geheel`, `rand`, `midden`, `bodem`, `schermen`, `spullen`), `tools/concept/kaarten/lacaltura.py` + `markt.py` (deuren, groot gebouw, kramen en andere spullen). Zandpaden met rafelrand tot onder de drempel, bestrating alleen op de drie pleinen; terrasranden met de hand uitgezet. Markten: acht kramen op de rand (de mall), vijf rond de fontein, drie op de bodem met evolutiestenen. Groot gebouw met klokkentoren achter de fontein. Derde, gele kabelbaan met station in het midden die de kaart uit gaat (de shortcut). Budget: metatiles 781 / 956 / 900 van 960. Niet in de ROM, niet in de emulator belopen. De mensen op de beelden zijn een voorbeeld (bestaande figuren).
- **Open (r3 t/m r10):** waar de gele kabelbaan heen gaat en wanneer hij opengaat; wat het grote gebouw is.
- **Jordi over r3 (25 dec, letterlijk):** "van die palen met vlaggen etc en sowieso vlaggetjes maken het levendiger"; "ik wil meer decoratie van dat soort dingen"; "dat wordt sowieso een filosofie van de hele game"; "pokemon is altijd relatief kaal, wij gaan meer versieren en vol zetten".
- **Schets r4 (25 dec, opgevolgd door r5):** `kaarten/lacaltura/r4/`, `tools/concept/kaarten/lacaltura_r4.py`. Nieuw: vlaggenmasten, veel meer slingers, banier, bloempotten naast de deuren, bloemperken, vaten, meer lantaarns en kratten. De drie stations delen hun onderbouw, alleen het dak heeft de kleur van de lijn. De strepen op de vlaggen zijn een invulling van Claude. Budget: metatiles 936 / 996 / 993 (harde grens 1024). Niet in de ROM.
- **Deuren (vraag van Jordi, 25 dec):** "zijn die deuren nu altijd half open of is het een animatie van open naar dicht en andersom?" Nu één stilstaand beeld. Voorstel van Claude: dichte deuren die opengaan (huis draait, Center/Mart/stations schuiven), groot gebouw altijd open. Jordi (25 dec): "ja toon een animatie zodat ik kan checken dat ze goed zijn".
- **Jordi over de gebouwen van r4 (25 dec, letterlijk):** "Verder vind ik de Pokemon center gebouwen nog een beetje uit de toon vallen en de huizen trouwens ook, die passen nog niet heelmaal goed bij het landschap"; "en zijn ook net iets te rechthoekig en saai"; "mogen wat meer karakter hebben"; "passend bij de omgeving en bij la paz architectuur bijv".
- **Schets r5 (25 dec, opgevolgd door r6; scripts `lacaltura_r5.py`, `huizen_r5.py`):** `kaarten/lacaltura/r5/` (`geheel`, `rand`, `midden`, `bodem`, `schermen`, `gebouwen`, `oud_en_nieuw`, `deuren.gif`, `deuren_traag.gif`, `deurstanden`), `tools/concept/kaarten/lacaltura.py` + `huizen.py` + `deurfilm.py`. Nieuwe gebouwen (invulling van Claude, naar La Paz): koloniaal huis met pannendak en houten erker (Calle Jaén), zelfgebouwd baksteenhuis met buitentrap en schuin dak, leemhuis met strodak en oven, Center met een gevel als de San Francisco-kerk, Mart als kleine cholet met getrapte top; allemaal op een voet van dezelfde rots als de kloof. Deuren zijn dicht en hebben vier standen (dicht, twee tussenstanden, open), in het tempo van de game (4 beeldjes per stand). Daarvoor zijn in het midden enkele parasols, bankjes, een kar en grote keien weg (tegelbudget). Budget: metatiles 931 / 981 / 1000 (harde grens 1024). De animatie is een voorbeeldfilm; nog niets in de ROM.
- **Jordi over r5 (25 dec, letterlijk):** "de meeste deuren passen nu niet goed bij de deuropening, plus het perspectief van de gebouwen klopt nu niet meer, je hebt ze nu vooraanzicht gebouwd"; "de animaties kloppen wel, maar de deuren zijn te rechthoekig denk ik en hebben een andere kleur of iets, alleen bij mart en pokemon center kloppen ze"; "wat betreft de map, zijn er nog bomen op zulke hoge hoogte? en ik twijfel een beetje over de map omdat er geen echte grenzen zijn zoals pokemon dat doet die ze dan opvullen met stenen ofzo, je ziet lucht aan de achterkant, maar er zijn niet echt pieken, kijk mt pyre doet dat vgm ook, sky pillar doet dat iig, maar dat is een pilaar en dit is een gebergte, dus het perspectief is ietwat gek".
- **Schets r6 (25 dec, opgevolgd door r7):** `kaarten/lacaltura/r6/` (als r5, plus `lucht_en_bergen` = r5 naast r6), `tools/concept/kaarten/lacaltura.py` + `huizen.py`. Gebouwen in de kijkhoek van Emerald: daken en terrassen van bovenaf, lagere muren. Deuren van huizen hebben de vorm van de boog; de deuren van Center en Mart zijn ongewijzigd, de stations en de cholet kregen die van het Center. Geen lucht meer: een besneeuwde bergketen aan de noordkant, bergruggen aan de zijkanten, rotsblokken op de kaartranden en op onbereikbare terrassen; op de rand geen bomen. Budget: metatiles 1002 / 1002 / 993 (harde grens 1024). Alle deuren en items bereikbaar volgens het script; niet in de ROM. Paleis, cholet en chalets zijn (op de deur van cholet en chalets na) niet hertekend.
- **Jordi over r6 (26 dec, letterlijk):** "de deuren zijn nu netjes"; "de bergen zijn ook een nettere grens" (**besloten: bergen, geen lucht**); "in screenshot 7 staat brendan bijna op de tent zelf, boven de fontein twijfel ik ook of het perspectief klopt"; "de kabels van de kabelbanen vallen nu achter de mensen en de gebouwen"; "sommige daken van de huizen en de tenten op de markt lijken te 2d en vallen daardoor uit d etoon"; "het gebouw met mart erop ook"; "dat huis met dat soort oven/pot net ernaast is een culprit namelijk, dak ziet er raar uit"; "en veel van de steentjes voor de huizen lijken onafgemaakt"; "de poke balls op de grond lijken ook 2d tekeningen, dat hoort niet"; "kan je die niet uit de echte game halen of vallen ze dan uit de toon?"; "en als hoog gras naast een stuk gebogen klifrand zit, dan overlapt het"; "en de fonteinen zijn een beetje lo fi, water ziet er niet zo mooi uit".
- **Schets r7 (26 dec, opgevolgd door r8):** `kaarten/lacaltura/r7/` (`oud_en_nieuw` = r6 naast r7). Elk genoemd punt is verwerkt: daken met nok, lichte en donkere kant (golfplaat, stro, Mart), tenten met volume, nieuwe fontein, hele keien langs de huizen, echte item-bal uit de game, kabels boven alles, geen hoog gras op klifranden. Budget: metatiles 1000 / 1004 / 1004. Niet in de ROM.
- **Jordi over r7 (26 dec, letterlijk):** "de markt is nog niet goed, de tenten lijken onafgemaakt en de spullen die ze verkopen zijn 2d, evenals de bloemen perkjes, controleer alle assets daarop vanaf nu samen met een agent"; "Hoeft niet meer iets bij, maar alles wat je gebruitk moet wel netjes zijn, dus geen vlekjes".
- **Oorzaak bij r7:** er waren veel te veel verschillende tegels getekend (1875 / 1793 / 1525, er passen er 1008), dus de omzetting verving 500 tot 900 tegels per kaart door iets wat erop leek. Dat waren meer dan kleine vlekjes: delen van tenten, waar, tonnen en vlaggen waren echt anders dan getekend.
- **Schets r8 (26 dec, opgevolgd door r9):** `kaarten/lacaltura/r8/` (`geheel`, `rand`, `midden`, `bodem`, `schermen`, `spullen`, `gebouwen`, `oud_en_nieuw` = r7 naast r8), `tools/concept/kaarten/lacaltura.py` + `spullen.py` + `kleurset.py` + `huizen.py`. Alle marktspullen opnieuw getekend (tenten met vier vlakken en palen tot de grond, toonbank met blad en voorkant, waar met volume, bloembed als stenen bak); vaste paletten; samengevoegde tegels 0 / 9 / 0, alleen in grond en rots en hooguit 3 pixels verschil. Budget: metatiles 787 / 821 / 758. Er zijn daarvoor soorten weggelaten: minder kraamkleuren en waar, geen tonnen meer, minder verschillende huizen per kaart. Alle assets in drie rondes gekeurd door een agent. Deuren ongewijzigd (`r7/deuren.gif`). Niet in de ROM.
- **Jordi over r8 (27 dec):** "er zijn nog steeds allerlei asstes die uit de toon vallen, die dingen in het gras, geen idee wat het zijn, opgestapelde dingen, bloempotten, dingen die in de markt verkocht worden lijken erg willekeurig, kijk eens heel kritisch alle assets na, het wordt allemaal beter hoor, maar het moet allemaal goed zijn, niet 80%".
- **Schets r9 (27 dec, opgevolgd door r10):** `kaarten/lacaltura/r9/` (`geheel`, `rand`, `midden`, `bodem`, `schermen`, `spullen`, `oud_en_nieuw` = r8 naast r9), nieuwe spullen in `tools/concept/kaarten/spullen9.py`. Niets wordt nog door het script gestrooid: bloempotten, kratten, kar, kleden en banieren zijn weg; bloemen staan langs gevels, moestuin of was naast een huis, lantaarns langs paden, cactussen op de hoogte, struiken in het groen, hoog gras in aaneengesloten velden, rotsblokken als kaartgrens. Eén soort waar per kraam: rood = bessen, geel = geweven doeken, blauw = drankjes op de rand en evolutiestenen op de bodem. Deuren ongewijzigd; bij de gebouwen zijn alleen onduidelijke aanhangsels weg (plantenpaneel, oven, los trapje en was op het terras). Kabels hangen nu zichtbaar aan de mastbalk en vóór de voet langs. Budget: metatiles 704 / 734 / 689; samengevoegde tegels 0 / 35 / 0 (hooguit 9 van de 64 pixels anders). Niet in de ROM.
- **Oordeel r9 (Jordi, 30 dec):** "de cactussen en bankjes, de parasol, de kleding is allemaal teveel 2d plaatjes wat niet bij de rest past. Het perspectief in de kraampjes is ook gek, waar de spullen die verkocht worden niet meer passen bij het kraampje qua hoe je het bekijkt", "misschien is het netter als de kabelbanen niet rechte lijnen zijn en dus niet een volledig recht pad afleggen".
- **Schets r10 (30 dec, voor nu goedgekeurd door Jordi: "ja voor nu is la caltura goed"):** `kaarten/lacaltura/r10/` (`geheel`, `rand`, `midden`, `bodem`, `schermen`, `spullen`, `oud_en_nieuw` en `kabels_oud_en_nieuw` = r9 naast r10), spullen in `tools/concept/kaarten/spullen10.py`. Kraamwaar, parasol, bank, cactus en was opnieuw in de kijkhoek van de gebouwen, evolutiestenen naar de iconen van de game, schaduw nu ook op de pleinen. Rode en blauwe kabelbaan maken een bocht via een extra mast, de goederenkabel in de sneeuw hangt door (decoratie). De onderste goederenlijn is weg (Jordi, 30 dec: "die onderste lijkt namelijk wat gek", "weghalen idd dan ja"). Station en geel huis op de rand iets verschoven voor de mast. Geen was meer op de middelste kaart (tegelmaximum). Samengevoegde tegels 56 / 81 / 0 (één met meer dan 9 pixels verschil).
- **Parasol en stoeltjes (30 dec):** Jordi: "A lijkt denk ik het meest op pokemon? Hoe doet emerald dat", "en de stoeltjes?", "en dan mag je op eigen inzicht de beste optie kiezen", "maar zorg dat het consistent blijft met de rest van de game", "pas desnoods de rest van de game aan als het gaat om het perspectief", "want dat doet pokemon altijd erg goed". Gekozen door Claude: doek in de hoek van Route 109, vlakke tafel en platte krukjes op pootjes zoals in de huizen van Hoenn (`terras2('kruk')` in `parasol.py`). Bank, kratten, bloembak en kar ook zo opnieuw getekend; La Caltura r10 en de dorpen in de ROM gebruiken dezelfde tekeningen. Vellen: `kaarten/parasol/` (`emerald_naast_versies`, `stoeltjes` = eerste ronde, `kijkhoek_oud_en_nieuw`).

## Minder lineair en grotere jungle (26 dec)
- Jordi wil de wereld minder lineair, met optionele routes, puzzels en een veel grotere jungle: zijn woorden en het voorstel in `WERELDPLAN.md`, kaart `regiokaart6_namen.png` (voorstel). Proefstuk in de ROM: Canopia (Kruinwoud), `kaarten/proto8/README.md`. Wacht op Jordi. De regiokaart in de game blijft v5 tot hij kiest.

## Grotten die twee plekken verbinden (26 dec)
- Nieuw: Geyser Grotto (Lagunegrot; Locro Lagoon (Rode lagune) ↔ Dulce Dunes (Woestijnroute)), The Stargazer (Kratergrot; Luna Seca (Kratervallei) ↔ Poncho Pass), Shroomville (Zwammenrijk; Liana Drop (Jungle-afdaling) ↔ Igapó Forest (Verdronken woud)). De andere vier verbonden al twee plekken. Puzzels: `kaarten/dungeons/README.md`.
