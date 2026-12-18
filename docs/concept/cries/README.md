# Cries van eigen soorten

Gemaakt met `tools/grounded/fu_cries.py` (synthese: stem uit harmonischen onder klinkerformanten + gevormde ruis, korte galm). Formaat zoals de latere-gen-cries in de expansion: 8-bit mono 13379 Hz. Nog niet in de ROM (de soorten zitten er nog niet in; komt bij "naam en data").

## Gnome-lijn (`gnome/`, 18 dec, ronde 1)
Jordi (letterlijk): "Gnomini een korte cry beetje lijkend op Makuhita, maar meer alsof het een latere gen pokemon is, wel beetje kabouter achtig maar geen hoge stem. Beetje houah geluid." · "Gnomad wordt iets zwaarder en iets langer." · "Gnometrotter wordt echt een huhuhheyho net iets zwaarder. En dan rock versie beetje geblokkeld steen geluid erachter. Grass geritsel van bladeren en ijs een beetje krakend ijs"

| Soort | Bestand | Wat |
|---|---|---|
| Gnomini | `gnomini.wav` (0,7 s) | "houah": h → oe → a, toon ±205 Hz, gegrom |
| Gnomad | `gnomad.wav` (0,9 s) | zelfde, ±165 Hz, langer, lage laag eronder |
| Gnometrotter (Rock) | `gnometrotter_rock.wav` (1,6 s) | "hu-hu-hhey-ho" ±140 Hz + hobbelig steengeklop |
| Gnometrotter (Grass) | `gnometrotter_grass.wav` | idem + bladgeritsel |
| Gnometrotter (Ice) | `gnometrotter_ice.wav` | idem + ijsgeknisper, lage kreun, ijstinkels |

Aanpassen: toonhoogte/lengte in `main()` en `gnome_voice()`/`heyho()`; mengverhouding van de laag is het derde argument van `finish()`.
