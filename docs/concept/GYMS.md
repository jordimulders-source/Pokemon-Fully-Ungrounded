# Gympuzzels: acht voorstellen

**Voorstellen van Claude (26 dec). Oordeel van Jordi per puzzel staat in de tabel.** Zijn vraag: "alvast nadenken over de gym puzzel, het liefste alle 8 uniek van elkaar, leuk en nog niet eerder in pokemon games voorgekomen". Gym leaders: `sprites/gymleaders/README.md` (gym 7 = Ray, gym 8 = Cosmo, gym 4 = een oude vrouw; Jordi, 30 dec). De gebouwen staan al: `kaarten/gyms/README.md`.

- **Nieuw:** voor zover ik weet zit geen van deze acht in een gym uit de hoofdgames. Dat is uit het hoofd, niet per game nagezocht. Waar iets er een beetje op lijkt, staat het erbij.
- **Geen overlap met `DUNGEONS.md`:** dus geen spiegel, bliksemflits, zout oplossen, schuivende eilanden of wissels.
- **Voor alle acht:** geen geluk, geen tijdsdruk, nooit helemaal opnieuw. Vlak bij de ingang en in elke zaal kun je de zaal resetten. Is de gym gehaald, dan is er een rechte weg naar buiten.

| Gym | Puzzel | In één zin | Jordi (26 dec) |
|---|---|---|---|
| 1 Ground, Salterra | De Zandloper | zand dat je boven weglaat, ligt beneden als trap | "goed" |
| 2 Ice, Helado Heights | De Ontdooiers | iedereen zit in een blok ijs, jij kiest wie je ontdooit | "Akkoord wat betreft Ice dat je dan gewoon lekker doorgaat" (30 dec); speelbaar in de ROM, wacht op Jordi |
| 3 Fire, San Picante | De Lont | je loopt zelf een spoor kruit en steekt het aan | "goed" |
| 4 Dragon, Las Ruincas | De Standbeelden (idee Jordi) | reusachtige pseudo's in stukken, die je met knoppen weer heel maakt | "het is een pokemon game he, dus dit is meer iets voor een fantasy rpg zonder pokemon en generieke draken" (30 dec) |
| 5 Poison, Malos Aires (Havenstad) | De Veelvraat | een Gulpin slikt alles heel door en spuugt het ergens anders weer uit | "Poison, prima, maar dat zou beter Gulpin of Swalot zijn toch?" (30 dec); speelbaar in de ROM; "Goed, door met Dragon" (31 dec) |
| 6 Bug, Rio de Saudade | De Stoet | wie je verslaat, sluit achter je aan in een lange rups | "klinkt goed" |
| 7 Grass, Switi Moksi City | Het Dakraam | planten groeien waar jij het zonlicht laat vallen | "ook tof" |
| 8 Cosmic, Astrazonas | De Planeten | niets beweegt, tot jij een stap zet | "klinkt goed" |

## 1. Ground: De Zandloper
Speelbaar in de ROM, met trainers en zwaardere puzzels (30 dec): `docs/concept/kaarten/gyms/zalen/README.md`.
- **Zo speelt het:** drie ringen onder elkaar. In de vloer zitten stoppen. Trek je er een uit, dan loopt het zand weg naar precies dezelfde plek een ring lager. Daar ligt nu een hoop waar je overheen kunt; boven is een kuil die een doorgang vrijmaakt of juist breekt.
- **De denkstap:** zand is er maar één keer. Je kiest of je het boven of beneden nodig hebt.
- **Eerste gym:** drie zalen, en de eerste legt alles uit met één stop. Resetten = zandlift.
- **Lijkt op:** rotsen door een gat duwen, maar hier maak je zelf de vloer.
- **Techniek:** laag. Tegels wisselen en een flag per stop.

## 2. Ice: De Ontdooiers
- **Zo speelt het:** de trainers en hun Pokémon zitten in blokken ijs. Bij de kachel in het midden vul je een ketel, goed voor één blok. Wie je ontdooit, doet meteen wat hij van plan was: de een vecht met je, een ander loopt naar een hendel, een Pokémon duwt een kist opzij.
- **De denkstap:** aan hun houding zie je wat ze gaan doen. Sommige blokken laat je beter staan, want je kunt eroverheen als brug.
- **Voorbeeldzaal:** een kloof, daarvoor drie blokken ijs. Man 1 staat met één hand naar een hendel; Pokémon 2 staat schrap tegen een kist; vrouw 3 wil vechten. Je hebt twee ketels water. Ontdooi je 3, dan heb je een gevecht en verder niets. Ontdooi je 2, dan duwt hij de kist in de kloof en kun je oversteken. Maar de hendel zit aan jouw kant en opent de deur aan de overkant, dus 1 moet ook. Twee ketels, twee goede keuzes.
- **De verkeerde ontdooid (antwoord aan Jordi, 30 dec):** je ketel is op, en diegene doet toch wat hij van plan was: een trainer vecht met je, een ander gaat in de weg staan, een Pokémon duwt de kist de verkeerde kant op. Vastlopen kan niet: bij de kachel begint de zaal opnieuw en vriest iedereen weer vast. Wie je al versloeg, vecht niet nog eens. Wie van de mensen vecht, loot de game per speelstand (Jordi, 30 dec: "dan maar willekeurig wie er gaat vechten"); geen Poké Ball of tekst die het verraadt.
- **Humor:** iedereen gaat verder midden in de zin waarin hij bevroor.
- **Geen glijvloer**, die kennen we wel.
- **Techniek:** laag tot middel. Een vast loopscript per figuur; één grafisch ijsblok over een gewone sprite.

## 3. Fire: De Lont
Speelbaar in de ROM, met trainers (30 dec): `docs/concept/kaarten/gyms/zalen/README.md`.
- **Zo speelt het:** je pakt een zak kruit en waar je loopt, blijft een spoor liggen. Terug bij het vuur steek je het aan en rent de vlam jouw route na. Hij steekt vuurkorven aan en brandt touwen door, waardoor bruggen zakken.
- **De denkstap:** jij tekent de oplossing. Kruist je spoor zichzelf, dan neemt de vlam de kortste weg en slaat hij een stuk over.
- **Trainers:** ze doen een dutje naast de route. Komt de vlam langs, dan zijn ze wakker en boos. Je kiest dus zelf wie je bevecht; er is altijd een route langs iedereen voor wie EXP wil.
- **Lijkt op:** de brekende ijsvloer (je eigen pad telt), maar dan is het pad het gereedschap.
- **Techniek:** middel. Spoor bijhouden als lijst van tegels, vlam als object dat die lijst afloopt.

## 4. Dragon: De Standbeelden (idee van Jordi, 30 dec; beelden in steen)
- **Beelden klaar (31 dec):** Dragonite in vier losse delen (122×121) en Hydreigon heel (122×106), goedgekeurd door Jordi: `docs/concept/sprites/extra_sprites/r9/` (`dragonite_beeld.png`, `hydreigon_beeld_r2.png`).
- **Jordi (30 dec):** "Anders zit ik gewoon te denken aan een super epische gym qua interieur waar je dragon puzzels in elkaar moet zetten, grote standbeelden van pseudo's die je dan met knoppen bestuurt en je dan geheel moet maken".
- **Uitwerking van Claude, wacht op Jordi:**
  - Per zaal één beeld van bijna een scherm groot, in stukken (kop, romp, vleugels, staart) op draaischijven en rails. Elke knop beweegt twee stukken tegelijk, dus wat je goed zet kan iets anders weer verschuiven.
  - Je loopt over de stukken heen: een vleugel is een brug, een staart een trap. Om bij de volgende knop te komen moet een stuk soms even verkeerd staan. Zo is het meer dan knoppen drukken tot het klopt.
  - Is het beeld heel, dan lichten de ogen op, klinkt zijn roep en schuift het opzij van de volgende deur.
  - Keuze uit de echte Dragon-pseudo's van de game: Dragonite, Salamence, Garchomp, Hydreigon, Goodra, Dragapult, Baxcalibur. Voorstel: Dragonite, Garchomp, Hydreigon.
  - **Stand (31 dec): wacht op Gemini.** Jordi maakt Dragonite in de balie (`md-dragonite-beeld`: kop, twee vleugels, lijf; prompt in `kaarten/gyms/zalen/standbeelden/PROMPT_dragonite.md`). Garchomp ligt er (`extra_sprites/modellen/r1/garchomp.png`; bovenste paar vleugels eraf). Hydreigon ronde 2 staat open, maar heeft nog de oude Dragonite als bijlage: eerst vervangen. Klaar: drie puzzels met bewijs (`standbeelden_zoek.cpp`, zalen in `standbeelden.py`: minstens 6, 10 en 14 keer drukken) en een schets van de zalen; de beelden uit `standbeelden_volume.py` zijn alleen plaatshouder.
- **Techniek:** zwaarder dan de andere gyms door de grote tekeningen; de stukken wisselen als tegels, zoals de luiken in Het Dakraam. Eerst één beeld als proef.

- **Proef (30 dec):** Dragonite als standbeeld, in stukken en heel: `kaarten/gyms/zalen/standbeelden/dragonite_vel.png` en twee gifs. Jordi koos steen (30 dec: "Dragonite in steen").

## Reserve voor Dragon: De Waaghals (voorstel van Claude, 30 dec; Jordi: "wel humor, maar is dat te animeren?")
- **Zo speelt het:** Bagon wil vliegen en springt dus overal vanaf. De gym is een ruïne in terrassen. Zet je hem neer en moedig je hem aan, dan rent hij die kant op, springt van de rand en landt een terras lager op zijn keiharde kop.
- **Wat hij stukmaakt, is jouw weg:** een zwakke vloer breekt open tot een trapgat, een pilaar valt om en wordt een brug, een losse steen schiet in zijn sleuf.
- **De denkstap:** hij kan alleen naar beneden. Elke sprong kost hoogte, dus je kiest welke rand eerst komt en vanaf welke plek hij springt. Beneden raakt hij iets wat je boven nog nodig had.
- **Animeren:** kan. Lopen, springen, landen met stof en een schuddend scherm bestaan al in de game; alleen een duikhouding (één tot drie beeldjes) moet erbij.
- **Terugzetten:** een hijsmand brengt hem en de zaal terug naar het begin.
- **Einde:** bij de leader vliegt een Salamence over, en Bagon kijkt.
- **Lijkt op:** stenen door gaten duwen (Victory Road), maar hier telt van welke rand en in welke richting hij springt.
- **Techniek:** middel. Een object met een vaste sprong, en vloer, pilaar en sleuf als tegelwissels zoals in De Zandloper.

## 4. Dragon: De Slapende Draak (vervallen)
**Vervallen (Jordi, 30 dec):** generieke draak, meer iets voor een fantasy-RPG. Nieuw idee met echte Pokémon volgt. Oude uitwerking:
- **Zo speelt het:** de hal bestaat twee keer: vroeger (nieuw, vol kleur) en nu (ruïne). Een poort brengt je heen en weer. Vroeger loopt er een klein draakje rond, dat je met bessen lokt tot het in een nis in slaap valt. Nu ligt daar een reus, op dezelfde plek.
- **Voorbeeldzaal:** nu ligt er een kloof tussen jou en de deur. Stap door de poort: je staat in dezelfde zaal, honderden jaren eerder, en er is nog geen kloof maar een beekje. Het jonkie loopt achter je bes aan. Leg de bes naast de deur en hij slaapt daar: terug in het nu ligt er een reus vóór de deur, dicht. Leg hem op het bruggetje over de beek en hij slaapt daar: nu ligt zijn rug over de kloof en loop je eroverheen.
- **De denkstap:** zijn rug is een brug, zijn staart een trap en zijn lijf een muur. Je zoekt per zaal de goede slaapplek.
- **Einde:** in de laatste zaal is hij wakker. Hij herkent je nog en laat je door.
- **Lijkt op:** het verdronken woud in `DUNGEONS.md` heeft ook twee toestanden. Kiest Jordi beide, dan moeten die ver uit elkaar liggen.
- **Techniek:** middel tot hoog. Twee kaarten per zaal en een grote draak uit tegels, drie of vier vaste slaapplekken.
- **Na de overwinning (Jordi, 30 dec, letterlijk):** "Amara nadat je haar verslagen hebt met haar hamer op een gong oid slaat en daardoor het wolkenpad opent". Nog te bouwen.

## 5. Poison: De Veelvraat
Speelbaar in de ROM, met vier gevechten (31 dec): `docs/concept/kaarten/gyms/zalen/README.md`.
- **Zo speelt het:** in de stokerij loopt een tamme Gulpin met je mee. Wijs je iets aan, dan slikt hij het heel door: een krat, een vat, desnoods een trainer. Spugen kan ook, op elke vrije plek voor hem.
- **Sprites goedgekeurd (Jordi, 30 dec: "gulpin ook goed, zit die wel in de dex?"). Gulpin en Swalot zitten sinds 31 dec in de dex (Jordi: "Gulpin en Swalot erbij").** Beelden: `docs/concept/kaarten/gyms/zalen/veelvraat/gulpin_proef.png` en `happen.gif`. A = Gulpin die zelf opzwelt (keuze van Claude), B = vol wordt een Swalot (leest als evolueren en weer terug), C = Gulpin en Swalot als twee aparte Pokémon.
- **De denkstap:** hoe voller, hoe dikker. Leeg past hij door een kier, met één ding erin is hij zwaar genoeg voor een drukplaat, met twee stopt hij een gat in de vloer. Je hebt hem dus soms dik nodig en soms dun.
- **Humor:** wie wordt ingeslikt, praat gewoon door vanuit zijn buik.
- **Lijkt op:** blokken duwen, maar hier draagt iemand ze en telt zijn omvang.
- **Techniek:** middel. Eén object met drie maten en een lijst van hooguit twee ingeslikte dingen.

## 6. Bug: De Stoet
Speelbaar in de ROM, met twaalf gevechten (30 dec): `docs/concept/kaarten/gyms/zalen/README.md`.
- **Zo speelt het:** het is carnaval. Elke trainer die je verslaat, sluit met de handen op de schouders bij je aan, tot je samen een lange rups bent. De stoet loopt precies jouw pad na.
- **Waarom het een puzzel is:** het werkt als Snake. Te kort en je haalt niet alle schakelaars tegelijk, te lang en je sluit jezelf in.
- **De denkstap:** de lengte is je gereedschap. Vier schakelaars tegelijk indrukken kan alleen met vier man op de goede plek. Maar je kunt niet door je eigen staart, dus in nauwe zalen telt je route.
- **Einde:** voor de deur van de leader gaat de rups op de grond liggen. Daarna komen ze allemaal als vlinder overeind en dansen de zaal uit.
- **Trainers** zijn hier een beloning in plaats van een hindernis.
- **Techniek:** middel. Een staart van hooguit zes objecten die elkaars vorige stap nemen; de oude volgers zijn uit de ROM, dit wordt een klein eigen systeem.

## 7. Grass: Het Dakraam
Speelbaar in de ROM, met trainers en zwaardere puzzels (30 dec): `docs/concept/kaarten/gyms/zalen/README.md`.
- **Zo speelt het:** de zaal is schemerig en in het dak zitten luiken. Met touwen langs de muur zet je er steeds één open. Waar het licht valt, schiet alles omhoog: ranken worden een ladder, een blad een brug, maar een struik ook een haag. Sluit je het luik, dan krimpt het weer.
- **De denkstap:** licht helpt en hindert tegelijk. Soms sta je op een blad terwijl je het volgende raam opent, en brengt de plant je omhoog.
- **De stad erin:** elke zaal is de moestuin van een andere familie uit de smeltkroes.
- **Techniek:** middel. Per luik een vlak tegels in twee toestanden, licht via een tweede palet.

## 8. Cosmic: De Planeten
Speelbaar in de ROM, met trainers (30 dec): `docs/concept/kaarten/gyms/zalen/README.md`.
- **Zo speelt het:** een donkere zaal met planeten in ringen om een zwart gat. De ruimte staat stil. Zet jij een stap, dan draait elke planeet een stukje. Ligt er een naast de jouwe, dan stap je over.
- **De denkstap:** het lijkt een kwestie van timing, maar je hebt alle tijd. Op je planeet rondjes lopen is de klok vooruitzetten; sommige planeten draaien tegen de richting in.
- **Trainers** wonen op hun eigen planeet en komen dus ook langs.
- **Mis je?** Dan zweef je rustig terug naar je laatste planeet.
- **Laatste gym:** de zwaarste, omdat je twee of drie banen vooruit moet kijken.
- **Techniek:** hoog. Planeten als grote objecten waar de speler op meebeweegt; eerst een proefzaal met twee planeten bouwen.

## Aan Jordi
1. Zijn de nieuwe voorwerpen van de Ice-gym de lat voor de andere gyms?

Bouwvolgorde: eerst de vijf die goed zijn (De Zandloper, De Lont, De Stoet, Het Dakraam, De Planeten).
