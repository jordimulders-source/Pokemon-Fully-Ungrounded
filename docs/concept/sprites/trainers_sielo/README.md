# Trainers van Sielo (gestart 22 dec)
Bestaande Emerald-trainerklassen krijgen een uiterlijk dat bij Sielo past. Route: Gemini maakt het model met de oude sprite als bijlage, Claude zet het om (zelf tekenen is afgekeurd, zie `../trainers_proef/`).

| Klasse | Stand | Map |
|---|---|---|
| Hiker | r1 in de ROM (22 dec), oordeel Jordi volgt | `hiker/` |

## Recept (bewezen op de Hiker, 22 dec)
1. Bijlagen: de oude front op 12x en de drie stilstaande overworldframes op 16x, wit erachter. Prompt met KEEP / CHANGE / GRAPHICS / AVOID (`hiker/PROMPTS.md`). Gemini leverde meteen een zuiver raster: front precies 64×64, overworld 14×21 per aanzicht.
2. `python3 omzet.py <naam>` (repo-root): neemt elke modelpixel over, voegt kleuren samen tot 15, maakt de zes loopframes (bovenlijf 1 px lager, een voet omhoog) en een overworldversie in de kleuren van de front. Per trainer invullen: `REPARATIE`, `OP`, `FRONTKLEUR`, en de plek van de vakken in de overworldplaat.
3. In de ROM: `graphics/trainers/front_pics/<naam>.png`, `graphics/object_events/pics/people/<naam>.png`, eigen palettag (`OBJ_EVENT_PAL_TAG_HIKER` als voorbeeld, 4 plekken).
4. Testen op een kaart met zo'n trainer: aanlopen, gevecht en (als die er is) de klasse-intro; die gebruikt vanzelf de nieuwe front.
