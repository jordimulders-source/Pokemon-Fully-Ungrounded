> **Naam: Dustly** (vastgelegd; enige naamlijst: `docs/concept/NAMEN.md`; gebruik altijd deze naam)

# Dustly (SPEC)
Eerste fase van de convergente Gastly-lijn: Dustly → Hauntflare → Gengas. Cosmic/Poison (Jordi, 15 nov: "cosmic/poison is goed"). Hauntflare en Gengas zijn af (`../hauntflare/af/`, `../gengas/af/`).

## Jordi letterlijk
- 13 nov: "Ik wil Gastly een buitenaardse gaswolk maken die dan logisch evolueert van een andere vorm haunter en gengar gebaseerd op verschijnselen die in de ruimte plaatsvinden. Het moet echt convergent zijn he."
- 15 nov: naam "Dustly" (definitief); "Tijd om Dustly te gaan maken"

## Basis
- Verschijnsel: Bok-globule (lijn in `POKEMON.md`: "Bok-globule → protoster met jets → bruine dwerg"): een donkere, dichte, ronde wolk van gas en stof waarin sterren ontstaan; op foto's een zwarte bol in gloeiend roze waterstofgas. Bekende voorbeelden: Thackeray's globules (IC 2944), alleen goed te zien vanaf het zuidelijk halfrond.

## Ontwerp: voorstellen Claude (open, wacht op Jordi)
1. Gezicht: ogen en grijns exact Gastly (zoals Gengar bij Gengas en Haunter bij Hauntflare).
2. Lijf: de bol = de globule: donker zwart-bruin stof (Gastly's zwarte bal, maar stof).
3. Gas eromheen: Gastly's paarse gaswolk wordt het gloeiende roze-rode waterstofgas om de globule, in de roze tint van Hauntflare.
4. Vorm (convergent): A = rond zoals Gastly; B = komeetglobule (druppelvorm met een korte staart van stof weg van het licht, voorloper van Hauntflares staart).
5. Lichte rand aan één kant van de bol (waar een nabije ster hem belicht, *bright rim*): ja/nee.
6. Pose: zwevend, driekwart naar links (zoals Hauntflare en Gengas).
- 15 nov (Jordi): "is het echt een bol of gewoon een gaswolk? In gen 1 was gastly puur een gaswolk namelijk". Antwoord Claude: een gaswolk; rond en ondoorzichtig doordat hij zo dicht is, met een donkere kern en rafelige randen, vaak onregelmatig van vorm. Geen harde bol.
- 15 nov (Jordi): "ja een wolk, rondachtig zoals gen 1, schrijf de prompt maar". Prompt r1: `gemini/PROMPT_r1.md`.
- 15 nov, Gemini r1 (`gemini/r1_a.png`): "dit is nog teveel gastly".
- 15 nov (Jordi): "alleen de ogen en de mond hoeven te blijven". Prompt r2: `gemini/PROMPT_r2.md`.
- 15 nov, Gemini r2 (`gemini/r2_a.png`): "het mag nog wel meer afwijken, dit is nog steeds net gastly". Prompt r3: `gemini/PROMPT_r3.md`.
- 15 nov, Gemini r3 (`gemini/r3_a.png`): "kijk beter, alleen ik weet niet of ik fan van de kleuren ben". Naast de lijn: `gemini/lijn_r3.png`.
- 15 nov (Jordi): "hij hoeft niet per se dus een bol te zijn, een wolk of gaswolk is het leukste".
- 15 nov (Jordi, over r3): "nee hij zit niet te dicht bij hauntflare, ik vind dat roestbruin niet mooi en idd te massief". Kleur echt (Claude): binnen bijna zwart/donker bruingrijs, smalle roze-rode lichtrand (soms oranje/goud) aan de kant van een ster; roestbruin is de nepkleur van infraroodfoto's.
- 15 nov (Jordi): "nieuwe prompt idd" (op kleur A + lossere wolk). Prompt r4: `gemini/PROMPT_r4.md`.
- 15 nov, Gemini r4 (`gemini/r4_a.png`): "zucht" (weer Gastly's bal). Prompt r5 zonder bijlage en zonder het woord Gastly: `gemini/PROMPT_r5.md`.
- 15 nov, Gemini r5 (`gemini/r5_a.png`, zonder bijlage): "het is weer precies gastly". Prompt r6 met r3 als bijlage: `gemini/PROMPT_r6.md`.
- 15 nov, Gemini r6 (`gemini/r6_a.png`): "hiermee beginnen en dan de kleuren leuker maken bij het maken van de sprite? dus minder zwart". → model = r6_a.
- Referentie voor de prompt: `referenties/gastly_gen3_8x.png`.

## Opdracht sprite (15 nov)
Jordi letterlijk: "hiermee beginnen en dan de kleuren leuker maken bij het maken van de sprite? dus minder zwart" · "kleurrijker"
- Model: `gemini/r6_a.png`. Vorm, gezicht, bulten, slierten en schaduw overnemen (SPRITE_KERN "MODEL OVERNEMEN"), niets hertekenen.
- Kleur: minder zwart, kleurrijker (Jordi). Welke kleuren zei Jordi niet: de maker levert eerst de trouwe sprite en daarop 3 kleurvarianten (voorstel Claude) voor Jordi om te kiezen.
- Maat: fase 1; Gastly Gen 3 = 48×42 px, 1190 px.
- 15 nov (Jordi, na uitleg Claude dat A het best bij de Bok-globule past): "ga voor A" → variant A (stoffig mauve-roze/rozebruin, schaduw diep pruim, lichtrand roze-oranje).
- 15 nov (Jordi, over r2): "de mond ben je ook teveel zelf aan het tekenen" → r3: mondzone = kale modelreductie (oorzaak: Claude's r2-opdracht schreef tandmaat en lijndikte voor).
- 15 nov (Jordi, over r4): "nog niet goed, te blurry" → r5: drie varianten scherper (vlakken / contrast / lijn), zonder tekenen, gezicht en silhouet diff 0.
- 15 nov (Jordi, na r5 V1–V3): "kijk ook naar belijning, schaduw en kleur van de echte gastly" → r6: studie Gastly Gen 3, aanpak toegepast op palet A.
- 15 nov (Jordi): "r6b, maar de lichtrand iets feller" → r7 (alleen palet lichtrand).
- r7: lichtrand feller; eindkeuring 6 px → r8. 15 nov (Jordi): "akkoord, commit en push naar main" → **af:** `af/dustly.png` (+ `_8x`, `eindkeuring.md`), op het overzichtsvel.
