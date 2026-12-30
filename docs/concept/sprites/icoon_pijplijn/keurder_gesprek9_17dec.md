# Keurder gesprek 9 (17 dec): Stinkling, Hoatoxin, Brainglass, Mainglass, Pecklith, Terroraxe

Normen: ICOON_WERKWIJZE bovenste regel, §0, §1, §3, §3b. Gekeken op 1× en vergroot (per pixel, indexdump), naast murkrow, spearow, fearow, doduo, dodrio, pidgeot, natu, honchkrow, haunter, gastly, alakazam, claydol, machamp, sandslash, torchic.
Kolommen: A herkenbaar / B niet negatief / vlek / effen vlak / kenmerken / oog (en mond) als oog te zien / cijfer.

## 1. Stinkling (stinkling_lijn/icoon_stinkling/m1)
| fase | A | B | vlek | effen | kenmerken | oog | cijfer |
|---|---|---|---|---|---|---|---|
| f00 | ja | nee | nee | **ja** | poten, vleugel, snavel ja; zwart lijf zonder tonen; gelige dons weg | zwak (2 px 15 naast 14) | 4 |
| f01 | ja | nee | nee | **ja** | idem, dons 1 px | ja (2 px met lichte pixel ernaast) | 4,5 |
| f10 | ja | nee | nee | **ja** | idem, dons 2 px | zwak (1 px) | 4 |
| f11 | ja | nee | nee | **ja** | idem, dons 1 px | zwak | 4 |
Geen kandidaat. Reden: het lijf is in alle fasen één blok lijnkleur 15 (rijen 14–22), geen tonen, geen binnenlijnen.
**Eén reparatie (kleurtabelregel):** `"53,56,64": 14` (nu 15). Deze tint (68 px, model x24–42 y23–44) is de lichte toon van het donslijf; samen met 34,37,46 staat hij op 15, waardoor het lijf lijnkleur wordt. NOTITIES zegt "lijf 1/14", maar geen enkele lijftint staat op 1 of 14. Met deze regel: lijf 14 + schaduw 15. Geen tinten samengevoegd (splitst juist).

## 2. Hoatoxin (stinkling_lijn/icoon/m1)
| fase | A | B | vlek | effen | kenmerken | oog | cijfer |
|---|---|---|---|---|---|---|---|
| f00 | ja | ja | nee | nee | kuif, zure veerpunten, gespreide vleugel, maskersnavel, rood oog + blauwe huid (2 px) | ja (rood met donkere spleet) | 7 |
| f01 | ja | ja | nee | nee | blauwe gezichtshuid ontbreekt | ja | 5,5 |
| f10 | ja | ja | nee | nee | alles, blauw 2 px | ja | 7 |
| f11 | ja | ja | nee | nee | blauwe gezichtshuid ontbreekt | ja | 5,5 |
Kandidaten: **f00 (7), f10 (7)**. f01/f11: blauwe huid rond het rode oog weg. Opmerking (geen afkeur): veel lijnkleur (±57 % van de pixels), zoals het model donker is; snavel 2 px dik dus grotendeels 15.

## 3. Brainglass (grainglass_lijn/fase2/icoon)
| ronde/fase | A | B | vlek | effen | kenmerken | ogen | cijfer |
|---|---|---|---|---|---|---|---|
| m1 f00 | ja | ja | **ja** (olijf 8 in lijf en rechterrand brein naast bruin 6) | nee | brein, ?, !, zandloper, zandstroom | matig (donkere band, glans links) | 5,5 |
| m1 f01 | ja | nee | **ja** | nee | idem | nee (één donkere band, geen glans) | 4,5 |
| m1 f10 | ja | ja | **ja** | nee | idem | ja (twee losse ogen, glans links) | 6 |
| m1 f11 | ja | ja | **ja** | nee | idem | matig (los, geen glans) | 5 |
| m2 f00 | ja | ja | nee | nee | alles | matig (ogen lopen via rij 11 in elkaar over, glans links) | 6,5 |
| m2 f01 | ja | nee | nee | nee | alles | nee (band van zes donkere px, geen glans) | 5 |
| m2 f10 | ja | ja | nee | nee | alles | ja (twee losse ogen, linker met 2 px glans) | 7 |
| m2 f11 | ja | ja | nee | nee | alles | ja, zonder glans | 6 |
Kandidaten: **m2 f10 (7), m2 f00 (6,5), m2 f11 (6)**. m1: olijf/bruin door elkaar (vlekken); m2 f01: ogen niet als ogen te zien. Rechteroog heeft in geen enkele fase glans (advies, geen afkeur). Glas van de zandloper wordt wit 3 i.p.v. lichtblauw (advies).

## 4. Mainglass (grainglass_lijn/fase3/icoon)
| ronde/fase | A | B | vlek | effen | kenmerken | ogen/mond | cijfer |
|---|---|---|---|---|---|---|---|
| m1 f00–f11 | ja | nee | **ja** (olijf 8, bruin 6 en tan 7 door elkaar in lijf en brein: camouflagepatroon) | nee | brein met krul, boeien, armen, zandloper | ja, wit + pupil; mond ja | 4,5 |
| m2 f00 | ja | ja | nee | nee | alles | ja (wit met pupil, mond 4 px lijn) | 6,5 |
| m2 f01 | ja | ja | nee | nee | alles | ja | 6,5 |
| m2 f10 | ja | ja | nee | nee | alles | ja | 6,5 |
| m2 f11 | ja | ja | nee | nee | alles | ja (iets minder los) | 6 |
Kandidaten: **m2 f00, f01, f10 (6,5), m2 f11 (6)**. m1: vlekken. Opmerking: lijf druk door de vele grijze binnenlijnen (komen uit het model); boeien paarsblauw 4/5 i.p.v. lichtblauw (advies).

## 5. Pecklith (pecklith_lijn/fase1/icoon/m1)
| fase | A | B | vlek | effen | kenmerken | oog | cijfer |
|---|---|---|---|---|---|---|---|
| f00 | ja | ja | nee | nee | haaksnavel, licht gezicht, bruin lijf, witte buik, oranje voeten | zwak (donkere streep naast grijs, geen geel) | 5,5 |
| f01 | ja | ja | nee | nee | alles | ja (geel + donker) | 6,5 |
| f10 | ja | ja | nee | nee | alles | ja (geel + pupil + wit, Pidgeot-achtig) | 7 |
| f11 | ja | ja | nee | nee | alles | ja (geel) | 6,5 |
Kandidaten: **f10 (7), f01 (6,5), f11 (6,5)**. f00: oog niet als oog te zien. Advies: snavel en rug worden grijs 14 (model: grijsolijf/donkerbruin), geen afkeur.

## 6. Terroraxe (pecklith_lijn/fase2/icoon/m1)
| fase | A | B | vlek | effen | kenmerken | oog | cijfer |
|---|---|---|---|---|---|---|---|
| f00 | ja | nee | nee | **ja** (snavel) | bijlsnavel (vorm), antraciet lijf met roest, roestkop, lichte poten | ja (wit + donker, donker tegen snavelrand) | 5 |
| f01 | ja | nee | nee | **ja** | idem | ja (wit + pupil) | 5,5 |
| f10 | ja | nee | nee | **ja** | idem | ja | 5 |
| f11 | ja | nee | nee | **ja** | idem | ja | 5 |
Geen kandidaat. Reden: de bijlsnavel (grootste kenmerk, ±20 px) is in alle fasen één toon 14 met alleen 2–3 px licht aan de rand.
**Eén reparatie (kleurtabelregel):** `"106,99,92": 1` (nu 14). Dit is de middentoon van de snavel: 56 van de 57 px liggen in de snavel (model x3–13, y30–42); nu valt hij op 14 samen met de schaduw 82,78,86, zodat de snavel effen wordt. NOTITIES zegt "snavel steen 2/1/14", maar 1 komt in de snavel niet voor. Met deze regel: snavel 2/1/14. Splitst tinten, voegt niets samen.

## Samenvatting kandidaten
- Stinkling: geen (lijf effen lijnkleur) → `"53,56,64": 14`
- Hoatoxin: m1 f00 7, m1 f10 7
- Brainglass: m2 f10 7, m2 f00 6,5, m2 f11 6
- Mainglass: m2 f00/f01/f10 6,5, m2 f11 6
- Pecklith: m1 f10 7, f01 6,5, f11 6,5
- Terroraxe: geen (snavel effen) → `"106,99,92": 1`
Alle versies gaan volgens §0 nr. 20/21/27 met deze opmerkingen naar Jordi.

## Herkeuring m2
Zelfde normen en werkwijze (1× + vergroot, indexdump).

### Stinkling m2 (= m1 met `"53,56,64": 14`)
Lijf is nu 14 met schaduw/binnenlijnen 15 (twee tonen) in plaats van één blok lijnkleur; vleugels en poten 1/2 zoals m1.
| fase | A | B | vlek | effen | kenmerken | oog | cijfer | kandidaat |
|---|---|---|---|---|---|---|---|---|
| f00 | ja | ja | nee | nee | lange poten, grijze vleugel, kromme snavel, donker lijf ja; gelige dons weg | ja (2 px donker met lichte pixels in de kop) | 6 | ja |
| f01 | ja | ja | nee | nee | alles, dons 1 px geel | ja (2 px donker, lichte ring ernaast) | 6,5 | ja |
| f10 | ja | ja | nee | nee | alles, dons 2 px | zwak (2 px donker tussen 14, gaat op in de lijnen) | 5 | nee |
| f11 | ja | ja | nee | nee | alles, dons 2 px | ja (donker + lichte pixel) | 6 | ja |
Kandidaten: **f01 (6,5), f00 (6), f11 (6)**. f10: oog niet los te zien. De losse gele donspixels zijn modeldons, geen vlek.

### Terroraxe m2 (= m1 met `"106,99,92": 1`)
Snavel heeft nu drie tonen: licht 2 aan de rand, midden 1, schaduw 14 onder/achter, plus de kaaklijn. Geen effen vlak meer; rest gelijk aan m1.
| fase | A | B | vlek | effen | kenmerken | oog | cijfer | kandidaat |
|---|---|---|---|---|---|---|---|---|
| f00 | ja | ja | nee | nee | bijlsnavel, antraciet lijf met roest, roestkop, lichte poten | ja (wit + donker, donker tegen de snavelrand) | 6,5 | ja |
| f01 | ja | ja | nee | nee | alles | ja (wit + pupil) | 7 | ja |
| f10 | ja | ja | nee | nee | alles | ja | 6,5 | ja |
| f11 | ja | ja | nee | nee | alles | ja | 6,5 | ja |
Kandidaten: **f01 (7), f00/f10/f11 (6,5)**.

## Keuring m3 (ogen)
Norm §0 nr. 39: donkere pupil 15 met een lichte pixel ernaast, los van de lijnen. Referentie naast elkaar gelegd: Terroraxe m2 f10 (pupil (9,14), wit 3 links, kop 6 eromheen) en Mainglass m2 f11. Per pixel nagelopen (coördinaten = icoon x,y). A, B: overal ja; vlekken en effen vlakken: overal nee (basis m2/m1 ongewijzigd buiten het oog).

### Stinkling m3 (m2 + `pupil` met grijze ring)
| fase | oog nr. 39 | toelichting | cijfer |
|---|---|---|---|
| f00 | ja | pupil (10,10), grijs 2 rechts en eronder, 14 links/boven | 6,5 |
| f01 | ja | pupil (11,10), grijs 2 links, rechts en eronder (ring) | 6,5 |
| f10 | ja | pupil (10,11), 2 rechts, boven en onder | 6 |
| f11 | ja | pupil (11,11), 2 aan drie kanten (ring) | 6,5 |
Alle vier kandidaat.

### Hoatoxin m3 (m1 + `pupil` met rode iris en lichtblauwe ring)
| fase | oog nr. 39 | toelichting | cijfer |
|---|---|---|---|
| f00 | ja | pupil (9,6), rood 13 links/onder, blauw 12 rechts | 7 |
| f01 | ja | pupil (9,6), blauw rechts/onder, rood maar 1 px | 6,5 |
| f10 | ja | pupil (9,7), rood links, blauw rechts/onder | 7 |
| f11 | ja, maar rood weg | pupil (9,7) met alleen blauw; rood oog (kenmerk) ontbreekt | 5,5 |
Kandidaten: f00, f10 (7), f01 (6,5). f11 niet (geen rood oog). Opmerking: de ring 12 = (98,148,164) is middenblauw, geen echt licht; het contrast met de pupil is genoeg.

### Brainglass m3 (m2 + `oog_vrij`)
Pixelvergelijking met m2: f10 is identiek; f00 2 px, f01 4 px, f11 2 px verschillen, allemaal 14 → 6 in het brein boven/naast de ogen. Aan de ogen zelf is niets veranderd (§0 nr. 36).
| fase | oog nr. 39 | toelichting | cijfer |
|---|---|---|---|
| f00 | nee | ogen vormen nog één donkere band in rij 11 (x11–17); glans 9 alleen diagonaal onder het linkeroog | 5,5 |
| f01 | nee | band x11–17, geen licht | 5 |
| f10 | half | linkeroog ja (donker (11–12,11) met 7 en 9 eronder, los door 14); rechteroog 2×2 donker zonder licht | 6 |
| f11 | nee | twee losse donkere ogen, geen lichte pixel | 5,5 |
Geen kandidaat volgens nr. 39 (geen fase met twee goede ogen). Het `glans`-vak geeft nergens een lichte pixel in het rechteroog.

### Pecklith m3 (m1 + `pupil` met gele iris)
KEUZE.txt zegt WEG voor f00/f01/f10, maar per pixel:
| fase | oog nr. 39 | toelichting | cijfer |
|---|---|---|---|
| f00 | nee | pupil (15,12) heeft geel links, maar 14 boven, rechts en onder: gaat op in de wenkbrauwlijn | 5,5 |
| f01 | ja | pupil (14,11): geel rechts, wit boven en onder, 7 links | 7 |
| f10 | ja | pupil (15,12): geel boven, wit links, rechts en onder | 7 |
| f11 | ja | pupil (14,12): geel boven en rechts, 7 links | 7 |
Kandidaten: f01, f10, f11 (7).
