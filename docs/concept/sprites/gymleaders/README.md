# Gymleaders van Sielo (gestart 30 dec)
Elke leader heeft een front en een overworld nodig, geen werpbeweging (Jordi, 22 dec). Recept: `../trainers_sielo/README.md`.

| Gym | Leader | Stand |
|---|---|---|
| 1 Ground, Salterra | **Salvador**, reusachtige gespierde zoutgraver | **front af**: `salvador/af/salvador.png`; **ace Silicobra (regional)** |
| 2 Ice, Helado Heights | **Nieves**, ijsprinses die op een lopend ijsje lijkt | **front af**: `nieves/af/nieves.png`; **ace Gnometrotter (Ice)** |
| 3 Fire, San Picante | **Ignacio**, wilde, berekenende gek met vurig haar | **front af**: `ignacio/af/ignacio.png`; **ace Blasphlamous**, Hitmonlee (regional) in het team |
| 4 Dragon, Las Ruincas | **Amara**, sterke oude vrouw met hamer (kop van Garchomp) en Inca-ridderharnas | **front af**: `amara/af/amara.png`; **ace Altaria (regional)** |
| 5 Poison, Malos Aires | **Siouxsie**, goth girl | **front af**: `siouxsie/af/siouxsie.png`; **ace Buzzquito** |
| 6 Bug, Rio de Saudade | **Joaninha**, Afro-Braziliaanse insectenonderzoekster | **front af**: `joaninha/af/joaninha.png`; **ace Ledinaut**, Lanymph in het team |
| 7 Grass, Switi Moksi City | **Ray**, de kok | **front af**: `ray/af/ray.png`; **ace Pitarex** |
| 8 Cosmic, Astrazonas | **Cosmo**, klein ventje met grote bril, astronautenpak in Master Ball-kleuren | **front af**: `cosmo/af/cosmo.png`; **ace Cosmodome** |

- **Stijl (Jordi, 30 dec):** "Iedereen behalve Ray ziet er echt als een anime character uit", "als in pokemon game anime stijl he". Staat als blok STYLE in alle prompts behalve die van Ray.

- **De Koffer en De Jetlag worden geen gymleader** (Jordi, 30 dec: "De koffer en jetlag hoeven we geen gymelader te maken"). De ontwerpen blijven bewaard in `../protagonist/r2/`.
- **Ronde 1 (30 dec):** alle modellen en sprites naast elkaar in `vel_r1.png` (`omzet_r1.py`, `vel_r1.py`; de kleuren zijn automatisch samengevoegd en dus voorlopig).
- **Ronde 2 (30 dec):** `vel_r2.png`. Jordi: "je hebt teveel gestuurd op weinig veranderen en daar kan Gemini niet goed mee omgaan". Alleen Ignacio lukte. Ronde 3 = volledige nieuwe prompts zonder eigen beeld.
- **Ronde 3 (30 dec):** alle rondes naast elkaar in `vel_r3.png` (`vel_rondes.py`); de kleuren zijn voorlopig.
- **Ronde 4 (30 dec):** `vel_r4.png` (`kleur_r4.py`, `vel_r4.py`). Les: is alleen het gezicht of een detail van een model te fijn (halve pixels), dan geen nieuwe Gemini-ronde: neem per cel de kleur die het meeste voorkomt (niet de mediaan, die geeft modder) en zet ogen, mond en lijnen met de hand in de vorm van een Emerald-gezicht.
- **Ronde 5 (30 dec):** `vel_r5.png` (`kleur_r5.py`, `vel_r5.py`). Les: Hiker, Kabouter, Gaucho en Fisherman zijn eigen Sielo-ontwerpen; nooit als "echte Emerald-sprite" bijvoegen of ernaast zetten.
- **Ronde 6 (30 dec):** `vel_r6.png` (`kleur_r6.py`, `vel_r6.py`). Les: zegt Jordi dat een versie de juiste richting is, dan blijven de ogen van die versie staan; alleen tinten en randen afwerken, geen nieuwe oogvormen.
- **Modellen ronde 4 (30 dec):** `vel_r7.png` (`model_r4.py`, `vel_r7.py`). Les: veel kleine details in de prompt (voering, rafels, veters, gespen) duwen Gemini naar een illustratie op half zo grote pixels. Hooguit vier ontwerpdingen, en het gezicht letterlijk in pixels beschrijven (oog 1 bij 2 met een wit pixel ernaast); dat werkte bij Ray.
- **Ronde 5 (30 dec):** `vel_r8.png` (`model_r5.py`, `vel_r8.py`): alle rondes van Siouxsie en de hele groep naast Emerald. De korte prompt gaf bij Salvador meteen echte spritestijl (5 van de 1783 cellen te fijn, tegen 850 van de 1826 in ronde 4).
- **Alle acht fronts af (Jordi, 30 dec):** "siouxsie ronde 1 bijgewerkt en salvador sprite zijn goed, dan hebben we ze he". Ray r4 noemt hij niet apart; op grond van "dan hebben we ze" als af gelezen.

## Overworlds (31 dec)
- **Ronde 1: prompts klaar in de Gemini-balie** (`ow-<naam>-r1`, acht taken "<Naam>, overworld"); teksten `ow/<naam>.txt`, script `ow/maak.py`, vel met front en mal `ow/vel_bijlagen.png`. Opzet = de protagonisten ronde 2: een originele Emerald-sprite omkleden, 20 hoog (Cosmo 19), lijf 8 rijen.
- **Mallen:** Salvador = Black Belt, Nieves = Glacia, Ignacio = Brawly, Amara = Juan, Siouxsie = Hex Maniac, Joaninha = Girl 3, Ray = Camper, Cosmo = Psychic.
- **Akkoord van Jordi (31 dec, "Beide akkoord"):** Salvador zonder blok zout en Amara met de hamer op haar rug (het vak is 16 breed). **Van Claude, nog niet beoordeeld:** alle rugkanten.
- **Modellen ronde 1 binnen (31 dec):** alle acht op een zuiver raster, één op één overgenomen (`ow/omzet_r1.py`, `ow/r1/`, vel `ow/vel_r1.png`); wacht op Jordi. Hoogte: Amara, Ignacio, Siouxsie en Ray 20, Joaninha en Cosmo 22 (haar), Nieves 24, Salvador 25 (Emerald-leaders 20 tot 21).
- **Oordeel (Jordi, 31 dec):** "is er ook maar 1 trainer die zo lang is in emerald? Zo niet dan moet die toch kleiner ben ik bang, design is bij allemaal goed, dus het is puur kijken naar lengte, shading en kleurtinten en belijning". Gemeten (`ow/meet.py`, 115 mensen): 19 tot 21 hoog, langste 21.
- **Ronde 2 (31 dec):** `ow/r2.py`, `ow/r2/`, vel `ow/vel_r2.png` (boven r1, onder r2): Salvador, Nieves, Joaninha en Cosmo naar 21 door dubbele rijen weg te halen; tinten alleen in het palet; Siouxsie's zwarte halsband van voren werd een gewone donkere kinlijn. Wacht op Jordi.
- **Oordeel ronde 2 (Jordi, 31 dec):** "ik vind cosmo juist goed, nieves niet echt nee, salvador gekke lichaamsverhouding maar misschien daarom juist goed, siouxsie onderkant gezicht is wat hoekig, ook door de paarse streep". Cosmo: afblijven; Salvador: blijft zo tenzij hij iets zegt. Nieves: nieuwe prompt `ow/nieves_r2.txt`, taak "Nieves, overworld (ronde 2)" in de balie. Siouxsie: drie varianten voor de kaak (`ow/r3_siouxsie.py`, vel `ow/vel_r3_siouxsie.png`), wacht op keuze.
- **Siouxsie: kaak C (Jordi, 31 dec: "c voor siouxsie").** Zeven overworlds staan in `<naam>/af/<naam>_overworld.png` (Nieves nog niet).
- **In de ROM (31 dec, `tools/grounded/leaders_ow.py`):** `OBJ_EVENT_GFX_LEADER_<NAAM>`, alleen stilstaand zoals Brawly; loopframes pas als een scène ze vraagt. Salvador, Ignacio, Joaninha, Ray en Cosmo staan op hun podium (`LEIDERS` in `maptools/gymzalen.py`) met één zin als plaatshouder; geen gevecht zolang de teams niet gekozen zijn. Amara en Siouxsie wachten op hun gymzaal. Foto: `ow/in_de_gyms.png`.
- **Nieves, tweede model binnen (31 dec):** `ow/r3_nieves.py`, vel `ow/vel_r3_nieves.png` (23 hoog, voorstel 21); wacht op Jordi. Na akkoord: naar `af/`, achteraan in `L` van `leaders_ow.py` en in `LEIDERS` (`sneeuwbergen`, Helado Heights).
- **Oordeel (Jordi, 31 dec):** "de shading van salvador klopt vgm niet, nieves lijkt nog steeds deflated doordat uit haar kapsel gesneden is, ben bang dat we nog een poging moeten doen". **Ronde 3 in de balie** (`ow/maak_r3.py`): "Nieves, overworld (ronde 3)" met vol, rond haar en "Salvador, overworld: schaduw (ronde 3)", waarbij alleen licht en schaduw verandert (vervallen, zie hieronder). De vakken zijn nu 16x21 cellen, zodat Gemini niet te lang kan tekenen. - **Salvador toch zelf (Jordi, 31 dec: "ja ik bedoel idd de tinten van salvador, maar dat kan jij toch zelf? dat hoeft gemini toch niet te doen?"):** `ow/r3_salvador.py`, vel `ow/vel_r3_salvador.png`; silhouet gelijk, alleen tinten, naar de Black Belt. Staat in de ROM; zijn balietaak is weg. **Goedgekeurd (Jordi, 31 dec: "salvador goed").**
- **Nieves, derde model (Jordi in de chat, 31 dec):** `ow/r4_nieves.py`, vel `ow/vel_r4_nieves.png`; 21 hoog zonder iets weg te halen, vol kapsel. Staat in `af/`, in de ROM en op haar podium in Helado Heights (`ow/nieves_salvador_in_gym.png`). **Goedgekeurd.**
- **Alle acht overworlds af (Jordi, 31 dec: "uitstekend, allemaal af"): afblijven.** Eindversies in `<naam>/af/<naam>_overworld.png`.
- **Na het model:** pixels overnemen, de loopframes met de benen en armen van de mal (zie de lessen over Brendan in `docs/lessen/OVERWORLD_WERKWIJZE.md`), dan op een vel naast Emerald.

## Aces (30 dec; alle acht gekozen, zie de tabel bovenaan; hieronder de voorstellen)
Vel: `vel_aces.png` (`vel_aces.py`). Levels volgens `CONCEPT.md`; evoluties en moves nagekeken in de repo.

| Leader | Lv | Voorstel | Alternatieven |
|---|---|---|---|
| Salvador | 18 | Silicobra (regional) | Sandygast, Tillegs (alleen Bug, wordt pas op 22 Bug/Ground) |
| Nieves | 24 | Saunowman (sinds 20) | Clionice, Frosmoth |
| Ignacio | 30 | Hitmonlee (regional) | Centiskorch, Impyre |
| Amara | 36 | Dundragoon (Dunsparce leert Dragon Rush op 35) | Altaria (regional), Gabite (Garchomp pas op 48) |
| Siouxsie | 47 | Hoatoxin | Gengas, Toxtricity |
| Joaninha | 54 | Ledinaut ("joaninha" = lieveheersbeestje in het Portugees) | Krickestro (eerder voorstel), Lanymph |
| Ray | 63 | Scovillain (pepers in zijn schort) | Rowmate, Victreebel |
| Cosmo | 75 | Singulord | Cosmodome, Solclipse |

- **Oordeel (Jordi, 30 dec, letterlijk):** "Silicobra is perfect ja. Ledinaut en Cosmodome ook. Lanymph moet ook sws in het team van Joaninha, voor de rest nog niet overtuigd, welke alternatieven hebben we nog?"
- **Vast:** Salvador = Silicobra (regional), Joaninha = Ledinaut (Lanymph in het team), Cosmo = Cosmodome.
- **Ronde 2 (Claude, wacht op Jordi):** `vel_aces_r2.png` (`vel_aces_r2.py`); eerste = voorkeur van Claude.
  - Nieves: Glaceon, Vulpix (Alola), Sandslash (Alola), Eiscue, Hitmonchan (regional)
  - Ignacio: Houndoom, Ceruledge, Heatmor, Princadee, Scovillain
  - Amara: Turtonator, Kingdra, Exeggutor (Alola), Supernyx, Shelgon
  - Siouxsie: Salazzle, Drapion, Venomoth, Roserade, Seviper
  - Ray: Ludicolo, Pitarex, Tangrowth, Exeggutor, Guarangle
- **Ignacio (Jordi, 30 dec, letterlijk):** "ik dacht aan blasphlamous voor ignacio, maar vraag me af of dat niet net te vroeg is, hitmonlee moet sws ook in zijn team". Hitmonlee (regional) zit dus vast in het team. Blasphlamous evolueert op 32, de ace van gym 3 staat op ±30. Voorstel van Claude: ace Blasphlamous op lv 32, de rest van het team rond 30; evolutielevel (keuze van Jordi) blijft 32. Wacht op Jordi.
- **Ray = Pitarex (Jordi, 30 dec, letterlijk):** "Ray krijgt Pitarex. Hebben we voor de rest geen origineel ontworpen pokemon meer als ace?"
- **Ronde 3 (Claude, wacht op Jordi):** alle eigen ontwerpen die op het gymlevel kunnen, `vel_aces_r3.png` (`vel_aces_r3.py`); eerste = voorkeur van Claude.
  - Nieves (24): Gnometrotter (Ice), Saunowman, Clionice, Hitmonchan (regional), Poliwhirl (regional; pas vanaf 25)
  - Amara (36): Altaria (regional), Dundragoon, Supernyx
  - Siouxsie (47): Buzzquito, Hoatoxin, Poliwrath (regional), Gengas, Pincurchin (regional)
- **Ignacio = Blasphlamous (Jordi, 30 dec, letterlijk):** "Ja Blasphlamous krijgt gewoon de Falkner Pidgeotto treatment desnoods". Hij mag dus onder zijn evolutielevel (32) staan; het gymlevel blijft 30.
- **Nieves = Gnometrotter (Ice), Siouxsie = Buzzquito (Jordi, 30 dec, letterlijk):** "Gnometrotter en Buzzquito akkoord. Altaria klinkt het meest logisch, maar de normale is al de ace van Winona. Zit Amara's gym dicht bij het wolken gebied?" Ja: Cloud Concourse komt uit in Las Ruincas (`WERELDPLAN.md`), open na gym 4, met Altaria (regional) in het wild. Advies van Claude: Altaria (regional); wacht op Jordi.

- **Overzichtsplaatje** met ace, level, type en badge: `overzicht.png` (`overzicht.py`).

## Teams (30 dec)
| Leader | Ace | Vast in het team (Jordi) |
|---|---|---|
| Salvador | Silicobra (regional) | – |
| Nieves | Gnometrotter (Ice) | Frosmoth, Hitmonchan (regional), Clionice, Saunowman |
| Ignacio | Blasphlamous | Hitmonlee (regional) |
| Amara | Altaria (regional) (Jordi: "Altaria akkoord, helemaal omdat het zo dichtbij zit") | – |
| Siouxsie | Buzzquito | Hoatoxin, Poliwrath (regional), Pincurchin (regional) |
| Joaninha | Ledinaut | Lanymph |
| Ray | Pitarex | – |
| Cosmo | Cosmodome | – |

- **Jordi (30 dec, letterlijk):** "Nieves krijgt sowieso Frosmoth, Hitmonchan, Clionice, Saunowman en Siouxsie sowieso hoatoxin, poliwrath en pincurchin". Hitmonchan en Poliwrath gelezen als de regionale vormen (Ice en Ice/Poison); Pincurchin ook.
- **Zwaktes (berekend uit `types_info.h`):** Nieves: alle vijf zwak voor Rock (Frosmoth en Saunowman vier keer). Siouxsie: alle vier zwak voor Ground (Buzzquito en Pincurchin vier keer). Voorstel van Claude: Gengas met Levitate erbij bij Siouxsie. **Open (Jordi, 30 dec, letterlijk):** "Siouxsie werken we nog wel aan, gengas twijfel ik nog over, want die kan Cosmo ook goed gebruiken".
- Frosmoth evolueert pas op 25; op 24 of lager dus onder zijn evolutielevel, zoals Blasphlamous.
