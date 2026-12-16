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

## 7. Open (voor Jordi)
- **Aangepaste Emerald-versies:** via Gemini met de Emerald-sprite als bijlage, of passen wij de pixels zelf aan (kleur, kledingstuk, rekwisiet)? GEMINI.md zegt "geen bijlage" voor nieuwe ontwerpen; voor een aanpassing ligt een bijlage voor de hand.
- **Overworld:** elke nieuwe trainer heeft ook een 16×32-overworldsprite nodig (`docs/lessen/OVERWORLD_WERKWIJZE.md`); volgens de regel "frontsprite eerst" pas later?
- Welke klassen eerst.
