# Interieurs (gestart 27 dec)

**Jordi:** "laten we de interieuren van gebouwen gaan aanpassen, vetter, mooier, interessanter maken".

Uitgangspunt: 143 huizen delen nu vier Emerald-kamers; alle Pokémon Centers en winkels zijn ook hetzelfde.

## Ronde 1 (wacht op Jordi, niet in de ROM)
Zes proefkamers, `r1/vel.png` (los: `r1/<naam>.png`, meubels: `r1/meubels.png`). De mensen zijn alleen aankleding. De beelden komen uit de GBA-data (13 paletten, niets samengevoegd); in de emulator nog niet belopen. De plattegronden zijn nagerekend: elke open plek is bereikbaar.

| Kamer | Plek | Idee van Claude |
|---|---|---|
| center | La Caltura | Pokémon Center van leem, uitzicht op de bergen, geweven kleden, zithoeken |
| wever | La Caltura | wevershuis: groot weefgetouw, wol, lemen oven, slaapnis |
| samba | Rio de Saudade | sambaschool: verenkostuums, trommels, golven zoals de stoep van Copacabana |
| zout | Salterra | huis en meubels van zoutblokken, kristallen |
| boom | Astrazonas | ronde boomhut met een levende stam dwars door de kamer, jungle eromheen |
| berghut | Helado Heights | blokhut met open haard en een slaapvloer met trap |

Twee keer door een agent gekeurd; daarna stoel, ton en de zoutoven nog aangepast (door Claude zelf nagekeken).

## Techniek
- `tools/concept/kaarten/binnen.py`: kamer in elke vorm uit een plattegrond in tekst, vloeren, wanden, zonlicht, meubels als volume. `binnen_r1.py`: de kamers.
- Indelen: `python3 -B binnen_r1.py <uitmap> snel` (1 s, meldt onbereikbare cellen). Echt omzetten: zonder `snel` (±40 s).
- Twee kamers samen: 620–790 tegels. Voorstel: per plaats één tegelset (max. 1024 tegels) met de gedeelde meubels, en daarin alle kamers van die plaats.
- Naar de ROM: `BIN`, `MAT` en de Centers/winkels in `tools/grounded/maptools/sielo_wereld.py`; de zuster staat op (7,0) van het plan achter de balie (`k.achter`).
