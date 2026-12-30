# Baltoy (regional) → Claydol (regional)

Soorten: Baltoy (regional); Claydol (regional)

## Baltoy-lijn (Tiwanaku; Baltoy → Claydol, regional; Rock/Psychic → Rock/Psychic)
- **Al besloten (21–24 nov, `sprites/baltoy_regional/SPEC.md`):** Rock/Psychic, beide fases; inspiratie Tiwanaku-monoliet; "moet herkenbaar zijn vanwege de ogen, het silhouet mag veranderen". Claydol komt van de figuur op de Zonnepoort: stralenkrans en twee losse staven. Geen nieuwe cries.
- **Uitgangspunt in de repo (HP/Atk/Def/SpA/SpD/Spe):** 50/40/65/55/75/55 (340) en 75/70/105/85/120/75 (530); allebei Well-Baked Body / Magic Bounce; lv 32; categorie Clay Doll; 0,5 m / 21,5 kg en 1,5 m / 108,0 kg.
- **Technische velden (gelijk aan het origineel, uitgangspunt regional forms; in de ROM):** catch rate 255 / 90, EXP zoals het origineel, EV Sp. Def 1 / 2, Medium Fast, Mineral, 20 cycli, genderloos (dus geen egg moves).
- **Verdedigend (uit `types_info.h`):** zwak voor Ground, Water, Grass, Steel, Bug, Ghost en Dark (zeven, allemaal ×2); resisteert Normal, Flying, Poison, Fire, Psychic en Cosmic; geen immuniteiten.
- **Voorstellen ronde 1 (Claude, 22 dec; keuze open, advies overal A):**
  - Abilities (hele lijn): A Solid Rock / Magic Bounce (Solid Rock verzacht de zeven zwaktes; Magic Bounce blijft van het origineel), B Levitate / Magic Bounce (geen Ground-zwakte). Well-Baked Body vervalt in beide: hij is van steen, niet van gebakken klei.
  - Stats: A Baltoy 50/35/75/65/80/35 (340), Claydol 75/60/120/110/120/45 (530): trage special muur die ook hard slaat; B precies de stats van het origineel.
  - Evolutie: lv 32, zoals het origineel.
  - Categorie: A Monolith / Gatekeeper, B Clay Doll (zoals het origineel).
  - Maten: zelfde lengte als het origineel, zwaarder: 40,0 / 220,0 kg.
  - Signature move Claydol: A **Petrify** (Rock, status, 100%, 10 PP, bij de evolutie; het doel wordt puur Rock en verliest 1 stap Speed), daarna slaat zijn Earth Power supereffectief in; naar de mythe dat Viracocha de eerste mensen in steen veranderde. B geen.
  - Lore (voorstel, geen woorden van Jordi): Baltoy is door een verdwenen volk uit één blok steen gehouwen en tolt nog steeds rond door de ruïnes. Claydol bewaakt een poort waarvan niemand meer weet waar die heen leidde; zijn twee staven zweven naast hem.
- **Jordi (22 dec, letterlijk), op ronde 1:** "Prima, petrify is wel erg zwak. Naam goed idee, maar move moet iets anders doen". Gelezen als: de adviezen A en de lore akkoord. In de ROM en de battle sim: Solid Rock / Magic Bounce, stats A, lv 32, Monolith / Gatekeeper, maten, technische velden.
- **Petrify, voorstellen ronde 2 (Claude, 22 dec; keuze open, advies A):**
  - A Rock, status, 90%, 10 PP: het doel versteent in stappen. Einde van deze beurt Speed -1, einde van de volgende beurt nog eens -1, en in de beurt daarna is het helemaal steen en kan het niets doen; dan breekt het los. Wisselen stopt het verstenen. Werkt niet op Rock-types.
  - B Rock, special, 90, 100%, 10 PP: verlaagt altijd de Speed van het doel 1 stap.
  - C Rock, special, 80, 100%, 10 PP: 30% kans dat het doel verlamd raakt.
- **Pokédex, voorstel (Claude, naar de lore; akkoord, in de ROM):**
  - Baltoy: "A vanished people carved it out of a single block of stone. It still spins through the ruins they left behind."
  - Claydol: "It stands guard at an ancient gate, with two staffs floating at its sides. No one remembers where the gate once led."
- **Petrify (Jordi, 22 dec, letterlijk): "C".** Rock, special, 80, 100%, 10 PP, 30% kans op verlamming; Claydol leert hem bij de evolutie. In de ROM en de battle sim. Animatie r1 (`docs/concept/moves/petrify/r1/`, goedgekeurd): de ogen van Claydol lichten op, steen kruipt vanaf de voeten over het doelwit, de korst valt weg en er staat een grijs beeld; dan de klap en komt de kleur terug.
- **Learnsets, voorstel (Claude, 22 dec; akkoord, in de ROM):**
  - Baltoy: 1 Harden, Rock Throw, Rapid Spin · 4 Confusion · 7 Rock Tomb · 10 Power Trick · 13 Psybeam · 16 Ancient Power · 19 Imprison · 22 Cosmic Power · 25 Extrasensory · 28 Power Gem · 31 Self-Destruct · 34 Guard Split, Power Split · 37 Earth Power · 40 Future Sight · 44 Explosion.
  - Claydol: 0 Petrify · 1 Petrify, Recover, Stealth Rock, Block, Harden, Rock Throw, Rapid Spin · 4–44 zoals Baltoy · 48 Trick Room · 52 Psychic · 56 Wide Guard · 60 Meteor Beam.
  - Ten opzichte van het origineel: Mud-Slap, Sandstorm, Scorching Sands, Transmutation en Teleport eruit; Rock Throw, Power Gem, Block, Trick Room, Psychic, Wide Guard en Meteor Beam erin.
- **TM's, voorstel (Claude, 22 dec; akkoord, in de ROM):**
  - Hele lijn: Calm Mind, Stored Power, Toxic, Hidden Power, Sunny Day, Rain Dance, Light Screen, Reflect, Protect, Solar Beam, Earthquake, Return, Psychic, Shadow Ball, Double Team, Sandstorm, Stealth Rock, Rock Tomb, Facade, Secret Power, Rest, Substitute, Trick Room, Charge Beam, Dazzling Gleam, Ice Beam, Earth Power, Power Gem, Laser Beam, Flash.
  - Alleen Claydol: Hyper Beam, Stone Edge, Heavy Slam, Strength, Rock Smash.
- **Jordi (22 dec, letterlijk):** "Akkoord met alles, maak de Baltoy-lijn compleet" (animatie r1, Pokédex, learnsets, TM's). **Helemaal compleet** (geen `// VOORLOPIG`); geen egg moves (genderloos).
