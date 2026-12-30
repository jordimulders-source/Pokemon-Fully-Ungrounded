# Ronde 6: de hele regio als beta-wereld (22 dec)

Jordi: "bouw verder", "een hele beta wereld bouwen is niks mis mee", "dat maakt het daarna makkelijker om dingen aan te passen en te verbeteren en een voorstelling te krijgen van hoe de wereld qua schaal en idee eruit ziet". **Zit in de ROM.** Eén beeld van alles op schaal: `wereld.png`.

## Wat er is
54 plekken (10 uit ronde 5 en 44 nieuwe), 63 verbindingen. Elke plek van regiokaart v5 bestaat. Nieuw: 78 bewoonde huizen, Centers en winkels, 53 trainers, 133 items, wilde Pokémon en gesprekken. De route-levels volgen het hoofdpad van de regiokaart.

## Vrij rondlopen
Bijna alles staat open, ook wat later in het verhaal komt; te sterke Pokémon zijn de enige rem. Uitzonderingen: zonder starter kom je La Caltura (Startstad) niet uit; Poncho Pass (Hoge pas) en Liana Drop (Jungle-afdaling) gaan vanaf La Caltura en Helado Heights (Sneeuwbergen) pas open als je er van de andere kant bent geweest. In het debugmenu (Utilities → Zone warp) kun je overal heen.

## Van Claude, dus alles mag anders
De indeling van elke plek, tussenroutes (woestijnroute, meerroute, spoorroute, kustpad, watervalroute, strandroute, rivierroute, inkapad), de plek van de dungeons met * op de regiokaart, teksten, trainers, items, levels, wilde Pokémon en muziek.

## Nog plaatshouder
- Gyms, League, fabriek en Temple of Change (Psychic tempel) zijn op slot (deur met tekst). Verhaal, legendaries en Huacasa (Silent Ruins (Verlaten ruïnes)) nog niet.
- Alle gebieden zijn snelle schetsen; de binnenkant van gebouwen is Emerald; de fly-kaart is nog die van Hoenn.
- Losse steigerstukjes bij Alto Bay (Hoog meer), Gnometopia (Fairy wereld) en Blackout Bog (Onweersmoeras).
- **Trainernummers zijn op** (alle vrije nummers t/m 1199 zijn gebruikt): voor meer trainers eerst oude Hoenn-trainers opruimen (stap 8).

## Iets aanpassen
| Wat | Waar |
|---|---|
| Vorm van een plek | `tools/concept/kaarten/wereld.py` (één blokje per plek; `wereld.py <map> <plek>` maakt een snelle schets), bouwstenen in `bouwer.py` |
| Teksten, trainers, items, wilde Pokémon, verbindingen | `tools/grounded/maptools/sielo_regio.py` (nieuwe plekken), `sielo_inhoud.py` (ronde 5) |
| In de ROM zetten | `spel.py <map> [plek ...]` → `sielo_wereld.py <map>` → `debug_zone_warps.py` → `make` |
| Controleren | `rondreis.py` (loopt elke uitgang en deur heen en terug), `looptest.py`; `overzicht.py` maakt `wereld.png` |

Getest in de emulator: 209 overgangen heen en terug zonder fouten, de poorten, een trainergevecht, een wild gevecht en de boot.

## Feedback Jordi (22 dec, letterlijk)
- "nee nog niet. Ik zie al wat algemne dingen die beter kunnen, er is weinig variatie in kleur, het is veel bruin en groen, bijna elke map is vierkant, de huizen zijn overal ongeveer hetzelfde verdeeld, de kaarten zijn vrij plat, de grotten zijn te klein (1 gang telkens) en er is nog veel te weinig een metroidvania gevoel, er zijn vgm ook geen lange avontuurlijke routes, het wolkgebied lijkt niet echt op wolken, inkapad en league zijn saai en voelen niet als een echte klim, werk aan de winkel nog"
- "er zijn ook geen water routes, ook geen onderwater routes, nog een dive spots en diving dingen, plus ik mis nog ruimte gebieden"
- "ik mis ook een enorme waterval"
- "en veel van de omgevingen zijn aan de saaie kant, daar kunnen we juist nu creatiever mee werken nu we niet aan de vaste tilesets vast zitten"

Vervolg: `../proto7/README.md`.
