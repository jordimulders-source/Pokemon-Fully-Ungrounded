# Keuring hooiwagen r5 (onafhankelijk)

**Oordeel: BIJNA**

Bron van de maat: model verkleind met vlakgemiddelde op 15,2 modelpx per spritepx, uitgelijnd op de bbox (`model64.png`, `red.npy`, `cov.npy`). Silhouetvergelijking per pixel (dekking ≥ 0,4).

## Wat goed is
- Silhouet van poten en lijf ligt bijna overal binnen 1 px van het model; 6 poten, knieën, aarde, donkere verre poten kloppen (poten ongewijzigd sinds r3).
- Torentje weg, bovenrand loopt door: correct.
- Ogen: kijkrichting (pupil linksonder, iris eronder, sclera rechts), tan rand links/boven aan het linkeroog en rood-donkere rand aan het rechteroog = model. Ogen zijn ±1,5 px groter dan het model (model 3,3 en 4,3 px); verdedigbaar voor "ogen kan lezen".
- Leest op 1× als een Pokémon met gezicht.

## Jordi's lijfklachten getoetst
- "niet rond genoeg": **nog deels waar**. Rechterflank is een recht stuk van 9 px (x 45, rij 19–27); het model buigt daar uit tot x 46 (rij 23–26) en is het breedst op rij 25. De buikbodem is plat op rij 27/28; het model loopt in een boog 1 px lager (rij 28 crème, rij 29 lijn) tussen x 24–33.
- "verhouding en vorm": breedte en hoogte van het lijf kloppen binnen 1 px. Wat het lijf nog hoekig/plat maakt is vooral de schaduw (punt 2) en de rechte flank.

## Reparaties (op belang, gezicht eerst; alles uit het model, niets hertekenen)
1. **Glimlach (rij 20–22, x 21–33).** In het model is de hele rood/crème-grens de glimlach: start net onder het linkeroog (x 21, rij 20–21), laagste punt rij 22 op x 24–28, loopt weer op naar rij 21 bij x 29–33. Nu is het een kort kuiltje (x 24–26) en stopt de lijn bij x 28; rechts daarvan is de grens een rechte crème-rand zonder lijn (rij 22, x 27–35). Neem de donkere lijn over zoals het model: rij 22 x 24–28, rij 21 x 29–33 in rood diep (3/4), crème eronder.
2. **Schaduwgrens rode koepel (rij 17–21).** Het donkere rood (3) begint 1–3 px te ver links, waardoor de koepel een groot donker blok rechts krijgt en plat leest. Model (begin donker): rij 17 x 41, rij 18 x 41, rij 19 x 39, rij 20 x 36–37. Nu: rij 18 x 39, rij 19 x 36, rij 20 x 34. Schuif de grens naar de modelwaarden als gebogen sikkel.
3. **Rechterflank rond (x 45–46, rij 19–28).** Volg de modelcontour: rij 19–22 rand op x 45, rij 23–26 op x 46 (1 px naar buiten, lijf-3 erachter), rij 27–28 weer naar binnen richting de rechterpoot. Haalt het rechte stuk van 9 px weg.
4. **Buikbodem (x 24–33, rij 27–29).** Model: crème tot rij 28 bij x 29–35, lijn op rij 29 x 28–35; links (x 25–26, rij 28) zit nog lijf dat nu leeg is. Laat de bodem 1 px zakken als boog; tan-schaduw (6) eronder mee.
5. **Bovenrand zonder selout (rij 13, x 30–34; rij 15, x 34–37).** De buitenste pixels zijn basisrood (2); aan de lichtkant hoort een donkerder selout (3), geen basiskleur op de rand. Idem linkerrand lijf x 20 rij 20 (nu 2 → 3).
6. **Hooglicht koepel.** Het model heeft een brede lichte band op rij 15–16, x 29–37 (lichtste tinten van de koepel); de sprite heeft hooglicht (1) alleen op rij 14–15, x 30–34. Zet de band 1 rij lager en tot x 36–37, zodat de koepel bol leest (licht linksboven, sikkel rechtsonder).

Niet meegeteld (op 64 px niet zichtbaar te maken of gelijk aan model): ogen 1,5 px groter, pootranden, modder-vlekjes.

## Techniek
- 15 kleuren + transparant, buitenlijn 1 px, zwart aan de schaduwkant; geen losse ruispixels gevonden buiten de modder (die het model ook heeft).
- Stijlvergelijking met Ariados/Corphish (_gba) is niet in het vel opgenomen (render van die bestanden ging mis); oordeel op stijl daarom op het oog: poten met 1 px selout en zwarte schaduwkant zijn Gen 3-conform.
