# Bibuilder

Soorten: Bibuilder

## Bibuilder (Bibarel-evolutie, bouwvakker-bever; Water/Fighting) — helemaal compleet
- **Al besloten (23–24 nov, `sprites/bibuilder/SPEC.md`):** "druk baasje, heel hard aan het werk, zoals echte bevers"; helm en tuinbroek zijn vacht, geknaagde stam als potlood, pylonstaart.
- **Lore (Jordi, 21 dec, letterlijk):** "Lore is dat Bibuilder de voorman is in hele groepen van Bibarels en dat hij ontzettend goed is in het regelen van de bouw en ervoor zorgt dat het altijd perfect lukt".
- **Gekozen (Jordi, 21 dec, letterlijk):** "Overal A met Demolition" (op het voorstel van Claude). In de ROM en de battle sim:
  - Categorie Foreman (Jordi, 22 dec; eerst Builder). Pokédex naar de lore: "The foreman of whole groups of Bibarel. It runs the building work so well that every dam turns out perfectly." (vervangt Pokédex A, die de lore tegensprak).
  - Stats 95/115/85/55/80/75 (505; HP/Atk/Def/SpA/SpD/Spe), EV Attack 3.
  - Abilities Foundation / Unaware. **Foundation** (nieuw, `ABILITY_FOUNDATION`): bij elke binnenkomst ligt de eerste laag van zijn Beaver Dam er al (+1 Defense en Sp. Def; de dam breekt ook gewoon als hij flauwvalt).
  - Evolutie: Bibarel gebruikt 10× Beaver Dam en gaat dan een level omhoog (geen minimumlevel; Bibarel leert de move op lv 15).
  - **Demolition** (nieuw, signature; Water, fysiek, 60, 100%, 10 PP, geen contact): +30 power per laag van zijn eigen dam (max. 150); daarna zijn de lagen en hun bonus weg en komt er geen vloed meer. Zonder dam gewoon 60. Lagen van Stockpile tellen niet. Raakt hij niet, dan is de dam ook weg (zoals Spit Up).
  - Water 1/Field, 50% vrouwelijk, 1,6 m / 95,0 kg; catch rate 45, EXP 253, Medium Fast, 15 cycli (technische velden: Claude).
- **Animatie Demolition r1** (`docs/concept/moves/demolition/r1/`): zijn dam (1–3 lagen) staat er, hij slaat hem in twee klappen kapot, de stammen vliegen tollend op het doelwit met water erachteraan; bij drie lagen een hele vloedgolf. Goedgekeurd (Jordi, 22 dec: "Alles goed, Foreman").
- **Learnset, TM's en egg moves (goedgekeurd, Jordi, 22 dec: "Alles goed, Foreman"; in de ROM en de battle sim).** Bibarel-moves op hetzelfde level, nieuw = *schuin*:
  - Evolutie *Demolition*; lv 1 *Demolition*, Beaver Dam, Water Gun, Aqua Jet, *Rock Smash*, Tackle, Growl; 5 Defense Curl; 9 Rollout; 13 Headbutt; 18 Taunt; 23 Yawn; *26 Brick Break*; 28 Crunch; *31 Liquidation*; 33 Take Down; 38 Super Fang; *40 Body Press*; 43 Swords Dance; *46 Hammer Arm*; 48 Amnesia; *50 Wood Hammer*; 53 Superpower; *56 Wave Crash*; 58 Curse.
  - TM's: alles van Bibarel, plus Brick Break, Bulk Up, Rock Tomb, Drain Punch, Close Combat, Earthquake, High Horsepower, Knock Off, Wood Hammer, Focus Blast.
  - Egg moves: geen eigen; uit het ei komt Bidoof.
