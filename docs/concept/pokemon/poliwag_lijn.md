# Poliwag (regional) → Poliwhirl (regional) → Poliwrath (regional)

Soorten: Poliwag (regional); Poliwhirl (regional); Poliwrath (regional)

## Poliwag-lijn (Poliwag → Poliwhirl → Poliwrath, regional; hele lijn Ice/Poison)
- **Al besloten (9–25 nov; volledig in `IDEEEN.md` → Ice/Poison-lijn en de SPEC's):** harlekijnpad (*Atelopus*), ijs met cinnaber (rood kwikerts), eindvorm Poliwrath, Politoed blijft gewoon, duidelijk anders dan Glimmora. Poliwhirl "wat slanker, scherper"; Poliwrath "iets meer een pad, dezelfde boze ogen als poliwrath", "iets meer gevechtspose".
- **Uitgangspunt in de repo (HP/Atk/Def/SpA/SpD/Spe):** 40/50/40/40/40/90 (300), 65/65/65/50/50/90 (385), 90/95/95/70/90/70 (510); hele lijn Water Absorb / Swift Swim; lv 25 en Water Stone; Tadpole; 0,6 m / 12,4 kg, 1,0 m / 20,0 kg, 1,3 m / 54,0 kg.
- **Technische velden (gelijk aan het origineel, uitgangspunt regional forms; nog niet in de ROM):** catch rate 255 / 120 / 45, EXP en EV's (Speed 1 / Speed 2 / Defense 3) zoals het origineel, Medium Slow, Water 1, 20 cycli, 50% vrouwelijk. Kiest Jordi stats A, dan bij Poliwrath EV Attack 3.
- **Verdedigend (uit `types_info.h`):** ×2 van Fire, Ground, Rock, Steel en Psychic; ×½ van Grass, Ice, Poison, Bug, Fairy en Cosmic; Fighting neutraal.
- **Voorstellen ronde 1 (Claude, 22 dec; keuze open):**
  - Abilities (hele lijn): A Poison Touch / Water Absorb (het gif zit op de huid; padden nemen water op door hun huid, en het origineel heeft hem ook); B nieuwe ability **Cinnabar** / Water Absorb (raakt een Fire-aanval hem, dan komt er kwikdamp vrij en is de aanvaller zwaar vergiftigd; de schade blijft gewoon). Toxic Debris bewust niet: dat is Glimmora's ability. Advies: A.
  - Stats: Poliwag en Poliwhirl gelijk aan het origineel. Poliwrath: A 85/125/80/50/75/95 (510, snellere fysieke aanvaller, slanker dan het origineel), B precies het origineel. Advies: A.
  - Evolutie: lv 25, daarna A Ice Stone (zoals het origineel met Water Stone), B lv 38. Advies: A.
  - Categorie: A Tadpole / Harlequin / Harlequin, B hele lijn Tadpole. Advies: A.
  - Maten: zelfde lengte als het origineel; 0,6 m / 13,0 kg, 1,0 m / 19,0 kg, 1,3 m / 50,0 kg.
  - Signature Poliwrath: A **Quicksilver** (Poison, fysiek, 40, 100%, 20 PP, +1 priority, vuistmove, bij de evolutie; quicksilver = kwik; er is nog geen aanvallende Poison-move met prioriteit), B geen. Advies: A.
- **Lore, voorstel (Claude, 22 dec; open):**
  - Poliwag: leeft in ijskoude bergbeken en zuigt zich met zijn buik vast aan de stenen. Zo krijgt hij cinnaber binnen; door het ijs op zijn buik zie je de rode spiraal.
  - Poliwhirl: het gif zweet door zijn huid naar buiten en bevriest meteen tot kristallen. Zijn felle kleuren waarschuwen; hij vlucht dus nooit.
  - Poliwrath: heeft vuisten van bevroren gif. Hij hoeft maar zelden te vechten: wie hem kent, loopt om.
- **Gekozen (Jordi, 22 dec, letterlijk):** "Poison Touch en Cinnabar. Akkoord met A verder". In de ROM en de battle sim: hele lijn Poison Touch / **Cinnabar** (nieuwe ability: wie hem met een Fire-aanval raakt is zwaar vergiftigd, ook zonder contact; niet via een Substitute, niet bij Poison- en Steel-types; test `test/battle/grounded/fu_cinnabar.c`), stats (Poliwrath 85/125/80/50/75/95), lv 25 en Ice Stone, Tadpole / Harlequin / Harlequin, maten, technische velden (EV Poliwrath: Attack 3) en **Quicksilver** met eigen animatie r1 (`docs/concept/moves/quicksilver/r1/`, wacht op Jordi): kwikdruppels schieten naar het doelwit, vormen daar een vuist en spatten na de klap uiteen.
- **Voorstellen ronde 2 (Claude, 22 dec; keuze open; de lore van ronde 1 heeft Jordi niet apart genoemd):**
  - Pokédex Poliwag: "It clings to rocks in icy streams with / its belly. The cinnabar it absorbs / shows through the ice as a red spiral."
  - Pokédex Poliwhirl: "Poison seeps through its skin and / freezes into crystals. Its bright colors / are a warning, so it never flees."
  - Pokédex Poliwrath: "Its fists are made of frozen poison. It / rarely needs them, as anyone who knows / its colors will take a detour."
  - Learnset Poliwag: 1 Powder Snow, Hypnosis · 6 Pound · 12 Mud Shot · 15 Poison Gas · 18 Icy Wind · 21 Sludge · 24 Haze · 28 Icicle Spear · 32 Body Slam · 36 Toxic · 40 Earth Power · 44 Icicle Crash · 48 Belly Drum · 54 Double-Edge.
  - Learnset Poliwhirl: 0 Ice Punch · 1 Ice Punch en verder gelijk aan Poliwag · 34 Poison Jab.
  - Learnset Poliwrath: 0 Quicksilver · 1 Quicksilver, Mach Punch, Circle Throw, Ice Punch en verder gelijk aan Poliwhirl · 58 Gunk Shot · 64 Ice Hammer. Builds: Belly Drum of Bulk Up + Quicksilver (prioriteit); of recht aanvallen met Ice Punch, Poison Jab en Earthquake (Poison Touch telt mee bij contact).
  - TM's hele lijn: Toxic, Hail, Hidden Power, Ice Beam, Blizzard, Protect, Rain Dance, Return, Dig, Double Team, Sludge Bomb, Facade, Secret Power, Rest, Acid Rain, Weather Ball, Icy Wind, Substitute, Earth Power, Surf, Waterfall, Dive; vanaf Poliwhirl ook Drain Punch, Earthquake, Brick Break, Poison Jab, Strength, Rock Smash; alleen Poliwrath Taunt, Hyper Beam, Rock Tomb, Bulk Up, Knock Off, Focus Blast, Close Combat.
  - Egg moves: Mist, Encore, Endeavor, Refresh (van het origineel), Acid Spray.
- **Besloten (Jordi, 22 dec, letterlijk):** "Animatie, lore, learnsets, TM's en egg moves akkoord". Pokédex, learnsets, TM's en egg moves van ronde 2 in de ROM en de battle sim; animatie r1 goedgekeurd. **Lijn helemaal compleet** (geen `// VOORLOPIG`).
