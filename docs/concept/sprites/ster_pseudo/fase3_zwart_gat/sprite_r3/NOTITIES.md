# Zwart gat fase 3: sprite r3

Vanaf `../sprite_r2/sprite_r2.png`. Resultaat `sprite_r3.png` (64×64, 11 kleuren + transparant, palet r1/r2). Vel `vel.png`: r3 | r2 | model op 8×; daaronder de bol op 12× (r3 | r2 | model gelijkmatig op dezelfde maat); r3 1×/2× op licht en donker.

## Methode
Oorzaak van de rechte balken en de hoekige kern: het schraprooster van r1 (hele rijen/kolommen weg) plus mijn r2-regel "oranje alleen bij ≥ 3/4". Daarom in de **lijfzone** (bol, nek, dijen) de modelpixels opnieuw toegewezen op een **gelijkmatige afbeelding** op de doelmaat (`resample.py`):
- afbeelding sprite → natief lineair gefit op de r1-keten in die zone (x: 2,397 natieve px per spritepixel, y: 2,478; restfout ≤ 1 spritepixel), zodat de zone aansluit op de rest;
- per spritepixel het eigen modelvenster (2,40 × 2,48 natieve px) met oppervlakteweging: aandeel per kleurgroep. **Er wordt geen kleur gemengd**: de groep wordt gekozen, de tint komt uit het palet via de gemeten helderheid van die groep (zelfde toongrenzen als r1);
- keuze: transparant bij ≥ 0,5 achtergrond; blauw-wit bij ≥ 0,5 W; oranje bij ≥ 0,45 O; anders lijf (N > Z) of zwart. Met deze drempels komen de aantallen op het modeloppervlak: oranje 87 px (model 87), blauw-wit 74 (model 65);
- brug: een pixel met ≥ 0,2 W (of O) tussen twee sterke W- (O-)pixels aan tegenovergestelde kanten wordt W (O), zodat dunne bogen niet in streepjes breken (10 W, 2 O);
- buitenlijn van dijen/nek zoals r1: schaduwkant zwart, lichtkant een tint donkerder.
- Niet aangeraakt: scherven en elke pixel die aan een scherf grenst (gaten blijven: 13 losse stukken, net als r2), kop, ogen, snuitpunt, schouderband (kolom ≥ 31 boven rij 31), staart en spies, voeten/tenen (rij ≥ 55).

Hulpjes: `px.py` (r1-blok per pixel), `modelraster.py`, `naast.py` (sprite naast het model op de gelijkmatige afbeelding), `r3.py` (alles), `diffcheck.py`.

## Pixels per zone (237 gewijzigd; buiten de zone 0, scherven 0; `diffcheck.txt`)
| zone | px |
|---|---|
| nek (y22–30, x24–30) | 20 |
| bovenrand bol (y29–30) | 3 |
| bol: spiraal, oranje, rand (y31–47) | 136 |
| dijen + oranje tussen/onder de bol (y44–54) | 78 |

## Coördinator-punten, eigen meting
1. **Spiraal:** de armen buigen nu: arm over de bovenkant (y32–33) naar links omlaag (x23–24) en onderlangs (y42–43) naar rechts omhoog; tweede boog rechts (x31–33, y35–43); binnenkrul y34–36. **Kern:** het model meet op deze maat 0 % blauw-wit in y35–41 × x26–30, dus de zwarte kern is ±5×6, niet 3–4 px. Ik volg de meting.
2. **Oranje links:** gebogen band van de nek langs de linkerbinnenkant (x20–23) omlaag; binnenste oranje boog tussen de armen (x21–24, y37–42) staat er weer.
3. **Oranje rechts:** lijn langs de rechterbinnenrand van y34 tot y41 (x36–38).
4. **Oranje onder:** schuine boog y44–47 (x27–32) en het oranje tussen de dijen (y49–52) volgen de meting.
5. **Rechterrand bol:** de meting (achtergrond ≥ 0,5) legt de rand op x39 (x40 is 100 % achtergrond, x39 21 %). Dat is de breedte van het model op deze maat (natieve rij 101: bol x64–113 = 50 px = 21 spritepixels). Niet smaller gemaakt.
6. **Nek:** het model heeft een dunne oranje lijn links (natief x73–77) en een **brede** oranje band (natief x81–90, 6–7 px = 2,5 spritepixels), geen twee dunne lijnen. Volgens de meting staat er nu: dunne lijn (x24), donkere nek (x25–26), band 2–3 px (x26–28).
7. **Dijen:** rechterdij ovaal ±7×10 (x33–40, y44–54) met gebogen glans (y47–51); linkerdij ±7×6 (x21–28, y48–54).

## Zelf nog zwak
- Overgang van de gelijkmatige zone naar het schraprooster eromheen (verschil ≤ 1 px): bij de nek/kopachterkant (y22–24) en de voorpoot (y54–55) kan een lijn 1 px verspringen.
- De zone gebruikt een andere techniek dan de rest van de sprite (rest = r1-schraprooster). Bevalt dit, dan kan dezelfde gelijkmatige toewijzing later ook voor kop en scherven, maar dat valt buiten deze opdracht.
- Kern en rechterrand zijn bewust niet volgens de keurdercijfers aangepast (zie 1 en 5).
