# Kaart- en emulatorgereedschap

Hulpscripts waarmee Claude kaarten bouwt, rendert en test. Draai alles vanuit de root van de repo. Bouwscripts van verdwenen Ungrounded-kaarten staan in `tools/grounded/archief/`.

| Bestand | Wat |
|---|---|
| `sielo_wereld.py`, `sielo_regio.py`, `sielo_inhoud.py` | De wereld van Sielo in de ROM: bouwen, plekken en verbindingen, en de teksten/trainers/items. Volgorde na een wijziging: `docs/lessen/KAARTEN.md`. |
| `gymzalen.py`, `gymzaal_*.py` | Binnenkanten van de gyms. |
| `sprite_bestaat.py` | Zoekt personages waarvan de sprite niet in de ROM zit (die staan er dan als Ninja Boy). Draaien na `make`. |
| `rondreis.py`, `sweep.py`, `looptest.py`, `looprom_test.py`, `zaaltest*.py`, `*test.py` | Emulatortests per onderdeel (`docs/lessen/TESTEN.md`). |
| `recaudio.py`, `recpcm.py`, `batchrec.py`, `audiocheck.py`, `stemcheck.py` | Muziek opnemen en controleren (`docs/lessen/MUZIEK.md`). |
| `movegif.py`, `movevideo.py`, `introvideo.py`, `nachtritvideo.py`, `sendoutvideo.py`, `titelvideo.py` | Beeldopnames uit het spel. |
| `render_map.py <MapNaam> <uit.png> <y0> <y1>` | Rendert een kaart (met rasternummers en rode vakjes voor events) naar PNG. |
| `gridrender.py` | `render(grid, prim, sec)`: rendert een raster metatile-id's (voor prototypes). |
| `landlib.py <Kaart> <x> <y> [y0 y1] [surf]` | Hulpjes voor objecten op bestaande kaarten (`Kaart`: gedrag/hoogte/botsing per tegel, `walk()` bereikbaarheid met hoogte, `apply_events()`); los gedraaid print hij de bereikbare tegels als ASCII (`.` bereikbaar, cijfer = hoogte van een vrije maar onbereikbare tegel). |
| `emu.py` | Headless mGBA: `Emu(rom)`, `press()`, `debug_script(e, k)`. |
| `testrom.py <map> "script 1" [...]` | Test-ROM met tijdelijke debug-scripts (regels met `;`), zet `debug.inc` daarna terug en maakt een savestate na de intro. |
| `make_intro_state.py <rom> <uit.bin>` | Savestate na de intro (opnieuw maken na elke rebuild). |

## Testen in de emulator
1. Zet tijdelijk een `warp MAP_X, 255, x, y` + `waitstate` in `Debug_EventScript_Script_N` in `data/scripts/debug.inc` (maak eerst een backup).
2. `make -j4`, kopieer de ROM, zet `debug.inc` meteen terug (**nooit committen**).
3. Maak een savestate met `make_intro_state.py`, laad hem, `debug_script(e, N)`, maak screenshots met `e.img.to_pil()`.

## Sneeuwtileset
- Gegenereerd door `tools/grounded/snow_tileset.py` uit `graphics/grounded/snow_src/` (CinnaYva). Namen staan in `data/tilesets/secondary/snow/metatile_names.json`.
- `python3 tools/grounded/snow_tileset.py --town` maakt voor Ashfrost een eigen primary `snow_town_base` (grond, kliffen, water, bomen, decor) en secondary `snow_town` (gebouwen): 2×512 tiles, 13 paletten. Daarna `make data/tilesets/primary/snow_town_base/tiles.4bpp data/tilesets/secondary/snow_town/tiles.4bpp`.
- **Nieuwe metatiles altijd achteraan toevoegen**, anders verschuiven alle nummers en raken bestaande kaarten kapot.
- Na het genereren: `make data/tilesets/secondary/snow/tiles.4bpp` vóór het renderen.
- Tile-budget: max. 512 tiles per tileset; `snow` ~445. Een primary + secondary samen geeft 1024 (zie Ashfrost).
