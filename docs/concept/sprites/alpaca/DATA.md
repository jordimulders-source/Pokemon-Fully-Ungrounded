> **Naam: Palpaca** (enige naamlijst: `docs/concept/NAMEN.md`)

# Palpaca in de game: stand per onderdeel

Taakverdeling: `TODO.md` → "Soorten in de game zetten". Code: `src/data/pokemon/species_info/fu_families.h` (`SPECIES_PALPACA`, National Dex na Pecharunt), schakelaar `P_FAMILY_PALPACA`.

## In de ROM (Claude zelf)
- Front + frame 2 (`graphics/pokemon/palpaca/anim_front.png`, uit `graphics_proef/frame2/af/`), `ANIM_V_SLIDE`; rug (`rug_af/`), `BACK_ANIM_CONCAVE_ARC_SMALL`; icoon (`alpaca/icoon/af/`, icoonpalet 0); shiny (`shiny/af/`); voetafdruk (`voetafdruk/af/`); cry (`cries/starters/af/`); positie uit `graphics_proef/positie/positie.tsv`.
- Catch rate 45, EXP 62, EV 1 Attack (volgt de stats), groei Medium Slow, vriendschap standaard, egg group Field, broedtijd 20 cycli (zoals de starters in de serie).
- Pokédex: categorie Sparring, entry B (Jordi, 20 dec; "PALPACA"/"LLAMAULER" in gewone schrijfwijze zoals de rest van de dex), nr. 1026. Lengte 0,7 m en gewicht 18,5 kg: voorstel Claude, nog niet bevestigd.

## In overleg (staat nu als VOORLOPIG in de code)
- Base stats, abilities, moves (level-up, TM, egg moves), geslachtsverhouding (nu 87,5% mannelijk zoals starters), evolutiemethode en -level naar Llamauler (komt zodra Llamauler in de ROM zit).
