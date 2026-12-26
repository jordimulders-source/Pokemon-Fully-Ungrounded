# Gebouwen in de vorm van onze Pokémon + standbeelden (26 dec)

**Jordi, letterlijk:** "gebouwen zoals de seviper in emerald battle frontier zijn tof, maak een aantal gebouwen gebaseerd op onze nieuwe pokemon, polijs ze echt goed, mogen best grotere gebouwen zijn en dan kijken we straks wat we ermee kunnen" · "daarnaast zou ik ook wat standbeelden willen van regionale baltoy en claydol" · over de voorkant: "anders heeft het geen nut" "als je niet een goed front aanzicht kan inschatten".

**Stand: ronde 1, wacht op Jordi. Niet in de ROM, nog geen plek.**

- Principe van de Battle Pike: de Pokémon zelf, recht van voren, ís het gebouw en je loopt er zelf in.
- Alleen soorten waarvan de voorkant uit sprite en model af te leiden is. Pitarex en Blasphlamous vallen af tot er een vooraanzicht is.
- Kleuren komen uit de frontsprites.

| Bestand (`af/`) | Pokémon | Ingang | Cellen | Tegels | Paletten |
|---|---|---|---|---|---|
| `gengas` | Gengas | tandvlees in de grijns, tong als loper | 13×12 | 343 | 5 |
| `sipmate` | Sipmate | open mond; ogen zijn ramen, kom met rietje op het dak | 13×13 | 317 | 3 |
| `salticonda` | Salticonda | poort in de onderste ring | 13×11 | 304 | 4 |
| `djrotom` | DJ Rotom | mond met equalizer | 15×12 | 280 | 6 |
| `ludicolo` | Ludicolo (gaucho) | tussen het haar; hoed is het dak, met vuur erin | 13×11 | 389 | 5 |
| `blobble` | Blobble | onder de mond | 13×10 | 312 | 2 |
| `starmie` | Starmie (regional) | boog van glazuur | 13×11 | 329 | 6 |
| `glyptitan` | Glyptitan | tussen de voorpoten, onder de kop | 15×13 | 396 | 7 |
| `baltoy` / `claydol` | regional | standbeeld, sprite 1-op-1 op een sokkel | 5×5 / 7×7 | 49 / 99 | 2 / 1 |
| `baltoy_groot` | Baltoy (regional) | standbeeld, het model op eigen pixelraster | 8×8 | 110 | 2 |
| `claydol_kolos` | Claydol (regional) | groot beeld, armen op eigen voetstukken | 14×11 | 392 | 1 |

Elk beeld heeft ook een oude versie (`_oud`: mos, verweerde verf). Grens per kaart: 1024 tegels, 13 paletten; gemeten met `gba.py`, elk gebouw los en zonder kleurverlies.

**Zelf ingevuld door Claude (staat niet op de sprite):** de ingangen en treden, de ramen van Salticonda, het plaatpatroon op het schild van Glyptitan, vuur in de hoed van Ludicolo, knoppen op DJ Rotom, de koekvloer onder Starmie, de sokkels.

**Let op:** de speler ziet maar vijf cellen omhoog. Wie voor de deur staat ziet bij de meeste het gezicht maar deels (`schermen.png`); het hele gebouw zie je pas van een afstand of met een camerabeweging bij binnenkomst.

Beelden: `gebouwen_vel.png`, `standbeelden_vel.png`, `schermen.png`. Maken: `tools/concept/kaarten/pokegebouwen.py <map> [naam]` (vormen), `beeldhouw.py` (techniek), `pokegebouwen_vel.py` (vellen).
