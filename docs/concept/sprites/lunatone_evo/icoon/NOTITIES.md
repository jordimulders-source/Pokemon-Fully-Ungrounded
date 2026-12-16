# Lunacrim-icoon (bloedmaan)

## m1 (16 dec, ICOON_WERKWIJZE; vervangt alles hieronder)
- Route: `front`, model = `lunatone_evo/af/bloedmaan.png`.
- Onmisbare kenmerken (SPEC): bloedrode maan in driekwart met puntige neus links; één groot rood oog met zwarte ring en pupil; donkere rechterkant; losse brokken eromheen.
- Gezichtstabel: één oog, gekleurd oog (iris met ring) → `meest` [30,24,37,34]. Geen mond.
- Palet pal0: lijf rood 6 met licht 11 (Jordi batch H: rechterkant rood i.p.v. zwart; `geen_lijn` 88,32,34 zodat de donkere kant niet lijn wordt), iris roze 10/11 (rood oog valt anders weg in het rode lijf), lijn 15.

## m2–m3 (16 dec)
- Keurder ronde 1: 5/10, vlekken: schaduwtint 60,22,28 stond op 15 → m2: 60,22,28 → 6. m3: `fase_vast` [0,0] (oog met ring, iris en pupil; keurder). Keurder ronde 2: 6/10, kandidaat (krap; spikkelig omdat de barsten de lijntint delen).

## m4–m6 (16 dec)
- Jordi: "Lunacrim beetje meer schaduw" (§0 nr. 18). m4 (182,86,76 → 11) maakte hem lichter, geen schaduw. m5: donkere kant 88,32,34 → 14 (de schaduwkant van het model, die in pal0 geen donkerder rood heeft). m6 = m5 + m4 (te veel licht). Keurder ronde 4: m5 5/10 (grijs in het rood, tegen "rechterkant rood i.p.v. zwart"); m4 is volgens de keurder de schaduw binnen het rood (licht linksboven groter). Beide op het vel, Jordi kiest.

## Oud (route 2, batch C; naslag)

- **Status:** NIET af, beste poging in `kandidaat/` (onder de lat van 6); eigen cijfer 5.
- **Palet:** pal0. Lijf 4/5→6, licht 7→11, schaduw 3→14; oog 9→roze 10, 10→11, rand 8→15. `.iconPalIndex = 0`.
- **Factor:** schrappen met één factor in beide richtingen (doelhoogte uit de fronthoogte), fase [0.5, 0.5]. Frame 2: zweef.
- **Ogen:** oog 1-op-1 [26,31,4,6].
- **Pixelfixes:** geen handmatige.
- **Check:** 10/17. Niet af: geen palet heeft rood oog én rood lijf; roze iris wijkt af in kleurtoon (regel: oog houdt zijn kleurtoon), schaduwkant wordt grijs.
- **Rondes:** r2 pal5 (te grijs), r3 pal0, r4 oog [27,32,3,4] onleesbaar (iris = lijfkleur), r5 roze iris = kandidaat; r6 pal2 (bruin, geen bloedmaan) afgewezen.
- Config: `config.json` (bouwen: `icoon_proefrit/batch_c_bouw.sh lunatone_evo/icoon <naam>`).

## Werkwijze (batch C, 28 nov)
Route 2: `icoon_proefrit/route2.py` + eigen naloop `icoon_proefrit/batch_c_naloop.py` (via `batch_c_bouw.sh <icoonmap> <naam>`): omlijning dicht ook voor donkere tinten (index 14) aan de buitenrand, frame 2 opnieuw, en optioneel een deel (kop) apart schrappen en als geheel plaatsen. Niets getekend; geen handmatige pixelfixes (alle ingrepen automatisch: los weg, spikkel, omlijning dicht, oog 1-op-1).
Check-NEE die bij alle route 2-iconen terugkomt: "omlijning boven donkerder dan onder" (overal index 15, zoals Shuppetto/Pincurchin), "frame 2 10-50% anders" (frame 2 = alleen schuiven, zoals de goedgekeurde voorbeelden), hoekig/rond (komt uit het schrappen, niets rond getekend).
