# Icoon Pecklith (terreurvogel fase 1) (17 dec, gesprek 9)
- Route: front als model (ICOON_WERKWIJZE §0 nr. 28/32). Model = `terreurvogel/fase1/af/terreurvogel_fase1.png`.
- Onmisbare kenmerken (SPEC/front): terreurvogelkuiken: grote okerstenen haaksnavel, lichtbruin gezicht, bruin lijf met witte buik, oranje voeten; Pidgeot-oog (geel met pupil).
- Gezichtstabel: oog `donker` [29,26,32,30] (Pidgeot-icoon: het oog wordt 1 donkere pixel); geen mond.
- Wegvallen: niets bewust.
- Rondes (configs `m<n>.json`, alle rasterfasen in `m<n>/`):
  - m1 pal5: lijf 6/14 (78,48,44 van 15 naar 14, §0 nr. 14), gezicht/snavel 7/6, buik 3, voeten 13/10, oog geel 9
- Keurder 17 dec: kandidaat m1 f10 (7), f01 en f11 (6,5); f00 oog donkere streep (5,5). Advies: snavel/rug grijs 14. Rapport: `icoon_pijplijn/keurder_gesprek9_17dec.md`. Vel: `icoon_pijplijn/vel_gesprek9_alle_rondes_17dec.png`.
- m3 = m1 met oog `pupil` [29,26,32,29] (gele iris + zwarte pupil, Pidgeot-oog uit het model); na Jordi 17 dec: "Terroraxe 2.3, mainglass 2.4 zijn de enige met goede ogen" (§0 nr. 39).
- Keurder m3: kandidaat f01/f10/f11 (7), pupil los met geel/wit ernaast (KEUZE.txt zegt WEG, per pixel klopt het); f00 pupil in de wenkbrauwlijn (5,5). Vel: `icoon_pijplijn/vel_gesprek9_alle_rondes_17dec_b.png`.
- Jordi 17 dec: "pecklith linksboven" -> m1 f00 in af/.

---
Oudere pogingen (vervallen routes, naslag):

# Terreurvogel fase 1-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal5** (`.iconPalIndex = 5`). Kleur: pal5; lijf 6,7,8→6, 5,2,4→14, 1,11→15; gezicht 14,9→7, buik 10→3; snavel 3→1; poten 12→10, 13→13; oog 15→9.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: oog 1-op-1: [26,29,3,3] (geel met zwarte pupil); geen pixelfixes. Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 auto, r2 bruin (gekozen), r3 lijf 6→14 (grijs: fout), r4 gezicht grijs, r5 buik tan (geen contrast).
- Check: 12/17 OK (volledig in `check_af.txt`). NEE met reden: binnenlijnen hoog: veel donkere veerlijnen in de front.
- Eigen cijfer: 6.
