# De dungeons van Sielo
Opdracht van Jordi (26 dec): "we hebben wat grotten in de game, maar dt zijn bijna allemaal rechte gangen, daar mogen echt dungeons van gemaakt worden, of plekken die 2 plekken met elkaar verbinden, met puzzels, niet lineaire routes, exploratie mogelijkheden etc, geen strength puzzels, maar kijk of je wat origineels kan bedenken wat een pokemon speler nog niet kent en wat ook niet vervelend is en maak de dungeons uniek van elkaar". Daarna: "maak alles ook onregelmatiger, elk 'eilandje' heeft dezelfde grootte". En op 27 dec: "nee ik bedoel dat je meerdere floors hebt, dat is bijna altijd in pokemon dungeons".

Alle zeven zitten in de ROM. De puzzels, indeling en teksten zijn van Claude en **voorlopig** tot Jordi ze gespeeld heeft.

| Dungeon | Verbindt | De puzzel | Verdiepingen |
|---|---|---|---|
| **Rusty Rails (Spoortunnel)** | Altiplano Trail (Hoogvlakte) ↔ Salterra (Zoutvlakte) | **De mijnkar.** Drie hendels zetten wissels om; de kar rijdt waar het spoor heen ligt. | 2: de hal met de sporen en daaronder de oude mijn. De hendel voor de derde wissel staat beneden en zet ook boven een wissel om. |
| **Mirror Cave (IJsgrot)** | Nevado Pass (Bergroute) ↔ Helado Heights (Sneeuwbergen) | **Je spiegelbeeld.** Achter een ijswand loopt je spiegelbeeld gespiegeld mee, maar het botst tegen zijn eigen rotsen. Zo krijg je het op de plaat die de poort opent. | 3: naar beneden, op elke verdieping een spiegelkamer (de middelste is extra, met een schat), en aan de oostkant weer omhoog. |
| **Geyser Grotto (Lagunegrot)** | Locro Lagoon (Rode lagune) ↔ Dulce Dunes (Woestijnroute; nieuw) | **Eén druk, vier geisers.** Staan ze alle vier open, dan doet er geen iets. Een deksteen op één of twee: de rest gooit je weg. Drie dicht: de laatste gooit je de hele grot over. | 2: twee geisers beneden, twee boven, samen één druk. |
| **The Stargazer (Kratergrot)** | Luna Seca (Kratervallei) ↔ Poncho Pass (Hoge pas; nieuw) | **Sterrenbeelden lopen.** Kijk vanaf een ster naar een andere en er komt een lichtbrug. Er is licht voor vier; de vijfde dooft de oudste. Teken je het beeld dat op de poort staat, dan gaat die open. | 3: omhoog. De vier lijnen licht tellen over alle verdiepingen samen. |
| **Midnight Line (Spooktunnel)** | Station Unknown (Schroothoop) ↔ Garganta Falls (Waterval) | **Het seinlicht.** Bij het ene licht zie je de planken van nu, bij het andere de trein van toen. Elke lamp zet alle lampen om. | 3: elke lamp zet het licht op alle verdiepingen om. |
| **Meltwater Cave (Gletsjergrot)** | Hielo Viejo (Gletsjer) ↔ Tango Coast (Kustpad) | **Afkalven.** Stoot een ijsblok los, het drijft met de stroom mee tot het vastloopt en is dan een brug. Grote blokken passen niet door de nauwe stukken. Een sluis spoelt alles weg. | 3: omhoog tegen de stroom in. IJs dat je boven losstoot, valt mee naar beneden en wordt daar een brug. |
| **Shroomville (Zwammenrijk)** | Liana Drop (Jungle-afdaling) ↔ Igapó Forest (Verdronken woud; nieuw) | **Weinig sporen, veel zaaiplekken.** Een spoor in zachte grond wordt een brug van paddenstoelen; plukken geeft hem terug. Twee op zak, twee te vinden. | 3: de sporen neem je mee de ladder op. |

Drie grotten die doodliepen, hebben nu een tweede uitgang. Overzicht van alle kaarten: `vel.png`; per dungeon `<naam>.png` (verdiepingen onder elkaar, ingang onderaan). Alle zeven in beweging, met ladders: `dungeons.mp4`.

## Niet vervelend
- Je kunt nergens vastzitten: de oplosser loopt **alle** standen van elke puzzel af (tot 137.000 in The Stargazer) en eist dat de uitgang vanuit elke stand nog te halen is, vanaf beide kanten.
- Eén keer uitgelopen = opgelost: bij een volgend bezoek staat de weg naar de overkant klaar. In Rusty Rails, Geyser Grotto en Midnight Line moet je dan nog wel rijden, springen of een lamp omzetten. Vanaf de verre kant kom je pas door Mirror Cave, The Stargazer, Meltwater Cave en Shroomville als je ze één keer hebt opgelost.
- Naar buiten en weer naar binnen zet de puzzel terug. In Mirror Cave blijven open poorten open, in The Stargazer open sterrenpoorten, in Shroomville gevonden sporen.
- Alles gebeurt met A of door ergens op te stappen; geen vragen. Alleen een gevonden spoor, een lege zak sporen en een vol stuk rivier geven een melding.
- De hoofdroute kost 2 tot 12 handelingen. Zijpaden met items en een schatkamer (Mirror Cave, Geyser Grotto, The Stargazer) zijn extra.
- Bij de ingang staat iemand die de regel in twee zinnen uitlegt, met een grapje.

## Techniek
- **Ontwerp, kaart en bewijs:** `tools/concept/kaarten/dungeons.py` (`python3 dungeons.py <map> [naam]` tekent en rekent). Eilanden hebben elk een eigen maat en ligging; bruggen hebben een eigen rij of kolom.
- **Lapjes:** een dungeon is een basiskaart plus 1 tot 4 tekeningen van dezelfde maat. Een rechthoek komt uit zo'n tekening zolang zijn bit aan staat. Python en C lezen dezelfde tabel (`src/data/fu_dungeons.h`, gemaakt door `sielo_wereld.py`).
- **Verdiepingen:** staan op dezelfde kaart, met leegte ertussen, en zijn verbonden met ladders (`D.trap`: warps naar dezelfde kaart). Zo blijft de hele puzzel één stand; `FuDungeon_Enter` laat de stand met rust als je van dezelfde kaart komt.
- **Spel:** `src/fu_dungeons.c`; stand in `gSaveBlock1Ptr->fuDungeons[8]` (achteraan SaveBlock1: oude saves werken niet meer).
- **Naspelen:** `tools/grounded/maptools/dungeontest.py` voert de oplossing met knoppen uit in de emulator; `GIF=1,2` neemt stappen op; `OPGELOST=<plek>` begint in de opgeloste stand.
- Nieuwe dungeon: functie in `dungeons.py`, naam in `ALLE`, `DUNGEON` (`spel.py`) en achteraan `DUN` (`sielo_wereld.py`), eigen `case` in `fu_dungeons.c`.

De zoutgrot (`DUNGEONS.md`, Salt Cave) is een andere, eerder besloten puzzel en hoort hier nog niet bij.
