# Kaseko voor Switi Moksi City (Smeltkroes)
Gestart 25 dec. Jordi (letterlijk): "Ik heb zin om een [k]aseko nummer te maken, denk dat het een stadstheme wordt"; "ik ben geen kenner, maar ik weet dat ik de muziek vrolijk vind, dus dat is het belangrijkste, dus als jij bronnen en lessen qua muziektheorie en instrumenten erbij pakt komen we een heel eind, dan is het vooral zoeken naar een melodie". Eerder over de genreclip: "mag het nog iets meer een surinaams achtig nummer klinken zoals je in een restaurant hoort".
Volgorde: ritme → melodie zoeken → heel nummer. **Vrolijk staat voorop.**

## Wat de bronnen zeggen (alleen via zoekresultaten gelezen; de sites zelf zijn vanuit de sessie niet bereikbaar)
- **Snare:** het rollende ritmepatroon op de snare is hét kenmerk (Snijders 1998, via de scriptie van R. Leeflang, Anton de Kom Universiteit 2024). Ritme strak en constant, met een clave-achtig patroon.
- **Skratji:** grote trom op een schraag, vaak met een bekken erop; drijft het nummer. De basdrum "komt veel overeen met bebop beats" (Ronald Snijders, Writteninmusic): losse accenten, niet alleen de tel.
- **Maat:** 2/4 (Snijders); een andere bron zegt 4/4. Een bpm of uitgeschreven patroon is **niet** gevonden.
- **Blazers:** altijd koper, tegenwoordig ook sax; fanfare-achtig, met riffs (Snijders, World Music Central). Trombone soms.
- **Zang:** voorzanger en koor om en om.
- **Verder:** elektrische gitaar en basgitaar (vroeger banjo en tuba of contrabas), maracas, later toetsen.
- **Herkomst:** kawina en bigi poku (straatfanfares, jaren 30), met calypso, jazz en marsmuziek-achtige bezetting. Niet verwarren met kasékò uit Frans-Guyana.
- Bronnen: writteninmusic.com (interview Snijders), ub1.uvs.edu (scriptie Leeflang), en.wikipedia.org/wiki/Kaseko, worldmusiccentral.org/kaseko, richeskarayib.com, folkways FW04233.

## Waarom de eerste clip (`genres/08_kaseko.mp3`) niet Surinaams klonk (vermoeden Claude)
Piano, koebel en tumba trekken naar salsa; de roffelsnare, elektrische gitaar, sax en een pratende skratji ontbraken.

## Ronde 1: alleen ritme (25 dec, beoordeeld)
`tools/grounded/kaseko_ritme.py`; 4 maten slagwerk, dan bas erbij, dan gitaar en maracas. Niet in de ROM. De precieze patronen en tempo's zijn van Claude, geen transcripties.
| Clip | bpm | Idee |
|---|---|---|
| `1_roffel.mp3` | 138 | roffelende snare voorop, skratji houdt de tweekwartsmaat |
| `2_vrije_skratji.mp3` | 138 | snare rolt gelijkmatig, skratji praat ertussendoor (bebop) |
| `3_bigi_poku.mp3` | 116 | ouder en gemoedelijker, fanfare met tuba |
| `4_feest.mp3` | 150 | moderner en sneller, bas loopt door |

**Oordeel Jordi (letterlijk):** "dat stuk wat er telkens vanaf 18 sec in komt maakt wmb kaseko. De percussie in 4 is vet, maar wel net teveel heavy metal, Motorhead achtig denk ik, sowieso twijfel ik een beetje over de percussie hier, ik heb het gevoel dat het teveel drums en dat ding wat je met je voeten bij drums doet is en niet genoeg echt percussie met de handne op bongos en vergelijkbare instrumenten".
Op die plek spelen de korte gitaarslagen naast de tel en de maracas (lezing van Claude, nog te bevestigen).

## Ronde 2: handpercussie (25 dec, wacht op Jordi)
Bas en gitaar van clip 4, vanaf maat 3. Zelfde script (`R2`). Niet in de ROM.
| Clip | bpm | Idee |
|---|---|---|
| `5_kawina_kaseko.mp3` | 138 | precies de goedgekeurde kawina-percussie (`genres/09_kawina.mp3`), geen voettrom of snare |
| `6_handen_en_roffel.mp3` | 144 | clip 4 met conga en bongo voorop, snare zacht, geen voettrom |
| `7_vraag_antwoord.mp3` | 134 | bongo roept, conga antwoordt; een zachte skratji-slag per maat |
| `8_alles_met_handen.mp3` | 150 | volste versie, korte snareroffel aan het eind van een zin |

**Oordeel Jordi (letterlijk):** "het is nog te hard voor mijn gevoel, wat zeggen je onderzoeken"; daarna "heb je iets aan mp3s?" (ja; hij stuurt mogelijk voorbeelden, niet in de repo).
Gemeten: clips 5-8 hebben 8,7-9,1 aanslagen per seconde en 24-26% slagwerk in het geluid. Ter vergelijking: titel-cumbia 5,4 en 19%, bossa nova-dorp 4,2 en 10%, taquirari 5,5 en 8%, vallenato 5,9 en 9%, kawina-clip 8,4 en 16%. Kanttekening: onze clips hebben nog geen melodie, dus het slagwerkaandeel is vanzelf hoger.
Bronnen (zoekresultaten): Lieve Hugo, "King of Kaseko", is vrolijk en energiek maar ook "smooth and mellow when it calls for it" (Rate Your Music); "Swingende gezelligheid" (MusicMeter). Over hoe hard of zacht het slagwerk hoort te zijn is niets gevonden.
Plan ronde 3: ongeveer half zoveel slagen, zachter aangeslagen, lager tempo, gitaar en bas voorop, snare hooguit als fluistering; bij voorkeur eerst meten aan mp3's van Jordi.

## Gemeten aan vier nummers van Jordi (25 dec; opnames niet in de repo, geen melodieen overnemen)
Jordi: "kijk vooral naar patronen en ritme idd". Over Trafassi: "weet niet of zij kaseko maken" (begonnen als kaseko-band, later breder: Wikipedia).
| Nummer | bpm | slagen/s | Accenten (halve maat = 8 zestienden) |
|---|---|---|---|
| Lieve Hugo, Na Foe Sang Ede | 120-123 | 7,2 | 1, 4, 7 |
| Trafassi, Wasmasjien | 131 | 6,6 | 1, 4, 7 |
| Sabroso ft. Bigi-Poku Toppers, medley (DWDD) | 139-146, loopt op | 6,0-6,7 | 1, 4, 6 |
| Sabakoe, Moi Misie | 118-126, loopt op | 6,3 | over 16 zestienden: 1, 4, 6, 9 en een sterk accent op 14 |
- **Gemeenschappelijk:** lage trom op elke tel (1 en 5), een sterke slag net voor tel 2 (4), dan nog een (6 of 7); 2 en 3 bijna leeg. Meten: `tools/grounded/ritme_vouw.py`.
- **Correctie:** "half zoveel slagen" (plan ronde 3) was te veel; de echte nummers hebben 6-7 per seconde, met zang en blazers erbij. Onze clips waren vooral te hard aangeslagen: 2,1-2,2 tegen 1,3-1,6 (sterkte van de aanslag, zelfde ruisvloer), en alles was even hard.

## Ronde 3: zacht, op het gemeten ritme (25 dec, wacht op Jordi)
Handtrommels met ronde inzet, geen voettrom, bas en gitaar voorop, heel zacht aangehouden orgel tegen droge stiltes. Aanslag nu 1,3-1,4. Niet in de ROM.
| Clip | bpm | Idee |
|---|---|---|
| `9_als_hugo.mp3` | 122 | 1-4-7, bongo fluistert |
| `10_als_trafassi.mp3` | 131 | 1-4-7, gitaar op de accenten (drukste: 9,6 slagen/s) |
| `11_als_sabroso.mp3` | 138 | 1-4-6, snare als fluistering |
| `12_restaurant.mp3` | 122 | minimaal: conga en maracas onder gitaar en bas |
| `13_als_sabakoe.mp3` | 121 | dubbele maat: vraag, dan antwoord met accent op 14 |

## Idee van Jordi: West-Afrikaanse gitaar (25 dec)
Letterlijk: "ik herken ook vaak een gitaar die ik ook in west afrikaanse muziek tegenkom, die moet er sws in, weet je dan wat ik bedoel". Lezing van Claude (te bevestigen): de heldere, getokkelde highlife-gitaar. **De gitaar zelf moet er sowieso in.** Proefjes met eigen lijntjes, niet in de ROM:
| Clip | Idee |
|---|---|
| `14_highlife_een_gitaar.mp3` | clip 13 met een getokkelde gitaar |
| `15_highlife_twee_gitaren.mp3` | clip 9 met twee gitaren die in elkaar grijpen (hoog rechts, laag links) |

## Oordeel ronde 3 en ronde 4: highlife-gitaar opnieuw (25 dec, wacht op Jordi)
Jordi: "ik denk dat het highlife is, maar die is hier niet goed nagemaakt. Ik denk dat ronde 9 tm 13 goed is, en dat ik vooral de Lieve Hugo en Trafassi versies zie zitten, 2 verschillende stijlen muziek uit hetzelfde genre". Daarna: "het is idd de highlife gitaar weet ik na wat youtuben", "dus die moet je eerst gaan namaken". **Basis = clip 9 en 10; 14 en 15 afgevallen; eerst de gitaar, dan de melodie.**
Bronnen (alleen zoekresultaten gelezen): tokkelen met twee vingers ([Wikipedia: Highlife](https://en.wikipedia.org/wiki/Highlife)); schone, heldere klank zonder vervorming, solo- plus ritmegitaar, patronen van 2 of 4 maten ([tystringz](https://tystringz.com/blog/afrobeats-guitar-techniques)). Tertsen zijn een keuze van Claude, niet uit deze bronnen.
Anders dan 14-15: hoge gitaar tweestemmig (vooral tertsen), lage gitaar breekt het akkoord, snaren klinken door, geen filter op de opname, slaggitaar en orgel naar achteren. Dezelfde noten in twee klanken:
| Clip | Basis | Klank | Aanslag (mediaan / p90; echte nummers 1,3-1,6 / 2,0-2,5) |
|---|---|---|---|
| `16_hugo_highlife_fender.mp3` | 9 | opname van een Fender | 1,1 / 1,9 |
| `17_hugo_highlife_snaar.mp3` | 9 | berekende snaar met chorus | 1,7 / 3,0 |
| `18_trafassi_highlife_fender.mp3` | 10 | Fender | 1,2 / 1,9 |
| `19_trafassi_highlife_snaar.mp3` | 10 | snaar | 1,8 / 3,0 |
| `20_alleen_gitaren_fender.mp3`, `21_alleen_gitaren_snaar.mp3` | 16 en 17 | alleen de twee gitaren | - |

## Ronde 5: vrije gitaaropnames (25 dec, wacht op Jordi)
Jordi: "kijk eens online of je gratis geluiden kan vinden", "dat werkte bij het bleb florp nummer ook". Zelfde bron als daar: **FreePats op GitHub, CC0** (vrij te gebruiken, geen naamsvermelding nodig). Kant-en-klare highlife-loops zijn vooral betaald of zonder duidelijke licentie; niet gebruikt.
Oorzaak ronde 4 (deels): de Fender in de ROM is voor Bleb Florp bewerkt (1850 Hz -10 dB) en er werden maar 2 tonen van opgerekt. Nu de onbewerkte set, elke aanslag een andere opname (Spaans: een per toon). Zelfde noten als ronde 4; band 1200-2600 Hz 3 dB sterker dan clip 20.
| Clip | Wat |
|---|---|
| `22_alleen_fender_echt.mp3` | alleen gitaren, `electric-guitar-fsbs-clean` |
| `23_alleen_jazzgitaar.mp3` | alleen gitaren, `electric-guitar-fsbs-jazz` (dezelfde Fender, andere versterker) |
| `24_alleen_spaanse_gitaar.mp3` | alleen gitaren, `spanish-classical-guitar` |
| `25_hugo_fender_echt.mp3`, `26_trafassi_fender_echt.mp3` | Fender op clip 9 en 10 |

Klonen naar `/home/user/freepats/` (of `$FREEPATS`). Voor de ROM later een beperkt aantal tonen kiezen.

## Oordeel ronde 5 en ronde 6: naar het voorbeeld van Jordi (25 dec, wacht op Jordi)
Jordi: "al wat dichter in de buurt, al vind ik de fender nog wat schel, heb hier alleen het begin van geluisterd, maar dat is imo echt de juiste gitaar sound" (bij de opname "Highlife Guitar Battle, CeeJay Guitar vs Legit Strings, Live Challenge"; staat niet in de repo, geen lijntjes overnemen).
Gemeten, eerste minuut (hele mix, dus een schatting; ronde 5 = clip 22):
| | Voorbeeld | Clip 22 | Clip 28 |
|---|---|---|---|
| Fel (1,5-4 kHz) tegen midden (250-1000 Hz) | -5 dB | +2 dB | -4 dB |
| Noot 10 dB zachter na | 0,13-0,18 s | 0,27 s | 0,18 s |
| Tweestemmig | 25-34% | 62% | 23% |
| Zelfde hoogste noot herhaald | 40-57% | 35% | 50% |
| Hoogste noot, midden (MIDI) | 67-71 | 70 | 70 |

| Clip | Wat |
|---|---|
| `27_alleen_fender_warm.mp3` | noten van 22, alleen de klank aangepast |
| `28_alleen_fender_warm_los.mp3` | klank en speelwijze: vooral enkele, herhaalde, korte noten, af en toe een tweeklank |
| `29_hugo_warm_los.mp3`, `30_trafassi_warm_los.mp3` | die aanpak op clip 9 en 10 |

Nog nodig: een saxofoonsample (niet in de repo).
