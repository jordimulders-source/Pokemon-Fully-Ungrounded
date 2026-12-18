# Battle! Trainer (Fully Ungrounded): onderzoek en plan

Opdracht (Jordi, 18 dec): "Tijd voor de eerste reguliere trainer battle theme van de nieuwe game. Doe research naar
kenmerken van battle themes over de jaren heen in alle pokemon games. We doen licht pan Latino invloeden qua
instrumentatie, maar echt heel licht, omdat we het hele continent afgaan. Het moet een nummer zijn waar je na 100en
keren nog niet genoeg van krijgt, dus geen irritante geluiden erin. Stel vragen als dingen onduidelijk zijn"

## 1. Gemeten in de repo (vanilla-MIDI's, `scratchpad/ana.py`)
| Nummer | Tempo | Intro vóór de loop | Loop | Bas (aanslagen/tel) | Melodie (aanslagen/tel) |
|---|---|---|---|---|---|
| Emerald trainer (`mus_vs_trainer`) | 198 bpm | 40 tellen (10 maten, ±12 s) | 256 tellen = 64 maten (±78 s) | 2,0 (doorlopende 8en) | 0,67 |
| Emerald wild / gym / rival | 196 bpm | 40–44 tellen | 128–208 tellen | 2,0 | 0,6–0,7 |
| FRLG trainer (`mus_rg_vs_trainer`) | 172 bpm | 56 tellen | 236 tellen (±82 s) | 1,8 | 0,8–1,0 |
| FRLG wild / gym | 182–186 bpm | 8–40 tellen | 96–168 tellen | ±2 | ±1 |

- Alle vanilla-gevechtsnummers draaien rond **C** (majeur/mixolydisch) met **C# = bII** als kleur (Emerald-trainer:
  toonklassen C G F D Bb E C# D#). Die verlaagde tweede trap geeft het dreigende, Frygische randje.
- **Melodie in lange noten boven een bas in doorlopende 8en.** De melodie heeft maar ±0,7 aanslag per tel bij 198 bpm:
  zingbaar, in halve tijd, terwijl bas en drums het tempo dragen. Dat is de belangrijkste reden dat het niet gaat
  vervelen: het oor volgt een rustige lijn, de energie zit eronder.
- Eén loop van 64 maten (±80 s): lang genoeg dat een gemiddeld gevecht (1–3 min) maar 1–2 keer rondgaat.

## 2. Kenmerken door de generaties heen (algemene kennis, niet per nummer nagemeten)
- **Gen 1–2 (Kanto, Johto):** 4 kanalen. Sprintende chromatische aanloop (dalende loop van 16en, door C en G omlijnd),
  daarna een heldhaftige hook en een bas die in octaven springt. Johto: meer syncopen, de bas is bijna een tweede melodie.
- **Gen 3 (Hoenn):** synth-koper en strijkers in GBA-klank, paukenslagen op de accenten, unisono-stoten in de intro,
  bII- en bVI–bVII–I-wendingen. Snel (±196–198 bpm).
- **Gen 4 (Sinnoh):** piano-ostinato en koper; strakke, bijna techno-achtige bas; heel herkenbare intro.
- **Gen 5 (Unova):** rock: ritmegitaren, drumkit op de voorgrond, snelle loopjes; intro's met een dramatische 'drop'.
- **Gen 6 (Kalos):** orkestraal met elektrische gitaar; iets minder druk, meer groove.
- **Gen 7 (Alola):** **regionale kleur, licht toegepast**: houtpercussie en tropische tinten onder een gewoon
  Pokémon-gevechtsnummer. Precedent voor wat wij willen.
- **Gen 8 (Galar):** rock/elektronisch; de gymthema's met publieksgezang als regionale knipoog.
- **Gen 9 (Paldea, Spanje-geïnspireerd):** Spaanse gitaar, handgeklap en trompet als kleur in een verder klassiek
  gevechtsnummer. Het dichtstbijzijnde precedent: Iberisch/Latijns, maar het blijft Pokémon.

**Vaste bouwstenen in alle generaties:**
1. **Intro als aanloop** (1–14 maten): chromatische of unisono-loop, stoten op de maat, in sync met de transitie; daarna
   meteen de hook. Het intro speelt één keer, de loop eindeloos.
2. **Hook van 2–4 maten**, gesequenced (herhaald op een andere trap), vraag-en-antwoord tussen lead en koper/tweede stem.
3. **Contrastdeel (B)**: rustiger, langere noten, vaak in de parallel- of relatieve toonsoort; daarna een opbouw (bridge)
   terug naar A. Zonder B gaat een gevechtsnummer zeuren.
4. **Doorlopende motoriek**: bas in 8en, arpeggio's of ostinato op een PSG-kanaal, snare op 2 en 4.
5. **Modale kleur**: majeur met bII, bVI en bVII, chromatische doorgangen; nooit zuiver vrolijk of zuiver duister.
6. **Naadloze loop**: geen slotgevoel aan het eind van de loop; de laatste maat stuwt terug naar het begin.

## 3. Waarom je er na honderden gevechten nog niet genoeg van hebt (eisen voor ons nummer)
- De hook zit in de **melodie, niet in een klankje**. Geen gimmickgeluid dat elke maat terugkomt.
- **Geen schelle of fluitende klanken als constante**: geen apito (fluitje), cuíca, schelle blokgolf-lead op hoog
  volume, geen hoge aangehouden tonen. Meten: aandeel energie > 4 kHz per partij (zie `tools/grounded/MUZIEK.md`).
- Melodie in halve tijd boven stuwende bas (zie §1); dynamiek per sectie.
- **Variatie bij herhaling**: de tweede keer A krijgt een tegenmelodie of ander instrument, niet exact hetzelfde.
- Loop van ±64 maten (±75–80 s) met een echt B-deel.
- Geen 2-maatse riff die langer dan 8 maten ongewijzigd doorgaat.

## 4. Pan-Latijnse invloed, echt heel licht (voorstel)
- **Tresillo (3-3-2)** in bas en stoten: het gedeelde ritme van cumbia, salsa, samba, reggaeton én al veel
  Pokémon-gevechtsnummers. Het is de natuurlijke brug: hoorbaar Latijns zonder 'genre'.
- **Percussielaag onder de gewone drumkit**: conga/bongó-patroon en shaker (PSG-ruis), claves heel spaarzaam.
- **Charango of cuatro als ritmische kleur** (korte rasgueo-slagen op de offbeats), niet als lead.
- **Kopersteken in salsa-stijl** (trompet/trombone, al in de `fu`-set) als antwoord op de hook.
- Geen lead op quena of zampoña (Jordi, 23 okt: "niet elk nummer moet een fluitje de melodie laten spelen"; en ze
  klonken vals). Hoogstens een korte kleur in het B-deel.
- Instrumenten uit de gedeelde set `fu` (`tools/grounded/fu_samples.py`); ontbreekt er een, dan daar toevoegen.

## 5. Antwoorden van Jordi (18 dec)
- Latijnse kleur: "Soort van up tempo salsa ritme is tof. Beetje zoals Mario kart heeft gedaan in Dry Bones Burnout,
  indien je dat kan inzien". (Claude kan audio niet beluisteren en de MarioWiki-pagina was vanuit de sessie niet
  bereikbaar; bekend is alleen dat de intro bongó's, accordeon en piano heeft. Niet ingevuld.)
- Lead: synth-koper. Sfeer: heldhaftig-dreigend. Aanpak: 2–3 korte schetsen, Jordi kiest er één.

## 6. Schetsronde 1 (`tools/grounded/fu_trainer_battle.py`, songs 624–626)
Synth-koper = trompet + PSG-blokgolf (Emerald-envelope), in de herhaling de hoorn erbij. Salsa: tumbao-bas, piano-
montuno, conga-tumbao, clave 2-3, campana, shaker op PSG-ruis. Elk: 2 maten intro + A (8) + A' (8) + B (8), ±30 s loop.
| Schets | Toonsoort | Tempo | Kenmerk |
|---|---|---|---|
| A (624) | D-mineur + bII (Eb) | 192 | Pokémon-drums (kick/snare backbeat) mét salsapercussie; hook in tresillo-ritme (3+3+2); B op strijkers + bongó |
| B (625) | A-mineur + bII (Bb) | 188 | puurder salsa (geen backbeat); vraag-antwoord lead/trombone-stoten; B = mambo-riff (trombone + hoorn, dan trompet) |
| C (626) | F-majeur/mixolydisch + bII (Gb) | 196 | klassiek Gen 3: bas in 8en + PSG-arpeggio's in A; B = salsa-break (montuno, conga's, clave), dan strijkers |
- Vanilla-instrumenten toegevoegd aan de `fu`-set (geen extra ROM-ruimte): 4/6 PSG (Emerald-gevecht), 47 pauken,
  48 strijkers, 60 hoorn.
