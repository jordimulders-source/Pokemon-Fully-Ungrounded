# Binnenkanten van de gyms (gestart 26 dec)

Jordi: "werk ook maar aan interieur van de gyms, of laat agents dat doen". Goedgekeurde ideeën: Zandloper, Lont, Stoet, Dakraam en Planeten (`docs/concept/GYMS.md`). Er staat nog geen gym leader (die komt later, Jordi); het podium is leeg.

| Gym | Plek | Stand |
|---|---|---|
| 1 Ground, De Zandloper | Salterra | speelbaar in de ROM, wacht op Jordi: `zandloper/zaal.png`, `zandloper/zandloper.mp4` (oplossing uitgespeeld) |
| 3 Fire, De Lont | San Picante | speelbaar in de ROM, wacht op Jordi: `lont/zaal.png`, `lont/lont.mp4` (oplossing uitgespeeld) |
| 6 Bug, De Stoet | Rio de Saudade | speelbaar in de ROM, wacht op Jordi: `stoet/zaal.png`, `stoet/stoet.mp4` (oplossing uitgespeeld) |
| 7 Grass, Het Dakraam | Switi Moksi City | nog te bouwen |
| 8 Cosmic, De Planeten | Astrazonas | nog te bouwen |

## De Zandloper
- Twee ringen naast elkaar op één kaart: links boven, rechts beneden, plek voor plek boven elkaar. Zes stoppen; de oplossing trekt er vier, twee zijn een valkuil.
- Een stop eruit: het zand zakt naar dezelfde plek beneden. Boven bult → vlak → kuil, beneden kuil → vlak → bult; alleen vlak is begaanbaar. De camera kijkt eerst naar de bak en dan een ring lager.
- De zandlift zet één zaal terug. De lift in de leaderzaal gaat naar de ingang en blijft daarna open, dus de puzzel hoeft maar één keer.
- `zandloper.py` bewijst bij elke bouw dat je nooit vast kunt lopen (alle 5744 standen).

## De Stoet
- Vier zalen op één kaart. Wie je aanspreekt, sluit direct achter je aan (vooraan in de rij); de rest loopt precies jouw pad na. Alle trommels van één kleur moeten tegelijk bezet zijn, dan gaat het doek van die kleur open.
- Zaal 1 (twee dansers): drie trommels op een rij, hoe het werkt. Zaal 2 (vier): de volgorde waarin je ze ophaalt bepaalt of je er nog uit komt. Zaal 3 (zes): halverwege een hek met drie trommels, daarna vier trommels in een ruit; dan worden ze Metapod en Butterfree en vliegen ze weg.
- Vast of opnieuw beginnen: praat met iemand uit de rij of met het bordje naast de mat. Een gehaalde zaal blijft open. Na zaal 3 is de deur achterom bij de ingang open.
- `stoet.py` bewijst bij elke bouw met `stoet_zoek.cpp` (positie + staart + trommels) dat elke zaal op te lossen is en dat je bij elke klem iemand uit je rij kunt aanspreken. Kleinste oplossing: 28, 68 en 130 stappen.
- Gevechten: één plek, `HIER KOMT HET GEVECHT` in `tools/grounded/maptools/gymzaal_stoet.py`. Spelregels in de ROM: `src/gym_stoet.c`; decor: `stoet_decor.py`; test: `zaaltest_stoet.py`.

## De Lont
- In elke zaal staan bij de oven een kruitvat, de vuurmond en een emmer. Pak een zak, loop een ronde en steek het spoor bij de vuurmond aan: de vlam rent je route na, met de camera erachteraan.
- Alles wat recht naast het spoor staat, vat vlam. Alle korven van een zaal moeten in één keer branden (dan gaat de deur open), anders doven ze. Een touw blijft door: het laat een brug zakken of een hek omhoogspringen; het teken op de paal staat ook bij de brug of het hek.
- Kom je op je eigen spoor, dan vervalt de lus ertussen (die blijft als losse korrels liggen); recht teruglopen veegt het spoor op. De emmer zet de zaal terug.
- Zaal 1: twee keer aansteken, zaal 2: drie keer, zaal 3: vier keer; elk met precies één winnende ronde. `lont.py` rekent dat bij elke bouw na. Zalen zoeken: `lont_zoek.py`.
- De standen wisselen alleen terwijl je bij de oven staat, met de emmer ernaast: vastlopen kan dus niet.
- Spoor, vlam en camera: `src/gym_lont.c` (tabellen uit `gymzaal_lont.py`). Testen: `python3.11 tools/grounded/maptools/lonttest.py <uitmap> oplossing|rand|stad [film.mp4]`.

## Een gym bouwen of wijzigen
1. Tekenen en puzzel controleren: `cd tools/concept/kaarten; python3 -B zandloper.py` (de zaal zelf: klasse `Zaal` in `gymzaal.py`).
2. In de ROM: functie per gym in `tools/grounded/maptools/gymzalen.py` (staat een plek in `GYM`, dan gaat de deur in de stad vanzelf open), dan `sielo_wereld.py <w>` en `debug_zone_warps.py`.
3. Uitspelen in de emulator volgens de oplosser: `python3.11 tools/grounded/maptools/zaaltest.py <uitmap> zandloper 1 [film.mp4]` (script 1 van `testrom.py` = `warp MAP_ZOUTVLAKTE_GYM, 7, 44; waitstate`).
