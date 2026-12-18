> **Naam: Rufflet (regional)** (vastgelegd; enige naamlijst: `docs/concept/NAMEN.md`; gebruik altijd deze naam)

# Regionale Rufflet (fase 1 van de harpij-lijn) – SPEC

Puur Flying; evolueert in de harpij-arend (Steel/Flying, `harpij_braviary/`), volgens het Perrserker-idee (gewone Rufflet → Braviary). Achtergrond en de beschrijving van Jordi's inspiratiefoto (harpij-kuiken): `harpij_braviary/SPEC.md` → Regionale Rufflet.

## Jordi letterlijk
- 20 nov: "Rufflet wordt juist regionaal" · "Rufflet wordt puur flying" · "beetje deze inspiratie voor rufflet" (foto harpij-kuiken).
- 20 nov, bij Gemini r1 (`gemini/r1.png`): "Ik vind deze heel tof, pose goed, lijkt op rufflet, zie je iets erin dat niet naar een sprite vertaalt? Anders mag je gelijk bouwen, 1 poging was het slechts".

## Uit de eerdere SPEC (hersteld; werd per ongeluk overschreven)
- 9 nov: Rufflet gaat mee ("klinkt goed"); advies Claude: harpijkuikens zijn witte donsballen.
- 20 nov, op de vraag of hij aan Rufflet moet herinneren: "ja het is een regional form dus dat staat buiten kijf lijkt me".
- Gemini-prompt: `gemini/PROMPT.md`.

## Model
`gemini/r1.png` (1024², natief raster ±10,24 px per cel, ±100×100). Bevroren ontwerp.

## Toegestane afwijkingen (alleen deze)
1. Kleur, schaduw, volume en belijning naar Gen 3 (SPRITE_KERN: kleur mag altijd afwijken).
2. Technisch opschonen van wat de verkleining kapotmaakt (rafelige kuifrand, losse pixels, oog).

## Grootte
Voorstel Claude: exacte 2×-reductie van het natieve raster (±33×45 px), past bij een fase 1 (Rufflet-formaat; de harpij is 61 px hoog).

## Sprite
- Over r2, Jordi: "oog vertaalt ook nog niet helemaal, kijk naar rufflets oorspronkelijke oog ook".
- Over r3 A/B/C: "vergroot het masker en probeer het rufflet oog zoveel mogelijk na te maken, rekening ermee houdend dat de hoek anders is".
- Over r4: "A is goed" (`sprite_r4/rufflet_r4A`) · "ik twijfel nog of we de veer moeten toevoegen nog voor wat extra rufflet herkenbaarheid" → varianten met Rufflets kuifveer in r5.
- Over r5: "v3 is het beste alleen de veer moet nog iets netter afgemaakt worden links" (`sprite_r5/rufflet_r5V3`).
- Over r6: "misschien deze 2 pixels nog wit maken" (bovenste rode pixels van de veer, (26,22) en (28,23)) → r7.
- r8: keurreparaties (keurder BIJNA → PASS); r9 = r8 + 2 px dubbele lijn bij de linkervleugel weg (keurpoetspunt). Kandidaat voor Jordi.
- r10 = r9 + 11 px uit de eindkeuring (Dragonfly Cave, BIJNA; alleen 1-pixelreparaties: open randen, losse pixels, selout kruin, binnenlijn lijf/vleugel taps).
- Over r10: "luister naar de gidsen voor de linkervleugel, voor de rest goed" → r11: verre (linker)vleugel één tint donkerder (70 px, `sprite_r11/verre_vleugel.py`). Af.

## Open
- Naam.
