# Gebouwen in de vorm van onze Pokémon + standbeelden (26 dec)

**Jordi, letterlijk:** "gebouwen zoals de seviper in emerald battle frontier zijn tof, maak een aantal gebouwen gebaseerd op onze nieuwe pokemon, polijs ze echt goed, mogen best grotere gebouwen zijn en dan kijken we straks wat we ermee kunnen" · "daarnaast zou ik ook wat standbeelden willen van regionale baltoy en claydol" · over de voorkant: "anders heeft het geen nut" "als je niet een goed front aanzicht kan inschatten".

**Stand: ronde 3 van Claydol en ronde 2 van de rest, wachten op Jordi. Niet in de ROM, nog geen plek.**

## Ronde 3: alleen Claydol (27 dec)
**Jordi over ronde 2:** "de claydol staffen lijken bijna penissen, plus de mos klopt daar niet overal"

- **Losse armen** (klein en kolos): zelfgebouwde staaf met ronde knop vervangen door de armen van het model zelf, pixels overgenomen (`losse_arm`, `zet_arm` in `pokegebouwen.py`).
- **Mos** (`mos`): ligt op het 3D-oppervlak, alleen op wat naar boven wijst en binnen een deel; niet over ogen, rode verf of zijwangen. De oude Baltoy's gebruiken nog de vorige functie (`begroeid`).
- Beeld: `claydol_r3.png` (ronde 2 erboven); ronde 2 in `af_r2/`. De vellen van ronde 2 tonen nog de oude armen. Budget: klein 149/157 tegels, kolos 393/400, 1 of 2 paletten.

## Ronde 2 (27 dec)
**Jordi over ronde 1:** "de baltoy en claydol standbeelden zijn niet frontaal, alleen de grote, kan je die nog wat verbeteren, juiste perspectief, wat polishen. Van de gebouwen zijn er best een aantal bruikbaar. Glyptitan, Sipmate en Ludicolo zien er erg goed uit, moeten alleen nog wat opgepoetst worden, wat netter 3d, goed perspectief zodat ze niet uit de toon vallen"

- **Beelden:** Baltoy (klein en groot) en de kleine Claydol zijn opnieuw gebouwd als volumes recht van voren, net als de kolos en in dezelfde steenkleur. Ze waren eerst de driekwart-sprite op een sokkel. De kolos is niet gewijzigd.
- **Gebouwen:** stoep van natuursteen, ingang van één cel breed met kozijn en loper, contour in de kleur van het deel, vloeiende tinten, elke plaat en steen een eigen tint. Sipmate: ramen liggen in het oppervlak, de hele lach is de ingang. Ludicolo: baard in lokken, mouwplooien rond de arm, mond zichtbaar. Glyptitan: platen rond de hoorn, klauwen, donkere staartpunt zoals op de sprite.
- De andere vijf gebouwen zijn niet aangeraakt.
- Beelden: `gebouwen_r2.png` en `standbeelden_r2.png` (ronde 1 erboven), `in_de_stad_r2.png` (montage op de gymplekken, met de echte gym van Heracross linksboven). Ronde 1 staat in `af_r1/`.
- Maken: `pokegebouwen2.py <map> [naam]`, vellen: `pokegebouwen_r2vel.py`.
- Tegels/paletten ronde 2: Sipmate 369/7, Ludicolo 407/6, Glyptitan 425/9, Baltoy 53/1, Claydol 145/1, Baltoy groot 134/1. Glyptitan gebruikt veel paletten: bij plaatsing eerst kleurreeksen samenvoegen, zoals bij Ludicolo (13 naar 6).
- Gekeurd door een agent; de blik van Ludicolo vond die te boos ten opzichte van de sprite, die is bewust gelijk gebleven aan ronde 1.

## Ronde 1 (26 dec)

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

Beelden: `gebouwen_vel_r1.png`, `standbeelden_vel_r1.png`, `schermen.png` (ronde 1). Maken: `tools/concept/kaarten/pokegebouwen.py <map> [naam]` (vormen), `beeldhouw.py` (techniek), `pokegebouwen_vel.py` (vellen).
