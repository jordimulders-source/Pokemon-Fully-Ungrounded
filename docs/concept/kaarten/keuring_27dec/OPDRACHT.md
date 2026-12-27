# Keuropdracht: valt dit asset uit de toon?

Project: Pokémon Fully Ungrounded, een GBA-game (pokeemerald) met een eigen getekende wereld, Sielo. Repo: /home/user/Pokemon-Fully-Ungrounded.
Vraag van de eigenaar (Jordi), letterlijk: "Ga eens alle mappen met assets af en controleren wat er allemaal uit de toon valt, wat er 2d is, niet consistent met de bedoelde artstijl en hoe een pokemon map eruit moet zien etc, doe dit samen met een hele zooi agents en controleer grondig".

**Alleen keuren.** Wijzig niets in de repo, commit niets, draai geen `make`. Schrijf alleen je eigen bestand in de scratchmap. Start zelf geen andere agents.

## Beeld
- `S` = scratchmap; beelden maken met `tools/concept/kaarten/keurbeelden.py <map>`, `$S/ref/` = echte Emerald-kaarten uit een oude checkout
- `$S/kaarten/<Kaart>_heel.png` (1x, hele kaart) en `<Kaart>_xNNN_yNNN.png` (2x, 40x30 cellen, gele celnummers langs de rand). Teruggelezen uit de echte ROM-data, met figuren erop. Een cel = 16x16 px. Bekijk van elke kaart in je pakket EERST het geheel en daarna ALLE uitsneden (Read-tool). Twijfel je: knip en vergroot zelf 4-6x met PIL (naar `$S/werk/<jouw naam>/`).
- De beelden missen animatie en weer. Knipperende lichten, water of mist die stilstaan zijn dus geen fout.
- De buitenste 8 cellen links/rechts en 6 boven/onder zijn marge (daar komt de speler niet, maar de camera ziet het wel).
- Vergelijk steeds met echt Emerald: `$S/ref/*_x2.png` en `*_heel.png` (oude Hoenn-kaarten). Bekijk er minstens drie vóór je begint.
- Eigen maatstaven: `docs/concept/kaarten/lacaltura/r8/*.png` (nieuwste stad: huizen met diepte, markt, dorpsspullen), `docs/concept/kaarten/gyms/gyms_in_de_stad.png` (gyms met volume), `docs/concept/kaarten/proto2/pokemon_centers_r2.png`.

## Bedoelde artstijl (oordelen van Jordi, uit docs/lessen/KAARTEN.md; lees dat bestand gericht als je meer nodig hebt)
1. **Kijkhoek van Emerald**: schuin van boven. Gebouwen niet van voren: dak/terras minstens zo hoog als de muur, muur ±28 px per verdieping, zijvlak of schuine hoek. "Die jij maakt zijn echt volledig front aanzicht en normaal ietsje meer van bovenaf".
2. **Volume**: elk ding heeft een lichte bovenkant én een donkerder voorkant, omlijning, schaduw. Daken, zeilen en tenten: nok + lichte en donkere zijde. Een rechthoek met strepen is "te 2d". Een sokkel/trede: bovenvlak en voorkant andere tint.
3. **Eén game**: "alle gebouwen moeten overduidelijk uit dezelfde game komen qua artstijl". Zelfde lijndikte, lijnkleur, pixelmaat, contrast, schaduwkant (licht van linksboven).
4. **Niet té geometrisch**: geen perfecte driehoeken, rechthoekige meren, eilanden op een raster, kaarsrechte randen, vierkante kaarten, herhaalde identieke golflijnen.
5. **Niet kaal of vlak**: "pokemon is altijd relatief kaal, wij gaan meer versieren en vol zetten"; "texturen zijn wel echt belangrijk"; geen effen vlakken.
6. **Netjes**: geen vlekjes, halve sprites, afgekapte koppen, open hoeken, gaten in een rand, verkeerde kleur door tegels samenvoegen, objecten half over een pad of klif, spul zonder schaduw waar de rest die wel heeft.
7. **Logisch als Pokémon-kaart**: bomen/rotsen aan de rand vormen een massa (geen los raster), kliffen hebben bovenrand/voet/hoeken/zijkant, pad loopt tot de deur en de trap, trap sluit aan, hoog gras als veld, deur is een echte opening op één cel, schaal klopt met de speler (16x32).
8. **Kleur**: kleurzones per gebied zijn goed; vloekende of ruisende kleuren, te weinig contrast tussen looppad en obstakel niet.

Neem ook mee wat een speler verkeerd zou lezen (lijkt beloopbaar maar is het niet, of andersom).

## Wat is géén bevinding
Smaak zonder regel hierboven, muziek, teksten, puzzelontwerp, ROM-techniek, dingen die Jordi al goedkeurde (doe wél een melding met `ernst` 1 als ze toch zichtbaar botsen). Verzin niets: elke bevinding moet je zelf op het beeld hebben gezien en op plek (x,y) kunnen aanwijzen. Controleer de coördinaten door de plek na te knippen. Weinig scherpe, kloppende punten zijn beter dan een lange lijst; maar sla geen kaart over. Is een kaart goed, zeg dat.

## Uitvoer: `$S/bevindingen/<jouw naam>.json`
```json
{"kaarten":{"<Kaart>":{"cijfer":1-10,"oordeel":"één zin: is dit een geloofwaardige Pokémon-kaart in de bedoelde stijl?","goed":"wat klopt"}},
 "bevindingen":[{"kaart":"<Kaart of bestand>","x":12,"y":20,"b":6,"h":5,"asset":"huis plat dak","cat":"2d|perspectief|stijl|kaal|geometrisch|slordig|vlek|kleur|logica|schaal","ernst":3,"wat":"wat je ziet, concreet, met pixelmaten waar het helpt","waarom":"welke regel/welk Emerald-voorbeeld","fix":"kortste oplossing","overal":["andere kaarten waar hetzelfde asset met dezelfde fout staat"],"bron":"functie/bestand in tools/concept/kaarten als je die snel vindt"}]}
```
`x,y,b,h` in cellen (uitsnede waarop het goed te zien is). Is het een los plaatje in plaats van een ROM-kaart: `kaart` = pad vanaf de repo en `x,y,b,h` in PIXELS, plus `"px":true`. Ernst: 3 = valt meteen op / breekt de stijl, 2 = duidelijk minder dan de rest, 1 = klein. Zelfde fout van hetzelfde asset op veel kaarten = één bevinding met `overal`. Nederlands, met gewone hoofdletters (geen namen in caps). Valideer je JSON met `python3 -m json.tool`.

Je eindbericht aan mij: hooguit 15 regels: de drie zwaarste structurele problemen, beste en slechtste kaart, en wat je NIET hebt kunnen controleren.

## Hulpmiddel: vlekmeting
`$S/vlek/uitslag.txt` = per drukke kaart de cellen waar de GBA-omzetting zichtbaar andere kleuren gaf dan de tekening; `$S/vlek/<kaart>.png` = getekend | omgezet | afwijking in rood (3 beelden naast elkaar, 1x). Handig om te bepalen of een vlek uit de omzetting komt.
