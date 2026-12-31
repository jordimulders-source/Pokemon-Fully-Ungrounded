# Dorpen en steden met een eigen vorm (31 dec)
Jordi: "alle steden zijn vierkant, dat moet niet, dat is in andere pokemon games ook niet altijd", "Maak de proef", "elke plek moet echt tof en uniek voelen". Elf plaatsen staan in de ROM (Jordi, 31 dec: "prima, houd de rest maar zo"). De vormen zijn ideeën van Claude. Overzicht: `overzicht.png`; per plaats oud naast nieuw in de losse beelden.

| Plaats | Vorm | Beeld |
|---|---|---|
| San Picante | drie kamers in een kronkelende kloof, huizen op richels | `woestijndorp.png` |
| Terrazul | zes terrassen die verspringen tegen een kloofwand | `kloofdorp.png` |
| Astrazonas | open plekken in het oerwoud, met paden verbonden als een sterrenbeeld; de gym op de hoogste plek | `diepejungle.png` |
| Rio de Saudade | halvemaanbaai met golvende boulevard en ronde rotsen in zee | `strandstad.png` |
| Puerto Siesta | landtong die om de haven heen krult, met de boot aan de steiger | `haven.png` |
| Último Puerto | kaap die smaller wordt en uitloopt in een lange steiger | `vissersdorp.png` |
| Chocolago | dorp op de landbrug tussen twee meren | `meren.png` |
| Malbeca | lang, laag wijndal met ranken langs de rivier | `wijnvallei.png` |
| Buenas Tazas | ronde koffieheuvel in de mist; van boven een kopje met een oor | `koffiedorp.png` |
| Alto Bay | huizen op rieteilanden met vlonders, de verzonken stad zichtbaar onder water | `hoogmeer.png` |
| Machu Pikachu | smalle bergkam boven de mist, zes terrassen omhoog naar de tempel | `league.png` |

**Deze houden hun vorm** (Jordi, 31 dec: "prima, houd de rest maar zo"): Las Ruincas, Salterra, Aguarriba en Helado Heights (met de hand getekend, stijl uit `proto3/`), Copa Cabaña, Islas Curiosas, Malos Aires en Mercanoa. La Caltura en Switi Moksi City hebben nieuwere ontwerpen.

Maken: `tools/concept/kaarten/dorpvorm.py` (gereedschap, San Picante, Terrazul) en `dorpen2.py` (de andere negen). Los tekenen: `python3 dorpvorm.py <uit.png> <plek>`. Naar de ROM: `spel.py`, `sielo_wereld.py`. `dorpen_r1.png` = ronde 1 (27 dec).
