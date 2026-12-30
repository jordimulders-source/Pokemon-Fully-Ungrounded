# Silicobra (regional) → Salticonda

Soorten: Silicobra (regional); Salticonda

## Silicobra-lijn (Uyuni; Silicobra (regional) → Salticonda; Ground/Electric → Ground/Electric)
- **Al besloten (3–5 nov, `sprites/silicobra_regional/ONTWERP.md`, `sprites/salticonda/SPEC.md`):** Ground/Electric; loom en traag, "Wat meer een wall"; Salticonda: "Ik wil er echt een bulky wall van maken, goede def en HP stat", "een Runerigus idee", opgerold als zoutkegel. Ability (Jordi, 5 nov): "hij mag best erg sterk zijn, maar dan wel erg defensief. Dus dat zout het vriespunt van water verlaagt, dan wordt ijs dus ook water en water laadt hem op. Dus we kunnen prima een ijs/water immuniteit geven en daar iets aan verbinden toch?"
- **Stats Silicobra (Jordi, 22 dec, letterlijk):** "ik weet niet de originele stats, maar ik wil een beetje defensief". De originele zijn dat al, dus overgenomen: **52/57/75/35/50/46** (HP/Atk/Def/SpA/SpD/Spe, 315). In de ROM.
- **Technische velden (Claude, 22 dec, gelijk aan Silicobra en Sandaconda, zoals bij officiële regional forms):** catch rate 255 / 120, EXP 63 / 179, EV Defense 1 / 2, Medium Fast, Field/Dragon, 20 cycli, 50% vrouwelijk. In de ROM.
- **Uitgangspunt in de repo:** Silicobra evolueert op lv 32; Sandaconda 72/107/125/65/70/71 (510); allebei Sand Spit / Shed Skin; 2,2 m / 7,6 kg en 3,8 m / 65,5 kg.
- **Ground/Electric verdedigend (uit `types_info.h`):** zwak voor Ground, Water, Grass, Ice en Cosmic; met de ability blijven Ground, Grass en Cosmic over. Immuun voor Electric; resisteert Poison, Rock, Flying en Steel.
- **Voorstellen ronde 1 (Claude, 22 dec; keuze open):**
  - Nieuwe ability (hele lijn): immuun voor Ice en Water; zo'n aanval heelt 1/4 van zijn HP en laadt hem op (zijn volgende Electric-aanval ×2, zoals Charge). Naam A "Brine Battery", B "Brine Cell", C "Road Salt".
  - Tweede ability: A Shed Skin (zoals het origineel; de zoutkorst laat los), B Sturdy.
  - Stats Salticonda: A 110/75/135/70/95/25 (510, fysieke wall), B 100/70/125/85/110/20 (510, gelijkmatiger en met meer Sp. Atk voor de opgeladen Electric-aanval).
  - Evolutie: A lv 32 (zoals Silicobra bij ons), B level-up op de zoutvlakte (kan pas als dat gebied er is).
  - Categorie: A "Salt Snake" / "Salt Cone", B "Brine Snake" / "Battery".
  - Maten: Silicobra 2,2 m / 10,0 kg, Salticonda 3,8 m / 90,0 kg (zelfde lengte als het origineel, zwaarder door het zout).
  - Signature move: A geen (de ability is al eigen), B **Brine Spray** (Ground, special, 70, 100%, 10 PP): spuit pekel uit zijn neusgaten; de volgende Electric-aanval op dat doel doet dubbele schade, ook die van een partner.
- **Gekozen (Jordi, 22 dec, letterlijk):** "Akkoord", "Ja brine spray niet nodig" = overal A. In de ROM en de battle sim: **Brine Battery** (nieuwe ability, hele lijn: Ice en Water doen niets, genezen 1/4 HP en laden hem op, ook bij volle HP; test `test/battle/grounded/fu_brine_battery.c`) / Shed Skin; Salticonda 110/75/135/70/95/25 (510); evolutie lv 32; Salt Snake / Salt Cone; 2,2 m / 10,0 kg en 3,8 m / 90,0 kg; geen signature move.
- **Voorstellen ronde 2 (Claude, 22 dec; keuze open):**
  - Pokédex Silicobra: A (noemt het verschil) "After its kind settled on the salt flats, / it began storing brine instead of sand. / Salt crust grows on it while it dozes." B (gedrag) "It curls up among the salt cones, so still / that workers sometimes rake it up with / the salt. Brine sprays from its nose."
  - Pokédex Salticonda: A "It sits coiled like a cone of salt and / rarely moves. Brine between its coils / stores power, much like a battery." B "It moves so little that people mistake it / for a salt cone. Water and ice only / charge the brine between its coils."
  - Learnset Silicobra: 1 Wrap, Sand Attack · 5 Minimize · 8 Thunder Shock · 10 Brutal Swing · 15 Bulldoze · 18 Spark · 20 Headbutt · 25 Glare · 28 Salt Cure · 30 Dig · 35 Zing Zap · 38 Recover · 41 Mirror Coat · 45 Coil · 50 Earthquake (9 van de 16 ook bij de gewone Silicobra).
  - Learnset Salticonda: 0 Body Press · 1 Body Press, Iron Defense, Block, Wrap, Sand Attack · 5 t/m 50 gelijk aan Silicobra · 55 Wild Charge.
  - TM's beide: Toxic, Hidden Power, Protect, Rain Dance, Thunderbolt, Thunder, Earthquake, Return, Dig, Double Team, Volt Switch, Sandstorm, Stealth Rock, Facade, Secret Power, Rest, Rock Tomb, Charge Beam, Thunder Wave, Wild Charge, Substitute, Earth Power, Stone Edge, Dragon Rush, Strength, Flash, Rock Smash; alleen Salticonda Hyper Beam, Iron Head, Heavy Slam, High Horsepower.
  - Egg moves: Mud-Slap, Belch, Poison Tail (van het origineel), Yawn.
- **Lore Silicobra (Jordi, 22 dec, letterlijk):** "Silicobra heeft zich moeten aanpassen aan het droge zoutige gebied waar die in leeft door de omgeving onderdeel van hem te laten worden. Zo is die ook elektriciteit gaan geleiden (vul dit aan zodat het technisch correct is)"
- **Lore Salticonda (Jordi, 22 dec, letterlijk):** "En Salticonda zitten zo lang in dezelfde positie dat ze 1 blok zijn geworden en zich zelfs zo voortbewegen, ze gebruiken elektrische krachten en zout om heel licht boven de grond te zweven"
- **Technische aanvulling (Claude, 22 dec, op Jordi's vraag):** droog zout geleidt niet, opgelost zout wel: in pekel zijn de zoutionen los en die dragen de stroom. Silicobra slaat pekel op (geleidt, van binnen) onder een droge zoutkorst (isoleert, houdt de lading vast). Salticonda laadt zijn korst en de zoutvlakte onder hem gelijk op; gelijke ladingen stoten elkaar af, dus hij zweeft (elektrostatische levitatie, bestaat echt, bijvoorbeeld bij maanstof; bij 90 kg is het Pokémon-fysica).
- **Voorstellen ronde 3 (Claude, 22 dec, na de lore; vervangt de Pokédex van ronde 2; keuze open):**
  - Pokédex Silicobra: "It made the dry salt flats a part of its / own body. The brine it stores conducts / electricity, while its dry salt crust / keeps the charge inside."
  - Pokédex Salticonda: "It stayed coiled for so long that its / body fused into one block. It charges / its salt with electricity to hover just / above the ground."
  - Learnset Salticonda: ook Magnet Rise bij de evolutie en op lv 1 (zweeft, 5 beurten immuun voor Ground); verder ronde 2.
  - Sprite Salticonda in het gevecht een paar pixels omhoog met een schaduw eronder (zwevers hebben die in Gen 3).
- **Besloten (Jordi, 22 dec, letterlijk):** "Nee sprite niet veranderen. Het is pokemon lore. Je gaat toch ook niet dode Indian elephants verwerken in sprites. Magnet Rise en Salt Cure uitstekend". In de ROM en de battle sim: Pokédex van ronde 3, learnsets, TM's en egg moves van ronde 2 met Salt Cure (lv 28) en Magnet Rise (Salticonda, bij de evolutie en lv 1). **Lijn helemaal compleet** (geen `// VOORLOPIG`).

## Eerdere besluiten en losse aantekeningen

- **Silicobra-regional form: Salar de Uyuni** (Jordi, 3 nov). Blijft **Ground**; krijgt een **nieuwe ability met een immuniteit voor Ice** (zout ontdooit ijs; een tool tegen gym 2 direct na Uyuni). Tweede type: **Electric** (lithiumpekel, uitleg in `IDEEEN.md`; bevestigd 3 nov). Sprite: **een bestaande sprite als basis** (Silicobra/Sandaconda aanpassen), niet de fakemon-werkwijze vanaf een foto. **Een nieuwe evolutie: Salticonda** (Jordi, 3 nov), geen Uyuni-Sandaconda; **Ground/Electric**, bulky wall (HP en Def), "een Runerigus idee": eigen vorm met inspiratie van Sandaconda (zoutheuvel met pekelringen, hints naar een accu). Map `docs/concept/sprites/salticonda/`. Frontsprite Silicobra goedgekeurd (ronde 6). Sprite-map: `docs/concept/sprites/silicobra_regional/`. Brainstorm: `IDEEEN.md` (3 nov).
