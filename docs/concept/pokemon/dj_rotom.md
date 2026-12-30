# DJ Rotom

Soorten: DJ Rotom

## DJ Rotom (Rotom-vorm; Electric/Steel)
- **Al besloten (22 okt–20 dec, `sprites/dj_rotom/SPEC.md`):** de boombox-vorm uit *Pokémon Pokopia*, extra Rotom-vorm naast de bestaande; Electric/Steel ("de speakerkast van metaal"); "hij hoort te zweven" (Jordi, 5 nov); eigen cry (remix van de Rotom-cry).
- **Uitgangspunt in de repo (HP/Atk/Def/SpA/SpD/Spe):** alle vijf apparaatvormen 50/65/107/105/107/86 (520), alleen Levitate, Plasma, 0,3 m / 0,3 kg, en dezelfde learnset als gewone Rotom. Vormwissel met een Key Item (Microwave Oven, Lawn Mower enz., ₽3000); de vorm leert dan zijn eigen move (Overheat, Hydro Pump, Blizzard, Air Slash, Leaf Storm).
- **Technische velden (Claude, gelijk aan de andere vormen; nog niet in de ROM):** catch rate 45, EXP 182, EV Speed 1 / Sp. Atk 1, Medium Fast, genderloos (dus geen egg moves), Amorphous, 20 cycli, `enemyMonElevation` 6 (staat nu op 0, dus hij zweeft nog niet).
- **Verdedigend (uit `types_info.h`):** ×4 van Cosmic, ×2 van Fire en Fighting; Ground zou ×4 zijn, maar Levitate maakt hem immuun; immuun voor Poison; Flying en Steel ×¼; Normal, Rock, Bug, Grass, Electric, Psychic, Ice, Dragon en Fairy ×½.
- **Voorstellen ronde 1 (Claude, 22 dec; keuze open, advies overal A):**
  - Stats: A gelijk aan de andere vormen, 50/65/107/105/107/86 (520); B trager en harder, 60/55/107/120/107/71 (520).
  - Abilities: A Levitate / Punk Rock (geluidsmoves ×1,3, halve schade van geluid; zonder Levitate is Ground wel ×4); B alleen Levitate, zoals de andere vormen.
  - Eigen move (geleerd bij de vormwissel): A nieuwe move **Bass Drop** (Steel, special, 90, 100%, 10 PP, sound, beide tegenstanders; er is nog geen Steel-aanval met geluid); B Flash Cannon (bestaat al).
  - Vormwissel: A nieuw Key Item **Boombox** (₽3000, werkt zoals de andere apparaten); B te vinden in de wereld, op een feest.
  - Categorie: A Plasma (zoals alle Rotoms), B Stereo.
  - Maten: 0,3 m / 0,3 kg, zoals alle Rotoms.
  - Learnset: A die van Rotom met twee wissels: lv 35 Metal Sound (was Hex), lv 50 Overdrive (was Discharge); B precies die van Rotom.
  - TM's: alles wat Rotom kan, plus Flash Cannon en Snarl.
  - Lore en Pokédex (geen woorden van Jordi): A "Rotom slipped into a boombox and refuses / to leave. When it turns up the bass, the / whole street starts dancing, whether it / wants to or not." B "It takes no requests. It reads the mood / of the crowd, picks the next song itself / and sulks if anyone touches its volume / knob."
- **Gekozen (Jordi, 22 dec, letterlijk):** "Zoals de andere Rotom, qua ability en geen signature move. Flash Cannon". In de ROM en de battle sim: alleen Levitate, Flash Cannon als move van de vormwissel, en de rest gelijk aan de andere vormen: 50/65/107/105/107/86 (520), Plasma, 0,3 m / 0,3 kg, en precies de learnset en TM's van Rotom. Bass Drop en Punk Rock vervallen.
- **Boombox (Claude):** nieuw Key Item (`ITEM_BOOMBOX`, ₽3000, eigen icoon); nog eens gebruiken maakt er weer gewone Rotom van. DJ Rotom zweeft nu (`enemyMonElevation` 6) en heeft zijn eigen cry (`CRY_ROTOM_DJ`).
- **Pokédextekst (Jordi, 22 dec, letterlijk):** "Pokedex A, want hij wil zeker requests."
- **Jukebox (Jordi, 22 dec):** DJ Rotom heeft een eigen scherm in het startmenu, `PRESENTATIE.md` → Jukebox.
- **Open:** verkoopplek van de Boombox (en de andere apparaten) zodra de gebieden er zijn.

## Eerdere besluiten en losse aantekeningen

- **Rotom-boombox** (Jordi, 22 okt): de boombox-versie van Rotom uit *Pokémon Pokopia* mag erin, als extra Rotom-vorm naast de bestaande. Hij past bij het muziekthema: de straten en feesten (reggaeton, salsa, de bende met reggaeton-thema's). **Type: Electric/Steel** (Jordi, 22 okt; de speakerkast van metaal). **Af (Jordi, 20 nov):** DJ Rotom (`sprites/dj_rotom/af/`). Moves nog vastleggen; referentie: `docs/concept/sprites/dj_rotom/`.
