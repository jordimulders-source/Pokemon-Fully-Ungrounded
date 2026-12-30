# Krickestro

Soorten: Krickestro

## Krickestro (Kricketune-evolutie, dirigent; Bug → Bug → Bug/Fairy)
- **Al besloten (22 nov, `sprites/krickestro/SPEC.md`):** "Kricketune-evolutie die echt een dirigent wordt", Bug/Fairy, "hij moet ook een duidelijke 3e fase zijn", "groter en grootser dan kricketune", "grootser als in een echte maestro, professioneel, die een zaal en orkest uitstekend beheerst". Het stokje is één vinger: "ja het stokje kan 1 vinger zijn die als stok fungeert en tevens als wapen, zoals een krab ook 1 grotere klauw kan hebben".
- **Technische velden (Claude, 21 dec):** groeisnelheid Medium Slow, egg group Bug, 50% vrouwelijk, 15 cycli (gelijk aan Kricketot/Kricketune, want zelfde lijn), catch rate 45, EXP 225 (naar Leavanny), lichaamskleur rood. In de ROM.
- **Uitgangspunt in de repo:** Kricketune evolueert op lv 18, stats 87/105/71/55/71/95 (484, HP/Atk/Def/SpA/SpD/Spe), alleen Technician, fysieke learnset; zijn wilde item is de Metronome.
- **Bug/Fairy verdedigend (uit `types_info.h`):** zwak voor Fire, Flying, Rock, Poison, Steel; immuun voor Dragon; resisteert Fighting (¼), Bug, Ground, Grass, Dark; Cosmic neutraal.
- **Voorstellen (Claude, 21 dec; keuze open):**
  - Categorie A "Maestro", B "Conductor".
  - Abilities A Technician / nieuwe ability "Maestro" (werknaam: geluidsmoves rekenen met Attack in plaats van Sp. Atk), B Technician / Punk Rock (bestaat al: geluidsmoves sterker, minder schade van geluid), C Technician / Soundproof.
  - Stats (HP/Atk/Def/SpA/SpD/Spe): A 90/120/80/60/75/105 (530, snel en fysiek, in het verlengde van Kricketune), B 90/110/75/100/75/80 (530, gemengd: vinger én muziek).
  - Evolutie A level-up terwijl hij een Metronome vasthoudt, B lv 38, C level-up met Perish Song (Kricketune leert die op lv 50).
  - Maten 1,7 m / 45,0 kg (Kricketune 1,0 m / 25,5 kg).
  - Signature move: A **Crescendo** (Fairy, fysiek, geluid, 40, elke beurt op rij sterker; profiteert in het begin van Technician), B **Downbeat** (Fairy, fysiek, 60, 100%, slag met de vinger, profiteert van Technician), C geen. De repo heeft nog geen fysieke Fairy-move van 60 of lager.
- **Lore Krickestro (Jordi, 21 dec, letterlijk):** "Krickestro is a true maestro of music, wherever it goes, it starts orchestrating and it is able to make every pokemon sing or play music"
- **Gekozen (Jordi, 21 dec, letterlijk):** "maestro vind ik leuk, level 38, als signature move wil ik een echte orkest concert maestro achtige move". In de ROM: categorie Maestro; Technician / **Maestro** (nieuwe ability: geluidsmoves rekenen met Attack en de Attack-stages; de move blijft special en raakt dus Sp. Def; test `test/battle/grounded/fu_maestro.c`); Kricketune → Krickestro lv 38. Crescendo en Downbeat (ronde 1) vervallen.
- **Pokédex (Claude, 21 dec; akkoord 22 dec):** "A true maestro of music. Wherever it / goes, it starts orchestrating. It can / make any Pokémon sing or play music."
- **Voorstellen signature move ronde 2 (Claude, 21 dec; keuze open), allemaal Fairy en geluid, dus met Attack via Maestro:**
  - A **Grand Symphony** (special, 50, 100%, 10 PP, raakt alle tegenstanders): het eigen team is het orkest; +10 power voor elke teamgenoot die nog kan vechten (max. 100 met een vol team).
  - B **Concerto** (special, 100%, 10 PP): drie delen, drie beurten achter elkaar: 50, 80 en een finale van 130; hij zit er zolang aan vast.
  - C **Concert Hall** (status, 10 PP): vijf beurten lang wordt het veld een concertzaal: geluidsmoves van iedereen 1,5× zo sterk.
- **Gekozen (Jordi, 22 dec, letterlijk):** "Concerto lijkt me tof, maak daar een goede animatie bij en zorg dat die iets meer scaled, want nu is die vrij zwak toch? nog geen 90 per beurt". In de ROM: **Concerto** (Fairy, special, geluid, 100%, 10 PP): drie beurten vast met 60, 110 en 170 (samen 340, gemiddeld 113). Missen, Protect of niet kunnen bewegen breekt het concert af; daarna begint het weer bij deel 1. Deel 1 krijgt met Technician 1,5× (90); met Maestro rekent hij met Attack. Test `test/battle/grounded/fu_concerto.c`.
- **Animatie Concerto r1 goedgekeurd (Jordi, 22 dec: "Animatie goedgekeurd"):** per beurt een eigen deel van hetzelfde concert, met eigen orkestmuziek: `docs/concept/moves/concerto/r1/`.
- **Learnset (Claude, 22 dec; akkoord):** bij de evolutie Concerto · 1 Concerto, Growl, Bide, Struggle Bug, Bug Bite, Disarming Voice · 10 Fury Cutter · 14 Leech Life · 18 Sing · 22 Focus Energy · 26 Slash · 30 X-Scissor · 34 Screech · 42 Play Rough · 46 Bug Buzz · 50 Perish Song · 54 Swords Dance · 58 Hyper Voice · 64 Boomburst. Tot lv 34 gelijk aan Kricketune; met Maestro rekenen Concerto, Disarming Voice, Bug Buzz, Hyper Voice en Boomburst met Attack.
- **TM's (Claude, 22 dec; akkoord):** alles van Kricketune plus Play Rough, Dazzling Gleam, U-turn en Snarl. Egg moves: geen, de lijn heeft ze nu ook niet.
- **Compleet (Jordi, 22 dec: "Alles akkoord"):** stats 90/120/80/60/75/105 (530, HP/Atk/Def/SpA/SpD/Spe), EV Attack 3, 1,7 m / 45,0 kg, Pokédex, learnset en TM's in de ROM en de battle sim. Geen `// VOORLOPIG` meer.
