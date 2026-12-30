# Langpootmug: frontsprite r7b (maker, 29 nov): verre vleugel tweedelig, als vlakken

Opdracht: r7 was te subtiel (17 px). Hier ligt de modelverdeling op grotere schaal: buitenkant licht, ader door het midden, rechts en aan de voet donker.
Start: `../r7/langpootmug.png`; de rijen staan in `r7b.py` als vlakken per rij. Palet gelijk aan r6/r3.

## Bewijs (`r7b.py`)
- **Alle 44 vlakpixels van de verre vleugel zijn opnieuw ingedeeld.** Dat zijn 27 px anders dan r6 en 14 px anders dan r7. Buiten die vlakpixels: 0. Rand (selout W3 en zwart) en voelspriet zijn niet aangeraakt.
- Silhouet-diff 0. 16 kleuren.
- Vlakken (8-buren): W1 één vlak van 12 px, W2 één vlak van 17 px, W3 één vlak van 15 px (ader + voet). Geen vlakjes kleiner dan 3 px en geen dambord.

## Verdeling (uit de modelhelderheid; uniform verkleind model)
| zone | pixels | model |
|---|---|---|
| W1, buitenste ±1/3 | top (9,11–12), rij 10–11 x11–12, dan x11 (rij 12–13), x12 (rij 14–16), (17,13) | lichte cellen 132–173 langs linkerrand en top |
| W2, midden + rechts van de ader | o.a. (10,13), (11,13), x12 rij 12–13, x13 rij 14–16, x13–14 rij 17–18, x14 rij 19–20; rechts: (13,14), x15 rij 15–16, x16 rij 17–18 | 106–130 |
| W3, ader | (11,14) → (12,13), (13,13) → x14 rij 14–16 → x15 rij 17–20, doorlopend tot de voet | donkere modelcellen 99–107 |
| W3, schaduwsikkel aan de voet | rij 19–22 x15–16 | 87–113 |

De grenzen lopen schuin met de vleugel mee: W1 trapt van x11 naar x12 naar x13, de ader van x13 naar x15. Er zijn geen rechte banden.

## Zelf getoetst op 2× (vel, rechtsonder)
De vleugel leest nu als een lichte buitenkant met een donkere ader en een donkere voet, dus bol en doorschijnend; r6 is een egaal grijs vlak. Op 1× is het verschil kleiner, maar de lichte buitenrand is zichtbaar.
