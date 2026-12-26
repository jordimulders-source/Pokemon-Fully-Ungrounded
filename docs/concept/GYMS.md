# Gympuzzels: acht voorstellen

**Voorstellen van Claude (26 dec), niets besloten; wacht op Jordi.** Zijn vraag: "alvast nadenken over de gym puzzel, het liefste alle 8 uniek van elkaar, leuk en nog niet eerder in pokemon games voorgekomen". Gym leaders komen later. De gebouwen staan al: `kaarten/gyms/README.md`.

- **Nieuw:** voor zover ik weet zit geen van deze acht in een gym uit de hoofdgames. Dat is uit het hoofd, niet per game nagezocht. Waar iets er een beetje op lijkt, staat het erbij.
- **Geen overlap met `DUNGEONS.md`:** dus geen spiegel, bliksemflits, zout oplossen, schuivende eilanden of wissels.
- **Voor alle acht:** geen geluk, geen tijdsdruk, nooit helemaal opnieuw. Vlak bij de ingang en in elke zaal kun je de zaal resetten. Is de gym gehaald, dan is er een rechte weg naar buiten.

| Gym | Puzzel | In één zin |
|---|---|---|
| 1 Ground, Salterra | De Zandloper | zand dat je boven weglaat, ligt beneden als trap |
| 2 Ice, Helado Heights | De Ontdooiers | iedereen zit in een blok ijs, jij kiest wie je ontdooit |
| 3 Fire, San Picante | De Lont | je loopt zelf een spoor kruit en steekt het aan |
| 4 Dragon, Las Ruincas | De Slapende Draak | waar hij vroeger als jonkie in slaap viel, ligt hij nu als reus |
| 5 Poison, Havenstad | De Stank | Pokémon komen op je geur af of vluchten ervoor |
| 6 Bug, Rio de Saudade | De Stoet | wie je verslaat, sluit achter je aan in een lange rups |
| 7 Grass, Switi Moksi City | Het Dakraam | planten groeien waar jij het zonlicht laat vallen |
| 8 Cosmic, Astrazonas | De Planeten | niets beweegt, tot jij een stap zet |

## 1. Ground: De Zandloper
- **Zo speelt het:** drie ringen onder elkaar. In de vloer zitten stoppen. Trek je er een uit, dan loopt het zand weg naar precies dezelfde plek een ring lager. Daar ligt nu een hoop waar je overheen kunt; boven is een kuil die een doorgang vrijmaakt of juist breekt.
- **De denkstap:** zand is er maar één keer. Je kiest of je het boven of beneden nodig hebt.
- **Eerste gym:** drie zalen, en de eerste legt alles uit met één stop. Resetten = zandlift.
- **Lijkt op:** rotsen door een gat duwen, maar hier maak je zelf de vloer.
- **Techniek:** laag. Tegels wisselen en een flag per stop.

## 2. Ice: De Ontdooiers
- **Zo speelt het:** de trainers en hun Pokémon zitten in blokken ijs. Bij de kachel in het midden vul je een ketel, goed voor één blok. Wie je ontdooit, doet meteen wat hij van plan was: de een vecht met je, een ander loopt naar een hendel, een Pokémon duwt een kist opzij.
- **De denkstap:** aan hun houding zie je wat ze gaan doen. Sommige blokken laat je beter staan, want je kunt eroverheen als brug.
- **Humor:** iedereen gaat verder midden in de zin waarin hij bevroor.
- **Geen glijvloer**, die kennen we wel.
- **Techniek:** laag tot middel. Een vast loopscript per figuur; één grafisch ijsblok over een gewone sprite.

## 3. Fire: De Lont
- **Zo speelt het:** je pakt een zak kruit en waar je loopt, blijft een spoor liggen. Terug bij het vuur steek je het aan en rent de vlam jouw route na. Hij steekt vuurkorven aan en brandt touwen door, waardoor bruggen zakken.
- **De denkstap:** jij tekent de oplossing. Kruist je spoor zichzelf, dan neemt de vlam de kortste weg en slaat hij een stuk over.
- **Trainers:** ze doen een dutje naast de route. Komt de vlam langs, dan zijn ze wakker en boos. Je kiest dus zelf wie je bevecht; er is altijd een route langs iedereen voor wie EXP wil.
- **Lijkt op:** de brekende ijsvloer (je eigen pad telt), maar dan is het pad het gereedschap.
- **Techniek:** middel. Spoor bijhouden als lijst van tegels, vlam als object dat die lijst afloopt.

## 4. Dragon: De Slapende Draak
- **Zo speelt het:** de hal bestaat twee keer: vroeger (nieuw, vol kleur) en nu (ruïne). Een poort brengt je heen en weer. Vroeger loopt er een klein draakje rond, dat je met bessen lokt tot het in een nis in slaap valt. Nu ligt daar een reus, op dezelfde plek.
- **De denkstap:** zijn rug is een brug, zijn staart een trap en zijn lijf een muur. Je zoekt per zaal de goede slaapplek.
- **Einde:** in de laatste zaal is hij wakker. Hij herkent je nog en laat je door.
- **Lijkt op:** het verdronken woud in `DUNGEONS.md` heeft ook twee toestanden. Kiest Jordi beide, dan moeten die ver uit elkaar liggen.
- **Techniek:** middel tot hoog. Twee kaarten per zaal en een grote draak uit tegels, drie of vier vaste slaapplekken.

## 5. Poison: De Stank
- **Zo speelt het:** onder elk vat hangt een lekkende kraan. Loop je eronderdoor, dan ruik je ernaar: zoet, zuur of rot. Pokémon in de gangen reageren: Grimer komt op rot af, Koffing drijft weg van zoet, een Gulpin loopt zuur achterna. Een douche spoelt alles weg.
- **De denkstap:** je verplaatst de blokkades met je geur, zonder ze aan te raken. Een Grimer die je lokt, kan ook een schakelaar voor je indrukken.
- **Humor:** ook de trainers ruiken je en hebben daar een mening over.
- **Nooit HP-verlies:** het gif is hier alleen vies.
- **Techniek:** laag tot middel. Eén variabele voor de geur, een kleurtje op de speler, en Pokémon die bij elke stap één tegel dichterbij of verder weg gaan.

## 6. Bug: De Stoet
- **Zo speelt het:** het is carnaval. Elke trainer die je verslaat, sluit met de handen op de schouders bij je aan, tot je samen een lange rups bent. De stoet loopt precies jouw pad na.
- **De denkstap:** de lengte is je gereedschap. Vier schakelaars tegelijk indrukken kan alleen met vier man op de goede plek. Maar je kunt niet door je eigen staart, dus in nauwe zalen telt je route.
- **Einde:** voor de deur van de leader gaat de rups op de grond liggen. Daarna komen ze allemaal als vlinder overeind en dansen de zaal uit.
- **Trainers** zijn hier een beloning in plaats van een hindernis.
- **Techniek:** middel. Een staart van hooguit zes objecten die elkaars vorige stap nemen; de oude volgers zijn uit de ROM, dit wordt een klein eigen systeem.

## 7. Grass: Het Dakraam
- **Zo speelt het:** de zaal is schemerig en in het dak zitten luiken. Met touwen langs de muur zet je er steeds één open. Waar het licht valt, schiet alles omhoog: ranken worden een ladder, een blad een brug, maar een struik ook een haag. Sluit je het luik, dan krimpt het weer.
- **De denkstap:** licht helpt en hindert tegelijk. Soms sta je op een blad terwijl je het volgende raam opent, en brengt de plant je omhoog.
- **De stad erin:** elke zaal is de moestuin van een andere familie uit de smeltkroes.
- **Techniek:** middel. Per luik een vlak tegels in twee toestanden, licht via een tweede palet.

## 8. Cosmic: De Planeten
- **Zo speelt het:** een donkere zaal met planeten in ringen om een zwart gat. De ruimte staat stil. Zet jij een stap, dan draait elke planeet een stukje. Ligt er een naast de jouwe, dan stap je over.
- **De denkstap:** het lijkt een kwestie van timing, maar je hebt alle tijd. Op je planeet rondjes lopen is de klok vooruitzetten; sommige planeten draaien tegen de richting in.
- **Trainers** wonen op hun eigen planeet en komen dus ook langs.
- **Mis je?** Dan zweef je rustig terug naar je laatste planeet.
- **Laatste gym:** de zwaarste, omdat je twee of drie banen vooruit moet kijken.
- **Techniek:** hoog. Planeten als grote objecten waar de speler op meebeweegt; eerst een proefzaal met twee planeten bouwen.

## Aan Jordi
1. Welke acht blijven, en welke moeten anders?
2. Voorgestelde bouwvolgorde: eerst De Stank of De Zandloper (goedkoop), De Planeten als laatste.
