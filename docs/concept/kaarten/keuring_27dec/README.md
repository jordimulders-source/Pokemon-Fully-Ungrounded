# Keuring van alle kaarten en graphics (27 dec)

Vraag van Jordi: "Ga eens alle mappen met assets af en controleren wat er allemaal uit de toon valt, wat er 2d is, niet consistent met de bedoelde artstijl en hoe een pokemon map eruit moet zien etc, doe dit samen met een hele zooi agents en controleer grondig".

**Stand (30 dec): ronde 1 en 2 van de reparatie zijn klaar en in de ROM** (Jordi: "is teveel om handmatig te controleren, dus ga maar los"). Zie "Reparatie" hieronder. Beoordelingspagina met een uitsnede per bevinding en de knop "Kopieer mijn oordeel": https://claude.ai/artifact/D42rB8q328bhBqNiEwyhBs

- **428 bevindingen:** 99 vallen meteen op (ernst 3), 198 zie je bij het spelen (2), 131 klein (1). Alle details in `bevindingen.json` (id, kaart, vak in cellen of pixels, wat, waarom, oplossing, ook op, bron, `opm` = tegencontrole, `punt` = groot punt hieronder).
- **Werkwijze:** tien keurders (elk een groep kaarten, binnenkanten, soorten naast elkaar, figuren, schermen), daarna drie tegencontroleurs die ernst 2 en 3 opnieuw bekeken op eigen uitsneden. De nieuwe dorpen van v.0.0.2197 zijn als laatste door één keurder bekeken; daarvan zijn alleen de zwaarste punten nog eens nagekeken. Vijf bevindingen over La Caltura r8 waren in r9 al opgelost en zijn eruit.
- **Beperkt:** alles is gekeurd op stilstaande beelden uit de ROM-data, niet in de emulator; bijna alle losse iconen en ongebruikte platen zijn niet één voor één bekeken.
- **Opnieuw keuren:** `tools/concept/kaarten/keurbeelden.py` (beelden met celnummers), `keur_vlekken.py` (kleurvlekken meten), opdracht voor agents: `OPDRACHT.md`.

## Reparatie

### Ronde 1 (28 dec, in de ROM)
Alle 71 buitenkaarten en grotten opnieuw getekend, daarna blind gekeurd door drie agents (287 punten) en nog een keer hersteld.

| Punt | Stand |
|---|---|
| 1 Randen | **Klaar.** Dicht bos of rots met een golvende binnenrand in plaats van een raster. |
| 2 Losse fouten | **Meeste klaar:** kabels, oevers, doodlopende straten, ladders, items; ook zeven huizen in La Caltura die onbereikbaar waren door een struik. |
| 3 Kleurvlekken | **Grotendeels klaar.** Tegels die samen moeten, worden nu gekozen op wat je het minst ziet (`gba.py`, `wegkiezen`). |
| 7 Hoog gras en water | **Klaar.** Dicht gras zonder rijen, bijpassend effect om de benen, golfjes en ondiepe oevers. |
| 9 Bruggen | **Klaar.** |
| 12 Binnenkanten | **Boomhutkamer weg** buiten de jungle; de rest hoort bij het gesprek over interieurs. |
| 6, 8 Kliffen en meren | **Deels:** oevers en eilanden ronder; de lange rechte kliffen staan er nog. |
| 11 Dorpen | **Klaar in ronde 2.** |
| 4, 5, 10, 14 | Nog te doen. |
| 13 Schermen | Wacht op Jordi. |

### Ronde 2 (30 dec, in de ROM)
Blind gekeurd door twee agents (47 kaarten) en daarna hersteld.
- **Dorpen aangekleed (11):** kramen, parasols, was, banken, moestuinen, vaten en kratten, per landschap anders (`dorp.py`). Bewust niet: Mercanoa (Rivierdorp) en La Caltura. Volle kaarten (Switi Moksi City (Smeltkroes), Malos Aires (Havenstad), Rio de Saudade (Strandstad)) en Astrazonas (Diepe jungle) kregen minder.
- **Station Unknown (Schroothoop):** echte hopen, bandenstapels, geperste wrakken en schrootbergen in plaats van rijen met hetzelfde karretje.
- **Akkers:** omgeploegde grond met ronde rand; Malbeca (Wijnvallei) heeft wijnranken.
- **Open lijst van ronde 1:** afgekapte paden, losse roosters, zouthopen op het pad, pad naar de tempel op Inti Trail (Inkapad), zeerotsen, struiken over oevers en kliffen, bomen voor voorwerpen.

### Open lijst (coördinaten in cellen van de getekende kaart, dus met marge)
- **Rots en water:** rotswand in verticale repen (inkapad3 10-16,24-38; jungleafdaling 10,35-51; jungleafdaling2 10-18,0-25); watervallen zonder bron (jungleafdaling 38,26; 2: 38,28; 3: 12,25; kruinwoud 28,20); rotswand wordt een dunne lijn (ruinestad, verlaten_ruines) en rechte terrasmuur in Ruinestad; Locro Lagoon (Rode lagune): effen zoutvlak.
- **Gebouwen en voorwerpen:** vuurtoren zonder trap, plat schip, platte kranen, boten en pier zonder waterlijn (zeeroute, havenstad, haven, galapagos); regenbogen; Malos Aires is nog kaal; ronde hut in Astrazonas met verwisselde tegels; twee daken raken elkaar in Aguarriba (Watervalstad; 12,27).
- **Paden en steigers:** Mercanoa (losse hoektegels 18,52-57, dubbele steigers, paden zonder doel); brug Hoogmeer verspringt van twee naar één cel; steiger Aguarriba 19-24,53; doodlopende paden zonder doel (wijnvallei, koffiedorp, kloofdorp, smeltkroes); openingen zonder pad (laguneroute 0,39; onweersmoeras 0,13; gletsjer 34,55); kiertjes in het bos (sneeuwbergen, rivierdorp).
- **Grotten:** ladder bij de zuidrand (ijsgrot 49,59), los staande ladderblokken, streepkaders in de gletsjergrot.

## Grote punten, met oorzaak

### 1. Randen zijn een raster van losse bomen en keien
- **Wat:** Om bijna elke kaart ligt een strook met om de twee cellen precies één boom of kei, met kale grond ertussen. Hij loopt ook over kliffen, spoor en deuren heen.
- **Oorzaak:** Eén functie vult de rand van alle kaarten: zoom() in spel.py.
- **Aanpak:** Rand als dicht bos of rotswand met een golvende binnenrand, zoals Shady Woods (Nevelwoud) en Canopia (Kruinwoud) al hebben.
- **Werk:** klein: één plek, alle kaarten in één keer. **Voorstel:** Eerst doen.
- Bevindingen: a0, a1, a2, a21, a31, b0, b1, b34, c5, c22, c23, c24, d0, d1, e2, l13, l15, l16

### 2. Losse fouten
- **Wat:** Kabels van de gondels in La Caltura weg, een oever dwars door het meer van Garganta Falls (Waterval), een pad dat stopt voor de grot, ladders die nergens tegenaan staan, een waterval in het niets, en in de nieuwe dorpen straten die op een onzichtbare muur eindigen.
- **Oorzaak:** Verschillend per plek. De kabels verdwijnen in verruim(), dat één laag van de kaart niet meeneemt.
- **Aanpak:** Per stuk repareren; dit zijn fouten, geen smaak.
- **Werk:** klein tot middel. **Voorstel:** Eerst doen.
- Bevindingen: a5, a6, a16, c0, c1, c3, c37, d17, d18, e17, e20, e39, f0, f1, f2, j3, j5, j6, j7, j8, j9, j10, l0, l1, l3, l8, l9, l10, l14, l22, l25, l27

### 3. Kleurvlekken
- **Wat:** Daken, treinen, het station en rieten hutten hebben verkeerd gekleurde vlakjes. Het ergst in Salterra (1,1% van de pixels zichtbaar anders), Malos Aires en Astrazonas.
- **Oorzaak:** Te veel kleurpaletten op één kaart: Salterra heeft er 51 nodig, La Caltura 61, en er passen er 13. De rest wordt op de dichtstbijzijnde kleur gezet.
- **Aanpak:** Per kaart een kleine vaste kleurset kiezen vóór het tekenen, zoals bij La Caltura r9.
- **Werk:** middel, per stad. **Voorstel:** Samen met de steden (punt 5).
- Bevindingen: a8, a22, b3, b4, b5, c13, c15, c17, d27, d29, e6, l7

### 4. Bijzondere gebouwen en voorwerpen zijn plat
- **Wat:** De trappiramide (vijf kaarten), fabriek, vuurtoren, koepel, kranen, schip, wrak, watervallen, regenbogen, reuzenbloemen en ijsspitsen zijn recht van voren getekend, zonder bovenkant of zijkant.
- **Oorzaak:** Ze komen uit de eerste rondes, vóór de techniek met volume.
- **Aanpak:** Opnieuw met de techniek van de gyms en de Pokémon-gebouwen (ruimtelijk.py, beeldhouw.py). Beginnen met de piramide en de waterval: die staan op de meeste kaarten.
- **Werk:** groot: ongeveer vijftien ontwerpen. **Voorstel:** Doen, in volgorde van hoe vaak ze voorkomen.
- Bevindingen: a20, b26, c2, c4, c10, c11, c38, c42, c44, d5, d6, d15, d43, e0, e31, e35, e38, e43, e47, f3, g33, h4, h5, h19, h25, l5, l26

### 5. Huizen in de steden zijn een generatie ouder
- **Wat:** De flats hebben een dak van 26 pixels op een muur van 65; in Emerald is het dak juist hoger dan de muur. Naast de nieuwe gyms en La Caltura r9 zie je twee verschillende games. Ook staan ze in kaarsrechte rijen.
- **Oorzaak:** De steden in de ROM zijn van vóór La Caltura r9.
- **Aanpak:** Huizen van r9 overnemen in La Caltura, San Picante en Malos Aires; rijen laten verspringen.
- **Werk:** groot, per stad. **Voorstel:** Doen, La Caltura als eerste; wacht op je akkoord op r9.
- Bevindingen: a3, a4, a39, b22, c20, c21, h0, h1, l12

### 6. Kliffen zijn rechte banden
- **Wat:** Op 23 kaarten zijn de kliffen overal twee cellen hoog en lopen ze evenwijdig van rand tot rand, zonder zijwanden of inhammen. Plateaus lijken daardoor platte vlakken met een streep.
- **Oorzaak:** De kaarten zijn opgebouwd uit horizontale stroken.
- **Aanpak:** Kliffen laten slingeren en in hoogte verschillen, met zijwanden, inhammen en losse rotsen.
- **Werk:** groot, per kaart. **Voorstel:** Doen bij de plekken die ook een nieuwe vorm nodig hebben (punt 10).
- Bevindingen: a10, a11, a14, a25, b8, c19, c52, d2, d33, d38, e18, e32, e48, h14, h15, l4, l17, l19, l21

### 7. Hoog gras, water en één boom overal hetzelfde
- **Wat:** Het hoge gras staat op ongeveer veertig kaarten als rechte rijen gewas. Bij elke stap tekent de game er ook nog de varen uit Emerald overheen: een andere plant in een andere kleur. Water is één golfje dat steeds terugkomt, met alleen aan de noordkant een donkere strook.
- **Oorzaak:** Eén tegel, overal alleen omgekleurd.
- **Aanpak:** Een dichtere grastegel zonder rijen, een graseffect uit diezelfde tegel, twee of drie watertegels met ondiep en diep.
- **Werk:** klein tot middel: één plek, alle kaarten. **Voorstel:** Eerst doen.
- Bevindingen: b17, b18, c25, c27, d3, h17, h21, j0, j1, j2

### 8. Meren, eilanden en randen zijn rechthoekig
- **Wat:** Vijvers als zwembaden, eilandjes als vierkantjes, rivieren als rechte goten.
- **Oorzaak:** In code getekend met rechthoeken.
- **Aanpak:** Oevers met inhammen, riet, stenen en ondiep water.
- **Werk:** middel. **Voorstel:** Meenemen bij de kaarten die toch opengaan.
- Bevindingen: a29, a40, b30, c29, c41, c43, c48, d14, d20, e5, e21, l6, l11

### 9. Bruggen en steigers in losse stukjes
- **Wat:** Steigers van drie cellen naast elkaar, bruggen die een cel te vroeg ophouden, waterschaduw op het land.
- **Oorzaak:** De functie bepaalt de plankrichting per cel. De waterschaduw is in de code al opgelost, maar die kaarten zijn daarna niet opnieuw gemaakt.
- **Aanpak:** Functie afmaken en de kaarten opnieuw genereren.
- **Werk:** klein. **Voorstel:** Eerst doen.
- Bevindingen: a34, a35, c8, c28, c31, d9, d10, d11, d39, h18, l2, l24, l28

### 10. De plek is niet wat de naam belooft
- **Wat:** Luna Seca (Kratervallei) zonder krater, Cumbia Canyon (Kloven) zonder kloof, Mesa Perdida (Tafelberg) zonder tafelberg, Malbeca zonder ranken, Station Unknown zonder hoop, Igapó Forest (Verdronken Woud) zonder bomen in het water, een Hormiga Fields (Krimpwereld) op gewone schaal.
- **Oorzaak:** De tien plekken kregen een kaart, maar geen eigen blikvanger.
- **Aanpak:** Per plek één groot ding dat de naam waarmaakt, en de kaart daaromheen.
- **Werk:** groot, per plek een ontwerp. **Voorstel:** Doen, één voor één; jij kiest de volgorde.
- Bevindingen: b2, b14, b28, b29, b32, b37, d34, e1, e37, l20

### 11. Dorpen zijn kaal
- **Wat:** San Picante, Switi Moksi City, Rio de Saudade, Astrazonas en Puerto Siesta (Haven) hebben huizen en een pad, en verder bijna niets: geen kramen, was, bloembakken, bankjes of vlaggen.
- **Oorzaak:** Ze zijn gemaakt vóór je regel over versieren en vol zetten.
- **Aanpak:** De spullen van La Caltura r9 hergebruiken en er per stad een paar eigen bij maken.
- **Werk:** middel. **Voorstel:** Doen na de randen en het gras.
- Bevindingen: b21, c16, c26, d28, d31, e30, l18, l23

### 12. Binnenkanten horen bij Hoenn
- **Wat:** De boomhut van Fortree, met een boomstam dwars door de kamer, zit in 38 huizen: treinwagons, flats en berghutten. Daarnaast delen ruim honderd huizen drie kamers van Emerald.
- **Oorzaak:** Tijdelijke kamers uit sielo_wereld.py.
- **Aanpak:** Eerst de boomhut vervangen door gewone kamers, daarna eigen kamers per streek volgens de stijl van interieurs ronde 3.
- **Werk:** klein voor de boomhut, groot voor de rest. **Voorstel:** Boomhut nu, de rest na je oordeel over ronde 3.
- Bevindingen: g0, g1, g2, g3, g4, g5, g6, g7

### 13. Schermen die nog Emerald zijn
- **Wat:** Het dialoogvak, het ja/nee-vak, de starterkeuze, het kader van Fly en Town Map, het zoekscherm van de Pokédex en de plaatsnaambordjes. Een nieuw spel begint ook nog met de toespraak van Birch.
- **Oorzaak:** Nog niet aan toe gekomen in de interface-fase.
- **Aanpak:** Dialoogvak eerst: dat zie je het vaakst, en er liggen al drie schetsen (A, B, C).
- **Werk:** middel per scherm. **Voorstel:** Dialoogvak nu.
- Bevindingen: k0, k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20, k21, k22, k23, k24

### 14. Mensen, Pokémon en deuren
- **Wat:** 390 van de 439 mensen dragen nog kleren uit Hoenn, in de sneeuw loopt iedereen in zomerkleren, en de Pokémon hebben een veel donkerder rand dan de mensen. Deuren gaan nergens open.
- **Oorzaak:** Bekend werk dat nog niet gedaan is.
- **Aanpak:** Eén warm geklede bewoner voor de sneeuw, de zwarte rand van de Pokémon verzachten, en vier deurtypes laten opengaan.
- **Werk:** klein (rand, sneeuw) tot groot (alle kleren). **Voorstel:** De kleine stappen nu, kleren via je vel met trainers.
- Bevindingen: j4, j11, j12, j13, j14, j15, j16, j17, j18

## Voorgestelde volgorde
1. **Eén plek in de code, overal zichtbaar:** randen (1), hoog gras en graseffect (7), bruggen (9), losse fouten (2), de boomhutkamer (12).
2. **La Caltura als voorbeeldstad** met de huizen van r9 en een vaste kleurset (5, 3), zodra Jordi r9 goedkeurt; daarna de andere steden, meteen met versiering (11).
3. **De naamgevers** (10), één plek per keer, met nieuwe kliffen en oevers (6, 8).
4. **Bijzondere gebouwen met volume** (4), piramide en waterval eerst.
5. **Schermen en figuren** (13, 14) los ervan, dialoogvak eerst.

## Kleurvlekken, gemeten
Aandeel pixels dat na de GBA-omzetting zichtbaar anders is, met tussen haakjes het aantal cellen met minstens 12 zulke pixels. Er passen 13 paletten op een kaart; de laatste kolom is wat de tekening vraagt.

| Kaart | Zichtbaar anders | Paletten gevraagd |
|---|---|---|
| Salterra | 1,10% (245) | 51 |
| Malos Aires / Malos Aires 2 | 0,78% (231) / 0,68% (228) | 54 / 56 |
| Astrazonas | 0,61% (145) | 44 |
| La Caltura | 0,44% (162) | 61 |
| Las Ruincas | 0,32% (78) | 37 |
| Switi Moksi City | 0,21% (60) | 34 |
| Helado Heights | 0,19% (54) | 42 |
| Canopia | 0,16% (98) | niet genoteerd |

## Ongebruikte bestanden
643 afbeeldingen (±21,7 MB in de repo) in `graphics/` en `data/tilesets/` hebben geen verwijzing in de code, waarvan 77 los in de hoofdmap van `graphics/`. Ze komen niet in de ROM, dus het is alleen rommel; niets verwijderd.

## Cijfers per kaart
| Plek | Cijfer | Oordeel |
|---|---|---|
| Binnen: boomhut | 2 | Een boomhut uit Fortree met een stam door de kamer, gebruikt voor treinwagons, baksteenhuizen, berghutten en golfplaathuizen; dat klopt nergens behalve in de jungle. |
| Interface (`docs/concept/interface/visueel_r1/nog_oud.png`) | 2 | Verzameling van wat nog oud is: dialoogvak, starterkeuze, klok, ja/nee-vak. |
| Deuren (`graphics/door_anims`) | 3 | Volledig Hoenn, Kanto en Frontier; geen enkele deur van Sielo. |
| Hormiga Fields | 3 | Nee: een gewone bosweide met tien losse reuzenstickers; het gekrompen-zijn is nergens te voelen. |
| Machu Pikachu (League) | 3 | Nee: de belangrijkste plek van de game is een groot leeg grasveld met een platte tempel van tien cellen breed. |
| Garganta Falls | 3 | De blikvanger van Sielo is het minst af: gestreepte rechthoeken, zwevende nevel, een oeverlijn midden in het water en een pad onder bomen. |
| Astrazonas | 4 | Goede dorpsopzet met een sterke gym, maar de maloca en de vijver tonen duidelijk verkeerde tegels. |
| Azul Strait | 4 | Afwisselend idee, maar rotsenslingers, effen ondieptes, wrak en rotspoort lijken uit een andere game. |
| Bajada Path | 4 | Als idee sterk (van sneeuw naar gras), maar jungle tegen sneeuw en de verticaal doorgesneden klifstroken ogen als een montagefout. |
| Binnen: Center boven | 4 | Verdieping met drie verlaten verbindingsbalies. |
| Binnen: huis 1 | 4 | Gewone Emerald-kamer, geen link met de gevels van Sielo. |
| Binnen: huis 2 | 4 | Gewone Emerald-kamer met een lege vloer; doet ook dienst als het grote gebouw in La Caltura. |
| Binnen: huis met bed | 4 | Gewone Emerald-kamer, vloer grotendeels leeg. |
| Gnometopia (Fairy Wereld) | 4 | De kleur is sterk, maar de reuzenbloemen en paddenstoelen zijn plat en het pad is een symmetrische zeshoek. |
| Hielo Viejo (Gletsjer) | 4 | De ijskliffen zijn mooi, maar de rand van platte ijsspitsen, haakse paden en de boom voor de grot breken de kaart. |
| Placeholder Town (Glitch City) | 4 | Leest als een standaard leeg testdorp met vier huizen in een vierkant. |
| Graseffect en surfen (`graphics/field_effects/pics`) | 4 | Het graseffect is van een andere game dan het gras; de rest is gewoon Emerald. |
| Malos Aires | 4 | Center, Mart en gym zijn goed ontworpen, maar juist de havendingen (schip, kranen, containers, vuurtoren) zijn platte zijaanzichten en de gym zit vol kapotte tegels. |
| Interface (`docs/concept/kaarten/regiokaart/in_de_game.png`) | 4 | Regiokaart: de kaart is van Sielo, het scherm eromheen is Emerald; de kleuren van de kaart botsen met de donkere menu's. |
| Painted Mountains (Kleurenberg) | 4 | De gekleurde banden zijn een leuk idee, maar het is een vlakke zandvlakte met vier lage muurtjes in plaats van een berg. |
| Terrazul (Kloofdorp) | 4 | Leesbaar, maar kaal: vier stroken geel gras tussen drie rechte klifbanden met losse huizen, en niets dat op een kloof lijkt. |
| Cumbia Canyon | 4 | Er is geen kloof te zien: drie gelijke lage klifbanden in een open zandvlakte, onderaan rechthoekige eilanden. |
| Buenas Tazas (Koffiedorp) | 4 | Nette bouwstenen, maar een gewone route met huizen: tegelveldjes als koffie, twee rechte klifbanden en een boomraster als rand. |
| Luna Seca | 4 | Eigen kleur, maar het is geen krater: twee rechte klifbanden in een kader van ruim 300 dezelfde keien, met een platte meteoriet als blikvanger. |
| Blackout Bog (Onweersmoeras) | 4 | Goede vlekvorm van de poelen, maar drie losse brugstukjes op het pad zijn zichtbaar kapot en een moeras is het nauwelijks. |
| Orilla Walk | 4 | Herkenbare route, maar kaal: een raster van bomen en rotsen als rand, één klif dwars over de hele kaart en veel leeg geel gras. |
| Temple of Change (Psychic Tempel) | 4 | Leest als een gewone route met een groen filter; niets behalve de platte tempel zegt Psychic of heilig. |
| Riel Road | 4 | Kale route waar het spoor dwars door bomen en keien van de rand loopt. |
| San Picante | 4 | Een groot kaal zandveld met kopieën van drie huisjes en één goede gym; ver onder La Caltura r8. |
| Station Unknown | 4 | Goed thema met mooie wrakken, maar er is geen hoop: ruim 250 losse kopieën van drie schrootpoppetjes op een raster. |
| Dientes Blancos (Sneeuwtoppen) | 4 | Drie evenwijdige klifstroken met uitgestrooide dennen en keien; leest als vulling en niet als bergtoppen. |
| Soort: hoog gras | 4 | Eén strook die op elke kaart alleen omgekleurd is en als rijen gewas leest in plaats van een veld. |
| Soort: schaduwen (dwars door alles) | 4 | Vijf verschillende manieren van schaduw door elkaar, soms op één scherm. |
| Soort: water, oevers, watervallen en bruggen | 4 | Eén golfje in een vast raster over meer, rivier en zee; watervallen zijn streeppatronen en de steigers hebben te veel naden. |
| Mesa Perdida | 4 | Leesbaar, maar een liniaalrechte rivier, bijna gespiegelde kliffen en geen tafelberg te zien. |
| Último Puerto (Vissersdorp) | 4 | Koepelhuizen aan een leeg strand; niets behalve twee kale steigers zegt dat hier gevist wordt. |
| Malbeca | 4 | Een nette maar gewone groene route; de naamgever, de wijngaard, is een raster van 8 px-plantjes. |
| Dulce Dunes (Woestijnroute) | 4 | De route zelf klopt, maar de rand van op elkaar gestapelde cactussen oogt als totempalen en breekt het beeld. |
| Bajada Path 2 | 5 | Mooi hoogteverschil in het midden; de zijkanten en de losse rechthoekige poelen breken het. |
| Binnen: Mart | 5 | De Emerald-winkel, elf keer hetzelfde. |
| Binnen: Pokémon Center | 5 | Het Emerald Center, dertien keer hetzelfde, terwijl de gevels buiten per stad verschillen. |
| Binnen: huis speler | 5 | Hoenn-huis in een baksteenhuis van La Caltura: netjes, maar zonder iets van Sielo in de kamer waar het spel begint. |
| Binnen: lab | 5 | Lab van Birch, alleen als Stock_Lab in gebruik (niet in de wereld). |
| Binnen: slaapkamer | 5 | Herkenbare slaapkamer uit Emerald; past niet bij de buitenwereld maar stoort als kamer niet. |
| Pincho Road (Cactuswoestijn) | 5 | Beste van de vier woestijnkaarten door de cactusbosjes, maar met dezelfde kapotte rand en veel leeg zand. |
| Meltwater Cave (Gletsjergrot) | 5 | De rivier maakt er een echte plek van, maar ijsblokken zweven in het niets of op de wand en het water komt nergens vandaan. |
| Puerto Siesta | 5 | Net dorp met goede huizen, maar steiger en boot kloppen niet en alles is dun gestrooid. |
| Poncho Pass (Hoge Pas) | 5 | Speelbaar en duidelijk, maar grotendeels dezelfde sneeuwkaart als Dientes Blancos met een rechthoekig vijvertje en een doodlopende tak. |
| Alto Bay (Hoog Meer) | 5 | Mooi plan (een pad rond een meer met eilanden), kapotgemaakt door losse steigerstukjes en foute brugeinden. |
| Mirror Cave (IJsgrot; Helado Heights) | 5 | Kamers kloppen als grot, maar de kaart is voor bijna twee derde effen middenblauw en de spiegelwand is een platte strook. |
| Inti Trail 2 | 5 | De hoofdkliffen zijn goed, maar de kaart is een kale grijze vlakte met zwevende klifstukken en een zwembadvijver. |
| Inti Trail 3 | 5 | Mooie sneeuwtop en opbouw naar een doel, maar het doel zelf is een plat vooraanzicht en de poort staat naast het pad. |
| The Stargazer (Kratergrot; Luna Seca) | 5 | Goed idee met zwevende rotsen, maar de magenta nevel in 1 px-dambord ruist en trekt meer aandacht dan het pad. |
| Canopia, boven | 5 | Sterk idee met goede dieptewerking, maar de randkleuren verspringen per tegel en de bovenkant is een kaal herhaald patroon. |
| Tango Coast (Kustpad) | 5 | Bruikbare kustroute met goede bouwstenen, maar de rand is een raster en de zee een leeg vlak. |
| La Caltura | 5 | Leesbare Pokémon-stad met nette losse tekeningen, maar met frontale huizen in vaste rijen en gondels zonder kabel; r8 lost het grootste deel op en deze versie is dus verouderd. |
| Geyser Grotto (Lagunegrot; Locro Lagoon) | 5 | Oevers en wanden kloppen, maar een vol rood vlak met kleine geisers en bijna lege eilanden leest als lava en is kaal. |
| Marea Coast | 5 | Duidelijke route met lus, maar rand, grasstroken, blokeiland en steiger zijn mechanisch. |
| Chocolago (Meren) | 5 | Prettige herfstkleuren, maar de meren zijn klein en rechthoekig en de huizen dragen sneeuw. |
| Shady Woods | 5 | Degelijke route; de dichte bosklonters zijn goed, de rand en de losse boompjes maken er geen woud van. |
| Copa Cabaña (Oerwouddorp) | 5 | Sterk en eigen idee (dorp op de boomkruinen), maar de kleurvakken hebben blokranden en vier bruggen komen tegen een gebouw uit. |
| Rocoto Road | 5 | Leesbare route, maar grote lege vlakken met los verspreide keien en twee rode poelen als badkuip. |
| Salterra | 5 | Sterk idee en de meeste eigenheid van dit pakket, maar in de ROM zitten zichtbare kleurvlekken in station, treinen en watertoren, en de rand en de poelen zijn hoekig. |
| Soort: bijzondere gebouwen | 5 | Huacasa, station, winkelgebouw en kabelstation passen; fabriek, trappenpiramide, sterrenkoepel, vuurtoren en veerboot zijn vlakke vooraanzichten. |
| Soort: bomen en struiken | 5 | De gewone boom is netjes maar bestaat in één vorm, overal alleen omgekleurd; drie andere bladstijlen staan ernaast. |
| Soort: borden, lantaarns, kramen, fonteinen en klein spul | 5 | Goed getekend maar te weinig en van een oudere ronde dan La Caltura r8; op vrijwel alle kaarten is het bordje het enige gemaakte ding. |
| Soort: rotsen en keien | 5 | Eén kei in twee vormen voor de hele wereld, met rechte onderkant; de losse grote rotsen (meteoriet, paddenstoelrots, rotspoort, zoutkegel, ijsspits) komen elk uit een andere stijl. |
| Soort: voertuigen en machines | 5 | Wagons en locomotief zijn goed; boten, kranen en schoorsteen zijn platte zijaanzichten. |
| Soort: woonhuizen | 5 | Acht families uit minstens vier tekenrondes; hutten, steenhuizen, golfplaat- en pannendakhuizen horen bij elkaar, de flats met plat dak (La Caltura (Startstad), San Picante (Woestijndorp), Malos Aires) vallen eruit en geen enkel huis in de ROM heeft het niveau van La Caltura r8. |
| Midnight Line (Spooktunnel) | 5 | Nette eilanden en planken, maar niets op het beeld zegt trein of spook en bruggen en ladders liggen los op de grond. |
| Switi Moksi City | 5 | Nette losse onderdelen en een sterke gym, maar het is een dorp in een weiland, geen City. |
| Igapó Forest | 5 | Leuke vlonderkaart qua opzet, maar het grote meer is leeg en de vlonderhoeken passen niet op elkaar. |
| Yerba Road (Watervalroute) | 5 | Goede route-indeling, met een zichtbare zaagtandfout in het pad en een frontale fabriek. |
| Cloud Concourse (Wolken) | 5 | Goede wolkenplateaus met echte hoogte, maar bijna alles erop is wit op wit en de regenbogen zijn platte vlaggen. |
| Altiplano Trail | 6 | Geloofwaardige hoogvlakte met een herkenbaar plan, maar leeg aan de bovenkant en met een plateau zonder zijkanten. |
| Azul Strait onder water | 6 | Mooie sfeer en gevulde bodem, bedorven door de blokkerige afgrondrand en een paar vlakke symbolen. |
| Bajada Path 3 | 6 | De rijkste laag van de afdaling, met een paar losse eindjes (steigertje, klifstomp, bron in een doos). |
| Bajada Path 4 | 6 | Geloofwaardige overgang naar de jungle; de platte reuzenbloem en het steigerstukje vallen uit de toon. |
| Corriente Walk | 6 | De beste gewone route van dit pakket: rivier met diagonaal verloop, twee paalwoningen en een logisch rondje. |
| Figuren (`graphics/pokemon (overworld)`) | 6 | Leesbaar en goed van volume, maar HGSS-stijl naast Emerald-mensen. |
| Malos Aires 2 | 6 | Geloofwaardige heuvelwijk met drie lagen, wel saai herhaald en met rommelige klifbrokken aan de kust. |
| Inti Trail | 6 | Overtuigende bergroute met kleurlagen, maar de zijkanten van de berg en de lucht eromheen vallen door de mand. |
| Interface (`graphics/object_events/pics/misc`) | 6 | Alleen de Poké Ball ligt echt op de kaarten (207 keer); de rest is reserve uit Hoenn, Kanto en Ungrounded (giant_wailord.png is viervoudig opgeblazen, maar staat nergens). |
| Las Ruincas | 6 | Geloofwaardige, verzorgde stad met een sterk centrum, maar omlijst door een rasterplantage en bijna spiegelbeeldig opgezet. |
| Locro Lagoon | 6 | Herkenbaar en sfeervol gebied met een grillig meer; de effen witte zandbanken en de rand van losse keien halen het omlaag. |
| Nevado Pass | 6 | Goed idee (van droog gras naar sneeuw) en de leukste route van het pakket, maar het pad stopt voor de grot en de sneeuwvlekken zijn plat. |
| Rio de Saudade | 6 | De koepels, het Center en de Heracross-gym horen bij elkaar en hebben volume; de stad zelf is te leeg. |
| Outer Sielo (Ruimte) | 6 | Sterkste sfeer van de bijzondere gebieden: rotsplateaus met echte diepte; de gebouwen en apparaten zijn er plat in gezet. |
| Soort: kliffen, hoeken en trappen | 6 | Bovenrand, voet en trap zijn overal dezelfde goede set; het stenenpatroon is zwaar omlijnd en overal gelijk, en zijwanden ontbreken. |
| Soort: paden en randen | 6 | Klinkers en flagstones zijn mooi en horen bij elkaar; het zandpad is te vlak en in de droge en strandgebieden nauwelijks te onderscheiden. |
| Rusty Rails (Spoortunnel; Altiplano Trail) | 6 | Leest als mijn door sporen en rotswand, maar zweeft: geen grotwand, geen plafondrand en bijna geen mijnspullen. |
| Voorstel Pokémon-gebouwen (`docs/concept/kaarten/pokegebouwen/gebouwen_vel_r1.png`) | 6 | De vijf gebouwen die alleen ronde 1 kregen lopen achter op de drie van ronde 2. |
| Aguarriba | 6 | De mooiste opzet van de zes (rivier met drie vallen, bruggen, huizen op terrassen), maar vier straten lopen dood op een onzichtbare muur. |
| Shroomville (Zwammenrijk) | 6 | Meeste eigen sfeer van de zeven; mintgroen water is erg fel en de grond is leeg voor een zwammenrijk. |
| Figuren (`graphics/object_events/pics/people`) | 7 | Technisch één geheel: alle 57 gebruikte figuren zijn echt Emerald-formaat (14-16 breed, volwassenen 18-21 hoog met voeten op rij 30, kinderen 14-17), alleen de kleren zijn nog Hoenn. |
| Islas Curiosas (Galápagos) | 7 | Sterkste kaart: grillige eilandvorm, eigen kleur en paalwoningen met diepte. |
| Gyms (`docs/concept/kaarten/gyms/gyms_in_de_stad.png`) | 7 | Laat goed zien dat de gyms passen; één van de acht beelden is verouderd. |
| Helado Heights | 7 | Beste kaart van dit pakket: een echt dorp met een gym als blikvanger; de rand, de ijsspitsen en een paar vlekken zijn wat eruit valt. |
| Interface (`graphics/berries en berry_trees`) | 7 | Emerald-stijl en onderling gelijk, maar er staat nergens in Sielo een bessenboom (alleen twee op de testkaart). |
| Interface (`docs/concept/interface/menus_r1/pokedex_in_de_game.png`) | 7 | Pokédex: goed, behalve het zoekscherm dat nog de oude indeling heeft. |
| Interface (`docs/concept/interface/menus_r1/opties_in_de_game.png`) | 7 | Opties: goed, maar de keuze Frame laat nog twintig witte Emerald-kaders zien. |
| Interface (`docs/concept/interface/menus_r1/trainerkaart_in_de_game.png`) | 7 | Trainerkaart: goed kader, maar met de badges van Hoenn en Brendan. |
| Canopia | 7 | Beste kaart van het pakket: echt dicht woud met reuzenbomen; slordigheden zitten in de watervalhoek. |
| Mercanoa | 7 | Beste van de zes: een samenhangend paalwoningdorp rond een maloca, dicht begroeid en met vlonders die kloppen. |
| Soort: Pokémon Center en Mart | 7 | Duidelijk herkenbaar per streek en één familie door luifel, bal en schuifpui; wel fouten door tegelbudget en twee verschillende sets in Puerto Siesta en San Picante. |
| Soort: grotmonden en deuren | 7 | Grotmond is een vaste, goede set in de kleur van de klif; boog leest als gladde tunnelpoort. Deuren zijn consequent, op enkele grote bouwwerken na. |
| Silent Ruins (Verlaten Ruïnes) | 7 | Beste kaart van dit pakket: leest meteen als overgroeide ruïne en heeft echte hoogteverschillen. |
| Voorstel La Caltura r9 (`docs/concept/kaarten/lacaltura/r8/midden.png`) | 7 | Goede stad met een sterk plein; de terrassen erboven zijn leger en herhalen dezelfde huizen. |
| Voorstel La Caltura r9 (`docs/concept/kaarten/lacaltura/r8/gebouwen.png`) | 7 | Eén familie gebouwen in de kijkhoek van Emerald; de stations en het baksteenhuis blijven achter. |
| Voorstel interieurs r3 (`docs/concept/kaarten/interieur/r3/zout.png`) | 7 | Eigen, mooie kamer; een paar spullen zijn half af. |
| Astrazonas (gym) | 8 | Sterk en eigen: plateaus in de ruimte rond een zwart gat; nevel en onderrand zijn het minst uitgewerkt. |
| Cueva Club (Discogrot; Poncho Pass) | 8 | Volle, eigen plek met een echte blikvanger; alleen wat stalagmieten op de rand zijn slordig. |
| Interface (`graphics/items/icons`) | 8 | Eén stijl: 24x24, zwarte rand, zelfde licht. |
| Interface (`docs/concept/interface/menus_r1/status_in_de_game.png`) | 8 | Status: goed, alleen het vastgehouden item zit krap op de moveknop. |
| Interface (`docs/concept/interface/menus_r1/pc_in_de_game.png`) | 8 | Pc: goed; de handcursor is nog het gele Emerald-handje. |
| Interface (`docs/concept/interface/menus_r1/opslaan_in_de_game.png`) | 8 | Opslaan: hoort bij het startmenu. |
| Interface (`docs/concept/interface/r3/interface_r3.png`) | 8 | Gevecht: nieuwe stijl, op het grijze info-knopje na. |
| Salterra (gym) | 8 | Geloofwaardige gymzaal in Emerald-stijl; doorgangen missen alleen een zijkant. |
| San Picante (gym) | 8 | Warm en vol, met ovens als blikvanger; vloer en muur liggen dicht bij elkaar in kleur maar hebben overal een lijn. |
| Soort: gyms | 8 | Acht gyms met één poort en echt volume; de huisstijl waar de rest naartoe moet. Alleen de schaduwen kloppen niet. |
| Switi Moksi City (gym) | 8 | Rijkste zaal met echte terrassen en een sterk licht-donkereffect; erg druk, maar het pad blijft leesbaar. |
| Voorstel La Caltura r9 (`docs/concept/kaarten/lacaltura/r8/rand.png`) | 8 | Geloofwaardige Pokémon-stad in de bedoelde stijl, met een volle markt. |
| Voorstel La Caltura r9 (`docs/concept/kaarten/lacaltura/r8/bodem.png`) | 8 | Het levendigste deel: rivier, markt en dorp lopen logisch in elkaar over. |
| Voorstel La Caltura r9 (`docs/concept/kaarten/lacaltura/r8/spullen.png`) | 8 | Netjes en in één stijl; alleen het kleed is plat. |
| Voorstel Pokémon-gebouwen (`docs/concept/kaarten/pokegebouwen/gebouwen_r2.png`) | 8 | Sipmate, Ludicolo en Glyptitan (ronde 2) staan overtuigend tussen de gyms. |
| Voorstel Pokémon-gebouwen (`docs/concept/kaarten/pokegebouwen/claydol_r3.png`) | 8 | Claydol ronde 3 is recht van voren en ruimtelijk; het mos ligt nu goed. |
| Voorstel Pokémon-gebouwen (`docs/concept/kaarten/pokegebouwen/in_de_stad_r2.png`) | 8 | In de montage horen de gebouwen echt in deze wereld. |
| Voorstel interieurs r3 (`docs/concept/kaarten/interieur/r3/center.png`) | 8 | Rijk Pokémon Center met diepte dat duidelijk bij de nieuwe stijl hoort; alleen klein oppoetswerk. |
| Voorstel interieurs r3 (`docs/concept/kaarten/interieur/r3/wever.png`) | 8 | Warm, vol en herkenbaar Andes-huis; alleen het bed is slecht te lezen. |
| Gyms (`docs/concept/kaarten/gyms/gyms_vel.png`) | 9 | De beste assets van het project: acht verschillende gebouwen met volume en één herkenbaar motief. |
| Interface (`docs/concept/sprites/huacasa/overworld/af/huacasa.png`) | 9 | Past: kijkhoek van boven, volume, mos, geen effen vlak. |
| Interface (`docs/concept/interface/menus_r1/start_in_de_game.png`) | 9 | Startmenu: maatstaf van de nieuwe stijl. |
| Interface (`docs/concept/interface/menus_r1/tas_in_de_game.png`) | 9 | Tas: hoort duidelijk bij de rest. |
| Interface (`docs/concept/interface/menus_r1/winkel_in_de_game.png`) | 9 | Winkel: zelfde familie als de tas. |
| Interface (`docs/concept/interface/menus_r1/team_in_de_game.png`) | 9 | Team: hoort bij de rest. |
| Interface (`docs/concept/interface/menus_r1/relearner_in_de_game.png`) | 9 | Move relearner: hoort bij de rest. |
| Interface (`docs/concept/interface/menus_r1/naamscherm_in_de_game.png`) | 9 | Naamscherm: hoort bij de rest. |
| Interface (`docs/concept/interface/jukebox/scherm.png`) | 9 | Jukebox: eigen karakter en toch dezelfde familie. |
| Interface (`docs/concept/interface/hoofdmenu/hoofdmenu.png`) | 9 | Hoofdmenu: past bij titelscherm en menu's. |
| Rio de Saudade (gym) | 9 | Beste zaal van het pakket: vrolijk, vol en meteen duidelijk wat een praalwagen, trommel of vloer is. |
