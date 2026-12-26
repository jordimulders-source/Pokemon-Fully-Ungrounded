# Binnenkanten van de gyms (gestart 26 dec)

Jordi: "werk ook maar aan interieur van de gyms, of laat agents dat doen". Goedgekeurde ideeën: Zandloper, Lont, Stoet, Dakraam en Planeten (`docs/concept/GYMS.md`). Er staat nog geen gym leader (die komt later, Jordi); het podium is leeg.

| Gym | Plek | Stand |
|---|---|---|
| 1 Ground, De Zandloper | Salterra | speelbaar in de ROM, wacht op Jordi: `zandloper/zaal.png`, `zandloper/zandloper.mp4` (oplossing uitgespeeld) |
| 3 Fire, De Lont | San Picante | nog te bouwen |
| 6 Bug, De Stoet | Rio de Saudade | nog te bouwen |
| 7 Grass, Het Dakraam | Switi Moksi City | speelbaar in de ROM, wacht op Jordi: `dakraam/zaal.png`, `dakraam/standen.png` (elk luik open), `dakraam/dakraam.mp4` (oplossing uitgespeeld) |
| 8 Cosmic, De Planeten | Astrazonas | nog te bouwen |

## De Zandloper
- Twee ringen naast elkaar op één kaart: links boven, rechts beneden, plek voor plek boven elkaar. Zes stoppen; de oplossing trekt er vier, twee zijn een valkuil.
- Een stop eruit: het zand zakt naar dezelfde plek beneden. Boven bult → vlak → kuil, beneden kuil → vlak → bult; alleen vlak is begaanbaar. De camera kijkt eerst naar de bak en dan een ring lager.
- De zandlift zet één zaal terug. De lift in de leaderzaal gaat naar de ingang en blijft daarna open, dus de puzzel hoeft maar één keer.
- `zandloper.py` bewijst bij elke bouw dat je nooit vast kunt lopen (alle 5744 standen).

## Het Dakraam
- Drie moestuinen in een schemerige kas, elk met terrassen boven elkaar; per zaal staat er steeds één dakluik open (zaal 1 twee luiken, zaal 2 drie, zaal 3 vier). Elk luik schijnt op een vast vlak van 6x6 cellen; op de hoeken ligt hetzelfde teken (kleur en vorm) als op het bordje aan het touw.
- In het licht: rank = ladder, reuzenblad op het water = brug, heg = dicht, taroblad = lift. Staat de speler op het taroblad en trekt hij aan het touw ernaast, dan gaat hij mee omhoog (zaal 2 en 3) of juist omlaag (zaal 3).
- Oplossing: 4, 6 en 8 keer trekken. Een bel aan het begin en eind van elke zaal zet die zaal terug. De holle wortel in de leaderzaal gaat naar de ingang en blijft daarna open.
- `dakraam.py` bewijst bij elke bouw op de echte cellen dat je uit elke stand zowel het podium als de uitgang haalt, met de bel als mogelijke zet. Los gemeten zonder bel (26 dec): het podium blijft uit elke stand haalbaar; teruglopen naar de uitgang kan vanaf een hoger terras meestal alleen via de bel. Nieuwe zalen zoeken: `dakraam_zoek.py`.
- Schemer: `Dak.bouw` brengt alles in volle kleuren op zes paletten en maakt daar zes donkere van; een donkere tegel is dus dezelfde tegel met een ander palet. `ZAAD` (verdeling van de potten) is gekozen omdat alles dan zonder verlies past.
- ROM: `tools/grounded/maptools/gymzaal_dakraam.py`; test: `python3.11 tools/grounded/maptools/dakraamtest.py <uitmap> pad|extra [film.mp4]`.

## Een gym bouwen of wijzigen
1. Tekenen en puzzel controleren: `cd tools/concept/kaarten; python3 -B zandloper.py` (de zaal zelf: klasse `Zaal` in `gymzaal.py`).
2. In de ROM: functie per gym in `tools/grounded/maptools/gymzalen.py` (staat een plek in `GYM`, dan gaat de deur in de stad vanzelf open), dan `sielo_wereld.py <w>` en `debug_zone_warps.py`.
3. Uitspelen in de emulator volgens de oplosser: `python3.11 tools/grounded/maptools/zaaltest.py <uitmap> zandloper 1 [film.mp4]` (script 1 van `testrom.py` = `warp MAP_ZOUTVLAKTE_GYM, 7, 44; waitstate`).
