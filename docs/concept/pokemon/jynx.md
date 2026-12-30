# Jynx (regional)

Soorten: Jynx (regional)

## Jynx (regional) (sirene; Smoochum → Jynx; Fairy/Dark)
- **Al besloten (25 nov, `sprites/jynx_regional/SPEC.md`; Jordi, letterlijk):** "een regional form van jynx, gebaseerd op sirenes uit de odyssee"; "vogelvrouw, zoals in de odyssee"; Fairy/Dark; "Smoochum blijft gewoon" (Ice/Psychic, evolueert in deze Jynx). Geen nieuwe cry.
- **Uitgangspunt in de repo (HP/Atk/Def/SpA/SpD/Spe):** 65/50/35/115/95/95 (455); Oblivious / Forewarn; Smoochum evolueert op lv 30; Human Shape; 1,4 m / 40,6 kg.
- **Technische velden (gelijk aan het origineel, uitgangspunt regional forms; nog niet in de ROM):** catch rate 45, EXP 159, EV Sp. Atk 2, Medium Fast, Human-Like, 25 cycli, 100% vrouwelijk. Egg moves lopen via Smoochum.
- **Smoochum staat nog uit in de ROM** (`P_FAMILY_JYNX FALSE`, samen met de gewone Jynx): bij het invoeren alleen Smoochum aanzetten, met een evolutie naar `SPECIES_JYNX_REGIONAL`.
- **Verdedigend (uit `types_info.h`):** zwak voor Poison, Steel, Fairy en Cosmic; Ghost ×½, Dark ×¼; immuun voor Dragon en Psychic.
- **Voorstellen ronde 1 (Claude, 22 dec; keuze open, advies overal A):**
  - Stats: A 75/55/60/125/90/100 (505, special sweeper; 50 boven het origineel, omdat onze andere eindvormen rond 500-530 zitten; wijkt af van het patroon "zelfde totaal"); B precies die van het origineel (455).
  - Abilities: A Punk Rock / Forewarn (Punk Rock: eigen geluidsmoves x1,3, geluidsmoves tegen haar x0,5; Forewarn houdt ze van het origineel: de sirenes in de Odyssee zeggen alles te weten wat er op aarde gebeurt); B Oblivious / Forewarn (zoals het origineel).
  - Evolutie: lv 30, zoals het origineel.
  - Signature move: A **Siren Song** (Dark, special, 80, 100%, 10 PP, geluidsmove, bij de evolutie; het doel kan niet meer vluchten of wisselen: wie haar hoort, vaart niet verder; samen met Perish Song, dat Jynx al leert, een echte val); B geen.
  - Categorie: A Siren, B Songstress.
  - Maten: 1,4 m / 32,0 kg (zelfde lengte, lichter: half vogel).
  - Lore (voorstel, geen woorden van Jordi): ze zingt vanaf kliffen aan zee en belooft iedere luisteraar precies wat die het liefst wil weten (zo lokken ze Odysseus ook: met kennis, niet met schoonheid).
  - Pokédex: "It sings from sea cliffs, promising each / listener whatever they most want to know. / Few who stop to hear the answer ever / sail on."
- **Besloten (Jordi, 22 dec, letterlijk):** "Ja Jynx mag best een buff dus dat is prima. Punk Rock past qua naam niet. Siren Song goed". In de ROM en de battle sim: stats 75/55/60/125/90/100 (505, HP/Atk/Def/SpA/SpD/Spe), de technische velden, **Siren Song** (test `test/battle/grounded/fu_siren_song.c`; animatie r1 `docs/concept/moves/siren_song/r1/`, wacht op Jordi) en **Smoochum** (aan, evolueert op lv 30 in deze Jynx; de gewone Jynx staat uit met `FU_JYNX`).
- **Voorstellen ronde 2 (Claude, 22 dec; keuze open):**
  - Ability in plaats van Punk Rock: A **Golden Voice** (nieuwe ability, zelfde effect: eigen geluidsmoves x1,3, geluidsmoves tegen haar x0,5), B Oblivious (van het origineel). Met Forewarn als tweede.
  - Learnset: 0 Siren Song · 1 Siren Song, Sweet Kiss, Lick, Pound, Copycat, Gust · 12 Disarming Voice · 16 Covet · 20 Sing · 24 Fake Tears · 28 Snarl · 34 Dazzling Gleam · 40 Lovely Kiss · 46 Nasty Plot · 52 Perish Song · 58 Moonblast.
  - TM's: Calm Mind, Stored Power, Toxic, Drain Punch, Hidden Power, Taunt, Hyper Beam, Light Screen, Protect, Rain Dance, Dazzling Gleam, Return, Psychic, Shadow Ball, Brick Break, Double Team, Reflect, Nasty Plot, Facade, Secret Power, Rest, Trick Room, Dark Pulse, Play Rough, Snarl, Tailwind, Energy Ball, Substitute, Focus Blast, Knock Off, Fake Out, Flash (die van Jynx zonder de Ice-moves, met Fairy, Dark en Tailwind erbij).
- **Ability (Jordi, 22 dec, letterlijk):** "Oblivious". In de ROM en de battle sim: Oblivious / Forewarn, zoals het origineel.
- **Besloten (Jordi, 22 dec, letterlijk):** "Allemaal akkoord, zet maar in de ROM": animatie r1 van Siren Song, learnset en TM's van ronde 2, categorie Siren, 1,4 m / 32,0 kg, lore en Pokédex. **Helemaal compleet** (geen `// VOORLOPIG`).
