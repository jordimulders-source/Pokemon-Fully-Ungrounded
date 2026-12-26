# Binnenkanten van de gyms (gestart 26 dec)

Jordi: "werk ook maar aan interieur van de gyms, of laat agents dat doen". Goedgekeurde ideeën: Zandloper, Lont, Stoet, Dakraam en Planeten (`docs/concept/GYMS.md`). Er staat nog geen gym leader (die komt later, Jordi); het podium is leeg.

| Gym | Plek | Stand |
|---|---|---|
| 1 Ground, De Zandloper | Salterra | speelbaar in de ROM, wacht op Jordi: `zandloper/zaal.png`, `zandloper/zandloper.mp4` (oplossing uitgespeeld) |
| 3 Fire, De Lont | San Picante | nog te bouwen |
| 6 Bug, De Stoet | Rio de Saudade | nog te bouwen |
| 7 Grass, Het Dakraam | Switi Moksi City | nog te bouwen |
| 8 Cosmic, De Planeten | Astrazonas | nog te bouwen |

## De Zandloper
- Twee ringen naast elkaar op één kaart: links boven, rechts beneden, plek voor plek boven elkaar. Zes stoppen; de oplossing trekt er vier, twee zijn een valkuil.
- Een stop eruit: het zand zakt naar dezelfde plek beneden. Boven bult → vlak → kuil, beneden kuil → vlak → bult; alleen vlak is begaanbaar. De camera kijkt eerst naar de bak en dan een ring lager.
- De zandlift zet één zaal terug. De lift in de leaderzaal gaat naar de ingang en blijft daarna open, dus de puzzel hoeft maar één keer.
- `zandloper.py` bewijst bij elke bouw dat je nooit vast kunt lopen (alle 5744 standen).

## Een gym bouwen of wijzigen
1. Tekenen en puzzel controleren: `cd tools/concept/kaarten; python3 -B zandloper.py` (de zaal zelf: klasse `Zaal` in `gymzaal.py`).
2. In de ROM: functie per gym in `tools/grounded/maptools/gymzalen.py` (staat een plek in `GYM`, dan gaat de deur in de stad vanzelf open), dan `sielo_wereld.py <w>` en `debug_zone_warps.py`.
3. Uitspelen in de emulator volgens de oplosser: `python3.11 tools/grounded/maptools/zaaltest.py <uitmap> zandloper 1 [film.mp4]` (script 1 van `testrom.py` = `warp MAP_ZOUTVLAKTE_GYM, 7, 44; waitstate`).
