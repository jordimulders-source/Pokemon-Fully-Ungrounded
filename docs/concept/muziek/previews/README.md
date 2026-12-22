# Muziekpreviews: gedeelde instrumentenset + vijf schetsen (23 okt)

Opgenomen uit een echte test-ROM (`batchrec.py`: HQ-mixer, 21 kHz), mp3 128 kbps. Alle zes nummers zijn origineel
en gebruiken één gedeelde instrumentenset (`tools/grounded/fu_samples.py`, voicegroup `fu`). Ze zijn nog niet aan
kaarten gekoppeld: songs 611–616 (`MUS_FU_*`), noten in `tools/grounded/fu_themes.py`.
Metingen: overal 0 overlopen (geen knapperen), piek 72–102/127, max. −5 tot −7,6 dB.

## fu_demo.mp3: instrumentendemo (611, 58 s)
Elk instrument los. Per instrument: **goed / bijna / opnieuw**, en wat er niet klopt (te dof, te nep, verkeerd register).

| s | instrument | | s | slagwerk |
|---|---|---|---|---|
| 0,0 | quena | | 38,4 | bombo + aro (rand) |
| 3,2 | zampoña (2e maat in kwarten) | | 40,0 | cajón (bas + slap) |
| 6,4 | charango, tokkel | | 41,6 | bongó |
| 9,6 | charango, rasgueo (huayno) | | 43,2 | conga slap/open + tumba |
| 12,8 | nylongitaar | | 44,8 | güiro + shaker |
| 16,0 | accordeon (musette) | | 46,4 | claves + cowbell |
| 19,2 | trompet (vanilla Emerald) | | 48,0 | dembow: kick, snare, clap, hihat |
| 22,4 | trombone | | 49,6 | surdo laag/hoog |
| 25,6 | tuba (vanilla Emerald) | | 51,2 | tamborim + caixa |
| 28,8 | 808-bas met slide | | 52,8 | agogô + apito + crash |
| 32,0 | supersaw (stabs, lead) | | | |
| 35,2 | cuíca (met pitch bend) | | | |

Kanttekeningen: de rasgueo is één sample met een kwintakkoord (grondtoon, kwint, octaven; geen terts), dus één
kanaal per slag en bruikbaar onder mineur en majeur. Cavaquinho in de samba = deze rasgueo een octaaf hoger.

## fu_altiplano_v4.mp3 (22 dec; intro van 8,6 s, tijden hieronder +8,6 s; v2, v3 a/b en `oude_mix` = eerdere versies): route op de altiplano (612, 112 bpm, A-mineur pentatonisch, huayno)
Goedgekeurd (22 dec), zonder de oude intro. 0 s A: zampoña solo · 17 s A2: quena + zampoña's in kwarten · 34 s B: relatief
majeur, lange quena met vibrato, charango-tremolo, lichte groove · 51 s A3: tutti · 69 s terug naar A.
Instrumenten: quena, 2 zampoña's, charango (rasgueo + tremolo), bas, gitaar-bordoneo, bombo + aro, chajchas (PSG). De wind (PSG) is eruit: dat was de distortion.
**Beoordelen:** voelt het als een open hoogvlakte en een reis die begint (tred, licht melancholisch)?
Is de zampoña-melodie pakkend genoeg om vaak te horen?

## fu_vs_wild.mp3: wild gevecht in de Andes (613, 160 bpm, E-mineur) (AFGEKEURD, 22 dec)
0 s intro (koperstoten, chromatische loop) · 3 s A: hook op de quena · 15 s A2: trompet mee · 27 s B: fanfare
(diablada-mars, trompet + trombone) · 39 s B2: quena voorop, trompetten in tertsen · 51 s C: zampoña-hoquetus
(ira/arca: links/rechts om en om) · 57 s opbouw · 63 s terug naar A.
Instrumenten: quena, trompetten, trombone, zampoña's, charango, octaafbas, bombo, caixa, PSG-arpeggio's (Pokémon-gevoel), shaker.
**Beoordelen:** werkt het als Pokémon-gevechtsmuziek (energie, herkenbare hook) en hoor je toch de Andes? Hoquetus: leuk of rommelig?

## fu_la_paz.mp3: La Paz (614, 116 bpm, G-majeur, caporales/saya) (AFGEKEURD, 22 dec)
0 s intro: teleférico (charango-arpeggio omhoog, quena) · 8,3 s A: fanfare (trompet, trombones in tertsen, tuba) op
een saya-ritme (bombo, caixa, platillos) · 24,8 s B: boven de stad, quena + charango-tremolo, zachte saya ·
41,4 s A2: tutti met charango-rasgueo · 58 s terug naar A.
**Beoordelen:** druk, hoog, feestelijk genoeg voor de startstad? Is de fanfare niet te 'mars'?

## fu_bende.mp3: reggaeton-bende (615, 96 bpm, D-mineur) (AFGEKEURD, 22 dec)
0 s intro (stabs, 808-val, riser) · 5 s A: dembow, 808 met slides, supersaw-stabs, hook op de zampoña (panfluit zoals
in Latin-pop-producties) · 25 s couplet: nylongitaar-ostinato (tresillo), dreigend PSG-motief, halve kick ·
45 s A2: hook + PSG-lead, drukkere stabs · 65 s terug naar A.
**Beoordelen:** dreigend maar catchy? Is de 808 vet genoeg zonder alles te overstemmen? Past de panfluit-hook bij een bende?

## fu_samba.mp3: samba/batucada (616, 120 bpm, G-majeur) (AFGEKEURD, 22 dec)
0 s apito-signaal + tamborim-chamada · 4 s A: volle bateria (surdo's, caixa, tamborim telecoteco, agogô, ganzá),
cavaquinho, 7-snarige baslijn, fluitmelodie · 20 s paradinha (surdo's stil, tamborim + caixa unisono, cuíca),
26 s virada · 28 s A2: fluit + trompet in tertsen · 44 s C: bateria met trompetriff (gafieira) · 60 s terug naar A.
**Beoordelen:** de proef uit `docs/concept/MUZIEK.md` (samba op de GBA): klinkt de batucada als een échte bateria of als
rommel? Welke trommel mist of is te veel? (Agogô en cuíca vallen in de volste stukken soms even weg: stemverdeler.)

## fu_vs_trio_v1.mp3: Battle! Realm Trio, schets 1 (617, 18 dec, 168 bpm, E-mineur, 29 s)
Kunturay, Pumakay en Yakuray: één thema voor alle drie, folk/power metal (richting Tierra Mystica, iets minder power
metal), gitaar voorop, Andes-fluiten steunen. Alleen intro + hoofdmelodie; het octaaf-hogere laatste refrein komt later.
0 s intro: wind, quena-roep, bombo als hartslag (de omgeving) · 2,3–3 s ruimte voor de kreet · 2,9 s gitaar van ver
(aangehouden E) · 5,7 s zampoña-hoquetus links/rechts, palm-mute-gitaar, bombo op elke tel (de Pokémon komt in beeld) ·
8,6 s drie klappen C–D–Em met quena erboven · 10 s galop + roffel + gitaarloopje omlaag (het invliegen) · 11,4 s
hoofdmelodie op de overdrive-gitaar met dubbele kick, ritmegitaar en bombo · 17,1 s zampoña-hoquetus eronder ·
22,9 s quena verdubbelt de gitaar een octaaf hoger · 28,6 s terug naar de hoofdmelodie.
Instrumenten: Emerald-gitaren (overdrive-lead, distortion hoog/laag), bas, quena, 2 zampoña's, Emerald-kick/-snare,
bombo, crash, PSG-hihat en -wind. Gemeten: 0 overlopen, piek 82/127, max −7,2 dB.
**Beoordelen:** klinkt het als folk metal met Andes-fluiten? Melodie pakkend en past hij bij alle drie? Intro-lengte en
opbouw goed voor de cutscene? Gitaarklank (Gen 3-gitaren) vet genoeg?

## fu_mamallpa_*.mp3: Battle! Mamallpa, schets v1 (618–623, 18 dec, 120 bpm, E-mineur)
Zes varianten: bezetting `sikuri` (alleen zampoña's) / `koper` (+ fanfare) / `quena` (+ quena), en het warme deel als
B-deel (`_b`) of als korte overgang vlak voor de loop (`_eind`). Tijden: 0 s zampoña-roep alleen · 8 s puls erbij ·
12 s A hymne · 28 s A2 · 44 s C mysterieus · 60 s warm B-deel (`_b`, loop op 76 s) of A3 tutti + 76 s warme overgang
(`_eind`, loop op 84 s). Details en Jordi's woorden: `docs/concept/MUZIEK.md` → Battle! Mamallpa.
## Battle! Trainer, schetsronde 1 (18 dec): fu_vs_trainer_a/b/c.mp3 (songs 624–626)
Elk ±32 s loop + 2,5 s intro, 65 s opgenomen (de loop gaat dus twee keer rond). Plan en onderzoek:
`docs/concept/muziek/TRAINER_BATTLE.md`; noten in `tools/grounded/fu_trainer_battle.py`.
Metingen: 0 overlopen, piek 100–102/127, max. −5,3 tot −5,5 dB, energie boven 4 kHz 0,6–0,9% (niet schel).
- **A**: D-mineur, 192 bpm: Pokémon-drums mét salsapercussie; B-deel (±16 s) op strijkers.
- **B**: A-mineur, 188 bpm: puurder salsa, lead en trombones in vraag-antwoord; B = mambo.
- **C**: F-majeur/mixolydisch, 196 bpm: klassieke Gen 3-drive; B = salsa-break.

Jordi over v1: "Het is niet mooi. Ik hoor er geen andes in. De fluiten zijn vals en het deuntje klinkt best wel
vergelijkbaar met alles uit ungrounded".

## fu_vs_trio_v2.mp3: Battle! Realm Trio, schets 2 (617, 18 dec, 160 bpm, E-mineur-pentatonisch, 31 s)
Wat anders is: melodie alleen op E G A B D met huayno-frasering (lang-kort-kort, zinnen in paren, slot D → Em op de
herhaalde grondtoon); akkoorden alleen Em, D, G, C, Am (geen B-groot); charango-rasgueo en bombo legüero (met rand) in
huayno-ritme, chajchas; zampoña's als sikuri in kwarten; minder power metal (geen doorlopende dubbele kick); de fluiten
spelen nooit dezelfde noten als de gitaar; quena-sample opnieuw (de oude had ingebouwde vibrato van ±10–14 cent:
de valse klank), in deze versie geen quena.
0 s sikuri-roep met wind en bombo (lange E5 over de kreet) · 6 s charango + bombo in huayno, zampoña-antwoord ·
9 s band erbij (C, D), roffel, gitaarloopje · 12 s hoofdmelodie op de gitaar, zampoña's antwoorden in de rusten ·
24 s herhaling met zampoña's als lange tonen in kwarten eronder · 30 s terug naar de hoofdmelodie.
Gemeten: 0 overlopen, piek 79/127, max −8,5 dB.
- **v2** (`fu_mamallpa_sikuri_b_v2.mp3`, `fu_mamallpa_sikuri_eind_v2.mp3`): alleen sikuri; zonder synths, natuurlijker
  gespeeld. Tijden gelijk aan v1.
- **v3** (`fu_mamallpa_sikuri_b_v3.mp3`, `fu_mamallpa_sikuri_eind_v3.mp3`): zonder crash-bekkens; opbouw met koor vanaf
  36 s, climax in C (44–60 s, volle puls vanaf 52 s).
Jordi over v2: "wat je eigenlijk consistent heel vaak met dit soort nummers doet is de melodie laten bepalen door 1 enkel instrument, bijvoorbeeld door een fluitje eerder, nu door een gitaar achtige synth die daardoor helemaal niet meer als gitaar klinkt, waardoor het teveel chiptune is en niet goed een muzikaal nummer, de intro tot aan 12 seconden vind ik wel vet".

## fu_vs_trio_v3.mp3: Battle! Realm Trio, schets 3 (617, 18 dec, 31 s)
Intro (0–12 s) ongewijzigd. Vanaf 12 s een band in plaats van één melodie-instrument: 12 s melodie op gitaar én zampoña
samen, ritmegitaar als powerchord (twee gitaren: grondtoon + kwint), bas, bombo met rand, rock-snare, chajchas ·
18 s twee gitaren in tertsen (twin guitars) · 24 s tutti: twee gitaren in tertsen, zampoña op de lange tonen ·
30 s terug. Geen vibrato meer op de gitaar (klonk als synth); zampoña's vanaf 12 s 6 cent lager gestemd zodat ze met
de gitaarsample samenvallen. Gemeten: 0 overlopen, piek 84/127, max −7,4 dB.
## Battle! Trainer, ronde 2 (18 dec): fu_vs_trainer_a/b/c.mp3 (vervangen ronde 1)
Eén nieuw nummer, 90 s opgenomen (5 s intro + 40 s loop, ruim twee keer rond). De melodie wisselt elke frase van
instrument (strijkers, orgel, trompet, hoorn, piano). De varianten verschillen alleen in de lichte kleur:
**A** percussie, **B** Andes (charango + bombo), **C** latin rock (gitaar). Details: `docs/concept/muziek/TRAINER_BATTLE.md` §8.
Jordi over v3: "ik vind nog steeds dat 1 toon teveel de melodie bepaalt, er komt uiteindelijk wel meer in, maar het is bij veel van de nummers die je maakt hetzelfde, bestudeer hoe andere originele legendary themes dat doen, zoals de dogs, groudon, deoxys etc". Studie: `docs/concept/muziek/LEGENDARY_STUDIE.md`.

## fu_vs_trio_v4.mp3: Battle! Realm Trio, schets 4 (617, 18 dec, 31 s)
Intro (0–12 s) ongewijzigd (MIDI-vergelijking: identiek). Vanaf 12 s naar het voorbeeld van Super-Ancient, Deoxys,
Regi en de Beasts: melodie traag (2–3 noten per maat, lange tonen) als blok van quena + gitaar (octaaf lager) + tweede
gitaar in parallelle kwarten; de beweging zit in een zampoña-hoquetus in 16en (arpeggio-ostinato, links/rechts); bas als
ostinato grondtoon-kwint, bombo en rand om en om als pauken, gedempte gitaar op de tel, snare 2 en 4, chajchas.
24 s herhaling, ostinato iets luider. Gemeten: 0 overlopen, piek 89/127, max −6,8 dB.

Jordi over v4: "Het blijft wel nog steeds 1 toon die de hoofdmoot voert, al is het iets beter, maar het is geen rock, het is geen metal, het is gewoon 1 toon met wat instrumentatie erachter, dus nog keihard chiptune. Kijk het kan ook zo zijn dat we de conclusie moeten trekken dat het vetter wordt als we gaan samplen, zoals we eerder deden met area zero en een aantal andere themes bijv. Het tempo was niet per se het issue, vind ik nu iets aan de lage kant."

## fu_vs_trio_v5.mp3: Battle! Realm Trio, schets 5 (617, 18 dec, 31 s)
Intro (0–12 s) ongewijzigd als noten (160 bpm). Vanaf 12 s gesampled, zoals Area Zero: de band is buiten de ROM
opgenomen (`tools/grounded/trio_mix.py`: FluidR3 + versterker-effecten) en speelt als 2×3 samples van 4 maten
(links/rechts, 11 kHz), tempo 172 bpm. Erin: dubbel opgenomen powerchord-gitaren links en rechts, twee leadgitaren in
tertsen met delay, bas, echt drumstel (dubbele bassdrum, ride, crash, tomroffels), taiko, panfluit op de melodie,
zampoña-ostinato. Gemeten: 0 overlopen, piek 78/127, max −9,1 dB.
`fu_vs_trio_v5_bandmix_hifi.mp3`: dezelfde bandmix in hoge kwaliteit (44 kHz, buiten de ROM), ter vergelijking.
Jordi over v5: "ok dit is erg clunky, want de geluidskwaliteit zakt meteen enorm vanaf de sample, en vanaf dan is het gewoon heel saai een elektrische gitaar, er zit allemaal maar weinig idee in wat je aan het doen bent, in het hifi gedeelte klinkt het wel goed qua kwaliteit, al is het wel super generiek, maar die soundkwaliteit zakt compleet weg in v5"

## fu_vs_trio_v5b.mp3: schets 5, alleen kwaliteitstest (18 dec)
Zelfde muziek als v5, maar de bandsamples op 21 kHz (de mixersnelheid) en zonder DPCM-compressie (v5: 11 kHz + DPCM).
Gemeten in het bereik 2–10 kHz: v5 13,8 %, v5b 17,9 %, hifi 23,1 % van de energie. Ruimte: ±700 KB voor 12 maten.

## Battle! Trainer, ronde 3 (18 dec): fu_vs_trainer_a/b/c.mp3 (vervangen ronde 2)
Zelfde melodie, nieuw gelaagd arrangement: melodie op trompet + hoorn, tegelijk een tweede melodie op strijkers,
orgel/piano op momenten, lopende bas, pauken + toms + snare met ghost notes. Kleuren: **A** percussie, **B** Andes,
**C** latin rock. Details: `docs/concept/muziek/TRAINER_BATTLE.md` §10.
- **v4** (`fu_mamallpa_sikuri_b_v4.mp3`, `fu_mamallpa_sikuri_eind_v4.mp3`): de melodie wisselt van instrument zoals in
  de Emerald-thema's: A hoorn + strijkers, A2 zampoña's, C koor + strijkers, warm deel charango; zampoña's verder als
  hoquetus-begeleiding.

## Battle! Trainer, ronde 4 (18 dec): fu_vs_trainer_a/b/c.mp3 (vervangen ronde 3)
Van scratch (D-mineur, 188 bpm), rond een rolkaart: de melodie verhuist (trompet → strijkers → strijkers lang →
geen melodie → PSG-duet → hoorn + trompet). Kleuren: **A** percussie, **B** Andes, **C** latin rock.
Details: `docs/concept/muziek/TRAINER_BATTLE.md` §12.

## fu_vs_trio_v6.mp3: Realm Trio schets 6 (19 dec)
Intro 0–12 s ongewijzigd · 12 s A: hoorn + strijkers · 23 s B: twin-gitaar · 34 s C: zampoña's + koor · 45 s A': refrein
een octaaf hoger · 57 s loop. Details: `docs/concept/MUZIEK.md` (Realm Trio schets 6).

## fu_vs_trio_nieuw_a/b/c.mp3: Realm Trio, nieuwe poging (22 dec)
- **A** (630, E-mineur, 172 bpm): 0 s goedgekeurde intro · 12 s gitaarriff, zampoña's antwoorden, daarna koper · 23 s refrein (hoorn + gitaar)
  · 34 s stil deel (zampoña's + charango, dan twin-gitaar) · 45 s opbouw · 51 s refrein een octaaf hoger · 62 s loop.
- **B** (631, A-mineur, 12/8, 152 bpm, tinku): 0 s nieuwe intro · 13 s thema (hoorn + strijkers) · 25 s thema op twin-gitaar · 38 s
  riff met zes slagen tegen vier, dan koor + hoorn · 51 s zampoña's, dan strijkers · 63 s thema een octaaf hoger · 76 s loop.
- **C** (632, D-mineur, 168 bpm): 0 s nieuwe intro · 13 s thema als koperblok · 24 s twin-gitaar · 36 s licht deel (zampoña's, dan strijkers)
  · 47 s riff + koor · 53 s thema een octaaf hoger · 64 s loop.

## fu_vs_trio_kern*.mp3: Realm Trio, kern (633, 22 dec)
Losse partijen (1 melodie gitaar, 2 melodie zampoña's, 3 bas, 4 pauken + gitaarstoten) en 5 samen: 0 s alles samen · 12 s
zonder leidende melodie · 24 s omgewisselde melodieën.

## fu_vs_trio_nieuw_d.mp3: Realm Trio D, compleet nummer uit de kern (634, 22 dec)
0 s goedgekeurde intro · 12 s riff zonder melodie · 18 s gitaar + zampoña's (twee melodieën) · 29 s duet hoorn/strijkers zonder gitaar of drumstel · 41 s niemand leidt · 52 s twin-gitaarriff + trompet · 63 s motief gaat rond · 69 s laatste refrein (strijkers een octaaf hoger, gitaar de tweede melodie, hoorn een derde lijn) · 81 s loop.

## Battle! Trainer, ronde 5 (22 dec): fu_vs_trainer_a/b.mp3 (vervangen ronde 4; c is weg)
Zelfde noten, **A** loop op 141 bpm, **B** op 160 bpm. Tijden A / B: 0 s intro · 5 / 5 s A: trompet + strijkers, dan strijkers + xylofoon ·
19 / 17 s B: accordeon + nylongitaar, dan piano + accordeon · 32 / 29 s C: geen leidende melodie · 46 / 41 s D: hoorn + strijkers, dan
gitaar + trompet · 60 / 53 s X: pauken en stoten · 66 / 59 s E: trompet + piano, dan strijkers + hoorn · 80 / 71 s loop.
Details: `docs/concept/muziek/TRAINER_BATTLE.md` §14.

## fu_vs_trio_nieuw_e.mp3: Realm Trio E, D als één geheel (635, 22 dec)
Zelfde indeling en tijden als D; doorlopende bas en pauken, gedeelde motieven, opmaten tussen de delen.

## fu_vs_trio_nieuw_f.mp3: Realm Trio F, na de intro helemaal opnieuw (636, 22 dec)
Drop op 0:12 met vol gitaarrefrein; indeling in `docs/concept/MUZIEK.md`.

## Battle! Trainer, ronde 15 (22 dec): fu_vs_trainer_r15.mp3
Hoorn in plaats van lage trompet op 0:08, volle basriff op 0:38, climax op 0:59. `docs/concept/muziek/TRAINER_BATTLE.md` §34–35.

## Battle! Trainer, ronde 14 (22 dec): fu_vs_trainer_r14.mp3
Vaste koperstoten in de basriff, orgeldeel geschrapt, intro niet meer in de lus. `docs/concept/muziek/TRAINER_BATTLE.md` §32–33.

## Battle! Trainer, ronde 13 (22 dec): fu_vs_trainer_r13.mp3
Vanaf 0:28 telkens een nieuwe melodie, opgebouwd zoals het Hoenn-trainerthema. `docs/concept/muziek/TRAINER_BATTLE.md` §30–31.

## Battle! Trainer, ronde 12 (22 dec): fu_vs_trainer_r12.mp3
Ronde 11 met 0:08 en 0:38 een octaaf lager. `docs/concept/muziek/TRAINER_BATTLE.md` §28.

## Battle! Trainer, ronde 11 (22 dec): fu_vs_trainer_r11.mp3
Ronde 10 met een nieuwe hoofdmelodie (0:08 en 0:28) zonder dissonanten. `docs/concept/muziek/TRAINER_BATTLE.md` §26.

## Battle! Trainer, ronde 10 (22 dec): fu_vs_trainer_r10.mp3
Intro 9a (goedgekeurd) + een gewoon trainergevecht, 54 s en dan de herhaling. `docs/concept/muziek/TRAINER_BATTLE.md` §24.

## Battle! Trainer, ronde 9 (22 dec): fu_vs_trainer_r9_a/b.mp3
Alleen de eerste 7,7 s; twee gelijke lijnen, de tweede sluit hoger af (**A** D D D, **B** D E F). `docs/concept/muziek/TRAINER_BATTLE.md` §22.

## Battle! Trainer, ronde 8 (22 dec): fu_vs_trainer_r8.mp3
Intro (groove één keer herhaald, euforische blazers) + hoofdmelodie. `docs/concept/muziek/TRAINER_BATTLE.md` §20.

## Battle! Trainer, ronde 7 (22 dec): fu_vs_trainer_intro_a/b.mp3
Alleen de intro: **A** herhaalt de groove, **B** trompetmotief + groove. `docs/concept/muziek/TRAINER_BATTLE.md` §18.

## Battle! Trainer, ronde 6 (22 dec): fu_vs_trainer_a/b.mp3 (vervangen ronde 5)
Het hele nummer uit de intro gevormd; **A** 188 bpm, **B** dezelfde noten op 172 bpm. Tijden en opbouw: `docs/concept/muziek/TRAINER_BATTLE.md` §16.

## fu_vs_trio_nieuw_g.mp3: Realm Trio G, de zampoña-roep van de intro als hoofdthema (637, 22 dec)
Indeling in `docs/concept/MUZIEK.md`.

## fu_vs_trio_nieuw_h.mp3: Realm Trio H, G met spannender akkoorden (638, 22 dec)
Indeling in `docs/concept/MUZIEK.md`.

## fu_vs_trio_nieuw_i.mp3: Realm Trio I, G met logische akkoorden (639, 22 dec)
Indeling in `docs/concept/MUZIEK.md`.

## fu_vs_trio_nieuw_j.mp3: Realm Trio J, thema 2x, andere fase, terug (640, 22 dec)
Indeling in `docs/concept/MUZIEK.md`.

## fu_vs_trio_nieuw_k.mp3: Realm Trio K, J heldhaftiger en lager (641, 22 dec)
Indeling in `docs/concept/MUZIEK.md`.

## fu_bossa_village.mp3, fu_vs_gang.mp3, fu_rainforest.mp3: eerste versies (613-615, 22 dec)
Indeling in `docs/concept/MUZIEK.md`.

## fu_bossa_village_v2.mp3 (613) en fu_dembow_ritme.mp3 (616), 22 dec
Bossa nova-dorp na Jordi's feedback; het kale dembow-ritme (vier proefjes). Tijden: `docs/concept/MUZIEK.md` (onderaan).
- `fu_dembow_ritme_v2.mp3` (616, 22 dec): zelfde ritme, nieuwe drums, met percussie, bas en akkoordstoten.

## fu_vs_trio_nieuw_l.mp3: Realm Trio L, nieuw arrangement (642, 22 dec)
Indeling in `docs/concept/MUZIEK.md`.

## fu_vs_trio_nieuw_m.mp3: Realm Trio M, een doorlopend ritme (643, 22 dec)
Indeling in `docs/concept/MUZIEK.md`.
- `fu_dembow_ritme_v3.mp3` (616, 22 dec): old school, met eigen riff in D-mineur.
- `fu_dembow_ritme_v4.mp3` (616, 22 dec): alleen de beat, daarna met bas.
- `fu_dembow_ritme_v5_stereo.mp3` / `_mono.mp3` (616, 22 dec): zelfde noten als v4, nieuwe drumklank.

## fu_vs_trio_nieuw_m2.mp3: Realm Trio M ronde 2 (643, 22 dec)
Zonder het riffdeel na de intro; `docs/concept/MUZIEK.md`.

## fu_vs_trio_nieuw_n.mp3: Realm Trio N, een boog met climax (644, 22 dec)
Indeling in `docs/concept/MUZIEK.md`.
- `fu_vs_gang_dembow_v1.mp3` (645, 22 dec): gevecht tegen de gang op de beat van dembow v5 (stereo).
- `fu_vs_gang_club_v2.mp3` (647, 22 dec): gevecht tegen de gang, sneller, met een clubriff (stereo).

## fu_vs_trio_nieuw_o.mp3: Realm Trio O, afgemaakte zinnen en een eigen climaxmelodie (646, 22 dec)
Stereo, 0:12 thema, 0:34 tweede thema, 0:51 thema vol, 0:57 climax, 1:13 rust. Wacht op Jordi.
- `fu_vs_gang_kreten_v3.mp3` (648, 22 dec): gevecht tegen de gang, basriff met korte kreten, geen melodie (stereo).
- `fu_vs_gang_aanval_v4.mp3` (649, 22 dec): gevecht tegen de gang, echte intro, kopersectie tegen strijkers, motor die niet stopt (stereo).

## fu_vs_trio_nieuw_p.mp3: Realm Trio P, melodie, percussie en climax door Jordi geneuried (650, 22 dec)
Stereo. Indeling in `docs/concept/MUZIEK.md`. Wacht op Jordi.
- `fu_vs_gang_duister_v5.mp3` (651, 22 dec): gevecht tegen de gang, v4 met donkere tonen (stereo).

## fu_vs_trio_nieuw_p2.mp3: Realm Trio P ronde 2 (650, 22 dec)
Percussie met drie slagen per tel, climax opnieuw uit Jordi's geneuriede en gefloten clip, hoog snel strijkersfiguur vanaf 1:19 loopt door. Rest gelijk aan P.

## fu_trio_p3_deel1-4 en fu_vs_trio_nieuw_p3.mp3: Realm Trio P ronde 3 (650, 22 dec)
Thema 0:17-0:34, percussie en climax (telkens eerst Jordi's opname), overgang 0:41-0:51.

## fu_trio_akkoorden_* en fu_trio_climax_melodie_kaal.mp3: Realm Trio P, alleen akkoorden (22 dec)
Percussiestuk, climax a (akkoord per twee maten), climax b (per vier maten) en de kale climaxmelodie.

## fu_trio_p5_*.mp3 en fu_vs_trio_nieuw_p5.mp3: Realm Trio P ronde 5 (650, 22 dec)
Galoppercussie a (alleen slagwerk en bas) en b (band speelt zacht mee), climax vanaf de kale melodie.
- `fu_vs_gang_climax_v6.mp3` (652, 22 dec): gevecht tegen de gang, langere intro, doorlopende melodie, echte climax (stereo).

## fu_trio_p6_*.mp3 en fu_vs_trio_nieuw_p6.mp3: Realm Trio P ronde 6 (650, 22 dec)
Percussiestuk met de percussie uit de intro (vanaf 6 s), climax met de melodie voorop op hetzelfde ritme.
- `fu_vs_gang_herhaal_v7.mp3` (653, 22 dec): v6 met elke toonhoogte twee keer en een nieuw stuk op 0:28-0:36 (stereo).

## fu_trio_p7_*.mp3: Realm Trio P ronde 7 (650, 22 dec)
Percussiestuk in de maat van Jordi's clip; eerste helft van de climax in vier lagen (melodie met bas, + galop, + drums, + trompet).

## fu_trio_p8_*.mp3: Realm Trio P ronde 8 (650, 22 dec)
Percussiestuk op de tonen van Jordi's clip met een korte akkoordwisseling per lijn; hele climax zonder galop, met drums als afsluiting van de lijn.
- `fu_vs_gang_drums_v8.mp3` (654, 22 dec): v7 met een climax op drums (timbales, stiltes, roffels) (stereo).

## fu_trio_p9_percussie.mp3 en fu_vs_trio_nieuw_p9.mp3: Realm Trio P ronde 9 (650, 22 dec)
Percussiestuk in de introklank zonder gitaar, lijn 1 en 3 en de terugweg langer; de climax (`fu_trio_p9_climax.mp3`: bredere eerste regel, nieuw slot, vollere drumfill); het hele nummer.

## fu_trio_p10_*.mp3 en fu_vs_trio_nieuw_p10.mp3: Realm Trio P ronde 10 (650, 22 dec)
Lijn 1 en 3 sluiten af op de percussie zelf; climax op vast tempo met tonen op volle lengte; het hele nummer.
- `fu_vs_gang_finale_v9.mp3` (655, 22 dec): v7 met een nieuwe climax voor het hele ensemble (stereo).

## fu_trio_r11_kaal_*.mp3: Realm Trio, Jordi's clips van ronde 11 kaal (22 dec)
Percussie (vier lijnen, alleen charango) en climax (alleen strijkers) met de eerste toon 3 of 4 tellen.

## fu_trio_p12_*.mp3 en fu_vs_trio_nieuw_p12.mp3: Realm Trio P ronde 12 (650, 22 dec)
Percussie en climax op de goedgekeurde kale versies, elk eerst met weinig lagen en dan compleet; het hele nummer.

## fu_trio_p13_climax.mp3 en fu_vs_trio_nieuw_p13.mp3: Realm Trio P ronde 13 (650, 22 dec)
Climax met kortere middentoon, hoge laag in de laatste regel en hoorns, koor en lage strijkers in de herhaling; het hele nummer.

## fu_trio_p14_terug.mp3 en fu_vs_trio_nieuw_p14.mp3: Realm Trio P ronde 14 (650, 22 dec)
Percussie met kortere terugweg en eerder inzettende drums; het hele nummer.
