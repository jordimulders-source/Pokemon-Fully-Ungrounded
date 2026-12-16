# Studie: hoe zien Gen 3-trainersprites eruit (16 dec)

Doel (Jordi, 16 dec): "We gaan trainers ontwerpen. Ik wil een combinatie van al bestaande trainersprites uit emerald, aangepaste versies ervan en original content. Voordat we beginnen, maak een studie van hoe trainers eruit zien, zodat jij dalijk mooie gepaste prompts voor Gemini kan maken."

Bron: de 99 Emerald-achtige frontsprites in `graphics/trainers/front_pics/` (zonder `_frlg`, zonder gasten uit latere generaties). Vellen in `studie/`: `emerald_vel_1.png` en `emerald_vel_2.png` (alle 99 in kleur, 3×), `emerald_silhouetten.png`, `zoom_4_trainers.png` (8×), `koppen_12x.png`. Metingen per sprite: `studie/metingen.tsv` (script `studie/ana.py`, vel `studie/vel.py`).
Let op: Misty, Erika, Lorelei en Agatha (zonder `_frlg`) zitten niet in Emerald (meegekomen uit Ungrounded); niet als maatstaf gebruiken.

## 1. Technisch (gemeten)
| Wat | Waarde |
|---|---|
| Doek | 64×64, 16 kleuren per sprite (index 0 = doorzichtig); eigen palet per trainer |
| Gebruikte kleuren | mediaan 15 (13–15); bijna altijd zwart (0,0,0) en wit (255,255,255) |
| Figuur | mediaan 40 breed × 59 hoog, ±1080 pixels; horizontaal gecentreerd (zwaartepunt x ≈ 32) |
| Onderkant | voeten op rij 62 (1 px marge); 29 van 99 lopen door tot rij 63 (Hiker, Drake, Battle Girl); niemand is afgekapt in bovenlijf-beeld: **altijd de hele figuur, van top tot teen** |
| Bovenkant | volwassenen beginnen bij rij 0–6, kinderen bij rij 12–19 |

**Grootte = leeftijd.** Kinderen zijn echt kleiner op hetzelfde doek: Youngster 48 hoog, Tuber 44–50, School Kid 49–50, Camper/Picnicker 45–52, Ninja Boy 45. Volwassenen 55–64. Een prompt moet dus zeggen of het een kind is.

## 2. Verhoudingen en pose
- **Kophoogte:** volwassenen ±5 koppen hoog (kop ±11–13 px van ±60), kinderen ±3–3,5 koppen (Youngster: kop ±16 van 48). Geen chibi, maar wel grote koppen en handen vergeleken met echte mensen.
- **Kijkrichting:** lijf vooraanzicht tot driekwart, kop vaak licht gedraaid; de figuur staat rechts op het scherm en kijkt naar de speler (links), maar beide kanten komen voor. Geen profielen.
- **Pose = beroep in één gebaar.** Elke klasse wordt herkend aan één handeling: Fisherman met hengel en lijn tot de rand, Bug Catcher met netje, Kindler met vuur in de hand, Bird Keeper met kooi, Guitarist speelt, Hiker leunt op een stok, Gentleman tikt zijn hoed aan, Battle Girl springt (met schaduw eronder), Cycling Triathlete op de fiets, Tuber met zwemband. Ongeveer een derde houdt een Poké Ball vast of gooit er een (los in de lucht naast de hand: Cooltrainer, Beauty, Sidney).
- **Spreidstand en uitgestoken armen** zijn heel gewoon (Team Aqua/Magma, Brendan): de figuur vult de breedte. Rustige types staan recht (Gentleman, Rich Boy, Steven).
- **Rekwisieten mogen buiten het lijf** tot aan de rand en zijn vaak groot (net, hengel, kooi, parasol, fiets, camera, koffers). Pokémon komen mee als rekwisiet (Pokéfan met Pikachu/Marill, Pokémaniac in Rhydon-pak).
- **Duo's** (Twins, Sis & Bro, Young Couple, Old Couple, Tate & Liza, Interviewers) passen samen in hetzelfde 64×64-doek: twee kleinere figuren naast elkaar, deels overlappend.

## 3. Lijn en schaduw
- **Buitenlijn:** donker, ongeveer de helft puur zwart (haar, schoenen, donkere kleding), de rest een donkere tint van de kleur ernaast (selout): huid krijgt donkerbruin (106,74,74)/(123,90,82), lichte kleding donkerblauw of grijs. Lichte figuren (Lady, Lass, Wallace) hebben bijna geen zwart.
- **Binnenlijnen** in de donkerste tint van dat materiaal, niet zwart (plooien, mouwnaden).
- **Licht van linksboven**, platte celschaduw: 2–4 tonen per materiaal, harde overgangen, nauwelijks dithering (alleen op fijne stof zoals de jurk van Aroma Lady).
- **Haar** in grote plukken/punten met een paar hooglichtpixels; het opvallendste deel van het silhouet (Flannery, Winona, Wally).

## 4. Gezicht (kop ±11–13 px breed)
- **Ogen:** een donker blok van 1–2 px breed en 2–3 px hoog, met 1 witte pixel ernaast als oogwit en soms 1 iriskleur; vrouwen vaak een 1-px wimperlijn erboven. Wenkbrauw = korte donkere streep in haarkleur.
- **Neus:** 1 pixel huidschaduw (of niets). **Mond:** 1–2 px; rood/roze bij vrouwen, donker huidbruin bij mannen; open lach = 2–3 px met een wit tandje (Hiker, Sailor).
- **Huid:** vrijwel overal dezelfde ramp: (255,222,205) licht, (238,180,148) midden, (197,139,106) schaduw, lijn (106,74,74). Getinte huid schuift die ramp op (Phoebe, Triathletes, Swimmers).

## 5. Kleur
- Per trainer één of twee hoofdkleuren + huid + haar + zwart/wit; 13–15 kleuren is het hele budget, dus geen kleine accenten die een eigen ramp nodig hebben.
- Hoofdkleuren zijn verzadigd maar niet neon (rood (197,65,65), blauw (90,131,189)/(65,90,139)); teams hebben een herkenbaar kostuumkleur (Aqua blauw/zwart, Magma rood/grijs).
- Poké Ball: rood (255,98,90)/(197,65,65) + wit + zwart, staat in de meeste paletten.

## 6. Wat dit betekent voor Gemini-prompts
Vaste regels uit `docs/lessen/GEMINI.md` blijven gelden (Engels, geen extra foto's, witte achtergrond, geen effecten, ≤16 kleuren, AVOID-regel). Voor trainers erbij:
1. **"official Pokémon Emerald trainer battle sprite (front pic), Ruby/Sapphire/Emerald style, 64×64"**: niet "Gen 3 Pokémon sprite".
2. **Hele figuur van top tot teen**, voeten op de onderrand, gecentreerd, figuur ±60 px hoog (kind: ±48 px en dat ook zo noemen).
3. **Leeftijd en bouw expliciet** (kind/tiener/volwassene/oudere; dik/slank): bepaalt hoogte en kopgrootte.
4. **Eén beroepsgebaar als pose**, met het rekwisiet bij naam en hoe hij het vasthoudt (zoals bij Pokémon: gedrag als pose-bron). Niet "dynamic pose".
5. **Driekwart vooraanzicht, kijkt naar de kijker of iets naar links.**
6. **Lijn en schaduw:** "dark outline (black and darker shades of each color), flat cel shading with 2–3 tones per material, light from top-left, no dithering, no gradients".
7. **Kleur:** hoofdkleuren per kledingstuk noemen (Gemini kan geen patronen, zie GEMINI.md), huid noemen.
8. **Gezicht klein:** "small anime eyes made of 2–3 dark pixels with one white pixel, 1–2 pixel mouth": voorkomt grote DS/Gen 5-ogen.
9. **AVOID:** Gen 4/5 trainer sprite style (DS, 80×80, dunnere lijnen), modern anime art, chibi, half-body/bust portrait, ground shadow (behalve bij een springende figuur), background, text, Pokémon logos.

### Sjabloon (nog niet gebruiken voor een echte trainer)
```
Create an official Pokémon Emerald trainer battle sprite (front pic), in the exact pixel style of the Ruby/Sapphire/Emerald trainer sprites (Game Boy Advance, 2004).
Canvas 64×64 pixels, plain white background, maximum 15 colors plus the background.
Subject: [leeftijd + geslacht + bouw], a [trainerklasse] from a South-American-inspired region. [1–2 zinnen kleding met kleur per kledingstuk].
Pose: full body from head to toe, standing in 3/4 front view facing the viewer, slightly turned to the left, [één gebaar met het rekwisiet].
Size: the figure is about [60 / 48 voor een kind] pixels tall, centered, feet touching the bottom edge.
Style: dark outline (black and darker shades of each color), flat cel shading with 2–3 tones per material, light from the top-left, no dithering, no gradients, no glow, no ground shadow. Small anime face: eyes of 2–3 dark pixels with one white pixel, a 1–2 pixel mouth.
AVOID: Gen 4/Gen 5 DS trainer sprites, modern anime illustration, chibi proportions, a bust or half-body portrait, background scenery, text.
```

## 7. Overworldsprite (mens, NPC)
Gemeten op 22 mensen in `graphics/object_events/pics/people/` (vel `studie/overworld_8_npcs.png`, 5×).
- **Formaat:** 144×32 = 9 frames van 16×32: 0 voor, 1 achter, 2 links (stil), 3–4 voor lopen, 5–6 achter lopen, 7–8 links lopen (rechts = gespiegeld links). Regel `-mwidth 2 -mheight 4` in `spritesheet_rules.mk` (GRAPHICS.md).
- **Figuur:** ±20 px hoog (19–21), 14–16 breed, voeten op y 30, boven 10–12 px leeg. **Kop ±de helft van de figuur** (±10 px): veel chibi'er dan de front.
- **Gezicht** voor: 2 ogen van 1×2 px, geen mond of 1 px; opzij 1 oog. Achter: alleen haar/hoofddeksel.
- **Lopen:** lijf blijft staan, alleen de benen wisselen (1–2 px), soms 1 px op en neer.
- **Kleur: gedeelde paletten.** Mensen gebruiken een van 8 gedeelde NPC-paletten (`OBJ_EVENT_PAL_TAG_NPC_1–4`, `_BLUE`, `_GREEN`, `_PINK`, `_WHITE`; NPC_1 het meest, 65×). De kleuren wijken daardoor vaak af van de front (Emerald-Hiker: bruine hoed op de front, roze op de overworld). Herkenning zit in **de vorm van het hoofddeksel/haar en de hoofdkleur**, niet in details. Een eigen palet kan (zie Brock in GRAPHICS.md) maar kost een paletslot.
- 11–15 kleuren, donkere omlijning (zwart en donkere tinten), 1 schaduwtint per kleur.

## 7b. Front naast overworld (16 dec)
Jordi: "Vergelijk de frontsprites met de overworlds." 31 klassen die in de repo zowel een front als een overworld hebben: `studie/front_vs_overworld_1.png` en `_2.png` (front 3×, overworld voor/achter/opzij 6×; script `studie/vgl.py`).
- **In Emerald horen ze vaak maar los bij elkaar.** Ongeveer de helft past echt: Youngster, Lass, Bug Catcher, Camper/Picnicker (groene pet), Gentleman, Black Belt, Psychic, Sailor, School Kid, Tubers, Swimmers, Expert F, Steven. De rest is een hergebruikte algemene NPC of wijkt in kleur af: Hiker (roze hoed), Fisherman (rode pet), Beauty (groen haar), Hex Maniac (zonder heksenhoed), Cooltrainers (paars haar in plaats van groen), Rich Boy, Ninja Boy, Pokéfans, Running Triathlete. Oorzaak: gedeelde NPC-paletten en hergebruik.
- **Wat meegaat als het past:** (1) vorm en kleur van haar/hoofddeksel (het belangrijkste: pet, strohoed, hoofdband, zwemmuts, punthaar); (2) één hoofdkleur van de kleding; (3) wat aan het lijf vastzit: baard, bril, zwemband, sjerp, matrozenkraag.
- **Wat nooit meegaat:** de pose (overworld staat altijd recht met armen langs het lijf), losse rekwisieten in de hand (net, hengel, stok, Poké Ball, gitaar, kooi), schoenen en kleine details. Uitzondering: de fiets, want die rijdt mee.
- **Bouw en leeftijd:** de overworld zegt bijna niets over leeftijd (Youngster 19 px, volwassenen 20–21); alleen dik/breed komt mee (Hiker 16 breed). Kinderen klein maken op de front, niet op de overworld.
- **Gevolg voor ons:** onze eigen trainers mogen strakker passen dan Emerald (hun eigen front erbij laten maken); bij een gedeeld NPC-palet blijft kleurafwijking onvermijdelijk, tenzij de trainer een eigen palet krijgt.

## 7c. Alles op één vel uit Gemini? (Jordi, 16 dec: "Idealiter zou ik een vel van Gemini willen met alles in 1 keer, maar weet niet of die dat kan")
Nog niet getest. Verwachting: één beeld met twee schalen (64×64 en 16×32) is het lastigst voor Gemini. Het risico is dat hij beide op dezelfde pixelgrootte tekent, of de overworld als verkleinde front zonder echte chibi-kop. Wat helpt: (1) noemen dat elke spritepixel in het hele vel even groot is (dan is het natieve raster terug te halen); (2) alleen de 3 stilstaande aanzichten vragen, want de loopframes zijn alleen benen en die maken we zelf (OVERWORLD_WERKWIJZE stap 5); (3) een vaste indeling (links de front, rechts de drie aanzichten op een basislijn). Test: Emerald-Bug Catcher als bijlage (`studie/test_bug_catcher_8x.png`), zodat het resultaat te vergelijken is met de echte Emerald-overworld. Prompt: `PROMPTS.md` → T1.

## 8. Besluiten (Jordi, 16 dec)
- **Aangepaste Emerald-versies:** "in eerste instantie Gemini" (met de Emerald-sprite als bijlage).
- **Overworld:** "beide tegelijkertijd bij voorkeur": front en overworld samen maken, niet eerst alle fronts.
- **Welke trainers eerst:** "nog niet besloten".

## 9. Werkwijze per trainer (voorstel)
1. **Nieuw Gemini-gesprek, prompt A (front)**, zie het sjabloon in §6. Bij een aangepaste Emerald-trainer: de Emerald-front op 8× als bijlage + "keep everything the same except: …".
2. **Zelfde gesprek, meteen erna prompt B (overworld)**: Gemini heeft zijn eigen front dan als referentie. Beide prompts staan samen in de chat, zodat Jordi ze achter elkaar kan plakken.
3. Jordi kiest; overnemen zoals bij Pokémon (GEMINI.md, OVERWORLD_WERKWIJZE stap 3: natief raster, exacte reductie, opschonen), palet van de overworld = een gedeeld NPC-palet waar het past.

### Sjabloon prompt B (overworld)
```
Now draw the overworld walking sprite of this same trainer, in the exact style of the Pokémon Emerald / FireRed overworld NPC sprites (Game Boy Advance).
Nine frames, each in its own 16×32 pixel box, side by side on one baseline: 1 facing down (front), 2 facing up (back), 3 facing left (side view), then two walking frames for each direction (down, up, left) where only the legs change.
The figure is about 20 pixels tall with feet at the bottom of the box; very chibi: the head is about half of the figure. Keep the same [hoofddeksel/haar], the same main colors and the same [rekwisiet als het meeloopt].
Face: two eyes of 1×2 dark pixels, no or a 1-pixel mouth; side view shows one eye; back view shows only hair/headwear.
Dark outline (black and darker shades), flat colors with one shade each. Show it enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no text.
AVOID: HeartGold/SoulSilver or Gen 4/5 overworld style, realistic proportions, more than nine frames.
```

## 10. Open
- Welke trainers/klassen eerst (Jordi: nog niet besloten).
- Overworld-voorbeeld als bijlage (bv. de Emerald-overworld van dezelfde klasse)? Nog niet getest; eerst zonder proberen.
