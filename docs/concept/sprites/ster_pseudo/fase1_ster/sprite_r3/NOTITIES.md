# Sprite r3, fase 1 ster-lijn

Basis: `../sprite_r2/sprite_r2.png`; zelfde palet en plaatsing (sprite = natief + (−1, +7)). Alleen de 2 benoemde zones.
Scripts: `maak_r3.py` (reparaties, gebruikt `../sprite_r2/cellen.npz`), `diff_r3.py` (bewijs), `vel_r3.py` (vel model | r2 | r3).

## 1. Rechterkant bol (natief rij 30–38, x 36–42)
Gemeten in het model (1024 px): midden van de bollijn per rij, in cellen:
| rij | lijn (cellen) | midden |
|---|---|---|
| 30 | 41,08–41,60 | 41,3 |
| 31–32 | 41,67–42,32 | 42,0 |
| 33–36 | 42,38–42,97 | 42,7 |
| 37 | staart sluit aan | – |
| 38–39 | 41,73–42,38 | 42,05 |

Achtergronddekking cel x 43: rij 31 0,5 · rij 32 0,9 · rij 33–35 0,8/0,8/0,7 · rij 36 0,8. Cel x 42 in rij 31–32 is maar 0,32 lijn, de rest is bleek vlies/achtergrond; de bol stopt bij 41,67.
Het model is dus bijna recht, maar buigt in rij 33–36 0,7 cel naar buiten. In r2 stond de lijn in rij 31–36 op x 42 (6 recht). Nu staat hij in rij 30–32 op x 41 en in rij 33–36 op x 42 (runs 3-4). De pixels (31,42) en (32,42) zijn transparant geworden: het vlies-sliver van 0,68 cel past niet met een eigen lijn in 1 px.
Randverloop evenwijdig aan de omtrek, uit het model gemeten (rij 33: d1 206, d2 176, d3 177, d4 206, d5 211): d1 = lichte rand (10), d2–d3 = ijsblauw (9), d4 = 10. De tintstroken springen nu mee met de omtrek. Ze blijven wel grotendeels verticaal, omdat het model hier zelf verticale stroken heeft.

## 2. Nabije dij/poot (natief rij 39–49, x 33–40)
Vorm = cellen ≥ 40 % blauw in het model; glansgaten per rij gedicht. Onderaan (rij 45, x 34–35, dekking ≥ 0,6) ligt de dij vóór de bollijn. Lijnen:
- buitenkant: donkerblauw aan de lichtkant, zwart aan de schaduwkant;
- grens met de bol: donkerblauw (2);
- donkere modellijn tussen dij en rug/staart: 1 px per rij, de donkerste cel.

Binnen: tonen uit de gemiddelde celhelderheid, met glans (6) op x 36, rij 42–43 en licht (5) eromheen, zoals in het model. Omtrek links: 35-35-34-34-34-34 (rij 40–45), boven: 37 → 35–38.

## Diff r2 → r3 (diff_r3.py)
| zone | px anders | silhouet |
|---|---|---|
| 1 rechterkant bol | 14 | 2 weg: (31,42), (32,42) |
| 2 dij/poot | 21 | 0 |
| buiten de zones | **0** | 0 |

## Zwak
- Rechts blijven de ijsblauwe strook en de lichte rand 4–5 px verticaal: het model heeft daar zelf verticale stroken.
- Bovenop de dij staat 1 donkere pixel (39,37), modeldekking 0,7. Die leest als een nopje.
