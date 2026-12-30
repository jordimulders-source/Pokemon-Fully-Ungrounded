# Pincurchin (regional)

Soorten: Pincurchin (regional)

## Pincurchin (regional; potloodzee-egel × zeemijn; Electric → Poison/Rock)
- **Al besloten (9–23 nov; `sprites/pincurchin_regional/SPEC.md`):** "poison/rock"; "hij wordt hybride, lijkend op een soort onderwater mijn"; "blijft pincurchin, geen evolutie"; gladde staafjes als stekels, drie mijnhoorns, Pincurchins eigen gezicht. De gewone Pincurchin zit niet in de game. Geen nieuwe cry.
- **Uitgangspunt in de repo (HP/Atk/Def/SpA/SpD/Spe):** 48/101/95/91/85/15 (435); Lightning Rod / Electric Surge; categorie Sea Urchin; 0,3 m / 1,0 kg.
- **Technische velden (gelijk aan het origineel, uitgangspunt regional forms; nog niet in de ROM):** catch rate 75, EXP 152, EV Attack 2, Medium Fast, Water 1/Amorphous, 20 cycli, 50% vrouwelijk.
- **Verdedigend (uit `types_info.h`):** Ground ×4; Water, Steel en Psychic ×2; resisteert Normal, Flying, Fire, Bug, Fairy en Cosmic, Poison ×¼.
- **Voorstellen ronde 1 (Claude, 22 dec; keuze open):**
  - Stats: A 75/115/125/75/95/15 (500; bewust hoger dan het origineel, want hij evolueert niet en moet de hele game mee kunnen), B 60/100/115/55/90/15 (435, zelfde totaal als het origineel, zoals bij alle officiële vormen). Allebei een heel trage, fysieke muur die terugslaat.
  - Abilities: A nieuwe ability **Contact Mine** / Solid Rock. Contact Mine: de eerste tegenstander die hem met een contactmove raakt verliest 1/3 van zijn max HP; één keer per keer dat hij het veld op komt, na wisselen staat de mijn weer scherp. Solid Rock dempt de Ground ×4. B Aftermath / Solid Rock (bestaande abilities; Aftermath ontploft pas als hij KO gaat). Toxic Debris is niet voorgesteld: die heeft de Glimmet-lijn al, die ook Rock/Poison is.
  - Signature move: A geen (de ability is al eigen; Explosion en Self-Destruct in de learnset), B **Depth Charge** (Rock, fysiek, 100, 100%, 10 PP, priority −3): hij gaat op scherp staan en slaat laat in de beurt toe; wie hem voor die tijd met contact raakt wordt zwaar vergiftigd (werkt zoals Beak Blast).
  - Categorie: A Sea Mine, B Sea Urchin (zoals het origineel).
  - Maten: 0,5 m / 15,0 kg (origineel 0,3 m / 1,0 kg; steen is zwaarder).
  - Advies: overal A.
- **Gekozen (Jordi, 22 dec, letterlijk):** "480 bst, contact mine en toxic debris. Lore mag jij doen, verder A". In de ROM en de battle sim: stats **70/110/120/75/90/15** (480, verdeling Claude: A naar rato), **Contact Mine** (nieuw) / Toxic Debris (deelt hij dus met de Glimmet-lijn), geen signature move, Sea Mine, 0,5 m / 15,0 kg, technische velden van het origineel.
- **Contact Mine, precies:** het eerste contact dat schade doet kost de aanvaller 1/3 van zijn max HP, ook als Pincurchin daarbij KO gaat; bij een move met meer klappen één keer; Magic Guard en Protective Pads beschermen; na wisselen weer scherp. Test: `test/battle/grounded/fu_contact_mine.c`.
- **Lore (Claude, 22 dec, op verzoek van Jordi):** zijn lijf is begroeid met vulkanisch gesteente van de zeebodem. Hij ligt doodstil tussen de rotsen en graast langzaam algen van de steen, ook die op zijn eigen stekels groeien. De drie hoorns op zijn lijf voelen druk: raakt iets er een aan, dan barst hij los en liggen zijn giftige stekels over de hele zeebodem. Daarna trekt hij zich terug tot de hoorns weer op scherp staan. Kwaadaardig is hij niet, hij wil alleen niet aangeraakt worden.
- **Pokédex (Claude):** "Volcanic rock has grown over its body. / If anything touches one of its horns, it / bursts, scattering its toxic spines over / the seafloor."
- **Learnset (Claude; in de ROM):** 1 Poison Sting, Harden · 5 Water Gun · 10 Rock Throw · 15 Fury Attack · 18 Spikes · 22 Smack Down · 26 Pin Missile · 30 Recover · 33 Self-Destruct · 35 Curse · 40 Barb Barrage (dubbel op vergiftigde doelen) · 45 Poison Jab · 50 Stone Edge · 55 Acupressure · 60 Explosion. Geen Toxic Spikes, dat is dubbelop met Toxic Debris.
- **TM's (idem):** Toxic, Hidden Power, Protect, Rain Dance, Scald, Hyper Beam, Earthquake, Return, Double Team, Sludge Bomb, Sandstorm, Stealth Rock, Facade, Secret Power, Rest, Acid Rain, Rock Tomb, Poison Jab, Substitute, Hex, Stone Edge, Power Gem, Rock Smash, Surf, Dive.
- **Egg moves (idem):** Memento, Sucker Punch (van het origineel), Destiny Bond, Baneful Bunker.
- **Akkoord (Jordi, 22 dec, letterlijk):** "Akkoord, Pincurchin is compleet". **Helemaal compleet.**
