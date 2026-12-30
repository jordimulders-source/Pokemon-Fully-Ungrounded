# Langpootmug: frontsprite r7 (maker, 29 nov): verre (linker) vleugel niet meer effen

Jordi: "linkervleugel is een effen vlak, dat moet nog beter". Start: `../r6/langpootmug.png`, palet gelijk (`normal.pal` = r6/r3).
Alles staat in `r7.py`, met de gemeten modelwaarden in het commentaar; `vel.py` maakt het vel (r7 | r6 | model op 8×, een close-up van de verre vleugel op 12×, en 1× en 2× op licht en donker).

## Bewijs (`r7.py`)
- **17 px gewijzigd, allemaal vlakpixels (W2) van de verre vleugel.** Buiten die pixels: 0. De voelspriet, de rand (selout W3 en zwart) en de rest van de sprite zijn niet aangeraakt.
- Silhouet-diff t.o.v. r6: 0. 16 kleuren.
- Vlakjes in de vleugel: W1 één band van 10 px, W3-ader één lijn van 7 px, W2 twee vlakken (6 en 21 px). Geen vlakjes kleiner dan 3 px.

## Wat (uit de modelhelderheid per pixel, uniform verkleind model)
- **Lichtere binnenrand / bolling, W1 (10 px):** een gebogen band langs de linkerrand, van de top (9,11)–(9,12) via x11 (rij 10–13) naar x12 (rij 14–16). In het model is het daar 132–173, tegen 106–130 voor de rest.
- **Ader, W3 (7 px):** een 1-px lijn op de donkerste modelcellen, (12,13) = 100 en (13,13) = 99, schuin omlaag naar de voet: (14,13), (15,14), (16,14), (17,14) = 107, (18,15).
- **De rest blijft W2.** Naar voet en rand toe wordt het donkerder door de bestaande W3-selout. Als geheel blijft de verre vleugel donkerder dan de nabije (W2-basis tegen W1).

## Zelf gezien
- Rij 14: rand W3, dan W1, dan ader W3 naast elkaar (x11–13). Op 12× leest dat als rand, licht en ader, niet als strepen; op 1× valt het weg in de vleugel.
- De modelcrop in de close-up toont de witte modelachtergrond als vlak; alleen ter vergelijking.
