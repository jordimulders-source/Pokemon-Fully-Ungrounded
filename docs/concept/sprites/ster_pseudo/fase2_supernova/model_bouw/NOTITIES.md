# Modelbouw fase 2
Jordi over r6: "links is wederom niet consistent met rechts". Claude: linkervleugel = gespiegelde rechtervleugel van r6, verkleind, achter kop en lijf (`vleugel.py schaal dx dy uit`). A = 0,75, B = 0,65. Keuze Jordi open.

## Meting verre vleugel (Jordi: "meet even mathematisch of A of B beter is en of die op een positie zit wat qua perspectief klopt")
- `gen3_vleugels.py` op Gen 3-sprites: verre/nabije vleugel lineair Charizard 1,62, Aerodactyl 1,52, Skarmory 0,60 → Game Freak verkleint de verre vleugel niet vast; de wortels staan wel steeds op dezelfde hoogte (dy −4..+4 op 64 px).
- Nabije wortel r6 = (608, 416). A/B hadden de verre wortel op (310–315, 470): ±55 px (±3–4 spritepixels) te laag. Correct volgens 3D (bol als romp, spiegeling in het middenvlak): wortel op y ≈ 416, achter de bol; C = Gen 3-stijl (0,65, wortel 302,416), D = perspectief ±35° (wortel 403,416, horizontaal 0,45 verkort).
- Vervallen: Jordi liet zelf nieuwe Gemini-versies maken en koos "3" (paars met rode vleugelranden): "dus bouw die maar".
