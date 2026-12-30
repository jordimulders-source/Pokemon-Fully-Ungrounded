# Een soort in de game zetten: taakverdeling en uitgangspunten

Letterlijk verplaatst uit `TODO.md` (30 dec); alle 137 soorten zijn inmiddels compleet (`docs/stand/POKEMON.md`). Dit geldt als werkwijze voor elke volgende soort.

## Soorten in de game zetten: taakverdeling (Jordi, 20 dec)
Overzicht van alles wat een soort nodig heeft; per punt wie het doet.
- **Claude zelf:** soortnummers (`SPECIES_*`, National Dex na Pecharunt, `species_enabled.h`); evoluties in de code (ook bij de bestaande soort voor de 14 Evolutions of existing Pokémon); catch rate, EXP-opbrengst, EV-opbrengst, groeisnelheid, vriendschap ("gebaseerd op andere pokemon"); egg groups, broedtijd en dergelijke; front, frame 2, rug, icoon en cry in de ROM; plaatsing in gevecht (hoogte/zweven) en Pokédex-schaal (volgt uit de lengte).
- **In overleg:** base stats ("ik geef een soort idee en jij doet een goed voorstel en dan kijken we of het zo klopt"); abilities per Pokémon, misschien nieuwe; moves (level-up, TM/tutor, egg moves; "doen we allemaal samen"), misschien nieuwe; evolutiemethode en level per evolutie (samen); man/vrouw-verhouding ("bepalen we zelf").
- **Pokédex** (categorie, lengte, gewicht, dex-tekst, volgorde): Claude doet een voorstel na de bespreking, in de dialoog; soms komt Jordi eerst met een idee, soms vraagt hij erom.
- **Werkwijze (Jordi, 20 dec, op de vraag of eerst alle soorten de ROM in gaan: "dat kan ook op zich hoor"; "prima"):** eerst alle soorten technisch in de ROM (graphics, cry, nummers, Pokédex) met tijdelijke waarden gemarkeerd `// VOORLOPIG`; daarna stats, abilities en moves samen met de hele dex in beeld; evoluties zodra een hele lijn erin zit. **Alle 137 soorten staan erin** (v0.0.1328, generator `tools/grounded/fu_soorten.py`; overzicht en open punten `docs/concept/SOORTEN_IN_ROM.md`). **Volgende: stats, abilities, moves, Pokédex en evoluties bespreken.**
- **Kleurvarianten** (6 skins per soort, `variant_palettes.h`) hebben de nieuwe soorten nog niet; hoort niet bij de taakverdeling hierboven: later voorleggen.
- **Later / niet nu:** regel voor welke vorm (regionaal of origineel) je tegenkomt ("nog niet belangrijk"); overworld-sprites ("komt later"; zonder sprite krijgt een soort de vervangsprite van de expansion).
- **Shiny's gekozen** (20 dec, `graphics_proef/shiny/af/`). **Voetafdrukken af** (20 dec, `graphics_proef/voetafdruk/af/`). Gevechtspositie berekend (`graphics_proef/positie/`).
- Hitmonchan (regional) is puur Ice (Jordi, 20 dec).
- **Regional forms (Jordi, 22 dec: "noteer dit alvast voor de pokemon die er nog aan komen"):** begin elke vorm vanuit het patroon van de officiële regional forms (`docs/lessen/TRAINERS.md` → Regional forms). Silicobra (regional) → Salticonda is af; daarna de rest van "Regional forms / convergent" in `NAMEN.md`.
- **Uitgangspunten stats/abilities/moves (Jordi, 20 dec):**
  - Elke Pokémon een nut, "voor de hele game het liefst, maar sommige pokemon zullen eerder pieken. Bij evolutions gebeurt dit geleidelijk, maar bijv Zapacha zal niet heel de game even sterk blijven. Desondanks moeten we het wel zo maken dat als je die vet vindt dat je die wel gewoon mee kan nemen naar de pokemon league, beetje zoals Emolga in gen 5".
  - Machtsniveau: "Kijken we per soort, maar ze moeten zeker niet slechter worden dan wat er nu is".
  - Eerst de nieuwe soorten. "Luvdisc hebben we al een niche gegeven. Delibird expres een evolutie bijv".
  - "voorlopig geen hidden abilities, heb nog geen goede methode bedacht hoe dat een leuke mechanic kan zijn" (kern-ability dus in slot 1 of 2).
  - Signature moves/abilities: "ik zal zeker suggesties doen, maar jouw suggesties zijn ook altijd welkom, al zal ik lang niet alles willen".
  - Movepools: "vergelijkbaar met de Hoenn mons in Ungrounded. Baseer TM compability op de huidige TM loadout in Ungrounded". TM's zelf komen later.
  - **TM95 Dragon Rush pas later in de game uitdelen** (Jordi, 21 dec: "we zorgen gewoon voor een latere distributie van dragon rush"): Dunsparce evolueert zodra hij die move kent (zelf op lv 35), dus de TM niet vóór dat punt.
  - Cosmic-moves: "kunnen we nu nog gaan doen vooraf" (`docs/concept/COSMIC.md`).
