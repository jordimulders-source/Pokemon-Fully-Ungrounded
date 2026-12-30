# Ledinaut

Soorten: Ledinaut

## Ledinaut (evolutie van Ledian, ruimtesuperheld; Bug/Normal → Bug/Normal → Bug/Cosmic)
- **Al besloten (27 nov, `sprites/ledinaut/SPEC.md`; Jordi, letterlijk):** "Bug/cosmic, zelfde inspiratie maar een superheld die door de ruimte kan vliegen"; "ja, maar dan nog meer superheld"; "derde fase"; "het mag echt nog meer space robot". Signature Hero Dive (Cosmic, fysiek, contact, 100/100, 10 PP, gaat als eerste als het doelwit onder 1/3 HP zit; Jordi, 20 dec, `COSMIC.md`), in de code met animatie.
- **Technische velden (Claude, 21 dec):** Fast, egg group Bug, 50% vrouwelijk en 15 cycli zoals Ledyba/Ledian; catch rate 45, EXP 250 (tussen Leavanny 225 en Volcarona 275), kleur rood. In de ROM.
- **Ledian in de repo:** 55/105/50/35/110/100 (HP/Atk/Def/SpA/SpD/Spe, 455), Iron Fist / Technician, evolueert zelf op lv 20 uit Ledyba, 1,4 m / 35,6 kg.
- **Bug/Cosmic verdedigend (uit `types_info.h`):** zwak voor Rock (×4), Flying, Poison en Psychic; immuun voor Fairy; resisteert Fighting, Ground, Steel, Water en Grass.
- **Voorstellen ronde 1 (Claude, 21 dec; keuze open):**
  - Categorie A "Superhero", B "Star Hero".
  - Abilities A Iron Fist / Technician (zoals Ledian; Comet Punch is Cosmic en krijgt dan STAB), B Iron Fist / Justified (Attack +1 als hij door Dark geraakt wordt), C Iron Fist / nieuwe ability (werknaam Last Hope: Attack +1 als hij binnenkomt nadat een teamgenoot is uitgeschakeld). Hero Dive is geen vuistmove, dus Iron Fist versterkt hem niet. Advies: C.
  - Stats (HP/Atk/Def/SpA/SpD/Spe, alle 530) A 75/130/65/40/110/110 (snelle fysieke aanvaller, in het verlengde van Ledian), B 65/120/60/40/110/135 (sneller, slaat minder hard), C 95/125/85/40/110/75 (steviger, trager). Advies: A.
  - Evolutie A lv 38, B lv 38 's nachts (Ledian gebruikt sterrenlicht als energie), C level-up terwijl hij Comet Punch kent (Ledian leert die nu pas op lv 58; die zou dan naar ±lv 38 gaan). Hero Dive bij de evolutie. Advies: A.
  - Maten: 1,7 m / 52,0 kg.
- **Lore (Jordi, 22 dec, letterlijk):** "Ledinaut is de ultieme hero onder de Ledyba en Ledian. Zodanig veel gevlogen en geholpen dat die op meerdere planeten bekend is. Als die door de lucht vliegt lijkt het net een shooting star".
- **Voorstel Pokédex (Claude, 22 dec; open):** "The ultimate hero among Ledyba and / Ledian. It has helped so many that several / planets know it. In flight, it looks just / like a shooting star."
- **Voorstel learnset (Claude, 22 dec; open; Ledians moves op hetzelfde level, nieuw vet):** 0 **Hero Dive** · 1 **Hero Dive, Shooting Star, Helping Hand, U-turn**, Fire Punch, Ice Punch, Thunder Punch, Tackle, Supersonic, Swift · 5 Supersonic · 8 Swift · 12 Light Screen, Reflect, Safeguard · 15 Mach Punch · 20 Roost · 24 Struggle Bug · 29 Baton Pass · 30 Pollen Haze · 33 Agility · 38 Bug Buzz · **40 Lunge** · 42 Air Slash · **44 Meteor Mash** · 47 Double-Edge · 52 Drain Punch · **55 Tailwind** · 58 Comet Punch · **64 Supernova**.
- **Voorstel TM's (Claude, 22 dec; open):** alles van Ledian, plus Bulk Up, Close Combat, X-Scissor en Fly. Egg moves lopen via Ledyba.
- **Gekozen (Jordi, 22 dec):** op alle punten het advies overgenomen (knop "Jouw advies overnemen"). In de ROM en de battle sim: categorie Superhero; Iron Fist / **Last Hope** (nieuwe ability); 75/130/65/40/110/110 (HP/Atk/Def/SpA/SpD/Spe, 530), EV Attack 3; Ledian → Ledinaut lv 38; 1,7 m / 52,0 kg; Pokédex, learnset en TM's zoals voorgesteld.
- **Last Hope, uitwerking (Claude):** Attack +1 als hij binnenkomt in de beurt waarin een teamgenoot is uitgeschakeld of de beurt erna (zelfde teller als Retaliate); later niet meer. Test `test/battle/grounded/fu_last_hope.c`.
- **Helemaal compleet** (geen `// VOORLOPIG`).
