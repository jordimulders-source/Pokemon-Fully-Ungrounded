# Binnenkanten van de gyms (gestart 26 dec)

Jordi: "werk ook maar aan interieur van de gyms, of laat agents dat doen". Goedgekeurde ideeën: Zandloper, Lont, Stoet, Dakraam en Planeten (`docs/concept/GYMS.md`). Sinds 31 dec staan alle zeven de leaders op hun podium (nog zonder gevecht).

| Gym | Plek | Stand |
|---|---|---|
| 1 Ground, De Zandloper | Salterra | speelbaar in de ROM, wacht op Jordi: `zandloper/zaal.png`, `zandloper/zandloper.mp4` (oplossing met gevechten uitgespeeld), `zandloper/ladders_voor_na.png` |
| 2 Ice, De Ontdooiers | Helado Heights | speelbaar in de ROM, alle voorwerpen 30 dec opnieuw als volume (Jordi: "spuuglelijk 2d"); ijs = versie B in acht vormen (Jordi: "met afstand het beste"), wacht op Jordi: `ontdooiers/zaal.png`, `ontdooiers/ontdooiers.mp4` (oplossing met gevechten uitgespeeld) |
| 3 Fire, De Lont | San Picante | akkoord van Jordi (30 dec), daarna eenduidiger getekend en gevechten erin: `lont/zaal.png`, `lont/lont.mp4` (oplossing uitgespeeld) |
| 5 Poison, De Veelvraat | Malos Aires | akkoord van Jordi (31 dec: "Goed, door met Dragon"): `veelvraat/zaal.png`, `veelvraat/veelvraat.mp4` (oplossing met gevechten uitgespeeld) |
| 6 Bug, De Stoet | Rio de Saudade | speelbaar in de ROM, wacht op Jordi: `stoet/zaal.png`, `stoet/stoet.mp4` (oplossing uitgespeeld) |
| 7 Grass, Het Dakraam | Switi Moksi City | speelbaar in de ROM, wacht op Jordi: `dakraam/zaal.png`, `dakraam/standen.png` (elk luik open), `dakraam/dakraam.mp4` (oplossing uitgespeeld) |
| 8 Cosmic, De Planeten | Astrazonas | speelbaar in de ROM, wacht op Jordi: `planeten/zaal.png`, `planeten/planeten.mp4` (oplossing uitgespeeld) |

**Ronde 2 van de inrichting (27 dec), alle vijf:** Jordi vond ronde 1 "veelal tekeningen en niet echt 3d sprites", "erg druk", met "super veel overlap" (de vuurgym) en "pure driehoeken aan zand" (de zandgym). De puzzels zijn gelijk; alles wat er staat is opnieuw getekend als volume, met veel minder spullen en een overlapcontrole op pixels in elk tekenscript. Regels: `INRICHTING.md`. Gekeurd door een aparte agent, daarna gerepareerd.
- De Zandloper = zoutmijn; De Lont = pottenbakkerij (deurvuur, kolen en ovens gloeien via `lont/data/levend.json`); De Stoet = opstelplaats van de optocht (zaal 3 heeft een nieuwe indeling, `stoet_indeling.cpp`); Het Dakraam = nette kas met touwkasten; De Planeten = sterrenwacht met weinig meubels.

## De Zandloper
- Twee ringen naast elkaar op één kaart: links boven, rechts beneden, plek voor plek boven elkaar. Twaalf stoppen (3, 4 en 5 per zaal); de oplossing trekt er negen, in elke zaal is er één die moet blijven zitten.
- Een stop eruit: het zand zakt naar dezelfde plek beneden. Boven bult → vlak → kuil, beneden kuil → vlak → bult; alleen vlak is begaanbaar. De camera kijkt eerst naar de bak en dan een ring lager.
- **Zwaarder (30 dec, Jordi: "toffe puzzel maar ook erg simpel"):** zaal 1 = zorg dat je nog terug kunt voordat je trekt; zaal 2 = de eerste hendel die je ziet sluit je op, en één stop maakt boven een doorgang maar bedelft de weg beneden; zaal 3 = de uitgang ligt beneden achter vier kuilen, dus de verste hendel eerst. Keuzes die een willekeurige speler nodig heeft: 1 / 3,5 / 12 werd 9 / 32 / 87. Zoeken en meten: `zandloper_zoek.cpp` (`./zoek meet`).
- Gevechten: Placido (begin zaal 2), Salome (begin zaal 3) en Eusebio (midden in zaal 3). Ze kijken één cel ver en lopen dus nooit; `controle()` bewijst dat je niet om ze heen kunt. Ze staan in `TRAINERS` in `zandloper.py`.
- De zandlift zet één zaal terug. De lift bij de ingang brengt je na een verloren gevecht naar de verste zaal die je al haalde, en na de leaderzaal meteen naar het podium.
- **De ladder viel over de speler heen (Jordi, 30 dec):** hij stond in de laag vóór de speler, terwijl je er zelf op staat. Alles waar de speler op staat hoort in de vloerlaag (`zet(...,vloer=True)`); de bouw stopt nu als een voorwerp over een cel valt waar de speler op de voet ervan staat.
- `zandloper.py` bewijst bij elke bouw op de echte cellen dat je nooit vast kunt lopen (±710.000 standen, ook na verlies of weglopen met half gezakt zand). Test: `zaaltest.py rom <uitmap>`, daarna `zaaltest.py <uitmap> oplossing [film.mp4]|verlies|ladders <beeld.png>`.

## De Veelvraat
- Een oude stokerij van golfplaat en baksteen, in de kleuren van het gebouw in Malos Aires. In elke zaal loopt een tamme Gulpin achter je aan die vaten en verslagen trainers heel doorslikt (A ervoor) en weer uitspuugt (praat met hem), hooguit twee.
- **De regels:** leeg past hij door een kier en loopt dan rechtdoor tot iets hem tegenhoudt; is dat eetbaar, dan eet hij het op en past hij niet meer terug (spugen kan wel, met A op de kier). Met één ding erin drukt hij een plaat in. Met twee past hij precies in een gat, en loop je over hem heen. Een vat of trainer kan ook zelf op een plaat staan. Jij bent te licht.
- Drie zalen van minstens 5, 8 en 11 handelingen (slikken, spugen, wachten, kier of gat). `veelvraat_zoek.cpp` bewijst op alle standen (±155.000, 21.000 en 221.000) dat je nooit vast kunt lopen, ook niet als je terugkomt nadat je er al door was, en dat elk vat en elke trainer nodig is.
- Gevechten: Nazario, Epifanio, Candela en Fulgencio (lv 44-46), allemaal verplicht: je hebt ze nodig als gewicht. Eerst verslaan, dan pas slikken; de eerste keer praten ze door vanuit de buik. Verliezen of naar buiten = de zaal opnieuw, wie verslagen is blijft verslagen.
- Een gehaalde zaal gaat open zodra hij uit beeld is (Gulpin als stop in het gat), zodat je altijd terug naar buiten kunt. De goederenlift brengt je naar gehaalde zalen.
- Tekening `veelvraat.py` + `veelvraat_volume.py`, game `src/gym_veelvraat.c`, kaart `gymzaal_veelvraat.py`. Test: `python3.11 tools/grounded/maptools/veelvraattest.py <uitmap> oplossing|wild <zaal> <seed> <acties>|rand|verlies|save|stad`; `wild` doet willekeurige dingen en vergelijkt na elke stap de game met de regels.

## De Ontdooiers
- Een berghut met drie zalen en een leaderzaal zonder leader (die komt later). In elke zaal een kachel, en trainers, wandelaars en Pokémon die midden in een beweging zijn bevroren. Een volle ketel van de kachel ontdooit één blok; de ketels op de kachel zijn de teller (2, 3 en 4).
- **Eén regel voor iedereen:** wie ontdooit loopt rechtdoor in zijn kijkrichting tot iets hem tegenhoudt. Een mens trekt de hendel waar hij tegenaan loopt, een Pokémon duwt de slee die hij raakt, en wie geloot is, vecht eerst. Een slee in het water is een brug. Een Spheal in een schots is ook een brug, tot je hem ontdooit: dan zwemt hij weg. Met A lees je wat iemand van plan is; de kijkrichting zie je in het ijs.
- De verkeerde ontdooid: de ketel is op en hij doet het toch. Opnieuw beginnen bij de kachel bevriest iedereen in die zaal weer; wie je hebt verslagen loopt dan alleen nog en vecht niet meer.
  - Zaal 1 (2 ketels, 10 standen, op goed geluk ±6 keuzes): de wandelaar opent de balk, Delibird legt de brug. De vergissing is de trainer: die blijft voor de slee staan.
  - Zaal 2 (3 ketels, 86 standen, ±90 keuzes): de oude man moet bij de hendel komen, maar er staan er twee in zijn baan. Eerst die twee, dan hij. Teddiursa duwt de slee juist door die baan heen, en Spheal moet je laten staan: zijn schots is de enige weg naar de balk.
  - Zaal 3 (4 ketels, 218 standen, ±276 keuzes, één volgorde): Spheal sluit een balk, zodat de slee van Mudbray precies voor Sneasel stopt; die duwt hem het water in. Aan de overkant staat de trainer voor de brug. Drie anderen zijn er om je op het verkeerde been te zetten.
- "Op goed geluk" = het gemiddelde aantal keer schenken van iemand die maar wat doet, opnieuw beginnen meegerekend.
- **Wie vecht, wordt geloot (Jordi, 30 dec: "trainer is gewoon een trainer", "dan maar willekeurig wie er gaat vechten"):** alle acht mensen hebben een team (lv 20-22); per zaal vechten er 1, 1 en 2. De loting (`Ontdooi_Vecht`) hangt aan het trainernummer van de speler: per speelstand anders, binnen een speelstand vast. Aan het blok en de tekst is niet te zien wie vecht. Teams, aantallen en teksten: `tools/grounded/maptools/gymzaal_ontdooiers.py`.
- De skilift bij de ingang gaat naar de zaal na de verste die je gehaald hebt, die in de leaderzaal gaat terug. Een gehaalde zaal blijft opgelost; een half opgeloste zaal niet als je het gebouw verlaat, wel na opslaan.
- `ontdooiers.py` bewijst bij elke bouw op de echte cellen, voor elke volgorde: vanuit elke stand is de kachel bereikbaar (nooit vast), de oplossing klopt en de genoemde trainers zijn verplicht. Zalen zoeken en meten: `ontdooiers_zoek.cpp`; voorwerpen `ontdooiers_volume.py` (3D-camera van de interieurs, met keuring; ijspegels in `ontdooiers_decor.py`); ijsblokken en stoom `ontdooiers_ijs.py` (na `ontdooiers.py` draaien).
- ROM: `src/gym_ontdooiers.c`, de volgorde staat in tijdelijke variabelen. Test: `python3.11 tools/grounded/maptools/ontdooierstest.py <uitmap> oplossing|fout|rand|verlies|save|loting|stad [film.mp4]`.

## De Stoet
- Vier zalen op één kaart. Elke danser vecht eerst (Jordi, 30 dec: "dat ze je pas joinen na een battle"); na jouw winst sluit hij direct achter je aan (vooraan in de rij) en de rest loopt precies jouw pad na. Wie al verslagen is, sluit meteen aan, ook na verliezen of opnieuw beginnen. Alle trommels van één kleur moeten tegelijk bezet zijn, dan gaat het doek van die kleur open.
- **Trainers (level 50 tot 52), tabel `DANS` in `gymzaal_stoet.py`:** zaal 1 Joao en Bia; zaal 2 Caetano, Iracema, Zeca en Luana; zaal 3 Otavio, Dalva, Tino, Nina, Rafinha en Celia.
- **Praalwagens (Jordi, 30 dec: "generieke insecten in een pokemon game kan niet"; daarna: "die bugs zijn nu wel echt overduidelijk sprites, ik zie de overworld sprite meer zitten voor de immersie"):** de wagen is decor, de Pokémon erop zijn objecten met hun eigen overworldsprite, kleuren en beweging (tabel `LEVEND` in `stoet_decor.py`: Snom, Combee, Caterpie, Yanma, Durant, Venipede, Whirlipede, Paras, Kricketot, Ledyba, Ledian, bij de leader Volcarona met twee Larvesta). A op een wagen laat ze roepen. Hun cel heeft hoogte 4, anders valt de achterrand van de wagen over ze heen ("die bugs heb je nu deels afgeknipt aan de achterkant"). Durant, Venipede en Whirlipede staan opzij (`KANT`), want van voren zijn ze onleesbaar.
- Zaal 1 (twee dansers): drie trommels op een rij, hoe het werkt. Zaal 2 (vier): de volgorde waarin je ze ophaalt bepaalt of je er nog uit komt. Zaal 3 (zes): halverwege een hek met drie trommels, daarna vier trommels in een ruit; dan worden ze Metapod en Butterfree en vliegen ze weg.
- Vast of opnieuw beginnen: praat met iemand uit de rij of met het bordje naast de mat. Een gehaalde zaal blijft open. Na zaal 3 is de deur achterom bij de ingang open.
- `stoet.py` bewijst bij elke bouw met `stoet_zoek.cpp` (positie + staart + trommels) dat elke zaal op te lossen is en dat je bij elke klem iemand uit je rij kunt aanspreken. Kleinste oplossing: 32, 64 en 124 stappen (zaal 1 was 28; de wagens daar kregen de maat van hun Pokémon).
- Spelregels in de ROM: `src/gym_stoet.c`; decor: `stoet_decor.py`; test: `zaaltest_stoet.py` (`rom` bouwt de test-ROM; `oplossing` speelt alles uit met twaalf echte gevechten, `verlies` verliest midden in zaal 2).

## De Lont
- In elke zaal staan bij de oven een kruitvat, de vuurmond en een emmer. Pak een zak, loop een ronde en steek het spoor bij de vuurmond aan: de vlam rent je route na, met de camera erachteraan.
- Alles wat recht naast het spoor staat, vat vlam. Alle korven van een zaal moeten in één keer branden (dan gaat de deur open), anders doven ze. Een touw blijft door: het laat een brug zakken of een hek omhoogspringen; het teken op de paal staat ook bij de brug of het hek.
- **Wat kan branden, hangt aan het pad (Jordi, 30 dec: "niet meteen intuitief wat je specifiek in de fik moet zetten", "lijkt ook alsof er iets tussen het vuur zit"):** van elke korf en elk touw hangt een touwtje over de rand tot op de gang (`eindje()` in `lont.py`). Daar springt een vlammetje over; leg je er kruit langs, dan klikt het. A op een korf, touw, brug of hek zegt wat eraan vastzit en wat er gebeurt als het brandt.
- Kom je op je eigen spoor, dan vervalt de lus ertussen (die blijft als losse korrels liggen); recht teruglopen veegt het spoor op. De emmer zet de zaal terug.
- **Trainers (30 dec):** Crisanto, Herminia en Nando staan in een nis en zien alleen de cel recht voor zich; ze lopen dus nooit en je moet langs alle drie. Een gevecht midden in je spoor laat het spoor precies liggen. `TRAINERS` in `gymzaal_lont.py`.
- **Eén tekenstijl (30 dec: "mogen nog net wat consistenter, beetje lo-fi"):** alles heeft dezelfde buitenlijn (`LIJN`, `een_lijn()`), kolen in korf en kuil hebben hetzelfde patroon (`brok()`), touw heeft schone slagen.
- Zaal 1: twee keer aansteken, zaal 2: drie keer, zaal 3: vier keer; elk met precies één winnende ronde. `lont.py` rekent dat bij elke bouw na. Zalen zoeken: `lont_zoek.py`.
- De standen wisselen alleen terwijl je bij de oven staat, met de emmer ernaast: vastlopen kan dus niet.
- Spoor, vlam en camera: `src/gym_lont.c` (tabellen uit `gymzaal_lont.py`). Testen: `python3.11 tools/grounded/maptools/lonttest.py <uitmap> oplossing|rand|stad|uitleg|verlies [film.mp4]`.

## Het Dakraam
- Drie moestuinen in een schemerige kas, elk met terrassen boven elkaar. In zaal 1 (twee luiken) en 2 (vier) staat steeds één dakluik open; in zaal 3 loopt het dak over twee rails en staat er links én rechts één open. Elk luik schijnt op een vast vlak van 6x6 cellen; op de hoeken ligt hetzelfde teken (kleur en vorm) als op de kast van het touw.
- In het licht: rank = ladder, reuzenblad op het water = brug, heg = dicht, taroblad = lift. Staat de speler op het taroblad en trekt hij aan het touw ernaast, dan gaat hij mee omhoog of juist omlaag.
- **Zwaarder gemaakt (30 dec, Jordi: "tof maar lijkt super simpel"):** 5, 10 en 11 keer trekken (was 4, 6 en 8). Wie onthoudt wat hij al zag en steeds iets nieuws probeert, trekt gemiddeld 6, 21 en 25 keer (was 4, 8 en 12). Meten en zoeken: `dakraam_zoek.py` (rekenwerk in `dakraam_zoek.cpp`).
  - Zaal 1: het licht dat de ladder laat groeien, laat ook de heg ervoor groeien; je moet weer naar beneden om aan de overkant te komen.
  - Zaal 2: links is de uitgang, maar het water is onderin alleen over te steken met een luik dat je pas bovenin en in het midden te pakken krijgt: rechts omhoog, in het midden mee omlaag, links weer omhoog.
  - Zaal 3: de brug helemaal beneden krijgt licht van rechts, en het enige bereikbare touw daarvoor hangt op het bovenste terras. Eerst naar boven, dan alles terug en opnieuw omhoog aan de andere kant.
- Een bel aan het begin en eind van elke zaal zet die zaal terug. De holle wortel in de leaderzaal gaat naar de ingang en blijft daarna open.
- Vijf trainers (lv 59-61): Wilhelmina in zaal 1, Soeki en Maikel in zaal 2, Radjesh en Tjon in zaal 3, van de families van de moestuinen (`TRAINERS` in `dakraam.py`). Ze staan boven aan een rank of blad en kijken naar de cel waar je uitkomt: zicht 1, dus ze lopen nooit weg en je kunt ze niet ontlopen.
- `dakraam.py` bewijst bij elke bouw op de echte cellen, met de trainers als dichte cel, dat je uit elke stand zowel het podium als de uitgang haalt, met de bel als mogelijke zet; ook als je na een nederlaag met de luiken van dat moment weer bij de mat begint. De zoeker eist bovendien dat het podium zonder bel haalbaar blijft.
- Schemer: `Dak.bouw` brengt alles in volle kleuren op zes paletten en maakt daar zes donkere van; een donkere tegel is dus dezelfde tegel met een ander palet. De bel hangt altijd in het licht (`zet(...,aan=True)`), zodat je hem in de schemer ziet. Een touw hangt nooit in het licht van de andere helft (`groep`), anders hing één cel van twee luiken af.
- ROM: `tools/grounded/maptools/gymzaal_dakraam.py`; test: `python3.11 tools/grounded/maptools/dakraamtest.py <uitmap> pad|dwaal|grepen|extra|verlies [film.mp4]`.

## De Planeten
- Drie zalen en een leaderzaal in de ruimte, elk een plateau onder een zwart gat met planeten op twee of drie banen. Elke stap is één tik: elke planeet schuift een plek op langs zijn baan, sommige tegen de richting in. Sta je stil, dan staat alles stil.
- Op een planeet loop je op de plaats: de bol rolt onder je voeten door en neemt je mee. A = springen in je kijkrichting, naar een planeet of het plateau precies twee plekken verderop; een gouden pijl laat zien waar dat nu kan. Mis: je zweeft een eindje weg en weer terug. Springen kost geen tik. Aan de voorrand van het plateau loop je ook op de plaats, zodat je daar kunt wachten.
- Puin op een baan: je planeet vaart erdoor, jij zweeft terug naar het plateau. De uitgang is het zwarte gat, met een sprong vanaf de binnenste baan.
- **Ronde 2 van de puzzel (30 dec, Jordi: "lijkt super simpel", "dat je echt ff moet puzzelen"):** in de oude zalen kwam je er in zaal 1 en 2 altijd door op de plaats te lopen en bij elke pijl te springen. Nu haalt die aanpak het in geen enkele zaal, vanaf geen enkel moment (staat als controle in `planeten.py`). De buitenste baan is ruimer, zodat elke zaal na 48 tikken weer gelijk uitkomt (was 240). Zaal 2 en 3 hebben elk precies drie puinvelden, één per baan.
  - Zaal 1 (3 sprongen, 9 stappen): de eerste planeet die langskomt vaart het puin in, de tweede niet. Kijk dus waar een planeet heen gaat voor je opstapt.
  - Zaal 2 (6 sprongen, 35 stappen): twee planeten varen naast elkaar en komen elk op een ander moment door puin. Je stapt over naar de buurman, weer terug, en weer over.
  - Zaal 3 (8 sprongen, 22 stappen): hetzelfde idee over drie banen. De voor de hand liggende sprong naar binnen loopt dood, en je moet een keer helemaal terug naar de buitenste baan.
- **Gevechten:** op elk plateau kijkt een trainer over de hele rij waar je langs moet (Quillen, Nova, Lucero); in zaal 2 en 3 woont er een trainer op een planeet die je nodig hebt (Cosimo, Estrella). Je vecht vanaf de planeet ernaast; daarna zweeft hij weg en is zijn planeet vrij. Vlag per bewoner: `FLAG_PLANETEN_<NAAM>_WEG`.
- Inrichting r2 (27 dec, `planeten_meubels.py`): per plateau alleen kijker, planetenmodel en (zaal 2 en 3) de ring, als volume met schaduw; kastje met schrijftafel in de hal.
- Het planetenmodel zet de zaal terug, de kijker laat het gat zien en in zaal 2 en 3 daarna de achterste baan, de koperen ring gaat naar de hal; vanuit de hal gaat hij naar de verste zaal die je gehaald hebt.
- `planeten.py` bewijst bij elke bouw op de echte cellen, voor elke plek waar de trainer van het plateau kan blijven staan (±108.000 standen): nooit vast, het gat is niet te halen zonder het gevecht met de bewoner, en die is van overal te bereiken. Van de verste stand is het hooguit 86 stappen naar de uitgang. Zalen zoeken en meten (ook met domme spelers): `planeten_zoek.cpp`; decor: `planeten_decor.py`; bollen: `planeten_bollen.py`.
- Spelregels en bollen in de ROM: `src/gym_planeten.c` (tabellen uit `gymzaal_planeten.py`). Klok en planeet staan in tijdelijke variabelen, dus opslaan op een planeet werkt. Test: `python3.11 tools/grounded/maptools/planetentest.py <uitmap> oplossing|rand|mis|stad|verlies [film.mp4]`.

## Een gym bouwen of wijzigen
- **Zuil, podium en uitgangsmat komen altijd uit `gymdelen.py`** (zelfde tekening, maat, plek en schaduw in elke gym; alleen kleur en teken wisselen). Voor en na: `podium_voor_na.png`.
1. Tekenen en puzzel controleren: `cd tools/concept/kaarten; python3 -B zandloper.py` (de zaal zelf: klasse `Zaal` in `gymzaal.py`).
2. In de ROM: functie per gym in `tools/grounded/maptools/gymzalen.py` (staat een plek in `GYM`, dan gaat de deur in de stad vanzelf open), dan `sielo_wereld.py <w>` en `debug_zone_warps.py`.
3. Uitspelen in de emulator volgens de oplosser: eerst `python3.11 tools/grounded/maptools/zaaltest.py rom <uitmap>`, dan `zaaltest.py <uitmap> oplossing [film.mp4]` (elke gym heeft een eigen testscript).

Sneller: `OMP_NUM_THREADS=1` voor de tekenscripts als er meer tegelijk draaien; `lont.py snel uit.png` en `stoet.py snel uit.png` tonen alleen het beeld.

## Keuren
- `zaal_vel.py` bouwt de zaal opnieuw en schrijft dus in `zalen/<zaal>/`: keurders draaien het in een kopie.
- `python3 -B tools/concept/kaarten/zaal_vel.py <zandloper|lont|stoet|dakraam> <uitmap>` maakt per zaal een vel met elk voorwerp (links getekend, rechts zoals op de GBA), een verschilbeeld en de telling van samengevoegde tegels en vlekken.
- De paletten worden gezocht in `gymzaal.py` (`kleuren_delen`, `palet_zoeken`): bijna gelijke tinten worden in de hele zaal één kleur, daarna krijgt elke tegel het palet met de kleinste zichtbare sprong. Kleuren die bewust gelijk moeten zijn, staan per zaal in `K.gelijk`.

## De Standbeelden (Dragon, proef)
- Jordi: "maak voor de dragon maar eerst een standbeeld". `standbeelden/dragonite_vel.png`: in stukken en heel, in steen en met verf; `dragonite_steen.gif` en `dragonite_verf.gif`: een druk op de knop. Alleen een proef, niet in de ROM.
- Maken: `dragonbeeld.py <map>`; techniek van `beeldhouw.py`, dezelfde steen als de Claydol-beelden (`pokegebouwen/`). Acht stukken: voet, romp, staart, twee armen, twee vleugels, kop.
- Maat: 167 bij 153 pixels, zodat het hele beeld op een scherm van 240x160 past. De versie `_groot` is een kwart groter en past niet in beeld. Wie ervoor staat ziet maar vijf cellen omhoog: bij het in elkaar zetten moet de camera meebewegen.
