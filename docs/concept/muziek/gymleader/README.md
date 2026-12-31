# Battle! Gym Leader (gestart 31 dec, planfase)

## Opdracht (Jordi, 31 dec, letterlijk)
"Ik wil aan een gym leader battle theme gaan werken, ik zat te denken aan een snel rock nummer, met rollende drums, ik probeer een melodie te bedenken maar lukt nog niet. Nummer moet beginnen met een vet stuk gitaar solo waar er ruimte is voor de intro filmpjes"

De maracatu-versie van 30 dec is afgevallen ("echt niks", `../kandidaten/README.md`); hier komt niets van terug.

## Plan (voorstel van Claude, wacht op Jordi)
| Onderdeel | Voorstel |
|---|---|
| Drager | de drums; bij Realm Trio is dat de gitaar, bij Bleb Florp de riff |
| Intro | gitaarsolo van zes maten, ±7,3 s (Bleb Florp 7,0 s, La Banda 4,4 s); laatste maat = drumroffel, landing = begin gevecht |
| Tempo | eerst ±196 bpm, bijgesteld naar ±124 met zestienden (zie Drumstudie) |
| Partijen na de intro | basriff, slaggitaar met een eigen ritme, melodie van Jordi; de solist komt alleen als antwoord terug |
| Opbouw | solo, volle band, melodie, drums los, melodie voller dan ervoor, lus naar de band (niet naar de solo) |

Volgorde (Jordi, 31 dec: "ik denk dat het vooral gitaar geluiden uitproberen wordt eerst"): eerst de gitaarklank, dan drums en solo, dan bas; de melodie pas als die staan.

## Open vragen
1. Beantwoord: "Qua drums dacht ik echt aan a light in the black van rainbow, dat rollende ritme, ik pak bladmuziek erbij" (Jordi, 31 dec). Alleen het soort ritme meten en een eigen partij schrijven; de bladmuziek komt niet in de repo.
2. Is ±7 seconden genoeg voor de intro's? Een nummer voor acht leaders = acht intro's met dezelfde tijden.

## Gitaarklank, ronde 1 (31 dec)
**Oordeel Jordi (31 dec, letterlijk):** "ja 2 is veruit het meest gitaar". Clip 2 is dus de basis; het is de enige met opnames die al met vervorming zijn gemaakt, zonder eigen versterker erachter.

`gitaar/`, script `tools/grounded/gym_gitaar_proef.py`. Steeds dezelfde testzin van 10 s, gitaar alleen, 196 bpm; de zin is alleen om klanken te vergelijken en niet de solo. Buiten de ROM, op GBA-kwaliteit (8 bits, een stem). Bron 2 t/m 7: FreePats (CC0).

| Clip | Klank |
|---|---|
| 1 | overdrive-gitaar die al in de game zit, een opname voor alle tonen |
| 2 | echte opnames met vervorming |
| 3 | schone opnames door een licht versterkertje; sterft uit |
| 4 | twee versterkers achter elkaar, tonen blijven staan |
| 5 | rond en donker |
| 6 | 4 met echo (kost op de GBA een extra stem) |
| 7 | 4 met opgedrukte snaren op de lange tonen; apart omdat Jordi dat eerder "jankend" vond |

## Drumstudie (31 dec)
Jordi stuurde schermfoto's van vier drumpartijen: "Niet allemaal dat rollende wat ik bedoelde, maar wel allemaal tof en snel". Welke wel de bedoelde rol heeft, zei hij niet. A Light in the Black was niet te vinden. Alleen de werkwijze telt; bladmuziek blijft buiten de repo.

| Nummer | Tempo volgens het blad | Wat er rolt | Slagen per seconde |
|---|---|---|---|
| Overkill (Motörhead) | 125 | twee voeten, doorlopende zestienden; snare op elke "en", open bekken op achtsten | 8,3 |
| Highway Star (Deep Purple) | 170 | snare op doorlopende achtsten met accenten; dan een gewone beat | 5,7 |
| Painkiller (Judas Priest) | 115, daarna 105 | twee voeten in 32sten, snare en bekken in 3-3-2; daarna zestienden | 15,3, daarna 7 |
| Song for the Dead (QOTSA) | 210 en 105 | snareroffels; aan het slot triolen over handen en voet | 14 en 10,5 |

**Tempo bijgesteld (voorstel Claude):** ±124 met zestienden in plaats van 196. Bij 196 is de basdrum op achtsten (6,5 per seconde) trager dan bij Overkill en op zestienden (13) bijna zo snel als de intro van Painkiller. De intro van ±7 s wordt dan vier maten (7,7 s).

## Drums, ronde 1 (31 dec, wacht op Jordi)
`drums/`, script `tools/grounded/gym_drum_proef.py`. Eigen partijen, alleen drums, acht maten met een roffel en een slotklap, alle vier ±8,3 slagen per seconde.

| Clip | Wat rolt er |
|---|---|
| 1 | dubbele basdrum, snare op de "en" |
| 2 | de toms, met een rustige basdrum |
| 3 | de snare als doorlopende roffel met wisselende accenten |
| 4 | in drieen: hand, hand, voet (165 bpm) |

**Jordi over de drumbladen (31 dec):** "song for the dead gaat vooral om het eind stuk". Dat stuk: triolen over handen en voet, dan een doorlopende snareroffel van vier maten naar een slotklap. Over de vier drumclips zelf heeft hij nog niets gezegd.

## Intro-solo's, ronde 1 (31 dec, wacht op Jordi)
Vraag: "probeer er maar een paar uit". `solo/`, script `tools/grounded/gym_solo_proef.py`. Gitaarklank 2, eigen noten in E-mineur; na de solo een powerchord met een paar maten beat, nog zonder bas. Geen opgedrukte snaren.

| Clip | Idee | Drums | Landing |
|---|---|---|---|
| 1 | roepend: weinig, lange tonen | rollende toms | 7,7 s |
| 2 | snelle loop die omhoog klimt | dubbele basdrum | 7,7 s |
| 3 | lage riff tegen hoge gitaar, met gaten voor de drums | snareroffel | 7,7 s |
| 4 | twee gitaren tweestemmig (extra stem op de GBA) | in drieen, 165 bpm | 8,7 s |
| 5 | rustig, dan steeds hoger boven de roffel | opbouw van het slotstuk, 210 bpm | 9,1 s |

**Oordeel Jordi (31 dec, letterlijk):** "ja de drums rollen goed, ik wilde eigenlijk het nummer beginnen met een shreddende gitaar die helemaal los gaat". Welke drumclip precies is niet gezegd; de drums van ronde 1 blijven staan. De solo's van ronde 1 zijn dus te rustig.

## Shredintro's, ronde 2 (31 dec, wacht op Jordi)
`shred/`, script `tools/grounded/gym_shred_proef.py`. Zelfde gitaar en drums, eigen noten, 11 tot 13 noten per seconde (ronde 1: 2 tot 7). Uitzondering op "een instrument doet alles": Jordi vraagt er hier om, en alleen in de intro.

| Clip | Idee | Drums | Gevecht op |
|---|---|---|---|
| 1 | tapping over wisselende akkoorden, dan een loop omhoog en een duik | dubbele basdrum | 7,7 s |
| 2 | trapjes, dan tremolo die steeds hoger klimt | slotstuk | 9,1 s |
| 3 | gitaar gilt eerst een maat alleen, daarna de snelste (16,5 per seconde) | invallend na 1,9 s | 7,7 s |
| 4 | van alles wat: loop, gil, tapping, klim | slotstuk | 9,1 s |

**Oordeel Jordi over ronde 2 (31 dec, letterlijk):** "als die echt hoog wordt dan klinkt die net iets te piepend alsof het een leeglopende ballon is en niet als natuurlijk gitaar spel. Bijv het begin van 3. Verder zit 3 het dichtst in de buurt, maar we moeten nog iets bombastischer, het is de opening van een boss fight (want dat is een gym leader in principe)"; "en kaal begin is prima, krijg je beetje eruption van halen idee en dat is goed".
Oorzaak van het piepen: een buiging van vijf halve tonen omlaag en terug, duiken van veertien halve tonen, en E6 boven de hoogste opname (C#6).

## Bossintro's, ronde 3 (31 dec, wacht op Jordi)
`boss/`, script `tools/grounded/gym_boss_proef.py`. Basis = shredclip 3. Hoogste toon nu B5, geen buigingen meer, alleen vibrato. 0:00 gitaar alleen (twee maten, eigen noten), 3,9 s de band valt in (+6 dB), 7,7 s het gevecht begint (nog 2 dB sterker).

| Clip | Bij het invallen |
|---|---|
| 1 | drums, powerchords en bas die met de basdrum meeloopt |
| 2 | 1 met een tweede sologitaar in de klim |
| 3 | 2 met pauken en koper |

Nog niet gemeten op de GBA: clip 3 zit met ongeveer tien stemmen op de grens, en alleen als het koperakkoord een sample wordt.

**Oordeel Jordi over ronde 3 (31 dec, letterlijk):** "wat heb je met de gitaar gedaan? klinkt zo dof". Over de band en de bombast heeft hij nog niets gezegd.
Gemeten in de eerste 1,9 s: boven 4 kHz nog 0,9% van de energie, tegen 4,2% bij shredclip 3. Oorzaak: een laag powerchord klonk door onder de solo, de losse gitaar stond zachter en begon op E5 in plaats van B5.

## Bossintro's, ronde 4: de gitaar weer helder (31 dec, wacht op Jordi)
`boss/4` t/m `6` (`gym_boss_proef.py 4`). Gitaar begint weer op B5, zonder akkoord eronder en zonder buiging; band = clip 2 van ronde 3, bij alle drie gelijk.

| Clip | Gitaar |
|---|---|
| 4 | weer de klank van gitaar 2 |
| 5 | 4 met meer glans |
| 6 | 5 met galm (op de GBA de ingebouwde galm of een extra stem) |

**Oordeel Jordi over ronde 4 (31 dec, letterlijk):** "beter maar nog steeds niet hoe die eerst was?" Verschil dat nog overbleef: de losse gitaar was 4 dB zachter dan gitaarclip 2, de loop begon op B5 in plaats van E6, en de openingsklap met bekken van shredclip 3 ontbrak.

## Bossintro's, ronde 5: de gitaar van eerst (31 dec, wacht op Jordi)
`gym_boss_proef.py 5`. Partij en klank van shredclip 3; tussen de openingstoon en de laatste lange toon identiek (correlatie 1,0000). Alleen de buiging en de duik zijn weg en de lange E6 is B5. Band als in ronde 4; doordat de gitaar harder staat, valt de band nu ongeveer 2 dB sterker in in plaats van 3.

| Clip | Gitaar |
|---|---|
| 7 | precies shredclip 3 |
| 8 | zelfde noten, elke toon aangeslagen zoals in gitaarclip 2 |

**Oordeel Jordi over ronde 5 (31 dec, letterlijk):** "ja ik ga iets roepen weer wat ik altijd doe, tof maar de laatste noot van de gitaarsolo mag nog wat langer aangehouden worden", daarna: "en dus niet herhaald worden he". Of het 7 of 8 is, zei hij niet; ronde 6 gaat uit van 7. De solo ervoor blijft zoals hij is.

## Bossintro's, ronde 6: de laatste toon langer (31 dec, wacht op Jordi)
`gym_boss_proef.py 6`. Een aanslag die doorklinkt, geen herhaling. Alles tot de laatste lange toon is identiek aan shredclip 3. Lange toon op de GBA = een geluste sample (nog te bouwen; de lus mag niet te horen zijn).

| Clip | Welke toon | Gevecht op |
|---|---|---|
| 9 | de toon op de klap klinkt 4,8 s door over de band (was 2,4) | 7,7 s |
| 10 | de hoge toon voor de klap duurt 2,4 s (was 0,5), boven een langere roffel | 9,7 s |
| 11 | allebei | 9,7 s |

**Oordeel Jordi over ronde 6 (31 dec, letterlijk):** "10 is prima, maar ze mogen allebei net korter en de laatste mag wat geleidelijker uit faden, die laatste blijft ook aanhouden terwijl het gevecht dus al begint".

## Bossintro, ronde 7 (31 dec, wacht op Jordi)
`boss/12_beide_korter_en_wegvloeiend.mp3` (`gym_boss_proef.py 7`): clip 10 met de hoge toon 1,9 s (was 2,4) en de toon op de klap 2,1 s (was 2,4), die vanaf 0,3 s langzaam wegloopt over de band heen. Gevecht op 9,2 s. De maat voor de klap telt daardoor drie tellen.

**INTRO GOEDGEKEURD (Jordi, 31 dec: "Intro staat, maak bas"): `boss/12_beide_korter_en_wegvloeiend.mp3`, niet meer wijzigen.** 0:00 gitaar alleen, 3,9 s band valt in, 7,3 s hoge toon, 9,2 s gevecht. Nog te doen: omzetten naar de ROM met 0 wegvallende noten.

## Basriff, ronde 1 (31 dec, wacht op Jordi)
`bas/`, script `tools/grounded/gym_bas_proef.py`. Alleen bas en drums, acht maten, 124 bpm, E-mineur, zelfde bas als in de intro. Tonen klinken door tot de volgende.

| Clip | Idee |
|---|---|
| 1 | lopend: klimt en zingt, bijna een melodie op zich |
| 2 | met gaten: weinig noten, valt om de andere maat na de tel in |
| 3 | dalende trap: octaafsprongen over E, D, C, B |
| 4 | galop: lang-kort-kort, mee met de basdrum |

**Riff gekozen: 3, de dalende trap (Jordi, 31 dec: "dalende trap mee eens").** Noten en ritme niet meer wijzigen.

## Basklank (31 dec, wacht op Jordi)
Jordi: "moeten we niet voor een echte basgitaar sound gaan die we al hebben? wat vind jij". Advies Claude: ja. `bas/klank/` (`gym_bas_proef.py klank`): zelfde riff op vijf bassen.

| Clip | Bas |
|---|---|
| 1 | zoals nu: soundfont-bas door een eigen versterker |
| 2 | vingerbas uit de game; zit al in zes goedgekeurde nummers |
| 3 | plectrumbas van Bleb Florp |
| 4 | echte opnames met plectrum (FreePats `electric-bass-YR`, CC0), onbewerkt; nieuw, kost ROM-ruimte |
| 5 | 4 met een randje overdrive |

De goedgekeurde intro gebruikt klank 1. Een andere bas daar ook doorvoeren kan alleen met akkoord van Jordi (noten blijven gelijk).

**Jordi (31 dec, letterlijk):** "ik neig naar 2 maar jij zegt 3?", daarna: "kan 2 ook met een plectrum gespeeld worden of krijg je dan 3". Antwoord: nee, 3 is een andere bas met overdrive. Wel kan de tik van een echt plectrum (FreePats, CC0) voor de vingerbas gebakken worden: `bas/klank/2a` (zoals hij is), `2b` (licht), `2c` (stevig); `gym_bas_proef.py plectrum`. Kost ongeveer 30 KB (vier kopieen van 7 KB). Wacht op Jordi.

## Geneuriede melodie-ideeen van Jordi (31 dec)
"Hier wat neuriejams met het bas ritme in mjnn hoofd. Weet niet hoe tevreden ik erover ben overigens". Opnames: `../neurie/neurie_gymleader_1.opus` t/m `_5` (WA0005 t/m WA0009), tempo ongeveer 125 bpm. Hij neuriede niet in E; hieronder verschoven naar E-mineur, tonen t.o.v. zijn eigen beginnoot.

| Opname | Gelezen als | Lange tonen per maat |
|---|---|---|
| 1 | motief dat steeds op dezelfde toon landt, met lage tonen ertussen | F#-E, elke maat |
| 2 | vooral de baslijn zelf | E, D, C, D |
| 3 | melodie B | E, G, D, B, dan E, G, F#, A |
| 4 en 5 | dezelfde melodie A, in 5 completer | G, D, C, B, dan G, B, A, D |

Melodie A bestaat elke maat uit een akkoordtoon van de bas eronder (E, D, C, B, dan E, G, A, B): terts, grondtoon, grondtoon, grondtoon, dan terts, terts, grondtoon en kleine terts.
De lange tonen zijn zeker, de snelle loopjes een schatting. Kaal op gitaar: `neurie/A`, `B`, `C` (`tools/grounded/gym_neurie_proef.py`, met bas 2b). Wacht op Jordi: klopt de lezing, en welke?

**Jordi over de neurieclips (31 dec):** "hoge gitaartonen kan ik qua stem niet nadoen merkte ik ook en echte climaxen lukken daarom ook niet, dit was puur een beetje jammen voor richtingen voor melodie". Dus: richting, geen vaste melodie; hoogte en climax zijn vrij.

**Bas gekozen: 2b (Jordi, 31 dec: "2b")**, vingerbas uit de game met lichte plectrumtik. Of hij ook in de intro mag: nog niet beantwoord.

## Laatste-Pokemonfase (opdracht 31 dec)
Jordi: "overigens omdat we hebben besloten dat er een laatste pokemon phase komt moeten we die ook componeren, muziek in sync met hoe de achtergrond verandert, weet niet of die allemaal even lang zijn" en "maar daar moeten we bij dit nummer ook rekening mee houden, vet om dan een beetje een song for the dead breakdown te doen, wat wel past bij de rest van het nummer dan". Eerder: "song for the dead gaat vooral om het eind stuk".

Gemeten uit `FINALES` in `tools/grounded/gevechtsachtergronden.py` (geplande beeldjes; in de game kan een stap iets langer blijven staan als het volgende beeld nog laadt; tellen bij 124 bpm):

| Finale | Totaal | Zwaarste schok na |
|---|---|---|
| Ground | 1,14 s | 0,70 s |
| Fire | 1,31 s | 0,70 s |
| Grass | 1,37 s | 0,70 s |
| Poison | 1,36 s | 0,72 s |
| Dragon | 1,42 s | 0,72 s |
| Ice | 1,51 s | 0,72 s |
| Kosmos | 2,23 s | 0,49 s |
| Bug | bestaat nog niet | - |

Zes van de zeven hebben de klap dus op dezelfde plek: anderhalve tel na het begin. Voorstel Claude (wacht op Jordi): de breakdown is een eigen stuk dat start op het eerste beeld van de finale: anderhalve tel aanloop, klap, breakdown die blijft herhalen. Kosmos krijgt een eigen aanloop. Riff = de dalende trap, zodat het bij het nummer hoort; geen noten uit het voorbeeld. Kan pas in de ROM als de muziek vanuit `FuBattleBg_RunFinale` gestart wordt (nog te bouwen, te testen).

## Het hele nummer, versie 1 (31 dec, wacht op Jordi)
Jordi: "voor 1 had ik het idee voor de main gitaar rif en 4 en 5 is dan waar het nummer daarna heen gaat. Ga het uitbouwen, maak er echt een episch gym battle theme van, dus het moet niet voortkabbelen, bloodpumping moet deze theme zijn, dat je daarna klaar bent en denkt holy shit wat vet". Daarna: "ja en je mag de opnames aanpassen he", "ze zijn verre van perfect".

`nummer/gym_leader_v1.mp3` (`tools/grounded/gym_nummer.py`, 124 bpm, E-mineur, nog buiten de ROM). De intro is tot de klap gelijk aan de goedgekeurde clip 12, met de oude bas; daarna bas 2b.

| Tijd | Deel | Wat er gebeurt |
|---|---|---|
| 0:00 | intro | goedgekeurd |
| 0:09 | riff | opname 1 op gitaar, valt elke maat van F# op E; halverwege antwoordt het orgel |
| 0:25 | melodie | opnames 4 en 5: gitaar zingt de daling, orgel neemt de klim over, toms rollen |
| 0:40 | melodie hoog | twee sologitaren, orgel in zestienden, koor |
| 0:56 | klappen | hele band samen, drums rollen in de gaten |
| 1:03 | solo | gitaar en orgel om de beurt, dan samen omhoog |
| 1:19 | climax | riff en melodie tegelijk, met tweede gitaar en koor |
| 1:34 | slot | omhoog naar B5, dan rolt het terug |
| 1:42 | herhaling | vanaf de riff |

Van Jordi: riff-idee en melodierichting (aangescherpt door Claude). Van Claude: orgel, koor, tweede gitaar, klappen, solo, slot en opbouw. Geschat 11 stemmen op het drukst; in de ROM moet dat naar 0 wegvallende noten.

**Laatste Pokemon, aanvulling (Jordi, 31 dec):** "oja en nog een ding, in de climax van de laatste pokemon komt het mamallpa motief voorbij". Het motief: negen noten B4 E5 G5 B5 / A5 G5 E5 D5 E5 (`M_I` maat 1-2 in `mamallpa_theme.py`), ook E-mineur en hoogste noot B5: past zonder verschuiven op de gitaar. Nog te maken, samen met de breakdown.
