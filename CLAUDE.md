# Pokémon Fully Ungrounded – werkafspraken voor Claude

Vervolg op **Pokémon Ungrounded** (Project Grounded), gebouwd als fork daarvan op pokeemerald-expansion: alle revisies van Pokémon, moves en abilities, de nieuwe moves/abilities en de QoL blijven. Nieuwe, originele regio gebaseerd op **Zuid-Amerika** (geïnspireerd, niet nagemeten, zoals Hoenn op Kyushu). In code en tools heten veel dingen nog "Grounded" (`tools/grounded/`, `FLAG_GROUNDED`); dat blijft zo. De eigenaar (Jordi) communiceert in het Nederlands; antwoord en schrijf de changelog in het Nederlands.

- **Repo:** `jordimulders-source/Pokemon-Fully-Ungrounded` (branch `main`, volledige geschiedenis van Ungrounded + expansion, dus upstream mergen kan). Het oude project staat in `jordimulders-source/projectgrounded`; de Ungrounded-documenten (changelog, plannen) staan als naslag in `docs/ungrounded/`.
- **Concept:** ideeën van Jordi verzamelen in `docs/concept/IDEEEN.md`; besloten punten in `docs/concept/` (overzicht `CONCEPT.md`, verder `REGIO.md`, `VERHAAL.md`, `POKEMON.md` met per Pokémon de inspiratie, `SPRITE_PLAN.md`). Alles wat we doen goed documenteren, verdeeld over deze documenten (Jordi). Jordi gooit hersenspinsels; Claude maakt er een geheel van.
- **Lessen hieronder** komen grotendeels uit Ungrounded en gelden technisch nog steeds; regels over Hoenn-kaarten, het Stadium, de Spire en Spacetime zijn naslag tot die content weer terugkomt.

## Zuinig met tokens
- **Humor herhaalt niet:** de "X: YES."-grap is op (Jordi, 9 okt); varieer grappen en check met grep of een vorm al vaak voorkomt.
- **Autonoom (Jordi, 9 okt):** ga zelf door met taken uit `TODO.md` die geen input van Jordi vereisen (volgorde: de prioriteitsregel bovenaan TODO); vraag alleen bij echte ontwerpkeuzes.
- **Werkregel (Jordi, 9 okt): zo weinig mogelijk moeite, zo veel mogelijk bereiken.** Hergebruik kaarten/tilesets/scripts/teams, placeholders voor intro's en thema's tot de muziekfase, alleen het riskante testen, dure onderdelen uitstellen en melden.
- **Geen ROM opleveren** (zippen/versturen) tenzij Jordi erom vraagt. `make -j4` om te controleren dat het bouwt mag altijd; filter de uitvoer met `make -j8 2>&1 | grep -i error` (`grep "rror:"` mist linkerfouten zoals een onbekend geluid of symbool).
- Emulatortests en screenshots alleen voor wat echt nieuw of riskant is (warps, scripts, nieuwe mechanics); niet voor elke kleine kaartwijziging. Eén render van de hele kaart aan het eind is genoeg; stuur die zonder ze zelf eerst vaak te bekijken.
- Gebruik de bestaande tools (`tools/grounded/maptools/`, o.a. `testrom.py`, `render_map.py`) in plaats van ze opnieuw te schrijven. Lees grote bestanden gericht (grep, offset/limit), niet in zijn geheel.
- Korte statusberichten; geen samenvattingen van wat al in de changelog staat.
- **Stand van zaken** hieronder kort houden: alleen wat een volgende sessie moet weten. Details horen in `CHANGELOG.md`.

## Vaste regels
- **Namen: 100% de vastgelegde namen (Jordi, 17 dec: "Ik probeer zelf de namen ook te onthouden, dus wil die 100% blijven gebruiken vanaf nu"):** enige bron `docs/concept/NAMEN.md`. Gebruik ze in de chat, documenten, SPEC's, makeropdrachten en commits ("Hoatoxin", niet "hoatzin fase 2"); staat ergens "naam open" bij een soort uit die lijst, dan is dat verouderd. Een nieuwe of gewijzigde naam eerst in NAMEN.md (en de kop van de SPEC), daarna pas elders. Ook bestandsnamen: de eindsprite in `af/` heet `<naam>.png` (Jordi, 18 dec; regel in NAMEN.md).
- **Niet interpreteren (Jordi, 5 nov: "vanaf nu ga je niet meer dingen interpreteren die ik niet zeg"):** geef Jordi's woorden letterlijk door; vul niets in wat hij niet zei (geen eigen kenmerken, geen versmalde of verbrede lezing). Is iets onduidelijk: vragen, niet invullen.
- **Changelog:** zet elke wijziging onderaan in `CHANGELOG.md`, als een nieuwe `### [v.x.y.z] - ...`-sectie. Versies: nu 0.0.x (skelet); daarna 0.8.x tot de laatste fase vóór de beta; 0.9 = die laatste fase; 1.0 = de beta. Dit is Jordi's eigen logboek; het mag "vervuild" zijn (codeblokken, learnsets). Niet opschonen of herstructureren.
- **Debugmenu blijft aan** (`DEBUG_OVERWORLD_MENU` en `DEBUG_BATTLE_MENU` in `include/config/debug.h`).
- **Mail en Magikarp-levels** niet aanpassen.
- **Grap-trainers blijven een grap:** extreem lage levels op sterke Pokémon zijn bewust (bijv. Ivan's Gyarados lv 3, Lyle's Scizor/Yanmega lv 6). Ze moeten schrikken, niet onverslaanbaar zijn. Alleen **vroeg in de game** (Jordi, 6 okt: "die Gyarados zo laag aan het begin is omdat die anders niet te verslaan is"); laat in de game is een laag level tijdverspilling: daar krijgen grap-trainers een echt team.
- **Toon (Jordi, 22 okt):** het verhaal van Fully Ungrounded is **serieuzer** dan Ungrounded (dat was 100% humor). Humor mag, maar is geen gimmick meer: droog en op zijn plek (NPC's, zijpaden), niet in elke regel en niet ten koste van het hoofdverhaal. Niet zwart-wit, mag filosofisch zijn, nooit edgelord. Show, don't tell: via personen en situaties, niet via uitleg of preken. **Niet overdrijven (Jordi, 19 nov):** "je hoeft de serieuzere toon niet zo te benadrukken, ungrounded is gewoon humor alom en fully ungrounded wordt gewoon net als normale pokemon games". Bestaande Ungrounded-teksten die meekomen niet "netjes maken"; wel tekstregels afbreken zodat ze passen (`\n`, `\l`, `\p`).
- **Intro kort houden:** geen truck-intro, geen tv-scène. Mom houdt haar humoristische standaardtekst; healen, PokéNav-registratie en post-game-dialoog werken wel.
- **Niet elke Pokémon hoeft een link met Zuid-Amerika te hebben (Jordi, 25 nov):** "dat is in de echte games ook nooit zo geweest voor een hele dex". Stel bij een idee dus niet standaard de vraag naar de band met de regio.
- **Elemental monkeys** (Pansage/Pansear/Panpour-lijnen) mogen sinds 9 okt op routes waar ze passen (Jordi).
- **National Dex** is vanaf het begin beschikbaar. **Alle Pokémon zijn te krijgen** (Jordi, 9 okt): geen versie-exclusieve keuzes waarbij een soort voorgoed verdwijnt (Glastrier én Spectrier).
- **Ruimte is na de 1.0 geen hoofdzaak meer** (Jordi 11 okt: "veel content hoeft en kan er ook niet meer bij, maps, trainers etc"): kies bij klank/beeld voor kwaliteit; de grens hieronder blijft wel gelden.
- **ROM-ruimte bij de 1.0 (Jordi, 10 okt):** doel ≥ 512 KB vrij, nooit minder dan 256 KB (na de 1.0 komen er alleen nog moves/abilities bij, en eventueel extra shinies). Meld bij elke grote toevoeging de resterende ruimte zodra we onder 1 MB komen. Meten: `grep "__rom_end = " pokeemerald.map`, vrij = 0x0A000000 − dat.
- **Kleurvarianten zijn skins** (Jordi, 15 okt): herkenbaar anders, passend bij de soort, hoe zeldzamer hoe opvallender. Nooit een variant die nauwelijks van normaal verschilt; geen vloekende kleuren tenzij het een grap is. Recepten en filosofie: `TODO.md` (Kleurvarianten).
- **BELANGRIJKSTE SPRITEREGEL (Jordi, 6 nov): een model van Jordi namaken = alleen twee eisen:** (1) heel accuraat op het origineel (niets toevoegen/weglaten/herinterpreteren), (2) een Gen 3-sprite volgens al onze eisen. Keurders toetsen alleen die twee. Zie bovenaan `docs/lessen/SPRITE_KERN.md`. **Zegt Jordi dat hij een model (van Gemini) heeft om na te maken: volg `docs/lessen/SPRITE_WERKWIJZE.md` → "Gemini-model namaken".**
- **Werkwijze is verplicht, Coathief is het voorbeeld (Jordi, 2 nov: "zorg er voor dat alle volgende sessies dit wel doen").** Claude bouwt zelf géén silhouetten uit buizen/collages van bestaande sprites en kleurt nooit per script; silhouet (als één geheel, van een echte bron) en kleur (met de hand, na een Game Freak-studie) maakt **één maker-agent**; Claude coördineert, vergelijkt elke ronde zelf met de bronfoto's en een keurder vóór Jordi. Geen stopregel na 2 rondes: met de poedelmot-methode zijn meer rondes nodig en is het resultaat uitstekend (Jordi, 10 nov: "die twee rondes misgaan mag je weghalen, want de poedelmot methode heeft bewezen dat er meer rondes nodig zijn, maar het resultaat dan uitstekend is"). **Ontwerp uit Gemini** (Jordi, 7 nov): dan gelden de aangepaste regels in `docs/lessen/GEMINI.md` (Jordi's Gemini-keuze is het bevroren ontwerp, de sprite is een trouwe vertaling, kwantiseren als onderlaag mag).
- **Iconen: één methodiek, verplicht (Jordi, 16 dec: "Zorg dat alle gesprekken hierna deze instructies volgen").** Enige bron: `docs/lessen/ICOON_WERKWIJZE.md` (bron per soort, gezichtstabel voor ogen/mond uit het model, stappen, opdracht om te plakken in §9). Zelf tekenen en gezichten opbouwen zijn verboden ("dat moet echt verboden worden"); elke nieuwe correctie van Jordi meteen in §0, vóór de reparatie. Alle oudere icoonbestanden zijn naslag.
- **Iconen: effen vlakken zijn nooit goed (Jordi, 17 dec: "maak als een van de belangrijkste regels dat effen vlakken gewoon nooit goed zijn").** Elk deel houdt licht, schaduw en binnenlijnen. Een icoon met een effen vlak gaat niet naar de keurder of naar Jordi (bovenaan `ICOON_WERKWIJZE.md`, §0 nr. 38).
- **Alle versies tonen (Jordi, 16 dec: "Noteer ook dat in volgende gesprekken mij alle versies worden getoond, want ik merk dat Claude vaak teveel wil aanpassen en die daardoor slechter wordt"; "Vanaf nu ga ik bepalen wat de lat is, jij kan dat niet betrouwbaar"):** Jordi bepaalt de lat; toon hem elke gemaakte versie op één vel (ook wat Claude of een keurder afkeurt) en pas daarna alleen aan wat hij noemt. Iconen: ICOON_WERKWIJZE §0 nr. 20–21.
- **"Rustig" = verknald (Jordi, 27 nov: "nieuwe regel, als je iets 'rustig' vindt is dat een ander woord voor hertekend naar pixelblur en dus compleet verknald"):** nooit iets rustiger/egaler/opgeschoond maken of vragen, ook niet in een makeropdracht; drukte oplossen = per pixel tegen het model meten.
- **Overige graphics zijn minder belangrijk dan frontsprite 1 (Jordi, 27 nov: "ik vind alle extra designs allemaal net wat minder belangrijk dan de frontsprite 1, dus lichte afwijkingen zijn geen ramp"):** rug, frame 2, icoon, overworld en shiny: lichte afwijkingen van het model mogen; weinig rondes. Proefserie in `docs/concept/sprites/graphics_proef/`.
- **Zelfstandig werken (Jordi, 27 nov: "ga aub werken zonder overal mijn goedkeuring voor te vragen"):** bij de overige graphics zelf door: maker → eigen controle → keurder; alleen eindresultaten en echte keuzes aan Jordi.
- **Prompts altijd in de chat (Jordi, 27 nov: "zou je prompts altijd in de chat willen zetten"):** elke Gemini-prompt voor Jordi volledig in het chatbericht zetten (codeblok per prompt), niet alleen in een bestand.
- **Model = overnemen, nooit hertekenen (Jordi, 15 nov: "moet ik dat in elk gesprek opnieuw aangeven?"):** de sprite is de verkleining van het model zelf, alleen technisch opgeschoond; staat bovenaan SPRITE_KERN en moet letterlijk in elke makeropdracht.
- **SPRITES: lees eerst `docs/lessen/SPRITE_KERN.md` (één pagina, alle lessen samengevat) en geef dat bestand aan elke sprite-agent mee.** De andere spritebestanden zijn naslag. "Pokémon designen is geen cirkels en driehoeken werk."
- **Volgorde sprites (Jordi, 5 nov):** "frame 2, rugsprite, icoon, shiny, naam en data allemaal later, ook in het vervolg, we bouwen eerst designs met sprites". Per nieuwe Pokémon eerst alleen ontwerp + frontsprite tot af; de rest pas in een latere, aparte fase voor alle soorten samen.
- **Pokémon ontwerpen (Jordi, 23 okt):** elk ontwerp van een nieuwe Pokémon (fakemon, regional form, sprite) gebeurt met de Dragonfly Cave-gidsen in het achterhoofd: `docs/lessen/FAKEMON_DESIGN.md`, `docs/lessen/SPRITING.md` en de bronnen in `docs/lessen/bronnen/` (*Making Fake Pokémon* en *Spriting Guide*). Geef ze aan elke ontwerp- of sprite-agent mee. Maatstaf: **Cuyby** (ronde 3) is een geslaagde fakemon; referenties in `docs/concept/ontwerp/referenties/`. **Volg de vaste werkwijze bovenaan FAKEMON_DESIGN.md** (ontwerp → silhouet op echt skelet → sprite + checklist → onafhankelijke keuring vóór Jordi → alleen benoemde reparaties; doel ≤ ±5 rondes).
- Merk je een nieuw designprincipe op, stel het eerst aan Jordi voor en voeg het pas na bevestiging toe aan dit bestand.

## Speelervaring
- Filosofie à la Shin Megami Tensei / Slay the Spire: gevechten mogen pittig zijn, maar de speler krijgt veel tools en mogelijkheden om ze op te lossen.
- Move-aanpassingen gebeuren per move; er is geen algemene regel (zoals "altijd 100% bijeffect").

## Quality of life
- **De game respecteert de tijd van de speler.** Pokémon is een JRPG vol herhaling; schrap die herhaling zodat speed-up-knoppen niet nodig zijn. Animaties (aanvallen, schermtransities) zijn tof en blijven; wachttijden, overbodige teksten, ja/nee-vragen en minigames gaan eruit.
- **Nooit grinden** (Jordi, 9 okt): de EXP-opbrengst moet het hoofdpad haalbaar maken zonder grinden; de extra content (sidequests, zijgebieden) is het alternatief voor grinden en geeft marge; variatie in teams aanmoedigen (completionists met meerdere parties mogen niet ver boven de curve uitkomen). Meten met `tools/grounded/levelcurve.py`.
- Wat al gedaan is (lijst): `docs/QOL.md`.
- Bewust níet: Exp. Share als Key Item, pc in het menu, type-effectiviteit altijd tonen, zwakke encounters ontlopen (zwakkere routes afzoeken kan een bewuste keuze zijn), uitleg van de laatst-gebruikte-bal-knop, een echte levelcap.

## Zelflerend werken
- Leer van elke sessie en word steeds beter in het meebouwen aan deze rom. Voeg **zelf, zonder het te vragen**, aan het eind van een stuk werk nieuwe lessen toe in het passende bestand in `docs/lessen/` (zie hieronder): fouten die je maakte, feedback van Jordi, valkuilen in de code/tools en testtrucs die werkten. Kort, één regel per les; verouderde lessen bijwerken of schrappen.
- Alleen **designprincipes** (smaak, spelregels, humor) eerst aan Jordi voorleggen (zie Vaste regels). Technische en werkwijze-lessen mag je direct opschrijven.

## Lessen
Algemene lessen staan hieronder; de rest is per onderwerp opgesplitst. **Lees het passende bestand vóór je aan dat onderwerp begint** (niet allemaal tegelijk):
| Onderwerp | Bestand |
|---|---|
| Kaarten, tilesets, events, routes/grotten/steden bouwen | `docs/lessen/KAARTEN.md` |
| Sprites, trainerfoto's, vormen, kleurvarianten | `docs/lessen/GRAPHICS.md` |
| Stappen + commando's / naslag sprites | `SPRITE_WERKWIJZE.md` (compact: Checklist, stappentabel en commando's); naslag alleen bij twijfel: `SPRITE_NORM.md`, `SPRITE_OPDRACHT.md`, `SPRITING.md`, `FAKEMON_DESIGN.md`, `FAKEMON_CHECKLIST.md`, `naslag/RETRO_*.md`, `SPRITE_REVIEW.md`, `naslag/SPRITE_WERKWIJZE_oud.md` |
| **Pokémon-sprites en -ontwerp (ALTIJD EERST)** | **`docs/lessen/SPRITE_KERN.md`** (één pagina; meegeven aan elke sprite-agent); ontwerp uit Gemini: ook `GEMINI.md` |
| **Party-iconen bouwen (verplicht volgen)** | **`docs/lessen/ICOON_WERKWIJZE.md`** (enige bron, 16 dec; alle andere icoonbestanden zijn naslag); werkvoorraad `docs/concept/sprites/icoon_pijplijn/WACHTRIJ.md` |
| **Overworldsprites bouwen (verplicht volgen)** | **`docs/lessen/OVERWORLD_WERKWIJZE.md`** (Gemini-route) |
| C-code: gevechten, UI, eigen schermen, scripts | `docs/lessen/CODE.md` |
| Transities, klasse-intro's, films | `docs/lessen/INTROS.md` |
| Muziek en samples | `docs/lessen/MUZIEK.md` (+ `tools/grounded/MUZIEK.md`) |
| Emulatortests, saves | `docs/lessen/TESTEN.md` |
| Agents, git, merges | `docs/lessen/AGENTS.md` |
| Trainers, wilde Pokémon, revisies, moves, flags, levelcurve | `docs/lessen/TRAINERS.md` |
| Ungrounded-systemen die eruit zijn (Spire, Stadium, Spacetime) | `docs/lessen/NAASLAG.md` |

- **Immersie telt voor Jordi:** alleen dingen die in de wereld kloppen (geen Reshiram-beeld als Reshiram niet in de game zit; dieren die echt in koud zoet water leven; bloemen alleen waar het plausibel is). Bij twijfel kort uitleggen of voorleggen.
- **ROM-ruimte: nu ±17,9 MB vrij** (laatste meting in `docs/concept/STAND_TECHNIEK.md`; meten: `grep "__rom_end = " pokeemerald.map`, vrij = 0x0A000000 − dat). Ongebruikte Mega/Gmax-vormen wijzen naar de basisvorm (cry_tables.inc, graphics/pokemon.h); graphics zijn al `smol`. Kosten (uit Ungrounded): gebieden 5–15 KB per kaart, muziek op stock-instrumenten 20–50 KB, met eigen samples 100–400 KB; een filmintro kost ±180–220 KB (20 fps). Grover (STEP 4–6, lagere `budget`) of eerst ongebruikte samples opruimen. INCBIN-paden voluit schrijven (geen stringconcatenatie in macro's).
- **Types, abilities en evoluties altijd uit de repo** (`src/data/pokemon/species_info/`, `types_info.h`), nooit uit het geheugen of van internet: veel soorten zijn herzien (Parasect is Ghost/Grass, Toxicroak evolueert tot Lumineon, Ludicolo heeft geen Swift Swim). Jordi 18 okt: "gebruik de repo-documentatie".
- **Compat-voorstellen van agents** controleren tegen de repo-types vóór je ze aan Jordi voorlegt (Gyarados "Dark", Clefable "Flying" waren fout).
- **Max. 3–4 agents tegelijk** en geef agents het relevante lessenbestand mee in hun opdracht (zie AGENTS.md).

## Bouwen en testen
- Bouwen: `make -j4` (moet zonder fouten slagen vóór elke push).
- `make check` (CI-job `build`) faalt ook op `main`, met honderd-en-zoveel tests die de bewust gewijzigde mechanics en soorten niet meer verwachten. Nieuwe failures ten opzichte van `main` zijn wel een probleem; meld de bekende failures niet aan Jordi.
- **Klaar = naar `main` (Jordi, 18 dec: "zorg er ook voor dat ik niet meer handmatig hoef te zeggen telkens dat het naar main gaat als iets klaar is"):** werk op een branch; is een stuk werk af (bouwt, changelog, Stand van zaken), merge het dan zelf naar `main` en push, zonder te vragen en zonder PR. Haal eerst `main` binnen (`git fetch origin main` + merge); conflicten oplossen en melden, nooit force-pushen.
- Testen: `python3 tools/grounded/maptools/testrom.py` (zie `docs/lessen/TESTEN.md`); testkaart `warp MAP_TEST_MAP, x, y`; testmon Mewtwo lv 100 met Dark Pulse/Psychic/Thunderbolt/Ice Beam en alle badges. `data/scripts/debug.inc` nooit committen.
- Afronden: `make -j4` slaagt (bij alleen documenten mag dit over) → changelogsectie → Stand van zaken bijwerken (kort) → commit, merge naar `main` en push. Geen ROM tenzij gevraagd.

## Dialogen (Dialoogstudio)
- Jordi's Dialoogstudio: https://claude.ai/artifact/LP3qyGyvhaj6p5GS32Gjxz. Werkwijze ('verwerk de dialogen', import/export): `docs/lessen/NAASLAG.md` (onderaan). Na de Hoenn-opruiming verwijst hij naar verdwenen labels; niet automatisch bijwerken.

## Sessies en overdracht
- **Takenlijst:** `TODO.md` (fases van het skelet en daarna). Afgeronde taken daar weghalen en in de changelog zetten.
- Elke sessie begint vers; dit bestand is het geheugen. Werk **Stand van zaken** bij aan het eind van elk afgerond stuk werk (in dezelfde commit).
- Commit, merge naar `main` en push na elk afgerond stuk, met een changelogsectie in `CHANGELOG.md` (nieuw project: versies 0.0.x tijdens het skelet).

## Stand van zaken
Kort houden; details per soort in de SPEC's, oude lange versie in `docs/concept/sprites/STAND_ARCHIEF.md` (naslag).
- **Fase: concept + skelet** (23 okt). Concept: `docs/concept/CONCEPT.md` (index van alle conceptdocumenten). Regiokaart variant 3. Dex ±445 soorten + Mew/Mewtwo/Zarude.
- **Namen: `docs/concept/NAMEN.md` is de enige naamlijst** (137 soorten met frontsprite, met type en spritepad). Altijd die namen gebruiken (zie Vaste regels); "naam open" elders is verouderd.
- **Frontsprites: 137 af**, allemaal op het overzichtsvel `docs/concept/sprites/showcase/frontsprites_af.png` (`maak_vel.py` leest NAMEN.md; nieuwe soort = rij in NAMEN.md + vel opnieuw maken). Indeling (Jordi, 21 nov): New (lijnen op volgorde) → Evolutions of existing Pokémon → Regional forms / convergent → Legendaries. Per soort: `docs/concept/sprites/<map>/SPEC.md` (naam bovenaan) en `af/`.
- **Rollen:** starters Palpaca → Llamauler → Cholucha (Fighting), Bandolingo → Coathief → Vigiloot (Dark), Nocticue → Moonkey → Curiqui (Psychic); regional birds Kiskiddo → Princadee → Sunperor; electric rodent Zapacha; early route bug Tillegs → Harvestilt; pseudo's Sputnot → Orbiwatch → Cosmodome (Steel/Cosmic) en Stellet → Supernyx → Singulord (Dragon/Cosmic); legendaries Kunturay, Pumakay, Yakuray (Pacha-trio) + Mamallpa (opper), Regiaqua, Regicosmo.
- **Open bij soorten** (staan in de SPEC's): o.a. evolutiemethodes (Solclipse met Lunatone in het team?, Krickestro, Alphyena, Blobble), Volugo/Batango "of fase 2 evolved in 3 of naast elkaar komen te staan" (Jordi), Hitmonchan (regional) Ice of Ice/Fighting.
- **Nog te ontwerpen:** `TODO.md` → Ontwerpen. Nieuw type **Cosmic** besloten (12 nov), uitwerking in `CONCEPT.md` + TODO.
- **Overige graphics** (frame 2, rug, icoon, shiny, overworld): fase gestart 27 nov, alles in `docs/concept/sprites/graphics_proef/` (`PLAN.md`, `OVERDRACHT.md`). Werkwijzen: frame 2 `frame2_studie/STUDIE.md` §12; rug `rug_icoon_studie/STUDIE.md` §8; overworld `docs/lessen/OVERWORLD_WERKWIJZE.md` (alleen legendaries, Huacasa en statics); shiny-voorstellen alle 129 wachten op Jordi. Frame 2 (18 dec): alle script-frame 2's af en goedgekeurd (`frame2/batch_a`–`batch_e`, `frame2/af/`); 54 soorten via Gemini (Soulibri had er al een; alle 54 af (batch 01–10, Poliwag per script); **frame 2 helemaal af en goedgekeurd**; eigen animaties voor alle legendaries gekozen (Regiaqua armen omhoog in `batch_b/animids.txt`) en Hitmonchan (shoryuken met sneeuwvlokken), code zit in de ROM (`ANIM_FU_*`, v0.0.1140), per soort aanzetten zodra de soort in de ROM zit (`frame2/af/animids.txt`); rugsprites: simpel houden, legendaries uitzondering (Kunturay rug ook rood-goud gloed + zonneflits), omzetting `frame2/gemini/batch_01/rooster64.py` + `omzet.py`), prompts in `pakketten/FRAME2_GEMINI.md` en op de telefoonpagina https://claude.ai/artifact/HMPWWuqrgTrXTC3ckawBZu.
- **Game en battle sim lopen altijd parallel (Jordi, 18 dec: "Sowieso lopen deze altijd parallel"):** alles wat in de game komt, komt ook in de battle sim (zelfde bron; `make -j4` én `make battlesim -j8` moeten bouwen).
- **Battle sim (17 dec): raamwerk af**, aparte ROM uit dezelfde bron (`make battlesim -j8` → `pokeemerald-sim.gba`): random/team-gevechten, teambouwer (pc-box 1–6), 113 Ungrounded-teams (Stadium-pool) met vervanging van ontbrekende soorten, typeblokjes. Alles in `docs/battle_sim/BATTLE_SIM.md`; sim-code alleen in `src/battle_sim.c` + 4 haakjes met `BATTLE_SIM`.
- **Party-iconen (17 dec): alle 137 af** (`icoon_pijplijn/WACHTRIJ.md`). Jordi: misschien gaat hij hier later nog verder aan zitten, maar voor nu heeft hij er genoeg aan. Methodiek: `docs/lessen/ICOON_WERKWIJZE.md`.
- **Sprites opknappen (Jordi, 24 nov):** maatstaf Dundragoon, Princadee, Zapacha, Skinguin + echte Gen 3 (`anim_front_gba.png`; `anim_front.png` is Gen 4/5-stijl); later een opknapronde (`TODO.md`). Feedback: `docs/concept/sprites/FEEDBACK.md`.
- **Ideeënronde 8–10 nov:** besluiten in `POKEMON.md` → "Besloten in de ideeënronde"; overzicht bovenaan `IDEEEN.md`. Dudunsparce uit de ROM (`FU_DUDUNSPARCE`), Pincurchin terug in de dex.
- **Muziek staat op pauze** (feedback in `docs/concept/MUZIEK.md`; instrumentenset `fu_samples.py`, schetsen songs 611–616).
- **Tilesets:** `tilesets/` (assetbibliotheek); La Paz + altiplano ronde 2 wacht op Jordi.
- **Techniek (±17,9 MB vrij):** Ungrounded-muziek, intro's/films, Hoenn-wereld en Pokémon buiten de dex zijn eruit (`docs/concept/STAND_TECHNIEK.md`, `PLAN_HOENN_ERUIT.md`). Skelet: StartTown, Pokémon Center, Mart, stock-huizen, TestMap; overgangsheader `map_compat.h` + stubs. **Stap 8 (Frontier/Union Room/Contests/Secret Bases/Trainer Hill weg?) wacht op Jordi.** Expansion **1.17.1** (v0.0.10). Soorten aan/uit: `include/config/species_enabled.h`.
- **Save-data:** nieuwe velden alleen achteraan SaveBlock1 (na `bagItems`). Oude saves werken niet meer.
- **Grenzen:** flags via `FLAG_GROUNDED(n)`, trainer-id's max 1199, max 128 kaarten per kaartgroep (zie `docs/lessen/TRAINERS.md`, `KAARTEN.md`). Emulator: `python3.11` (mgba).
