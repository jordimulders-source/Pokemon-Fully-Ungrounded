# Opdracht voor de tekenaars van ronde 6

**Jordi (30 dec):** "Het is vet om de achtergronden zoveel mogelijk uniek te maken"; "dan wil ik echt ontzettend veel backgrounds. Pokemon games draaien om de battles en romhacks die dat dynamisch doen worden vaak zeer goed ontvangen".

Eerdere oordelen van Jordi, letterlijk; dit is de lat:
- "Zorg ervoor dat de graphics consistent zijn, dat er geen dingen overlappen en dat de speler echt een wauw gevoel erbij krijgt, gba limieten moeten we gaan opzoeken wat er grafisch allemaal mogelijk is"
- "het lijkt soms een niet gedefinieerd genoeg", "soms te rechte lijnen in de lucht, of teveel geometrische vormen", "beetje vlekkerig, bijv de boom" (vormen uit ruis), "de silhouetten vind ik niet zo mooi"
- Over de versie die hij koos (jungle en Helado in de ROM): bergen "grootser", bomen "het mooist", waterval "het meest indrukwekkend"
- "gebaseerd ook op onze maps"; beweging: "leuk zolang het niet teveel afleidt"
- Salterra: losse witte platen in blauw water las als "ijszee"; de nieuwe versie met doorlopende ribbels "veel beter". Dus: een plek moet in een oogopslag zijn wat hij is.

## Zo werk je
1. Bekijk `docs/concept/gevechtsachtergronden/r6/kaart/<Kaart>.png` (onze eigen kaart: kleuren, planten, rotsen, water) en `beeld/jungle_dag.png`, `beeld/helado_dag.png`, `beeld/salterra_dag.png` (de lat).
2. Lees `tools/grounded/gevechtsachtergronden.py`: `Scene`, `k`, `helling`, `kring`, `banden`, `platform`, `bergkam`, `wolk` (ronde wolken), `korst`, `heel`, `grens`, en de scenes als voorbeeld. Niet wijzigen; importeer eruit.
3. Schrijf je scenes in je eigen groepsbestand, met `SCENES = [...]`; functienaam = naam van de scene. Draai `TMPDIR=<jouw submap in de scratchpad> python3 bouw.py <groep> [scene]` en bekijk elk beeld vergroot. Itereer tot het echt goed is, minstens vier rondes kijken per scene.

## Vaste regels
- 256x112, loopt horizontaal rond. Horizon op lijn 48, licht van linksboven. Platforms `FOE` en `ME` op dezelfde plek en grootte, met `platform()`, in het materiaal van de plek; hun vlak blijft rustig genoeg om een Pokémon op te lezen. Niets half achter of voor een platform.
- Onder de tekstbalkjes staan de tegenstander (rond x 176, y 20 tot 66) en de eigen Pokémon (x 64, y 50 tot 112): het mooiste onderdeel hoort daar niet precies achter te verdwijnen. Balkjes: linksboven (x 0-120, y 15-36) en rechtsonder (x 125-240, y 77-108).
- Drie kleurstanden: dag, avond, nacht; elk een eigen sfeer, 's nachts leesbaar.
- Per 8x8-tegel hoogstens 15 kleuren uit een van vier paletten. "Vervangen pixels" zo dicht mogelijk bij 0. Hoogstens 60 kleuren samen.
- Minstens een ding dat beweegt en bij de plek hoort: `kring` (water, vuur, lampen, lichtjes), `banden` (wolken, golven, hittetrilling), `deeltjes` (zand, blad, vlok, stof). Een band beweegt alles op die lijnen; wat daarboven uitsteekt breekt.
- Vormen zijn getekend: duidelijke contour, lichtkant, schaduwkant, duidelijke voet op de grond. Geen ruisvlekken, geen losse pixels, geen tegelblokjes in een andere kleur, geen platte silhouetten, geen liniaalrechte strepen.
- Grote vormen eerst: elke scene heeft een herkenbaar hoofdmotief, en geen twee scenes hebben dezelfde opbouw (dus niet telkens bergkam + vlakte).
- Geen dieren, mensen of gebouwen die niet op onze kaart staan.
- Raak alleen je eigen groepsbestand en de uitvoer ervan aan. Niet committen, geen CHANGELOG, geen build.
- Verslag: per scene een zin wat je ziet en wat er beweegt, tegels en vervangen pixels, en eerlijk wat je zelf nog zwak vindt.

## Detailronde (30 dec, na Jordi's feedback in de galerij)
**Jordi, letterlijk:** "qua concept is het alloemaal uitstekend, vooral detailwerk nog". Dus: compositie, hoofdmotief en kleuren blijven; alleen de afwerking.
- Dulce Dunes (bijna): "ja wederom verandert alles te furieus en te snel van kleur, moet bij de avond de zon niet wat meer onder zijn en ergens anders staan, voor alle mappen checken misschien?"
- Orilla Walk (goed): "gras beweegt te snel van kleur en niet overal hoeft er iets door d elucht te vliegen he, hier bijv niet, check dat goed per route"
- Pincho Road (bijna): "rotsen zijn een beetje gek, cactussen ook iets te geometrisch rechthoekig"
- Kloven (opnieuw): "inkleuring links rotsen niet mooi, rechts ook te rechthoekig, idee verder goed, water iets rustiger."
- Marea Coast (bijna): "planken links en bomen rechts iets mooier, iets meer definitie"
- Igapó Forest (bijna): "het houten wandelpad is nog niet helemaal netjes"
- Garganta Falls (bijna): "het schuim staat iets te stil, ziet er gek uit"
- Dientes Blancos (bijna): "wolken die deels bewegen en deels stil staan is een beetje gek"
- Altiplano Trail, Nevado Pass, Painted Mountains (bijna, zonder tekst)
- Goed zonder opmerking: Canopia v2, Astrazonas, Shady Woods, Locro Lagoon, Azul Strait v2: niet veranderen (Shady Woods: alleen de zon).

**Regels voor deze ronde**
- **Tempo:** rustig. Gras, zand, glans en glinstering: tempo 24 tot 40 per stap, met weinig kleurverschil tussen de standen; open water 16 tot 24; alleen een echte waterval sneller (8 tot 10). Zet `s.zacht = True`: kringen met tempo 8 of trager vloeien dan over in plaats van te springen (werkt in game en galerij).
- **Deeltjes:** alleen als er op die plek echt iets vliegt. Weg: `s.deeltjes = (0, 0, 0, 0, [(0, 0, 0)] * 3)`. Zachtjes blijven: zand in Dulce Dunes, sneeuw op Dientes Blancos, opspattende nevel bij Garganta Falls. Verder nergens in de scenes van deze ronde.
- **Zon:** 's avonds laag bij de horizon, op een andere plek dan overdag en deels achter het landschap; groter en warmer. 's Nachts een maan, weer elders. Zo: `s.anders = {1: avondbeeld, 2: nachtbeeld}`, elk een volledig beeld (112x256) met dezelfde kleurnummers. Bouw de scene met de zon als parameter, zodat alleen de hemellichamen verschillen. Tegels samen onder 640.
- **Nieuwe versie = nieuwe scenenaam** (`kloven_2`, `hoogvlakte_3`) en een nieuwe functie; de vorige versies moeten bit voor bit hetzelfde blijven (vergelijk `beeld/` voor en na).

## Reeks 2 (30 dec): dromerige werelden, grotten, spannende plekken en gyms
Reeks 1 is helemaal goedgekeurd ("ontzettend goed"). Dit is nu de lat; bekijk deze beelden vergroot voordat je begint: `beeld/kloven_2_dag.png`, `cactuswoestijn_2_dag.png`, `waterval_2_dag.png`, `kleurenberg_4_dag.png`, `sneeuwtoppen_5_dag.png`, `verdronkenwoud_4_dag.png`, `kosmos_dag.png`. Alles hierboven blijft gelden (ook tempo, deeltjes en zon uit de Detailronde).

**Wat Jordi afkeurde en wat hielp. Voorkom dit meteen in versie 1:**
- Rechte onderkant of bovenkant van wolken: altijd golvend en onregelmatig. Grens tussen een stilstaand en een bewegend stuk verstoppen: aan beide kanten 2-3 lijnen in precies dezelfde effen kleur.
- "wolken die deels bewegen en deels stil staan is een beetje gek".
- "te furieus en te snel van kleur" en daarna "water beweegt helemaal niet meer". Dus: grote vlakken houden een vaste kleur; alleen losse golflijntjes, glansjes of lampjes bewegen, met genoeg contrast, tempo 24-38 (waterval 8-11), `s.zacht = True`. Rustig water = golfjes die 2 pixels op en neer gaan (`hoogvlakte_4`, `verdronkenwoud_4`).
- "te effen" (vloer, platform, sneeuw) en ook "te vlekkerig": ingetogen tekening in 2-3 tinten dicht bij de grondkleur, met vormen die iets voorstellen (scheurtjes, kiezels, naden), nooit ruis of vegen.
- "teveel geometrische vormen", "te rechthoekig": geen blokjespatroon, geen bakstenen stenen, geen schaduw als blokje per laag.
- "berg in het midden is een vlek geworden": elk ding heeft een duidelijke vorm, lichtkant, schaduwkant en voet.
- "de bergen lijken nu teveel los", "de lijn sluit niet echt goed aan": achtergrond, midden en grond lopen in elkaar over; geen donkere afsnijlijn waar iets op de grond komt.
- "niet consistent qua hout om de brug heen": hetzelfde materiaal overal dezelfde tinten, randen en dikte.
- "niet overal hoeft er iets door de lucht te vliegen": deeltjes alleen als het bij de plek hoort.
- Randen op x 255/0 laten aansluiten.

**Binnen en onder de grond** is er geen dag en nacht: gebruik in alle drie de standen dezelfde kleuren, dus het verloop en elke kleur drie keer gelijk. Uitzondering gyms: daar is stand 2 ("avond") de kleurstelling bij de LAATSTE Pokemon van de trainer, zoals bij `kosmos` (kijk hoe die functie dat instelt). Maak die spannender, met dezelfde vormen. De horizonregel (lijn 48) geldt dan voor de rand tussen achterwand en vloer; een gebouw heeft een echte achterwand en een vloer in perspectief.
**Geen mensen of Pokemon in beeld.** Verzin geen dingen die niet op de kaart staan; de kaart is de bron. Geen tekst of letters.
- Galerij niet bijwerken terwijl Jordi aan het beoordelen is: de pagina herlaadt dan en zijn zin breekt af (30 dec, Gnometopia).

## De poort (Jordi, 30 dec): plat en vlekkerig komt niet meer langs hem
Jordi stopte halverwege reeks 2: "het zijn telkens dezelfde fouten", "wees eens wat strenger", "ja heel veel is 2d of vlekkerig, in alle backgrounds", "dat moet gewoon goed zijn vanaf nu, dat hoef ik niet te keuren".
Een scene gaat pas naar de galerij als hij door deze lijst komt. Knip hem in stukken van 64x56, bekijk elk stuk op 8x, en beantwoord per ding in beeld elke vraag met ja of nee. Een "nee" of een twijfel = overdoen, niet melden als "nog zwak". Leg `beeld/kloven_2_dag.png`, `cactuswoestijn_2_dag.png` en `waterval_2_dag.png` ernaast op dezelfde vergroting: jouw rots, stam en water moeten er net zo rond en af uitzien.

**A. Volume (niet 2D)**
1. Heeft elk ding minstens vier tinten (glans, licht, basis, schaduw, plus een donkere kern of teruggekaatst licht), waarbij de tinten de ronding VOLGEN? Een cilinder heeft banen in de lengte met de glans op een derde; een bol een sikkelvormige schaduw; een doos drie vlakken met verschillende helderheid. Twee vlakke helften met een rechte scheiding is plat. Een bol zonder schaduwkant is plat.
2. Zie je van dozen, huizen, trappen, lampen, wagens en platforms ook de bovenkant of zijkant in perspectief? Een recht vooraanzicht met een lijn eromheen is een sticker.
3. Werpt het ding een slagschaduw op de grond en is er een donkere aanraaklijn waar het de grond raakt?
4. **Rots is geen netje van vakjes met een donkere lijn eromheen (`cellen`, `voronoi`, "giraffe").** Dat patroon is verboden voor rotswanden, onderkanten van platforms, eilanden en ijs. Rots = een paar grote massa's met een lichtkant en een schaduwkant, daarin doorlopende richels en breuken met licht op de bovenrand en donker eronder, zoals `kloven_2`.
5. Zijn platforms een echt stuk van de plek (dikte, een onregelmatige rand met lichte bovenrand, een zijkant met licht links en donker rechts)?

**B. Geen vlek**
6. Dek de rest af: is dit ding op zichzelf te herkennen, ook in de verte? Verre dingen worden eenvoudiger en lichter, maar houden een duidelijke omtrek en een licht- en schaduwkant.
7. Zijn alle vormen bewust getekend: geen ruis, geen losse pixels, geen gerafelde randen, geen rasterpatroon (dither), geen kluwen van lijntjes? Wat te klein is om te tekenen laat je weg of maak je groter.
8. Is de achterwand een plek (diepte, lagen, richels, doorgang) en geen egale kleur met willekeurige krasjes?
9. Vloer: niet effen en geen gelijkmatig gestrooide streepjes. Groepeer details, groter vooraan en kleiner achteraan, met rustige stukken ertussen.

**C. Consistent**
10. Hebben alle dingen dezelfde lijndikte, dezelfde detaildichtheid, hetzelfde licht van linksboven en hetzelfde materiaal? Een zwarte rand om alles of om niets.
11. Niets te recht of te geometrisch: stelen, stammen en randen hebben een lichte bocht en verdikking.

**D. Beweging beweegt**
12. "stoom moet bewegen, niet glimmen": iets dat beweegt verandert van VORM of PLAATS. Gebruik `s.film(...)` (nieuw, zie de uitleg in `gevechtsachtergronden.py`): een vak van 8x8-tegels wisselt van beeld. Voor stoom die stijgt, bellen, vlammen, wiegende bloemen, een draaiende bol, een vallende druppel. Kleurkringen alleen nog voor glans, sterren, lampjes en golflijntjes.
13. Een filmpje heeft genoeg beelden (4-8) voor een vloeiende beweging, loopt zonder sprong rond, en is rustig: tempo 8-14 per beeld, met `wacht` voor iets dat maar af en toe gebeurt. Bekijk de beelden als strip naast elkaar.
- **Beste aanpak voor binnen (gyms, 30 dec):** de zaal als 3D-ruimte per pixel doorrekenen (camera, licht linksboven, slagschaduw) en daarna terugbrengen tot 3-6 vaste tinten per materiaal: zie `gym_bug_2` in `gym.py`.
- Platforms: niet in elke scene dezelfde zijkant en dezelfde krasjes; elke plek zijn eigen rand en gesteente.
- Terugkerende missers uit reeks 2: loof als losse kleurhoekjes (5-7 leesbare trossen), een filmvak dat de beweging afsnijdt, voorwerpen die uit een platform groeien, een waterval als rechte balk, uiteinden die recht zijn afgezaagd.

## Lessen uit de gymfinale van Ground (30 dec)
- Zand (sneeuw, lava) wordt vlekkerig als elk duintje eigen licht krijgt: bijna vlak in een middentint, licht en schaduw alleen op echte hopen en in de lichtbaan.
- Een zaal die volloopt lees je pas als het zand ophoopt onder de bron, schuin tegen de wanden oploopt met een doorlopende rand, en dingen bedelft. Alleen de vloer geel maken is een woestijn.
- Een ontploffing = stralen en scherven van verschillende maat die van het midden wegvliegen, niet een klomp met punten erop.
- Beoordeel elke stand in het gevechtsscherm: tekstvakken en Pokémon dekken de helft af.
- Eerst `python3 bouw.py finale`, dan `python3 finale.py` (anders overschrijft bouw.py het vel).
- Eerst de rustige zaal en het kernbeeld laten goedkeuren, dan pas de hele finale tekenen (Dragon v1 moest helemaal weg).
- De bal gaat open op beeldje 38, de Pokémon staat er op 42: het grote moment op 42-44.
- Een herkenbaar dier of een sterk ontwerp komt uit Gemini (balie), niet zelf tekenen.
- Vrolijk is niet lieflijk: pastel, roze en bloemen lezen als Fairy. De zaal moet het type van de gym laten zien, ook in balken, ramen en spullen.
- Een stoet rijdt met alle wielen op één lijn op een straat evenwijdig aan het beeld, op de maat van de huizen erachter, met schaduw.

## Reeks 3 (31 dec): alle resterende plekken
Jordi: "nee doe maar alle achtergronden, niet alleen een reeks, gewoon door werken tot je alles af hebt wat je in gedachten hebt". Reeks 2 is de lat ("Uitstekend, dit moet de standaard worden qua kwaliteit"): leg `wolken_2`, `ijsgrot_2`, `spooktunnel_2`, `krimpwereld_2`, `kloven_2` en `waterval_2` ernaast.
- **Het belangrijkste (Jordi, 31 dec):** "belangrijkste is dat ze niet vlekkerig noch dat de assets teveel 2d zijn". Loop dus elk ding in beeld na op volume (A) en vlekken (B); één plat of vlekkerig ding = de scène is nog niet af.
- Alles hierboven geldt, vooral De poort. Kaarten staan in `kaart/`; staat er iets niet op, dan ook niet in beeld.
- Kies per plek eerst één sterk hoofdmotief dat je op het eerste gezicht herkent en dat zichtbaar blijft in het gevechtsscherm (midden boven x 116-144, bovenrand, uiterst rechts, links tussen het vak en de eigen Pokémon). Geen twee scènes in dezelfde groep met dezelfde opbouw, camerahoogte of hoofdkleur.
- Buiten: dag, avond, nacht met zon en maan op verschillende plekken (`s.anders`). Binnen en onder de grond: drie keer gelijk.
- Dorp of stad: de sfeer van de plek zelf met een paar echte gebouwen van de kaart in perspectief, geen platte rij gevels. Geen mensen, geen Pokémon, geen letters.
- Films: max. 8, en gewone tegels plus filmtegels samen liefst onder 1000. In beeld hooguit 512, streef naar 450.
- Eén bestand per groep (`g3_<groep>.py`), met een vel `vel_g3_<groep>.png`: per scène dag/avond/nacht op 3x en dag in het gevechtsscherm met een grote en een kleine Pokémon.
- Het achtergrondwerk is af als je op 8x niets meer vindt; Jordi ziet geen halve versies.
- **Missers uit groep 1 (ijs):** grote effen vlakken met een kaarsrechte diagonaal (driehoekige facetten) in rots en ijs; een steiger of pad met treden dat als trap leest; een rij gelijke struikbollen aan de horizon; dezelfde kei als stempel in elke scène; een wit middenstuk in een waterval.
- **Nog meer missers:** wolkenzee uit veel kleine bolletjes leest als kiezels (goed: lange banken met een paar grote koppen, het licht volgt de hele bank, zie `bank` in `g3_steen.py`); platte ovale stenen met een spleet lezen als donuts; een tempel of huis recht van voren leest als 2D (goed: driekwart met schaduwzijde).
- **Rotswanden:** effen hoekige blokken in willekeurige tinten lezen als een schaakbord en dus vlekkerig; goed: doorlopende lagen en pijlers met licht dat de vorm volgt (tafelberg en kratervallei in `g3_steen.py`). Een trap of brug recht van voren leest als ladder; vlaggenlijnen nooit als kale rechte lijn over het beeld; geen rij gelijke rotsen of bomen.
- **Wolken:** gladde ovalen met donkere onderlijnen lezen als keien, een hoed op een steel met warme gloed als atoomwolk; goed: `stapelwolk` in `g3_legende.py`. **Binnenruimtes:** altijd een hoek van de kamer (twee wanden), nooit een rechte achterwand. **Voertuigen** in driekwart, nooit zuiver van opzij. **Lichtbundels** ongelijk en uiteenvallend, geen taartpunten onder een zonnetje.

## Oordeel over reeks 3 (Jordi, 31 dec)
- "zit weer veel tussen wat erg vlekkerig is he"; "art direction is goed alleen uitwerkin niet altijd"; "tekenwerk rustiger betekent niet vlekkeriger he". Rustig = scherpe omtrek, leesbare constructie en strakke tintgrenzen die de vorm volgen; niet vager of kaler.
- Vlekkerig werd het door kleine streepjes, blokjes en donkere binnenlijntjes in riet, hout, bladeren en rots. Volume alleen is niet genoeg: keur elk materiaal op 8x, elk beeld apart, naast een goedgekeurd beeld.
- Nooit tientallen beelden in een keer: hooguit vier, pas daarna de volgende (53 in drie uur werd per groep slechter).
- Een kleur die bij een move hoort, komt uit de move-graphics in de repo.
