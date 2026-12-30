---
paths:
  - "data/**/*.inc"
  - "data/text/**"
  - "src/strings.c"
  - "src/data/trainers.party"
  - "docs/concept/VERHAAL.md"
  - "tools/grounded/maptools/sielo_inhoud.py"
---
# Vaste regels: Teksten, dialogen, humor en toon

Letterlijk uit Jordi's afspraken; geef ze mee aan agents die aan dit onderwerp werken. Stand: `docs/stand/`.

- **Het verhaal komt van Jordi (30 dec: "wil het geen ai gegenereerd verhaal laten worden"; "suggesties ernaast mogen wel hoor, maar de basis liever niet"):** Claude bedenkt de basis van het verhaal niet. Suggesties ernaast mogen, herkenbaar als suggestie van Claude. Jordi wil de verhaallijn "zelf eerst helder hebben" voordat hij met Claude overlegt: tot die tijd niet zelf over de verhaallijn beginnen.
- **Geen namen in caps (Jordi, 25 dec: "ik zie dat alle namen caps zijn, daar is pokemon ook mee gestopt, laten wij dat ook niet doen in deze game, maar dan met Bleb Florp en hun namen juist als uitzondering"):** trainers, klassen, plaatsen, Pokémon, items en termen gewoon met een hoofdletter ("Fisherman Evaristo", "San Picante", "Pokémon"); alleen BLEB FLORP, KLUNP, FLOYL, SLUNK en OOUMP altijd in caps. Geschreeuw in dialogen mag in caps blijven. Na nieuwe teksten: `python3 tools/grounded/namen_hoofdletters.py` (eerst `--proef -v`).
- **Toon (Jordi, 22 okt):** het verhaal van Fully Ungrounded is **serieuzer** dan Ungrounded (dat was 100% humor). Humor mag, maar is geen gimmick meer: droog en op zijn plek (NPC's, zijpaden), niet in elke regel en niet ten koste van het hoofdverhaal. Niet zwart-wit, mag filosofisch zijn, nooit edgelord. Show, don't tell: via personen en situaties, niet via uitleg of preken. **Niet overdrijven (Jordi, 19 nov):** "je hoeft de serieuzere toon niet zo te benadrukken, ungrounded is gewoon humor alom en fully ungrounded wordt gewoon net als normale pokemon games". Bestaande Ungrounded-teksten die meekomen niet "netjes maken"; wel tekstregels afbreken zodat ze passen (`\n`, `\l`, `\p`).
- **Grap-trainers blijven een grap:** extreem lage levels op sterke Pokémon zijn bewust (bijv. Ivan's Gyarados lv 3, Lyle's Scizor/Yanmega lv 6). Ze moeten schrikken, niet onverslaanbaar zijn. Alleen **vroeg in de game** (Jordi, 6 okt: "die Gyarados zo laag aan het begin is omdat die anders niet te verslaan is"); laat in de game is een laag level tijdverspilling: daar krijgen grap-trainers een echt team.
- **Intro kort houden:** geen truck-intro, geen tv-scène. Mom houdt haar humoristische standaardtekst; healen, PokéNav-registratie en post-game-dialoog werken wel.
- **Mail en Magikarp-levels** niet aanpassen.
- **Humor herhaalt niet:** de "X: YES."-grap is op (Jordi, 9 okt); varieer grappen en check met grep of een vorm al vaak voorkomt.

## Dialogen (Dialoogstudio)
- Jordi's Dialoogstudio: https://claude.ai/artifact/LP3qyGyvhaj6p5GS32Gjxz. Werkwijze ('verwerk de dialogen', import/export): `docs/lessen/NAASLAG.md` (onderaan). Na de Hoenn-opruiming verwijst hij naar verdwenen labels; niet automatisch bijwerken.
