# Zwart gat fase 3: sprite r2

Vanaf `../sprite_r1/sprite_r1.png`, niet opnieuw gereduceerd. Resultaat `sprite_r2.png` (64×64, 11 kleuren + transparant, zelfde palet als r1). Vel `vel.png`: r2 | r1 | model op 8×, onder r2 op 1×/2× licht en donker.

## Meetgereedschap
- `px.py`: geeft per spritepixel zijn **eigen 2×2-blok in het natieve model** (exact terug te rekenen via de r1-keten: 2×-reductie fase 00 + geschrapte rijen/kolommen; gecontroleerd: 0 afwijkingen met r1's kale groepen). `meet(y,x,r)` = aandeel per kleurgroep + gemiddelde helderheid (r=1: 4×4-blok).
- `modelraster.py`: sprite naast het model op het spriteraster (elke spritepixel toont zijn 4 modelpixels), gebruikt voor alle vergelijkingen.
- `r2.py` voert alle reparaties uit en logt elke pixel met meting in `wijzigingen.txt`; `diffcheck.py` bewijst dat er buiten de zones niets veranderde (`diffcheck.txt`).

## Wat er per zone veranderde (82 pixels; buiten de zones: 0, zie diffcheck.txt)
| zone | px | regel (alles uit de meting van het eigen modelblok) |
|---|---|---|
| 1+2 bol: oranje + spiraal | 49 | Lijfpixels in de bol die in r1 zwart/oranje/blauw-wit waren, opnieuw uit de meting: **blauw-wit** bij W ≥ 2/4, of W = 1 naast een pixel met W ≥ 3 (armen op modelbreedte); **oranje alleen bij O ≥ 3/4** (r1 gaf oranje ook bij 2/4 = gelijkspel, dat maakte de ring); anders zwart. Randpixels die zwart waren blijven buitenlijn. Losse oranje pixels zonder oranje buur (modelstreep < 1 px op 64-maat) → zwart. Oranje totaal 114 → 99 px (model: 8,5% van de figuur ≈ 105 px); blauw-wit 105 → 125 px. |
| 3 oranje onder de bol / tussen bol en dij | 5 | Oranje terug waar het model O ≥ 3/4 meet; r1 had die pixels als buitenlijn zwart gemaakt (afwerkstap) of als lijf. |
| 3 nabije dij | 2 (+3 die in de bolzone/oranjezone vallen; log: 6) | Drie pixels die het model als dij meet (1/4) maar r1 wegliet, aan de rechterrand (44,39), (46,40), (47,41): worden de buitenlijn; de oude lijnpixel ernaast krijgt de gemeten lijftoon. Rand loopt nu 39-39-40-41-41 i.p.v. recht. |
| 3 tenen | 3 | (60,47) achterpoot, (57,29) en (58,31) voorpoot: model meet daar lijf (teen), r1 had zwart. Achterpoot: twee tenen met lijn ertussen; voorpoot: twee teentjes. Geen pixels toegevoegd of weggehaald. |
| 4 kop | 23 | Toon uit de modelhelderheid van het 4×4-blok rond de pixel (≥ 60 → 4, ≥ 40 → 3, anders 2): gebogen overgang van licht linksboven naar donker rechtsonder zoals het model. Hooglicht 5 alleen op de eigen modelpixels van de glansstreep (eigen blok ≥ 80): een schuine streep i.p.v. het platte vlak van r1. Lichtkant-randpixel een tint donkerder. Ogen, ooglid (23,17), zwart en mond-loos onveranderd. |

(De zonetelling in diffcheck.txt telt elke pixel in de eerste passende zone; `wijzigingen.txt` geeft per pixel de regel en de meting.)

## Zelf nog zwak
- De linker oranje band loopt nog van hals tot onderaan de bol: het model meet daar echt 3–4/4 oranje (de arm van de hals naar beneden). De dunne oranje streep linksonder/onderaan in het model (1/4 per blok) valt op 64 px weg.
- Blauw-wit is nu ruimer dan het modelaandeel (10% vs 7,4%); de armen lezen wel als spiraal. Als het te zwaar oogt: de regel "W = 1 naast W ≥ 3" laten vallen.
- Dij: alleen 3 randpixels erbij; de dij blijft aan de bovenkant smal omdat het model daar zwarte bol meet.
- Losse blauwe pixel aan de linkerrand van de bol (uit r1, buiten de zones) staat er nog.
