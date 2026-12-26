# Battle! Klunp (leider van Bleb Florp)

## Samenvatting (26 dec, af en goedgekeurd)
Eigen nummer van Klunp, bedoeld voor het derde gevecht; de eerste twee keer krijgt hij dat van de grunts. Intro gelijk aan de grunts, 172 BPM, 4/4, in B, 2:22 tot de lus.
**Idee:** een gitaarfiguurtje van zeven noten draait over een gewone 4/4, zodat gitaar en drums pas na zeven maten weer samen beginnen. Dat is de hypnose.
**Opbouw (Jordi):** hypnose groeit tot de drums losgaan, stil, een funky bas groeit tot alles weer losgaat, en het figuurtje komt noot voor noot terug tot alles weer hypnose is.
**Geleerd:** zie `docs/lessen/MUZIEK_KERN.md`. Alles hieronder is het logboek.

Enige bron voor dit nummer. Gestart 26 dec. Lessen uit het gesprek over het grunt-nummer (24-26 dec, helemaal nagelezen); volledige oordelen in `../../MUZIEK.md`, over de band in `../ANGINE_STUDIE.md`.

## Vast (Jordi, letterlijk)
- **Intro:** "belangrijkste is dat de intro hetzelfde blijft" (26 dec); "daarin houden we de intro hetzelfde want dat is gewoon de Bleb Florp team intro" (25 dec). Dus tot de riff op 7,67 s noot voor noot gelijk aan `MUS_FU_VS_BLEB`; het beeld (Klunps driehoek, BLEH op 6,98 s) is daarop goedgekeurd. Code: `grunt(..., na=...)`, controle: `klunp_intro_check.py`.
- **BLEH:** blijft zoals hij is. Hij is nooit veranderd; Jordi daarover: "prima, akkoord!" (26 dec).
- **Twee themes:** "1 grunt en 1 voor de driehoek, wat de leider is".
- "maak er wel echt een battle theme van, kan dus geen nummer van 6 min zijn denk ik".
- **7/8 tegen 2/4 is een voorstel van Claude**, door Jordi beantwoord met "prima". Geen eigen wens van hem: valt het tegen, dan mag het eruit.

## Wat werkte bij de grunts
- **Riff eerst, in korte clips.** Pas na zijn keuze het hele nummer. Clip 56 won: dicht bij huis, geen rust, vaak landen op de grondtoon, drie keer hetzelfde en dan het kwarttoontrapje ("specifiek dat stukje op 4-5 sec [...] dat voelt echt als angine de poitrine").
- **Klanken liggen vast:** gitaar 76, bas stand 2, drums met echte bekkens. Niet opnieuw zoeken.
- **De riff is de baas, de drums klimmen:** "sommige echte lekkere stukken best vaak herhalen terwijl de drums vervolgens steeds harder en sneller gaan spelen [...] dat vind ik wat de muziek echt lekker maakt". Over v4 versie 4: "een leuk trucje dat de drums sneller gaan spelen". Het tempo blijft gelijk.
- Break met funky bas en dubbele climax: "voegen allebei wat toe".
- Een climax heeft aanloop nodig: eerst dronen, dan samen, roffel, landing (in v1 kwam hij na 11 s en werkte hij niet).

## Wat niet mag
- **Doom:** kleine secunde of tritonus boven een lage pedaalnoot, powerchords, zware vervorming.
- **Te korte tonen:** gitaar en bas in achtsten of langer, doorlopend tot de volgende (geluid 85-90% van de tijd). Ook de eerste climax van de grunts (1:54-2:06) heeft nog korte dubbele aanslagen: niet kopieren.
- **Een los liedje boven de riff** ("1 instrument wil heel dominant de melodie gaan bepalen"; "het typische deuntje waar ik me telkens aan erg"). Wel: korte flarden met rust, of een kort loopje dat herhaalt.
- Freestyle ("geen battle theme"), lang aangehouden kwarttonen, kleine en grote terts door elkaar ("heel dissonant").
- Iets van de band overnemen.

## Voorstellen van Claude, nog niet besproken
- De grote climax eerder dan 2:25: veel gevechten zijn dan al voorbij.

## Richting (Jordi, 26 dec, letterlijk)
"intro prima, ik ben een beetje zoekende wat ik met het nummer wil, ik denk dat ik er wel een ander nummer van wil maken, een beetje zoals guzma anders is dan de team skull nummers"; "Het moet nog steeds dezelfde Angine stijl zijn, maar dan anders, dit lijkt teveel hetzelfde nummer".
- Intro is goedgekeurd. Alles na de intro begint opnieuw; eerst samen de richting kiezen, dan pas nieuwe clips.

- **Wanneer (Jordi, 26 dec):** "Het idee is dat Klunp de eerste 2 keer ook de normale theme krijgt en dan pas later zijn eigen theme, als je een beter beeld hebt bij wie hij is, beetje zoals bij N in Black/White". Techniek, nog te doen: nu hangt het nummer aan de klasse; het derde gevecht krijgt een eigen trainernummer (`src/pokemon.c`).
- **Gekozen richtingen (Jordi):** "Ik vind de kantelaar en hypnose prima opties" (uit drie voorstellen van Claude; "zwaar en log" noemde hij niet).

## De Skull-nummers, gemeten (26 dec; mp3's van Jordi, eerste 112 s, niet in de repo)
| | Tempo | Aanslagen per seconde | Grondtoon |
|---|---|---|---|
| Team Skull | 165 | 5,4 | A |
| Plumeria | 155 | 5,4 | A |
| Guzma | **100** | 5,8 | A |
| Grunts van Bleb Florp | 172 (in de game 171,2) | 6,3 | B |

- Zelfde grondtoon en ongeveer dezelfde klankverdeling, maar Guzma heeft een veel tragere tel terwijl er even veel gebeurt. Guzma zakt ook dieper weg halverwege (rond 0:40-1:00 valt het laag weg).
- Automatisch gemeten: het tempo van Guzma kan ook als 200 geteld worden, en de aanslagen zijn een ruwe telling. Melodie en akkoorden zijn niet uitgezocht.

## Ronde 2 (26 dec, hypnose favoriet)
`../previews/fu_vs_klunp_r2_*.mp3`, 34 s, opgenomen uit de game, zelfde intro. Een ronde is 24 achtsten (4,2 s): te tellen als 8 x 3 of 12 x 2. De achtsten blijven even snel als bij de grunts.

| Clip | 0:08 | 0:12 | 0:16 | 0:20 | 0:24 | 0:29 |
|---|---|---|---|---|---|---|
| 1 kantelaar | basriff alleen | logge drums, tel in drieen | gitaar met eigen lange tonen | **kantelt naar tweeen** | voller, bekkens | terug naar log, iedereen |
| 2 hypnose | figuurtje van zes | bas en kick | tweede gitaar, toms | snare, hihat | trap in kwarttonen omhoog | landing |
| 3 allebei | figuurtje | basriff, tel in drieen | tweede gitaar | **kantelt** | voller | terug naar log |

Gemeten: 0 noten vallen weg; intro gelijk (278 gebeurtenissen); de kanteling is in de opname terug te vinden (tel van drie 7-19 keer zo sterk als die van twee, na de kanteling omgekeerd); bas 69-88% van de tijd hoorbaar.

### Oordeel over ronde 2 (Jordi, 26 dec, letterlijk)
"ik vind de hypnose wel heel tof, de kantelaar is ook niet slecht, maar daar gaat het tempo wat meer omlaag, klopt wat je zegt over guzma trouwens aan het begin, maar die klapt er daarna voor het gevoel wel harder in"; "Maar ging er niet om dat die nummers nagemaakt moesten worden, meer dat die verschillend zijn maar toch duidelijk hetzelfde team".
- Hypnose is dus de favoriet. Hij vroeg naar BPM en maat; antwoord: 172 en drums in 4/4, figuurtje van drie tellen (zes achtsten), tweede gitaar van vier tellen, samen weer gelijk na drie maten (4,2 s).

## Ronde 3 (26 dec, wacht op Jordi)
Vraag van Jordi: "of is de kantelaar ook nog het overwegen waard als die wat minder rustig begint?" Daarna: "niet alle angine nummers zijn dezelfde bpm en maat toch?" Klopt; een andere maat of tempo na de BLEH ligt dus open. `../previews/fu_vs_klunp_r3_*.mp3`, 34 s, beide op 172:
| Clip | Vanaf 0:08 | Log (tel in drieen) | Klap |
|---|---|---|---|
| 1 kantelaar, vol begin (`k2`) | meteen iedereen | 0:16-0:24 | 0:24 |
| 2 hypnose met kantelklap (`hk`) | figuurtje, dan bas en drums | 0:20-0:24 | 0:24 |

Gemeten: 0 noten vallen weg, intro gelijk (278 gebeurtenissen), bas 81% en 69% van de tijd hoorbaar.

### Maat (Jordi, 26 dec, letterlijk)
"ik neig ernaar om naar een onregelmatige maat te gaan voor Klunp, maar vertel me vanuit de muziektheorie waarom ik dat wel of niet zou moeten doen en welke passen bij een wat epischer gevecht". Nog geen besluit.
- Advies van Claude: 5/4 (3+3+2+2 achtsten), met 7/8 als tweede keus, en op de climax naar 4/4. Let op: de afgevallen riffs van ronde 1 waren al 7/8, dus een andere maat maakt het op zich nog geen ander nummer.

## Ronde 4: 5/4 tegenover 7/8 (26 dec, afgevallen)
Jordi: "zet ze eens tegenover elkaar met het hypnose idee, wel aantekening daar dat de hoge tonen meer als piano/synth klinken dan als gitaar". `../previews/fu_vs_klunp_r4_*.mp3` (`fu_klunp.py v5 v7`), 172, zelfde figuurtje; in 7/8 is er een hap uit.

| | figuurtje alleen | bas en kick | snare en tweede gitaar | trap, dan gat | climax in 4/4 | terug in de maat |
|---|---|---|---|---|---|---|
| 5/4 (3+3+2+2) | 0:08 | 0:11 | 0:15 | 0:18 | 0:22 | 0:29 |
| 7/8 (3+2+2) | 0:08 | 0:10 | 0:15 | 0:20 | 0:22 | 0:28 |

**Hoge tonen:** de gitaaropnames gaan tot noot 77 (F5); in ronde 2 en 3 ging de tweede en derde gitaar tot 86, dus opgerekt. Nu nooit boven 71, geen gebroken akkoorden, tweede gitaar drukt snaren een hele toon op, de trap is dubbel aangeslagen. Of dat genoeg is, bepaalt Jordi.
Gemeten: 0 noten vallen weg, intro gelijk (278 gebeurtenissen).

### Oordeel over ronde 4 (Jordi, 26 dec, letterlijk)
"5/4 vind ik niet mooi, maar dat komt grotendeels denk ik door de instrumentkeuzes en dat sommige noten te snel afgekapt worden, daarnaast twijfel ik over het ritme idd, in 7/8 gebeurt hetzelfde met een soort jankend geluid vanaf 15 sec dat telkens herhaalt, zijn er nog complexere ritmes die je overweegt?"
- Het jankende geluid = de tweede gitaar met opgedrukte snaren (`druk()`, toevoeging van Claude): niet meer gebruiken.
- Maat nog niet gekozen; eerst de instrumenten goed, anders is de maat niet te beoordelen.

- Gemeten in de noten: de klimmende trap slaat elke toon dubbel aan (58 ms per aanslag), de tweede gitaar stopt na elke toon met een gat, het figuurtje houdt per toon 145 ms aan met 29 ms stilte.
- Voorstel van Claude, nog geen akkoord: drums in 4/4 en het figuurtje in 7 achtsten eroverheen (weer samen na 7 maten, 9,8 s); aanloop naar de klap met krimpende maten 8-7-6-5 ("piramide"). Uitgangspunt is de hypnose van ronde 2, met lagere gitaren.

## Leidraad: hypnose (Jordi, 26 dec, letterlijk)
- "ja en het idee wordt idd de hypnose, dus telkens meer instrumenten erin, de drums en bekkens zoals angine doen wanneer een ritme established is, zijn ook heel belangrijk"
- "want dat maakt hun muziek zo vet, het is een soort avontuur waar khn bas en gitaarlijnen opbouwt, opslaat door met zijn voeten het paneel te beheren en zodra je gewend raakt gaat klek helemaal los op de drums"
- Over de piramide (krimpende maten 8-7-6-5): "de piramide ook geinig".

## Ronde 5: vier maten (26 dec, basis gekozen)
Jordi: "probeer met 4/4, 5/4 en 7/8", "of 7/4 wil je ook toch". `../previews/fu_vs_klunp_r5_*.mp3` (`fu_klunp.py p47 p5 p7 p74 p4`), 172. Tonen van de hypnose van ronde 2, een octaaf lager, om en om op twee sporen zodat elke snaar over de volgende heen doorklinkt. Geen opgedrukte snaren, geen dubbele aanslagen. Clip 1 heeft een figuurtje van zeven achtsten, de andere van zes; clip 5 is clip 1 met zes, ter vergelijking.

| Clip | figuurtje | + bas, kick | + gewone beat | + open hihat, gitaar 2 | + dubbel zo snel, bekken, gitaar 3 | piramide | klap |
|---|---|---|---|---|---|---|---|
| 1 en 5: 4/4 | 0:08 | 0:11 | 0:13 | 0:19 | 0:24 | 0:30 | 0:35 |
| 2: 5/4 | 0:08 | 0:11 | 0:15 | 0:18 | 0:25 | 0:32 | 0:37 |
| 3: 7/8 | 0:08 | 0:10 | 0:13 | 0:17 | 0:25 | 0:32 | 0:37 |
| 4: 7/4 | 0:08 | 0:10 | 0:15 | 0:20 | 0:25 | 0:30 | 0:34 |

Gemeten in de opnames: 0 noten vallen weg, geen stiltes, intro gelijk (261 hoorbare gebeurtenissen; 0,05 dB of minder verschil met ronde 4), bas 81-83% van de tijd hoorbaar. De climax is niet luider dan het stuk ervoor (-21 dB allebei), alleen drukker en helderder.

### Oordeel over ronde 5 (Jordi, 26 dec, letterlijk)
"allereerst, ik ben ontzettend fan van het drumritme vanaf 14 sec, het gitaar ritme is super super hypnotiserend. Ik vind het echt geweldig klinken, alleen weet ik nog niet of dit voor dit specifieke gevecht werkt"; "Lastig om echt het verschil tussen 1 en 2 te horen, 2 lijkt vooral iets meer extra tonen op de achtergornd te hebben voor mijn gevoel, 3 is net wat minder hypnotisch, wel lekker dissonant, maar het onderbreekt voor mijn gevoel een beetje de hypnose, zou dat kunnen? Dat heeft 4 ook"; "Het figuurtje van 6 herken ik niet precies wat dat is"; "Als basis hebben we nu wel het nummer dnek ik".
- **De basis ligt vast: gitaarfiguurtje en drumritme niet meer veranderen.** Open: past het bij dit gevecht, en clip 1 of 2.
- Nagekeken: clip 2 heeft geen extra partijen; hij verschilt in de drums (vijf tellen), de baslijn en het figuurtje (zes noten: B F# A B D A; clip 1 heeft er een E achter). In 3 valt er elke maat een halve tel weg, dus de puls hapert; in 4 loopt de puls door, maar komen de laatste twee snareslagen dichter op elkaar.

### Clip 1 onder een echt gevecht (26 dec: "ja echt een prima basis")
`gevecht_r5_clip1.mp4` (71 s, uit de game, `tools/grounded/klunp_gevecht.py`): intro, KLUNP met een Beheeyem (Dimensional Warp) tegen een Singulord. Het eerste keuzemenu komt pas op 0:23, dus het rustige begin valt onder het binnenkomen; de drums gaan los rond de eerste beurt en de klap van 0:35 valt bij het begin van beurt 2. Op 0:47 begint de proefclip opnieuw.

## Het hele nummer
**Opdracht (Jordi, 26 dec, letterlijk):** "ja en maak er echt een angine de poitrine achtig nummer van, dus de hypnose is de basis, maar niet het hele nummer".
- **v1** (`../previews/fu_vs_klunp_v1.mp3`, 2:16): gemaakt voor deze opdracht binnenkwam; het figuurtje loopt vrijwel het hele nummer door. Ingehaald door v2.
- **v2**: niet opgenomen; na het lege stuk zette de bas een gewone nieuwe riff neer en liepen riff en figuurtje in de climax tegelijk tot het eind. Vervangen na de volgende opdracht.

**Opbouw volgens Jordi (26 dec, letterlijk):** "wat ik in gedachten heb is, het begin is prima zo, dan bouwt de hypnose helemaal op todat de drums helemaal te keer gaan, dan houd je dat even vol en dan valt die stil, dan komt er een extreem funky baslijn in, daar wordt weer op doorgebouwd totdat alles weer losgaat en dan transitioneert die in de climax weer terug naar de hypnose". En: "ja die moet niet in 1 maat opeens terugkomen, maar heel slim transitioneren", "dus het is belangrijk dat het funky bass ritme en alles wat daarbovenop komt het ook toelaat".
- **v3** (`../previews/fu_vs_klunp_v3.mp3`, `fu_klunp.py heel`, 2:22 tot de lus):

| Tijd | Wat |
|---|---|
| 0:08 | hypnose, begin ongewijzigd: figuurtje, bas en kick, 0:13 beat, 0:22 open hihat |
| 0:27 | dubbel zo snel, 0:37 piramide |
| 0:42 | drums los, 20 s volgehouden |
| 1:01 | een klap, dan stil |
| 1:02 | funky bas alleen, na vier maten kick en hihat |
| 1:12 | snare erbij, gitaar prikt in de gaten |
| 1:22 | open hihat, hoge gitaarlijn |
| 1:32 | drums weer los; van het figuurtje klinkt zacht 1 van de 7 noten |
| 1:42 | climax: 2, dan 3, dan 5 van de 7 noten |
| 1:51 | hele figuurtje; de bas speelt om de maat weer zijn hypnosepatroon |
| 2:01 | alles is weer hypnose, met toms |
| 2:21 | landing, daarna terug naar het begin van de hypnose (niet naar de intro) |

Waarom het past: bas en figuurtje delen hun toonladder, de bas is een zin van zeven maten (dan komen ze samen uit) en de gitaren van het funkstuk blijven boven de hoogte van het figuurtje.

**Jordi over v3 (26 dec, letterlijk):** "net voor 42 sec lijkt de gitaar net een toon of 2 max te vroeg afgekapt, kan dat? Zit een lichte stilte." / "De funky bas heeft weer het doom probleem, dat de noten te kort zijn. de prikkende gitaar vanaf 1:12 speelt ook net te kort noten voor mijn gevoel en de climax voelt net wat minder als een climax omdat er te weinig gitaar is en de bas niet meer hoorbaar is, zijn beide climaxen precies hetzelfde?" / "verder is het helemaal goed, de ideeën kloppen, de ritmes ook".
- **v4, GOEDGEKEURD (26 dec: "ja hij is vet hoor"); niet meer wijzigen** (`../previews/fu_vs_klunp_v4.mp3`). Opbouw, tonen en ritmes van v3, alleen:
  - 0:41: bas, kick en bekken spelen door in de laatste korte maat; daar viel alles behalve de gitaren weg.
  - Funky bas: elke toon klinkt door tot de volgende, gedempte tikken eruit. Prikkende gitaar: twee tot drie keer zo lang.
  - Climaxen waren in v3 noot voor noot gelijk (alleen toms en bekkens erbij). Nu climax 1 (0:42): gitaar speelt de bas een octaaf hoger mee. Climax 2 (2:01): ook het figuurtje een octaaf hoger, doorklinkend, met toms. Bas in allebei harder.
  - Grens: een zesde gitaar erbij past niet op de GBA (dan vallen bekkens weg).

**In de ROM (26 dec):** song 660 `MUS_FU_VS_KLUNP` (`fu_klunp.py heel`), in de jukebox als "Battle! KLUNP". `TRAINER_KLUNP` speelt hem alleen als `FLAG_KLUNP_EIGEN_THEMA` aanstaat; anders het nummer van de grunts. Script van het derde gevecht: `setflag` vlak voor `trainerbattle`. Op de testkaart staat een extra Klunp die dat doet (`warp MAP_TEST_MAP, 29, 18`, Jordi: "gewoon een extra klunp neerzetten"). Bestand `../previews/fu_vs_klunp_af.mp3`.

**Wat werkte (dezelfde dag van eerste proef tot af):** eerst losse, korte clips tegenover elkaar; Jordi koos op gevoel een basis en beschreef daarna zelf de opbouw in één zin; eerst onder een echt gevecht geluisterd en daarna pas het hele nummer; de lessen van de grunts (samples, drumtrappen, "doom") lagen er al.

## Riffproef ronde 1 (26 dec, afgevallen: "teveel hetzelfde nummer")
`../previews/fu_vs_klunp_r1_*.mp3`, 33 s, opgenomen uit de game; alleen de riff verschilt. Na de intro: 0:08 gitaar en kick, 0:13 bas en beat in 7/8, 0:17 kort loopje in 2/4 erboven (de drums tellen met dat loopje mee), 0:22 voller met bekkens, 0:27 iedereen de riff.

| Clip | Riff |
|---|---|
| a | de riff van de grunts met een achtste eraf |
| b | valt naar huis en blijft daar hangen |
| c | zwaarder, lang-kort |
| d | de riff van v4 versie 4 (die kent hij al) |

Gemeten: 0 noten vallen weg, geen vervorming, met bas erbij 0-1% stilte, intro gelijk (278 gebeurtenissen; opname gemiddeld 0,1 dB verschil).

## Maken
`python3.11 tools/grounded/fu_klunp.py`, `klunp_intro_check.py fu_klunp_k ...`, `bleb_opnemen.py <werkmap> klunp_k:36 ...`. Haal daarna `sound/songs/midi/mus_fu_klunp_*.mid` weg: een midi zonder regel in `midi.cfg` breekt `make`.
