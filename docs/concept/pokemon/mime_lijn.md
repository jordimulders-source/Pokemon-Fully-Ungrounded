# Mr. Mime (regional) → Mr. Prime

Soorten: Mr. Mime (regional); Mr. Prime

## Mime-lijn (Mime Jr. → Mr. Mime, regional → Mr. Prime; Psychic/Fairy → Fighting/Psychic → Fighting/Psychic)
- **Al besloten (9–25 nov; `sprites/mr_mime_regional/SPEC.md`, `sprites/mr_prime/SPEC.md`; Jordi, letterlijk):** Mime Jr. blijft gewoon · Mr. Mime = bokser: "ja van die vroege rocky marciano achtige boksers", "hij moet meer gentlemanly", "Hij moet geen bokshandschoenen hebben juist, ingetapete vingers" · Mr. Prime: "een oude gentleman wordt met een wandelstok" (bartitsu), naam "hilarisch en perfect", "mr rime is een jolly danser en mr prime wordt een volledige gentleman qua pose", "Kaarsrecht met de stok klaar om te vechten" · beide Fighting/Psychic. Mr. Prime heeft een eigen cry, Mr. Mime niet.
- **Uitgangspunt in de repo (HP/Atk/Def/SpA/SpD/Spe):** Mr. Mime 40/45/65/100/120/90 (460), Galar-Mr. Mime 50/65/65/90/90/100 (460), Mr. Rime 80/85/75/110/100/70 (520). Mr. Mime Soundproof / Filter; Mr. Rime Tangled Feet / Screen Cleaner. Mime Jr. → Mr. Mime als hij Mimic kent (lv 32); Galar-Mr. Mime → Mr. Rime lv 42. 1,3 m / 54,5 kg en 1,5 m / 58,2 kg. Categorie Barrier / Comedian.
- **Technische velden (gelijk aan Mr. Mime en Mr. Rime, uitgangspunt regional forms; nog niet in de ROM):** catch rate 45 / 45, EXP 161 / 182, Medium Fast, Human-Like, 25 cycli, 50% vrouwelijk; EV's 2 / 3 op de hoogste stat. Egg moves lopen via Mime Jr.
- **Verdedigend (uit `types_info.h`):** Fighting/Psychic zwak voor Flying, Ghost en Fairy; resisteert Fighting en Rock; de rest neutraal (ook Dark, Bug, Psychic en Cosmic).
- **Voorstellen ronde 1 (Claude, 22 dec; keuze open, advies overal A):**
  - Stats: A Mr. Mime 60/95/75/60/80/90 (460), Mr. Prime 80/120/85/60/95/80 (520): fysieke, technische vechter. B Mr. Mime precies de stats van het origineel, Mr. Prime 80/60/85/120/95/80 (520): special.
  - Abilities: A Technician / Filter voor allebei (Filter van het origineel; Technician staat bij het origineel op de derde plek). B Mr. Mime Technician / Filter, Mr. Prime **Fair Play** (nieuw) / Filter: zolang hij op het veld staat, tellen stat-veranderingen voor niemand, ook niet voor hemzelf.
  - Evolutie: Mime Jr. die Mimic kent wordt A altijd deze Mr. Mime (de gewone Mr. Mime komt niet in de game: regel van 25 nov, `DEX_IN_ROM.md`), B alleen in Sielo. Mr. Mime → Mr. Prime lv 42, zoals Mr. Rime.
  - Signature Mr. Prime (bij de evolutie): A **Bartitsu** (Fighting, fysiek, 80, 100%, 10 PP): rekent met de hoogste Attack van de twee, die van hemzelf of die van het doel. B Bartitsu plus een eigen move voor Mr. Mime: **Shadowbox** (Psychic, fysiek, 70, 10 PP, punch, mist nooit). C geen.
  - Categorie: A Shadowboxer / Gentleman, B Boxer / Gentleman.
  - Maten: zelfde lengte als het origineel; Mr. Mime 1,3 m / 62,0 kg, Mr. Prime 1,5 m / 60,0 kg.
  - Lore (voorstel, geen woorden van Jordi): Mr. Mime bokst tegen tegenstanders die er niet zijn; wie lang genoeg kijkt, voelt de klappen. Mr. Prime is gestopt met boksen, begroet eerst zijn tegenstander en beslist het gevecht dan met één haal van zijn stok.
- **Gekozen (Jordi, 22 dec, letterlijk):** "Allemaal A. Benadruk in de lore dat het extreme gentleman zijn misschirn wel te veel. En Mime jr code niet aanpassen. In sielo alleen wordt die deze vorm".
- **In de ROM en de battle sim (22 dec):** stats 60/95/75/60/80/90 en 80/120/85/60/95/80; Technician / Filter; Shadowboxer / Gentleman; maten en technische velden (EV's Attack 2 / 3); Mr. Mime → Mr. Prime lv 42; signature **Bartitsu** met eigen animatie r1 (`docs/concept/moves/bartitsu/r1/`, test `test/battle/grounded/fu_bartitsu.c`): vergelijkt de Attack van allebei met hun eigen Attack-stages en neemt de hoogste.
- **Mime Jr.:** zijn bestaande evoluties (Mimic → gewone Mr. Mime, Ice Stone → Galar-Mr. Mime) staan er ongewijzigd in; er staat één regel vóór: met Mimic in Sielo wordt hij deze Mr. Mime. In de code telt elke kaart van de game nu als Sielo (`REGION_SIELO`), dus de gewone Mr. Mime komt in de praktijk niet voor.
- **Voorstellen ronde 2 (Claude, 22 dec; keuze open):**
  - Pokédex Mr. Mime: "It shadowboxes rivals nobody else can / see. It bows to each of them first and / apologizes after every single punch."
  - Pokédex Mr. Prime: "Its good manners go a little too far. It / holds the door for its foes and asks after / their family before it raises its cane."
  - Learnset Mr. Mime: 0 Mach Punch · 1 Mach Punch, Jab, Detect, Quick Guard, Wide Guard, Pound, Copycat, Baton Pass, Encore · 12 Confusion · 16 Role Play · 20 Protect · 24 Feint · 28 Drain Punch · 32 Mimic · 36 Light Screen, Reflect, Safeguard · 38 Zen Headbutt · 40 Sucker Punch · 44 Bulk Up · 48 Counter · 52 Focus Punch.
  - Learnset Mr. Prime: 0 Bartitsu · 1 Bartitsu, After You, Helping Hand en alle lv 1-moves van Mr. Mime · 12 t/m 52 gelijk aan Mr. Mime · nieuw 46 Mirror Coat, 50 Smart Strike (stoot met de punt van zijn stok) en 60 Close Combat (dan laat hij zijn manieren toch even varen).
  - TM's beide: Calm Mind, Stored Power, Toxic, Drain Punch, Hidden Power, Sunny Day, Taunt, Light Screen, Protect, Rain Dance, Dazzling Gleam, Return, Psychic, Shadow Ball, Brick Break, Double Team, Reflect, Nasty Plot, Facade, Secret Power, Rest, Trick Room, Thunder Wave, Substitute, Baton Pass, Focus Blast, Fake Out, Flash (allemaal ook van de gewone Mr. Mime), nieuw Bulk Up, Close Combat, Knock Off, Rock Smash, Strength; alleen Mr. Prime Hyper Beam.
- **Jordi (22 dec, letterlijk), op ronde 2:** "Mr Prime iets meer moves". Verder zei hij er niets over; ronde 2 is zo in de ROM en de battle sim gezet.
- **Extra moves Mr. Prime (Claude, 22 dec):** 1 Coaching, Circle Throw (de worp uit het bartitsu), Slack Off (theepauze; Mr. Rime heeft die ook) · 54 Psycho Cut (haal met de stok) · 57 Parting Shot (een beleefd afscheid) · 64 Swords Dance (ook als TM). Totaal 35 verschillende moves, Mr. Mime 23. **Geen `// VOORLOPIG` meer.**
- **Animatie Bartitsu r1 goedgekeurd (Jordi, 22 dec):** "Akkoord". **Lijn helemaal compleet.**

## Eerdere besluiten en losse aantekeningen

- **Mr. Prime** (Jordi, 9 nov): oude gentleman met wandelstok (bartitsu). Sinds 22 nov eindvorm van de bokser-Mr. Mime (jiujitsu-idee geschrapt); zwart-wit; "volledige gentleman qua pose", verschil met Mr. Rime (jolly danser) is pose + kleur (Jordi). Lijn: Mime Jr. → regionale Mr. Mime → Mr. Prime.
- **Mime-lijn:** Mime Jr. blijft; regionale **jiujitsu-Mr. Mime** (op zijn rug, in een gi, "get into my guard") → **Mr. Prime** (oude gentleman met wandelstok, bartitsu). Typen open. Mime-lijn moet terug in de dex.
