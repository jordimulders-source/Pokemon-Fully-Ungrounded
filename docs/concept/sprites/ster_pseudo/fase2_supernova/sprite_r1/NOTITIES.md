# Supernova (fase 2, Dragon/Cosmic pseudo): sprite r1

Resultaat: `sprite_r1.png` (64×64, geïndexeerd, index 0 transparant, 14 kleuren + transparant, palet precies 16 plaatsen),
`sprite_r1_8x.png`, `vel.png` (8× naast het model op dezelfde maat, 1×/2× op licht en donker, fase 3 ek4, Gen 3
Salamence/Flygon/Aerodactyl (gba) en Dundragoon).
Silhouet **54 × 44 px** (x 5–58, y 19–62): aspect van het model, onderaan 1 px marge, horizontaal gecentreerd, zweeft.
1006 figuurpixels. Fase 3 (ek4) is 62 × 59.

## Methode (model overnemen; vormen naar de modelcontour, les fase 3 meteen toegepast)
Hele keten: `./alles.sh` (geeft exact dezelfde sprite; `labels.py` maakt eerst de 1024×1024-indeling van het model,
die staat niet in git: 12 MB).
1. `pitch.py` (kopie fase 3): Gemini-raster **5,12 px**, fase x 4,0 / y 4,0 (15,36 en 20,48 zijn veelvouden; even en oneven
   rasterlijnen even sterk). `natief.py`: natief raster 201×201 (figuur 167×137), `natief_4x.png`.
2. `labels.py`: elke modelpixel in een kleurgroep (zelfde 26 clusters als natief.py): Z zwart, P paars, R rood, O oranje,
   Y witgeel. Witte gaten binnen de figuur (gloedkern, oog) = Y; het gat onder de kin blijft open (echte achtergrond).
3. `verklein.py 0 0 6 punt`: model → 54 px breed (15,85 modelpx per spritepixel). Silhouet = modelmasker licht vervaagd
   (σ 6 modelpx, haalt de Gemini-trapjes weg) en **in het pixelmidden** gemeten → vloeiende digitale contour die de
   modelvorm volgt. Groep per cel = gewogen meerderheid (dunne barsten/lijnen zwaarder). Elk los stuk ≥ 2 px.
   `frac.py`: fractie en modelhelderheid per groep per cel (meting).
4. `kleur.py`: toon per pixel = gemeten modelhelderheid van de groep in de cel (geen handschaduw). Zwarte modellijn op de
   rand → beste andere groep (buitenlijn komt in stap 9 opnieuw, overal 1 px); cel die bijna alleen lijn + achtergrond is
   → groep van de buren (anders werd een wit anti-aliasvlekje een oranje pixel). = **kale reductie** (`kleur.npy`).
5. `delen.py` (+ `zones.py`): delenkaart van het model (kop, linker-/rechtervleugel, bol, dij, scheen, verre poot, staart,
   scherven): poten en staart uit de segmentatie langs de zwarte modellijnen, kop en rechtervleugel als veelhoek gemeten op
   het model (raster 20 modelpx), bol = cirkelfit. Per spritepixel het deel met de hoogste vervaagde dekking → vloeiende
   grenzen tussen delen.
6. `bol_meet.py` + `bol.py`: de bol.
   - Cirkelfit op de zwarte linker-/onderrand van het model: middelpunt (503,6; 553,4), straal 182,5 modelpx (11,5 px).
     Waar de bol in het model vrij ligt is het silhouet de digitale cirkel (14 px erbij).
   - **Barsten**: middellijn (skelet) van de gloeiende barsten (oranje + helder rood; donkerrood/bordeaux = rand en fijn
     netwerk, niet meegenomen), korte zijtakjes < 25 modelpx weg; elke spritecel waar de middellijn door loopt = barst,
     daarna verdund tot 1 px, 8-samenhangend (geen gaten in een barst). Kleur op de helderheid van de barstkern: lichtoranje
     dichtbij de kern, oranje, lichtrood naar buiten. Minder barsten dan het model (het fijne netwerk leest op 54 px niet),
     de hoofdbarsten lopen als doorgaande gloeiende lijnen van de kern naar de rand.
   - **Gloedkern**: dikke oranje/witgele modelvlakken + al het witgeel, vervaagd en in het pixelmidden gemeten; tint op de
     gemiddelde modelhelderheid (crème → geel → lichtoranje → oranje naar de rand van de X).
   - **Korstplaten**: paars op de modelhelderheid van de korst in de cel.
7. `binnenlijn.py`: binnenlijn waar vorm over vorm valt (de zwarte modellijnen tussen de delen): de randpixel van het
   voorste deel, in de donkerste eigen tint (paars 2, rood 7). Volgorde achter → voor: staart, verre poot, bol,
   linkervleugel, rechtervleugel, scheen, dij, kop.
8. `scherven.py` + `vorm.py`:
   - **Scherven** als schone vliegers (methode fase 3 ek3): per modelscherf lengteas, punten en breedste punt → 4 hoeken op
     spritemaat; geprobeerd met kleine verschuivingen (±0,3 px), schaal 0,8–1,2 en marges, en gekozen werd de rastering die
     een schone diagonaal is (elke rij één stuk, rijen schuiven steeds dezelfde kant op, geen zigzag), het modeloppervlak
     het best benadert en het zwaartepunt het dichtst bij het model heeft. Toon uit de modelhelderheid van de scherf.
     Scherf 8 (kleinste, links) raakte scherf 6 en de rode rand en hield 1 px over: met de hand 2 px op de modeldiagonaal
     (x7,y30)+(x8,y31), zwaartepunt 0,6 px van het model.
   - **Kop**: koepel rij 24 = x19–22 (modelomtrek op rij 24,5–24,75: x 19,4–23,0) → linkerboog 2-1-1, rechts 1-1-2;
     bovenrand 15–27: 26,26,25,25,24,24,24,24,25,25,26,28,32.
   - **Oog** (geen pupil: ontwerpregel lijn): modelcellen met ≥ 50 % witgeel; crème (model 246–252) op (20–22,30),(20–21,31),
     perzik op (21–22,29); oranje alleen waar het model rand heeft: punt linksonder (19,31) 18 %, rand linksboven (20,29) 16 %.
     Ver oog: (15,29–30) perzik, zoals het model aan de snuitrand.
   - **Mond**: modelcellen RO/PO → één vloeiende lijn: (17–18,34) → (19–21,33) oranje (20 licht), (22,33) rood, (23,33)
     donkerrood; eronder rode lip, dan de lijn van de kaak.
   - **Staart**: de bovenrand lag 7 px vlak op rij 49 (het model ligt daar precies op de pixelgrens y 48,7–49,0) en sprong
     dan 2-1. Jordi bij fase 3: "de staart heeft ook nog 1 lange horizontale lijn die smoother mag" → 4 px erbij
     ((43–45,48), (47,47)): bovenrand 4-4-2-1-0-1-0, een vloeiende boog.
9. `scheid.py` (fase 3): scherven los van elkaar en van het lijf (≥ 1 px tussenruimte; het lijf ligt ervoor).
   `afwerk.py`: buitenlijn 1 px: schaduwkant (rechts/onder) zwart; lichtkant gekleurde selout, paars overal dezelfde tint
   (3, anders wisselt de rand om en om), rood/oranje 8; dunne delen (vleugelpunt, staartpunt) geen lichte kleur op de rand
   maar schaduwtint (14/8); ogen uitgezonderd. Losse 1-px-tintvlekjes in de paarse vlakken → buurtint (12 px, alleen ruis;
   barsten, gloed, oog, mond, lijnen en scherven blijven).
Hulpjes: `zie.py` (8× naast model), `close.py` (uitsnede naast dezelfde modeluitsnede), `omtrek.py` (modelomtrek als rode
lijn over de sprite), `grpbeeld.py`, `klein.py`, `telling.py`, `png.py`, `geo.py` (model ↔ sprite), `palet.py`.

## Palet (index: RGB)
| idx | kleur | gebruik |
|---|---|---|
| 1 | 16,8,24 | zwart: buitenlijn schaduwkant |
| 2 | 36,18,56 | paars binnenlijn |
| 3 | 50,26,74 | paars donker (ook selout lichtkant) |
| 14 | 64,33,94 | paars schaduw |
| 4 | 80,42,116 | paars midden |
| 5 | 112,62,156 | paars licht |
| 6 | 166,118,206 | paars hooglicht |
| 7 | 112,22,38 | rood donker |
| 8 | 186,40,46 | rood (ook selout rode/oranje rand) |
| 9 | 234,84,62 | rood licht |
| 10 | 242,130,58 | oranje (barsten, mond, ooghoek) |
| 11 | 250,184,100 | oranje licht |
| 12 | 253,224,156 | witgeel / perzik |
| 13 | 255,249,226 | crème (gloedkern, oog) |
Toongrenzen (modelhelderheid): paars <45 / <53 / <62 / <95 / rest (5 niveaus, het model heeft er 5: lijn/donker ±40,
schaduw ±48, midden ±56, licht 71–100, hooglicht 120+); rood <68 / <85 / rest; oranje <150 / rest; witgeel <220 / rest.
Barst: kern ≥160 lichtoranje, ≥110 oranje, anders lichtrood. Gloed: ≥215 crème, ≥170 witgeel, ≥135 lichtoranje, anders oranje.
Kleur volgt het model; paarstinten iets helderder gespreid dan Gemini voor Gen 3-contrast, licht linksboven.

## Afwijkingen van de kale reductie, per zone (`telling.txt`; 399 van 1006 pixels)
| zone | bol (cirkel + barsten/gloed/korst) | binnenlijnen | vormen/oog/mond/scherven | scherven los | buitenlijn + ruis | totaal |
|---|---|---|---|---|---|---|
| staart | 1 | 0 | 4 | 0 | 34 | 35 |
| verre poot | 1 | 0 | 0 | 0 | 16 | 16 |
| bol + hals | 151 | 10 | 0 | 0 | 26 | 167 |
| linkervleugel | 0 | 6 | 0 | 0 | 20 | 25 |
| rechtervleugel | 0 | 7 | 0 | 0 | 51 | 57 |
| scheen/voet | 0 | 1 | 0 | 0 | 10 | 10 |
| dij | 1 | 18 | 0 | 0 | 4 | 21 |
| kop | 0 | 14 | 8 | 0 | 13 | 35 |
| losse scherven | 0 | 0 | 30 | 2 | 20 | 33 |
De bol is de grootste afwijking: de kale reductie gaf rode/oranje vlekken; de bol is opnieuw uit het model gemeten (cirkel,
skelet van de barsten, gloedkern, korsttoon), niet getekend.

## Gecontroleerd
- 8 stukken: lijf + 7 losse scherven (3 links, 4 rechts), elk ≥ 2 px (2–10 px), overal ≥ 1 px tussenruimte, schone diagonalen.
- Ogen zonder pupil (nabij 7 px + 2 px oranje rand uit het model, ver oog 2 px). Mondlijn 1 px, stappen 2-3 + rode staart.
- Buitenlijn: geen lichte kleur op de buitenrand behalve in de 2–10 px-scherven; geen zwart/selout om en om op één rand
  (alleen in de scherfpunten).
- Contouren: kop 2-2-4-2-1, bol links digitale cirkel (8 rijen recht = cirkel r 11,8, het model is daar ook vlak), staart
  4-4-2-1, rechtervleugel volgt de modelschouder (steil stuk x 39–40 zit in het model).
- 14 kleuren + transparant; 64×64; index 0 transparant.

## Zelf nog zwak / twijfels
- **Voeten**: de kleine klauwtjes van het model zijn op 54 px weg (stompjes met zwarte onderkant); niet getekend.
- **Gebroken stukken aan de rechtervleugelpunt** (rood/oranje): lezen als een gekartelde rode tros, niet als twee aparte
  pijlpunten zoals in het model; kleuren zijn per cel uit het model (één paarse pixel ertussen = wat het model daar toont).
- **Rechtervleugel**: groot effen middenpaars; het model is daar ook één vlakke kleur (lum 56), met hooglichtstreep boven.
  Meer volume zou van het model afwijken; keuze voor de keuring.
- **Bol**: alleen de hoofdbarsten; de donkere naden tussen sommige platen uit het model zijn weg (lazen als ruis). De rand
  links is 8 rijen recht (correcte digitale cirkel, maar valt op 8× op).
- Scherf 8 met de hand (2 px, 0,6 px naast het model); staartbovenrand 0,3–0,5 px hoger dan het model om de 7 px vlakke
  lijn te breken.
- Linkervleugel (verre vleugel) is erg donker, zoals het model; op een donkere achtergrond verdwijnt hij grotendeels.
