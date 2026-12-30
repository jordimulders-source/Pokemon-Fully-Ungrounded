# Langpootmug: frontsprite r5 (maker, 29 nov): 4 reparaties uit `../keuring_r4/KEURING.md`

Start: `../r4/langpootmug.png`, palet ongewijzigd (`normal.pal` = r4). Alles in `r5.py` (gelogd); `vel.py` maakt het vel.
**Silhouet-diff t.o.v. r4 = 0; pixel-diff buiten de vier zones = 0** (zones: lagere vleugel x26–45 y21–27, voorrand x30–50 y8–13, linker voelspriet = r3-groep W, rechtse poot x37–43 y39–46). 16 kleuren.

| # | px | wat |
|---|---|---|
| 1 aders | 45 | Oude rechte lopen in idx 2 (rij 23 x28–35, rij 25 x36–42, rij 26 x29–35) → W1 (het vlak eromheen). Nieuwe aders in W2 (idx 11), trapsgewijs in stapjes van 3–4 px, schuin omhoog vanaf de vleugelvoet. Ader 1 loopt (28,25) → (38,23), op de donkerdere modelband van rij 24 x30–37 (lum 122–125 tegen 147). Ader 2 loopt (31,26) → (42,24). |
| 2 voorrand | 11 | Rij 8–13: idx 2-pixels die niet aan transparant grenzen (de binnenste rij) → W1. De buitenste rij selout blijft, dus de rand is nu 1 px. Het model is hier 120–150 en het vlak eronder is W1. W2 gaf losse pixels van 1–2 px. |
| 3 voelspriet | 41 | Buitenrand aan transparant → selout H3 (idx 9); zwart aan de schaduwkant blijft. Binnenin de tint per pixel naar de modelhelderheid: ≥ 165 → H0, ≥ 118 → H1, ≥ 95 → H2, anders H3. Vlakjes < 3 px nemen de buurtint aan. Gemeten lichtste rug x14–15 rij 13–17 (164–187) → H0. Donkerder links en rechts ervan (x13 en x15–16, 75–110) → H2/H3 als sikkel. |
| 4 poot | 12 | Rechtse nabije poot, bovenstuk (x ≥ 38 + (y−39)·5/7): B1 links, B2 erachter, zwart alleen rechts. De verre donkere poot die door dezelfde box loopt (x34–38) is niet aangeraakt. |

## Zelf gezien
- De twee aders lopen evenwijdig, elk in trapjes van 4. Op 8× lezen ze als twee schuine aders, niet als strepen; op 1× als lichte aders.
- Rij 28 (de onderrand van de vleugel, een rechte run van 10 px in idx 2 uit r3/r4) valt buiten de opdracht en is niet aangeraakt.
- Tintvlakjes < 3 px in de zones: alleen 1-px stukjes van pootlijnen (zoals in alle poten) en drie oudere idx 2-randpixels (21,32), (22,31), (26,41).
