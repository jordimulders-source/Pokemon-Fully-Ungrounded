# Gengas-icoon (ICOON_WERKWIJZE, 16 dec; vervangt de oude route 2-notities hieronder)
- Route `rond`, model = front met de cyaan achtergrond transparant (`icoon/model/gengas_transparant.png`); front staat al in driekwart.
- Kenmerken: wijnrode bol met Gengar-oren, brede witte grijns, rode ogen met pupil, zwevende grijze rotsen.
- Gezichtstabel: ogen `pupil` [11,33,16,38] en [24,31,32,38]; grijns = open mond, geen vak.
- m1 pal0 (zelfde lijn als Hauntflare). Fasen oy1 passen niet in 32 px.

# Icoon Gengas (route 2, batch C)

- **Status:** NIET af, beste poging in `kandidaat/` (onder de lat van 6); eigen cijfer 5,5.
- **Palet:** pal2. Wijnrood bestaat niet in de paletten: 5/6→magenta 13, 7→12, 3/2→14; ogen 9/10→rood 10; tanden 3; rotsen 13→1, 14→2, 12→14. `.iconPalIndex = 2`.
- **Factor:** exacte 2x, dan schrappen met één factor in beide richtingen (doelhoogte uit de fronthoogte), fase [0.5, 0.5]. Frame 2: zweef.
- **Ogen:** geen ogenblok.
- **Pixelfixes:** geen handmatige.
- **Check:** 12/17. Niet af: het magenta valt negatief op naast de donkere wijnrode front; vraagt een paletkeuze van Jordi (magenta 13 of grijs 14 als lijf).
- **Rondes:** r2 schrappen, r3 2→14 (geen zwarte binnenstrepen), r4 exacte 2x (ronder) = kandidaat.
- Config: `config.json` (bouwen: `icoon_proefrit/batch_c_bouw.sh gengas/icoon <naam>`).

## Werkwijze (batch C, 28 nov)
Route 2: `icoon_proefrit/route2.py` + eigen naloop `icoon_proefrit/batch_c_naloop.py` (via `batch_c_bouw.sh <icoonmap> <naam>`): omlijning dicht ook voor donkere tinten (index 14) aan de buitenrand, frame 2 opnieuw, en optioneel een deel (kop) apart schrappen en als geheel plaatsen. Niets getekend; geen handmatige pixelfixes (alle ingrepen automatisch: los weg, spikkel, omlijning dicht, oog 1-op-1).
Check-NEE die bij alle route 2-iconen terugkomt: "omlijning boven donkerder dan onder" (overal index 15, zoals Shuppetto/Pincurchin), "frame 2 10-50% anders" (frame 2 = alleen schuiven, zoals de goedgekeurde voorbeelden), hoekig/rond (komt uit het schrappen, niets rond getekend).
