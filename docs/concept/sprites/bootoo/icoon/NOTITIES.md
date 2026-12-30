# Bootoo-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal3** (`.iconPalIndex = 3`). Kleur: wit/grijs lijf: front 8,7→3, 6→2, 5,4→1, 3→14; marineblauw gezicht 10,11→4, 12→5, 9→15.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: oog: geen 1-op-1-blok (het zwarte oog is 6 px breed en komt via het schrappen als 4×4 zwart mee); pixelfix (14,10)→1: de lichte glansvlek linksboven in het zwarte oog van de front, anders verdwijnt de pupilglans. Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 automatisch (crème werd geel 11), r2 7→3 (te vlak wit), r3 7→2 (meer schaduw), r4 = r3 + glans.
- Check: 12/17 OK (volledig in `check_af.txt`). NEE met reden: breedte 11: de front is zelf maar 31 breed bij 64 hoog; hoekig/rond: lange rechte flanken van de rechtopstaande vogel (front idem); frame 2 laag: route2-frame 2 (alles 1 px omlaag), geldt voor de hele batch.
- Eigen cijfer: 6.

## 17 dec: front als model (§0 nr. 33–34), stap 1
- Route: front `bootoo/af/bootoo.png` (wachtrij: kijkhoek rechtop; front eerst, §2/§0 nr. 33). Oude route2-poging hierboven is vervallen.
- Onmisbaar (SPEC): grote ronde kop met enorm zwart kraaloog; blauwpaarse vlek opzij van de kop; licht grijswit lijf met gespikkeld schorspatroon; rechtop, peervormig, lange vleugels/staart omlaag.
- Gezichtstabel: oog = zwart met donkergrijze glans (52,50,70), vak [29,4,38,13] `glans`; snavel/bekspleet als zwarte lijn onder het oog, vak [28,13,36,17] `donker` (laatste).
- Valt weg: pootjes op de tak (onderaan), snorveertjes.
- Palet: m1 pal2 (paarse ladder 5/11/4 voor de gezichtsvlek), m2 pal3 (blauwe ladder 6/5/4). Lijf in beide 3/2/1/14 (crème 226 = wit 3, 194/158 = 2, 126 = 1, 94 = 14).
- Keurder (17 dec): kandidaten m1 f01 (beste, oog met glans), m1 f00, m2 f00, m2 f01; m1 (paars) dichter bij het model dan m2. Icoon is 32 hoog (front 64 hoog, vaste 2×), wachtrij zegt 25 ±3; valt niet negatief op.
- 17 dec: **af** = m1 f01 (Jordi (17 dec, op rondes_bootoo_lanymph_17dec.png): "Bootoo 2e bovenste rij, lanymph eerste onderste rij, pupoodle m3 f10, purrpillar links".), in `icoon/af/`.
