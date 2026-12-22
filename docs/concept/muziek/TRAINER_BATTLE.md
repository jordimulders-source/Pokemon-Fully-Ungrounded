# Battle! Trainer (Fully Ungrounded): onderzoek en plan

Opdracht (Jordi, 18 dec): "Tijd voor de eerste reguliere trainer battle theme van de nieuwe game. Doe research naar
kenmerken van battle themes over de jaren heen in alle pokemon games. We doen licht pan Latino invloeden qua
instrumentatie, maar echt heel licht, omdat we het hele continent afgaan. Het moet een nummer zijn waar je na 100en
keren nog niet genoeg van krijgt, dus geen irritante geluiden erin. Stel vragen als dingen onduidelijk zijn"

## 1. Gemeten in de repo (vanilla-MIDI's, `scratchpad/ana.py`)
| Nummer | Tempo | Intro vóór de loop | Loop | Bas (aanslagen/tel) | Melodie (aanslagen/tel) |
|---|---|---|---|---|---|
| Emerald trainer (`mus_vs_trainer`) | 198 bpm | 40 tellen (10 maten, ±12 s) | 256 tellen = 64 maten (±78 s) | 2,0 (doorlopende 8en) | 0,67 |
| Emerald wild / gym / rival | 196 bpm | 40–44 tellen | 128–208 tellen | 2,0 | 0,6–0,7 |
| FRLG trainer (`mus_rg_vs_trainer`) | 172 bpm | 56 tellen | 236 tellen (±82 s) | 1,8 | 0,8–1,0 |
| FRLG wild / gym | 182–186 bpm | 8–40 tellen | 96–168 tellen | ±2 | ±1 |

- Alle vanilla-gevechtsnummers draaien rond **C** (majeur/mixolydisch) met **C# = bII** als kleur (Emerald-trainer:
  toonklassen C G F D Bb E C# D#). Die verlaagde tweede trap geeft het dreigende, Frygische randje.
- **Melodie in lange noten boven een bas in doorlopende 8en.** De melodie heeft maar ±0,7 aanslag per tel bij 198 bpm:
  zingbaar, in halve tijd, terwijl bas en drums het tempo dragen. Dat is de belangrijkste reden dat het niet gaat
  vervelen: het oor volgt een rustige lijn, de energie zit eronder.
- Eén loop van 64 maten (±80 s): lang genoeg dat een gemiddeld gevecht (1–3 min) maar 1–2 keer rondgaat.

## 2. Kenmerken door de generaties heen (algemene kennis, niet per nummer nagemeten)
- **Gen 1–2 (Kanto, Johto):** 4 kanalen. Sprintende chromatische aanloop (dalende loop van 16en, door C en G omlijnd),
  daarna een heldhaftige hook en een bas die in octaven springt. Johto: meer syncopen, de bas is bijna een tweede melodie.
- **Gen 3 (Hoenn):** synth-koper en strijkers in GBA-klank, paukenslagen op de accenten, unisono-stoten in de intro,
  bII- en bVI–bVII–I-wendingen. Snel (±196–198 bpm).
- **Gen 4 (Sinnoh):** piano-ostinato en koper; strakke, bijna techno-achtige bas; heel herkenbare intro.
- **Gen 5 (Unova):** rock: ritmegitaren, drumkit op de voorgrond, snelle loopjes; intro's met een dramatische 'drop'.
- **Gen 6 (Kalos):** orkestraal met elektrische gitaar; iets minder druk, meer groove.
- **Gen 7 (Alola):** **regionale kleur, licht toegepast**: houtpercussie en tropische tinten onder een gewoon
  Pokémon-gevechtsnummer. Precedent voor wat wij willen.
- **Gen 8 (Galar):** rock/elektronisch; de gymthema's met publieksgezang als regionale knipoog.
- **Gen 9 (Paldea, Spanje-geïnspireerd):** Spaanse gitaar, handgeklap en trompet als kleur in een verder klassiek
  gevechtsnummer. Het dichtstbijzijnde precedent: Iberisch/Latijns, maar het blijft Pokémon.

**Vaste bouwstenen in alle generaties:**
1. **Intro als aanloop** (1–14 maten): chromatische of unisono-loop, stoten op de maat, in sync met de transitie; daarna
   meteen de hook. Het intro speelt één keer, de loop eindeloos.
2. **Hook van 2–4 maten**, gesequenced (herhaald op een andere trap), vraag-en-antwoord tussen lead en koper/tweede stem.
3. **Contrastdeel (B)**: rustiger, langere noten, vaak in de parallel- of relatieve toonsoort; daarna een opbouw (bridge)
   terug naar A. Zonder B gaat een gevechtsnummer zeuren.
4. **Doorlopende motoriek**: bas in 8en, arpeggio's of ostinato op een PSG-kanaal, snare op 2 en 4.
5. **Modale kleur**: majeur met bII, bVI en bVII, chromatische doorgangen; nooit zuiver vrolijk of zuiver duister.
6. **Naadloze loop**: geen slotgevoel aan het eind van de loop; de laatste maat stuwt terug naar het begin.

## 3. Waarom je er na honderden gevechten nog niet genoeg van hebt (eisen voor ons nummer)
- De hook zit in de **melodie, niet in een klankje**. Geen gimmickgeluid dat elke maat terugkomt.
- **Geen schelle of fluitende klanken als constante**: geen apito (fluitje), cuíca, schelle blokgolf-lead op hoog
  volume, geen hoge aangehouden tonen. Meten: aandeel energie > 4 kHz per partij (zie `tools/grounded/MUZIEK.md`).
- Melodie in halve tijd boven stuwende bas (zie §1); dynamiek per sectie.
- **Variatie bij herhaling**: de tweede keer A krijgt een tegenmelodie of ander instrument, niet exact hetzelfde.
- Loop van ±64 maten (±75–80 s) met een echt B-deel.
- Geen 2-maatse riff die langer dan 8 maten ongewijzigd doorgaat.

## 4. Pan-Latijnse invloed, echt heel licht (voorstel)
- **Tresillo (3-3-2)** in bas en stoten: het gedeelde ritme van cumbia, salsa, samba, reggaeton én al veel
  Pokémon-gevechtsnummers. Het is de natuurlijke brug: hoorbaar Latijns zonder 'genre'.
- **Percussielaag onder de gewone drumkit**: conga/bongó-patroon en shaker (PSG-ruis), claves heel spaarzaam.
- **Charango of cuatro als ritmische kleur** (korte rasgueo-slagen op de offbeats), niet als lead.
- **Kopersteken in salsa-stijl** (trompet/trombone, al in de `fu`-set) als antwoord op de hook.
- Geen lead op quena of zampoña (Jordi, 23 okt: "niet elk nummer moet een fluitje de melodie laten spelen"; en ze
  klonken vals). Hoogstens een korte kleur in het B-deel.
- Instrumenten uit de gedeelde set `fu` (`tools/grounded/fu_samples.py`); ontbreekt er een, dan daar toevoegen.

## 5. Antwoorden van Jordi (18 dec)
- Latijnse kleur: "Soort van up tempo salsa ritme is tof. Beetje zoals Mario kart heeft gedaan in Dry Bones Burnout,
  indien je dat kan inzien". (Claude kan audio niet beluisteren en de MarioWiki-pagina was vanuit de sessie niet
  bereikbaar; bekend is alleen dat de intro bongó's, accordeon en piano heeft. Niet ingevuld.)
- Lead: synth-koper. Sfeer: heldhaftig-dreigend. Aanpak: 2–3 korte schetsen, Jordi kiest er één.

## 6. Schetsronde 1 (`tools/grounded/fu_trainer_battle.py`, songs 624–626)
Synth-koper = trompet + PSG-blokgolf (Emerald-envelope), in de herhaling de hoorn erbij. Salsa: tumbao-bas, piano-
montuno, conga-tumbao, clave 2-3, campana, shaker op PSG-ruis. Elk: 2 maten intro + A (8) + A' (8) + B (8), ±30 s loop.
| Schets | Toonsoort | Tempo | Kenmerk |
|---|---|---|---|
| A (624) | D-mineur + bII (Eb) | 192 | Pokémon-drums (kick/snare backbeat) mét salsapercussie; hook in tresillo-ritme (3+3+2); B op strijkers + bongó |
| B (625) | A-mineur + bII (Bb) | 188 | puurder salsa (geen backbeat); vraag-antwoord lead/trombone-stoten; B = mambo-riff (trombone + hoorn, dan trompet) |
| C (626) | F-majeur/mixolydisch + bII (Gb) | 196 | klassiek Gen 3: bas in 8en + PSG-arpeggio's in A; B = salsa-break (montuno, conga's, clave), dan strijkers |
- Vanilla-instrumenten toegevoegd aan de `fu`-set (geen extra ROM-ruimte): 4/6 PSG (Emerald-gevecht), 47 pauken,
  48 strijkers, 60 hoorn.

## 7. Feedback Jordi op ronde 1 (18 dec)
"ik vind eigenlijk geen enkele goed. Je doet eigenlijk consistent nummers maken waar 1 toon vrijwel de hele melodie
bepaalt waardoor het heel eentonig en chiptune achtig klinkt, de salsa variant klinkt vrijwel volledig als Keccles zn
theme, dus dat moeten we niet doen"
- Alle drie afgekeurd. Salsa valt af (te dicht bij Battle! Keccles).
- Gemeten wat vanilla anders doet: de twee melodiesporen van Emerald-trainer **wisselen elke 4–8 maten van
  instrument** (spoor 1: orgel → strijkers → pauken → hoorn → orgel; spoor 2: orgel → hoorn → trompet → strijkers →
  orgel → piano → hoorn), en de twee sporen spelen de melodie tegelijk in **verschillende klanken** (orgel + hoorn,
  strijkers + trompet). Gym leader idem (strijkers, trompet, hoorn, piano wisselen af); FRLG-trainer wisselt orgel,
  gitaar, accordeon, trompet. Onze schetsen hadden de hele melodie op één klank (trompet + blokgolf).
- Jordi op de vraag of hij één klank bedoelt: "precies wat jij nu zegt hierboven". Latijnse kleur: "maak een paar
  variaties, het moet heel licht zijn, zodat het wel een battle theme achtig iets blijft".

## 8. Ronde 2 (18 dec): één nieuw nummer in drie lichte kleuren (songs 624–626, zelfde bestand)
Nieuwe melodie, E-mineur met bII (F), 192 bpm. Intro 4 maten, A 16 (vier frasen), B 8 (lyrisch, halve tijd), C 8
(koper vraagt, strijkers + orgel antwoorden, chromatische loop terug). Loop 40 s, intro 5 s.
**Melodie wisselt elke frase van klank en ligt steeds in twee instrumenten tegelijk:**
| Frase | Melodie | Tweede klank | Tegenstem |
|---|---|---|---|
| A1 | strijkers | hoorn (octaaf lager) | – |
| A2 | orgel | trompet (octaaf lager) | hoorn |
| A3 | trompet | strijkers (unisono) | trombone |
| A4 | strijkers | orgel (unisono) | koperstoten |
| B1 | piano | strijkers (octaaf lager) | – |
| B2 | orgel | hoorn (octaaf lager) | trombone |
| C | trompet + trombone (vraag) | strijkers + orgel (antwoord) | – |
PSG alleen als zachte kleur (arpeggio, terts onder de melodie), nooit als lead. Varianten verschillen alleen in het
kleurspoor: **A** percussie (conga's op de offbeats, bongó-opmaten, shaker), **B** Andes (zachte charango-slagen op
de offbeats, bombo onder de kick), **C** latin rock (gedempte gitaarslagen in 8en).
Metingen: 0 overlopen, piek 93–99/127, RMS ±2300 (-V086), energie boven 4 kHz 0,4%.

## 9. Feedback Jordi op ronde 2 (18 dec)
"Elk nummer dat je maakt blijft telkens hetzelfde doen, 1 toon die de hele melodie bepaalt en continu aanwezig is. Dat
is niet zo bij andere battle themes, zelfs niet in red blue, waar die een beetje op en neer gaat. Johto is bijv wel 1
synth geluid, maar het klinkt bijna alsof die door een keyboard gespeeld is, met meerdere tempowisselingen op de
achtergrond. in de hoenn battle theme, zijn er de hoorns die 1 melodie spelen, maar die worden telkens ondersteund door
een lekkere percussie, 1 andere melodie op de achtergrond en op momenten zelfs keyboards, een baslijn, wat jij doet
vanaf 5 seconden is telkens 1 dominante lijn aan geluid, met wat lichte percussie, dan stopt die, de volgende dominante
lijn met wat lichte percussie, dat maakt het heel erg budget"
- Gemeten in `mus_vs_trainer` (per 4 maten): steeds 5–7 sporen tegelijk actief. Twee melodiesporen samen (71% dezelfde
  aanslagen, meestal octaaf of kwart/kwint uit elkaar); bas altijd 8 noten per maat (grondtoon-kwint, schuift chromatisch
  mee, ook naar bII); pauken ±2,5 slagen per maat als ritmische percussie; PSG-sporen als tweede lijn of aangehouden
  akkoordpad; orgel/piano op momenten.
- Ronde 3: de textuur moet in elke maat gelaagd zijn (melodie + tweede melodie op de achtergrond + bas + volle percussie
  met pauken, en op momenten keyboards), niet één lijn na de andere.
- Aanvulling Jordi: "en in de moderne games zijn het gewoon meerdere instrumenten die samen een melodie spelen, vaak een
  gitaar of complexe synth ondersteund door bijv xylofoon, drums etc"
- En daarna: "nou dat hoeft niet eens per se, gezien je met gen 3 geluiden werkt". Ronde 3 volgt dus de Hoenn-opbouw
  zoals Jordi die beschreef: hoorns op de melodie, tegelijk een tweede melodie op de achtergrond, baslijn, volle
  percussie met pauken, op momenten keyboards.
- En: "dan heb je meer aan mijn gen 1 t/m 3 feedback, tenzij dat echt niet lukt, dan moeten we gaan samplen".
  Ronde 3 dus: melodie die op en neer beweegt (Red/Blue), keyboardachtig spel met ritmewisselingen eronder (Johto),
  Hoenn-opbouw (hoorns, tweede melodie, keyboards, baslijn, lekkere percussie). Lukt het niet met Gen 3-klanken: melden,
  dan samplen.

## 10. Ronde 3 (18 dec): gelaagd (songs 624–626, zelfde bestand en melodie als ronde 2, nieuw arrangement)
In elke maat klinken tegelijk (gecontroleerd: geen maat met minder dan 6 actieve lagen):
| Laag | A (16 maten) | B (8, lyrisch) | C (8, opbouw) |
|---|---|---|---|
| Melodie | trompet + hoorn (octaaf lager); beweegt op en neer (opmaten, omspelingen) | strijkers | koper vraagt (trompet + hoorn) |
| Tweede melodie | strijkers, eigen ritme, beweegt waar de melodie aanhoudt | hoorn | strijkers + orgel antwoorden |
| Keyboards | orgel op momenten (A2 offbeats, A4 gesyncopeerd) | piano-arpeggio in 8en | orgelstoten |
| Bas | 8en grondtoon-kwint-octaaf, naderingsnoot naar het volgende akkoord | kwarten/8en, lopend | 8en |
| Percussie | kick, snare met ghost notes, pauken als ritme, tom-fills elke 4 maten, crash, hihat | halve tijd + pauk | als A |
| PSG | arpeggio in 16en + aangehouden akkoordpad | idem, zachter | idem |
Kleuren als ronde 2: A percussie (conga's, bongó; shaker = PSG-hihat), B Andes (charango + bombo), C latin rock.
Elk instrument een eigen spoor (geen programmawissels). Metingen: 0 overlopen, piek 85–91/127, RMS ±2700 (-V076).
Hoofdpartijen 0% wegvallende noten; orgel/kleur 3–12% in de volste maten. Volume -V076 (ronde 2: -V086).
Vanilla tom (117) toegevoegd aan de `fu`-set voor de fills.

## 11. Feedback Jordi op ronde 3 (18 dec) + meting
"het probleem is nog steeds precies hetzelfde, de hoorn bepaalt de hele melodie en gaat van begin tot eind niet weg"
- Gemeten (solo-opnames uit de game, `solo_rms.py`): niet de luidheid. Melodie/rest-RMS Emerald 0,82, ronde 3 0,53.
- Rolkaart `mus_vs_trainer` per maat (loop vanaf maat 10): 10–13 strijkers melodie, hoorn antwoordt; 14–19 trompet
  melodie, strijkers pad; 20–27 strijkers-duet; 28–35 orgel melodie + PSG-duet als tegenmelodie; 36–43 piano melodie +
  PSG; **44–57 geen melodie**: pauken-patroon, hoorn aangehouden, PSG-riff; 58–65 hoorn/trompet + PSG; 66–73 orgel.
  De melodie verhuist elke 4–8 maten naar een ander instrument en het vorige gaat naar de achtergrond (pad); 14 maten
  zonder melodie. Ronde 3 had trompet + hoorn het hele A- en C-deel op de melodie.
- Jordi bevestigt de lezing ("ja exact"): de melodie komt en gaat, andere partijen nemen om beurten het voortouw,
  soms even geen melodie; geen instrument van begin tot eind.

## 12. Ronde 4 (18 dec): van scratch, rond de rolkaart (songs 624–626, zelfde bestand)
Jordi: "en begin gewoon van scratch he" / "dat werkt beter dan aanpassen". Niets uit ronde 1–3 hergebruikt: D-mineur (Eb
als bII), 188 bpm, nieuwe melodieën, akkoorden, baslijn en intro. Intro 4 maten (5 s), loop 40 maten (51 s).
| Maten (loop) | Melodie | Daaronder |
|---|---|---|
| A 1–4 | trompet | hoorn antwoordt in de lange noten, strijkers pad, bas in 8en, volle drums + pauken |
| A 5–8 | strijkers | koperstoten als ritme, orgel |
| B 9–16 | strijkers (lange noten, F-majeur-kant) | PSG tegenmelodie in 8en, orgel offbeats, hoorn pad, halve tijd |
| C 17–24 | **geen melodie** | gesyncopeerde basriff, pauken-patroon, koperstoten, PSG-riff vanaf maat 21, snareroffel + strijkersloopje naar D |
| D 25–32 | PSG-duet (tertsen) | piano comping, strijkers pad |
| E 33–40 | hoorn (laatste 4 maten trompet een octaaf erboven) | strijkers lopende 8en, orgel |
Kleuren als eerder: A percussie, B Andes (charango + bombo), C latin rock. Hoofdpartijen 0% wegvallende noten; pauken,
toms en kleur 2–10% in de volste maten.

## 13. Feedback Jordi op ronde 4 (19 dec): gestopt
"wat je nu doet is gewoon niet meer te redden, het nummer is veel te snel en je blijft elke keer opnieuw dezelfde fout maken. Alles tot 5 sec is top, maar daarna gaat die super overhaast door naar elke keer dezelfde instrument die veel te lang dezelfde melodie aanhoudt, stop maar even want ik denk niet dat het jou nog gaat lukken, in een ander gesprek over de mamallpa theme hebben we nu wel een doorbraak"
- De intro (tot 5 s) is goed. Het thema ligt stil; bij een nieuwe poging eerst de doorbraak uit het Mamallpa-gesprek lezen (`mamallpa_theme.py`, `docs/lessen/MUZIEK.md`).

## 14. Ronde 5 (22 dec): van scratch, twee melodieën tegelijk (songs 624–625) — afgekeurd, zie §15
Jordi (22 dec): "Doe een nieuwe poging voor een trainer battle theme". Van ronde 4 blijft alleen de intro (D-mineur, 188 bpm);
alleen de laatste twee tellen zijn een roffel in achtste triolen geworden. Die zijn even lang als de 16en op 141 bpm.
- **Tempo:** loop op **141 bpm (A)** of **160 bpm (B)**; dezelfde noten. Song 626 (oude C) is vrijgemaakt.
- **Lagen** (`LAGEN_STUDIE.md`): in A, B, D en E klinken twee zelfstandige melodieën tegelijk, elk los te zingen, met een eigen
  ritme en register en zonder verdubbeling. De bas heeft een eigen lijn (geen grondtoonherhaling), de pauken een vast figuur.

| Deel | maten | tijd A / B | melodie 1 | melodie 2 | begeleiding |
|---|---|---|---|---|---|
| A | 4 + 4 | 5 / 5 s | trompet → strijkers (hoog) | strijkers (lopend) → xylofoon (3-3-2) | drums, bas, pauken, later trombonestoten |
| B | 4 + 4 | 19 / 17 s | accordeon → piano | nylongitaar → accordeon | geen drumstel: conga's, bombo, shaker, bas |
| C | 8 | 32 / 29 s | geen | geen | chromatische basriff, pauken, xylofoon in 3 tegen 4, pizzicato, trombone met het intromotief |
| D | 4 + 4 | 46 / 41 s | hoorn → elektrische gitaar | strijkers → trompet | eerst bas + pauken, dan halve-tijd-drums |
| X | 4 | 60 / 53 s | geen | geen | pauken, bas, stoten hoorn/trombone tegen piano |
| E | 4 + 3 + 1 | 66 / 59 s | trompet → strijkers | piano → hoorn | volle band; slotloop samen (intromotief) |

- Een eerste versie van deze ronde (één melodie per moment, wel per maat wisselend) is niet opgeleverd: na de ontleding van de
  Realm Trio-schetsen dezelfde dag was duidelijk dat dat weer "1 toon" zou zijn.
- Xylofoon (13) en pizzicato (45) toegevoegd aan de `fu`-set (vanilla-samples, geen extra ruimte voor samples).

## 15. Feedback Jordi op ronde 5 (22 dec)
"Na de intro lijkt het een heel ander nummer te worden. Geef die intro eens een paar maten meer, je hebt dan de percussie en die
trompet, dan moet je eigenlijk nog een lijn percussie en dan de trompetten iets epischer, en dan komt de hoofdmoot en probeer de
rest van het nummer uit de intro te vormen. Die 1e vind ik te whimsical. Net Banjo game muziek, de tweede ook, niet echt trainer
battles."

## 16. Ronde 6 (22 dec): het hele nummer uit de intro gevormd (songs 624–625, `fu_trainer_battle.py`) — wacht op Jordi
Bouwstenen uit de intro: **X** = motief D D D – F E Eb D, **G** = groove (bas in achtsten, drums, pauken, orgel op de offbeat, stoten),
**R** = de loop van 16en. Eén tempo voor het hele nummer: **A** 188 bpm (het tempo van de goedgekeurde intro), **B** 172 bpm (dezelfde noten).
Alleen klanken uit de intro plus trombone; xylofoon, pizzicato, accordeon, nylongitaar en piano zijn eruit.

| Deel | maten | tijd A / B | wat er gebeurt |
|---|---|---|---|
| intro 1–4 | 4 | 0 / 0 s | R, X, G G: noot voor noot ronde 4 |
| intro 5–6 | 2 | 5 / 6 s | tweede slagwerklijn: pauken en toms in vraag en antwoord, marssnare, bombo; hoorn en trombone zwellen aan |
| intro 7–10 | 4 | 8 / 8 s | trompetten op X in vierstemmige akkoorden (trompet, trompet, hoorn, trombone), Dm–Bb–Eb–A7, loop omhoog |
| A | 8 | 13 / 14 s | hoofdthema = X op halve snelheid (trompet + hoorn), strijkers de tweede melodie, G eronder |
| A2 | 8 | 23 / 25 s | thema hoger op strijkers, hoorn de tweede melodie |
| B | 8 | 33 / 36 s | breed, halve tijd: hoorn + strijkers, dan trompet + hoorn; staartje F E Eb D |
| C | 8 | 43 / 47 s | niemand leidt: tweede slagwerklijn, X laag in bas, trombone en hoorn, stoten, later R op blokgolf |
| D | 8 | 54 / 59 s | X op eigen snelheid gaat per maat rond, orgel speelt een doorlopende tweede melodie |
| E | 8 | 64 / 70 s | de epische trompetten met strijkers ertegen, thema hoog, R loopt terug naar A |

## 17. Feedback Jordi op ronde 6 (22 dec)
"Nee dat stuk tussen 2 en 4 sec moet meer herhalen, laten we daar eerst op focusen"
"En als er geluid wegvalt heeft het dus geen zin om het toe te voegen, we bouwen voor de gba, ontzettend belangrijke regel"

## 18. Ronde 7 (22 dec): alleen de intro (songs 624–625) — A gekozen, zie §19
Tussen 2 en 4 s zit (188 bpm) het slot van het trompetmotief (tot 2,55 s) en daarna de groove. Daarom twee lezingen:
- **A:** de groove (2 maten) vier keer, daarna de trompetten in akkoorden.
- **B:** trompetmotief + groove om en om, vier keer, daarna dezelfde trompetten.
Beide: 14 maten (18 s), 188 bpm, toms als tweede slagwerklijn vanaf de derde herhaling (±7,7 s), trompetten vanaf ±12,8 s, 0 weggevallen noten.
De rest van het nummer volgt pas als de intro staat; ronde 6 is terug te bouwen met `fu_trainer_battle.py heel` (previews `fu_vs_trainer_a/b.mp3`).

## 19. Feedback Jordi op ronde 7 (22 dec)
"Ik bedoel A idd, maar hij hoeft maar 1 keer te herhalen en dan moeten de blazers wat meer euforisch zijn en hoger en dan begint de
hoofd melodie"

## 20. Ronde 8 (22 dec): intro + hoofdmelodie (song 624) — te euforisch, zie §21
188 bpm, 0 weggevallen noten.
| Tijd | maten | wat |
|---|---|---|
| 0:00 | 2 | loop en trompetmotief, ongewijzigd |
| 0:02,6 | 2 | groove |
| 0:05,1 | 2 | groove herhaald, met toms erbij |
| 0:07,7 | 4 | blazers in majeur, Bb–C–F–A7, motief stijgt per maat; top F6 (ronde 7: Eb6, Dm–Bb–Eb–A7); strijkers in achtsten eronder |
| 0:12,8 | 16 | hoofdmelodie A en A2 van ronde 6 (toms, een deel van conga's en orgel geschrapt); daarna herhaalt het fragment vanaf hier |

## 21. Feedback Jordi op ronde 8 (22 dec)
"Nee ik bedoel dat stukje op 6-7 sec aan het einde van de eerste herhaling. Laten we puur even dat doen en alles erna nog laten"
"Want het nummer wordt te euforisch"
"Nja euforisch is een groot woord, het is geeoon een typisch pokemon battle ding, dat er 2 lijnen zijn en dan die tweede net wat hoger
afsluit"

## 22. Ronde 9 (22 dec): twee lijnen, de tweede sluit net wat hoger af (songs 624–625) — **A goedgekeurd: "9a is perfect!"**
De eerste 6 maten (7,7 s, 188 bpm); alles erna is weggelaten. Lijn 1 = groove op 2,6–5,1 s, lijn 2 = dezelfde groove op 5,1–7,7 s (met toms).
De stoten zijn in beide lijnen gelijk (Bb, C), alleen de laatste drie verschillen: lijn 1 sluit af op A A A, lijn 2 hoger:
- **A:** D D D.  **B:** D E F (loopt op).
0 weggevallen noten. (Een eerdere versie met driestemmige stoten een octaaf hoger is niet gestuurd: veel te groot.)

## 23. Feedback Jordi op ronde 9 (22 dec)
"Johto trainer battle theme is een goed voorbeeld van het idee wat ik bedoel" / "9a is perfect!" / "Dat is precies waar ik op doelde" /
"Nu daarmee verder gaan en echt een reguliere trainer battle in gedachten houden, het is dus geen boss fight"

## 24. Ronde 10 (22 dec): een gewoon trainergevecht op intro 9a (song 624) — hoofdmelodie vals, zie §25
188 bpm, intro 7,7 s, loop 46 s, 0 weggevallen noten. Elk deel is 2 × 4 maten: lijn 2 herhaalt lijn 1 en sluit hoger af. Gemeten: Emerald
(`mus_vs_trainer`, maat 10–13 en 14–17) doet hetzelfde: drie maten vrijwel gelijk, slot C# → Bb wordt C# → Eb. Het Johto-thema zit niet in de repo.
| Deel | tijd | wat |
|---|---|---|
| intro | 0:00 | 9a, noot voor noot |
| A | 0:08 | trompet + strijkers samen, slot D → G |
| B | 0:18 | vraag en antwoord: intromotief laag op hoorn/trombone, strijkers antwoorden, trompet ertussen |
| A' | 0:28 | thema op strijkers, tweede melodie op hoorn |
| C | 0:38 | trompet + hoorn over Bb–C–Dm |
| groove | 0:49 | de twee groovelijnen van 9a, dan terug naar A (0:54) |
Geen boss fight: geen bekkens, toms of brede koperakkoorden in A–C, alleen lichte pauk op de eerste tel. Twee melodieën ± even sterk (solo-meting).

## 25. Feedback Jordi op ronde 10 (22 dec)
"Hoofdmelodie is dissonant en klinkt daardoor vals" / "Het wordt later wel beter, maar de start vanaf 8 sec is echt vals"

## 26. Ronde 11 (22 dec): hoofdmelodie herschreven (song 624) — "irritant hoog", zie §27
Gemeten: de instrumenten zelf zijn zuiver (≤ 7 cent). Het lag aan de noten: op zware tellen lagen tonen buiten het akkoord (E+G op Dm, A+C op Bb),
lijn 2 hield G tegen C# aan, en de bas liep met Eb door de E van de melodie.
Nieuw in A (0:08) en A' (0:28): alleen akkoordtonen, tweede stem in tertsen/sexten, Dm–Dm–Bb–C, lijn 2 eindigt op A7 en hoger; bas zonder halve-toonloopje.
Harde botsingen (`tools/grounded/dissonantie.py`): A 8% → 0%, A' 9% → 0%. Intro, B, C en groove zijn niet veranderd. 0 weggevallen noten.

## 27. Feedback Jordi op ronde 11 (22 dec)
"Vanaf 8 sec klinkt het gewoon irritant hoog, 28 sec en ertussen veel beter, maar 38 sec komt die hoge irritante toon weer terug."

## 28. Ronde 12 (22 dec): 0:08 en 0:38 lager (song 624) — "wel wat beter", zie §29
Alleen op 0:08 (A) en 0:38 (C) leidde de trompet hoog (D5–Bb5). Gemeten (`tools/grounded/schel.py`, 2–5 kHz): A 51,6 en C 51,1 dB, tegen 48,8 dB op 0:28.
- A: trompet en strijkers allebei een octaaf lager.
- C: trompet een octaaf lager, tweede stem van hoorn naar strijkers; een paar botsende noten eruit.
Nu zijn A en C niet scheller dan 0:28. Intro, B (0:18), A' (0:28) en groove zijn niet veranderd. 0 weggevallen noten.

## 29. Feedback Jordi op ronde 12 (22 dec)
"Ja is wel wat beter, maar je doet nu hetzelfde als de realm trio, dezelfde melodie de hele tijd door andere instrumenten. Vergelijk
dat met de hoenn en frlg trainer battles hoe zij een nummer opbouwen"

## 30. Vergelijking opbouw (`tools/grounded/opbouw.py`, per 4 maten; `vorm_studie.py`)
| | lus | melodieën | herhaling | opbouw |
|---|---|---|---|---|
| Hoenn (`vs_trainer`) | 64 maten | 13 | 43% | elke 8 maten een nieuwe melodie én andere begeleiding; een lijn komt één keer direct terug met een ander slot; basriff-deel (34–41), kaal deel (42–57), hoornmelodie over blokgolf (58–65), pas in 66–73 keert de intro terug |
| FRLG (`rg_vs_trainer`) | 59 maten | 24 | 11% | vrijwel doorlopend nieuw; begeleiding verandert mee (16en, orgelloopjes, stoten) |
| Ronde 12 | 36 maten | | | 0:28 was 100% gelijk aan 0:08; bas, orgel en drums liepen overal gelijk door |

## 31. Ronde 13 (22 dec): elk deel een nieuwe melodie (song 624) — veel goedgekeurd, zie §32
188 bpm, lus 54 maten (69 s), 16 melodieën, herhaling 36%, 0 weggevallen noten, geen harde botsingen in de nieuwe delen. Binnen elk deel blijven het twee
lijnen met een hoger slot, behalve D.
| Deel | tijd | melodie | begeleiding |
|---|---|---|---|
| intro | 0:00 | 9a | |
| A | 0:08 | trompet + strijkers (ongewijzigd) | groove met orgel |
| B | 0:18 | vraag en antwoord (ongewijzigd, op één basnoot na) | groove met orgel |
| C | 0:28 | nieuw: strijkers met lange tonen, hoorn loopt ertussen | geen orgel, open drums |
| D | 0:38 | nieuw: niemand leidt; basriff + trombone | toms en pauken, korte stoten, daarna blokgolf |
| E | 0:49 | nieuw: gesyncopeerde orgelmelodie, lage trompet eronder | andere kick, conga's |
| F | 0:59 | nieuw: hoornmelodie, strijkers antwoorden | stampende kwarten, blokgolf-achtsten |
| intro | 1:09 | 9a keert terug, op 1:17 weer A | |

## 32. Feedback Jordi op ronde 13 (22 dec)
"Ok er gaan een aantal dingen heel goed. De hoofdmelodie vanaf 12 tot 18 sec ong is echt precies die pokemon trainer akkoordprogressie.
18 tot 28 ook, uitstekend. De 38 sec basrif ook tof, alleen de trombone etc voelen op random momenten geplaatst. 48 sec stuk voelt out
of place. Daarna wel weer goed. Maar de intro hoeft niet opnieuw bij een loop. Dat is puur een intro"

## 33. Ronde 14 (22 dec): vaste stoten, zonder deel E, intro uit de lus (song 624) — "steeds dichterbij", zie §34
- **Ongewijzigd, noot voor noot:** intro, A, B, C (0:00–0:38) en F.
- **D (0:38), basriff:** de bas is dezelfde; orgel en blokgolf spelen de hele riff mee. Trompet, hoorn en trombone spelen samen
  alleen de stoot uit de intro (0-3-6), elke tweede maat op dezelfde plek; toms antwoorden steeds met dezelfde drie slagen.
- **E (0:48, orgelmelodie) is geschrapt:** D en E eindigden allebei op A7, dus F sluit direct aan.
- **Lus:** A tot en met F, 40 maten, 51 s (0:08–0:59); de intro klinkt alleen aan het begin. 0 weggevallen noten.

## 34. Feedback Jordi op ronde 14 (22 dec)
"we komen steeds dichterbij, vanaf 8 seconden is 1 van de twee tonen, de lagere, niet zo mooi, ik weet niet of dat brass of gitaar is,
maar dat is een toon die verder niet voorkomt, die speelt niet lekker samen met de ander. Vanaf 38 sec lijken tov de vorige keer dingen
weggevallen te zijn, maar weet het niet zeker omdat ik nu op speakers luister en eerst op headphones. Het stuk vanaf 48 sec mag nog naar
een climax toewerken net voor de restet"

## 35. Ronde 15 (22 dec): hoorn in A, volle basriff, climax (song 624, `fu_trainer_battle.py`) — GOEDGEKEURD
- **A (0:08):** de lage lijn was de trompet, een octaaf omlaag gezet (A3–F4). Dezelfde noten nu op de hoorn, die ook in de intro, B, C
  en F speelt; even sterk als de strijkers.
- **D (0:38):** klopt, in ronde 14 waren trombone, pauken, toms en bombo uitgedund. Trombone speelt nu de hele riff mee (behalve waar de
  stoot valt), pauken, toms en bombo spelen elke maat hetzelfde figuur. Het orgel is er weer uit (geen stemmen vrij).
- **G (0:59, nieuw, 4 maten):** climax. Het hoornmotief van F klimt per maat (Bb–C–Dm), trompet erbij, slagwerk elke maat dichter; op A7 de
  stoot uit de intro (0-3-6), dan een strijkersloop met roffel terug naar A.
- F zelf is ongewijzigd. Lus 44 maten, 56 s (0:08–1:04). 0 weggevallen noten.

## 36. Jordi over ronde 15 (22 dec)
"ik vind hem voor nu uitstekend". Ronde 15 is de versie; niet meer wijzigen tenzij Jordi iets noemt. Nog niet gekoppeld aan trainergevechten
(die gebruiken de keuze in het optiemenu, `src/battle_music_options.c`: Hoenn of Kanto).

Daarna: "of het echt een trainer battle is of misschien gym leader, moet blijken nadat ik die meermaals gehoord heb, maar het is iig een geslaagde battle theme".
Rol (trainer of gym leader) dus open; niet koppelen tot Jordi kiest. "Battle! Trainer" is tot dan de werknaam.
