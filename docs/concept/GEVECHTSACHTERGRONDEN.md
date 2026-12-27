# Gevechtsachtergronden

**Jordi (27 dec):** "Ik wil de achtergronden in fights leuker, mooier en dynamischer maken, wat kunnen we allemaal doen en hoeveel zou het kosten qua geheugen"; daarna: "probeer maar een aantal dingen". Eerder (22 dec): "wil ik zeker doen, gebaseerd ook op onze maps"; over beweging: "leuk zolang het niet teveel afleidt".

## Ronde 1 (27 dec): vier proeven, in de ROM, wacht op Jordi
Beelden en video's: `gevechtsachtergronden/r1/` (film is van vlak voor de laatste reparaties). Ontwerp en effecten zijn van Claude.

| Scene | Waar | Wat er geprobeerd is |
|---|---|---|
| **Salterra** | Zoutvlakte, buiten | twee lagen wolken met eigen snelheid, glinsterend water, sterren die 's nachts verschijnen |
| **Jungle** | Jungleafdaling, Astrazonas (buiten), Kruinwoud | vallend water en stromende poel, vuurvliegjes die 's nachts om de beurt gloeien |
| **Helado Heights** | Sneeuwbergen, Sneeuwtoppen | vallende sneeuwvlokken, noorderlicht 's nachts (overdag een wolkensluier) |
| **Kosmos** | trainers binnen de gebouwen van Astrazonas (dus de Cosmic-gym) | sterrennevel in lagen, lampen die rond het platform lopen; bij de laatste Pokémon van de trainer kleurt alles van blauw naar rood |

Alle buitenscenes hebben dag, avond en nacht (de klok van het spel). Alle vier kleuren langzaam mee met regen, zon, zandstorm, sneeuw en mist. De schaduw onder zwevers krijgt de kleur van de grond.

**Niet veranderd:** grotten, water, onderwater, legendaries en alle andere plekken houden de achtergrond van Emerald. Moves als Nature Power kijken nog steeds naar de ondergrond, niet naar het beeld.

**Kosten, gemeten:** alle vier samen met alle code ±26 KB, dus ±5 à 6 KB per scene. Twintig scenes is ±120 KB.

**Battle sim:** daar is geen plek in de wereld, dus elk gevecht krijgt willekeurig een van de vier of de gewone achtergrond.

## Techniek
- Beeld: `tools/grounded/gevechtsachtergronden.py` (±2 s, met voorbeeldmap als argument). Code: `src/fu_battle_bg.c`. Tabel van plek naar scene: `sSceneByMapsec` daar.
- **Nieuwe scene:** functie in het script, naam in `SCENES`, regel in `enum FuBattleBg` (zelfde volgorde) en in `sSceneByMapsec`.
- Elke kleur krijgt drie waarden (dag, avond, nacht). Het script verdeelt de kleuren over drie paletten van 15; "vervangen pixels" moet laag zijn, anders ontstaan er blokjes.
- **Kleurkring** (`kring`): water, lampen, noorderlicht. Kost geen tegels.
- **Band** (`banden`): stuk lucht dat horizontaal schuift. Een wolk moet helemaal binnen één band vallen en de lucht heeft geen dither. Het gaat via de VCount-interrupt, zodat de scanline-effecten van moves vrij blijven; het geluid houdt zijn eigen tik op lijn 150.
- Een move of terrein met een eigen achtergrond zet de scene stil; daarna wordt hij opnieuw getekend. Zolang een move de kleuren vasthoudt, bewegen de kleurkringen niet. Vlokken verdwijnen tijdens een aanval (sprites en paletten zijn dan voor de move). Glitch City gebruikt de gewone achtergrond.
- Testen: zet `gFuBattleBgForce` in het geheugen op het nummer van de scene, vóór het gevecht begint.
