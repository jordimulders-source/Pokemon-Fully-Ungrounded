# Lotad (gaucho) → Lombre (gaucho) → Ludicolo (gaucho)

Soorten: Lotad (gaucho); Lombre (gaucho); Ludicolo (gaucho)

## Lotad-lijn (gaucho; Lotad → Lombre → Ludicolo, regional; Ground → Ground/Fighting → Ground/Fighting)
- **Al besloten (9–26 nov, `sprites/lotad_regional/SPEC.md`; Jordi, letterlijk):** "een plant die gaucho is, geen kleding, geen accessoires" · "nee geen vierde fase" · "Gras en water gaat eruit" · "lombre en ludicolo zijn ground/fight" · Lombre "rechtop is prima want hij wordt fighting", ogen "zoals lombre maar dan wat bozer" · Ludicolo: "Waar lombre wat meer boos is, is deze heel comfortabel".
- **Uitgangspunt in de repo (HP/Atk/Def/SpA/SpD/Spe):** 45/30/40/45/55/25 (240), 70/70/60/60/70/50 (380), 90/90/70/80/100/70 (500); Lotad en Lombre Rain Dish / Swift Swim / Own Tempo, Ludicolo Rain Dish / Dancer / Water Compaction; lv 14 en Water Stone; 0,5 m / 2,6 kg, 1,2 m / 32,5 kg, 1,5 m / 55,0 kg; Water Weed / Jolly / Carefree. Signature-achtige dansmove van Ludicolo: Aqua Step bij de evolutie.
- **Technische velden (gelijk aan het origineel, uitgangspunt regional forms; nog niet in de ROM):** catch rate 255 / 120 / 45, EXP 44 / 119 / 240, Medium Slow, Water 1/Grass, 15 cycli, 50% vrouwelijk.
- **Verdedigend (uit `types_info.h`):** Lotad (Ground) zwak voor Water, Grass en Ice. Lombre en Ludicolo: zwak voor Water, Grass, Ice, Flying, Psychic en Fairy; Rock ×¼, Poison, Bug en Dark ×½, immuun voor Electric.
- **Voorstellen ronde 1 (Claude, 22 dec; keuze open, advies overal A):**
  - Stats: A Lotad 50/45/45/25/50/25 (240), Lombre 75/95/70/35/60/45 (380), Ludicolo 100/120/95/40/80/65 (500, stevige fysieke beuker); B Lotad 40/50/35/25/45/45 (240), Lombre 65/95/55/35/55/75 (380), Ludicolo 80/125/75/40/75/105 (500, snelle fysieke danser).
  - Abilities: A Lotad en Lombre Own Tempo / Intimidate → Ludicolo Dancer / Intimidate; B Own Tempo / Guts → Dancer / Guts.
  - Evolutie: lv 14 zoals het origineel, daarna A Sun Stone, B lv 34.
  - Signature Ludicolo: A **Malambo** (Ground, fysiek, 80, 100%, 10 PP, dansmove, bij de evolutie; verhoogt zijn Speed 1 stap), naar de stampdans van de gaucho's; tegenhanger van Aqua Step; B geen.
  - Categorie: A Pampas Weed / Hothead / Laid-Back, B Ranch Hand / Brawler / Gaucho.
  - Maten: zelfde lengte als het origineel, zwaarder: 4,0 / 40,0 / 75,0 kg.
  - Lore (voorstel, geen woorden van Jordi): Lotad groeit op de droge pampa in plaats van in vijvers en schuilt onder zijn eigen blad voor de zon. Lombre zoekt met iedereen ruzie. Ludicolo heeft niets meer te bewijzen en beslecht ruzies met een stampdans.
- **Gekozen (Jordi, 22 dec, letterlijk):** "Alles overnemen, lore is ook akkoord.  Stevige beuker" = overal A. In de ROM en de battle sim: stats A, Own Tempo / Intimidate → Dancer / Intimidate, lv 14 en Sun Stone, categorie, maten en **Malambo** (test `test/battle/grounded/fu_malambo.c`; animatie r1 in `moves/malambo/r1/`, wacht op Jordi). EV's Attack 1 / 2 / 3 (Claude, naar de stats).
- **Voorstellen ronde 2 (Claude, 22 dec; keuze open; nog niet in de ROM):**
  - Pokédex Lotad: "Instead of living in ponds, it grows on / the dry pampas. The broad leaf on its / head shades it from the sun."
  - Pokédex Lombre: "It is always looking for trouble and / picks a fight with anyone it meets. / Even a passing glance can set it off."
  - Pokédex Ludicolo: "It has nothing left to prove. When a / quarrel breaks out, it settles things / with a stomping dance."
  - Learnset Lotad: 1 Astonish, Growl · 3 Mud-Slap · 6 Bullet Seed · 9 Sand Attack · 12 Headbutt · 15 Bulldoze · 18 Leech Seed · 21 Sunny Day · 24 Stomp · 27 Seed Bomb · 30 Synthesis · 33 Dig · 36 Take Down · 42 Earthquake.
  - Learnset Lombre: 0 Fake Out · 1 Fake Out, Low Kick, Taunt, Astonish, Growl · 3 Mud-Slap · 6 Bullet Seed · 9 Sand Attack · 12 Headbutt · 15 Bulldoze · 16 Low Sweep · 18 Leech Seed · 20 Swagger · 21 Sunny Day · 22 Storm Throw · 24 Stomp · 26 Knock Off · 27 Seed Bomb · 30 Synthesis · 32 Stomping Tantrum · 33 Dig · 35 Drain Punch · 36 Take Down · 39 Scary Face · 42 Earthquake · 45 Close Combat.
  - Learnset Ludicolo: 0 Malambo · 1 Malambo, Teeter Dance, Slack Off, Body Slam, Fake Out, Low Kick, Taunt, Astonish, Growl · 3 t/m 45 gelijk aan Lombre · 50 Superpower · 54 Victory Dance · 60 Headlong Rush.
  - TM's hele lijn: Toxic, Hidden Power, Sunny Day, Protect, Return, Double Team, Facade, Secret Power, Rest, Substitute, Swords Dance, Bullet Seed, Solar Beam, Sandstorm, Earthquake, Dig, Rock Tomb, Strength, Rock Smash. Vanaf Lombre ook Taunt, Brick Break, Drain Punch, Bulk Up, Knock Off, Fake Out, Close Combat, High Horsepower, Stone Edge. Alleen Ludicolo ook Hyper Beam en Disco Inferno (dansmove).
  - Egg moves: Counter, Flail, Tickle, Teeter Dance (allemaal van het origineel).
- **Besloten (Jordi, 22 dec, letterlijk):** "Akkoord" (op ronde 2 en de animatie van Malambo). Alles van ronde 2 in de ROM en de battle sim; Malambo-animatie r1 goedgekeurd. **Lijn helemaal compleet** (geen `// VOORLOPIG`).

## Eerdere besluiten en losse aantekeningen

- **Gaucho-Lotad-lijn (Jordi, 25 nov; vervangt het idee hieronder voor zover het botst):** "een plant die gaucho is, geen kleding, geen accessoires"; Grass en Water eruit, Lotad Ground, vanaf Lombre Fighting (Lombre en Ludicolo Ground/Fighting, Jordi 26 nov: "lombre en ludicolo zijn ground/fight"); drie fases. Zie `sprites/lotad_regional/SPEC.md`.
- **Lotad-lijn als regional form (Jordi neigt ernaar, 22 okt):** inspiratie *Victoria amazonica*, de reuzenwaterlelie uit de Amazone en het Pantanal (bladeren tot ±3 m, met opstaande rand, dragen een kind). Lotad, Lombre en Ludicolo krijgen grotere lotushoofden. In de overworld liggen ze als **stapstenen** op het water: je loopt over hun bladeren (een metroidvania-route zonder Surf, of een verbinding die pas open is als ze er liggen). Ludicolo blijft de feestganger (carnaval, Dancer). Types, stats en ontwerp nog open.
