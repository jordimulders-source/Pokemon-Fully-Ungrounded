# Kreten: studie en voorstel (17 dec)

Jordi (17 dec): "We moeten nog cries gaan maken, doe er studie naar al bestaande cries en kijk hoe we dit het beste kunnen gaan doen."
Eerder (19 nov, `IDEEEN.md` → Kreten): "Ik wil liever geen bestaande kreten vervormen, maar dat komt op een ander moment. Latere generatie kreten gebruiken soms geluiden die op echte dieren lijken."

## 1. Hoeveel kreten zijn er nodig
Overzichtsvel (139 soorten): New 80, Evolutions of existing 14, Regional/convergent 37, Legendaries 6.
- **Regional forms** hebben in de echte games **dezelfde kreet als de gewone vorm** (Alola, Galar, Hisui). Dat is geen vervorming, gewoon hergebruik. Vraag aan Jordi: geldt dat hier ook, of krijgen de convergente lijnen (Dustly-lijn, Uyuni-Silicobra/Salticonda) en de grote regionals een eigen kreet?
- Zonder regionals: **±100 nieuwe kreten**.

## 2. Wat de bestaande kreten zijn (gemeten, 1.161 bestanden)
Meettool: `python3 tools/grounded/kreten/analyse.py [naam ...]`.

| | Gen 1–3 (392) | Gen 4+ (665) |
|---|---|---|
| Rate | 10.512 Hz, 8-bit | 13.379 Hz, 8-bit |
| Duur (p10 / mediaan / p90) | 0,39 / 0,73 / 1,21 s | 0,66 / 1,37 / 2,20 s |
| Lettergrepen (energiepieken) | meestal 1, soms 2 | meestal 1, tot 4 |
| Helderheid (spectraal zwaartepunt, mediaan) | 1.730 Hz | 2.030 Hz |
| Ruisigheid (flatness, mediaan) | 0,53 (korrelig, synth + ruis) | 0,41 (meer toon, meer dierachtig) |

- **Evolutielijnen** (20 starters/pseudo's gemeten): fase 3 duurt mediaan **2× zo lang** als fase 1 en is **±25 % donkerder**. Vaak zit hetzelfde motief in de hele lijn (Gen 1 bouwde kreten zelfs uit ±38 basiskreten met andere toonhoogte/lengte).
- **De engine gebruikt de kreet op meer manieren** (`src/sound.c`): dubbelgevecht = alleen de eerste ±0,33 s, flauwvallen = lager, zwak = iets lager, Growl en Hyper Voice spelen hem **achterstevoren**, Roar knipt hem. Dus: het herkenbare deel moet in de eerste 0,3 s zitten, en achterstevoren mag hij niet raar klinken.
- **Ruimte:** gecomprimeerd ±7 KB per seconde (Pikachu 4 KB, Garchomp 6 KB, Rillaboom 10 KB). 100 kreten van ±1,2 s ≈ **0,8 MB** (laatste meting ±17,9 MB vrij, `STAND_TECHNIEK.md`; ruimte is nu geen punt). Kreten niet verlagen naar 10.512 Hz (Jordi, `MUZIEK.md`).

## 3. Mogelijke werkwijzen
| | Hoe | Plus | Min |
|---|---|---|---|
| A. Synthese (Claude, Python) | toon + ruis + filters, zoals de oude kreten | vrij van rechten, past bij Gen 3-korrel, per lijn één motief | klinkt snel "nep" bij dieren; Claude kan zelf niet luisteren |
| B. Echte dierengeluiden + bewerken | opnames (CC0/public domain) lagen, toonhoogte, knippen | precies wat Jordi noemde (latere gens lijken op echte dieren); veel soorten zijn Zuid-Amerikaanse dieren (viscacha, potoo, hoatzin, kolibrie) | rechten per opname nakijken; sites als xeno-canto zijn meestal *NonCommercial/ShareAlike*; downloaden kan hier niet (netwerk) → Jordi levert aan |
| C. AI-geluid (zoals Gemini bij de sprites) | Jordi genereert in een geluidstool, Claude zet om en knipt | snel, veel varianten, Jordi kiest | voorwaarden van de tool; vaak te "filmisch", moet kort en droog worden |
| D. Eigen stem | Jordi neemt geluiden op, Claude bewerkt | uniek, gratis | veel bewerking nodig |

## 4. Voorstel
1. **Jordi levert de grondstof (B of C), Claude doet de afwerking**, zoals bij de sprites: Jordi kiest het geluid, Claude maakt er een kreet van en verandert niet meer dan nodig.
2. **Synthese (A) alleen waar het van nature past:** machines en digitaal (Flytron, Buzzquito, satelliet-lijn (Sputnot), glitch-lijn), kosmisch (ster-pseudo), geesten.
3. **Vaste afwerking** (`tools/grounded/kreten/naar_gba.py`): mono, stilte eraf, 13.379 Hz, 8-bit, luidheid gelijk aan de bestaande kreten, korte fade-out; met `--dubbel` ook de dubbelgevecht-versie om te controleren.
4. **Regels per kreet** (uit de meting): 0,4–1,5 s (fase 1 kort, eindvorm ±2× zo lang en donkerder; legendaries mogen tot ±2,5 s); 1–2 lettergrepen, het kenmerk in de eerste 0,3 s; één motief per evolutielijn; ook achterstevoren aanhoren.
5. **Alle versies aan Jordi**, per soort een paar varianten (wav's + de dubbel-versie); Jordi bepaalt de lat.
6. **Proef:** drie soorten van verschillende aard: één dier (Zapacha), één machine (Sputnot) en één legendary (Kunturay). Daarna de werkwijze vastleggen en de rest per lijn doen.
7. Inbouwen pas als de soorten zelf in de ROM komen (naam/data-fase): wav in `sound/direct_sound_samples/cries/`, label in `direct_sound_data.inc`, `cry_tables.inc` (ook de reverse-tabel), `include/constants/cries.h`, `.cryId` in de soortdata.

## Jordi (17 dec)
- Over punt 1 van het voorstel: "1 is niet mogelijk", "Ja ik heb geen bronmateriaal". Grondstof aanleveren door Jordi valt af.
- Jordi: "Daarnaast zijn ze vgm ook niet op bronnen gebaseerd" (over de echte kreten). Klopt met de meting: Gen 1–3 zijn synthese (Game Boy-geluidschip, korrelig, veel ruis); latere kreten zijn sounddesign, geen herkenbare dierenopnames.

## Open vragen voor Jordi
- Welke grondstof: echte dierengeluiden (B), AI-geluid (C), eigen stem (D), of gemengd?
- Regional forms dezelfde kreet als de gewone vorm (zoals de echte games)?
- Mag de proef met Zapacha, Sputnot en Kunturay?

## Proef synthese (17 dec)
Jordi: "Ja, maak de proef met synthese". Bestanden in `docs/concept/kreten/proef/` (bouwen: `python3 docs/concept/kreten/proef/maak_proef.py`; bouwstenen `tools/grounded/kreten/synth.py`). Per variant ook `_dubbel.wav` (wat in een dubbelgevecht klinkt). `alles_achter_elkaar.wav` = alle negen in de volgorde hieronder.

| Variant | Wat | Duur | ROM |
|---|---|---|---|
| zapacha_a | "pi-tsjuu": korte piep + lange piep die opklimt en wegzakt, met vonkjes | 0,66 s | 4,5 KB |
| zapacha_b | snelle fluittriller die eindigt in een zap | 0,76 s | 5,2 KB |
| zapacha_c | "tsjie-tsjie!": twee scherpe fluitjes met geknetter (alarmroep) | 0,60 s | 4,1 KB |
| sputnot_a | bliep-bliep-bliep zoals het echte Spoetnik-signaal, laatste hoger | 0,41 s | 2,8 KB |
| sputnot_b | metalige ping die oprijst, met radiokraak | 0,50 s | 3,4 KB |
| sputnot_c | "boe-diep": twee elektronische tonen die omhoog glijden | 0,53 s | 3,6 KB |
| kunturay_a | grote roofvogelkrijs "krie-aaah", octaaf eronder, vuurgeknetter | 1,87 s | 12,6 KB |
| kunturay_b | korte schreeuw + lange dalende roep (tweedelig) | 1,87 s | 12,6 KB |
| kunturay_c | plechtig, koorachtig in drie lagen, zwelt aan en zakt weg | 2,14 s | 14,5 KB |

Gemeten: luidheid gelijk aan de bestaande kreten (rms ±0,26); duur en helderheid binnen het bereik van vergelijkbare soorten (Pachirisu/Emolga, Klink/Porygon, Lugia/Yveltal). Toon is wat zuiverder dan Gen 1–3 (minder ruis), vergelijkbaar met Gen 4+. Claude kan niet luisteren: het oordeel is aan Jordi.

### Ronde 2 Kunturay (17 dec)
Jordi: "Ok dit gaat wel lukken, zitten al wat goede tussen. Kunturay is veel te spookachtig alleen."
Oorzaak (vermoedelijk): langzaam vibrato, klinkerachtige/koorachtige klank en lang wegzakken. Ronde 2 zonder die drie: scherpe aanzet, rauwe raspklank, sis en geknetter, kort afgebroken. Zapacha en Sputnot ongewijzigd.

| Variant | Wat | Duur |
|---|---|---|
| kunturay_d | roofvogelkrijs "krii-èh": korte uithaal + langere rauwe krijs | 1,24 s |
| kunturay_e | lagere, korrelige brul-krijs (richting Moltres/Ho-Oh) | 1,50 s |
| kunturay_f | "kie-kie-KIEEE": drie oplopende roepen, de laatste lang en rauw | 1,25 s |

`kunturay_ronde2_achter_elkaar.wav` = d, e, f. Versies a–c blijven staan.

### Ronde 3 Kunturay (17 dec)
Jordi: "Kunturay mag epischer en voller, beetje glimmend geluid". Over Zapacha/Sputnot: "Moet ik nog over nadenken."
Basis = ronde 2 (d → g, e → h, f → i). Voller: laag een octaaf eronder + kwint erboven. Episch: langer, grotere toonsprong. Glimmend: fonkelende hoge belletjes (korte FM-pings) + dunne hoge laag met snelle zweving.

| Variant | Wat | Duur |
|---|---|---|
| kunturay_g | d episch: uithaal + lange volle krijs met glans | 1,66 s |
| kunturay_h | e episch: lage brul-krijs die openbreekt naar boven, glans zwelt mee | 1,90 s |
| kunturay_i | f episch: drie oplopende roepen, de laatste groot en glimmend | 1,66 s |

`kunturay_ronde3_achter_elkaar.wav` = g, h, i.
- Les: een gedeelde bouwsteen (`synth.py`) aanpassen kan al gehoorde versies veranderen; na elke wijziging `git status` op de proef-wav's controleren.

### Referentie latere gens (18 dec)
Jordi: "Hmm ben nog niet tevreden. Laat eens wat cries uit de latere gens horen, zodat ik weet wat er mogelijk is. Bij voorkeur een paar langere". `referentie_latere_gens.wav` (`docs/concept/kreten/`): Yveltal, Lunala, Solgaleo, Dialga, Zacian, Koraidon, Miraidon, Eternatus, Calyrex, Corviknight, Talonflame, Decidueye, Cetitan (1,4–4,0 s, uit de repo).

### Waarom de latere kreten voller klinken (18 dec)
Jordi: "Ja deze zijn echt veel voller dan Kunturay. Denk je dat het ook mogelijk is om dit soort geluiden te maken? Ik neem aan dat dit vergelijkbaar is met ons area zero theme uit ungrounded, samples? Of is het wel echt native gba geluid."
- Alle kreten zijn samples (8-bit PCM die de GBA afspeelt), net als de Area Zero-aria. Gen 4+ zijn studiogeluiden van DS/Switch, verkleind naar 13.379 Hz. De GBA is dus niet de grens; de bron is dat.
- Gemeten (gelijktijdige pieken in het spectrum, mediaan per frame): Kunturay g/h 9; Decidueye 18, Eternatus 32, Yveltal 48, Corviknight 74, Lunala 90 (Koraidon 10, maar 76 % energie onder 300 Hz). Onze kreten zijn ook constant luid (92–98 % van de tijd binnen 10 dB van de piek), de echte bewegen meer (47–88 %).
- Dus voor voller: veel meer lagen tegelijk (ontstemde en niet-harmonische boventonen, ruisbanden), meer dynamiek (aanzwellen, stoten), galm en meer laag.

### Ronde 4 Kunturay (18 dec)
Jordi: "Ja, maak een nieuwe ronde Kunturay. Ik zou een beetje een Ka-whuuuu-huu geluid willen. Echt zoals de legendaries die je stuurt, maar dan niet per se een focus op de vuur geluiden van een talonflame oid, maar wat meer glimmend if that makes sense".
Opbouw: "Ka" (klik + korte a) → "whuuuu" (glijdt vanuit u omhoog, houdt, zwelt aan) → "huu" (adem + dalende u). Per lettergreep: 7 ontstemde zaagtanden + octaaf eronder + kwint, klinkerformanten, sub-laag, glans (fonkelende klokboventonen), helderheid, galm. Geen vuur.

| Variant | Wat | Duur | Bandverdeling % (<300/–1k/–3k/>3k) | Pieken |
|---|---|---|---|---|
| kunturay_j | midden | 2,11 s | 15 / 56 / 27 / 2 | 18 |
| kunturay_k | hoger, meer glans (vogeliger) | 2,13 s | 16 / 30 / 45 / 10 | 22 |
| kunturay_l | lager en zwaarder, meer laag | 2,12 s | 17 / 72 / 10 / 1 | 16 |

Was ronde 3: 9 pieken; referenties 18 (Decidueye) tot 90 (Lunala). Meten: `tools/grounded/kreten/volheid.py`.
- Les: lagen eerst op eigen luidheid zetten en dan mengen; zonder dat overstemde het laag alles (eerste poging: 69–78 % onder 300 Hz, 4–7 pieken).

### Analyse legendary-kreten + ronde 5 Kunturay (18 dec)
Jordi: "Nee ik vind het nog niet vol genoeg. K komt in de buurt ja. Analyseer de legendary cries nog wat meer. Voor mn gevoel gebeurt daar echt veel meer nog".
Spectrogrammen: `docs/concept/kreten/spectrogrammen_ronde5.png` (tool `tools/grounded/kreten/spectrogram.py`). Wat er gebeurt:
- **Ruisbed onder alles** (Yveltal, Lunala, Eternatus): het hele spectrum staat vol "lucht", de tonen steken erbovenuit.
- **Lagen die los van elkaar bewegen** (Yveltal): hoge lijnen dalen terwijl andere stijgen. Bij K bewoog alles evenwijdig, als één stem.
- **Snelle glijders bij de inzet** (Lunala, Dialga): een schuine streep omhoog door het hele spectrum.
- **Schuine strepen / schuivende boventonen** (Solgaleo): niet-harmonische lagen die meeschuiven.
- **Korrelige textuur** (Eternatus) en **omslagen halverwege** (Dialga: plots een ander geluid).
- Zacian en Calyrex zijn juist schoon (weinig lagen, sterke grondtoon + vibrato).

Ronde 5 = K + die vijf dingen (ruisbed, tegenbewegende lijnen, glijder bij "whuu", frequentieverschoven kopie, korrels) + extra laag (anders ±7 % onder 300 Hz).

| Variant | Wat | Duur | Banden % | Pieken |
|---|---|---|---|---|
| kunturay_m | K + alles in balans; stem blijft boven het ruisbed | 2,28 s | 30 / 25 / 34 / 11 | 28 |
| kunturay_n | meer lucht en glijders (richting Lunala) | 2,26 s | 23 / 18 / 39 / 21 | 44 |
| kunturay_o | meer schuivende lagen en tegenbeweging (richting Solgaleo/Yveltal) | 2,34 s | 28 / 21 / 40 / 11 | 30 |

Ter vergelijking K: 16 / 30 / 45 / 10, 22 pieken; Yveltal 20 / 42 / 29 / 8, 48 pieken.

### Terug naar de tekentafel (18 dec)
Jordi: "Nee dit wordt er niet beter op. Dat druppel geluid past ook niet helemaal. Even terug naar de tekentafel. Het nadeel is dat je met deze cries zeker niet geluiden kan onderscheiden zoals dat met een midi wel kan? Bijv Lunala heeft veel meer dat volle geluid waar ik naar op zoek ben".
- Klopt: een kreet is één gemengde opname (zoals een mp3), geen losse sporen/noten zoals een midi. Lagen eruit halen kan niet; alleen afleiden uit het spectrum.
- "Druppel geluid" = de korrels uit ronde 5 (vervallen).
- Lunala groot bekeken (`lunala_spectrogram_groot.png`): het volle zit niet in ruis maar in **heel veel dicht op elkaar liggende tonen** over het hele spectrum (fijne horizontale streepjes van laag tot hoog), met heldere banden rond 2–3 kHz en 4–5 kHz; een zwiepende glijder aan het begin; ±1,2 s even luid, dan ±0,4 s uitsterven. Ronde 5 ging met het ruisbed dus de verkeerde kant op.

### Ronde 6 Kunturay: Lunala-aanpak (18 dec)
Jordi: "Ja, maak een nieuwe ronde zoals Lunala".
Stem van K ("Ka-whuuuu-huu") + een dicht tonenpakket: 28–48 licht ontstemde stemmen op grondtoon, octaaf en duodecime, die elk in hun eigen tempo naar binnen zwiepen (de gebogen strepen aan het begin van Lunala); heldere banden 2,3–2,8 kHz en 4,2–4,8 kHz; snel erin, vlak, 0,4 s uitsterven. Geen ruisbed, geen korrels (druppels). Eerste poging was te donker (pakket op 105–185 Hz, het volle zat onder 1 kHz); p en q daarna omhoog gezet en het laag eruit gefilterd zoals bij Lunala.

| Variant | Wat | Banden % (<300/–1k/–3k/>3k) | Pieken |
|---|---|---|---|
| kunturay_p | dicht pakket in het midden-hoog, in balans | 4 / 24 / 57 / 15 | 41 |
| kunturay_q | nog dichter en helderder, pakket hoger | 3 / 19 / 61 / 17 | 38 |
| kunturay_r | zelfde aanpak maar mét laag (alternatief) | 44 / 23 / 27 / 7 | 24 |

Lunala: 1 / 9 / 60 / 29, 90 pieken. Spectrogrammen: `spectrogrammen_ronde6.png`. Verschil dat overblijft: bij Lunala lopen de streepjes meer door elkaar (meer spreiding), bij ons zijn het nog nette evenwijdige reeksen.

### Ronde 7 Kunturay: stem en pakket in sync (18 dec)
Jordi: "Q komt in de buurt, maar het lijken nu net iets teveel twee cries langs elkaar heen, misschien de twee geluiden iets meer in sync?" Daarna: "En probeer toch nog een variant die nog voller is ook", "Als a/b test".
Oorzaak in Q: het pakket had een eigen toonverloop en een eigen vlakke luidheid. Nu volgt het de stem (octaaf eronder; grondtoon/octaaf/duodecime vallen samen met de tonen van de stem) en zwiept het in bij "whuu".

| Variant | Wat | Pieken |
|---|---|---|
| kunturay_s | pakket volgt alleen de toonhoogte van de stem | 48 |
| kunturay_t | volgt toonhoogte én luidheid per lettergreep (Ka / whuu / huu) | 51 |
| kunturay_u | als t, pakket sterker dan de stem (smelt meer samen) | 52 |
| kunturay_v | **A/B met t**: zelfde sync, nog voller (2× stemmen, 2× spreiding, 4e/5e boventoonlaag, iets meer galm) | 68 |

`kunturay_ronde7_achter_elkaar.wav` = s, t, u; `kunturay_ab_t_v.wav` = t, dan v. Spectrogrammen: `spectrogrammen_ronde7.png`.

### Varianten op V (18 dec)
Jordi: "V is voller, ga daarop verder, behoud deze versie ook en maak nog een paar varianten". V blijft ongewijzigd (`kunturay_v.wav`).

| Variant | Wat | Pieken |
|---|---|---|
| kunturay_v | het origineel (bewaard) | 68 |
| kunturay_v_voller | 1,5× stemmen, meer spreiding, 6e/7e boventoonlaag | 81 |
| kunturay_v_glans | heldere banden sterker | 71 |
| kunturay_v_laag | laag pakket een octaaf onder de stem erbij (lijf) | 49 |
| kunturay_v_ruimte | langere, sterkere galm (2,48 s) | 71 |
| kunturay_v_stem | "Ka-whuuuu-huu" duidelijker vooraan | 53 |

`kunturay_v_varianten_achter_elkaar.wav` = in deze volgorde.

### Kunturay af (18 dec)
Jordi: "Doe maar ruimte committen". Gekozen: `kunturay_v_ruimte` → `docs/concept/kreten/af/kunturay.wav` (+ `kunturay_dubbel.wav`). Bouwen: `kunturay_v_ruimte()` in `proef/maak_proef.py`. Inbouwen in de ROM pas als Kunturay zelf in de ROM komt (stappen: §4 punt 7).
- **Werkwijze die werkte (voor de andere legendaries):** stem met lettergrepen ("Ka-whuuuu-huu") + dicht pakket van ±100 licht ontstemde stemmen dat de toonhoogte en luidheid van de stem volgt (octaaf eronder, boventoonlagen 1–5), heldere banden 2–3 en 4–5 kHz, laag eruit gefilterd zoals Lunala, galm 0,4 / staart 0,8 s. Niet: ruisbed, korrels (druppels), vibrato/koorklank (spookachtig), pakket met een eigen verloop (twee cries langs elkaar).

### Werkwijze per kreet (Jordi, 18 dec)
Jordi: "Nee ik wil zelf de richting blijven bepalen. Ik vind cries leuk om zelf een rol in te spelen".
- Jordi bepaalt per kreet de richting (zoals "Ka-whuuuu-huu", "voller", "glimmend"); Claude maakt niets zelf af op basis van een recept. Recepten (zoals Kunturay af) zijn gereedschap, geen automatische piloot.
- Begin van elke kreet: Jordi's richting vragen (klank, lettergrepen, voorbeelden uit bestaande kreten), daarna varianten en A/B's tot Jordi kiest.
- Gesprekken: per lijn (legendaries per stuk); geen batches waarin Claude zelfstandig doorwerkt.
