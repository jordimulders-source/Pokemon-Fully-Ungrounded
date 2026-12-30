# Supernova (fase 2): sprite r2

Resultaat: `sprite_r2.png` (64×64, geïndexeerd, index 0 transparant, 14 kleuren + transparant, palet 16 plaatsen, zelfde
palet als r1), `sprite_r2_8x.png`, `vel.png` (r1 | r2 | model op 8×, daaronder 1×/2× op licht en donker, r1 2×, fase 3 ek4,
Salamence/Flygon/Aerodactyl gba, Dundragoon). Silhouet 54 × 44 px (x 5–58, y 19–62), 1009 figuurpixels.
r1 staat ongewijzigd in `../sprite_r1/`. Methode en palet: zie `../sprite_r1/NOTITIES.md`; hieronder alleen wat r2 anders doet.
Opnieuw bouwen: `./alles.sh` (zelfde uitkomst).

## Per keurpunt
1. **Bol: barsten** (`bol_meet.py`, `bol.py`). Hulpje `barst_overlay.py` legt de modelmiddellijnen over de sprite.
   - Alleen straalsgewijze barsten: per skeletpixel de afstand langs de barst tot de gloedkern (BFS over het skelet)
     tegen de rechte afstand; houden als langs ≤ 1,35 × recht + 25 modelpx (gekartelde straalbarst), ringbarsten en losse
     stukjes vallen weg. (Bleek: het model heeft bijna alleen straalbarsten; het "net" in r1 kwam uit de rastering.)
   - Rastering die de dikte uit het model haalt: barstpixel = skeletcel van een barst met modelbreedte ≥ 10 modelpx
     (fijne netwerkbarstjes en dunne uiteinden weg → grote platen) óf een cel die voor ≥ 45 % gevuld is met gloeiende barst
     (brede barsten worden 2 px, smalle 1 px; zo volgt het verloop de gekartelde modelbarst i.p.v. rechte 1-px-stukken).
   - Hals/keelstreep: in de hals (x 21–28, y ≤ 39) blijven cellen met ≥ 50 % rood/oranje rood/oranje op modeltoon
     (model: rode plaat ±160,35,45 met oranje kern) — in r1 waren dat paarse platen.
   - Kern/gloed ongewijzigd.
2. **Kop** (`vorm.py`). Maat gemeten: kop/bol-breedte model 188/365 = 0,52, sprite 12/23 = 0,52; hoogte 0,49 tegen 0,50:
   de maat klopte, de koepel was te vlak bovenaan.
   - Koepel naar de modelomtrek (breedte op rij 24,5: 2,8 px; 25,5: 7,2 px): rij 24 = x20–22, rij 25 = x18–24 → links 2-2,
     rechts 2-1. Hooglicht pas vanaf modelhelderheid 112 (r1: 95), zodat het een schuine sikkel op de koepel is i.p.v. een
     3×3-blok (geldt voor het hele paars).
   - Oog (vlakgemiddelde van het model per cel + modeluitsnede): amandel schuin, rij 29 x21–22 perzik, rij 30 x20–21 crème +
     x22 perzik, rij 31 x19 oranje punt, x20 lichtoranje, x21 perzik; geen pupil. (20,29) lichtpaars ooglid uit het model.
   - Mond: modellijn van de snuit (16,2; 34,7) naar (22,9; 33,1) → rij 34 x16–19 en rij 33 x20–22 oranje (17–18 licht),
     (23,33) rood; eronder kaak donkerpaars (r1: rode lip, waardoor de lijn opging in de rode vleugelrand). Afwerk laat
     oog en mondlijn met rust.
3. **Rechtervleugel** (`vleugel.py`, nieuw).
   - Silhouet onveranderd. Banden als lagen evenwijdig aan de rand (stapafstand tot boven- en onderrand): bovenrand selout,
     laag 2 één doorlopende hooglichtstreep (6) van punt tot schouder, middenpaars, onderrand zwart + lichtrood + rood (alleen
     de onderrand, niet de rechterkant van de punt: die is paars in het model). Elke tintgrens is een verschoven kopie van de
     rand en heeft dus hetzelfde regelmatige trappatroon.
   - Vleugelpunt: de twee pijlpunten gemeten op het model met het spriteraster erover. A: smalle spits schuin omhoog,
     punt (51,24), voet (49,26–27). B: wig met bovenrand rij 25 x53–55 en punt onder (53,28). Ertussen de paarse wig met
     donkere lijn (52,26–27). Oranje kern, rode rand, zwart aan de schaduwkant; afwerk laat ze met rust. Losse resten van de
     oude tros weg.
4. **Dij** (`dij.py`, nieuw). Ellips gemeten op het model (de dij is een los vlak binnen zwarte lijnen): midden (36,62; 53,42),
   halve assen 3,5 × 5,0, 14° gekanteld. Digitale ellips (rijbreedtes 4-6-6-7-7-7-7-6-4). Toon = modelhelderheid van de dij,
   licht vervaagd (σ 6 modelpx, alleen tegen Gemini-ruis) en in het pixelmidden gemeten → gebogen tintgrenzen: hooglicht op
   de bolling links van het midden, donkere sikkel rechts/onder. Rand tegen bol/staart/scheen = binnenlijn.
   6 oude dijpixels buiten de ellips krijgen terug wat erachter ligt.
5. **Voeten**: modeldekking per cel. Nabije voet: teen rechtsonder (42,60) 40 %, (42,61) 50 % → teenpunt (42,61) zwart en
   lichte klauw (41,61) zoals de lila klauwpunt in het model. Verre voet: teentjes maar 10–20 % dekking → gelaten.

## Afwijkingen van de kale reductie per zone (`telling.txt`; 446 van 1009 px)
| zone | bol | binnenlijnen | vormen/oog/mond/scherven | vleugel | dij + teen | scherven los | buitenlijn + ruis | totaal |
|---|---|---|---|---|---|---|---|---|
| staart | 0 | 0 | 4 | 0 | 0 | 0 | 34 | 34 |
| verre poot | 1 | 0 | 0 | 0 | 0 | 0 | 16 | 16 |
| bol + hals | 123 | 15 | 0 | 0 | 6 | 0 | 26 | 142 |
| linkervleugel | 0 | 6 | 0 | 0 | 0 | 0 | 20 | 25 |
| rechtervleugel | 0 | 7 | 0 | 77 | 0 | 0 | 39 | 112 |
| scheen/voet | 0 | 1 | 0 | 0 | 2 | 0 | 9 | 11 |
| dij | 1 | 13 | 0 | 0 | 12 | 0 | 5 | 26 |
| kop | 0 | 14 | 21 | 0 | 0 | 0 | 16 | 49 |
| losse scherven | 0 | 0 | 26 | 0 | 0 | 2 | 20 | 31 |

r2 tegen r1: 166 px anders (rechtervleugel 68, bol + hals 52, kop 23, dij 16, scherven 3, staart 2, scheen 2; linkervleugel
en verre poot 0).

## Zelf nog zwak / twijfels
- Oog is 8 px (5 crème/perzik + 3 oranje); in het model oogt het groter. Groter maken zou buiten de modelcellen gaan.
- Dij: links 4 en rechts 6 rijen recht; zo valt een ellips van 3,5 × 5 op dit raster. Hooglicht blijft een smalle capsule,
  zoals in het model.
- Onderste barsten (naar de onderrand) zijn dunner dan in het model: daar is de modelbarst smal (10–16 modelpx).
- Kop tegen de donkere linkervleugel: de binnenlijn (2) valt weg tegen het donkere paars (zelfde als r1; niet benoemd).
