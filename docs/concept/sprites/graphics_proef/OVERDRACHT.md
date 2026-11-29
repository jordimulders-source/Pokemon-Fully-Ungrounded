# Overdracht overige graphics (28 nov)

Lees eerst: `PLAN.md` (stand + werkwijze), `PROMPTS.md` (rugsjabloon v3 onderaan), `docs/lessen/GEMINI.md` (onderaan alle rug-lessen), `docs/lessen/SPRITE_KERN.md`.

## Ruggen: vaste werkwijze
1. Prompts staan klaar in `pakketten/batch_NN/PROMPTS.md` (sjabloon v3 "vul het beeld"); zet ze VOLLEDIG in de chat + stuur de `*_front_8x.png`-bijlagen. Check eerst zelf de Body plans tegen de fronts (bv. kuif, maansikkel, vlechten, schoentjes).
2. Jordi draait elke prompt 2× en stuurt alles in één keer.
3. Per beeld: `python3 docs/concept/sprites/graphics_proef/gereedschap/natief.py in.png nat.png` ZONDER bereik (pitch per beeld controleren; meestal 16, soms fijner zoals Llamauler 10,7 → dan afsnijden, nooit herbemonsteren).
4. Kies per soort de beste; check per onderdeel tegen de front (kopvorm, gezicht/mond/neus, staart, attributen); Gemini voegt vaak een lach, neus, kuifje of gesloten staartring toe.
5. Omzetten (agent): frontpalet, achtergrond via flood fill vanaf de rand, knippen op de buiklijn (poten weg, zoals Raticate), onderkant y 63, centreren, poetsen (omlijning dicht, losse ruis weg). Voorbeeld: `pakketten/batch_01/af/` + scripts.
6. Zelf op 8× bekijken vóór Jordi; één vel per batch.
7. Twee keer mis → lijst "lastig"; reparaties alleen met eigen onderdelen (nooit gaten vullen met pixels uit een andere poging). Pixelfeedback: eerst vaststellen welke versie in Jordi's screenshot staat; raster met coördinaten bij twijfel.

## Stand
- Batch 01 af (`pakketten/batch_01/af/`: palpaca_rug_v3, llamauler_rug_crop, cholucha_rug_v3, bandolingo_rug_vul_knip, coathief_rug_v3, vigiloot_rug_v3, nocticue_rug, moonkey_rug_knip).
- Batch 02: prompts eerder in de chat gegeven; daarna zijn alle body plans 02–16 verbeterd (`pakketten/BODYPLAN_CHECK.md`), dus geef batch 02 opnieuw uit PROMPTS.md.
- Proefserie-ruggen (Gumfish, Sunperor, Hexpress) zijn nog volgens het oude sjabloon; later naar v3 kijken.
- Frame 2: zie PLAN.md (script-batches a–d, zwakke naar Gemini in de pakketten). Iconen lopen in een andere sessie. Shiny's: later.
