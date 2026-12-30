# Rufflet (regional) → Harpiary

Soorten: Rufflet (regional); Harpiary

## Rufflet-lijn (Rufflet (regional) → Harpiary; Flying → Steel/Flying)
- **Al besloten (9–20 nov, `sprites/rufflet_regional/SPEC.md`, `sprites/harpiary/SPEC.md`; Jordi, letterlijk):** "steel/flying tof"; "Rufflet wordt puur flying"; "Perrserker idee" (regionale Rufflet → Harpiary, gewone Rufflet → Braviary); Steel zit in "klauwen en snavel allebei"; "de klauwen mogen volledig van steel"; bij Rufflet: "ja het is een regional form dus dat staat buiten kijf". Harpiary heeft een eigen cry, Rufflet die van het origineel.
- **Uitgangspunt in de repo (HP/Atk/Def/SpA/SpD/Spe):** Rufflet 70/83/50/37/50/60 (350), Braviary 100/123/75/57/75/80 (510); Keen Eye / Sheer Force (derde slot Hustle, Defiant); lv 34; 0,5 m / 10,5 kg en 1,5 m / 41,0 kg; Eaglet / Valiant. De andere Steel/Flying in de dex is Skarmory (65/80/140/40/90/70), een muur.
- **Technische velden (gelijk aan het origineel, uitgangspunt regional forms; nog niet in de ROM):** catch rate 190 / 60, EXP 70 / 179, EV Attack 1 / 2, Slow, Flying, 20 cycli, alleen mannelijk.
- **Verdedigend (uit `types_info.h`):** Rufflet (Flying) zwak voor Rock, Electric en Ice, immuun voor Ground. Harpiary (Steel/Flying) zwak voor Fire, Electric en Cosmic; immuun voor Poison en Ground; Bug en Grass ×¼; Normal, Flying, Steel, Psychic, Dragon en Fairy ×½.
- **Voorstellen ronde 1 (Claude, 22 dec; keuze open):**
  - Stats Rufflet: precies het origineel, 70/83/50/37/50/60 (350).
  - Stats Harpiary: A 90/130/85/45/75/85 (510, sterke en stevige fysieke aanvaller), B 80/120/70/45/70/125 (510, snelle aanvaller; die rol hebben Volugo en Terroraxe al). Advies: A.
  - Abilities: A Rufflet Keen Eye / Sheer Force → Harpiary Tough Claws / Stakeout (contactmoves ×1,3 / dubbele schade op wie net wordt ingewisseld), B hele lijn Keen Eye / Sheer Force, zoals het origineel. Advies: A.
  - Evolutie: lv 34, zoals het origineel.
  - Categorie: A Eaglet / Iron Talon, B Eaglet / Harpy. Advies: A.
  - Maten: Rufflet gelijk aan het origineel, Harpiary 1,6 m / 65,0 kg (zwaarder dan Braviary door het staal).
  - Signature move Harpiary: A **Iron Talons** (Steel, fysiek, 65, 100%, 10 PP, contact, bij de evolutie; dubbele kracht als het doel op de helft van zijn HP of lager zit, zoals Brine), B geen. Advies: A.
- **Gekozen (Jordi, 22 dec, letterlijk):** "Harpiary moet een unieke build tov Braviary zijn, maar idd zelfde stat totaal. Verder prima, bedenk jij maar lore". Dus stats A vervalt (te dicht bij Braviary); abilities A, lv 34, categorie A, maten en Iron Talons akkoord. In de ROM en de battle sim, met de technische velden.
- **Stats Harpiary (Claude, 22 dec; akkoord):** 80/135/115/40/85/55 (510): trage, gepantserde beuker (Def +40, Spe -25 ten opzichte van Braviary). Alternatief: 70/130/70/40/65/135 (510, snel en breekbaar, dichter bij Terroraxe en Volugo).
- **Lore (Claude, op Jordi's verzoek, 22 dec):** de jungle van Sielo is te dicht om te zweven, dus deze Rufflet leerde wachten in plaats van jagen in de lucht. Hij slijpt zijn klauwen de hele dag aan ijzerhout, maar is nog te ongeduldig om lang stil te zitten. Na jaren slijpen zijn snavel en klauwen van staal: Harpiary. Die zit dagen roerloos op zijn tak en grijpt maar één keer; wat hij vast heeft, laat hij niet meer los. Braviary vecht openlijk voor zijn vrienden, Harpiary jaagt alleen en in stilte.
- **Pokédex (in de ROM):** Rufflet "It grew up where the jungle is too dense to soar, so it learned to wait. It hones its claws on ironwood, but rarely sits still for long." Harpiary "Years of honing on ironwood turned its beak and claws to steel. It perches motionless for days, and its grip closes only once."
- **Iron Talons** (`MOVE_IRON_TALONS`, test `fu_iron_talons.c`): eigen animatie r1, vier stalen klauwen grijpen het doelwit; op de helft van zijn HP of lager knijpen ze nog een keer door (rood). GIF's in `docs/concept/moves/iron_talons/r1/`; goedgekeurd.
- **Learnset Rufflet:** 1 Leer, Peck · 6 Hone Claws · 12 Wing Attack · 18 Focus Energy · 24 Scary Face · 28 Pluck · 30 Aerial Ace · 36 Slash · 40 Roost · 44 Crush Claw · 48 Sucker Punch · 52 Drill Peck · 60 Brave Bird.
- **Learnset Harpiary:** 0 Iron Talons · 1 Iron Talons, Metal Claw, Iron Defense · verder gelijk aan Rufflet, plus 38 Iron Head · 46 Throat Chop · 56 Sky Drop. Bewust geen Superpower (Braviary's evolutiemove).
- **TM's:** Toxic, Hidden Power, Sunny Day, Rain Dance, Taunt, Protect, Return, Double Team, Facade, Secret Power, Rest, Substitute, Roost, Defog, Tailwind, Updraft, U-turn, Brave Bird, Knock Off, X-Scissor, Swords Dance, Rock Tomb, Cut, Fly, Strength, Rock Smash; Harpiary ook Iron Head, Hyper Beam en Close Combat. Bewust geen Bulk Up (die heeft Braviary).
- **Egg moves:** geen, zoals het origineel.
- **Akkoord (Jordi, 22 dec, letterlijk):** "Close Combat wel, verder prima". Close Combat via TM bij Harpiary. **Lijn helemaal compleet** (geen `// VOORLOPIG`).

## Eerdere besluiten en losse aantekeningen

- **Harpij-arend: komt er sowieso** (Jordi, 29 okt); **wordt een eigen Braviary-vorm** (Jordi, 9 nov). **20 nov gewijzigd:** nieuwe soort volgens het Perrserker-idee, regionale Rufflet (puur Flying) → harpij-arend (Steel/Flying); gewone Rufflet → Braviary. Frontsprite af (`sprites/harpiary/`).
