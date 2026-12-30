# Dustly → Hauntflare → Gengas

Soorten: Dustly; Hauntflare; Gengas

## Dustly-lijn (Dustly → Hauntflare → Gengas; Cosmic/Poison)
- **Al besloten (13-15 nov, "Convergente soorten" in dit document):** eigen soorten, geen regional forms; levensloop van een ster: Bok-globule → protoster met jets → bruine dwerg.
- **Start (Jordi, 22 dec, letterlijk):** "Dustly lijn, kijk naar hoe er eerder verschillen zijn tussen toedscool tentscool linnen en diglett en wiglett". Meting: `docs/lessen/TRAINERS.md` → Convergente soorten.
- **Uitgangspunt in de repo (HP/Atk/Def/SpA/SpD/Spe):** Gastly 30/35/30/100/35/80 (310), Haunter 45/50/45/115/55/95 (405), Gengar 60/65/60/130/75/110 (500); lv 25/37; Levitate, Gengar Cursed Body / Perish Body.
- **Cosmic/Poison verdedigend (uit `types_info.h`):** Psychic x4; Ground, Rock en Cosmic x2; resisteert Fighting, Steel, Fire, Water, Grass en Bug; immuun voor Fairy (met Levitate ook voor Ground).
- **Technische velden (Claude, 22 dec; nog niet in de ROM):** zoals de Gastly-lijn: catch rate 190/90/45, EXP 62/142/250, EV Sp. Atk 1/2/3, Medium Slow, 50% vrouwelijk, 20 cycli. Anders: egg group Mineral in plaats van Amorphous.
- **Voorstellen ronde 1 (Claude, 22 dec; keuze open):**
  - Stats: A exact die van Gastly, Haunter en Gengar (zoals Wugtrio); B zelfde totalen, trager en steviger: Gengas 80/65/75/130/80/70. Advies: A.
  - Abilities: A Levitate voor de hele lijn, met als tweede Stench / Flame Body / **Afterglow** (nieuw, alleen Gengas: zijn moves doen x1,3 schade in de eerste beurt nadat hij binnenkomt; een bruine dwerg is heet bij zijn geboorte en koelt daarna alleen maar af; werkt samen met Wormhole, dat hem weer laat wisselen). B alleen een eigen ability voor de hele lijn, zoals Toedscool. Advies: A.
  - Evolutie: lv 25 en 37, gelijk aan Gastly.
  - Signature move: A geen (Afterglow is het eigen ding), B wel een. Advies: A.
  - Categorie: Dust Cloud / Newborn Star / Failed Star.
  - Maten: 1,3 m / 0,3 kg, 1,6 m / 12 kg, 1,5 m / 150 kg (lengte als het origineel; Gengas veel zwaarder, een bruine dwerg is extreem dicht).
  - Pokedex Dustly: "Astronomers often mistake it for Gastly. It is a cold cloud of dust from space, and a star may be forming inside it."
  - Pokedex Hauntflare: "The dust has collapsed into a newborn star. Its hands are hot gas thrown off by the jets that shoot from its body."
  - Pokedex Gengas: "It never grew hot enough to become a true star. It has been cooling ever since, circled by its own hands and feet."
- **Besloten (Jordi, 22 dec, letterlijk):** "Stats wil ik B, verder alles akkoord". In de ROM en de battle sim: stats B, abilities A (Levitate + Stench / Flame Body / Afterglow), geen signature move, lv 25/37, categorie, maten, Pokédex, technische velden. Afterglow: x1,3 in de eerste beurt op het veld, zelfde voorwaarde als Fake Out, ook na terugwisselen (test `test/battle/grounded/fu_afterglow.c`).
- **Stats B uitgewerkt (Claude; ronde 1 noemde alleen Gengas):** Dustly 40/35/40/100/45/50 (310), Hauntflare 60/50/60/115/65/55 (405), Gengas 80/65/75/130/80/70 (500) (HP/Atk/Def/SpA/SpD/Spe).
- **Learnsets, TM's en egg moves (Claude, 22 dec; in de ROM; Jordi: "Akkoord"):**
  - Dustly: 1 Smog, Stardust · 4 Confuse Ray · 8 Poison Gas · 12 Swift · 16 Clear Smog · 18 Icy Wind · 20 Haze · 24 Sludge · 28 Cosmic Power · 32 Venoshock · 36 Dark Pulse · 40 Sludge Bomb · 44 Wormhole · 48 Corrosive Gas (4 van de 15 ook bij Gastly).
  - Hauntflare: zoals Dustly, plus 0/1 Solar Flare, 1 Ember, 30 Flame Burst, 52 Heat Wave.
  - Gengas: zoals Hauntflare (Solar Flare lv 1), plus 0/1 Wormhole, 56 Nasty Plot, 60 Moonblast (zijn manen).
  - TM's hele lijn: Toxic, Hidden Power, Sunny Day, Taunt, Protect, Rain Dance, Return, Psychic, Shadow Ball, Double Team, Sludge Bomb, Facade, Secret Power, Rest, Trick Room, Dark Pulse, Laser Beam, Acid Rain, Icy Wind, Substitute, Nasty Plot, Flash. Vanaf Hauntflare Will-O-Wisp, Flamethrower, Fire Blast, Heat Wave. Alleen Gengas Hyper Beam, Thunderbolt, Thunder, Focus Blast.
  - Egg moves: Acid Spray, Pain Split, Destiny Bond, Astonish, Venom Drench.

## Eerdere besluiten en losse aantekeningen

- **Dustly → Hauntflare → Gengas** (Jordi, 13–15 nov; namen definitief): Cosmic-convergente lijn van de Gastly-lijn, op de levensloop van een ster: Bok-globule → protoster met jets (de losse knopen = Haunters handen) → bruine dwerg. Cosmic/Poison voor de hele lijn (Jordi, 15 nov: "cosmic/poison is goed"). Gengas eerst (Jordi: "de meest complexe van de drie"); `sprites/gengas/SPEC.md`. **Gengas: frontsprite af** (15 nov, `sprites/gengas/af/gengas.png`); **Dustly: frontsprite af** (15 nov, `sprites/dustly/af/dustly.png`: Bok-globule als losse stofwolk naar Gemini-model r6, Gastly-ogen en -mond, kleur A mauve-roze met pruimschaduw en roze-oranje lichtrand, belijning/schaduw naar Gastly Gen 3: lijn alleen om de dichte kern); **Hauntflare: frontsprite af** (15 nov, `sprites/hauntflare/af/hauntflare.png`: protoster-bol met losse stofring, vlammenkuif en -staart als jets, losse vuurhanden, Haunter-ogen en -grijns met tanden, gloeiende kern in de mond): bol gas met banden, gasoren, vier losse manen als handen/voeten, Gengars ogen en grijns (125%). Details: `IDEEEN.md` (Convergente soorten).
