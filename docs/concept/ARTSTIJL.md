# De artstijl van Fully Ungrounded

**Jordi, letterlijk (28 dec):** "het moet echt 1 geheel zijn, een artstijl die we blijven tweaken en bijwerken, maar wel voor de hele game hetzelfde blijft".

Dit is de enige bron voor de stijl van de hele game. Verandert de stijl, dan eerst hier en daarna overal. Regels tussen aanhalingstekens zijn van Jordi; **gemeten** = zo is het nu in de game; **voorstel** = van Claude, nog niet door Jordi bevestigd.

| Punt | Regel | Herkomst |
|---|---|---|
| Pixels | Alles op hetzelfde pixelraster: 1 pixel in de tekening = 1 pixel op het scherm. Niets half geschaald, geen halfdoorzichtige randpixels. | gemeten: klopt in alle vijf gymzalen |
| Kijkhoek | Schuin van boven, zoals Emerald: bovenkant én voorkant te zien. "Die jij maakt zijn echt volledig front aanzicht en normaal ietsje meer van bovenaf" | Jordi, 22 dec |
| Volume | Elk ding heeft een lichte bovenkant, een donkerder voorkant en een schaduw op de grond. Niet "tekeningen", wel "3d sprites" | Jordi, 27 dec |
| Buitenlijn | 1 pixel. Op kaarten een donkere, gekleurde lijn in plaats van zwart, in de tint van het materiaal (hout `412031`, rode kei `52294a`, spar `18394a`). | gemeten: buitenkaarten, helderheid rond 50 van 255 |
| Zwart | Voorwerpen op kaarten: geen puur zwarte omlijning (figuren mogen het deels wel). Op Pokémon- en trainersprites wel zwart aan de schaduwkant (`SPRITE_KERN.md`). | voorstel, naar wat er nu staat |
| Licht | Van linksboven, overal. | bestaande keuropdracht en icoonregels |
| Kleurtonen | Per materiaal 3 tot 4 tinten; schaduwtinten verschuiven van kleur, niet alleen donkerder. "effen vlakken gewoon nooit goed" (over iconen) | Jordi, 17 dec; tinten: voorstel |
| Vormen | Geen kale kegels, bollen of rechthoeken: "pure driehoeken aan zand" | Jordi, 27 dec |
| Netheid | "dus geen vlekjes"; voorwerpen mogen elkaar "niet onnodig overlappen" | Jordi, 26 en 27 dec |
| Vulling | "wij gaan meer versieren en vol zetten", maar een kamer niet "erg druk", "logischer, netter" | Jordi, 25 en 27 dec |
| Eén game | "alle gebouwen moeten overduidelijk uit dezelfde game komen qua artstijl" | Jordi, 22 dec |
| Vaste onderdelen | Wat overal terugkomt heeft één vorm en maat; alleen de kleur of het embleem wisselt. "de zuilen zijn telkens anders getekend". In gymzalen: zuil, podium en mat alleen uit `tools/concept/kaarten/gymdelen.py`. | Jordi, 30 dec (zuilen); de rest voorstel |
| Rotswand en padrand | Hoekige platen en een vloeiende padrand, zoals op alle kaarten in de game (keuze A). | Jordi, 30 dec ("denk ik allemaal A") |
| Hoog gras | Keuze A, "het gras moet zo min mogelijk hoekerig lijken indien mogelijk": verspringende pollen met een rafelige rand (`pol()` in `sielo.py`). | Jordi, 30 dec |
| Huizen | Schuin ingesnoerde muur, vol dak en de vorm ertussenin mogen alle drie: "Ze kunnen alle drie wel netjes zijn, maar ook minder netjes". Netheid telt, niet de vorm; de schuine muur "beperkt wel het type huis". | Jordi, 30 dec |
| Binnenruimtes | Interieur ronde 3 is de stijl voor huizen, Centers en winkels ("Ja, maak de rest"). | Jordi, 28 dec |
| Schermen | Donker met gekleurde knoppen, het dunne font | Jordi, 22 dec (`PRESENTATIE.md`) |
| Schermen, kleuren | Achtergrond `212139` met schuine baan `212942`, vak `181829` met rand `4a5273`, balk en letterschaduw `080818`, randen 1 px. | gemeten: alle eigen schermen behalve de jukebox |

Meten: `tools/grounded/stijlmeting.py`. Kaarten in beeld: `tools/concept/kaarten/keurbeelden.py`. Uitvoeriger per onderdeel: `docs/lessen/KAARTEN.md`, `SPRITE_KERN.md`, `ICOON_WERKWIJZE.md`, `docs/concept/kaarten/gyms/zalen/INRICHTING.md`.
