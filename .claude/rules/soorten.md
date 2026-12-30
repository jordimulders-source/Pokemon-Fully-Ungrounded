---
paths:
  - "src/data/pokemon/**"
  - "src/data/moves_info.h"
  - "src/data/trainers.party"
  - "src/data/wild_encounters.json"
  - "tools/grounded/fu_data.json"
  - "docs/concept/POKEMON.md"
  - "docs/concept/pokemon/**"
  - "docs/lessen/TRAINERS.md"
---
# Vaste regels: Soorten, moves, trainers en balans

Letterlijk uit Jordi's afspraken; geef ze mee aan agents die aan dit onderwerp werken. Stand: `docs/stand/`.

- **Niet elke Pokémon hoeft een link met Zuid-Amerika te hebben (Jordi, 25 nov):** "dat is in de echte games ook nooit zo geweest voor een hele dex". Stel bij een idee dus niet standaard de vraag naar de band met de regio.
- **Elemental monkeys** (Pansage/Pansear/Panpour-lijnen) mogen sinds 9 okt op routes waar ze passen (Jordi).
- **National Dex** is vanaf het begin beschikbaar. **Alle Pokémon zijn te krijgen** (Jordi, 9 okt): geen versie-exclusieve keuzes waarbij een soort voorgoed verdwijnt (Glastrier én Spectrier).
- **Types, abilities en evoluties altijd uit de repo** (`src/data/pokemon/species_info/`, `types_info.h`), nooit uit het geheugen of van internet: veel soorten zijn herzien (Parasect is Ghost/Grass, Toxicroak evolueert tot Lumineon, Ludicolo heeft geen Swift Swim). Jordi 18 okt: "gebruik de repo-documentatie".
- **Compat-voorstellen van agents** controleren tegen de repo-types vóór je ze aan Jordi voorlegt (Gyarados "Dark", Clefable "Flying" waren fout).
- Filosofie à la Shin Megami Tensei / Slay the Spire: gevechten mogen pittig zijn, maar de speler krijgt veel tools en mogelijkheden om ze op te lossen.
- Move-aanpassingen gebeuren per move; er is geen algemene regel (zoals "altijd 100% bijeffect").
- **Nooit grinden** (Jordi, 9 okt): de EXP-opbrengst moet het hoofdpad haalbaar maken zonder grinden; de extra content (sidequests, zijgebieden) is het alternatief voor grinden en geeft marge; variatie in teams aanmoedigen (completionists met meerdere parties mogen niet ver boven de curve uitkomen). Meten met `tools/grounded/levelcurve.py`.
