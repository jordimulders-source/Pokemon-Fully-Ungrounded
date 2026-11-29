# Zwart gat (fase 3, Dragon/Cosmic pseudo): sprite r1

Resultaat: `sprite_r1.png` (64×64, geïndexeerd, index 0 transparant, 11 kleuren + transparant). Vel: `vel.png` (8× naast het model op dezelfde maat, 1×/2× op licht en donker, Salamence/Aerodactyl Gen 3 + Dundragoon/Awki ter vergelijking).
Silhouet 62 × 56 px (x 1–62, y 7–62; 1 px marge links/rechts/onder, zweeft dus boven wat lucht), 1240 figuurpixels.

## Methode (model overnemen, niets getekend)
Hele keten in scripts, opnieuw te draaien in deze volgorde (geeft exact dezelfde sprite):
1. `pitch.py`: Gemini-raster gemeten. Beste pitches 15,36 en 20,48 → gemene deler **5,12 px (200×200 raster)**; even en oneven rasterlijnen even sterk (2,96/2,95), dus 5,12 is echt de Gemini-pixel en niet 10,24. Fase x 4,0 / y 4,25.
2. `natief.py`: natief raster (201×201, figuur 155×137); per cel de meest voorkomende (geclusterde) modelkleur, geen mediaan of menging. `natief_4x.png`, tekstversie `natief_tekst.txt`.
3. `klassen.py`: kleurgroepen op natieve resolutie: Z zwart (lijn + bol/kern), A donkerbruine oranjelijn, N blauwzwart lijf/scherven, O oranje, W blauw-wit. Twijfelkleuren (grijs/lichtblauw) naar de groep die in hun 5×5-buurt het meest voorkomt. Witte gaten binnen de bol (spiraal zo licht dat ze als achtergrond telden) = W; drie gaten zijn echte achtergrond en blijven open (lus van de oranje band naast de hals, gat links van de hals, tussen de tenen; gecontroleerd op het model). Staartspies: binnenste was in het model bijna wit en lekte naar de achtergrond → convex omhulsel van de spiespixels = spies.
4. `half.py 0 0`: exacte 2×-reductie met regels (≥2 figuurpixels = figuur; meeste groep wint; gelijkspel: blauw-wit/oranje wint, anders de in de buurt zeldzaamste groep; 1 zwarte pixel blijft als de lijn anders breekt). Alle vier de fases door de hele keten gehaald; **fase 00 gekozen**: kop met snuit en hals, spiraal leest als spiraal ("6") en minder oranje ring dan de andere fases.
5. `schrap.py 0 0`: 78×69 → **62×56 door 16 kolommen en 13 rijen te schrappen** (aspect gelijk). Doelplekken gelijkmatig verdeeld; per plek de goedkoopste rij/kolom binnen ±2 (die het meest op zijn buur lijkt), nooit twee naast elkaar. **Kop telt half mee** (krimpt minder, zoals de beschermde kop bij Hanan Pacha); ogen en het hart van de kern nooit geschrapt. Geschrapt: zie `schrap_00.txt`. (Eerste probeersel met puur kosten-gestuurd schrappen plette de kop: 4 van de 17 kopkolommen weg, waarvan twee naast elkaar; daarom de gelijkmatige verdeling.)
6. `kleur.py 00`: palet per groep; **toon per pixel = gemeten gemiddelde modelhelderheid van de groep in het 2×2-blok** (geen handschaduw).
7. `scheid.py 00`: losse scherven los houden (zie zones).
8. `afwerk.py 00`: buitenlijn (zie zones).
9. `reparatie.py`: 4 benoemde pixels.
Hulpjes: `zie.py`, `close.py` (uitsnede op 16× naast het model), `png.py`, `vel.py`, `zones.py` (telling hieronder).

## Palet (index: RGB)
| idx | kleur | gebruik |
|---|---|---|
| 1 | 10,10,18 | zwart: buitenlijn + zwarte bol + kern |
| 2 | 30,36,58 | blauwzwart donkerst (ook selout lichtkant, ooglid) |
| 3 | 48,60,94 | blauwzwart |
| 4 | 76,96,140 | blauwzwart licht (facet scherven, kop, dij) |
| 5 | 126,150,192 | hooglicht |
| 6 | 112,48,24 | oranje donker / oranjelijn |
| 7 | 196,98,40 | oranje |
| 8 | 240,146,70 | oranje licht (ogen, banden) |
| 9 | 250,204,156 | perzik (vrij, nu niet gebruikt) |
| 10 | 88,120,156 | blauw-wit donker (spies schaduwkant, spiraalrand) |
| 11 | 158,198,222 | blauw-wit |
| 12 | 226,246,250 | blauw-wit licht |
Toongrenzen (modelhelderheid): N <35 / <52 / <95 / rest; O <70 / <140 / <195 / rest; W <150 / <205 / rest.

## Afwijkingen van de kale reductie, per zone (139 van 1240 pixels; kale reductie = `kleur_00.npy`)
| zone | scherven los | opschoning buitenlijn | losse reparatie |
|---|---|---|---|
| losse scherven | 15 | 64 | 0 |
| kop + hals | 0 | 11 | 2 |
| scherven aan het lijf | 0 | 3 | 0 |
| bol + spiraal + kern | 0 | 15 | 0 |
| poten + staart | 0 | 14 | 0 |
| staartspies | 0 | 13 | 2 |

- **Scherven los (15 px → transparant):** na de reductie raakten 7 paren stukken elkaar; in het model ligt overal een gat. Raakt een scherf het lijf/de kop, dan wijkt de scherf (lijf ligt ervoor); tussen twee scherven wijkt het stuk dat er relatief het minst door verliest. Pixels in `scheid_00.txt`. Resultaat: 13 losse stukken, net als het model.
- **Opschoning (120 px):** randpixels van delen die dik genoeg zijn: schaduwkant (rechts/onder) → zwart (37), lichtkant → selout één tint donkerder dan de eigen modeltoon (67; zo blijft het lichte facet van de scherven lezen). Spies: lichtkant 11, schaduwkant 10, binnenin 12 (14; geen zwart, het model heeft daar geen zwarte lijn). Losse 1-px-tintvlekjes in een groep → meest voorkomende buurtint van dezelfde groep (3). Ogen uitgezonderd. Dunne delen (1 px, oranje banden) houden hun kleur.
- **Losse reparaties (4 px, `reparatie.txt`):**
  - (28,13) lichtgrijs → zwart: witte anti-aliasvlek in het gat tussen kop en scherf; hoort bij de zwarte onderlijn van de kop.
  - (23,17) zwart → 2: losse zwarte pixel linksboven tegen het oranje oog las als **pupil** (ontwerp: geen pupil); in het model is het de donkere ooglidlijn → binnenlijn in de donkerste kopkleur.
  - (42,57) transparant → 11 en (42,58) 11 → 10: staartspies was na het schrappen op rij 42 maar 1 px breed; lemmet op 2 px gezet zoals rij 41 en 43. Dit is de enige pixel buiten het kale silhouet.

## Gecontroleerd
- Ogen: oranje vlakken zonder pupil (nabij oog 8 px, ver oog aan de snuitrand 3 px); geen mond.
- Kern: zwart (rij 36–43, kolom 25–31), rondom de blauw-witte ring; de zwarte kern en de buitenlijn raken elkaar niet, de ring leest op 8× en 2×.
- Staartspies overal ≥ 2 px, zwarte band aan de voet zoals het model.
- 13 losse stukken (lijf + 12 scherven), elk met een gat ertussen.

## Zelf nog zwak
- **Spiraal**: leest als "6"/ring rond de kern; de zwiepende armen van het model (dik begin linksboven, dunne binnenkrul) zijn op 64 px dunner en ronder geworden. Oranje rond de bol oogt zwaarder (meer als ring) dan in het model.
- **Poten**: de dij achter heeft rechts een vrij rechte rand en de voorste dij is smaller/minder rond dan in het model (schrappen maakt rondingen recht; Hitmonlee-les). Niet hertekend; kandidaat voor een gerichte reparatie naar het model als de keurder het ook ziet.
- **Kop** is door de halve weging iets groter t.o.v. het lijf dan in het model (bewust, zoals Hanan Pacha); snuitpunt is maar 1–2 px.
- Op een donkere achtergrond verdwijnen de blauwzwarte scherven grotendeels (kleur zoals het model; lichter maken mag, maar is een kleurkeuze voor de keuring).
- Losse zwarte pixel (50,36) tussen dij en poot is een stukje modellijn; laten staan.
