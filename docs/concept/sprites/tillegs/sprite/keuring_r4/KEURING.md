# Keuring langpootmug r4 (keurder, 29 nov)

**Oordeel: BIJNA**: het ontwerp klopt nu. Er zijn nog 4 benoemde reparaties, alle binnen het bevroren silhouet.

Vellen: `vel.png` (r4 8× | r3 8× | model; 1× licht/model/donker/r3; 2×), `grid12.png` (spritecoördinaten), `overlay_silhouet.png` (rood = alleen sprite, blauw = alleen model). Coördinaten zijn (x,y).

## Eerst zelf gekeken (1×, 2×, 8× naast het model)
- **Leest als het model.** Grote ronde kop met twee donkere ogen, handjes als haak voor de mond, het valse oog op de vleugel, 6 losse dunne poten met lucht ertussen, en een slank achterlijf dat schuin rechtsonder doorloopt.
- **Silhouet tegen het model:** onder rij 36 is het verschil nu 12 px (r3: 149/74). De rest zit in de bevroren bovenranden.
- **Punt A:** het witte gat is weg. De drie overgebleven transparante eilanden zijn echte modelgaten:
  - (16,30): model 176–245
  - (17,35): het gat tussen de handjes
  - (33,37): model 202–221
- **Ogen:** zwarte pupil met een witte pixel in de onderhoek van de pupil, op (22,25) en (16,26). Ze staan op de modelplek. Dat is in orde.

## Reparaties (prioriteit)
1. **Aders van de nabije vleugel = rechte banden (harde regel).** Het gaat om rij 23 x29–36, rij 25 x37–43 en rij 26 x30–36: horizontale lopen van 7–8 px in idx 2 (84,76,82, lum 78). Op 1× en 2× lezen ze als drie donkere strepen dwars door de vleugel. In het model zijn de aders dun, middentoon en licht schuin uitwaaierend vanaf de vleugelvoet.
   - Kleur de aders in W2 (idx 11, 166,156,148) in plaats van idx 2.
   - Laat ze trapsgewijs met het model meelopen (stapjes van 2–4 px), niet als één rechte run.
   - De punten van de lijnen mogen blijven.
2. **Voorrand van de nabije vleugel te zwaar.** Rijen 8–13, x33–50: de bovenrand is 2 px dik in idx 2 (rij 10 x38–42, rij 11 x36–41, rij 12 x33–38 boven elkaar). Dit is de lichtkant, dus 1 px selout en geen bijna-zwarte dubbele rand. Het model heeft daar een dunne lijn.
   - Buitenste rij laten.
   - De binnenste rij naar W2 (idx 11) of W1 (idx 10), volgens de modelhelderheid.
   - Oorzaak: idx 2 is gedeeld door iris en W3 en is donkerder geworden. Het oog houdt idx 2, de vleugel gebruikt W2.
3. **Linker voelspriet (x10–18, y7–21): open lichte buitenrand en egaal vlak.**
   - **Buitenrand:** op rij 7–11 (x10–14, bovenkant en linkerrand) en rij 17–21 (de linkerrand bij x12–15) staat crème H1 (idx 7) op de buitenrand. Dat mag niet: geen lichte kleur op de buitenrand. Daar komt selout H3 (idx 9), net als op rij 12–13 x10.
   - **Binnenin:** het model is hier middentoon (lum 110–150). De middennerf (x14 rij 12–14, x16 rij 14–16, model 70–100) is iets donkerder, en rechts van de nerf is het donkerder (x16–17, model 90–110). Leg H2 (idx 8) als sikkel rechts van de nerf, op rij 13–20 x15–17, volgens de modelhelderheid. H1 blijft links, H0 alleen op de lichtste modelplek (x12, rij 8–9: 150–170).
4. **Meest rechtse nabije poot (x37–43, y39–46) is boven donker (F/1, = B4 + zwart).** Daardoor lezen er 3 donkere poten, terwijl het model er 2 heeft (x34→41 en x24→29). In het model is deze poot lichtbruin met een donkere schaduwrand, net als zijn onderste deel (x41–46, y47–51, nu C/E).
   - Het bovenste deel in dezelfde tinten als het onderste: B1/B2 (idx 12/13) met zwart alleen aan de schaduwkant (rechts).
   - Vorm ongewijzigd.

## Ter info (geen eis)
- **Tweede hand:** die gaat op 1× deels op in de borst (maker noemt dit zelf). In het model is de borst daar ook donker, dus dit is trouw. Laten staan, tenzij Jordi het anders wil.
- **Knieknobbel op (35,44):** staat in het model naast de poot. Terecht weggelaten.

## Makernotities (na het eigen oordeel gelezen)
De vier zwakke punten van de maker zijn bevestigd:
- voelspriet → reparatie 3
- tweede hand → ter info
- rechtse poot → reparatie 4
- voorrand → reparatie 2

Wat de maker niet noemt: de aders als rechte banden (reparatie 1) en de lichte buitenrand van de voelspriet (reparatie 3).
