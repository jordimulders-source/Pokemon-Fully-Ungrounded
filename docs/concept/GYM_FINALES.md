# Gymfinales: de zaal gaat los bij de laatste Pokémon

**Jordi (30 dec):** "Geweldig idee ook van de laatste pokemon bij de gym leader fight", "Alleen bij leader lijkt em wel tof", "dan lijkt het me tof om zoals in street fighter 4 of andere fighting games echt de achtergrond nog wat meer laten losgaan, ipv alleen kleur".

Gewone trainers in een gym houden de rustige zaal. Bij de leader slaat de zaal om tussen zijn een-na-laatste en zijn laatste Pokémon. Kwaliteit: reeks 2 van de gevechtsachtergronden is de standaard (Jordi, 30 dec).

| Gym | Jordi (30 dec, letterlijk) | Nog open |
|---|---|---|
| Ground, Salvador | "ground dacht ik idd aan dat de zandloper barst en dat de achtergrond steeds voller loopt met zand, en idd fel daglicht" | proef af en in de ROM (30 dec), wacht op Jordi; voorstel Claude: het zand stijgt per beurt, in vier stappen |
| Ice, Nieves | "ijs barst het scherm erachter en komt er echt geweldig mooie aurora naar binnen schijnen terwijl ijskristallen rondvliegen" | zaal zelf nog niet getekend |
| Fire, Ignacio | "Vuur en vonken en ook twee beelden aan beide zijden van een te bepalen vuur pokemon die vuur beginnen te spuwen" | beelden = Arcanine (Jordi, 30 dec: "Arcanine wel tof idd"); hele beelden afgekeurd (Jordi: "de arcanine beelden zijn lelijk, ik wilde ze eigenlijk alleen de koppen en dan hangend aan de zijkanten van het scherm"); koppen nu van Jordi uit Gemini, rustige versie gekozen (Jordi: "rustige is net wat minder out of place denk ik idd, het vuur spuwen mag vlammen zijn, en dan een pauze en dan weer vlammen en dan een korte pauze") |
| Dragon, Amara | "Ja een drakenbeeld dat de hele fight dormant is komt tot leven en begint dragon pulse achtige substantie te schieten, of dragonbreath, wat vetter is, plus er spat lava en water op aan beide kanten" | draak = Hydreigon (Jordi, 30 dec: "bij dragon wil ik Hydreigon indien mogelijk"; "salamence zou ook kunnen als hydreigon te moeilijk is"); voorstel Dragon Pulse; lava aan de ene kant, water aan de andere (Jordi, 30 dec: "lava en water aan een eigen kant idd"); idee Claude: de drie koppen schieten om de beurt; versie 1 afgekeurd (Jordi: "de dragon achtergrond is uberhaupt nog helemaal niet mooi, hydreigon beeld ook niet"); beeld komt nu uit Gemini (`r6/bron/hydreigon_beeld_*.png`, slapend en wakker; Jordi: "die moet sowieso midden achtergrond dus niet volledig geblokkeerd door 1 pokemon"); drie nieuwe zalen in de maak |
| Poison, Siouxsie | "Poison wil ik geen swalot, maar juist alsof je bij een goth concert bent, qua belichting op de achtergrond (niet de pokemon en menus zelf), paarse mist, neonlichten, vonken" | zaal zelf nog niet getekend |
| Bug, Joaninha | "Bug goed idee, maar is dat wel te animeren" (de stoet rijdt binnen) | Jordi: "Is het bij bug wel mooi te animeren?"; antwoord Claude: ja, met weinig en grote praalwagens die als strook achterlangs schuiven, elk met een duidelijke eigen beweging; eerst een bewegende proef |
| Grass, Ray | "Grass eens, met een enorme stoofpot op de achtergrond met heerlijke groentensoep erin" (dak open, zon, boom door het dak, jungle) | - |
| Cosmic, Cosmo | "En ja bij Cosmic komt er zelfs ene korte cutscene, alsof we als raket de lucht in gelanceerd worden en dan precies de scene die je beschrijft." (zweven in de ruimte, planeten, zwart gat) | vervangt blauw naar rood |

**Hoeveel werk (Jordi, 30 dec):** "Veel werk is niet erg, zolang het maar fatsoenlijk nog in onze game planning past. Dit zijn wel spektakelstukken die de game naar een hoger niveau tillen".

## Techniek (gebouwd en getest met Ground, 30 dec)
- **Volgorde (Jordi, 30 dec):** "na de een na laatste pokemon komt de gym leader in beeld, die zegt nog iets zoals in latere pokemon games en dan komt de laatste pokemon erin en terwijl die erin komt, gebeurt tegelijkertijd de finale".
- **Verloop:** EXP en wisselvraag, dan schuift de leider in beeld en zegt zijn regel, daarna worp en barst tegelijk (1,5 s; de muur breekt net na het opengaan van de bal). Aan het eind van elke beurt één stand verder, tot de laatste. Zonder regel vervalt alleen het praatje. Heeft een leider maar één Pokémon, of staat zijn laatste al op het veld (dubbelgevecht), dan barst de zaal zonder praatje ervoor.
- **Zin van de leider:** in `sTrainerSlideEntries[]` (`src/trainer_slide.c`): `{ TRAINER_X, TRAINER_SLIDE_SELF_LAST_SWITCHIN, COMPOUND_STRING("tekst{PAUSE_UNTIL_PRESS}") }`. De zinnen zijn nog open (Jordi).
- **Tempo:** het grote moment hoort bij het opengaan van de bal, ±20 beeldjes na de worp; stem de duur per beeld daarop af.
- **Alleen het landschap** schudt en licht één keer zacht op; Pokémon, balken en menu niet.
- **Een nieuwe gym aanleveren:** een groepsbestand in `docs/concept/gevechtsachtergronden/r6/` met losse beelden (de barst) en standen als gewone scènes (4 paletten, max. 512 tegels tegelijk), plus één regel in `FINALES` in `tools/grounded/gevechtsachtergronden.py` (per beeld duur 7-255 beeldjes, schudden 0-6, flits 0-12; max. 6 standen). Beelden mogen films en schuivende banden hebben, dus ook een korte cutscene past (nog niet geprobeerd).
- **Ruimte:** een barstbeeld ±11 KB (snellere compressie, anders hapert de barst), een stand ±13,5 KB; Ground samen ±140 KB.
- **Code:** `fufinale` in `data/battle_scripts_1.s`, `FuBattleBg_RunFinale` in `src/fu_battle_bg.c`; ook in de battle sim. Film uit de emulator: `r6/in_game_finale_ground.gif`.
- **Nog niet:** geluid bij de barst; niet apart getest: Glitch City, weer tijdens de barst en een gevecht tegen twee trainers. Er is nog geen trainer met klasse `Leader`, dus in het gewone spel zie je dit nog niet.
- Zichtbare ruimte is de echte grens: tekstvakken en Pokémon dekken een groot deel af. Het belangrijkste hoort in het midden (x 96-144), boven langs de rand en rechts naast de tegenstander.
- Geen stroboscoop: nooit het hele beeld herhaald laten flitsen.
- **Extra tekenwerk:** eerst zelf tekenen, met de bestaande sprites van Arcanine en Hydreigon als voorbeeld voor de beelden, en de overworld-sprites voor de Bug-stoet. Lukt een beeld niet, dan overleggen met de chat "Pokémon sprite inventaris" (branch `claude/peaceful-euler-d27fkb`; Jordi, 30 dec: "desnoods ff met peaceful euler bespreken als je nog extra graphics nodig hebt"). Als reserve staan in de Gemini-balie "Arcanine, vuurspuwend beeld" en "Hydreigon, beeld dat ontwaakt" klaar.
