# Sfeerbeeld bij het eerste bezoek (30 dec)
- **Jordi (letterlijk):** "Misschien de eerste keer als je op een nieuwe locatie komt dat je snel naar een ander scherm switcht waar je een soort sfeerbeeld te zien krijgt?"; "ja en ik twijfel of we dat dan kort animeren, dus dat je bijv een rivier ziet stromen of dat we een kort filmpje maken wat iets avontuurlijker is".
- **Keuze van Jordi (30 dec):** "Ja B is echt super tof", "En alleen voor de grote plekken", "de rest zoals A". Dus: een filmpje (B) bij de grote plekken, een bewegend beeld (A) bij de rest. **Open:** welke plekken "groot" zijn.
- **In de ROM:** het filmpje van La Caltura; opname uit de emulator, overdag en 's nachts: `B_in_de_game.mp4`. De andere plekken nog niet.
- **Proeven:** `A_bewegend_beeld.mp4` (3,6 s) en `B_filmpje.mp4` (5,4 s), gemonteerd. De `eerste_versie`-films zijn van vóór de blinde keuring.
- **Regels in de game (keuze Claude):** één keer per plek, ook als je uit een huis komt; A, B of START slaat over; de plaatsnaam staat in het beeld en de grote band blijft dan weg; kleuren van het uur van de dag; de muziek van de stad begint al tijdens het filmpje. In een donkere grot (Flash) gebeurt er niets.
- Het filmpje volgt de schets van de kloofstad (`kaarten/lacaltura/`); de kaart in de ROM is nog de beta-versie. Boven de rivier hangt in het filmpje nog een klein kabeltje; op de kaartschets is de onderste goederenlijn sinds v.0.0.2243 weg.

## Techniek
- `src/fu_arrival.c` (`HasFilm` bepaalt waar een filmpje is), data in `graphics/arrival/` en `src/data/fu_arrival_caltura.h`, gemaakt met `python3 tools/concept/sfeer_rom.py`. Tekening: `tools/concept/sfeerbeeld.py`; proeffilms: `python3 tools/concept/sfeerfilm.py A|B <uitmap> [loop.npy]`.
- Volgorde: wolkenveeg over de oude kaart, filmpje, wolkenveeg, kaart laden, wolken trekken weg. Dezelfde veeg is voor elke plek te gebruiken.
- Lagen: land, kabel (per beeldlijn verschoven), berg, lucht; wolken, cabine en letters zijn sprites (hooguit 117 van de 128). 776 van de 1024 tegels.
