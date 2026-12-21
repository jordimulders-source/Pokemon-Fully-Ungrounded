# Overdracht overige graphics (28 nov)

Lees eerst: `PLAN.md` (stand + werkwijze), `PROMPTS.md` (rugsjabloon v3 onderaan), `docs/lessen/GEMINI.md` (onderaan alle rug-lessen), `docs/lessen/SPRITE_KERN.md`.

## Ruggen: vaste werkwijze
- **Elke ronde ALLE soorten nalopen, niet alleen de nieuwste notities (21 dec):** Regiaqua stond al 'af' met een nieuw beeld dat nooit omgezet was, omdat alleen op `updatedAt` van de laatste ronde gefilterd werd. Vóór je zegt dat de ruggen klaar zijn: `db_list` (collectie `rug`, as_file) en `list_assets` (limit 5000) en dan `python3 docs/concept/sprites/graphics_proef/gereedschap/rug_werkbank/controle.py <db-bestand> <assets-bestand>` → moet `fouten: 0` geven. Het controleert werkbank (laatste resultaat) → `gemini/` → bouw → `rug_af/` → `graphics/pokemon/<stam>/back.png`; bewuste uitzonderingen (Wagogogon, Volugo, Huacasa) staan in het script met reden.
- **Nieuw beeld omzetten:** `gereedschap/natief.py` (versie met randfix van 21 dec) → `rug_af/bouw.py` (`bouw(stam)`; KNIP/HAND/SPIEGEL) → `(cd .. && python3 positie/meet.py)` → `python3 tools/grounded/fu_soorten.py` (repo-root) → gevecht (`rug_af/gevecht/run.py`) → beide ROM's bouwen. Oude beelden bewaren in `gemini/oud/` en `nat/oud/`.
- **Werkbank (18 dec):** https://claude.ai/artifact/BN2R9rgnEVmdzYsTcvvkQb (slug `53eae0f0-bc97-4054-a3fa-3420791a965c`). Per soort front + prompt om te kopiëren; Jordi plakt de Gemini-resultaten per soort terug. Uitlezen: `db_list` collectie `rug` (doc-id = bestandsstam, velden `results[{id}]`, `status`, `note`), beelden met `read_asset`. Verwerkte ruggen terugzetten: `upload_asset` + veld `claude[{id,label}]` in hetzelfde doc. Bron van de pagina: `gereedschap/rug_werkbank/` (`maak_data.py` leest NAMEN.md + `pakketten/batch_*/PROMPTS.md`). Goedgekeurde ruggen gaan eruit (Jordi, 18 dec: "ruggen die al goedgekeurd zijn hoeven niet nog eens opnieuw, die mogen weg uit de werkbank"; lijst GOEDGEKEURD in maak_data.py: batch 01 + Zapacha, Sunperor, Gumfish, Hexpress). Rugprompts voor de 12 soorten zonder rug (Tillegs, Harvestilt, Sunperor, Zapacha, Gumfish, Hexpress, Stellet, Supernyx, Singulord, Pumakay, Yakuray, Mamallpa) in pakketten batch_17 en batch_18 (18 dec). Werkbank bijwerken: maak_data.py → map, daarna publish_files (index.html, data.json, gewijzigde f/).
1. Prompts staan klaar in `pakketten/batch_NN/PROMPTS.md` (sjabloon v3 "vul het beeld"); zet ze in de werkbank, NIET in de chat (Jordi, 18 dec: "zet de prompts in de werkbank, niet hier"); fronts staan er ook. Check eerst zelf de Body plans tegen de fronts (bv. kuif, maansikkel, vlechten, schoentjes).
2. Jordi draait elke prompt 2× en stuurt alles in één keer.
3. Per beeld: `python3 docs/concept/sprites/graphics_proef/gereedschap/natief.py in.png nat.png` ZONDER bereik (pitch per beeld controleren; meestal 16, soms fijner zoals Llamauler 10,7 → dan afsnijden, nooit herbemonsteren).
4. Kies per soort de beste; check per onderdeel tegen de front (kopvorm, gezicht/mond/neus, staart, attributen); Gemini voegt vaak een lach, neus, kuifje of gesloten staartring toe.
5. **Knippen mag altijd (Jordi, 19 dec: "Anders mag je die gewoon bij knippen he, dat geldt voor alle rugsprites")**: is een rug te groot voor 64×64, dan afsnijden (rand, bovenkant), nooit verkleinen of herbemonsteren. Status "af" in de werkbank haalt de soort uit de lijst (tab Af).
5. Omzetten (agent): frontpalet, achtergrond via flood fill vanaf de rand, knippen op de buiklijn (poten weg, zoals Raticate), onderkant y 63, centreren, poetsen (omlijning dicht, losse ruis weg). Voorbeeld: `pakketten/batch_01/af/` + scripts.
6. Zelf op 8× bekijken vóór Jordi; één vel per batch.
7. Twee keer mis → lijst "lastig"; reparaties alleen met eigen onderdelen (nooit gaten vullen met pixels uit een andere poging). Pixelfeedback: eerst vaststellen welke versie in Jordi's screenshot staat; raster met coördinaten bij twijfel.

## Stand
- **Alle goedgekeurde ruggen staan in `rug_af/` (20 dec: 135 soorten = alle 137 min Grimer/Muk (regional); handreparaties in `HAND`; knippen via `KNIP` in `bouw.py`; check altijd op groene achtergrond of er lijfdelen transparant zijn geworden, zie `rug_af/README.md`).** Werkbank-af → `rug_af/bouw.py`.
- Batch 01 af (`pakketten/batch_01/af/`: palpaca_rug_v3, llamauler_rug_crop, cholucha_rug_v3, bandolingo_rug_vul_knip, coathief_rug_v3, vigiloot_rug_v3, nocticue_rug, moonkey_rug_knip).
- Batch 02: prompts eerder in de chat gegeven; daarna zijn alle body plans 02–16 verbeterd (`pakketten/BODYPLAN_CHECK.md`), dus geef batch 02 opnieuw uit PROMPTS.md.
- Proefserie-ruggen (Gumfish, Sunperor, Hexpress) zijn nog volgens het oude sjabloon; later naar v3 kijken.
- Frame 2: zie PLAN.md (script-batches a–d, zwakke naar Gemini in de pakketten). Iconen lopen in een andere sessie. Shiny's: later.

## Controle open rugprompts (19 dec)
Alle 107 open prompts naast de front gecontroleerd (4 agents + eigen controle); 61 aangepast (ontbrekende onderdelen, verkeerde kleuren/aantallen, AVOID-punten die op de front staan, kanten). **Kantregel: spiegelen** (front links → rug rechts; bevestigd door de goedgekeurde ruggen van Sunperor, Picapau, Soulibri). Werkbank bijgewerkt (versie 1797680611-c6e8).
Hitmongroove en Hitmonlee (regional): rustige pose (Jordi, 19 dec), prompts aangepast.
Open vragen voor Jordi (niet gewijzigd):
- Princadee: vervallen, Jordi koos een pose met de vleugels niet gespreid (19 dec).
- Kleine twijfels (niet gewijzigd): Krassault (grote kanon = snuit? AVOID "mouth"), Shuppetto (stompje onder de kop vs AVOID "body"), Fruitvampier (gele hoektand vs AVOID "fangs"), Capybarrel (nopje = staartje?), Capykart (aantal wielen), Pecklith (donsplukjes vs AVOID "crest"), Vileplume (streepjes vs AVOID "spots"), Stellet (één of twee vliezen), Regicosmo (plaats hemellichamen), Buzzquito (aantal vleugels), Pyrowyrm/Pitarex (kant raketstaart/staartknots).
