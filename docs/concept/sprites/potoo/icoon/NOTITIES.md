# Bootoo-icoon (route 2, batch B, 28 nov)

Af: `af/icon.png` (32×64, 2 frames, modus P, index 0 transparant), `af/icon_8x.png`, `af/icon_anim.gif`; config in `af/config.json` (`python3 docs/concept/sprites/icoon_proefrit/route2.py <config> icon`), rondes in `r*/`.
- **Palet: pal3** (`.iconPalIndex = 3`). Kleur: wit/grijs lijf: front 8,7→3, 6→2, 5,4→1, 3→14; marineblauw gezicht 10,11→4, 12→5, 9→15.
- Factor: automatisch naar de doelhoogte; zelfde factor horizontaal en verticaal.
- Ogen/fixes: oog: geen 1-op-1-blok (het zwarte oog is 6 px breed en komt via het schrappen als 4×4 zwart mee); pixelfix (14,10)→1: de lichte glansvlek linksboven in het zwarte oog van de front, anders verdwijnt de pupilglans. Verder alleen automatische ingrepen van route2 (los weg, spikkel, omlijning dicht).
- Rondes: r1 automatisch (crème werd geel 11), r2 7→3 (te vlak wit), r3 7→2 (meer schaduw), r4 = r3 + glans.
- Check: 12/17 OK (volledig in `check_af.txt`). NEE met reden: breedte 11: de front is zelf maar 31 breed bij 64 hoog; hoekig/rond: lange rechte flanken van de rechtopstaande vogel (front idem); frame 2 laag: route2-frame 2 (alles 1 px omlaag), geldt voor de hele batch.
- Eigen cijfer: 6.
