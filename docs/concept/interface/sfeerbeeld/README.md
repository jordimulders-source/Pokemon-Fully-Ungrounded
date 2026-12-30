# Sfeerbeeld bij het eerste bezoek (30 dec)
- **Jordi (letterlijk):** "Misschien de eerste keer als je op een nieuwe locatie komt dat je snel naar een ander scherm switcht waar je een soort sfeerbeeld te zien krijgt?"; "ja en ik twijfel of we dat dan kort animeren, dus dat je bijv een rivier ziet stromen of dat we een kort filmpje maken wat iets avontuurlijker is".
- **Keuze van Jordi (30 dec):** "Ja B is echt super tof", "En alleen voor de grote plekken", "de rest zoals A". Dus: een filmpje (B) bij de grote plekken, een bewegend beeld (A) bij de rest.
- **Welke plekken (Jordi, 30 dec):** "De 8 gym steden en een aantal van de belangrijkste routes en dungeons", "of degene waarvan je denkt hierbij helpt een filmpje echt", "als we geheugen hebben kan alles, maar dat zal wel niet". Lijst hieronder.
- **In de ROM:** het filmpje van La Caltura; opname uit de emulator, overdag en 's nachts: `B_in_de_game.mp4`. De andere plekken nog niet.
- **Proeven:** `A_bewegend_beeld.mp4` (3,6 s) en `B_filmpje.mp4` (5,4 s), gemonteerd. De `eerste_versie`-films zijn van vóór de blinde keuring.
- **Regels in de game (keuze Claude):** één keer per plek, ook als je uit een huis komt; A, B of START slaat over; de plaatsnaam staat in het beeld en de grote band blijft dan weg; kleuren van het uur van de dag; de muziek van de stad begint al tijdens het filmpje. In een donkere grot (Flash) gebeurt er niets.
- Het filmpje volgt de schets van de kloofstad (`kaarten/lacaltura/`); de kaart in de ROM is nog de beta-versie. Boven de rivier hangt in het filmpje nog een klein kabeltje; op de kaartschets is de onderste goederenlijn sinds v.0.0.2243 weg.

## De lijst met filmpjes (22)
Gymsteden: van Jordi. De andere dertien: keuze van Claude, op de plekken waar de reis of de onthulling zelf het mooiste moment is. De ideeën zijn voorstellen, elke film eerst als proef laten zien. Alle andere plekken krijgen een bewegend beeld (A).

| Plek | Idee | Stand |
|---|---|---|
| La Caltura | met de kabelbaan door de wolken omlaag | in de ROM |
| Salterra | laag over de oude rails de zoutvlakte op, langs de roestige locomotief, dan omhoog: het dorp van treinwagons (de trein zelf rijdt niet, dat zeggen de mensen daar) | **gepauzeerd (Jordi, 30 dec).** Eerste proef: `salterra_proef.mp4`; oordeel hieronder |
| Helado Heights, San Picante, Las Ruincas, Malos Aires, Rio de Saudade, Switi Moksi City, Astrazonas | per stad te bedenken | open |
| Nevado Pass | omhoog langs de bergwand tot je boven de wolken uitkomt | open |
| Liana Drop | van de kale hoogvlakte omlaag de jungle in | open |
| Azul Strait | laag over zee, het land verdwijnt achter je | open |
| Inti Trail | zonsopkomst boven de bergen, het pad licht op | open |
| Machu Pikachu | mist trekt weg en de League ligt er | open |
| Garganta Falls | over de rand mee naar beneden met het water | open |
| Canopia | langs een stam omhoog tot in de boomkruinen | open |
| Hormiga Fields | jij krimpt, het gras groeit boven je uit | open |
| Hielo Viejo | een stuk ijs breekt af en stort in het meer | open |
| Rusty Rails | met de mijnkar het donker in | open |
| Midnight Line | een lege trein komt aanrijden en stopt voor je | open |
| Cloud Concourse | door het wolkendek omhoog | open |
| Outer Sielo | de planeet wordt klein onder je | open |

**Salterra, oordeel Jordi (30 dec):** "salterra prima, maar houd rekening met het perspectief, dat moet dus van iets hoger zijn als je niet alle assets wil herontwerpen". Daarna: "pauzeer deze taak verder maar", "eerst wachten tot de mappen compleet en gekeurd zijn", "anders moeten we telkens aanpassen", "heb gezien dat dit leuk is en gaat werken". **Dus: pas verder als de kaart van een plek af is en door Jordi is goedgekeurd. Geldt ook voor de bewegende beelden (A).**
- Waar het gebleven is: vier camerahoogtes naast elkaar in `salterra_hoogtes.png` (bovenste rij = de eerste proef, daaronder steeds hoger). Jordi heeft ze nog niet gezien. Maken: `HOOGTE=0..3` voor `sfeer_salterra.py` (standaard 2, de derde rij; advies van Claude). Niets hiervan zit in de ROM.
- Geldt voor elk volgend filmpje met gebouwen van de kaart: de camera hangt net zo schuin boven de grond als de tekeningen.

**Ruimte (gemeten 30 dec):** het filmpje van La Caltura kost ±89 KB (daarvan 50 KB voor de cabine in alle maten). 22 filmpjes van die maat = ±1,9 MB; er is 10,46 MB vrij. Technisch zou alles een filmpje kunnen krijgen, maar de vrije ruimte is al verdeeld (`docs/concept/RUIMTEBEGROTING.md`; pot intro's en films 1,2 MB). Zuiniger tekenen (minder losse maten) dus vanaf het begin meenemen.

## Techniek
- **Salterra** (`python3 tools/concept/sfeer_salterra.py film <uitmap> [beelden per seconde]`, met `PYTHONPATH=tools/concept:tools/concept/kaarten`): gerekend zoals de GBA het kan, met een gekantelde vloer en geschaalde sprites in drie maten. De gebouwen zijn de tekeningen van de kaart zelf. Nog niet op de GBA beproefd.
- `src/fu_arrival.c` (`HasFilm` bepaalt waar een filmpje is), data in `graphics/arrival/` en `src/data/fu_arrival_caltura.h`, gemaakt met `python3 tools/concept/sfeer_rom.py`. Tekening: `tools/concept/sfeerbeeld.py`; proeffilms: `python3 tools/concept/sfeerfilm.py A|B <uitmap> [loop.npy]`.
- Volgorde: wolkenveeg over de oude kaart, filmpje, wolkenveeg, kaart laden, wolken trekken weg. Dezelfde veeg is voor elke plek te gebruiken.
- Lagen: land, kabel (per beeldlijn verschoven), berg, lucht; wolken, cabine en letters zijn sprites (hooguit 117 van de 128). 776 van de 1024 tegels.
