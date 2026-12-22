# Muziek

## Besloten
- De soundtrack wordt gebaseerd op diverse **Zuid-Amerikaanse en Latijns-Amerikaanse muziekstijlen** (Jordi, 22 okt). Welke stijlen: zie hieronder (wordt aangevuld).
- **Grotendeels een nieuwe OST** (Jordi, 22 okt): alle Ungrounded-muziek (remixes, gym-/legendary-/gebiedsthema's, rips) is eruit; alleen de vanilla Emerald-nummers en Keccles' thema's bleven. Vanilla-nummers zijn plaatshouders; een groot deel (of alles) wordt opnieuw gemaakt.
- **Geen nummers namaken** (Jordi, 22 okt): geen covers of rips van bestaande nummers zoals in Ungrounded; alles origineel, in de stijlen hieronder. Dat scheelt ook ruimte: een gedeelde set eigen instrumenten (charango, quena/panfluit, cajón, bombo, cuatro, berimbau, conga's, salsa-blazers, reggaeton-drums) in plaats van samples per nummer.
- **Legendary-trio-thema (Jordi, 18 dec):** "een epische battle theme met elektrische gitaren en andes fluiten"; "tierramystica zit het dichtst in de buurt [...] Dat is folk metal power metal met andes fluiten en percussie, mag iets minder power metal"; "de gitaar is de hoofdmoot en de fluiten ondersteunen"; andere instrumenten: "ligt eraan hoe het klinkt"; "snel, episch, krachtig. De persoonlijkheid van deze pokemon verschillen, zoals bij andere trios ook is, dus moet bij alle drie kunnen passen. Later in het nummer de hoofdmelodie 1 octaaf hoger zoals veel nummers bij hun laatste refrein doen". Eén thema voor alle drie (voor nu); Mamallpa krijgt iets heel anders (ander gesprek). Intro 10–20 s in sync met een pre-battle-cutscene: "korte cutscene [...] een soort introductie van een omgeving, dan de pokemon die langzaam in beeld komt en dan erin vliegt voor battle" (Mewtwo in Ungrounded als maatstaf); "andere beelden, zelfde muziek". Schets 1 (30 s): song 617 `MUS_FU_VS_TRIO`, `previews/fu_vs_trio_v1.mp3`. Jordi over schets 1: "Het is niet mooi. Ik hoor er geen andes in. De fluiten zijn vals en het deuntje klinkt best wel vergelijkbaar met alles uit ungrounded". Schets 2: `previews/fu_vs_trio_v2.mp3` (wat er anders is: README daar). Jordi over v2: "wat je eigenlijk consistent heel vaak met dit soort nummers doet is de melodie laten bepalen door 1 enkel instrument, bijvoorbeeld door een fluitje eerder, nu door een gitaar achtige synth die daardoor helemaal niet meer als gitaar klinkt, waardoor het teveel chiptune is en niet goed een muzikaal nummer, de intro tot aan 12 seconden vind ik wel vet". Schets 3: `previews/fu_vs_trio_v3.mp3`. Jordi over v3: "ik vind nog steeds dat 1 toon teveel de melodie bepaalt, er komt uiteindelijk wel meer in, maar het is bij veel van de nummers die je maakt hetzelfde, bestudeer hoe andere originele legendary themes dat doen, zoals de dogs, groudon, deoxys etc"; Kanto-vogels niet ("die hebben geen origineel theme"), Rayquaza en Groudon zijn hetzelfde nummer. Studie: `muziek/LEGENDARY_STUDIE.md`. Schets 4: `previews/fu_vs_trio_v4.mp3`.

## Stijlen
- **Kijk goed naar wat de GBA-klank kan namaken** (Jordi): niet elke stijl komt er even mooi uit. Ervaring uit Ungrounded: noten met (eigen) samples werken, gesampelde opnames blijven dof; max. 16 sporen per nummer; eigen samples max. 11 kHz; korte stoten van een aangehouden sample klinken als accordeon.

- **Ook iconische artiesten en wat er echt geluisterd wordt** (Jordi): niet alleen 'traditionele' stijlen. Bijv. **Soda Stereo** (Argentijnse rock, hoor je overal in Latijns-Amerika), en stijlen die niet uit Zuid-Amerika komen maar er wel fervent gedraaid worden, zoals **bachata** en **salsa**.

## Artiesten en invloeden (inspiratie, nog aan te vullen)
- **Rock en pop:** Soda Stereo / Gustavo Cerati (Argentinië), Charly García, Los Prisioneros (Chili), Café Tacvba (Mexico, overal populair), Caifanes.
- **Tango:** Carlos Gardel, Astor Piazzolla (nuevo tango), Gotan Project (elektronische tango).
- **Andes:** Los Kjarkas (Bolivia; *Llorando se fue*), Inti-Illimani, Savia Andina.
- **Cumbia en chicha:** Los Mirlos, Juaneco y su Combo (Amazone-chicha), Los Destellos, Bomba Estéreo (moderne Colombiaanse cumbia).
- **Brazilië:** Antônio Carlos Jobim, Gilberto Gil, Jorge Ben Jor, Os Mutantes (tropicália).
- **Salsa en bachata (niet Zuid-Amerikaans, wel overal gedraaid):** Héctor Lavoe, Joe Arroyo (Colombia), Grupo Niche, Juan Luis Guerra, Romeo Santos/Aventura.
- **Reggaeton** (Jordi): Daddy Yankee, J Balvin en Karol G (Colombia), Bad Bunny. Idee: **een van de rivaliserende gangs krijgt reggaeton-thema's** (Jordi).
- **Nueva canción:** Mercedes Sosa, Víctor Jara, Violeta Parra (past bij de serieuze, menselijke toon).

## Haalbaarheid per stijl (inschatting Claude, 22 okt; nog te testen)
| Stijl | Kerninstrumenten | GBA-haalbaarheid | Waarom |
|---|---|---|---|
| Huayno / Andesmuziek | zampoña (panfluit), quena, charango, bombo | **goed** | fluiten zijn ideaal voor GBA-samples; charango als korte tokkels (eigen sample) |
| Diablada / morenada / caporales | fanfare (koper), grote trom, matraca | **goed** | koper en zware trommels klinken sterk op de GBA (vgl. gevechtsmuziek van Emerald) |
| Cumbia | accordeon, güiro, bas, conga | **goed** | accordeon is juist wat korte stoten al opleveren; güiro als kort ruissample |
| Forró / carimbó | accordeon, zabumba, triangel | **goed** | weinig instrumenten, duidelijke ritmes |
| Afro-Peruaans (landó, festejo) | cajón, gitaar, quijada | **goed** | cajón is één goed sample; spaarzame bezetting |
| Tango / milonga | bandoneon, strijkers, piano | **redelijk** | bandoneon ≈ accordeon-sample; staccato strijkers werken, legato-strijkers worden dun |
| Chicha (Amazone-cumbia) | surfgitaar, orgel, timbales | **redelijk** | gitaar met tremolo moet een eigen sample zijn; orgel gaat goed |
| Salsa | koperblazers, piano-montuno, congas, timbales | **goed (bewezen)** | het salsa-thema van Keccles in Ungrounded is erg goed gelukt (Jordi): `tools/grounded/keccles_theme.py`/`keccles_samples.py` als voorbeeld |
| Samba / batucada | surdo, tamborim, caixa, cuíca, agogô | **lastig, maar moet erin** (Jordi: hoort bij het Brazilië-deel) | zie aanpak hieronder |
| Bossa nova | nylongitaar-akkoorden, zachte zang | **lastig** | ingetogen akkoorden en stem zijn waar de GBA het zwakst is; als melodie op fluit kan het wel |
| Vallenato / kaseko | accordeon, caja/snaredrum, guacharaca | **goed** | vergelijkbaar met cumbia |
| Reggaeton | dembow-ritme (kick, snare, hi-hat), synthbas, synth-stabs | **goed** | vooral ritme en een vette bas: de GBA-drums en een eigen 808-achtige bas doen het werk; zang wordt een synthlead |
| Bachata | twee gitaren (requinto-arpeggio's), bongo, güira | **goed** | heldere tokkelende gitaarlijn + ritme; eigen gitaarsample |
| Latin rock (Soda Stereo-achtig) | elektrische gitaar met chorus/delay, bas, synths, drums | **redelijk** | GBA-rock werkt (vgl. bestaande gevechtsmuziek); de chorusgitaar vraagt een eigen sample |
| Nueva canción / folk | akoestische gitaar, stem, charango | **redelijk** | zonder stem moet een melodie-instrument de zang overnemen (quena, fluit) |

## Gedeelde instrumentenset (23 okt, eerste versie)
- **Generator:** `tools/grounded/fu_samples.py` → `sound/direct_sound_samples/fu/` (39 samples), voicegroup `fu`
  (`sound/voicegroups/fu.inc`, `keysplits/fu.inc`, `drumsets/fu.inc`). Elk nieuw nummer gebruikt `-G_fu`; nieuwe
  instrumenten komen in deze ene set, niet per nummer.
- **Programma's:** 21 accordeon (musette), 24 nylongitaar, 25 charango (tokkel, dubbele snaren), 26 charango-rasgueo
  (kwintakkoord, ook cavaquinho), 33 bas, 38 808, 56 trompet / 58 tuba (vanilla), 57 trombone, 73 quena, 75 zampoña,
  78 cuíca, 81 supersaw, 80/82/83 PSG-blokgolven, 121–123 PSG-ruis (güiro/hihat, shaker, wind/riser).
  Drumkit 36–62: dembow-kick/-snare/clap, bombo + aro, cajón, bongó, conga's, güiro, shaker, claves, cowbell, crash,
  caixa, hihats, surdo laag/hoog, tamborim, agogô, apito.
- **Techniek:** melodisch 11 kHz, slagwerk 16 kHz, alles ongecomprimeerd (sinds 22 dec); grondtonen gemeten (±4 cent); 808 en supersaw
  gesynthetiseerd met exacte loops (geheel aantal perioden). Kosten: ±186 KB samples + ±17 KB voor zes nummers.
- **Schetsen (611–616, previews in `docs/concept/muziek/previews/`):** instrumentendemo, altiplano-route (huayno),
  wild gevecht (Andes + fanfare), La Paz (caporales/saya), reggaeton-bende, samba. Oordeel: feedback van 22 dec hieronder.
- **Wat (technisch) werkte:** één kwintakkoord-sample voor de rasgueo (1 kanaal per slag, mineur én majeur); hoquetus
  met twee zampoña-sporen links/rechts; PSG voor shaker/ganzá/hihat/wind spaart kanalen.
- **Lastig:** samba is vol (surdo's, caixa, tamborim, agogô, cuíca, cavaquinho, melodie): agogô/cuíca vallen in de
  volste maten soms weg; drumnoten kort houden (¾ 16e), anders bezet elke slag twee kanalen. Een 808 domineert snel
  (85% energie < 150 Hz): bas zachter, master -V084.

## Samba op de GBA (aanpak, nog te testen)
- **Uitdunnen tot de kern:** surdo (één sample, twee toonhoogtes voor de wisselende slagen), caixa (snare in 16e), tamborim (hoog patroon), agogô (twee bellen), cuíca (één kort sample met pitch bend), cavaquinho (korte akkoordslagen) en één melodie.
- **Kanalen sparen:** agogô en tamborim op de PSG-kanalen (square/noise), zodat de DirectSound-kanalen vrij blijven voor surdo, caixa, cavaquinho en melodie.
- **Eerst een korte proef** (±20 s) en die laten horen, vóór er een volledig nummer komt.

## Feedback Jordi op de eerste schetsen (23 okt)
Algemeen: "prima testronde, de muziek gaat wel goedkomen". **Muziek staat even op pauze** (Jordi).
- **Altiplano (612):** de eerste seconden klinken wat vals, maar zodra het deuntje start "echt vet", al 80–90% goed; mag nog net wat meer Pokémon klinken.
- **Wild gevecht (613):** klinkt Pokémon-stijl; het refrein is nog wat kaal. Volgende keer: een agent laten keuren en vergelijken met de Emerald-gevechtsmuziek.
- **La Paz (614):** niet genoeg La Paz-stijl; de fluitjes klinken vrij vals.
- **Bende (615):** wel ok, maar het typische reggaeton-dembow ontbreekt, en een fluitje hoort daar niet de hoofdtoon te hebben.
- **Samba (616):** klinkt tof, maar is geen samba. De cuíca is geinig opgelost.
- **Algemeen:** niet elk nummer moet een fluitje de melodie laten spelen. Let op valse fluiten (quena/zampoña-samples of stemming nakijken).

## Feedback Jordi op de Sielo-nummers in de jukebox (22 dec)
Letterlijk: "Altiplano vanaf 9 sec goed. La paz is echt vreselijk en mag weg, Samba is weer hetzelfde probleem als heel vaak dat 1 fluitje het hele nummer bepaalt en het is geen samba, reggaeton zelfde dus mag ook weg, wild battle ook weer dat fluitje. Realm trio en trainer zijn we nog aan het werken. Dus alleen altiplano na 9 sec, Keccles en Mamallpa zijn goed".
- **Goed:** Altiplano (612, intro van 4 maten eruit, begint nu bij het goede deel; Jordi: "moet een betere mix krijgen, maar dat doe ik in een ander gesprek"; nieuwe mix v2 (22 dec): "V2 is zeker goed. Hij begint alleen wat te abrupt"; v3 A/B: Jordi koos B ("Hij hapert op 7 seconden, verder B goed. Beide wel veel ruis op de achtergrond"); v4 = B zonder hapering en met schone samples, in de ROM, goedgekeurd ("Ik vind deze goed"): `previews/fu_altiplano_v4.mp3`), Battle! Mamallpa (618), Battle! Keccles (610).
- **Afgekeurd:** La Paz (614), Samba (616), Reggaeton (615), Wild gevecht (613). Uit de jukebox; niet als basis voor een nieuwe versie gebruiken, opnieuw beginnen volgens `docs/lessen/MUZIEK_MELODIE.md`. Ook uit de ROM en `fu_themes.py` gehaald (Jordi, 22 dec: "Haal die vier ook helemaal uit de ROM"); alleen de previews staan nog in `previews/`, de gedeelde instrumenten (808, surdo, cuíca e.d.) blijven. Songnummers 613–616 zijn vrij.
- **Nog bezig:** Realm Trio en Trainer.

## Battle! Mamallpa (18 dec, schets v1)
**Jordi letterlijk (18 dec):** "Gezien ze echt de pachamama is, wordt een theme niet episch of super snel, maar meer gewoon
bijzonder, je staat letterlijk met een almighty being als het gaat om de aarde. Andes invloeden qua instrumentatie."
Op Claudes vragen: gevoel "1, 2 en later in het nummer één beetje 3 ook" (1 plechtig/hymne, 2 mysterieus/oud,
3 warm/moederlijk); ritme "Gemiddeld, huayno-puls"; hoofdrol "Zampoña's (sikuri)"; Pokémon-gevoel: "Beetje zoals de
ho oh theme, die overduidelijk met Chinese fluiten begint. Alsof een soort andes blazer orkest het epische moment
bespeelt dat je nu tegenover de pachamama staat". Bezetting: "Geen idee hoe die heten, probeer maar variaties anders";
opening: "Ja, fluitintro eerst"; plek van het warme deel (B-deel of vlak voor de loop): "Test 1 en 2 beide".

**Schets v1** (`tools/grounded/mamallpa_theme.py`, songs 618–623, previews `muziek/previews/fu_mamallpa_*.mp3`):
120 bpm, E-mineur. Vorm: intro 0 s (4 maten zampoña-roep alleen, met wind; bombo-roffel) · 8 s puls erbij
(hoquetus-riff) · 12 s A hymne · 28 s A2 voller · 44 s C mysterieus (E-frygisch, halve puls, drone) · 60 s warm
(`_b`: B-deel van 8 maten in G-majeur; `_eind`: eerst A3 tutti, dan 76 s een warme overgang van 4 maten) · loop naar A.
Zampoña's als sikuri: melodie om en om over ira (links) en arca (rechts), toyo een octaaf lager, chuli een octaaf hoger.
Varianten: `sikuri` (alleen zampoña's), `koper` (+ trompet/trombone/tuba), `quena` (+ quena; leidt het warme deel).
Eigen invulling Claude (schrappen als Jordi het niet wil): charango-rasgueo en -tremolo, bas, chajchas en een zacht
PSG-arpeggio als begeleiding in alle varianten; toonsoorten; vibrato bewust klein (diepte 8) tegen 'valse fluiten'
(eerdere feedback; de samples zelf zitten op ±10 cent).
- **Jordi over v1 (18 dec):** "Uitstekende basis. Sikuri klinkt het beste. Maar mag nog iets gepolijster, iets
  natuurlijker, wat minder synths op de achtergrond. Het ritme is uitstekend". Koper en quena vervallen (songs 620–623
  blijven als v1 in de ROM staan, zodat de nummers erna niet verschuiven).
- **v2** (`fu_mamallpa_sikuri_{b,eind}_v2.mp3`, songs 618–619): geen PSG meer (arpeggio en wind weg; chajchas nu de
  shaker-sample uit de drumkit, zelfde patroon); zampoña's met een frase-boog over 2 maten, kleine verschillen in
  sterkte en arca/toyo/chuli 0–1 tick na ira (een groep blazers); slagwerk ongewijzigd. Warm deel (`_b`/`_eind`) nog open.
- **Jordi over v2 (18 dec):** "de trillingen op bijv 8-9 sec, 12 sec en daarna 28-29 seconden zijn vervelend. Hij mag
  ook nog wat meer opbouwen naar een climax vanaf ongeveer 40 seconden, met wat meer koren, wat epischer, dat stuk is
  iets te stil". Oorzaak trillingen gemeten: de crash-bekkens (drumkit 53) op 8, 12 en 28 s (en zacht op 60 s).
- **v3** (`fu_mamallpa_sikuri_{b,eind}_v3.mp3`): crashes weg. Koor (vanilla `classical_choir_voice_ahhs`, nieuw in de
  fu-set als programma 52, twee stemmen) zwelt vanaf 36 s aan, met een bombo-roffel naar C; C (44–60 s) heeft het koor
  door het hele deel, zampoña's sterker met chuli; eerste helft halve puls met zware bombo, tweede helft (52 s) de volle
  huayno-puls als climax. Waar het koor zingt valt de toyo weg (kanalen). Gemeten: C nu ±35–60% luider dan in v2.
- **Jordi over v3 (18 dec):** "de fluit draagt de hele melodie, dat lijkt een typisch claude dingetje te zijn, want dat
  is niet iets dat pokemon themes normaal hebben. Het ritme en de percussie is echt goed, maar dit stoort me wel, kan je
  niet online zoeken naar wat muziektheorie over pokemon games". Online weinig echte analyse; wel gemeten in de
  Emerald-MIDI's zelf (`melodie_check.py`, zie `docs/lessen/MUZIEK.md`). Welke instrumenten het overnemen: "geen
  voorkeur", "doe maar wat".
- **v4** (`fu_mamallpa_sikuri_{b,eind}_v4.mp3`): ritme en slagwerk ongewijzigd. Intro: zampoña-roep (zoals Ho-Oh) ·
  A (12 s): melodie op hoorn + strijkers, zampoña-hoquetus als begeleiding eronder · A2 (28 s): zampoña's nemen de
  melodie over (sikuri), strijkers tegenstem, koor zwelt aan · C (44 s): koor + strijkers zingen de melodie, zampoña-
  ostinato · warm (60 s, `_b`): charango-tremolo draagt de melodie · `_eind`: A3 tutti (zampoña's + hoorn + strijkers).
  Gemeten melodie-aandeel (`_b`): zampoña 34%, strijkers 33%, charango 20%, hoorn/koor de rest.
- **Jordi over v4 (19 dec):** "Dit is echt zoveel beter dan wat je hiervoor deed" (vroeg daarna naar het verschil tussen `_b` en `_eind`).
- **Keuze (19 dec):** "b is helemaal goed" → Battle! Mamallpa = `_b` v4 (song 618). Werkwijze vastgelegd in `docs/lessen/MUZIEK_MELODIE.md`.
- **Realm Trio schets 6 (19 dec):** Jordi: "Pas deze aanpak ook toe op het Realm Trio-thema" (de aanpak van Mamallpa v4,
  `docs/lessen/MUZIEK_MELODIE.md`). Intro 0–12 s ongewijzigd; daarna weer noten i.p.v. de gesampelde band (v5), 172 bpm,
  met per deel een andere melodiedrager: A (12 s) hoorn + strijkers, zampoña-hoquetus eronder · B (23 s) twin-gitaar in
  tertsen, strijkers + charango-puls · C (34 s) zampoña's (sikuri), koor, eerst halve puls · A' (45 s) laatste refrein
  een octaaf hoger (koor, strijkers, hoorn; gitaren in harmonie) · loop (57 s). Gitaren zijn overal de motor
  (palm-mute-ostinato). Melodie trager gemaakt (per tel de eerste noot van de hook). Gemeten bovenste stem: strijkers
  39 %, zampoña 29 %, gitaar 12+3 %, charango 7 %. Preview `previews/fu_vs_trio_v6.mp3`. Master -V092 (was 076, piek nu 101).
- **Jordi over schets 6 (19 dec):** "ok de methodiek klopt, maar ik weet niet of ik fan ben van dit nummer, ik begin binnenkort wel opnieuw". Trio-thema staat stil tot Jordi opnieuw begint.
- **Realm Trio, nieuwe poging (22 dec):** Jordi: "Nieuwe poging voor de legendary trio theme". Drie schetsen van scratch (`tools/grounded/trio_theme.py`), wachten op Jordi:
  - **A** (630, E-mineur, 172 bpm): 0 s goedgekeurde intro · 12 s gitaarriff, zampoña's antwoorden, daarna koper · 23 s refrein (hoorn + gitaar)
    · 34 s stil deel (zampoña's + charango, dan twin-gitaar) · 45 s opbouw · 51 s refrein een octaaf hoger · 62 s loop.
  - **B** (631, A-mineur, 12/8, 152 bpm, tinku): 0 s nieuwe intro · 13 s thema (hoorn + strijkers) · 25 s thema op twin-gitaar · 38 s
    riff met zes slagen tegen vier, dan koor + hoorn · 51 s zampoña's, dan strijkers · 63 s thema een octaaf hoger · 76 s loop.
  - **C** (632, D-mineur, 168 bpm): 0 s nieuwe intro · 13 s thema als koperblok · 24 s twin-gitaar · 36 s licht deel (zampoña's, dan strijkers)
    · 47 s riff + koor · 53 s thema een octaaf hoger · 64 s loop.
- **Jordi over A/B/C (22 dec):** "Ze zijn niet slecht, maar de manier waarop het nummer is samengesteld blijft weer telkens hetzelfde"; "Wederom is het 1 toon die de algemene melodie drijft"; "Maak niet meteen nieuwe versies maar ontleed het allemaal even". Ontleding: `muziek/LAGEN_STUDIE.md`; volgende stap in overleg.
- **Variatie in de OST (Jordi, 22 dec):** "in ungrounded heb je wss een groot deel van de nieuwe themes zo gebouwd, dus er zijn zeker goede nummers mee te bouwen. Maar helemaal als we een hele originele OST gaan bouwen voor de game is variatie daarin belangrijk." Over de ontleding: "Ik denk dat je analyse klopt ja".
- **Realm Trio, kern (22 dec, song 633):** geen nummer maar partijen (G-mineur, 160 bpm): 0 s melodie 1 (gitaar) · 12 s melodie 2 (zampoña's) · 24 s bas · 36 s pauken + gitaarstoten · 48 s samen · 60 s deel zonder leidende melodie · 72 s samen met omgewisselde melodieën (strijkers een octaaf hoger, gitaar een octaaf lager). `trio_theme.py kern`, `previews/fu_vs_trio_kern*.mp3`. Wacht op Jordi.
- **Jordi over de kern (22 dec):** "Het is lastig om echt goed te horen hoe het klinkt als het geen geheel is".
- **Realm Trio D (22 dec, song 634):** compleet nummer uit de kern, E-mineur, 160/168 bpm: 0 s goedgekeurde intro · 12 s riff zonder melodie · 18 s gitaar + zampoña's (twee melodieën) · 29 s duet hoorn/strijkers zonder gitaar of drumstel · 41 s niemand leidt · 52 s twin-gitaarriff + trompet · 63 s motief gaat rond · 69 s laatste refrein (strijkers een octaaf hoger, gitaar de tweede melodie, hoorn een derde lijn) · 81 s loop. `trio_theme.py d`, `previews/fu_vs_trio_nieuw_d.mp3`. Wacht op Jordi.
- **Jordi over D (22 dec):** "Het zijn leuke stukken, maar het voelt niet echt als een geheel meer".
- **Realm Trio E (22 dec, song 635):** de stukken van D, aan elkaar gebonden: bas in achtsten en pauken lopen na de intro door tot de stop voor het laatste refrein, de kop van melodie 1 en het ritme van melodie 2 komen in de andere delen terug, melodie 1 keert terug op 0:52 (trompet over de twin-gitaarriff), opmaten naar het duet, het deel zonder leiding en de gitaarriff. `trio_theme.py e`, `previews/fu_vs_trio_nieuw_e.mp3`. Wacht op Jordi.
- **Jordi over E (22 dec):** "Aan het einde van de intro komt er dus een stuk elektrische gitaar maar die kapt gelijk af naar alleen een baslijn. Dat is een beetje een drop teasen die uitblijft. Schrap alles na de intro en begin opnieuw".
- **Realm Trio F (22 dec, song 636):** intro ongewijzigd, alles daarna nieuw, E-mineur, 172 bpm. 0:12 drop: vol gitaarrefrein, meteen vanuit het gitaarloopje van de intro · 0:23 herhaling met een eigen zampoña-melodie · 0:34 zampoña's + strijkers, gitaar antwoordt met het loopje · 0:46 lage gitaarriff met pauken en koper · 0:57 loopje klimt, stop, zelfde aanloop als de intro · 1:02 refrein, gitaar een octaaf hoger · 1:13 loop. `trio_theme.py f`, `previews/fu_vs_trio_nieuw_f.mp3`. Wacht op Jordi.
- **Jordi over F (22 dec):** "Nee, het wordt nog steeds een ander nummer. Ik denk dat de melodie van de eerste poging het beste was, alleen niet goed ingevuld door de instrumenten nog". Gestuurd: A (22 dec), schets 1 (18 dec) en schets 6 (19 dec): "Nee dit is allemaal al later", "Was in het eerste gesprek, dus niet dit gesprek". Daarna v2, v3 en v4 uit dat gesprek (18 dec) gestuurd; wacht op Jordi. Daarna: die melodie houden, alleen de instrumentatie opnieuw.
- **Hoofdthema Realm Trio gekozen (Jordi, 22 dec; v2, v3 en v4 zijn het niet: "Geen van allen eigenlijk"):** "De melodie in de eerste 4 seconden. Die mag het worden, maar dan gespeeld door elektrische gitaar, meer instrumenten etc. En we bouwen het nummer op zoals we afgesproken hebben, dus rijker, niet 1 instrument die alles bepaalt". Dat is de zampoña-roep van de intro: E G A B A G, E; D E G A G E, E (`TR_CALL` in `fu_themes.py`).
- **Realm Trio G (22 dec, song 637):** intro ongewijzigd, daarna alles uit die roep, E-mineur, 172 bpm. 0:12 roep op twee gitaren in kwarten + eigen strijkersmelodie · 0:23 roep terug bij de zampoña's, gitaar eigen riff, hoorn · 0:34 hoorn (ritme van de roep) en strijkers samen, gitaar antwoordt · 0:46 canon: gitaar, zampoña's, hoorn, trompet na elkaar; stop + gitaarloopje · 0:57 roep op gitaar een octaaf hoger, hoorn/strijkers de tegenmelodie · 1:08 loop. `trio_theme.py g`, `previews/fu_vs_trio_nieuw_g.mp3`. Wacht op Jordi. De drie gevechtsintro's in de game gebruiken nog versie D.
- **Jordi over G (22 dec):** "Beter. Alleen nu is de akkoordprogressie te veilig. De eerste lijn klopt, maar de rest is daarna net teveel hetzelfde voor de 3 lijnen erna (of noem je dat maten)".
- **Realm Trio H (22 dec, song 638):** opbouw en bezetting van G; lijn = 2 maten. Thema: lijn 1 Em-C (ongewijzigd), lijn 2 Am-F, lijn 3 Dm-Bb, lijn 4 C-D, elk met een eigen melodie. Hoorn/strijkersdeel in G-mineur (Gm Eb Bb F, Cm Eb F D); canon klimt per lijn (Em, F, G, Am-D). `trio_theme.py h`, `previews/fu_vs_trio_nieuw_h.mp3`. Wacht op Jordi.
- **Jordi over H (22 dec):** "Nee ik vind het gek klinken. 1e lijn is telkens goed en dan gaat het een onlogische kant op. Instrumentatie is wel prima, dus het is nu de akkoorden. Het is te willekeurig".
- **Realm Trio I (22 dec, song 639):** G met logische akkoorden, alles in E-mineur. Thema: Em C, Am D, G C, Am Bm-D (terug naar Em); lijn 2 daalt als antwoord, lijn 3 is de piek, lijn 4 pakt het ritme van lijn 1 terug. Hoorn/strijkersdeel: C D Bm Em, Am Bm C D. Canon als G. `trio_theme.py i`, `previews/fu_vs_trio_nieuw_i.mp3`. Wacht op Jordi.
- **Jordi over I (22 dec):** "Betere melodie maar is nu weer gek dat het continu van instrumenten switcht maar niet van melodie, dat moet misschien wat minder. Dus twee keer dat doen en naar de andere fase van het nummer en terugkeren oid, wat doen andwre nummers?".
- **Realm Trio J (22 dec, song 640):** melodie en akkoorden van I, andere vorm. Thema altijd op de gitaar: 2x (0:12) | hoorn/strijkers met een eigen brede melodie (0:34), zampoña's met een eigen gesyncopeerde melodie (0:46) | thema 2x, octaaf hoger (0:57) | lus terug naar de hoorn (1:19). Geen canon meer. `trio_theme.py j`, `previews/fu_vs_trio_nieuw_j.mp3`. Wacht op Jordi.
- **Jordi over J (22 dec):** "Let op hoge tonen later in het nummer, daarnaast vind ik de akkoordprogressie nog net wat te melancholisch voor zon episch cool uitziend goden trio denk ik. Kijk daar eens naar".
- **Realm Trio K (22 dec, song 641):** vorm en bezetting van J. Em is het enige mineurakkoord: thema Em C, G D, C D, G C-D; hoorndeel C D G Em, C G C D; fluitdeel Em D C D, Em G C D. Na de intro niets boven B5; het laatste thema staat daarom niet meer een octaaf hoger. 0 wegvallende noten. `trio_theme.py k`, `previews/fu_vs_trio_nieuw_k.mp3`. Wacht op Jordi.

## Bossa nova-dorp, dembow-gang en regenachtig oerwoud (22 dec, eerste versies)
**Jordi letterlijk:** "Bouw een bossa nova village theme, een dembow evil team trainer battle en een heel relaxed theme voor
een regenachtig oerwoud". Script `tools/grounded/fu_sfeer.py`; alles hieronder is invulling van Claude. Wachten op Jordi.
Alle drie: 0 wegvallende noten, 0 overlopen, geen fluit.
- **Bossa nova-dorp** (613 `MUS_FU_BOSSA_VILLAGE`, D-groot, 132 bpm, lus 58 s; `previews/fu_bossa_village.mp3`): 0:00 intro
  (gitaar) · 0:07 A vibrafoon · 0:22 A' zelfde lijn met ander slot, strijkers met een eigen lijn · 0:37 B strijkers met een
  nieuwe melodie, piano loopt ertussen · 0:51 C sologitaar met een nieuwe melodie boven rhodes en een dalende bas · 1:05 lus.
  Gitaar en bas spelen het laatste achtste al op het volgende akkoord; rimclick = bossa-clave.
- **Battle! Gang** (614 `MUS_FU_VS_GANG`, C-mineur, 104 bpm, lus 74 s; `previews/fu_vs_gang.mp3`): dembow (kick op elke tel,
  snare op de 4e en 7e van elke acht 16en) loopt door alle delen behalve de breakdown. 0:00 intro · 0:09 riff (synthbas,
  808, koperstoten, pluck), geen melodie · 0:18 trombone + hoorn laag, pluck met een tweede melodie · 0:37 synth als
  zangregel met korte herhaalde noten, koor met een lange lijn, koper antwoordt · 0:55 breakdown (pauken, koor) en opbouw ·
  1:05 strijkers + trompet over Cm-Bb-Ab-G, met een figuur in het ritme van de riff eronder · 1:23 lus.
- **Regenachtig oerwoud** (615 `MUS_FU_RAINFOREST`, F-groot, 72 bpm, lus 80 s; `previews/fu_rainforest.mp3`): druppels op
  kalimba (rondje van 7) en marimba (rondje van 5) lopen het hele nummer langs elkaar heen, dus nooit twee maten gelijk.
  0:00 druppels + rhodes · 0:13 nylongitaar met echo · 0:40 hoorn van ver, vibrafoon ertussendoor · 1:07 vibrafoon, gitaar
  klimt ertegenin · 1:33 lus. Geen ruis in de muziek: de regen is het weergeluid van de game.
- **Nieuw in de gedeelde set:** rhodes (5), vibrafoon (11), marimba (12), nylongitaar solo (28), synthbas (39), synthpluck (87),
  kalimba (108); samen ±90 KB.
- **Jordi over het bossa nova-dorp (22 dec):** "bossa nova village zijn mooie instrumenten, maar het nummer lijkt een beetje richtingloos, vanaf 36 sec
  is er ook weer een toon die teveel melodie wil spelen, waardoor het nummer een beetje de mellowheid verliest die bossa nova hoort te hebben,
  vergelijk ook eens hoe dorpjes in hoenn zo'n nummer maken?" → **v2** (zelfde nummer 613, 124 bpm, lus 70 s, `previews/fu_bossa_village_v2.mp3`, v1 blijft
  als preview): 0:08 thema op vibrafoon · 0:23 thema, gitaar een sext eronder · 0:39 stil middendeel · 0:54 thema op piano · 1:10 vier maten adem ·
  1:17 lus. Onderbouwing: `muziek/DORPEN_STUDIE.md`. Wacht op Jordi.
- **Jordi over het gevecht tegen de gang (22 dec):** "tegen de gang is een ok battle theme, maar er is vrijwel niks dembow/reggaeton aan, kan je zoiets wel
  maken of moet ik dat opgeven?" en daarna "maak voor de dembow eerst gewoon het dembow ritme ipv de battle theme" → **dembow-ritme** (616 `MUS_FU_DEMBOW`,
  95 bpm, `previews/fu_dembow_ritme.mp3`): 0:00 kaal met snare · 0:20 kaal met timbale · 0:40 wisselend, met hihat en roffels · 1:01 met simpele bas.
  Nieuwe klanken (drumkit 67-69), want de oude tum zat voor 98% onder 250 Hz. Pas na Jordi's akkoord komt er een gevechtsthema op. 614 blijft staan.
- **Jordi over het regenwoudnummer (22 dec):** "Die rainforest klinkt meer als een village of stadje in de nacht dan echt een rainforest, wel mooi. Ik wil deze
  sowieso wel behouden, ook omdat je hier nu aan een melodieus concept blijft vasthouden ipv telkens wisselen of 1 instrument een hele melodie wil laten
  dragen, hier zit echt een goede samenwerking in qua instrumenten" → **behouden**, bestemd voor een dorp of stadje in de nacht; in de jukebox "Town at Night"
  (naam van Claude). De code heet nog `MUS_FU_RAINFOREST`. Een echt regenwoudthema is er dus nog niet.
- **Jordi over K (22 dec):** "nu wil de elektrische gitaar weer veel te veel doen en dat klinkt onnatuurlijk, omdat het een gitaar sound is die als een soort keyboard/blazer gebruikt wordt en dus niet echt gitaarachtig klinkt, en wederom is het samenspel met de blazers niet zo mooi, het is nog steeds niet echt een legendary theme". Daarna: "nee bedoel meer geen instrument dat heel het nummer wil dragen", "want daar loop ik telkens tegenaan" "als ik iets afkeur", "in ungrounded is dat wel anders", "maar een fluit is mogelijk een beter dragend nummer dan een wiebelende gitaar die geen gitaar is".
- **Realm Trio L (22 dec, song 642):** nieuw arrangement, geen koper, geen gitaarmelodie na de intro. Per deel andere dragers: A 0:12 gitaarriff + pauken + koor (geen melodie), A2 0:23 roep door zampoña's + koor met charango en strijkers, B 0:34 half tempo, koor + strijkers + pauken (geen gitaar), C 0:46 zampoña's + charango (geen gitaar), Z 0:57 korte gitaarriffjes en fluitantwoorden, R 1:08 riff met de roep door strijkers + koor, lus naar B. Nieuwe gitaarklanken in voicegroup `fu`: 32 gedempt, 34/36 open akkoord dat uitsterft, 35 solo die uitsterft. 0 wegvallende noten. `trio_theme.py l`, `previews/fu_vs_trio_nieuw_l.mp3`. Wacht op Jordi.
- **Jordi (22 dec) over bossa v2 en het dembow-ritme:** "ja dat is het ritme, maar het is steriel, kaal, dof, niet zoals een echt reggaeton nummer denk ik. bossa nova
  village vind ik goed, sla maar op voor nu, die test is geslaagd" → **Bossa nova-dorp v2 goedgekeurd** (613, niet meer wijzigen).
- **Dembow-ritme v2** (616, `previews/fu_dembow_ritme_v2.mp3`; v1 blijft als preview): zelfde ritme, drums uit lagen van echte opnames op 21 kHz (2-4 dB meer
  hoog in de opname), korte kamergalm, wisselende klappen, timbale-roffels met een gat voor de 1. 0:00 drums en hihat · 0:20 + conga's · 0:40 + bas ·
  1:01 + korte akkoordstoten (Am F C G). Nog geen melodie, nog geen gevechtsthema. Wacht op Jordi.
- **Jordi over L (22 dec):** "Ik ben bang dat ik je met heroisch telkens de verkeerde richting op heb gestuurd, want de koren vallen nu ook niet lekker erin, tot aan 24 sec, waar het juist wel weer werkt, maar rond 29 sec wil de fluit denk ik weer iets teveel de melodie dragen, vanaf 34 sec komt een stuk waar ik niet zo fan van ben, de koren die teveel willen doen, daarna komt er een soort banjo ritme in, wat lekker klinkt maar niet past, daarna een soort distorted gitaar die echt als een scheet klinkt, en op 1 onderliggend ritme na is het echt een troep"
- **Realm Trio M (22 dec, song 643):** opzet zoals Groudon/Kyogre: een ritme (pauken + bas + drums) door het hele nummer, strijkers en fluiten samen in blok op een kort motief van 2 maten, riff in de gaten. A 0:12 riff + strijkersslagen; A2 0:23-0:29 gelijk aan L, daarna strijkers met kort fluitantwoord; B 0:34 motief in Em, 0:40 een kwart hoger (Am); C 0:46 klim en stop; D 0:51 riff met stoten; R 0:57 roep, motief, roep, klim; lus naar 0:23. Geen koormelodie, solo-gitaar of koper; charango na de intro alleen zacht in 0:23-0:29. `trio_theme.py m`, `previews/fu_vs_trio_nieuw_m.mp3`. Wacht op Jordi.
- **Jordi over dembow v2 (22 dec):** "kan je wat meer voor een old school reggaeton sound gaan? beetje Yo Voy van Zion y Lennox achtig, weet niet of je daar iets over kan
  vinden online" → **Dembow v3, old school** (616, 95 bpm, D-mineur: Dm Bb Gm A, lus 61 s, `previews/fu_dembow_ritme_v3.mp3`): 0:00 riff (pizzicato) en
  strijkers zonder drums · 0:10 dembow valt in, bas op het ritme van de klap · 0:30 riff weg, nylongitaar en lange strijkers · 0:51 riff, strijkers met een eigen lijn,
  synth-akkoorden · 1:11 lus. Eigen noten en akkoorden, alleen de klank van die tijd. Gevonden via zoekresultaten (de pagina's zelf zijn vanaf
  hier niet te openen): 95 bpm (AcousticBrainz, Jog.fm), dunne presetklanken uit Fruity Loops (Remezcla), om de vier maten een andere snare (Red Bull Music Academy),
  een timbalelijn over de dembow. De pizzicato, nylongitaar en strijkers zijn een keuze van Claude, niet uit die bronnen. Wacht op Jordi.
- **Jordi over dembow v3 (22 dec):** "het kenmerkende dembow ritme is nu zelfs weg, je hebt allerlei andere dingen toegevoegd, maar het belangrijkste is dus die dembow
  beat, die weg is en nog niet genoeg impact zou hebben, als die wel zou kloppen, kan je niet wat noten van dat nummer vinden die de bas tonen? of leidt het dan af".
  Gemeten (`ritme_profiel.py`): de pa stak in v1 22 dB boven de rest uit, in v2/v3 9-10 dB; bas, riff en strijkers speelden precies op de pa → **Dembow v4** (616, `previews/fu_dembow_ritme_v4.mp3`): 0:00 alleen de beat ·
  0:20 + een bas van drie eigen tonen die met de tum meespeelt en op de pa zwijgt, om de 4 maten een andere klap. Tum en pa ±35% sterker dan v1. Geen riff, strijkers of percussie.
  De basnoten van "Yo Voy" niet overgenomen: leidt nu af van de beat, en we maken geen nummers na (regel bovenaan). Wacht op Jordi.
- **Jordi over M (22 dec):** "wat begint op 23 sec mag meteen na de intro komen". Ronde 2 (nog song 643): riffdeel 0:12-0:23 eruit, alle andere noten gelijk; motief nu op 0:23, klim 0:34, roep 0:46, lus van 0:12 naar 1:08. `previews/fu_vs_trio_nieuw_m2.mp3`. Wacht op Jordi.
- **Jordi over dembow v4 (22 dec):** "je hebt het ritme nu, netjes, nu nog aan de sound werken, het klinkt wat blikkerig en wat plat, het beukt nog niet goed genoeg" → **het ritme
  ligt vast** (tum 0 4 8 12, pa 3 6 11 14, niets anders op de pa). **Dembow v5** (616, zelfde noten, `previews/fu_dembow_ritme_v5_stereo.mp3` en `_mono.mp3`): tum met harde stoot
  en langere dreun, klap met een lijf (gestemde trom eronder), schel hoog 4-5 dB lager en midden 5-6 dB meer, brede klaplaag links/rechts met donkere galm. Pa-contrast 21-22 dB. Wacht op Jordi.
- **Mono/stereo (22 dec):** een nieuw spel staat op Sound = Mono, en alle previews tot en met dembow v4 zijn dus mono opgenomen. Jordi: "ja, maak stereo maar de standaard" → een nieuw spel start nu op Stereo (`SetDefaultOptions`); bestaande saves houden hun instelling.
- **Jordi over M ronde 2 (22 dec):** "tot 20 sec is het goed en daarna wordt het onsamenhangend, telkens een paar deuntjes gespeeld door andere instrumenten, het is geen samenhangend nummer, het bouwt nergens naar op, voelt niet als een legendary theme". Daarna: "de meeste legendary themes bouwen op naar iets rond de minuut waar er een flinke climax in komt"; "kijk vooral naar deoxys": "die heeft een hoofd melodie, deze ontwikkelt en rond de 50sec-1 minuut komt daar een climax, dan even tot rust, dan hoor je de melodie op een andere manier terugkomen en dan krijg je een soort reset"; "35 sec is idd nog de melodie 1 keer op de climax en dan rond 45 sec de ultieme climax"; "niet kopieren he, ons ritme aanhouden, we hebben al een basis, maar nu moet het een hele theme worden" (hij bedoelt de Gen 3-versie).
- **Realm Trio N (22 dec, song 644):** tot 0:20 gelijk aan M. Daarna een loopje (noten en ritme van onze riff, gedempte gitaar + PSG) dat niet stopt. 0:12 thema | 0:23 thema een toon hoger met fluiten een kwint erboven | 0:34 thema op volle sterkte in Am, 0:40 de kop van de roep als korte slagen | 0:45 climax: de roep op halve snelheid | 0:59 rust | 1:05 de roep terug met andere akkoorden, eerst kaal | 1:16 stop, reset naar 0:12. `trio_theme.py n`, `previews/fu_vs_trio_nieuw_n.mp3`. Wacht op Jordi.
- **Jordi over dembow v5 (22 dec):** "Ja, bouw het gevecht" → ritme en drumklank van 616 liggen vast. **Battle! Gang op dembow, v1** (645 `MUS_FU_VS_GANG_DEMBOW`, `fu_sfeer.py gang2`,
  D-mineur, 95 bpm, `previews/fu_vs_gang_dembow_v1.mp3`; 614 blijft bestaan): 0:00 intro, motief met de klap, tum valt in · 0:10 beat, bas, motief, koperstoten, geen leidende melodie ·
  0:20 strijkers met lange lijn boven het motief (tweede keer hoger slot) · 0:41 koper speelt het motief in blok, synth antwoordt, koor eronder · 1:01 leeg: nylongitaar en lage strijkers ·
  1:12 climax: strijkers en trompet tegelijk, motief eronder · 1:32 lus naar 0:10. Het script weigert elke inzet op de pa behalve de pa zelf. Pa/tum in de opname binnen ±10% van v5;
  pa-contrast 19 / 17 / 17,5 / 14 dB (climax het laagst). Wacht op Jordi; nog niet in de jukebox of aan trainers gekoppeld.
- **Jordi over N (22 dec):** "nee, hij is saai, nog steeds onsamenhangend, incompleet, vallen telkens noten weg en er ontstaan motieven die bijna meteen weer stoppen, aan de kale kant ook, vind hem echt nog lang niet goed"; "nja misschien dat ze niet wegvallen, maar ik heb het gevoel dat er ideeen worden gepitched en meteen abandoned"; "en de climax is geen echte climasx"; "het is gewoon dezelfde melodie, lijkt bijna langzamer in een iets andere toon"; "niet dat die nog 1 keer vol erin klapt en daarna overschakelt op een andere melodie die volledig als climax dient voor zo'n vette legendary fight met letterlijke goden".
  Gemeten: N had in 38% van de maten hooguit twee aanslagen in het hoge register (Battle! Trainer 4%, Mamallpa 2%): de roep speelt een maat en ligt dan een maat stil.
- **Realm Trio O (22 dec, song 646, `trio_theme.py o`):** 0:12 thema, zin nu afgemaakt | 0:23 thema doorgeschreven, vol | 0:34 tweede thema (strijkers + koor, fluiten om en om) | 0:45 opbouw, elke maat hoger | 0:51 hoofdthema klapt er nog een keer vol in | 0:57 climax: eigen melodie en eigen ritme (6+6+4), komt nergens anders voor | 1:13 rust: tweede thema zacht, dan het hoofdthema, zonder stop terug naar 0:12. Bijna lege maten 3%. In de emulator 0 afgekapte noten, 0 overlopen, piek 117/127. `previews/fu_vs_trio_nieuw_o.mp3` (stereo). Wacht op Jordi.
- **Jordi over Battle! Gang op dembow v1 (22 dec):** "ik ben geen fan, het is een melancholisch traag nummer, niet zoals van die oudere reggaeton die je nog in de club zou draaien, voelt ook niet als een
  battle theme" en "en een fluit toon die weer teveel wil doen". Gemeten (`energie_studie.py`): 2,5 inzetmomenten/s en noten van 0,25-0,55 s, Gen 3-gevechten ±7 en 0,15 s. De "fluit" is waarschijnlijk
  `fu_synthpluck` (98% een boventoon; niet bevestigd door Jordi) → **v2** (647 `MUS_FU_VS_GANG_CLUB`, `fu_sfeer.py gang3`, 104 bpm, `previews/fu_vs_gang_club_v2.mp3`), nieuw geschreven:
  0:00 loopje omhoog, beat met koperstoten, stop en roffel · 0:09 synthriff met herhaalde tonen, tweede keer met koper ertussen · 0:28 trompet en hoorn, strijkers staccato antwoorden · 0:46 break: beat, bas, pauken, lage
  riff · 0:56 riff klimt elke maat (Bb C Dm), koper in blok, stop en roffel · 1:14 lus naar 0:09. Beat en drumklank gelijk aan dembow v5, alleen sneller. Nootlengte 0,12 s, 4,8 inzetmomenten/s. Wacht op Jordi.
- **Jordi over Battle! Gang v2 (22 dec):** "nee het is elke keer hetzelfde, want nu doe je het weer 1 synth de hele melodie laten spelen"; "je wil bijna altijd hetzelfde idee nummer maken".
  Gemeten (`lijn_check.py`): in 614, 645, 647 en Realm Trio O speelt in 87-100% van de blokken van twee maten een instrument een doorlopende lijn → **v3** (648 `MUS_FU_VS_GANG_KRETEN`, `fu_sfeer.py gang4`, 104 bpm,
  `previews/fu_vs_gang_kreten_v3.mp3`), ander idee: geen melodie en geen akkoordenschema. De basriff van twee maten is het nummer; koper, strijkers, synth, trompet en pauken roepen er elk hooguit drie noten tussendoor (11%).
  0:00 intro, stop en roffel · 0:09 riff, om de vier maten roepers erbij, 0:28 riff drie halve tonen hoger · 0:37 tum weg, daarna beat zonder bas · 0:46 allen samen op de basriff · 0:55 riff met alle kreten · 1:05 beat en pauken ·
  1:14 riff klimt elke maat een halve toon, stop en roffel · 1:23 lus naar 0:09. Beat gelijk aan dembow v5. Wacht op Jordi.
- **Jordi over Battle! Gang v3 (22 dec):** "het is nog steeds erg vlak en kalm, plus het heeft geen intro"; "het is niet erg als een instrument wat dominanter aanwezig is, maar een nummer waar vrijwel alles bepaald wordt door
  1 instrument zonder veel support is gewoon super chiptune en beetje saai, maar dat is nu iig niet"; "kijk ook vooral hoe andere muziek uit emerald het doet, want daar heb je dat eigenlijk nooit, dat gevoel".
  Gemeten: Emerald-gevechten openen met twee maten chromatische loopjes (13-14 aanslagen/s) en lopen daarna door op 7/s; v3 had 1-4 en 3-5. Steun (`steun_studie.py`, 24 Emerald-nummers): vaak ook een instrument voorop
  (Route 101 fluit 87%), maar de sterkste steun is meestal 75-105% zo sterk en vult de gaten; 615 94% en 83%, Gang v2 55% en 6% →
  **v4** (649 `MUS_FU_VS_GANG_AANVAL`, `fu_sfeer.py gang5`, 112 bpm, `previews/fu_vs_gang_aanval_v4.mp3`): 0:00 intro zonder beat (klappen van allen, loopjes in 32sten omlaag en omhoog, 3+3+2 samen, roffel, stilte) ·
  0:09 kopersectie driestemmig, strijkers antwoorden · 0:26 strijkers voorop, hoorn en trombone met een eigen tegenlijn, elke maat een ander akkoord · 0:43 tum weg, pauken en laag koper, klim · 0:51 climax, akkoorden klimmen elke maat ·
  1:06 loopje uit de intro, lus naar 0:09. Motor (synthbas, twee blokgolven, ruis) stopt nooit. 15 aanslagen/s in de intro, daarna 6-7; steun 83%, gaten 41% (op de pa speelt bewust niets). Piek 113, 0 afgekapt. Wacht op Jordi.
- **Jordi over O (22 dec):** "ok, er gaan weer een aantal dingen goed, maar para dingen kunnen beter"; "tot aan 20 sec is alles perfect, maar dan is het tweede deel van deze maat een beetje in elkaar zakkend, ipv de melodie volgend met een iets hoger einde"; "En dat is daarna ook telkens, het vierde deel van elke volledige melodie lijn ben ik niet helemaal tevreden over"; "tot aan 45 sec gaat het opeens alle kanten op, vanaf 45 sec komt er een keyboard oid op de achtergrond die echt een heerlijk ritme aan het spelen is [...] die is echt heel goed en die verdwijnt eigenlijk te snel, op 51 sec is die weer weg, had graag die wat langer gewild. Het hoofdthema dat er in 1 keer op klapt is goed, maar nog net niet hard genoeg, maar dat heeft er waarschijnlijk ook mee te maken dat de melodie toch nog net een beetje aan de melancholische kant is"; "Rond 1:07 is wel een tof moment, maar die laatste climax is nog steeds niet helemaal wat ik wil horen, het is nog steeds niet het idee dat je krijgt bij dát deoxys stuk".
  Nagekeken: het enige wat op 0:45 begint en op 0:51 stopt is het dichte patroon van de gedempte gitaar (32, zestienden, `slag(r, 'dicht')`), over het PSG-loopje dat al liep. Deoxys 45 s (maat 30-37): bas, strijkers en beide leads spelen samen hetzelfde korte hakkende motief van twee tonen, een loopje van 12 aanslagen per maat eronder, na 4 maten alles een hele toon hoger; onze climax had lange zangnoten.
  Jordi biedt aan de zinseinden te neurien; omzetten met `tools/grounded/neurie.py`. Daarna versie P.
- **Realm Trio P (22 dec, song 650, `trio_theme.py p`): melodie, percussie en climax zijn van Jordi.** Hij neuriede ze (`muziek/neurie_realm_trio.ogg`, `muziek/neurie_realm_trio_climax.ogg`); omgezet met `neurie.py`. Zijn thema zat precies op ±172 bpm.
  - Thema, vier regels van vier maten: E G A B A G | E- | B A G B | F#- ; E G A B A G | hoge E- | E D A (6+6+4) | F#- ; E G A C A G | E- | C A G C | F# G ; E G A B G D | hoge E- | E B G (6+6+4) | slot op de hoge F#.
  - Percussie: elke tel drie slagen vlak na elkaar (zestienden 0 1 2, 4 5 6, 8 9 10, 12 13 14; in ronde 1 door Claude verkeerd gelezen als twee), met een oplopende reeks achtsten vanaf 6; daarna een klim B C D E in halve noten.
  - Climax in kwarten: E E- | D E D B | D B- G | A B A G, herhaald, dan omhoog: E- F# | G F# D G | A- | G- F# | G F# D E | B-, slot in achtsten.
  - Jordi: "het einde van dat stuk wil ik eigenlijk een soort drum opbouw die steeds sneller gaat, dan zou ik weer opnieuw willen beginnen met het stuk dat ik gedududu'd heb, maar dan nog een partij krachtiger en wat meer ondersteuning van andere deuntjes die niet per se het zelfde meespelen maar de muziek ondersteunen, daarna wil ik dit stuk als climax en let erop dat ik misschien niet alles 100% netjes heb gedaan"; over de climax: "zoals ik hem ff improviseerde".
  - Indeling: 0:12 thema | 0:34 percussie, trom steeds sneller | 0:45 thema krachtiger, fluiten en later zampoña's met een eigen deuntje | 1:08 climax | 1:30 thema zacht | 1:41 lus naar 0:12. Eigen invulling van Claude: akkoorden, tegenstemmen, rust. Rechtgetrokken: tonen net naast de toonladder, climax van ±160 naar 172 bpm. `previews/fu_vs_trio_nieuw_p.mp3` (stereo).
- **Jordi over Battle! Gang v4 (22 dec):** "ja en in route 101 is het totaal niet irritant, sterker nog voor veel mensen heel mooi en nostalgisch"; "Deze battle gang begint zeker ergens op te lijken, het begin ritme vind ik sterk, net als de reprise rond 50 sec,
  maar hij mag nog wat wat meer evil in zijn geheel. Opbouw nummer is goed, we komen in de buurt nu". Gemeten (`duister_studie.py`): v4 had 63% grote terts en 28% van de noten onder C4; Aqua/Magma en hun leider tritonus 14-15%, kleine secunde 15-16%, 62-68% onder C4 →
  **v5** (651 `MUS_FU_VS_GANG_DUISTER`, `fu_sfeer.py gang6`, `previews/fu_vs_gang_duister_v5.mp3`): ritmes en opbouw gelijk aan v4, andere tonen. Mineurakkoorden die met halve tonen schuiven, tritonus 19%, kleine secunde 27%, grote terts 26%;
  strijkers en blokgolven lager, lage trombone in plaats van de synth, koor in tritonus op 0:43. Climax klimt nu in mineur. Piek 117, 0 afgekapt. Wacht op Jordi.
- **Jordi over Realm Trio P (22 dec):** "het percussiestuk is niet helemaal goed vertaald, trager tempo dan ik in gedachten had (tonen weggevallen?) en in de climax lijken tonen weg te vallen, want die is niet accuraat. Verder vind ik hem op wat afwerkingsfoutjes na goed"; "op 1:19 komt er wel een vet instrument bij die ook meteen wordt afgekapt", "het is eens oort hoge achtergrond toon die snel speelt"; "en de climax is niet goed vertaald naar hoe episch ik de voiceclip probeerde te maken"; "ik probeerde aan het einde ook te verhogen, maar mijn stem is aan de lage kant".
  Hij stuurde de climax nog twee keer, geneuried en gefloten (`muziek/neurie_realm_trio_climax_2.ogg`, `_fluit.ogg`): "aan het einde van de maat versnelt de percussie, maar moet de melodie niet stoppen, maar dat kan ik eenstemmig natuurlijk niet nadoen"; "let erop dat ik mogelijk valse noten geproduceerd kan hebben, of instabiele" →
  **P ronde 2** (zelfde song 650, `previews/fu_vs_trio_nieuw_p2.mp3`): percussie drie slagen per tel; climax opnieuw uit beide clips (E- D E | D B D B- | G A B | A G F# E | E- F# G | F# D G E-, tweede keer het slot een terts hoger); strijkers en hoorns in octaven, tonen aangehouden (kwarten klonken maar half door: uitklinktijd), koor en slaande gitaarakkoorden.
  In maat 7-8 en 15-16 van de climax versnelt het slagwerk terwijl de melodie doorspeelt; de tonen daar zijn van Claude (A- G F#, slot C B C D). Het snelle hoge figuur van 1:19 (strijkers) loopt nu door tot het eind van de climax, 1:30. Rest gelijk. Wacht op Jordi.
- **Jordi over Realm Trio P ronde 2 (22 dec):** "op 22 sec was die hoger bedoeld, wat meer zoals 33 sec, maar minder explosief, op 28 sec gaat de toon ook een andere kant op dan ik bedoeld had, de percussie was meer een soort gallopperend/rollend geluid, met aan het einde van elke lijn en echt percussie einde van de lijn, die is erg messy overgenomen, transitie daarna is ook niet top, met een heel irritant fluitje op 46 sec, grappige is dat de melodie daarna 1e 2 lijnen wel zoals bedoeld zijn, de climax herken ik niet goed terug"; "ja misschien om de onderdelen even los van elkaar te trekken"; "en de goede stukken die kunnen ff weggelaten worden" →
  **P ronde 3** (song 650), los gestuurd: `previews/fu_trio_p3_deel1_thema.mp3`, `_deel2_percussie` en `_deel4_climax` (eerst Jordi's opname, dan het nummer), `_deel3_overgang`; geheel: `fu_vs_trio_nieuw_p3.mp3`.
  - 0:22 slot van regel 2 op de hoge F#, zachter dan 0:33. Regel 3 (0:28, ook na 0:46) is regel 1 opnieuw, op G A E D.
  - Percussie: drie regels van twee maten. 1) zes keer galop (slag op de tel, roffeltje dat op de derde zestiende landt), dan twee zware slagen met opmaat; 2) zes keer galop, dan A B D E in achtsten; 3) vijf keer galop, dan zes achtsten E E E E B B. Alleen slagwerk, toms en bas; de band speelt alleen de regeleinden.
  - Overgang: B en C met roffel, D en E lang, tomloop; geen fluiten. De tegenlijn na 0:46 ligt nu bij de hoorns, een octaaf lager.
  - Climax: tonen uit beide clips klopten al, de begeleiding lag eroverheen. Koor, strijkers en hoorns zingen de melodie, luider dan de band; snel figuur boven de melodie; de zelfbedachte loopjes in maat 7-8 en 15-16 eruit, de melodie houdt daar haar slottoon aan. Wacht op Jordi.
- **Jordi over Realm Trio P ronde 3 (22 dec):** "percussie is een bende wat je daar gedaan hebt, te hard en te weinig, lijkt nergens op, veel minder goed dan eerst, bijna hardcore, deel 1 klopt, overgang is lastig te zeggen gezien de percussie totaal niet klopt, de climax klopt niet, hele andere akkoordprogressie, ik weet niet hoe het beter te beschrijven, gaan minder op en neer?"; "bij percussie en climax moet je alles even weghalen en proberen puur de akkoordprogressie te spelen" →
  deel 1 (thema 0:17-0:34) ligt vast. Alleen akkoorden (`tools/grounded/akkoorden.py`, strijkers en bas): `previews/fu_trio_akkoorden_percussie.mp3`, `_climax_a` (Em G C Em | Em G Em C, per twee maten), `_climax_b` (Em C Em C, per vier maten), en `fu_trio_climax_melodie_kaal.mp3` (alleen de melodie).
  Opnieuw gemeten in beide clips t.o.v. zijn eigen E: regel 2 is E F# G | F# E G E (stond: D in plaats van de tweede E), regel 4 blijft dicht bij elkaar, G A A | G F# A G (stond: tot de hoge B). In ronde 3 wisselde het akkoord elke maat.
  `song_p` heeft dit al (`TRIO_AK=a/b`), met de percussie weer als band en zachter; nog niet gestuurd, eerst de akkoorden. Wacht op Jordi.
- **Jordi over de kale akkoorden (22 dec):** "de percussie is geen percussie meer, het moet een soort galop percussie zijn"; "climax a en b echt geen idee wat dat is, climax melodie dat is hem! Je had hem dus wel, maar hoezo kwam dit niet naar voren? bij 8-10 sec probeerde ik van die sneller wordende drums na te doen en liet ik de melodie even los, vanaf 10-11 sec (weet niet precies meer) pak ik de eerste lijn weer op, is dezelfde in principe, en 19-20 sec komt er weer een afsluitende super snel wordende drum erin" →
  **climaxmelodie ligt vast** (`previews/fu_trio_climax_melodie_kaal.mp3`). **P ronde 5** (song 650): climax vanaf die melodie opgebouwd: strijkers voorop, bas blijft op E (C waar de drums versnellen), galop eronder, hoorns zacht een octaaf lager; maat 7-8 versnellende drums, maat 15-16 kwarten tot 32sten; snel hoog figuur zacht in de tweede helft.
  Percussie: galop met bombo, caixa-roffel en toms; twee versies: a = alleen slagwerk en bas (`TRIO_PERC=a`), b = strijkers en gedempte gitaar spelen het ritme zacht mee (staat in song 650). `previews/fu_trio_p5_percussie_a.mp3`, `_b`, `fu_trio_p5_climax.mp3`; geheel `fu_vs_trio_nieuw_p5.mp3`. De climax is nu bewust dunner en zachter dan het thema ervoor; vullen pas als Jordi hem herkent. Wacht op Jordi.
- **Jordi over Battle! Gang v5 (22 dec):** "de intro van 0 tot 4 seconden is 2 loops, maar ik zou nog 1 loop erbij vet vinden, zonder dat stuk erna weg te halen. de main melodie is best ok de eerste 2 seconden, maar daarna zakt die telkens een beetje in en klinkt het tempo
  wat gek, bij de vertraging merk je dat wat meer, vanaf 26 sec is er weer een hoge toon die te lang een melodie wil spelen met wat gekke hele korte hoorns op de achtergrond, dat stuk met die koren daarna wel weer geinig en van 48 sec begon het hoogtepunt te ontstaan, maar die wordt te vroeg
  afgekapt, die call and respons daarna iwe l geinig, maar gaat uiteindelijk ook te weinig echt een richting op" →
  **v6** (652 `MUS_FU_VS_GANG_CLIMAX`, `fu_sfeer.py gang7`, `previews/fu_vs_gang_climax_v6.mp3`): 0:00 drie introloops, elk een halve toon hoger, daarna het bestaande stuk · 0:11 hoofdmelodie: het ritme van de eerste twee seconden in elke maat, om de vier maten een klim ·
  0:28 vier maten laag koperthema (was acht maten hoge lijn) · 0:36 koor · 0:41 opbouw, nu vier maten · 0:49 climax: eigen brede melodie, acht maten · 1:06 call and response, steeds korter op elkaar, dan samen · 1:15 loopje, lus naar 0:11. Piek 117, 0 afgekapt. Wacht op Jordi.
- **Jordi over ronde 5 (22 dec):** "b is beter maar het mag meer pokemon, bij climax komt de melodie nu weer niet meer naar voren, precies hetzelfde probleem als eerst, en de drums sluiten ook niet goed aan op het ritme"; "wacht wat betreft de percussie, ik bedoel gewoon de percussie die al in het nummer zit, vanaf 5/6 sec vanaf het begin van de goedgekeurde intro"; "die was ik aan het nadoen"; "ja die vond ik zo goed dat die in mn hoofd kwam en ik die dus wilde laten terugkeren in het nummer" →
  **P ronde 6** (song 650, `previews/fu_trio_p6_percussie.mp3`, `fu_trio_p6_climax.mp3`, geheel `fu_vs_trio_nieuw_p6.mp3`): percussiestuk = intro maat 4-7 (galop in de charango 0 2 3 per tel, bombo met rand, bas in achtsten, Emerald-kick en -snare), op 172 bpm, met zijn drie regeleinden en de snareroffel uit de intro.
  Climax: melodie op strijkers en trompet, zelfde toon; hoorns en gitaar eruit, snel hoog figuur heel zacht; eronder hetzelfde introritme; versnellende drums op de plekken uit zijn clip. Gemeten met `stemmeting.py` (melodie boven begeleiding op eigen tonen): ronde 5 in de tweede helft 5-12 dB, nu 11-20 dB; de goedgekeurde regels na 0:46 zitten op 11-14 dB. Wacht op Jordi.
- **Jordi over ronde 6 (22 dec):** "ja maar nu moet je die percussie nog omzetten naar de maat die ik in gedachten had, dit is net teveel copy paste"; "climax is weer verkeerd, waarom gaat dat nu telkens fout?" →
  **P ronde 7** (song 650, `previews/fu_trio_p7_*`): percussie met de klank van de intro, maar per tel tu-du-dum op 0 1 2 zoals gemeten in zijn clip (de intro heeft 0 2 3). Climax: begeleiding eraf en laag voor laag terug, eerste helft los te horen: 1 kale melodie met bas, 2 met galop, 3 met drums, 4 met trompet (`TRIO_LAAG=1..4`; 3 staat nu in de song). Jordi wijst aan bij welke laag het misgaat.
- **Jordi over ronde 7 (22 dec):** "bij de climax zou vanaf 9 seconden er dus meer drums in moeten komen om de lijn af te sluiten, de galop moet niet in de climax want leidt af"; "de percussie volgt nog steeds niet de melodie die ik bedoel"; "vanaf 34 sec"; "en dat zijn dus 3 volle lijnen percussie en dan bouwt die dus terug"; "en elke lijn percussie sluit af met een klein beetje akkoordprogressie" →
  **P ronde 8** (song 650, `previews/fu_trio_p8_percussie.mp3`, `fu_trio_p8_climax.mp3`): percussie blijft in de galop op E (ronde 7 zakte naar D, meegekopieerd uit de intro); de lijnen sluiten af met E B E / A B D E / E B als korte akkoorden, daarna B C D E terug naar het thema. Toms gestemd (de sample klinkt 4 halve tonen lager dan zijn toets), pauk, tom, charango, gitaar en bas op dezelfde tonen.
  Climax: zonder galop; melodie dubbel op dezelfde strijkers (luider, zelfde klank als de goedgekeurde kale), rechte bas, kick en snare op de tellen; vanaf 9 s en 20 s snare, toms, kick en pauken steeds sneller terwijl de melodie blijft liggen. Wacht op Jordi.
- **Jordi over ronde 8 (22 dec):** "al beter, maar nog steeds niet helemaal, percussie sound is veranderd voor mijn gevoel, de gitaar wil de eerste lijn te snel afsluiten en het zou sws geen gitaar moeten zijn, tweede lijn is goed, derde lijn kapt ook te snel af, dus 1 en 3 zijn iets te kort voor mijn gevoel en dan is het laatste stuk ook net iets te kort voordat die terug gaat, herken je dit ook in vergelijking met mijn voiceclip of ben ik inconsistent?" →
  Nagemeten: het aantal tellen per lijn was gelijk aan de clip (lijn 1 2,7 s, lijn 2 2,9 s), maar in de clip klinkt de laatste B van lijn 3 0,8 s door, en vlak voor de laatste slag van de terugweg zit 0,3 s stilte; die slag blijft liggen tot de opname stopt. Bij ronde 8 werden die tonen afgekapt.
  **P ronde 9** (song 650, `previews/fu_trio_p9_percussie.mp3`, geheel `fu_vs_trio_nieuw_p9.mp3`): percussieklank weer als de intro (charango, bombo met rand, kick, snare; toms weg), geen gitaar, lijneindes op hoorn en strijkers; lijn 1 en 3 twee tellen langer, terugweg een maat langer met de stilte uit de clip. Het thema is ongewijzigd en schuift 2 maten op (thema 0:48, climax 1:10,6).
- **Jordi over de climax van ronde 8 (22 dec):** "eerste 3 seconden van de climax kloppen niet. Ik houd de tonen langer aan, daarna iets beter maar alsnog net iets te snel voor mijn gevoel, 6 tot 10 sec wel goed, maar de drum fill vult hem niet helemaal perfect, vanaf 17 seconden zijn de akkoorden ook niet meer correct en de toon zou door moeten zetten over de drums van 20 sec heen, die valt nu weg"; "het gaat traag, maar we gaan wel vooruit" →
  Nagemeten in clip 2: de eerste negen tellen duren 3,34 s (162 bpm), de rest loopt op ongeveer 172. Climax in ronde 9 (`previews/fu_trio_p9_climax.mp3`): eerste 3,4 s op 158 bpm, daarna 166, vanaf 6 s weer 172 (ook als de regel op 11,5 s terugkomt); tonen sluiten op elkaar aan. Vanaf 17,5 s: G (drie tellen), G, kort A, F#, G en die laatste G ligt door de drums heen tot het eind en zwelt aan.
  Drumfill zonder gaten: klappen op de tellen uit zijn clip, steeds dichtere roffel, toms mee.
- **Jordi over ronde 9 (22 dec):** "lijn 1 en 3 zijn nog niet gefixed te snel afgekapt door instrumenten die teveel verschillen en te langzaam zijn, dat was niet mijn intentie, climax akkoorden zijn nu goed, maar nu vertraagt het tempo ipv dat de akkoorden langer vast gehouden worden" →
  **P ronde 10** (song 650, `previews/fu_trio_p10_percussie.mp3`, `fu_trio_p10_climax.mp3`, geheel `fu_vs_trio_nieuw_p10.mp3`): in lijn 1 en 3 loopt de galop twee tellen langer door en spelen charango, bas en bombo zelf het slot, in het tempo van lijn 2 (geen hoorn of strijkers); lijn 2 en de terugweg gelijk. Climax: overal 172 bpm; elke toon klinkt door tot de volgende (in ronde 8 klonk een kwart maar 3/4 van zijn lengte, dat was het "te snel"). Tonen ongewijzigd. Wacht op Jordi.
- **Jordi over Battle! Gang v6 (22 dec):** "de melodie verandert te snel van octaaf, die mag telkens 1 keer dezelfde toonhoogte herhalen"; "verder ben ik alleen nog niet helemaal tevreden met het stuk tussen 28 en 36 sec maar heb daar niet direct een suggestie voor" →
  **v7** (653 `MUS_FU_VS_GANG_HERHAAL`, `fu_sfeer.py gang8`, `previews/fu_vs_gang_herhaal_v7.mp3`): v6, maar in de hoofdmelodie (0:11) en de climax (0:49) klinkt elke toonhoogte twee maten voor hij stijgt; 0:28-0:36 is nu de hoofdmelodie zelf: twee maten vraag (laag koper) en antwoord
  (strijkers, trompet), een maat samen, een klim het koor in. De rest is gelijk aan v6. Piek 116, 0 afgekapt. Wacht op Jordi.
- **Jordi over Battle! Gang v7 (22 dec):** "de climax is nu een beetje saaitjes en is nu alleen niks anders dan een toonverhoging, dat mag wat meer met drums enzo spelen als een echte reggaeton climax"; "verder is die goed" (dus de rest van v7 niet meer wijzigen) →
  **v8** (654 `MUS_FU_VS_GANG_DRUMS`, `fu_sfeer.py gang9`, `previews/fu_vs_gang_drums_v8.mp3`): alleen 0:49-1:06 is anders, de rest is noot voor noot v7. Twee keer vier maten: melodie voluit met bekkenslag | halve melodie, timbales antwoorden | melodie voluit met timbales ertussen |
  alles weg behalve de beat, dan een roffel die de volgende klap in knalt (tweede keer langer, de call and response in). Piek 116, 0 afgekapt. Wacht op Jordi.
