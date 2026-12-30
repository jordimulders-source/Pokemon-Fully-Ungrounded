# Hiker
**Jordi, letterlijk (22 dec):** "ik wil wat trainers gaan sielofyen, laten we beginnen met de hiker, doe de afbeelding van de hiker erbij, ik wil deze wat magerder, maken, actiever, en met andes poncho, plus wederom een getinte huid zoals mensen in peru/bolivia/noord argentinie/noord chili"

Rest blijft als de oude hiker: hoed met rode veer, rode halsdoek, rugzak, wandelstok, brede lach.

**Ingevuld door Claude (geen besluit van Jordi):** actief = stevige pas bergop; poncho groen (de kleur van zijn oude vest) met geweven banden in rood en geel.

Bijlagen: `bijlage_front.png` (`graphics/trainers/front_pics/hiker.png`, 12x), `bijlage_overworld.png` (3 stilstaande frames, 16x). Prompts: `PROMPTS.md`.

## Ronde 1 (22 dec): in de ROM, oordeel Jordi volgt
Overzicht `r1/vel.png`, loopje in de game `r1/loopt_in_game.gif`, oude sprites in `oud/`. Front pixel voor pixel het model; alleen gerepareerd: een ingesloten wit pixeltje, vijf huidkleurige pixels in de stok, een los grijs pixeltje. Overworld in twee kleurversies: A van Gemini (bruiner), B in de kleuren van de front.
De Hiker-intro (cape, "HO HO HO") is er sinds 23 dec uit, met alle oude klasse-intro's (Jordi).

**Vergelijking met andere trainers (`r1/vergelijking_overworld.png`):** maat en kop kloppen; A en B missen contrast (spreiding helderheid 42, anderen 57–84) en achterop lopen hoed, haar en rugzak in elkaar over. C (`overworld_c.py`): zelfde vorm, sterkere kleuren, zwart haar (spreiding 56). **C gekozen door Jordi (22 dec, "akkoord") en in de ROM.**

## Front: meer contrast (30 dec): C gekozen door Jordi, in de ROM
De front had contrast 40 (Emerald 60–77). Drie versies met dezelfde pixels, alleen andere kleuren (`kleur_b.py`, vel `r1/vel_a_b_front.png`): A zoals hij was, B met bijna zwarte rand en fellere kleuren (61), C = B met de huid van A (59). Jordi: "C, met getinte huid". Les: bij meer contrast de huidkleuren niet mee lichter maken.
