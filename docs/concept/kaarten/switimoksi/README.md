# Switi Moksi City: ronde 6, poetsronde (31 dec)

**In de ROM sinds 31 dec** (Jordi: "prima voor nu"):
- Noord = `Smeltkroes`, zuid = `SmeltkroesZuid` (gym); de brug verbindt ze. Uitgangen: Blackout Bog en de tafelberg vanaf noord, de rivierroute vanaf zuid.
- Overzetten: `python3 tools/concept/kaarten/spel.py <werkmap> smeltkroes` (roept `switimoksi_rom.py` aan), daarna `sielo_wereld.py`. Het script vergelijkt de binnenkant met `r6/tekening_*.png`: alleen de rand van het bos en de bus (8 pixels naar links) wijken af.
- Bus en boten zijn losse figuren (`tools/grounded/switi_ow.py`). Water zonder spiegelbeelden, want die vielen over kademuur en steiger.
- Klok, zuilengebouw en koepel zijn dicht (bordje bij de deur); 19 huizen open. Alle teksten zijn van Claude: `sielo_regio.py`.
- Niet overgenomen uit de oude stad: de uitgangsborden.

**Status: "voor de eerste check goed" (Jordi, 31 dec), op de bus na; de nieuwe bus en de nettere deuren wachten op Jordi. Niet in de ROM. De voorwerpen staan vast.**

- `r6/`: `naast_r5.png` (het beeld voor Jordi), `geheel.png`, `noord.png`, `zuid.png`; `tekening_*.png` gebruikt het script om schaduwen te beschermen.
- `bevroren/`: elk voorwerp zoals het in ronde 5 was. Niet wijzigen.
- Maken: `python3 tools/concept/kaarten/switimoksi6.py <uitmap>`. Poetslaag: `switi_poets6.py`; die herkleurt alleen en stopt als een silhouet verandert (uitzondering: de dakhoeken van de gym).

## Jordi
"ok, bevries alle assets nu, het enige wat je gaat doen is bij poetsen, je haalt niks meer weg of bouwt ze opnieuw, het is puur kijken naar schaduw, belijning, kleur, of ze niet te vlekkerig zijn etc"; "vooral het moskee achtige gebouw is te vlekkerig"; "perspectief gym gebouw mag nog net wat beter ook bijv, de klok op het gebouw is niet netjes, gebouwen die net iets te plat loijken, daar mag je mee aan de slag, als dat lukt ben ik tevreden"

## Wat er gepoetst is
- **Moskee:** koepels in drie schone tonen, dakterras en ring onder de koepel egaal, ramen dieper.
- **Gym:** dak loopt naar achteren smaller toe, schaduw onder dakrand en wortels, twee treden, ronde stamvoet.
- **Klok:** zuivere ronde wijzerplaat met gouden rand en dunne wijzers; toren met schaduwkant en schaduw op het dak.
- **Platte gebouwen:** schaduw onder dakranden en balkons, dieper liggende ramen, vensterbanken (roze en gele huizen, klokgebouw, zuilengebouw, huizen met galerij en balkon, rieten huisjes).
- **Vlekjes:** stippels op de rieten daken, losse bakstenen, vloeren en de markthalbogen; bijna gelijke kleuren gelijkgetrokken, zodat er geen pixels meer verkleuren.
- **Schaduw op de grond:** bank en parasol hadden een los blokje, nu een schaduw over de volle breedte.
- Kleurkeuze van Claude: de deurboog van de roze en gele huizen is wit in plaats van crème.

## De bus (na Jordi's oordeel over ronde 6)
- Jordi: "de auto moet nog wat opgepoetst worden, verder is die voor de eerste check goed, als ik heeel specifiek ga kijken zou iuk nog dingen kunnen verbeteren maar dat komt nog wel"; daarna: "ja de bus is ook duidelijk wat vakken aan elkaar geplakt ipv een geheeld".
- Als enige voorwerp opnieuw getekend (`bus()` in `switi_poets6.py`, beeld `r6/bus.png`): één romp met ronde hoeken en schuine voorruit, ramen in één band, doorlopende streep, bagage tegen elkaar achter een dakrail, wielen onder de romp. Vijftien kleuren, dus één palet als los figuur (de oude had er 33).
- Jordi: "ja, nu moet die qua kleuren, tinten, lijnen, schaduw etc nog echt in de wereld passen". De bus heeft nu de tinten van de huizen, lichte raamkozijnen met glas zoals in de huizen, en een schaduw in de kaart zelf (de stenen lopen erdoor), even groot als onder de gebouwen.

## De deuren
- Jordi: "als je klaar bent mag je de deuren nog netter gaan maken, kijk vooral naar al goedgekeurde deuren". Alle deuren volgen nu het recept van La Caltura: donkere rand rondom, lichte linkerkant, panelen of planken met dwarslatten, staande klink, kozijn met lichte en schaduwkant, witte drempel (`DEUR` in `switi_poets6.py`, beeld `r6/deuren.png`).
- Eigen keuzes van Claude: planken in plaats van de figuurtjes op de rode en bruine deur; echte dubbele deur in Center en Mart; witte klink op de blauwe deuren (geel werd daar roze). De deur van de gym en de markthal zijn niet aangeraakt.
- Blind gekeurd (5 tot 8); de zwakste punten (deur van Center en Mart, losse pootjes onder de drempel, rafels bij de klok) zijn daarna verbeterd en niet opnieuw blind gekeurd.
- Nog open: de bootjes hebben 26 tot 36 kleuren; als los figuur mogen het er vijftien zijn, dus dat moet vóór de ROM terug.

## Gecontroleerd
Deuren en uitgangen bereikbaar, niemand in een muur, beide kaarten passen (869 en 876 metatiles; 131 en 170 tegels samengevoegd). Eén blinde keuring; de punten over kleur en schaduw zijn daarna grotendeels verwerkt en niet opnieuw blind gekeurd. Niet in de emulator getest.

---

# Switi Moksi City: ronde 5 (31 dec)

**Status: voorwerpen bevroren door Jordi (31 dec), gepoetst in ronde 6.**

- `r5/`: `naast_r4.png` (het beeld voor Jordi), `geheel.png`, `noord.png`, `zuid.png`.
- Maken: `python3 tools/concept/kaarten/switimoksi5.py <uitmap>`. Huizen en gym: `switi_bouw5.py`; bomen, palmen, struiken en parasol: `switi_natuur5.py`; de rest komt uit ronde 4.

## Jordi over ronde 4
"beter, de boom van de gym is nog steeds te vlekkerig en valt daardoor uit de toon, de palmbomen zijn beter, maar lijken net wat teveel op elkaar (misschien 2 of 3 verchillende afwisselen?) en de bladeren zijn net niet gedefinieerd genoeg, samen voor de struiken, net teveel een vlek. De huisjes helemaal ombouwen was niet wat ik bedoelde, nu zijn ze weer teveel een 2d plaatje, eerder waren ze echt veel beter, alleen soms net wat afgeknipt en net niet helemaal het juiste perspectief/schaduw etc. Parasollen gaat weer hetzelfde fout als eerst, het perspectief, hadden we net gefixed, tof met de stro boven kant overigens, maar die moet weer goed gezet worden, en weet niet of ik de lichtere bebossing tov de donkere als vooruitgang zie"

## Wat er veranderd is
- **Huizen:** die van ronde 3 terug, met een dak in de opbouw van La Caltura (achtervlak, nok, voorvlak, rand), niets afgeknipt, schaduw onder de dakrand.
- **Gymboom en grote boom:** kroon uit duidelijke bladerbossen, zonder losse vlekjes.
- **Palmen:** drie soorten (kokospalm, dubbele palm, lage palm) met losse blaadjes. **Struiken:** in dezelfde bladerbossen als de bomen.
- **Parasol:** vorm en hoek pixel voor pixel van La Caltura, het doek in strokleuren.
- **Bosrand:** weer donker.
- Keuze van Claude: het dak van de gym is ook aangepast, zodat het bij de huizen past; de lage palm staat alleen in zuid, omdat noord vol zit.

## Gecontroleerd
Deuren en uitgangen bereikbaar, niemand in een muur, beide kaarten passen (861 en 876 metatiles; 141 en 183 tegels samengevoegd). Eén blinde keuring per soort voorwerp; daarna zijn zuilendak, zuilvoeten, stam en parasol nog verbeterd, dat is niet opnieuw blind gekeurd. Niet in de emulator getest.

## Bekend (niet door Jordi genoemd, dus niet aangepast)
De bus is grotendeels een zijaanzicht, banken zijn vrij frontaal, de vrouw op de steiger staat op de rand.

---

# Switi Moksi City: ronde 4 (31 dec)

**Status: afgekeurd, vervangen door ronde 5.**

- `r4/`: `naast_r3.png` (het beeld voor Jordi), `geheel.png`, `noord.png`, `zuid.png`.
- Maken: `python3 tools/concept/kaarten/switimoksi4.py <uitmap> snel`. Gebouwen, kramen, bus en parasol: `switi_bouw4.py`; bomen, palm, struik en boot: `switi_natuur4.py`; één voorwerp in een stukje echte kaart bekijken: `switi_proef4.py`.

## Jordi over ronde 3
"nep mensen in een boot in een game waar je ook echte mensen hebt, waarom?", "marktkramen die 2d zijn met nep spullen", "huizen die deels afgeknipt zijn", "perspectief dat wederom niet klopt", "bomen die veel te plat 2d zijn", "struiken zijn ook niet mooi", "eigenlijk vrij weinig wat er echt goed uit ziet". Tussendoor over ronde 4: "de boten zijn wat te dik belijnd, palmboom vind ik vooral de bladeren niet netjes, de andere bomen een combinatie van te vlekkerig en te dik omlijnd", "houd vooral de goede artstijl aan van wat we al goedgekeurd hebben".

## Wat er veranderd is
- Alle gebouwen, kramen, bomen, struiken, palmen, boten, de bus, parasols, kratten, lelies en het riet opnieuw getekend, met een lijn van 1 pixel. De indeling van ronde 3 is gebleven.
- In de boten en achter de kramen staan echte overworldsprites; op de kramen liggen bessen uit de game.
- Bus weg uit de westelijke uitgang, doodlopend pad weg, palmen niet meer voor mensen of half op een rand.
- Keuze van Claude: bananenplanten vervangen door dezelfde palm; markthal met één groen dak; hut met schilddak in plaats van een A-vorm; kademuur met voegen.

## Gecontroleerd
Deuren en uitgangen bereikbaar, niemand in een muur, beide kaarten passen (noord 820, zuid 834 metatiles; 56 en 108 tegels samengevoegd, hooguit 9 pixels per tegel anders). Twee blinde keuringen per asset; na de tweede zijn bus, kademuur, riet, hut, bamboemuur, zandgrond en waslijn nog verbeterd, dat is niet opnieuw blind gekeurd. Niet in de emulator getest.

## Bekend
De bosrand herhaalt één boom; de boten lezen nog wat van opzij; de vrouw op de steiger staat links op de rand; de bus blijft grotendeels een zijaanzicht.

---

# Switi Moksi City: ronde 3 (30 dec)

**Status: afgekeurd, vervangen door ronde 4.**

- `r3/`: `geheel.png`, `noord.png`, `zuid.png`, `schermen.png`, `rivier.gif`, `gebouwen.png`, `alle_versies.png` (ronde 2, alle tussenversies en de eindversie).
- Maken: `python3 tools/concept/kaarten/switimoksi3.py <uitmap>`; nieuwe onderdelen in `switi_geb3.py`.

## Jordi over ronde 2
"eens met wat je zwak vindt, ik vind de boten zwak, lijken links afgekapt. Blijf daarnaast perspectief controleren, oa van de gym" en "vuur dat voor de pan komt is ook gek". (Zwak volgens Claude: zes gelijke balkonhuizen, overal dezelfde boogdeur, vier gelijke kramen, rustige zandwijk, noordkaart vol.)

## Wat er veranderd is
- **Boten:** nieuwe romp met aan beide kanten een echte punt; taxiboten met motor achterop, bol zeil en passagiers op een bank; roeier in de boot.
- **Gym:** dak loopt naar achteren smaller toe, muren hoger, de boom heeft een stam die door de nok komt, wortels met tenen; kroon van hetzelfde blad als de reuzenboom.
- **Keuken:** gemetseld fornuis met het vuur onder de pan, tent met nok en zijkanten.
- **Huizen:** nieuw laag huis op bakstenen neuten met galerij; balkonhuis van zes naar vier, half met rood dak; dakterrassen met rood of blauw zeil; bijna elke soort een eigen deur. Trapgevel van de kaart (leek op Willemstad).
- **Kramen:** aan de Waterkant om en om rood en geel. **Zandwijk:** reuzenboom, banken, waslijnen, kratten, meer mensen.
- **Weg om ruimte:** twee reuzenbomen op het plein (nu palmen), de vlaggen bij de gym.

## Gecontroleerd
Deuren en uitgangen bereikbaar, niemand in een muur, beide kaarten passen. Twee blinde keuringen: 6,5 en 6, daarna 7 (noord) en 7,5 (zuid), beide keren herkend als Paramaribo. Wat daarna nog veranderd is (motor, stamvoet, deuren van klokkentoren en moskee, tentkleur, kraamkleuren) is niet opnieuw blind gekeurd. Niet in de emulator getest.

## Bekend
Huizen staan nog in rechte rijen; drie gelijke huizen met galerij en vier dakterrashuizen in noord; daken van het groene winkelhuis en de klokkentoren zijn het frontaalst; kroon van de gymboom is gespiegeld.

---

# Switi Moksi City: ronde 2 (30 dec)

**Status: vervangen door ronde 3.** Ronde 1 is afgekeurd; de uitleg daarvan staat onderaan.

- `r2/`: `geheel.png`, `noord.png`, `zuid.png`, `schermen.png` (zoals in de game), `rivier.gif` (stroming en varende boten), `gebouwen.png`, `alle_versies.png` (ronde 1 naast ronde 2). Tussenstanden van ronde 2 zijn niet bewaard.
- Maken: `python3 tools/concept/kaarten/switimoksi2.py <uitmap>`; gebouwen en spullen in `switi_geb2.py`.

## Jordi over ronde 1
"beetje saai he, niet echt het idee van Paramaribo irl. Die pan ook gek als iemand er verder iets mee doet, of is het meer het idee daarvan? En voor een melting pot city izjn de huisjes toch allemaal wel vrij vergelijkbaar he. Het groen is ook maar saai en veilig, de rivier lijkt stil, bootjes doods"

## Wat er veranderd is (invulling van Claude, nog niet bevestigd)
- **Paramaribo:** Waterkant met kramen, terrassen en palmen; bakstenen gebouw met klokkentoren; beschilderde bussen; markthal; zuilengebouw en koepelgebouw naast elkaar.
- **Pan:** de reuzenpan was een symbool van Claude en is weg. Nu een gewone kookpot op een vuur in een buitenkeuken, met kok, klanten en tafels.
- **Zeven soorten huizen:** wit houten balkonhuis, bakstenen trapgevel, pastelhuis met dakterras (geel en roze), rood winkelhuis met groen dak, bamboehuis met dubbel dak, puntdakhut met geschilderde gevel, open ronde hut met hangmatten.
- **Groen:** twee reuzenbomen, palmen, bananenplanten, bloeiende struiken, moestuinen, een dichte bosrand, riet en reuzenlelies.
- **Rivier:** groenblauw en stromend; taxiboten met passagiers, vrachtboten, een roeier, Lotad en Ducklett. Boten, bussen en Pokémon zijn losse figuren van hooguit 64x64.

## Gecontroleerd
Alle deuren en uitgangen bereikbaar, niemand staat in een muur. Beide kaarten passen (812 en 772 metatiles, 13 paletten, 1008 tegels na samenvoegen van 70 en 76; bij geen tegel vallen meer dan 9 pixels anders uit). Twee blinde keuringen: beide herkenden zelf Paramaribo; cijfer 6,5 en daarna 7,5 (ronde 1 kreeg daar een 6). Daarna nog verbeterd en niet opnieuw blind gekeurd: klokkentoren, doeken, bussen, riet, vuur, lichtere steen. Niet in de emulator getest.

## Bekend
- Het balkonhuis staat er zes keer, bijna alle huizen hebben dezelfde boogdeur, aan de Waterkant staan vier dezelfde kramen.
- Het midden van de zandwijk is nog rustig.
- De noordkaart zit aan het maximum: iets erbij betekent iets eraf.

---

# Switi Moksi City: ronde 1 (30 dec, eerste schets)

Opdracht van Jordi: "Schets Switi Moksi City". **Status: afgekeurd, vervangen door ronde 2.**

- `r1/geheel.png` (beide kaarten), `noord.png`, `zuid.png`, `schermen.png` (zoals in de game), `gebouwen.png`, `alle_versies.png` (oud en elke tussenversie).
- Maken: `python3 tools/concept/kaarten/switimoksi.py <uitmap>`; gebouwen in `switi_geb.py`.

## Van Jordi
Melting pot, "een teken in de game [...] voor een melting pot die goed werkt"; culinaire hoofdstad; moskee en synagoge naast elkaar. Bron: `docs/concept/`.

## Keuzes van Claude (nog niet door Jordi bevestigd)
- **Twee kaarten met een brede rivier ertussen.** Met alle gebouwen erin past het niet in één kaart. De grens ligt midden op de brug, waar alleen water en planken in beeld zijn: daar kan de tegelset onzichtbaar wisselen (in de game nog te bouwen en te testen).
- **Noord:** plein met een reuzenkookpot, Center, Mart, zuilengebouw en koepelgebouw naast elkaar (zonder religieuze tekens), rijen witte houten huizen, kade.
- **Zuid:** gym met de boom, markthal met eetkraampjes en terras, wijk met houten huizen tegen het oerwoud.
- Uitgangen: noord en west op de noordkaart, zuid op de zuidkaart.

## Gecontroleerd
Alle deuren en uitgangen bereikbaar; beide kaarten passen (657 en 622 metatiles, 1008 tegels na samenvoegen van 78 en 37, 13 paletten). Twee blinde keuringen: eerst afgekeurd als eindversie, daarna 7/10 als eerste schets; steigerkleur, grasrandjes en deuren die door balkon en dak staken zijn daarna verbeterd en niet opnieuw blind gekeurd. `assetkeur.py` werkt niet op deze gebouwen (gemaakt voor kamervoorwerpen).

## Bekend en nog te doen
- Markthal: middelste vak is leeg. Klein huis en balkonhuis worden vaak herhaald. De deur van het kleine huis steekt door de dakrand.
- Zuidelijke steigers hebben geen kopbalk; het gras naast de zuiduitgang en achter de noordelijke huizen heeft nog geen functie.
