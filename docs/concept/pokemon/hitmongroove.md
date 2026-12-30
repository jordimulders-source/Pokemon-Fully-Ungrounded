# Hitmongroove

Soorten: Hitmongroove

## Hitmongroove (evolutie van Hitmontop, capoeira; Fighting/Ground) — helemaal compleet
- **Al besloten (5–7 nov, `IDEEEN.md` → Hitmontop-evolutie, `sprites/hitmongroove/SPEC.md`; Jordi, letterlijk):** gewone evolutie van Hitmontop, geen regional form: "zijn japanse naam is zelfs capoeira gebaseerd, dus we gaan hem alleen evolven". Hoorn: "een veel kleiner onderdeel, niet meer functioneel, want de evolutie is zo goed geworden met handen en voeten dat het niet meer nodig is". Type: "dark vind ik niet passen. Ik denk ground het beste omdat die telkens aan de grond zit".
- **Technische velden (Claude, 21 dec, naar Hitmontop):** catch rate 45, EXP 182, Medium Fast, 25 cycli, alleen mannelijk en egg group Human-Like (allebei zoals Hitmontop), kleur bruin. In de ROM.
- **Voorstellen (Claude, 21 dec; keuze open; stats HP/Atk/Def/SpA/SpD/Spe):**
  - Categorie: A "Capoeira", B "Rhythm".
  - Stats (Hitmontop 50/95/95/35/110/70 = 455): A 65/115/105/35/110/90 (520, stevig allround), B 60/130/80/35/90/125 (520, snelle aanvaller).
  - Evolutie: A na 20× Rapid Spin gebruiken (Hitmontop leert die op lv 16), B lv 38.
  - Maten: 1,7 m / 62,0 kg (Hitmontop 1,4 m / 48,0 kg).
- **Let op:** Hitmontop leert Triple Kick nu alleen bij de evolutie uit Tyrogue, en Tyrogue staat uit de ROM; zonder aanpassing krijgt hij die move niet via level-up.
- **Gekozen (Jordi, 21 dec, letterlijk):** "Hitmongroove wil ik een ability geven die een +1 stat boost geeft bij elke sound move, ik denk +1 speed, erg leuk in double battles naast iemand die hyper voice doet ofzo, die kan je rhythmic noemen, signature move meer suggesties". In de ROM (`ABILITY_RHYTHMIC` = 343, "Sound moves raise Speed."): werkt bij elke sound move op het veld, ook die van hemzelf en van tegenstanders, ook als die mist of op Protect stuit; niet als de move niet uitgevoerd wordt. Het voorstel Ginga vervalt.
- **Meer voorstellen signature move (Claude, 21 dec; keuze open, A Roda Kick en B Armada; **Batucada gekozen**):**
  - D **Batucada** (Ground, fysiek, 75, 100%, 10 PP, sound): raakt beide tegenstanders; door Rhythmic elke keer Speed +1.
  - E **Call and Response** (Fighting, fysiek, 70, 100%, 10 PP): krijgt prioriteit +1 als de vorige move op het veld een sound move was.
  - F **Breakbeat** (Ground, fysiek, 40, 100%, 10 PP): +20 kracht per Speed-verhoging, dus tot 160.
  - G **Esquiva** (Fighting, status, prioriteit +4, sound): beschermt zoals Protect; door Rhythmic ook Speed +1.
  - H **Berimbau** (Normal, status, sound, 10 PP): hijzelf en zijn partner krijgen Attack +1 en Sp. Atk +1.
- **Gekozen (Jordi, 21 dec, letterlijk):** "nee rhythmic is de enige ability, batucada goed, bouw animatie". Rhythmic staat alleen in slot 1. Signature move **Batucada** in de ROM (`MOVE_BATUCADA`: Ground, fysiek, 75, 100%, 10 PP, sound, raakt beide tegenstanders, gaat door Substitute zoals andere sound moves). Eigen animatie r1: drie trommels spelen een sambaritme, het veld kleurt mee, muzieknoten vliegen naar de tegenstanders, bij de slotslag barst de grond onder hen open; GIF's in `docs/concept/moves/batucada/r1/`.
- **Lore (Jordi, 21 dec, letterlijk):** "Lore is dat Hitmongroove op bepaalde plekken van de wereld zodanig in de muziek zijn op gegaan dat de martial arts op een 2e plek zijn gekomen van het ritme en de muziek. Er zijn Hitmongroove gezien die 8 maanden op rij non stop aan het dansen waren".
- **Positie (Jordi, 21 dec):** "de hitmongroove sprite moet ietsje lager zitten". Rug 5 px lager (`backPicYOffset` in `fu_data.json`, gaat voor `positie.tsv`); de front staat al onderaan het platform en is niet gewijzigd.
- **Voorstellen na de lore (Claude, 21 dec; keuze open):**
  - Pokédex A "In certain parts of the world, it got so / absorbed in music that martial arts now / come second to rhythm."; B "Rhythm and music come first, martial / arts second. Some have been seen / dancing nonstop for eight months.".
  - Categorie: voorkeur nu B "Rhythm".
  - Evolutie C: Hitmontop levelt op een plek met muziek ("op bepaalde plekken van de wereld"); kan pas als die gebieden er zijn.
  - Learnset: 0 en 1 Batucada; 1 Teeter Dance, Triple Kick, Tackle, Feint, Helping Hand, Focus Energy, Fake Out; 4 Quick Attack; 8 Gyro Ball; 12 Detect; 16 Rapid Spin; 21 Wide Guard, Quick Guard; 24 Sucker Punch; 28 Agility; 32 Dig; 36 Close Combat; 40 Counter; 44 Endeavor (tot hier gelijk aan Hitmontop); 48 Encore; 52 Drill Run; 56 Swords Dance; 60 Uproar; 64 Victory Dance.
- **Gekozen (Jordi, 21 dec, letterlijk):** "batcuada goed, B, B, level 42 en A". Animatie Batucada r1 goedgekeurd. In de ROM: Pokédex B, categorie Rhythm, evolutie van Hitmontop op lv 42, stats 65/115/105/35/110/90 (520, EV Attack 2).
- **TM's (Claude, 21 dec; akkoord):** Toxic, Hidden Power, Sunny Day, Rain Dance, Sandstorm, Protect, Return, Double Team, Facade, Secret Power, Rest, Sleep Talk, Swagger, Substitute, Hyper Beam, Double-Edge, Seismic Toss, Bulk Up, Swords Dance, Brick Break, Drain Punch, Close Combat, Rolling Thunder, Focus Blast, Fake Out, Knock Off, Earthquake, High Horsepower, Dig, Rock Tomb, Stone Edge, Strength, Rock Smash.
- **Compleet (Jordi, 22 dec: "Ja", op maten, learnset, TM's en Triple Kick):** 1,7 m / 62,0 kg; learnset zoals hierboven, plus Triple Kick op lv 20 (Hitmontop leert hem nu ook op lv 20). Egg moves lopen via Hitmontop. Geen `// VOORLOPIG` meer.

## Eerdere besluiten en losse aantekeningen

- **Hitmontop: géén regional form, wel een nieuwe evolutie (capoeira), naam Hitmongroove** (Jordi, 7 nov) (Jordi, 5 nov: "zijn japanse naam is zelfs capoeira gebaseerd, dus we gaan hem alleen evolven"; Japans *Kapoerer*). De gewone Hitmontop blijft zoals hij is; hij krijgt een eigen, Braziliaans geïnspireerde evolutie die nog meer capoeira wordt. Hitmontop draait al op zijn kop (*pião de cabeça*), capoeira heeft ook de *ginga*, *bananeira*, *armada*, *negativa* en *meia lua*. **Zonder de rest van de Tyrogue-lijn.** Eerst alleen het ontwerp (Jordi, 5 nov: "ik wil puur naar design kijken, de rest komt daarna"). Richtingen in `IDEEEN.md` (5 nov): A mestre met berimbau (bananeira), B Besouro-kever (armada), C malandro (negativa). **Pose:** eenarmige handstand met V-split; **type Fighting/Ground** (Jordi 5 nov: "omdat die telkens aan de grond zit"; Dark past niet); ontwerp in `docs/concept/sprites/hitmongroove/SPEC.md`.
