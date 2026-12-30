# Impyre-icoon (route 2, batch B, 28 nov)

Oud (route2, vervallen): `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal5** (`.iconPalIndex = 5`). Kleur: pal5; zwart lijf 1,2,5,9→15, 3→14, 4,15→1; vuur 7→13, 8→9, 6,12,14→10; broek 10,11→6; oogwit 13→3.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: ogen 1-op-1: [32,16,2,3] en [32,24,2,5]; pixelfix (19,21)→15: staartlijn verbindt de losse staartvlam weer met de staart (1 px dunne staart viel weg). Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 auto (pal3), r2 pal5, r3 2× (slechter: kop vol zwart), r4 = r2 + staartfix.
- Check: 15/17 OK (volledig in `check_af.txt`). NEE met reden: frame 2: route2-standaard.
- Eigen cijfer: 6.

## Front als model (gesprek 5, 17 dec)
- Route: front als model (ICOON_WERKWIJZE §0 nr. 28, 32, 34; wachtrij-route kijkhoek: rechtop, maar de front is het model). Het oude route2-icoon hierboven valt onder vervallen gereedschap.
- Onmisbare kenmerken (front/SPEC): zwart duiveltje met vlammend rood/oranje/geel haar, rode hoorntjes, lachende open mond met tong, ondeugende ogen, bruine broek, pijlstaart met vuurpunt.
- Gezichtstabel: ogen `pupil` [16,32,19,34] (links: wit 3 px + pupil 2 px) en [24,32,29,34] (rechts); open mond: geen vak (gewone reductie houdt de binnenkant). Officiële iconen met zo'n wit oog met pupil: Mankey, Sneasel (1 donkere pixel + wit ernaast) → m2/m3 `gf`.
- Wegvallen: de 1-px staartlijn mag dun blijven (de vuurpunt blijft los erbij).
- Palet: pal5 (zwart lijf + vuur rood/oranje/geel + bruine broek).
- Rondes (configs `m<n>.json`, alle fasen in `m<n>/`):
  - m1: lijf 2/1/14 + lijn 15, vuur 9/13/10, broek 7/6, oogwit 3, mond 15, tong 10; ogen pupil. Linkeroog WEG in alle fasen.
  - m2: = m1, beide ogen `gf` (reparatie ontbrekend oog).
  - m3: = m1, alleen linkeroog `gf`, rechteroog pupil.
- Keurder 17 dec: kandidaten m2 f00 (= m3 f00), m2 f01 (7), m2 f11, m3 f01; m1 en alle f10: linkeroog weg of vast in een lijn. Advies: in f00/f01 ogen iets groter dan het model, f11 het dichtst bij. Alle versies: `icoon_pijplijn/rondes_vuurduivel_17dec.png`; Jordi kiest.
- Jordi 17 dec: "Tweede icoon bovenste rij" -> m1 f01 in af/ (vervangt het oude route2-icoon).
