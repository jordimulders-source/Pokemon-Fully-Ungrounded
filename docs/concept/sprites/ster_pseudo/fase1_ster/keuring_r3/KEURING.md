# Keuring sprite_r3, fase 1 ster-lijn (onafhankelijke keurder)

Getoetst volgens `docs/lessen/SPRITE_KERN.md`: (1) trouw aan het model, (2) Gen 3 volgens onze eisen. Afgesproken en dus geen fout: oog zonder pupil, geen mond, vliesbinnenkant mag qua kleur afwijken, maat ±40×35.
Coördinaten = (x, y) in `sprite_r3.png`; natief = sprite + (1, −7).
Hulpbestanden hier: `sprite_8x.png`, `model_512.png`, `model_crop.png`, `naast.png` (natief | r3 op 12×, raster per 5), `maatstaf.png` (r3 naast Skinguin, Dundragoon, Princadee, Zapacha, Swablu, Bagon op 1× en 3×), `eiland.py`.

## Eindoordeel: **PASS**

## Blind (8× naast model en maatstaf)
- Leest op 1× meteen als een kleine blauwe draak met een bleke, gloeiende bol als lijf; de vleugel is duidelijk zichtbaar (blauwe rand + bot langs de voorrand). Formaat past bij Bagon/Swablu als eerste fase.
- Silhouet en onderdelen volgen het model: ronde kop met snuitbult, licht oog, voorpootje links, schuine ovale plaat op de bol, nabije dij met glans, voetje onder de bol, sikkelstaart met opstaande punt, vleugel met getande achterrand. Niets toegevoegd of weggelaten.
- Volume: licht linksboven (kop: glans 6 linksboven, schaduw 3 rechtsonder; bol: witte kern links-midden, ijsblauwe sikkel onder en rechts, dikker dan links). Belijning kop/poten: blauwe selout links/boven, zwart onder/rechts, geen om-en-om. Bol met gekleurde lijn (licht- en donkerteal), zoals Swablu's wolk dat ook doet.

## Metingen
- Naast `natief.png` (12×): elke rand en elk onderdeel ligt op de natieve cellen; afwijkingen alleen waar r1/r3 ze verantwoorden (kop-bovenrand 2 px, AA-pixels).
- Bolomtrek: links x 20 (y 36–39) → x 19 (y 40–44) → trap 2-2-1-1-1 naar onder; rechts x 40 (y 37–39) → x 41 (y 40–43). Runs ≤ 5 op een cirkel met r ≈ 11,6 (natuurlijke run aan de flank ≈ 6): rond, geen knik.
- Eilandjes < 3 px in vulkleuren: alleen in de vleugelstijl (x 34–38, y 32–35), in het vlies (39,27), (40,27), (43,27) en de glans van de dij (34–36, 49–51). Alle overige meldingen zijn lijnpixels.
- Om-en-om zwart/donker op één buitenrand: niet gevonden.

## MOET
Geen.

## MAG (geen fout; alleen als er toch een ronde komt)
1. Vleugelpunt (51,35), (49,36), (51,36): in natief is dit bijna wit (250–252); alleen (50,36) is rand (195). Het hangende lobje lijkt daardoor 1 px groter dan in het model. Kan naar natief: rand alleen op (50,36), (49,36)/(51,35)/(51,36) transparant, mits het lobje x 49–50 dan nog een gesloten rand heeft.
2. Vleugelstijl (x 34–38, y 32–35) is lijn-vul-lijn met enkele pixels (2-3-2). Komt uit het model (natief rij 25–28: donker-midden-donker), leest op 1× goed; op 8× druk.
3. Rechterflank bol: strepen A-9-9-A (x 36–40, y 37–45) lopen evenwijdig aan de rand. Komt uit het model (natief: licht, donkerder band, lichte rand, lijn), dus trouw; de enige plek waar het richting banding neigt.
4. Staart: bovenrand y 44, x 42–47 recht en de punt x 48, y 42–46 verticaal; dit is precies het natieve raster van het model, dus geen fout.
5. (39,37): 1 donkere pixel bovenop de dij (al door de maker genoemd), modeldekking 0,7; leest als een nopje, mag blijven of naar de dijtint.
