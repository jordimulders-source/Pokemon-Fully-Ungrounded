# Oddish (regional) → Gloom (regional) → Vileplume (regional)

Soorten: Oddish (regional); Gloom (regional); Vileplume (regional)

## Oddish-lijn (onderwater; Oddish → Gloom → Vileplume, regional; Water/Grass → Water/Fire → Water/Fire)
- **Al besloten (9–21 nov, `sprites/oddish_regional/SPEC.md`):** Oddish Water/Grass, Gloom en Vileplume Water/Fire; Oddish = kelp ("oddish kelp klinkt goed"), voetjes zijn het hechtorgaan van de kelp; Gloom = minerale bol, de bron in wording; Vileplume = heetwaterbron omringd door anemonen; per diepte aangepast. Water/Fire: "Dat kunnen we wel wijsmaken toch, dat die onderwater leeft". Geen Bellossom-tak (Jordi, 9 nov).
- **Uitgangspunt in de repo (HP/Atk/Def/SpA/SpD/Spe):** 55/40/55/75/65/30 (320), 75/50/75/85/75/35 (395), 100/50/105/115/105/30 (505); Chlorophyll / Run Away → Chlorophyll / Stench → Effect Spore / Corrosion; lv 21 en Leaf Stone; 0,5 m / 5,4 kg, 0,8 m / 8,6 kg, 1,2 m / 18,6 kg; Weed / Weed / Flower.
- **Technische velden (gelijk aan het origineel, uitgangspunt regional forms; nog niet in de ROM):** catch rate 255 / 120 / 45, EXP 64 / 138 / 245, EV Sp. Atk 1 / 2 / 3, Medium Slow, Grass, 20 cycli, 50% vrouwelijk.
- **Verdedigend (uit `types_info.h`):** Oddish (Water/Grass) zwak voor Flying, Poison en Bug; Water ×¼, Ground en Steel ×½. Gloom en Vileplume (Water/Fire) zwak voor Electric, Ground en Rock; Fire, Ice en Steel ×¼, Bug en Fairy ×½.
- **Voorstellen ronde 1 (Claude, 22 dec; keuze open, advies overal A):**
  - Stats: A precies het origineel (trage, taaie special attacker); B sneller en brozer: Oddish 45/35/45/80/50/65 (320), Gloom 60/45/60/100/65/65 (395), Vileplume 80/45/75/130/85/90 (505).
  - Abilities: A Oddish Swift Swim / Run Away → Gloom Stench / Flame Body → Vileplume Steam Engine / Flame Body; B zelfde, maar Vileplume krijgt in plaats van Steam Engine een nieuwe ability **Hydrothermal** (regen versterkt ook zijn Fire-moves in plaats van ze te verzwakken). Steam Engine: Speed +6 als hij door een Fire- of Water-move geraakt wordt.
  - Evolutie: lv 21 zoals het origineel, daarna A Fire Stone, B Water Stone.
  - Signature Vileplume: A **Deep Vent** (Fire, special, 80, 100%, 10 PP, bij de evolutie; regen versterkt hem ×1,5 in plaats van hem te verzwakken), tegenhanger van Hydro Steam; B geen. Niet samen met Hydrothermal (dubbelop).
  - Categorie: A Seaweed / Lava Lump / Sea Vent, B Kelp / Pillow Lava / Hot Spring.
  - Maten: zelfde lengte als het origineel; Gloom en Vileplume zwaarder: 5,4 / 28,0 / 32,0 kg.
  - Lore (voorstel, geen woorden van Jordi): Oddish leeft in koude, ondiepe kelpwouden en houdt zich met zijn voetjes aan de rotsen vast. Als hij groeit, zakt hij naar de diepzee en gaat bij een warme bron zitten; op Gloom's hoofd stollen de mineralen tot een brok, en hij kwijlt lava. Bij Vileplume is die brok opengebarsten tot een echte bron: de anemonen groeien op de warmte, en in de koude diepzee komt van alles op hem af.
- **Gekozen (Jordi, 22 dec, letterlijk):** "Hydrothermal. Fire stone. Verder A, signature move too much idd". In de ROM en de battle sim: stats A (precies het origineel), Swift Swim / Run Away → Stench / Flame Body → Hydrothermal / Flame Body, lv 21 en Fire Stone, geen signature move, categorie Seaweed / Lava Lump / Sea Vent, 5,4 / 28,0 / 32,0 kg, alle technische velden.
- **Hydrothermal** (`ABILITY_HYDROTHERMAL` = 354, "Rain powers up Fire moves."): in de regen Fire-moves ×1,5 in plaats van ×0,5; Water-moves gewoon ×1,5. De AI ziet regen als voordeel voor hem.
- **Voorstellen ronde 2 (Claude, 22 dec; in de ROM als `// VOORLOPIG`, wacht op Jordi):**
  - Pokédex Oddish: "It lives in cold, shallow kelp forests. It grips the rocks with its feet so the current cannot carry it away." Gloom: "It sank to the deep sea to settle by a hot vent. Minerals harden into a lump on its head, and it drools lava." Vileplume: "The lump on its head burst open into a hot vent. Anemones grow in its warmth, and deep-sea creatures gather around."
  - Learnset Oddish: 1 Absorb, Growth · 4 Water Gun · 8 Wrap · 12 Mega Drain · 14 Whirlpool · 16 Bubble Beam · 18 Ingrain · 20 Giga Drain · 24 Life Dew · 28 Rain Dance · 32 Brine · 36 Strength Sap · 40 Muddy Water.
  - Learnset Gloom: alles van Oddish, plus 0/1 Flame Burst · 26 Sludge · 30 Ancient Power · 34 Lava Plume · 38 Stealth Rock · 44 Scald · 48 Earth Power.
  - Learnset Vileplume: alles van Gloom (Flame Burst op 1), plus 0/1 Heat Wave · 1 Aqua Ring, Stockpile · 52 Sludge Wave · 56 Hydro Pump · 64 Eruption.
  - TM's hele lijn: Toxic, Hidden Power, Protect, Rain Dance, Giga Drain, Return, Double Team, Facade, Secret Power, Rest, Substitute, Energy Ball, Scald, Flash, Surf, Dive. Alleen Oddish: Sunny Day, Solar Beam, Icy Wind. Vanaf Gloom: Sludge Bomb, Flamethrower, Fire Blast, Heat Wave, Will-O-Wisp, Stealth Rock, Rock Tomb, Earth Power, Power Gem. Vileplume: Hyper Beam, Weather Ball.
  - Egg moves: Synthesis, Flail, Tickle, Acid Spray, Mist, Chilling Water, After You, Nature Power.
- **Gekozen (Jordi, 22 dec, letterlijk):** "Eruption past goed". Over de Pokédex, de rest van de learnsets, de TM's en egg moves zei hij niets; die staan er zoals voorgesteld definitief in en Jordi mag ze nog wijzigen. **Helemaal compleet** (geen `// VOORLOPIG`).
