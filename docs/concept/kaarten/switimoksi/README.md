# Switi Moksi City: ronde 1 (30 dec, eerste schets)

Opdracht van Jordi: "Schets Switi Moksi City". **Status: wacht op Jordi, niet in de ROM.**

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
