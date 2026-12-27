# Inrichting van de gymzalen (27 dec)

**Jordi over de vijf zalen:** "geinig idee van de planeten, maar het interieur is nog niet goed, zijn veelal tekeningen en niet echt 3d sprites, ziet er ook gek uit dat ze allemaal precies naast elkaar staan, maakt de kamer erg druk, maak het logischer, netter etc, doe dat voor alle gyms".

De puzzels zelf blijven zoals ze zijn; alleen de inrichting verandert. Hoe het wel moet, is hieronder uitgewerkt door Claude.

## Volume: geen tekening maar een ding
- Elk voorwerp dat staat heeft een **zichtbaar bovenvlak, een voorkant en een schaduw op de vloer**, in de kijkhoek van Emerald (van schuin boven, recht van voren). Bovenvlak licht, voorkant een tint donkerder, onderkant donker. Een voorwerp met alleen een voorkant is een plaatje: opnieuw maken.
- Voorbeeld en eerste keus: de meubels van `tools/concept/kaarten/binnen.py` (vel: `docs/concept/kaarten/interieur/r1/meubels.png`). Past er iets, gebruik dat. Eigen dingen in dezelfde bouw en op dezelfde maat (tafel 2 cellen breed, kast 2 breed en 2,5 hoog, plant 1 cel). Vierkante en grote dingen als volume (`ruimtelijk.py`, `beeldhouw.py`); kleine ronde dingen met de hand op pixelmaat ("bol en smal leest als een ei").
- Ook wanden hebben diepte: bovenkant, voorkant, plint en een schaduw op de vloer eronder.
- Dingen die in de puzzel horen (hendels, platen, bakken, fornuizen, wagens) volgen dezelfde regel en moeten het meest opvallen.

- **Jordi (27 dec) over De Zandloper: "niet kloppende assets, pure driehoeken aan zand die overlappen bijv".** Een kale meetkundige vorm (kegel, driehoek, bol) is nog geen ding: geef elk voorwerp de vorm en onregelmatigheid van het echte materiaal, en laat het binnen zijn eigen bak of voet blijven.

## Logisch: elk ding heeft een reden om daar te staan
- Bedenk eerst wat voor plek het is en wat men er doet, en maak dan **hooguit een of twee herkenbare hoekjes per zaal** (bijvoorbeeld een werktafel met stoel en een kast erachter). Geen losse verzameling.
- Hoge dingen tegen de achterwand, lage dingen in de hoeken; niets hoogs midden in de zaal behalve wat de puzzel nodig heeft.
- De puzzel leest als eerste, de versiering als laatste: versiering is minder fel en kleiner dan de puzzelonderdelen.

## Netjes: lucht ertussen
- **Nooit een rij van verschillende dingen schouder aan schouder.** Tussen twee losse dingen minstens een vrije cel, behalve als ze samen een hoekje vormen (tafel met stoel) of een herhaling zijn (drie gelijke kratten, een heg).
- Reken op **hooguit drie tot vijf stuks versiering per scherm** (15×10 cellen), wanden meegeteld. Bij twijfel weglaten. Minstens de helft van de vloer die geen puzzel is, blijft leeg.
- **Jordi (27 dec): "zorg dat assets elkaar niet onnodig overlappen".** Voorwerpen, tekens en wandversiering vallen niet over elkaar heen en steken niet over een rand, zuil of podium. Reken op de getekende pixels, niet op de cellen: hoge dingen reiken 2 à 3 cellen naar boven. Overlap mag alleen als het moet (iets staat óp een tafel, de speler loopt achter iets langs).
- Symmetrisch bij de ingang en rond het podium; in de rest niet gespiegeld.
- Eén wandversiering per wandstuk, met gelijke tussenruimte. Geen drie soorten slingers, lampen en borden naast elkaar.
- Moet een cel dicht zijn voor de puzzel, los het dan op met één groot ding, een muurtje, een heg of een verhoging in plaats van met vijf losse spullen.
- Dit is geen "rustig maken" van tekeningen: elk ding houdt licht, schaduw en binnenlijnen (geen effen vlakken). Er staan er alleen minder, op betere plekken.
