# Langpootmug: frontsprite r6 (maker, 29 nov): r3 als basis, plus verre vleugel/voelspriet en een schaduwronde

Opdracht (koerswijziging), Jordi letterlijk over r3: "als je bij deze de linkervleugel en de linkervoelspriet kan fixen en dan de schaduw goed maakt, is dit wat mij betreft het beste model".
Basis: `../r3/langpootmug.png` met het r3-palet (`normal.pal` = r3, idx 2 = 116,104,104). Alles in `r6.py`; `vel.py` maakt het vel (r6 | r3 | eindversie op 8×, 1× en 2× op licht en donker).

## Bewijs (`r6.py`)
- **Silhouet-diff t.o.v. r3: 0.** De vorm is niet veranderd.
- **Buiten de zones gewijzigd: 0.** Poten (r3-groepen P/Q): 0 px. Ogen (beide, incl. het linkeroog): 0 px. Handjes, borst en achterlijf: 0 px.
- 16 kleuren incl. transparant. Er zijn geen nieuwe tintvlakjes kleiner dan 3 px. Het enige vlakje (13,46) is een oud aderpixel en is niet aangeraakt.

| zone | px | wat |
|---|---|---|
| verre vleugel + linker voelspriet (r3-groep W) | 36 | 1-op-1 uit `../eindkeuring/` (Jordi's correctie). De verre vleugel is in vleugeltinten W2/W1, met selout W3 aan de lichtkant en zwart aan de schaduwkant. De voelspriet die eroverheen ligt is in eigen kop- en spriettinten (lijn H3, kern H1, zwarte rand), net als de rechter spriet. Silhouet gelijk aan r3, dus de naad sluit aan. |
| nabije vleugel rij ≤ 27 | 80 | Overgenomen uit de eindversie, waar het silhouet gelijk is aan r3. Dat is de schaduwronde van de eindkeuring: de horizontale streepjes zijn weg en de aders zijn 1-px W2-lijnen op de gemeten modeladers (stijgend in trapjes). De voorrand is 1 px selout, met een W1-vlak eronder. |
| onderrand nabije vleugel rij 28–29 | 9 | Uit de eindversie: de lijn volgt het model in plaats van een rechte run van 10 px idx 2. Alleen pixels die in r3 én in de eindversie vleugel zijn. |
| kop-hooglicht | 5 | De 1-px H0-streep tussen de ogen (x18, rij 23–25) is H1 geworden. H0 is nu een gebogen bolling linksboven op de kop: rij 20 x19–20, rij 21 x18–20, rij 22 x17–18 (7 px). Dat is de lichtste modelplek (voorhoofd en de bovenkant tussen de ogen). |

Totaal 130 px gewijzigd t.o.v. r3.

## Niet aangeraakt (bewust)
Poten en linkeroog (Jordi vond r3 beter), handjes, achterlijf en borst.

## Zelf gezien
- Rij 28–29 x28–31 is nog een donker blok van twee rijen W3, waar de vleugel over lijf en borst ligt. Dat zat al in r3 en de eindversie loste het daar op met een ander achterlijf-silhouet; dat silhouet valt buiten deze opdracht.
- Rij 27 x29–37 is een onderader in W2 van 9 px langs de onderrand. Die is overgenomen uit de eindversie, waar de keuring hem goedkeurde.
