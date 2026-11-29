# Langpootmug: frontsprite r3 (kleur, schaduw, volume en belijning; maker, 29 nov)

Start: `../r2/langpootmug.png`. De vorm is bevroren. **Silhouet-diff met r2 = 0** (`schrijf.py` telt pixels waar leeg en gevuld verschillen: 0, figuur 1027 px). 16 kleuren incl. transparant.
Volgorde: `meet.py`/`vlaklum.py` (modelhelderheid per spritepixel via `kaart.s2n(y+9,x)`; de r1-kaart staat 9 rijen lager dan de sprite, gemeten met een alpha-match) → `groepen.py` (groepenkaart) → `kleur.py` → `kop.py` → `vleugel.py` → `ontkorrel.py` → `schrijf.py` → `vel.py`.

## Palet (helderheid = 0,299R+0,587G+0,114B)
| idx | naam | RGB | lum | gebruik |
|---|---|---|---|---|
| 1 | zwart | 20,14,18 | 16 | buitenlijn aan de schaduwkant, vals oog, oogring, schaduwrand van de verre poten |
| 2 | W3 / iris | 116,104,104 | 108 | vleugeladers, selout van de vleugel, iris (koel) |
| 3 | wit | 248,248,240 | 247 | witte pixel in de pupil |
| 4, 5 | geel, rood | 240,204,96 · 200,72,56 | 202 · 108 | vals oog (onveranderd) |
| 6–9 | H0–H3 kop/achterlijf | 250,238,214 · 228,202,168 · 190,156,126 · 128,94,82 | 239 · 206 · 163 · 103 | warm crème → koel roodbruin; stappen 33/43/60 |
| 10–11 | W1–W2 vleugel | 208,200,188 · 166,156,148 | 201 · 158 | doorschijnend grijsbeige; stappen 43/50 (tot W3) |
| 12–15 | B1–B4 borst/poten | 204,152,100 · 152,100,62 · 100,62,44 · 56,34,36 | 162 · 111 · 71 · 41 | oranjebruin → koel donkerbruin; stappen 51/40/30 |
Hue shift: lichter = geler/warmer, donkerder = roder/paarser (H3, B4) of grijzer (W3).

## Per groep
- **Kop (K, 72 px):** lichtste groep. H1 als basis, hooglicht H0 als gebogen vorm linksboven (rij 20 x19–20 → rij 21 x18–19 → tussen de ogen x18 tot rij 25), H2 als sikkel rechts van het oog (x26) en aan de onderkant (rij 27–28), H3 alleen als bovenrand (selout), rand naar de vleugel en sprietvoet. Model: lichte kop met de lichtste plek tussen/boven de ogen (gemeten in `vlaklum.npy`: 176–221 daar, 116–159 aan de randen).
- **Spriet (S):** H1/H2 met H3-selout, zwart rechts.
- **Vleugel nabij (V, 238 px):** W1 waar het model licht is (vlaklum ≥ 118), W2 waar het donkerder is en als sikkel langs de zwarte schaduwrand (rechts/onder), aders = r2-aders in W3, bovenrand W3 (selout). Rijen 28–29 x31–40 horen bij de vleugel (gemeten met punten op het model), niet bij het achterlijf.
- **Vleugel ver (W, 88 px):** donkerder dan de nabije: W2 basis, W1 alleen waar het model ≥ 165 is, aders W3.
- **Achterlijf (A, 40 px):** H1 boven (licht), H2 midden, H3 onderkant en segmentranden, per r2-index (r2 legde ze uit de modelreductie).
- **Borst/handjes (B):** per r2-index (9→B1, 8→B2, 7/6→B3); binnenlijnen B4. Linker haak als buisje: buitenkant B2, binnenkant B1, onderkant van de lus licht (B1/B2) zodat de lus rond het gat sluit; de rechter hand is een lichte B1-streep schuin omlaag; het donker (B4) ertussen en het gat (transparant) scheiden de twee. Contrast hand ↔ achtergrond: lum 162 tegen 41.
- **Poten:** nabij B2 + B4-schaduwkant, knieën B1, aanzet B3; ver B4 + zwart, knieën B3 (zoals de donkere poten in het model).
- **Ogen en vals oog:** pixels onveranderd; alleen de iristint schuift mee (W3 116,104,104 i.p.v. 118,108,102).

## Belijning
Buitenlijn 1 px: zwart waar rechts/onder/rechtsonder leeg is, anders gekleurde selout (H3, W3 of B3 van de groep). Zwart binnenin wordt de donkerste eigen tint (H3/W3/B4), behalve in het vals oog, de oogring en naast de verre poten. Geen lichte tint op de buitenrand van kop, vleugels of achterlijf (gecontroleerd: 0).

## Netheid
`clusters.py` (8-buren): geen tintvlakjes < 3 px meer in kop, vleugels, spriet en achterlijf (op één aderpixel na, 13,46). De overblijvers (28) zitten in de poten en handjes: knieën en de 2 px brede buisjes, die bestaan uit lijnen van 1–2 px.

## Zelf gezien, nog zwak (eerlijk)
1. Handjes: op 2× lezen haak, gat en tweede hand; op 1× blijft het een klein licht kluwen onder de kop. Verder gaat alleen met vorm, en die is bevroren.
2. De aders van de nabije vleugel liggen deels als korte horizontale streepjes (r2-plekken); de modeladers lopen schuiner.
3. Het hooglicht tussen de ogen is in het onderste stuk een verticale lijn van 1 px (rij 23–25); boven buigt het mee met de kop.
4. De borst rechts van de handjes blijft donker (B3/B4) omdat daar de poten beginnen; het model is daar iets lichter bruin.
