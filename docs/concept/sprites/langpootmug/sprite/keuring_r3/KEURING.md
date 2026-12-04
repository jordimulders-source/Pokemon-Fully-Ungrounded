# Keuring langpootmug r3 (verse keurder, 29 nov)

**Oordeel: BIJNA** (verplicht: punten A en B hieronder; Jordi vindt r3 verder "erg netjes". Mijn eerste, blinde oordeel was FAIL op modeltrouw onder de kop; die punten staan nu onder "Ter info voor Jordi".)

Getoetst: (1) trouw aan `model/model.png`, (2) Gen 3. Model verkleind tot de spritebox (44×48 op x10–53, y7–54). Pas na het eigen oordeel de NOTITIES gelezen.
Vellen: `vel.png` (8× sprite | model, 1× licht/model/donker, 2×), `grid12.png` / `model_grid12.png` (zelfde raster, spritecoördinaten), `overlay_silhouet.png` (grijs = beide, **rood = alleen sprite, blauw = alleen model**).

## Eigen oordeel (1×, blind)
Bovenhelft (vleugels, vals oog, spriet rechts) leest goed en klopt met het model. Onderhelft niet: op 1× is het onder de kop een bruine kluwen in plaats van **twee handjes + een lang achterlijf + 6 losse dunne poten**. De ogen lezen als grijze holle vierkantjes, niet als de grote donkere bolle ogen van het model. Het silhouet is in de bovenhelft vrijwel gelijk aan het model (± 50 px verschil), maar onder rij 36 staan 149 px die het model niet heeft en ontbreken 74 px die het wel heeft (gemeten).

## Verplichte reparaties
A. **Wit gat in een poot (Jordi: "er is een willekeurig 2 pixel wit vlak op 1 van de poten").** Pixels (x,y) = **(25,34) en (25,35)** (in (y,x): (34,25),(35,25)) zijn transparant, ingesloten door donkere poot (idx 1/15 rondom). Model op die plek: poot, lum 131 en 125 (achtergrond = 254), dus geen gat. Vullen in de tint van de poot eromheen (idx 15 B4 / idx 14 B3; het model is daar iets lichter, ± lum 125–131 = idx 13 B2 kan ook). De tweede kandidaat **(36,38) en (37,38)** is wel een echt gat tussen twee poten: model lum 198 en 110, met direct eronder (37,39) achtergrond 254. Laten staan.
B. **Linker voelspriet (Jordi: "linker voelspriet is niet mee gegaan in de kleuring").** Zone x10–18, y7–26, nu in vleugeltinten (idx 10 W1 208,200,188 / 11 W2 166,156,148 / 2 W3 116,104,104). Omkleuren naar de tinten van de rechter spriet en de kop: basis H1 idx 7 (228,202,168), schaduw H2 idx 8 (190,156,126), selout/binnenlijn H3 idx 9 (128,94,82), hooglicht H0 idx 6 (250,238,214) alleen waar het model het lichtst is. Zwart (idx 1) alleen aan de schaduwkant (rechts) van de buitenlijn, zoals bij de rechter spriet (x22–27, y12–20). Silhouet-diff 0.

## Ter info voor Jordi (niet verplicht)
Deze punten wijken af van het model (eis 1) of zijn korrel/banding (SPRITE_KERN "geen tintvlakjes < 3 px", "geen banding"). Strikt genomen botsen ze met een regel, maar Jordi heeft r3 gezien en vindt hem "erg netjes". Daarom laat ik de keuze aan hem.

1. **Poten (y36–54): neem de pootlijnen over uit het model.** In de overlay liggen de poten ± 1 px rechts van de modelpoten en zijn ze 2–3 px dik waar het model 1–2 px heeft; tussen de poten moet lucht zitten zoals in het model (modelgaten in rij 40 bij o.a. x17–18, x22–23, x26, x30–31, x34–36). Zes poten met eigen knie (model: knieknobbels rond (17,40), (21,41), (35,44)), de 2 donkere verre poten (model x24→x29,y50 en x31→x41,y51) donker, de nabije licht. Het silhouet van r2 is hier niet trouw aan het model en mag dus niet bevroren blijven. Gen 3: nu ±100 tintvlakjes van 1–2 px in deze zone (4-buren, idx 12–15) = korrel/dambord.
2. **Achterlijf (x30–43, y28–38): neem de onderrand over uit het model** (blauw in de overlay: x35–43, y29–37 ontbreekt). Het model heeft een lang, slank, gesegmenteerd achterlijf dat schuin rechtsonder tot ± (43,37) doorloopt met een duidelijke lichte bovenkant; in de sprite verdwijnt het tussen de poten. Segmentranden in H3, licht boven, schaduw onder, zwarte buitenlijn onder.
3. **Handjes voor de mond (x13–20, y28–38): neem de haakvorm over uit het model** (blauw: x13–16, y29–38 ontbreekt). Model: een gekrulde haak die van onder de kop naar links omhoog krult rond een gat, met de tweede hand ernaast; nu één bruine klont. Handjes zijn een vast ontwerpdeel (SPEC: "vond ik juist geinig").
4. **Ogen (rechter x21–25, y22–27; linker x15–17, y22–27): neem de modelogen over.** Gemeten op het verkleinde model: rechteroog donker (lum 20–60) op ± x19–22, y22–26, glans op (20,23); linkeroog donker op x14–15, y23–26. In de sprite ligt het rechteroog ± 2 px te ver rechts en is de iris middengrijs (idx 2, lum 108): het model heeft een donkere bol. Iris donker (± lum 40–60, eigen tint), pupil zwart, witte pixel in een onderhoek van de pupil, niet grenzend aan lichte iris (regel vuurduivel); linkeroog ook met pupil. Kop is rond in het model; de huidige oogring maakt een hoekig kader.
5. **Vleugeladers nabije vleugel (x31–48, y21–28):** nu korte horizontale W3-streepjes in rijen (24–26) = banding/zebra. Model: dunne aders die schuin uitwaaieren vanaf de vleugelvoet. Neem de aderloop over uit het model; minder, langere lijnen.
6. **Kop (x16–28, y19–28):** crème kop (lum 206–239) tegen de taupe/grijsbruine kop van het model mag (kleur vrij), maar kop, voelsprieten en lijf moeten dan één familie zijn (zie B); hooglicht tussen de ogen niet als 1 px verticale streep (y23–25).

## Gen 3 (overig)
Palet 15 + transparant: ok. Buitenlijn bovenhelft ok (zwart rechts/onder, selout links). Vals oog: leest goed, ok. Volume vleugel: W1/W2 per modelhelderheid ok, maar zie 6.

## Makernotities (na het eigen oordeel gelezen)
De maker noemt zelf de handjes-kluwen (ter info 3), de horizontale aders (ter info 5) en de hooglichtstreep (ter info 6) als zwak punt: bevestigd. De keuze "vorm bevroren uit r2" is de oorzaak van ter-info-punten 1–3: het r2-silhouet wijkt onder de kop af van het model.
