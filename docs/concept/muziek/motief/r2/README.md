# Ronde 2: twee motieven (24 dec)

Jordi: "Ja dit zijn beide werkbare motieven, ga hier maar mee spelen als in mijn eerdere verzoek" en "En doe daarnaast maar spelen met dingen waar je in de 9 noten een trucje gaat toepassen, bijv iets veranderen, wat motieven soms ook doen he".
**Onderzoek, geen nummers:** niets staat in de ROM, er is nog niets aan een plek gekoppeld.
**Oordeel Jordi (24 dec):** "Ja dit werkt eigenlijk allemaal. Die oude spelcomputer doet me aan SF2 denken, specifiek E Honda".

- Luisterpagina: https://claude.ai/artifact/1fXMS4ZHhfDPjCx6SntKC7
- Twee motieven, altijd compleet: het **thema** (negen noten: B E G B | A G E D E) en het **galopstukje** (8,0-12,0 s van v20). Wat verder zingt komt ook uit haar nummer (het vervolg van het thema); zelf verzonnen is alleen de begeleiding, plus een tweede stem op trombone in de samba en de versiering in "Versierd".
- Bij de trucjes klinkt eerst het origineel (twee maten), dan de verandering, steeds met dezelfde begeleiding.
- Schrijven: `tools/grounded/motief_genres2.py`; opnemen: `MOTIEF=2 python3.11 tools/grounded/motief_opnemen.py <werkmap> [naam ...]`; daarna `motief_data2.py`.
- Gemeten, niet op gehoor beoordeeld: 0 wegvallende noten, 0 keer overlopen; balans offline gecontroleerd (motief boven de begeleiding, in bachata gelijk met de bongo).

## Vergelijking met E. Honda (Street Fighter II, 24 dec)
Jordi hoorde in "Oude spelcomputer" E. Honda en stuurde bladmuziek (niet in deze openbare repo). Drie maten van de belpartij noot voor noot vergeleken:
- Zelfde toonladder: mineur-pentatonisch (Honda in B mineur, wij in E mineur; de pianobewerking staat in Es mineur). Beide 120 bpm en doorlopende zestienden.
- **Elf noten achter elkaar gelijk** (een kwart verschoven, zelfde ritme, een zestiende anders in de maat): galop noten 3-13, A B A G E D E G A B D. Ook noten 19-29 hebben dezelfde elf stappen, maar bij Honda deels in triolen.
- De negen noten van het thema: hooguit zes gelijk (B A G E D E). De melodie van Honda (shakuhachi) lijkt niet op het galopstukje.
- Stoort het? Jordi: "Nee vond het vooral grappig. Dat stuk wordt bij e Honda dominanter als het theme versnelt, dus daarom ken ik die". Er is niets gewijzigd.

| Proefje | Groep | Wat er gebeurt |
|---|---|---|
| Cumbia (`cumbia.mp3`) | Haar thema (negen noten) | Alle negen noten, met de lange noten iets korter zodat het danst. De trombone vult de gaten met het begin van het galopstukje. |
| Bossa nova (`bossa.mp3`) | Haar thema (negen noten) | De noten vallen net naast de tel en de akkoorden eronder zijn jazzy. Eerst gitaar, dan vibrafoon. |
| Tango (`tango.mp3`) | Haar thema (negen noten) | De drie korte noten twee keer zo snel, als een sleep naar de lange noot. Lijn 2 komt streng op de tel terug. |
| Bachata (`bachata.mp3`) | Haar thema (negen noten) | Bijna het ritme van het origineel. De gitaar plukt haar thema, met strijkers erbij in de tweede ronde. |
| Festejo (Peru) (`festejo.mp3`) | Haar thema (negen noten) | In twaalven. De drie korte noten van beide lijnen vullen precies een tel. Gitaar begint, het koor neemt het over. |
| Reggae (`reggae.mp3`) | Haar thema (negen noten) | Traag en lui, met het orgel tussen de tellen. Trombone, daarna accordeon. |
| Jazz (`jazz.mp3`) | Haar thema (negen noten) | Swing met lopende bas. Eerst vibrafoon, dan trompet. Haar noten blijven gelijk, de akkoorden eronder worden rijker. |
| Western (`western.mp3`) | Haar thema (negen noten) | Traag en wijd. Eén gitaar alleen, daarna trompet met koor. Het origineel zit hier al dichtbij. |
| Wals, speeldoos (`wals.mp3`) | Haar thema (negen noten) | In majeur en in drieën. Dezelfde negen stappen van de toonladder, maar nu lief in plaats van groots. |
| Fanfare (`fanfare.mp3`) | Haar thema (negen noten) | Majeur, koper en marstrommels, met een gepunt ritme. Voor een overwinning of een stoet. |
| Bedreiging (`dreiging.mp3`) | Haar thema (negen noten) | De lange noot een halve toon lager en de D een halve toon hoger. Je herkent haar, maar er klopt iets niet. |
| Tempel (`tempel.mp3`) | Haar thema (negen noten) | Half zo snel, als een koraal: orgel en koor, met onder bijna elke noot een eigen akkoord. |
| Kabbelend water (`water.mp3`) | Het galopstukje | De noten rustig en doorklinkend, zonder trommels. De galop verdwijnt en wordt een golf. Voor een lagune of een bron. |
| Samba (`samba.mp3`) | Het galopstukje | De marimba speelt het stukje tussen de trommels. Daarna valt de trombone in met de hoogste noten van elke golf. |
| Joropo (Venezuela) (`joropo.mp3`) | Het galopstukje | In drieën. De golven vallen nu steeds op een andere plek in de maat, daardoor blijft het draaien. |
| Achtervolging (`jacht.mp3`) | Het galopstukje | Felle strijkers op hoog tempo, koper hakt lang-kort-kort eronder. De laatste vier noten duwen je steeds terug naar het begin. |
| Funk (`funk.mp3`) | Het galopstukje | Het stukje als baslijn, in het lang-kort-kort van de snaren. Zelfde noten, twee keer zo weinig haast. |
| Oude spelcomputer (`arcade.mp3`) | Het galopstukje | Alleen piepjes, met een echo erachteraan. Loopjes als deze klinken op oude hardware meteen thuis. |
| Over elkaar, eigen klank (`samen.mp3`) | Allebei tegelijk | Haar eigen instrumenten: eerst alleen het galopstukje op panfluiten, dan haar thema er op de quena overheen. |
| Route overdag (`route.mp3`) | Allebei tegelijk | Dezelfde noten als het origineel, maar met vrolijke akkoorden eronder (G en C). Aan de melodie is niets veranderd. |
| Metal (`metal.mp3`) | Allebei tegelijk | Lang-kort-kort is ook het bekendste gitaarritme van de metal. De gitaren doen dus haar galop, hoorn en strijkers haar thema. |
| Techno (`techno.mp3`) | Allebei tegelijk | Het galopstukje als machientje dat blijft draaien, haar thema er half zo snel overheen. |
| Diep in de jungle (`jungle.mp3`) | Allebei tegelijk | Haar thema ligt laag en traag onderin op hoorn. Het galopstukje druppelt er hoog overheen, zonder dat iemand het aankondigt. |
| Samengesmolten (`smelt.mp3`) | Allebei tegelijk | De negen noten van haar thema, gespeeld in het lang-kort-kort van de galop. Het hele thema past dan in één maat. |
| Ondersteboven (`spiegel.mp3`) | Trucjes met de negen noten | Alles wat omhoog ging, gaat nu omlaag, en andersom. Het ritme blijft gelijk. Klinkt als haar spiegelbeeld of tegenpool. |
| Achterstevoren (`terug.mp3`) | Trucjes met de negen noten | De negen noten van achter naar voren. Je herkent de sfeer, niet meer de melodie. Handig als geheim, bijvoorbeeld in een raadsel. |
| Eén noot anders: hoop (`hoop.mp3`) | Trucjes met de negen noten | Alleen de G wordt een G# (allebei de keren). Daarmee klapt mineur om naar majeur, terwijl al het andere gelijk blijft. Voor een moment waarop het goed komt. |
| Eén noot anders: twijfel (`vraag.mp3`) | Trucjes met de negen noten | De allerlaatste noot gaat niet terug naar huis, maar omlaag naar de B. De zin blijft een vraag. Voor een verhaal dat nog niet af is. |
| Afgebroken (`breek.mp3`) | Trucjes met de negen noten | De laatste noot komt niet. Je oor vult hem zelf in. Werkt pas als mensen haar thema kennen, en dan juist heel sterk. |
| Trap omhoog (`trap.mp3`) | Trucjes met de negen noten | Dezelfde negen noten drie keer, elke keer een stap hoger. De spanning loopt vanzelf op. Goed voor de aanloop naar iets groots. |
| Canon (`canon.mp3`) | Trucjes met de negen noten | De tweede stem begint een halve maat later met precies dezelfde noten. Dat past bijna overal, omdat haar thema bijna alleen noten uit een akkoord gebruikt. |
| Drie snelheden (`snel.mp3`) | Trucjes met de negen noten | Vibrafoon dubbel zo snel, quena gewoon, hoorn half zo snel. Alles is haar thema, en toch klinkt het als een heel arrangement. |
| Lang wordt kort (`ruil.mp3`) | Trucjes met de negen noten | Dezelfde noten op dezelfde volgorde, maar de lange noten staan nu vooraan. Bijna een nieuwe melodie, en rustiger van karakter. |
| Versierd (`sier.mp3`) | Trucjes met de negen noten | De negen noten blijven staan, met kleine noten ertussen zoals een fluitist uit de Andes zou doen. Voor een tweede keer dat je haar hoort. |
| Zelfde noten, ander licht (`licht.mp3`) | Trucjes met de negen noten | Aan de melodie verandert niets. Alleen de akkoorden eronder: eerst haar eigen, dan warm (C en G), dan somber (A mineur en F). |
| Alleen het staartje (`staart.mp3`) | Trucjes met de negen noten | Alleen de laatste vijf noten: A G E D E. Juist dit stuk maakt haar herkenbaar, dus misschien is dit genoeg als korte knipoog. |
| Andere hoogte, zelfde noten (`sprong.mp3`) | Trucjes met de negen noten | Elke noot blijft dezelfde letter, maar springt een octaaf omhoog of omlaag. Grillig en wijd, bijna onherkenbaar. Voor de ruimte of een droom. |
