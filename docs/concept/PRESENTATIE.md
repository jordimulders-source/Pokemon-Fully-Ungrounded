# Presentatie: de game mooier en origineler maken

Gestart 22 dec. Uitgangspunten van Jordi: "3d 60fps etc gaan we niet doen. Ik wil ook zo weinig mogelijk dingen doen waar we Gemini voor nodig hebben. Voor veel dingen hebben we eerst maps en misschien nieuwe tilesets nodig ook, dus dat komt nog".

| Onderdeel | Jordi (22 dec) | Stand |
|---|---|---|
| Gevechtsinterface | "ook tof, misschien goede om mee te beginnen, iets andere layout van alle menus etc" | richting B (donker) zit in de ROM (v0.0.1701); goedgekeurd (Jordi: "Ik ben tevreden") |
| Menu's (Pokédex, tas, team, enz.) | "pokedex, bag etc ook allemaal een andere layout geven, het moet echt als een nieuwe game voelen" | startmenu in de ROM (Start 2); Pokédex 1 in de ROM (v0.0.1719, `src/fu_pokedex.c`; zoekscherm alleen in nieuwe kleuren); Tas 2 in de ROM (v0.0.1727, `src/fu_bag.c`); Team 2 in de ROM (v0.0.1734, `src/fu_party.c`); statusscherm in de ROM (v0.0.1735); pc in de ROM (v0.0.1743); winkel in de ROM (v0.0.1767); opties in de ROM (v0.0.1782, wacht op Jordi, `menus_r1/opties_in_de_game.png`); trainerkaart in de ROM (v0.0.1787, wacht op Jordi, `menus_r1/trainerkaart_in_de_game.png`); opslagstrook in de ROM (v0.0.1794, wacht op Jordi, `menus_r1/opslaan_in_de_game.png`); move relearner in de ROM (v0.0.1798, wacht op Jordi, `menus_r1/relearner_in_de_game.png`); naamscherm in de ROM (v0.0.1805, wacht op Jordi, `menus_r1/naamscherm_in_de_game.png`) |
| Gevechtsachtergronden per gebied | "wil ik zeker doen, gebaseerd ook op onze maps" | wacht op kaarten/tilesets |
| Achtergronden die leven (dag/avond/nacht, wolken, water, spiegeling) | "leuk zolang het niet teveel afleidt" | na de achtergronden |
| Arena's voor gyms en legendaries | "ook tof" | later |
| Eigen titelscherm en game-intro | "kunnen we ook vast aan werken, plus game intro" | titelscherm in de ROM (22 dec): de berg door de dag heen, Mamallpa verschijnt soms (`src/title_screen.c`, `interface/titelscherm/`); hoofdmenu 1 of 2 nog te kiezen (`interface/titel_r1/`); opening r1 in de ROM ("verzin maar iets leuks, en laat daar ook een kleine rol voor de realm trio in"): een blaadje waait door de drie werelden (`src/data/fu_opening.h`, `interface/opening/`), wacht op Jordi |

Voorgesteld door Claude, nog geen reactie van Jordi: lichten die 's nachts gloeien, mist/zonnestralen/wolkenschaduwen, bewegende wereld, één groot moment per gebied, cutscenes met grote beelden, portretten, eigen Pokédex/tas/teamscherm.

## Gevechtsinterface
- **Ronde 1** (`interface/r1/`, `overzicht.png`, script `maak.py`): schetsen op 240×160 met de echte fonts over een echt gevecht. Nog niets in de code.
  - **A, weefsel:** crème vakken met een geweven rand, wijnrood; acties 2×2, moves 2×2 met een typekleur en PP bij elke move.
  - **B, strak donker:** donkere schuine balken tegen de schermrand; acties op één rij, moves als knoppen in de typekleur.
  - **C, Emerald opgefrist:** groen/wit; grote Battle-knop, moves als lijst met type, categorie, power en accuracy ernaast.
  - Layout en stijl zijn los te combineren.
- **Jordi over ronde 1 (22 dec):** "Ik houd van kleur dus vind die zwarte tof. Vind het op zich wel intuïtief, maar wel als je Pokemon kennis hebt. Wat heb je nog als suggestie om het type te tonen. En qua font? Deze behouden, of andere suggesties?" → verder met B.
- **Ronde 2** (`interface/r2/`, `types.png`, `fonts.png`, `maak.py`), schetsen, wacht op Jordi:
  - Type: **1** symbool + PP op elke knop; **2** naamplaatje en PP van de gekozen move rechts; **3** symbool op elke knop + regel erboven met type, categorie, power en PP (advies Claude).
  - Font: **a** huidig; **b** vet (automatisch verdikt: m en w lopen dicht, moeten met de hand opnieuw); **c** vette hoofdletters (ook M en N lopen dicht).
  - Symbolen: `graphics/battle_interface/<type>_indicator.png` (8×8); Cosmic heeft er nog geen.
- **Ronde 3, in de ROM** (`interface/r3/`): Jordi koos het symbool plus de inforegel met de fontmix ("a wel het netst he qua font"). Daarna dun op de knoppen gekozen ("vet is juist minder netjes voor mijn gevoel"); schakelaar: `FU_BUTTON_FONT_BOLD` in `include/fu_battle_ui.h`. Code `src/fu_battle_ui.c`, graphics `tools/grounded/gevechtsinterface.py`. Later dezelfde stijl voor tas, team en startmenu.
- **L schakelt alle move-info** (v0.0.1704, Jordi: "clean kan maken", "zeker niet dubbelop"): standaard alleen vier hoge moveknoppen; L toont inforegel + vak met accuracy en uitleg en verbergt het L-knopje.
- **Techniek (vooraf genoteerd):** het menuvak onderin blijft 48 px hoog (de rugsprites eindigen daar). Bij de bouw nog na te gaan: genoeg BG-paletten voor vier typekleuren tegelijk (A, B), dubbelgevechten (vier HP-balken), status- en balicoontjes, de L-knop met move-info.

## DJ Rotoms jukebox (22 dec, in de ROM)
- **Jordi, letterlijk:** "een DJ Rotom jukebox mode toevoegen in het menu. Liefste dat je dan een weergave hebt met een blije DJ Rotom en dat je vanuit daar kan kiezen welke miziek je wil luisteren. Mogelijk dat we dan in de game unlockable muziek toevoegen oid".
- **Scherm (Claude):** JUKEBOX in het startmenu, altijd beschikbaar. Links DJ Rotom (zijn eigen twee frames, niets nieuw getekend), rechts de lijst. Hij danst op de maat van het nummer, de dansvloer wisselt per tel van kleur en de equalizer achter hem volgt de echte geluidskanalen. Staat de muziek stil, dan staat hij stil. Video: `interface/jukebox/jukebox.mp4`.
- **Bediening:** omhoog/omlaag nummer, links/rechts (of L/R) categorie, A afspelen of stoppen, B terug. Een gekozen nummer speelt door tijdens het rondlopen, ook na warps en op de fiets (Jordi, 22 dec: "Ja laat doorspelen tijdens rondlopen"); gevechten en scènes houden hun eigen muziek, daarna gaat het nummer verder vanaf het begin. Stoppen = de muziek van de kaart terug. Na opnieuw opstarten staat de jukebox uit.
- **Lijst:** 131 nummers in Sielo, Battles, Towns, Routes, Places en Events. Van de eigen schetsen alleen de versie die nog in de race is (Trainer A en B, Realm Trio F, Mamallpa `_b`). Namen van de schetsen zijn werknamen van Claude.
- **Vrij te spelen nummers:** kan al (een flag per nummer; op slot staat er "???"), nog bij geen enkel nummer gebruikt. Jordi (22 dec): "platen vinden in de wereld, maar werken we pas later uit, voor nu alles beschikbaar".
- **Code:** `src/jukebox.c`; liedlijst en graphics `tools/grounded/jukebox.py` (nieuw nummer = regel erbij, script draaien).

## Menu's
- **Ronde 1** (`interface/menus_r1/`, `maak.py`), schetsen, wacht op Jordi. Zelfde stijl als het gevecht; elk scherm krijgt een eigen kleur (Pokédex rood, team groen, tas oranje, status blauw).
  - Startmenu: **1** schuine balken rechts; **2** knoppen onderin zoals in het gevecht.
  - Tas: **1** lijst met de vakken als iconen links; **2** raster met itemiconen.
  - Team: **1** zes kaarten 2x3; **2** lijst links met de gekozen Pokémon groot rechts.
  - Pokédex: **1** lijst met iconen en de grote sprite; **2** raster met iconen (gezien maar niet gevangen = schim).
  - Pokédexpagina: info en stats (stats, abilities, evoluties). Statusscherm: stats, ability, item en moves op één scherm.
  - Advies Claude: Start 1, Tas 1, Team 2, Pokédex 1.
- **Jordi (22 dec):** "Start 2 is heerlijk intuïtief, pokedex 1, uiteindelijk ook area, cry etc etc"; "Base stats tabblad zeker in pokedex"; "Knowledge is power"; "Die bag wordt heerlijk om doorheen te scrolled in vergelijking met het origineel". Daarna: "Oja verkeerd, alle 3 2" → Start 2, Tas 2, Team 2. Over de tas: "Itemcategorie met l en r switchen als extra mogelijkheid zou lekker zijn ook" (zit erin).
- **Startmenu, in de ROM** (v0.0.1715): `src/start_menu.c`, BG-paletten 13 en 14 (één per rij), debugmenu achter Select, Exit weg (B/Start sluit). Gedeelde tekenfuncties: `src/fu_ui.c`.
- **Pc-wallpapers** (v0.0.1750): Jordi: "De pc wallpapers in de box hoeven niet weg, die waren leuk, kunnen we wel herontwerpen" → zestien scènes op de oude thema's (ronde 1, `interface/menus_r1/pc_wallpapers_r1.png`): "Vind ze toch minder mooi, beetje te hoekig, te duister". Ronde 2 (v0.0.1760, `pc_wallpapers_r2.png`, `tools/grounded/pc_wallpapers.py`): lichter en ronder; goedgekeurd (Jordi: "veel beter, volgende").
- **Winkel, in de ROM** (v0.0.1767, wacht op Jordi; `menus_r1/winkel_in_de_game.png`): paars, raster van 6×2 met de prijs onder elk icoon (rood = te duur; TM's en key items die je al hebt verdwijnen uit het assortiment, Jordi), strook met uitleg en aantal in de tas. Aantal kiezen toont totaal en nieuw saldo; A koopt of verkoopt meteen, geen ja/nee-vraag en geen wachttekst (Claude, volgens de QoL-regels). Buy/Sell/See ya! als knoppen onderin. Geldt ook voor de BP- en decoratiewinkel; verkopen gaat via de tas.
- **TM-iconen:** Jordi vond ze "een beetje lofi". Ronde 1, per type een schijf met symbool (`menus_r1/tm_iconen_r1.png`): afgekeurd, "dit is niet netter, omdat een tm toch een iconisch icoon is". Ronde 2 (v0.0.1774, `tm_iconen_r2.png`): het originele icoon, alleen de lichte randpixels weg; Jordi: "3e van boven is het netst, maar cosmic is wat slordiger dan de rest" → Cosmic-verloop verzacht (v0.0.1777, `tm_cosmic.png`); Jordi: "ja 2 van de nieuwe versies is d ebeste".
- **Gevechtsmuziek kiezen (Jordi, 22 dec):** "de muziek keuzes gaan uiteindelijk weg en naar dj rotom, maar laat voor nu staan". Later dus uit het optiescherm (`src/option_menu.c`) en naar de jukebox (`src/jukebox.c`).
- **Opslaan, in de ROM** (v0.0.1794, wacht op Jordi; `menus_r1/opslaan_in_de_game.png`): in dezelfde strook als het startmenu: plaats, badges, Pokédex en speeltijd links, Save en Back rechts. Eén keer A is genoeg; "Would you like to save?" en de overschrijfvraag zijn weg (Claude, volgens de QoL-regels). Alleen als er een ander spel op de cartridge staat, waarschuwt de strook en staat de cursor op Back.
- **Move relearner, in de ROM** (v0.0.1798, wacht op Jordi; `menus_r1/relearner_in_de_game.png`): Jordi: "maak lekker intuitief, handig". Eén scherm: links de moves die hij kan leren, rechts de vier die hij kent, onderin uitleg. A kiest, nog een keer A vervangt (met een vrije plek meteen geleerd); oud tegenover nieuw in cijfers. Geen ja/nee-vragen. Rood "Gone for good if replaced!" als je een move hier niet kunt terughalen. L/R wisselt Level en TM (de TM's in je tas), Select sorteert (Newest, Power, Type, A-Z), links/rechts bladert. Bij de NPC ook Egg en Tutor. De tabbladen, sortering en waarschuwing zijn ideeën van Claude.
- **Naamscherm, in de ROM** (v0.0.1805, wacht op Jordi; `menus_r1/naamscherm_in_de_game.png`): letters, cijfers en tekens op één toetsenbord, dus geen paginawissel. Select = hoofd-/kleine letters, B = wissen (ingedrukt houden mag), Start = meteen klaar, L/R = door de naam lopen om iets tussen te voegen. De naam die je krijgt als je niets invult staat er in grijs; een bestaande bijnaam staat er al in, leegmaken geeft de soortnaam terug. Bij een Pokémon heeft het scherm de kleur van zijn type. De indeling en deze extra's zijn ideeën van Claude.
