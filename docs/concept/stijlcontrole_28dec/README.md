# Stijlcontrole van de hele game (28 dec)

Vraag van Jordi: "zijn de graphics, belijning, pixelgebruik allemaal volledig consistent?", "doe het sowieso voor de hele game ook", "het moet echt 1 geheel zijn". Vier agents, elk een deel; de zwaarste punten zijn door Claude op beeld nagekeken, de rest niet. Bouwt voort op de keuring van 27 dec (`../kaarten/keuring_27dec/`). Meetlat: `../ARTSTIJL.md`.

**Stand: alleen gecontroleerd, niets gerepareerd.** Volledige tekst per punt (waar, norm, oplossing): `bevindingen.json`. Niet in de emulator gekeurd.

**Keuzes die bij Jordi liggen:** 1. rotswand, gras en padrand (`keuze1_natuur.png`); 2. hoe huizen diepte tonen (`keuze2_huizen.png`); 3. interieur ronde 3 als stijl voor alle huizen, Center en Mart; daarna de kleinere "keuze"-regels hieronder.

| Id | Ernst | Soort | Werk | Wat |
|---|---|---|---|---|
| binnen2 | 3 | fout | klein | De zuilen met Poké Ball hebben in vijf zalen vier vormen. Zandloper: ronde grijze zuil, bij het podium ongeveer 43 px hoog en bij de ingang ongeveer 30 px en smaller. Planeten: dezelfde … |
| buiten16 | 3 | fout | groot | Voertuigen, schepen en techniek: treinen hebben volume (ronde ketel met lichtband, klinknagels), maar veerboot, containerschip, wrak, kranen, fabriek en koepel zijn platte zijaanzichten … |
| binnen4 | 2 | fout | klein | Zuilen en podia in Het Dakraam en De Planeten werpen geen schaduw op de vloer (nagemeten: de tegelkleur loopt door tot de lijn); de zuilen in De Stoet en De Lont wel, naar rechts en … |
| binnen5 | 2 | fout | klein | Het leaderpodium heeft overal dezelfde mat, maar het blok eronder verschilt per zaal: 80x47 px met een trap van twee treden (Zandloper), 80x40 met een paarse plint met roze blokjes en … |
| binnen6 | 2 | fout | klein | De uitgangsmat is in de vijf zalen niet dezelfde. Zandloper, Stoet en Lont: rood met twee witte bloemen en gele randen. Dakraam en Planeten: rood met een geborduurde band zoals het … |
| binnen7 | 2 | fout | klein | Hendels: drie ontwerpen voor hetzelfde ding. De Zandloper een wit kastje met koperen kop en steen als knop, Het Dakraam een gekleurd kastje met een ring en een glazen buis, de … |
| binnen8 | 2 | fout | middel | Ladders: in De Zandloper ronde stijlen, 14 px breed, tegen de wand; in de grotten een vlakke ladder van 44 px die midden op de vloer staat en bovenaan in losse pixels oplost. Ook het … |
| binnen9 | 2 | fout | klein | Kristallen zijn in de grotten anders getekend dan in De Zandloper en de zoutproef: één blok met kaarsrechte verticale banen en een rechte afgesneden onderkant, tegenover schuin staande … |
| binnen10 | 2 | fout | middel | De mijnkar bestaat twee keer: in De Zandloper 23 px breed met zichtbare bak, lading en houten bielzen met lijn; in de Spoortunnel 14 px breed en plat van voren, zonder bovenkant en … |
| buiten3 | 2 | fout | klein | Buitenlijnen van huizen lopen van licht paars 6a5273 (helderheid 93: flats, koepels) tot 412031 (44: paalhut). r9 voegt een elfde set toe: 683838 aan het dak en 482838 aan de muur. Het … |
| buiten4 | 2 | fout | klein | Grondtextuur heeft twee tekeningen. Oud: losse vinkjes van 5x3 px. Nieuw: groepjes van drie dakjes, veel dichter. De hele wereld wisselt dus per kaart van grond: 47 kaarten hebben het … |
| buiten5 | 2 | fout | klein | Pokemon-gebouwen: vier van de acht hebben een bijna zwarte buitenlijn: Gengas 180810 (helderheid 14), Starmie 281010 (23), Blobble 281020 (27), Salticonda 281818 (30). De regel zegt … |
| buiten8 | 2 | fout | klein | Schaduw op groen gras is in r9 ongeveer twee keer zo sterk als overal elders: a0d070 naar 48a050 (nog 67% van de helderheid). Op aarde klopt r9 wel (e0c878 naar c0a058, 83%). Onder … |
| buiten10 | 2 | fout | middel | Boomkronen: vier tekeningen. Gewone boom (fijne kreukels van 2-4 px), dicht bos (zelfde boom, goed passend), kapok (gladde klonten van ca. 16 px), reuzenboom en kruinvloer (klonten van … |
| buiten11 | 2 | fout | middel | Watervallen: drie tekeningen (strepen, schubben, gordijn met losse wolken). In Kruinwoud is de val helder blauwwit boven turquoise water; bij Jungleafdaling4 kleurt hij wel mee met de … |
| buiten12 | 2 | fout | klein | Poelen op de bosbodem van Kruinen en Oerwouddorp hebben rechte schuine streepjes van ca. 8 px in vaste rijen en geen oever. Al het andere water heeft golfjes van 8x3 px met een licht en … |
| buiten13 | 2 | fout | middel | Bruggen en steigers: vijf tekeningen. Steiger met wisselende plankrichting, hangbrug met touwrand, brug met touwleuning en spijkers (alleen Watervalstad), donkerder steiger zonder lichte … |
| figuren2 | 2 | fout | klein | Hiker (front) heeft als enige gebruikte trainer nergens zwart in de omlijning: donkerste kleur #383020 (helderheid 49), rand aan de schaduwkant gemiddeld 56. Daardoor oogt hij bleker dan … |
| figuren3 | 2 | fout | klein | Protagonist v2 (paarse outfit, gele jas): de front heeft een dichte zwarte rand rondom, ook aan de lichtkant (87% van de lichtkant puur zwart), terwijl haar rug helemaal geen zwart heeft … |
| figuren4 | 2 | fout | middel | Pokémon op de kaart hebben een andere lijn dan de mensen: 49% van de rand is puur zwart tegen 18% bij de Emerald-mensen en 24% bij de eigen figuren; randhelderheid 35 tegen 51. Clefairy, … |
| schermen2 | 2 | fout | middel | De jukebox deelt niets met de rest: geen schuine gekleurde kop maar een effen navy balk met een oranje lijn op lijn 15 (elders kop van 17 px op 080818, lijn op lijn 17), geen schuine … |
| schermen3 | 2 | fout | klein | De knop in het startmenu en de kop van het scherm dat hij opent hebben bijna, maar niet, dezelfde kleur: Pokémon 429c5a tegenover 39945a, Bag de9431 tegenover e79429, trainerkaart 4a7bce … |
| schermen5 | 2 | fout | klein | Knoppenuitleg heeft vier schrijfwijzen: 'A Records   B Back' en 'A Buy   B Back' (zonder dubbele punt), 'A: Play', 'Start: Done', 'Select: Search' (met dubbele punt), knopsymbolen 'Ⓐ … |
| schermen6 | 2 | fout | klein | Hetzelfde geslachtsteken heeft vier kleuren: ♂ blauw 6bb5ff in het gevecht, blauw 84bdff in het naamscherm, blauw 6bb5ff in de pc, maar grijs (adb5d6, de labelkleur) in het team en wit … |
| schermen7 | 2 | fout | klein | Statbalken op twee manieren: Pokédex met grijze baan (4a4a5a) en vulling Attack ef6b29, Sp. Atk 4a8ce7, Sp. Def 8c6bd6; statusscherm met zwarte baan (080818) en Attack ef6b4a, Sp. Atk … |
| schermen12 | 2 | fout | middel | Oorzaak van de meeste verschillen: de basiskleuren zijn gelijk (212139, 212942, 181829, 4a5273, adb5d6, 080818), maar staan als losse kopie in elk bestand: sNavy tien keer, sLabel, … |
| binnen3 | 1 | fout | klein | De Poké Ball op de zuilen is niet overal even groot: 14 px breed in De Stoet, 12 px in de andere vier zalen, 10 px buiten. Zelfde teken, drie maten, en de lijn is in elke zaal anders: … |
| binnen12 | 1 | fout | klein | In De Lont hebben sommige puzzelborden een bijna zwarte lijn #181829 (het staande bord met het teken, het rooster en de linkerkant van de pottenkast), terwijl de rest van de zaal #522929 … |
| binnen14 | 1 | fout | klein | Wat buiten de kamer ligt is zwart in Zandloper, Lont, Dakraam, huizen en r3, maar donkerpaars #201031 in De Stoet en middenblauw #415a94 in de IJsgrot. |
| buiten9 | 1 | fout | klein | Oeverrand in r9 is donkerpaars 403858, terwijl alle oevers in de ROM donkerblauw zijn (294a7b bij meren, 295a9c bij zee). Oorzaak is waarschijnlijk het samenvoegen van kleuren voor het … |
| buiten14 | 1 | fout | klein | Trappen hebben overal dezelfde vorm en nemen de kleur van de klif over, behalve op twee kaarten: in Watervalstad een grijze trap (zelfde grijs als de stadsmuur) in een oranje klif, in … |
| buiten15 | 1 | fout | klein | Lantaarns en borden staan zonder schaduw op de grond; in r9 heeft elke paal er wel een. Lantaarn in de ROM: paal van ca. 4 px, bleke kap, 35 px hoog. In r9: donkere paal, oranje kap met … |
| buiten17 | 1 | fout | klein | Raamlicht verschilt zonder reden: golfplaathuis en vierkant-dakhuis hebben geel verlichte ramen, alle andere huizen blauwe daglichtramen. In Havenstad2 en Switi Moksi City staan beide … |
| buiten18 | 1 | fout | klein | ARTSTIJL.md klopt op een punt niet: 'per gebied in de tint van dat gebied'. Gemeten is de lijn per materiaal: hout en palmstam 412031 overal, rode kei en klif 52294a, spar 18394a, grijze … |
| figuren5 | 1 | fout | klein | Schaduw onder figuren is neutraal zwart op 25% (grond x 0,75) en ligt recht onder de voeten; getekende voorwerpen op dezelfde kaart hebben een lichtere schaduw in de kleur van de grond … |
| figuren6 | 1 | fout | klein | Negen kaarten geven figuren en itemballen helemaal geen schaduw, terwijl ze er op alle andere kaarten een hebben. In de IJsgrot (bijna witte vloer) en Discogrot valt dat op: het figuur … |
| figuren10 | 1 | fout | klein | Vier eigen iconen hebben geen doorlopende donkere rand: Zapacha 52%, Gumfish 60%, Cuyby 62% en Poliwag (regional) 80% donker; de rest van de rand is bruin, rood of oranje. (Missingraph. … |
| figuren12 | 1 | fout | klein | ARTSTIJL.md, regel Zwart ("Op kaarten geen puur zwarte omlijning") klopt niet voor figuren: 25 van de 53 gebruikte Emerald-mensen, 4 van de 7 eigen figuren en 6 van de 7 protagonisten … |
| schermen8 | 1 | fout | klein | Dezelfde movegegevens heten overal anders: gevecht 'Power' en 'Accuracy', status 'Power' en 'Acc.', relearner 'Power' en 'Acc', tas en winkel 'Pow' en 'Acc'. Ook het font verschilt: tas … |
| schermen10 | 1 | fout | klein | De lijn onder de kop heeft twee uitvoeringen: lichter dan de kop (accent + 25% wit: Pokédex de6b6b, tas e7ad5a, winkel b584de, opties 949cbd, kaart, relearner, naamscherm) of precies de … |
| schermen11 | 1 | fout | klein | Vier net verschillende blauwen voor één rol: statusscherm 4273d6, trainerkaart/relearner/naamscherm 4a84de, startmenuknop en Run 4a7bce, New Game 3163b5. De relearner opent vanuit het … |
| binnen1 | 3 | keuze | groot | De huizen, de Mart en het Center in de ROM zijn nog Emerald en lijken naast de gymzalen en de nieuwe interieurproeven uit een andere game te komen: olijfgeel hout met strepen over de … |
| buiten1 | 3 | keuze | middel | La Caltura r9 heeft van bijna elk basisonderdeel een tweede tekening die nergens in de ROM voorkomt. Klif: ronde keitjes van ca. 8-10 px in rijen, tegen hoekige platen tot ca. 20 px. … |
| buiten2 | 3 | keuze | groot | Huizen: tien families met drie manieren om volume te tekenen. (A) schuin ingesnoerde voet met zichtbare zijmuurtjes: flats, pannendakhuis, steenhuis, chalet, paalhut, gewoon Center. (B) … |
| schermen1 | 3 | keuze | groot | Twee werelden in de gevechten: 4 eigen achtergronden (Salterra, jungle, Helado, kosmos) met horizon, dikke platformrand en 111 tot 154 kleuren in beeld, tegenover de Emerald-achtergrond … |
| schermen14 | 3 | keuze | groot | Vanuit de donkere schermen kom je steeds nog in lichte Emerald-schermen: dialoogvak, ja/nee, plaatsnaambordje, Fly- en PokéNav-kaart, zoekscherm Pokédex, starterkeuze, klok, … |
| binnen11 | 2 | keuze | klein | De buitenlijn verschilt binnen per zaal in donkerte: #180839 (Planeten) en #201031 (Stoet) lezen als zwart, helderheid ongeveer 18 en 24; Zandloper #312941 en Lont #522929 zitten rond 45 … |
| buiten6 | 2 | keuze | middel | DJ Rotom heeft een lichtgroene gloedrand van ca. 4 px rondom het hele gebouw (buitenste pixel 206850). Geen enkel ander gebouw heeft een rand dikker dan 1 px; hij leest als een sticker. … |
| figuren1 | 2 | keuze | groot | Iconen: de eigen soorten zijn duidelijk groter dan de bestaande. Basissoorten gemiddeld 23x23 px (320 px vlak) tegen 19x20 (221 px), dus 45% meer vlak; geevolueerde soorten 27x27 tegen … |
| schermen4 | 2 | keuze | middel | De gekozen plek ziet er op zeven manieren uit: (1) knop met losse witte rand (start, gevecht, naamscherm, relearner), (2) vak met witte rand en donkere accentvulling (tas, winkel), (3) … |
| binnen13 | 1 | keuze | klein | De tekens van de puzzels zijn in vorm en kleur bijna gelijk, maar niet helemaal: de cirkel is turkoois in Zandloper en Lont en blauw in Het Dakraam, het vierkant lichtpaars tegenover … |
| binnen15 | 1 | keuze | klein | De proeven van r3 zijn onderling en met de gyms één familie in lijn en tinten, maar de maat loopt weg: kristalgroep van ongeveer 61 px en Centerplant van ongeveer 45 px hoog tegenover 33 … |
| buiten7 | 1 | keuze | klein | Pokemon-gebouwen hebben een open zwarte boog zonder deur. Alle huizen, Centers, Marts en gyms hebben een deurblad of glasdeur met kozijn. Vergelijkbaar met de zwarte deuren van de … |
| figuren7 | 1 | keuze | klein | De Poké Ball bestaat in verschillende kleuren: het itemicoon in tas en winkel is oranje (#f89038 met #d85838), in het gevecht donkerrood (#d02828, #a80000) en op de kaart steenrood … |
| figuren8 | 1 | keuze | klein | Bestaande Pokémon staan in het gevecht in hun Gen 4/5-versie, terwijl SPRITE_KERN.md de Gen 3-versie (anim_front_gba.png) als maatstaf noemt. Gemeten sluiten de eigen soorten juist goed … |
| figuren9 | 1 | keuze | middel | Ruggen: veel eigen soorten staan er helemaal op (Palpaca, Coathief, Skinguin, Impyre: kop tot poten), de bestaande zijn een uitsnede van dichtbij die bij borst of heup stopt. … |
| figuren11 | 1 | keuze | klein | Psychic M en Psychic F hebben een felle, puur groene (#00f800) en roze (#f800f0) gloedrand van 1 px om hand en bal; geen andere trainer gebruikt zulke volle kleuren. Zo staat het in het … |
| schermen9 | 1 | keuze | middel | De kop van de pc is 15 px hoog met de lijn erop en het schuine vlak stopt op lijn 14; alle andere koppen zijn 17 px plus lijn. De twee knoppen ernaast (Party, Close) liggen in de kop en … |
| schermen13 | 1 | keuze | klein | Kopregel 'Schermen' in ARTSTIJL.md is te kort om op te keuren. In de game ligt al veel meer vast. |
