# Kaartenwerkbank
https://claude.ai/artifact/TwYXL5jtZb8tauAjmyat4o (slug `da2b3207-6840-4d70-a434-04afb82a4830`). Jordi bekijkt er alle 221 kaarten, loopt erdoorheen, prikt notities en past zelf tegels, loopbaarheid en de plek van personages/items aan. Alles komt uit de repo; er staat niets in dat niet in de game zit.

## "Verwerk de kaarten"
1. Uitlezen met `db_list` (`limit` 1000): collecties `notitie` (map, x/y/w/h in cellen, `bij` = script van het personage, tekst, status), `kaart` (oordeel goed/anders/opnieuw per kaart), `aanpassing` (`as_file: true`).
2. `python3 tools/concept/kaarten/werkbank/handwerk.py verwerk <bestand>`: zet cellen en verplaatsingen in `data/` en onthoudt ze in `handwerk.json`. Elke `LET OP` nalopen (onbereikbaar geworden plekken, overgeslagen kaart).
3. Notities uitvoeren zoals ze er staan (niet interpreteren; onduidelijk = vragen). Teksten en indeling: `sielo_regio.py` / `sielo_inhoud.py` / `wereld.py` / `proef7.py`.
4. `make -j4`, dan de werkbank verversen: `maak_data.py <map>`, `publish_files` met alle bestanden (`list_files` eerst; `mode: replace` als er minder bundels zijn).
5. Per verwerkte notitie `status: "klaar"` + `antwoord` (kort, wat er gedaan is). Verwerkte `aanpassing`-documenten pas verwijderen ná stap 2 én de push. Notities nooit verwijderen; dat doet Jordi.

## Goed om te weten
- Een aanpassing hoort bij één versie van de kaart (`basis` = crc van `map.bin`, ook in het document-id). Verandert de kaart in de repo vóór stap 2, dan slaat `handwerk.py` hem over: verwerk altijd eerst, bouw daarna. Oude versie nodig: check die commit uit.
- `sielo_wereld.py` past `handwerk.json` aan het eind opnieuw toe, dus herbouwen wist Jordi's werk niet. Wordt een plek opnieuw ontworpen, haal dan zijn blok uit `handwerk.json` (en zeg dat).
- Stempelen kan alleen met tegels van dezelfde kaart (tegelset); iets nieuws vraagt Jordi via een notitie. Uitgangen zijn vast. Binnenkaarten: alleen kijken, lopen en notities (huizen delen hun layout).
- Testen: map serveren met `python3 -m http.server`, Playwright met een nagemaakte `window.claude.use('db')`.
