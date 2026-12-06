# Hooiwagen frontsprite r2: rapport van de maker

Model: `../../model/model.png` (r5, 6 poten; het torentje gaat eruit zoals in r1). Opdracht: de zes reparatiepunten van de coördinator op r1.
Uitkomst: `sprite.png` (64×64, geïndexeerd, index 0 = achtergrond), `sprite_8x.png`, `vel.png` (r2 | r1 | model, en r2 op 1× en 2× op licht en donker).
Pijplijn: `gereedschap/maak.sh`.

## Methode
Natief raster (pitch 5,12) → torentje weg op het natieve raster → exacte 2× met regels. Deze stappen zijn gelijk aan r1 (zie `../r1/RAPPORT.md`). Daarna:
- **smal2.py (punt 2, verhoudingen):** één gelijke schaal voor de hele figuur: 0,649 breed en 0,693 hoog. Alleen de oogzone (natief kol. 68–96, rij 38–50) is ×1,25. Rijen worden geschrapt, niet gemengd. Poten schuiven als onderdeel naar hun afgebeelde midden, met de randen behouden; ze zijn 3–4 px breed. Brede runs worden geschrapt. Resultaat: figuur 64×53.
- **afwerk2.py:**
  - **Palet:** elk modellabel krijgt een tint van zijn materiaal.
  - **Rugkoepel (punt 3):** de bovenrand is gemeten op het natieve model (kol. 82–142, ook op de plek van het torentje) en met dezelfde afbeelding naar de sprite gezet. Een polynoom van graad 4 maakt er een gladde curve van, en elke kolom volgt de afgeronde curve.
  - **Kaak en glimlach (punt 5):**
    - De bovenrand van het crème is per kolom op het model gemeten (rij 51–64, zonder het oogwit). Per spritekolom geldt het gemiddelde van de gemeten punten.
    - Dat geeft de U-vormige glimlach van het model, ±1 px diep.
    - Boven de lijn is het rood, eronder crème. De lip is rood diep; de modelglimlach (natief kol. 80–85) is zwart.
  - **Buitenlijn:** zoals in r1. De koepel en de kaak zijn eerst gezet; de lijn gaat daarna eroverheen.
  - **Ogen (punt 1):** rond en zonder kader. De middens zijn de modelmiddens. De grootte komt uit het model: ±11 cellen = 4,5 px, middens 6,3 px uit elkaar.
    - Rechteroog 5×5, linkeroog (gedraaid, smaller) 4×5, met open hoeken.
    - Opbouw: dunne donkerrode omlijning, oogwit, donkere iris met zwarte pupil links-onder, glans linksboven in het donker zoals in het model, bruine iris onder en schaduw rechts in het oogwit.
  - **Knieën (punt 4):** de zes crème knobbels van het model zijn als componenten gemeten (middens). Elke knie is een ronde knobbel van 4×4 met eigen tinten: licht linksboven, schaduw rechtsonder en een lijn. De twee verre poten krijgen de donkere kniekleur, zoals in het model.
  - **Lijfschaduw (punt 6):** de tinten komen per pixel uit de modellabels (lichte band linksboven, rood midden, schaduw rechts), en de grenzen volgen het model. Er is niets met de hand bijgeschaduwd.

## Palet: 15 kleuren + transparant
r1 plus index 15, (108,96,86), voor de donkere knie op de verre poten.

## Afwijkingen van de kale reductie (`afwijking.txt`)

Per stap:

| Stap | Gewijzigde pixels |
|---|---|
| Rugkoepel | 6 |
| Kaaklijn en glimlach | 21 |
| Buitenlijn/selout | 177 |
| Ogen | 30 |
| Knieën | 54 |
| Ruis | 2 |

Per zone:

| Zone | Afwijkende pixels |
|---|---|
| Ogen (rij 12–20) | 48 |
| Rest van het lijf | 36 |
| Poten | 190 (vooral buitenlijn en knieën) |
| **Totaal** | **274 van 1114** |

## Eigen zwakke punten
1. **Ogen klein:** 4–5 px op de modelverhouding. Ze lezen als ogen met pupil en glans, maar zijn minder "bol" dan in het model, waar ze een lichte crème ring hebben. Het linkeroog steekt nauwelijks boven de lijfrand uit: het modelmidden valt hier precies op de rand.
2. **Voeten zonder vork:** in r2 zijn de voetinkepingen van r1 niet opnieuw gezet. Vooral de verste linkervoet is een wigje. Dit is een kleine reparatie voor r3.
3. **Rechts onder het lijf druk:** de donkere rechterpoot en de verste rechterpoot liggen dicht tegen elkaar, zoals in het model.
4. **Glimlach ±1 px diep:** op deze schaal is hij dat, met 3 zwarte pixels in de dip. Door de rode lip naast het zwart leest hij iets als een snorstreep.
