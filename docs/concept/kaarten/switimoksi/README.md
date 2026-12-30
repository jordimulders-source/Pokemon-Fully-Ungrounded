# Switi Moksi City: ronde 2 (30 dec)

**Status: wacht op Jordi, niet in de ROM.** Ronde 1 is afgekeurd; de uitleg daarvan staat onderaan.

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
