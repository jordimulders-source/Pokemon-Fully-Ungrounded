# Ronde 5: de testkaarten speelbaar en verbonden (22 dec)

Jordi: "probeer deze test routes maar speelbaar te maken en in de game te zetten", "en aan elkaar te verbinden", "gewoon als allereerste beta build", "houd ook rekening met connecting routes", "dan kan je ook slim met tiles omgaan". **Zit in de ROM**; een nieuw spel begint hier. Beelden: `wereld.png` (alle kaarten), `emulator.png`.

## De wereld
Locro Lagoon (Rode lagune) = Rocoto Road (Laguneroute) – Salterra (Zoutvlakte) – Altiplano Trail (Hoogvlakte) – La Caltura (Startstad) – Nevado Pass (Bergroute) – Helado Heights (Sneeuwbergen; `=` naadloos, `–` korte schermwissel).
- **Rocoto Road** (nieuw): zoutplekken gaan onderweg over in lagunegrond; zelfde tegelset als Locro Lagoon, daarom naadloos.
- **Nevado Pass** (nieuw): droog gras → plekken sneeuw → alles wit, in één tegelset.
- **Rusty Rails (Spoortunnel)** (Altiplano Trail ↔ Salterra), **Mirror Cave (IJsgrot)** (Nevado Pass ↔ Helado Heights), **Geyser Grotto (Lagunegrot)** (doodlopend, items): één tegelset samen.
- Rand van elke kaart: 8 cellen marge met bomen of rotsen, zodat je nooit een afgekapte kaart ziet.

## Wat erin zit
Slaapkamer met Mom, starterkeuze op het plein (Palpaca, Bandolingo, Nocticue), 3 Pokémon Centers, 3 winkels, ±45 huizen met ieder een bewoner, 10 trainers, 24 items, wilde Pokémon op 7 plekken (lv 3–18), Old Rod van de visser. Gras dat meebeweegt heeft de kleur van de kaart (geel/wit).

## Van Claude, dus alles mag anders
Werknamen, teksten, trainers, items, levels, wilde Pokémon, muziekkeuze, de vorm van de twee routes en de grotten.

## Nog plaatshouder
- Gyms op slot (Ice, Ground). Binnenkant van huizen, Centers en winkels = Emerald.
- Uitgangen die nog nergens heen gaan zijn dicht met rotsen: La Caltura zuid, Helado Heights zuid, lagune west en oost.
- Regiokaart, deuranimaties, gevechtsachtergronden en bewegend water in de eigen stijl.
- Uitwerking van Jordi's opmerkingen over de kaarten zelf ("heb hier nog genoeg op aan te merken").

## Werkwijze
1. `python3 tools/concept/kaarten/spel.py <map> [groep ...]`: tekent en compileert (marges, gedrag per cel, gedeelde tegelsets). Groepen kunnen naast elkaar draaien.
2. `python3 tools/grounded/maptools/sielo_wereld.py <map>`: schrijft tegelsets, layouts, kaarten, scripts, items, trainers en wilde Pokémon. **Overschrijft `data/maps/`: teksten en events wijzigen in `sielo_inhoud.py`.**
3. `python3 tools/grounded/debug_zone_warps.py`, `make -j8`, en lopen met `tools/grounded/maptools/looptest.py`.
