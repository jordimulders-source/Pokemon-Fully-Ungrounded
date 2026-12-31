# Afrobeat-idee van Jordi (30 dec, vastgelegd 31 dec)

Jordi (31 dec): "had gisteren een afrobeat theme idee, nog geen idee waarvoor te gebruiken, maar de voiceclip staat in de muziekbibliotheek". **Plek: open.** Nog niets gebouwd, niet in de ROM.

**Bestanden:** privé-repo `pokemon-muziekbibliotheek`, map `eigen_ideeen/afrobeat_battle_theme/`: voiceclip (54 s, leidend), `BRIEFING.md` met alle noten, twee MIDI's en een ruwe preview. Eigen melodie van Jordi, dus bedoeld voor de game. De opname blijft daar: deze repo is openbaar.

## Wat het is (volgens de briefing)
Blazers met vraag en antwoord: tien zinnen van twee maten, de vraag eindigt lang op Gb, het antwoord op Bb. Daaronder een basloop van één maat (acht keer). Bb mineur, 4/4, ca. 122 bpm.

## Nagemeten op de opname (31 dec, `neurie.py` en `neurie_tonen.py`)
- **Bas klopt:** de loop duurt steeds ±1,98 s (121 bpm); tonen en ritme zijn die van de briefing (Bb Db C Ab, Bb Db C).
- **Vraag en antwoord en de lengte van twee maten kloppen;** alle tien zinnen zijn met de opname vergeleken en alleen zin 2 wijkt echt af.
- **Zin 2 is verschoven:** Jordi humt hem ±3,5 halve toon hoger dan in de MIDI. Zoals gehumd is het Ab4 C5 Bb4 F4 Gb4 Db4 (slot op Db), en dat past ook in Bb mineur; de MIDI heeft F4 Ab4 Gb4 Db4 Eb4 Bb3. De briefing meldt dit niet.

## Stand
- **Jordi (31 dec):** "ik liep een beetje te freestylen dus ongetwijfeld dat ik afweek op bepaalde plekken. Ik weet niet of ik een afrobeat als algemeen gym theme wil in een game gebaseerd op zuid amerika, maar laten we eerst maar even aan dit nummer gaan werken." Plek blijft dus open; het voorstel gym leader (Claude) ligt stil.
- **Clips (31 dec, in de chat):** de noten kaal op koper en bas, zonder drums, ook met zin 2 zoals gehumd. Klank uit een gewone soundfont, niet uit de game. Wacht op Jordi: welke zin 2, en wat hij van de vertaling vindt.
- **Baslijn goedgekeurd (Jordi, 31 dec):** "pohhh die baslijn is echt goed". Noten en ritme niet meer wijzigen: Bb1 Db2 C2 Ab1 Bb1 Db2 C2 (posities in de briefing). De klank is nog die van de soundfont. Zin 2 van de blazers: nog geen keuze.
- **Noten en ritme van alle clips goed (Jordi, 31 dec):** "ja ik vind dit allemaal heel goed klinken qua noten en ritme". Dus ook de blazers niet meer wijzigen. Hij koos niet tussen de twee versies van zin 2: dat blijft een vraag. Over de klank zei hij niets.

## Instrumenten, ronde 1 (31 dec, wacht op Jordi)
Volgorde van Jordi: eerst de instrumenten, daarna vertelt hij beschrijvend hoe het nummer in elkaar zit. Zijn woorden:
- Percussie: "in elk geval hoorde ik van die typische fela kuti stijl percussie in mn hoofd"; "ik weet de namen van die instrumenten niet, maar maar het is geen luide percussie".
- Blazers: "voor de hoorns had ik idd vraag en antwoord in gedachten, zoals afrobeat typisch doet".

Clips in de chat (`tools/grounded/fu_afrobeat_proef.py`, samples van de game nagespeeld buiten de ROM, zin 1-4, zin 2 zoals gehumd; de slagwerkpatronen zijn van Claude):
percussie 1 drumstel · 2 conga's en bel · 3 alles; blazers 1 trompet + trombone · 2 sax + trompet · 3 sax vraagt, trompet + trombone antwoorden; bas vingers · plectrum · fretloos.
Sax zit nog niet in onze instrumentenset (nieuwe sample nodig). Wegvallende noten nog niet gemeten: dat kan pas in de ROM.
- **Oordeel (Jordi, 31 dec):** "her klinkt niet slecht, maar ik vind het toch net te latin klinken".

## Instrumenten, ronde 2 (31 dec, wacht op Jordi)
Opgezocht: bij Fela vormen shekere, conga's en stokjes ("clips") de kern, onder het zachte, kabbelende drumstel van Tony Allen; kick op 1 en 3 met zachtere tikken vlak na 2 en 4. Bronnen: Wikipedia (*Shuffering and Shmiling*), Modern Drummer, Crack Magazine.
Vermoedelijke oorzaak van "latin" (Claude): de stokjes speelden de son clave en de conga's een tumbao. Beide eruit, bel eruit, kick aangepast, shaker vervangen door een zelfgemaakte shekere-klank.
Clips: 1 zonder conga's · 2 met diepe trommels · 3 shekere voorop, zonder snare en stokjes · samen met sax (percussie 2, sax vraagt, sax + trompet antwoorden, zonder trombone).

## Instrumenten, ronde 3 (31 dec, wacht op Jordi)
Jordi stuurde bladmuziek van *Water No Get Enemy* en *Zombie* (Fela Kuti, arrangementen van anderen; niet in de repo) met de vraag "Heb je hier wat aan voor het idee?". Over ronde 2 zei hij niets. Alleen de werkwijze is gebruikt; riffs en patronen in de clips zijn eigen werk van Claude:
- Stokjes: twee tikjes in de tweede helft van elke tel, de tel zelf blijft leeg. Shekere: óf op elke tel, óf precies ertussen, niet als doorlopende zestienden.
- Snare zonder vaste klap op 2 en 4; kick vaak dubbel; conga's kort en doorlopend in elkaars gaten.
- Twee schone gitaren met een eigen taak: losse gedempte noten en korte akkoordjes. Elektrische piano erbij.
- Trompet, tenorsax en baritonsax spelen dezelfde zin in octaven; geen trombone.
- Opbouw in *Zombie*: eerst gitaren, dan bas en conga's, dan drums en shekere, dan de sax.

Clips: percussie met shekere op de tel · shekere ertussen · met twee gitaren · alles samen met trompet en saxen. Noten van Jordi ongewijzigd (baritonsax een octaaf lager).
- **Oordeel (Jordi, 31 dec):** "dit is al beter, ik vind de bas dnek ik wel iets te mechanisch gespeeld, net te weinig funk erin".

## Bas, ronde 4 (31 dec, wacht op Jordi)
Zelfde noten; alleen de speelwijze verschilt, telkens opgeteld bij de vorige: 1 accenten en wisselende lengtes, om de maat anders · 2 ook een paar glijders en 20 ms achter de drums, behalve op tel 1 · 3 ook zachte dode noten in de gaten (extra tikjes, dus niet van Jordi). Met percussie 2 en gitaren van ronde 3.

## Opbouw van Jordi (31 dec, letterlijk)
"Voor het battle theme had ik in gedachten dat het nummer begint met het idee van de zaag wat battle themes hebben, maar dan vertaald naar puur de hoorns afrobeat stijl vraag en antwoord, hetzelfde effect daarin creëren, maar dan moeten we even de muziektheorie in duiken van hoe we dat kunnen doen."

"Als het gevecht begint, begint eerst rustig de percussie, dan kort erna de gitaren erin als een soort van opbouw, en dan komt de volledige percussie met bas erin en start de groove. Dit houden we een paar maten vol en dan krijgen we de hoorns die met hun spel beginnen. Deze spelen niet elke maat hetzelfde, want dat is in afrobeat ook niet en er zitten soms 1 of 2 maten tussen waar ze niet spelen, voordat ze weer erin komen, om het spannend te houden. Als we dan de nodige hoorns gehad hebben, dan krijgen we een piano solo op virtuoos niveau, waar een deel van de achtergrondmuzikanten plaats maakt, alleen de groove blijft dan, dan komen de hoorns weer erin en dan de trompet solo (speelde Fela trompet?) wederom op virtuoos niveau, aan het einde van de trompet solo gaan de hoorns mee spelen op de achtergrond zoals in water no get enemy gebeurde (alleen niet in de sheet music die ik heb toegevoegd) en werken we naar een climax toe, met alle instrumenten erbij, voordat we resetten"

Het is dus een battle theme; welk gevecht is open. Welke bas uit ronde 4 is ook nog open.

**Voorstel van Claude voor de zaag (wacht op Jordi; basis: `../THEORIE.md`, intro van gevechtsnummers):** A de zaag om de tel verdeeld over saxen (vraag) en trompetten (antwoord); B dezelfde val, met de gaten van zijn baslijn erin; C vraag en antwoord die steeds korter worden. Landing: samen op A, de leidtoon van Bb.

## Bas, ronde 5 (31 dec, wacht op Jordi)
Jordi over ronde 4: "wat betreft de bas denk ik dat een paar noten wat langer gespeeld moeten worden vooral". Welke noten zei hij niet, dus twee versies op basis van ronde 4 nr. 2: 1 drie noten langer (Bb op tel 1, de C na tel 2, de Ab vlak voor tel 1) · 2 alle noten klinken door tot de volgende.

## Bas, ronde 6 (31 dec, wacht op Jordi)
Jordi over ronde 5: "nee je hebt gelijk, het is minder funky nu, ik denk alleen de laatste 2 noten die iets langer moeten? wat doet mijn voiceclip precies?"
**Gemeten lengtes in de voiceclip (mediaan over acht rondjes, in zestienden):** aanloop Bb 0,5 · Db 0,6 · C 0,7 · Ab 0,8 (kort en los, eerste twee het hardst); dan Bb op tel 1 2,8 (lang) · Db 1,6 · C 1,3 (zachter). Ronde 4 had de aanloop dus te lang en die Db vaak te kort.
Clips: 1 precies zoals gehumd (lengtes per rondje en accenten uit de opname, strak op de tel, zonder glijders) · 2 ronde 4 nr. 2 met alleen de laatste twee noten (Db en C na tel 1) iets langer.

## Zaag-intro, ronde 1 (31 dec, wacht op Jordi)
Jordi: "en de zaag intros moet ik idd horen om iets nuttigs te kunnen zeggen"; "al is 13 sec misschien te lang voor het effect"; "probeer ook iets wat past bij de lengte van een firered/leafgreen/emerald intro".
Zaag door saxen (vraag) en trompetten (antwoord), landing op Bb, dan een maat percussie, een maat met gitaren erbij en de groove. Clips: A verdeeld · B met de gaten van zijn bas · C steeds korter · D gaten, dan korter (alle vier 3,9 s zaag, groove op 7,9 s) · E lengte FireRed (zes tellen, 2,95 s; groove op 6,9 s) · F lengte Emerald (vijf tellen, 2,46 s; groove op 6,4 s). Bas = ronde 6 nr. 2, nog niet gekozen.
Maken: `RONDE=zaag python3.11 tools/grounded/fu_afrobeat_proef.py <map>`.

**Waarvoor:** Jordi (31 dec): "grote kans trouwens dat dit een battle theme wordt voor een unique character zit ik me te bedenken". Nog niet besloten; welk personage zei hij niet.

## Bas, ronde 7 (31 dec, wacht op Jordi)
Jordi over ronde 6: "Ja in mn hum is het begin net wat snappier, maar zakt die daarna meer weg. Plus ik hoor de inconsistentie idd". Dus: korte aanloop uit de hum, laatste twee noten langer en niet weggezakt, elk rondje gelijk. 1 strak op de tel · 2 een fractie (20 ms) achter de drums, behalve op tel 1. Zaag-intro's: nog geen oordeel.

## Zaag-intro, ronde 2 (31 dec, wacht op Jordi)
**Lengte gekozen: E (zes tellen, 2,95 s, zoals FireRed).** Jordi: "die zaag zoals firered klinkt wel, alleen de instrumenten zijn nog niet helemaal goed en het huidige idee is net wat te schijtlollig, dat moet serieuzer worden, meer afrobeat"; "E dus". Welk instrument niet goed was zei hij niet.
Drie nieuwe ideeën, alle drie laag, met minder noten, een dreigend F7-akkoord aan het eind en een lage landing op Bb: E1 zaag laag met gaten · E2 saxen zakken onder een vaste trompettoon (truc van FireRed) · E3 donkere mineurakkoorden die per tel een hele toon zakken.
Nieuwe blazersklank: per partij een groepje van drie spelers (trompetten, tenorsaxen, baritonsaxen) uit MuseScore General in plaats van één speler uit FluidR3. Bas = ronde 7 nr. 1, nog niet gekozen. Maken: `RONDE=zaag2`.

**Bas goedgekeurd: ronde 7 nr. 1, strak (Jordi, 31 dec: "bas op de strak is goed").** Speelwijze niet meer wijzigen zonder dat hij erom vraagt. Hij vroeg erbij: "maar 1 ding wat ik hoor is dat de bas telkens heel snel loopt, is dat normaal bij afrobeat?" Twee proefjes (wachten op Jordi, `RONDE=adem`): om het rondje zonder de aanloop van vier noten · dezelfde bas op 112 bpm.

## Zaag-intro, ronde 3: echte blazers (31 dec, wacht op Jordi)
Jordi over ronde 2: "E1 en E3 zouden allebei kunnen maar lastig te zeggen met de instrumenten die nog niet goed klinken"; "het idee is wel echt goed, want ik merk dat ik het vet vind dat meteen daarna de percussie rustig begint". **Dus: de rustige percussie direct na de landing blijft; E2 is afgevallen.**
Noten van E1 en E3 ongewijzigd, nu met echte opnames van saxofoon en trompet (npm `tonejs-instrument-saxophone-wav` en `-trumpet-wav`, samples CC-BY 3.0: **bronvermelding nodig als ze in de game komen**; ze staan niet in de repo). Per idee: een speler per partij · een groepje van twee, feller aangeblazen. De baritonsax is een verlaagde sax-opname: de set gaat niet lager dan Db3.
Maken: `OPNAMES=<map met de uitgepakte pakketten in saxophone/ en trumpet/> RONDE=zaag2`.

**Bas ademt (Jordi, 31 dec):** "ok bas die ademt klinkt logisch, maar hier is de adem net wat te lang?" De stilte was 1 seconde. Twee kortere (wachten op Jordi): alleen de Ab terug (0,7 s) · C en Ab terug (0,5 s).
Jordi (31 dec) over deze twee: "bij beide bas clips is de adempauze nog te lang denk ik"; "ik weet niet of de pauze het antwoord is hoor, maar dat zijn we uiteraard aan het onderzoeken". **De pauze is dus een onderzoek, geen besluit.** Volgende twee: `bas_adem_3` (0,25 s stil, alleen de eerste noot van de aanloop weg) · `bas_adem_4` (geen stilte: de C van het rondje blijft om de maat liggen, de laatste twee noten komen gewoon).

## Zaag-intro, ronde 4: andere samples (31 dec, wacht op Jordi)
Jordi over ronde 3: "E1 werkt beter, maar we moeten echt beter klinkende blazers hebben, denk dat je andere samples nodig hebt". **E1 is gekozen (E3 afgevallen).**
Oorzaak: ronde 3 gebruikte lange tonen; E1 bestaat uit korte stoten. Nu echte staccato-opnames, hard gespeeld, elke noot zo veel mogelijk zijn eigen opname; de lange noot is een aangehouden toon. Drie man (trompet, tenorsax, baritonsax) of zes man (dezelfde partijen dubbel met andere opnames, 11 ms later). Noten ongewijzigd.
Bronnen, alle CC0 (geen bronvermelding verplicht): trompet `sgossner/VSCO-2-CE`, tenorsax `sgossner/VCSL`, baritonsax (Conn uit 1926) `sfzinstruments/karoryfer.bear-sax`. De sets schrijven de toonhoogte een octaaf te laag op. De samples staan niet in de repo.
Maken: `STOTEN=<map met sgossner/ en sfzinstruments/> RONDE=zaag2`.

## Ronde 5 (31 dec, wacht op Jordi)
**Bas.** Jordi: "bas adem 3 is de beste tot nu toe, maar daardoor lijkt die soms uit de maat te lopen? hoe kan dat. Bas aanhouden is niet het probleem." en "misschien is de bas sowieso iets te luid". `bas_adem_4` valt dus af.
Nagemeten: de timing klopt (alle bastonen zetten binnen 0,3 ms gelijk in). Vermoedelijke oorzaak: de weggelaten noot is de grondtoon (Bb) die de aanloop inleidt; zonder die noot begint de aanloop op een andere toon tussen de tellen, en dat om de maat. De percussie is zacht, dus het oor telt met de bas mee. De bas staat nu 3 dB zachter. Drie proeven, alle met 0,25 s stilte: `bas_5a` alle noten blijven, de C stopt eerder · `bas_5b` Bb weg, eens per vier maten · `bas_5c` Bb weg, elke maat gelijk.

**Blazers.** Jordi over de zes man: "eens alleen je hoort niet zo goed dat zes man het los spelen, het is meer gewoon een iets hardere toon, hoe zouden we dat kunnen creëren dat het net klinkt alsof het een echte band is".
Oorzaak in ronde 4: de tweede tenorsax speelde dezelfde opname als de eerste, het verschil in timing was altijd 11 ms, en iedereen speelde dezelfde noten. Nu zes spelers: twee trompetten, altsax (Karoryfer Weresax, CC0), twee tenorsaxen, baritonsax. Ieder een noot tegelijk, eigen opname, eigen stemming, timing, nootlengte, aanglijden en plek, samen in een kleine ruimte. `zelfde_noten` = E1 ongewijzigd · `eigen_partijen` = zelfde melodie, met mineurakkoorden eronder (nieuw toegevoegde noten).
In de ROM: zes losse spelers kost te veel kanalen; dan de stoten van de hele groep vooraf samen opnemen als een sample.
Maken: `STOTEN=<map> RONDE=zaag2band` en `RONDE=adem5`.

## Bas gekozen, climax in de intro (31 dec)
**Bas: `bas_5a` (Jordi: "En qua bas ja 5a").** Alle noten van de strakke bas, maar om de maat stopt de lange C na 2 in plaats van 3 zestienden; volume 0,32 (3 dB zachter dan eerst). Goedgekeurd: niet meer wijzigen.

**Blazers.** Jordi over ronde 5: "Nee hoor met de blazers niet voldoende verschil, misschien dat we de laatste paar noten net ietsje harder en langer kunnen dken als climax van kijk nu begint de fight". Ronde 6 (wacht op Jordi), beide met de eigen partijen en bas 5a; de laatste noten langer, harder en scherper: `climax_1` intro even lang · `climax_2` het slotakkoord houdt een tel langer aan (intro 0,5 s langer).
Maken: `STOTEN=<map> RONDE=zaag2bandclimax`.

**Ronde 6 afgekeurd (31 dec).** Jordi: "wacht de blaaspartij klopt niet meer? is nu de chaotsiche, ik dacht dat ik met een andere akkoord was gegaan". Fout van Claude: de climax stond onder `eigen_partijen` (met toegevoegde noten), terwijl Jordi E1 koos. **De noten van E1 zijn de keuze; `eigen_partijen` is afgevallen.** Ronde 6b (wacht op Jordi): dezelfde twee climaxen met alleen de noten van E1 (`zaag6b_*`).

**Gelijk spelen (31 dec).** Jordi: "ja helaas klinkt het niet goed om ze niet in sync te laten spelen". De losse timing, nootlengte en het aanglijden zijn eruit; iedereen speelt exact gelijk. Ronde 6c (`zaag6c_*`, wacht op Jordi) = noten van E1, gelijk gespeeld, met de twee climaxen.

**Ronde 6d (31 dec, wacht op Jordi).** Jordi over 6c: "bij de tel langer doe je het weer fout", "de spelers blijven in sync". Gemeten oorzaak, in de lange noten van beide climaxen: trompetten zwollen pas in 0,3 s aan terwijl de saxen meteen vol begonnen, trompetten 22 cent te hoog, en beide trompetten op dezelfde opname. Nu hebben alle zes spelers hetzelfde verloop (verschil hooguit 0,5 dB), gestemd op de aangehouden toon (binnen 5 cent na de aanzet). `zaag6d_*`.

**Ronde 6f (31 dec, wacht op Jordi).** Jordi over 6d: "nee, want de tel langer wordt de noot opnieuw gespeeld ipv langer vast gehouden"; "ja geowon puur zoals het al was, alleen dan iets langer aanhouden zoals een climax betamat". Claude had ook de korte slotnoten en de klap langer gemaakt; dat is terug. `zaag6f_E1_slotnoot_tel_langer`: ritme van E1 exact, alleen de laatste slotnoot een tel langer, daarna de korte klap · `zaag6f_E1_een_aanslag_tel_langer`: het slotakkoord een keer aangeslagen en vastgehouden tot de klap.

**Ronde 6g (31 dec, wacht op Jordi).** Jordi over 6f: "allebei niet, de eerste klopt bijna, maar speelt weer dezelfde noot opnieuw". Niet zeker welke herhaling hij bedoelt, dus twee versies van de eerste: `A` zonder het tikje vlak voor de lange noot · `B` zonder de klap na de lange noot (de percussie begint zodra het akkoord stopt).

**Ronde 6h (31 dec, wacht op Jordi).** Jordi: "zeg ik het verkeerd of?", "hij moet ook maar heel kort langer". De hele tel extra (6 t/m 6g) was dus te veel. `zaag6h`: E1 exact op zijn plek, alleen de allerlaatste noot 0,32 s in plaats van 0,18 s, slot iets harder. 6g is niet aan hem voorgelegd (achterhaald door dit bericht).

## Intro goedgekeurd (31 dec)
**`zaag6h` is de intro (Jordi: "juist en dat is precies wat ik zocht, uitstekend").** Goedgekeurd: noten, blazersklank (zes spelers, precies gelijk), climax, laatste noot en de rustige percussie erna niet meer wijzigen. Maken: `STOTEN=<map> RONDE=zaag2bandclimax`.

**Achteraf gevonden:** in alle clips van ronde 5 en 6 speelden onder de zes spelers nog een tenor- en baritonsax uit ronde 4 mee. In `zaag6h` vallen ze samen met de rest en horen ze dus bij de goedgekeurde klank. In de versies met een tel langer schoven ze een tel op en speelden ze de noten opnieuw: dat was de herhaling die Jordi hoorde ("speelt weer dezelfde noot opnieuw"). Hij had gelijk.

## Solo's (31 dec)
Jordi: "de solos gaat me niet lukken want ik merk dat ik water no get enemy aan het nadoen ben"; "nja de solo's moeten juist afwijken he"; "daarvoor zijn het solo's". Claude schrijft ze dus zelf: eigen lijnen die echt afwijken van de hoorns, en niets uit bestaande nummers.

## Opbouw, deel 1 (31 dec, wacht op Jordi)
Goedgekeurde intro, een maat percussie, een maat met gitaren erbij, vanaf 6,9 s de volle groove met bas 5a, vier maten later de hoorns. Alle tien hoornzinnen van Jordi in zijn volgorde: vraag door de saxen, antwoord door de trompetten met de tenoren eronder; tussen zin 4 en 5 ruim twee maten stil, tussen zin 8 en 9 ruim een maat. Maken: `STOTEN=<map> RONDE=zaag2bandopbouw`.

**Oordeel deel 1 (31 dec).** Jordi: "er gaat heel veel goed, alleen de stiltes zitten een beetje op gekke plekken", "als in de momenten dat de hoorns niet spelen". Zijn zinnen lopen in vakken van twee maten; de tweede stilte duurde een maat extra, waardoor zin 9 en 10 een maat uit dat ritme vielen. Nu is elke stilte precies een leeg vak (twee maten). Drie verdelingen, wachten op Jordi: `1A` na zin 4 en 8 · `1B` alleen na zin 8 · `1C` na zin 2 en 8. Niet na zin 6: die eindigt met een aanloopje naar zin 7.

**Gekozen: `1B` (Jordi, 31 dec: "ik zie 1b het meest zitten voor een battle theme, bij een langer nummer hadden A of C ook gewerkt").** Deel 1 ligt vast: hoorns acht zinnen achter elkaar, twee maten stil, zin 9 en 10.

## Pianosolo, ronde 1 (31 dec, wacht op Jordi)
Acht maten na deel 1 (`1B`). De gitaren en hoorns maken plaats, percussie en bas 5a blijven; bij het slotakkoord komen de gitaren terug. Eigen lijnen, geen hoornzinnen en niets uit bestaande nummers; geen vaste octaafpatronen naast de tel, want dat klinkt latin. `piano_1` een klein ritme dat groeit, daarna groepjes van drie door de maat · `piano_2` lange snelle lopen met versnellingen · `piano_3` bluesy dubbele grepen, herhaalde tonen, rollende octaven als climax. Noten: `tools/grounded/fu_afrobeat_solos.py`. Klank: staande piano uit VSCO-2-CE (CC0, "Keys/Upright Piano", dyn3).
Maken: `STOTEN=<map> RONDE=zaag2bandopbouwpiano`.

**Ruimte in de ROM (schatting van 31 dec, nog niet gebouwd).** Piano: ±8 opnames van ±1 s = 100 tot 170 KB (13 of 21 kHz). Blazers: ±200 KB als de hele groep per toon als één sample wordt opgenomen (vraag, antwoord en het intro-slot, elk kort en lang). Samen ±300 tot 400 KB van de muziekpot van 4 MB. De piano is een losse klank en dus in andere nummers te hergebruiken zonder extra samplekosten. Krapste punt is niet de ruimte maar het aantal tonen tegelijk (12): in de solo ±5 voor de piano, plus bas en percussie.

**Pianosolo gekozen: `piano_1_ritme_dat_groeit`** (Jordi, 31 dec: "alle 3 de pianos tof, maar de eerste is het meeste afrobeat"). Goedgekeurd, niet meer wijzigen. 2 en 3 zijn ook goed bevonden en blijven bewaard in `fu_afrobeat_solos.py`.

## Trompetsolo, ronde 1 (31 dec, wacht op Jordi)
Volgorde na de pianosolo: hoorns terug met zin 1 t/m 4, dan acht maten trompet; vanaf maat 5 spelen de saxen zin 1 en 3 van Jordi zacht mee ("aan het einde van de trompet solo gaan de hoorns mee spelen op de achtergrond"). De clips beginnen bij zin 4. `trompet_1` korte roepen die groeien · `trompet_2` snelle lopen · `trompet_3` gesprek: korte zinnen waarop de band met stoten antwoordt (die stoten zijn van Claude). Klank: dezelfde trompet als in de blazers (VSCO-2-CE, CC0), lange tonen met vibrato.
Maken: `STOTEN=<map> RONDE=zaag2bandopbouwtrompet`. Daarna nog: climax met alles, reset.

**Trompetsolo, ronde 2 (31 dec, wacht op Jordi).** Jordi: "de trompet klinkt nog niet krachtig genoeg". Zelfde noten, andere klank (`trompet2_*`): aanzet van de harde stoot, daarna de hardst geblazen lange toon (ronde 1 gebruikte een half zo hard geblazen opname), feller boven 1 kHz, noten die doorlopen tot de volgende, vibrato op lange tonen; 4 tot 5 dB sterker tegenover de band. Welke van de drie solo's zei hij nog niet.

**Trompetsolo, ronde 3 (31 dec, wacht op Jordi).** Over ronde 2: "nu is de trompet weer net iets too much", "beetje overload". Oorzaak: de toon was platgedrukt door verzadiging (piek tegenover gemiddelde 2 tot 3, normaal 3,5 tot 5). `trompet3_*`: geen verzadiging meer, half zoveel extra felheid, sterkte tussen ronde 1 en 2; aanzet, volle toon en doorlopende noten gebleven.

**Trompetsolo gekozen: `trompet3_1_roepen_en_groeien`** (Jordi, 31 dec: "1"). Goedgekeurd, niet meer wijzigen.

## Het hele nummer, ronde 1 (31 dec, wacht op Jordi)
Eén ronde duurt 1:58 (60 maten). Tijden in de clip: 0:00 intro `zaag6h` · 0:03 percussie, gitaren, groove · deel 1 `1B` · 0:56 pianosolo 1 · 1:14 hoorns terug (zin 1 t/m 4) · 1:30 trompetsolo 1 · 1:45 climax · 2:01 reset: vanaf de rustige percussie opnieuw, daarna uitfaden (alleen in de clip).
Nieuw en nog niet goedgekeurd is alleen de climax (Claude): alle blazers met zin 5 t/m 8 van Jordi in octaven, trompet en piano in de gaten daartussen, gitaren, extra shekere en open hi-hat; hij eindigt op het slotakkoord en de klap van de intro. Gecontroleerd: deel 1 gelijk aan `1B` (verschil −78 dB), reset dezelfde noten als het begin, geen halve-toonsbotsingen in de climax, climax het hardste deel.
Maken: `STOTEN=<map> RONDE=zaag2bandopbouwheel`.

**Oordeel van Jordi over het hele nummer (31 dec):** "tof hoor, is het geluid volledig helder? dan is die goed". Opbouw en climax blijven dus zoals ze zijn. Nagemeten op de proefclip: nergens tegen de grens (mix 0,80, mp3 0,83), de begrenzer op de blazers vervormt in de climax minder (−17 dB) dan in de goedgekeurde intro (−14 dB) en daarbuiten vrijwel niets (−28 dB of minder). Dit zegt nog niets over de GBA: die mengt in 8 bit en voegt zelf wat ruis toe (`tools/grounded/MUZIEK.md`), het meest hoorbaar in de rustige percussie. Helderheid opnieuw beoordelen met een opname uit de ROM.

## In de ROM (31 dec, klank wacht op Jordi)
Jordi: "Zet om naar de GBA", "en test of er niks wegvalt". `MUS_FU_AFRO` (661), in de jukebox als "Battle! Afrobeat" (werknaam); aan geen gevecht gekoppeld, want het personage is nog open. De noten komen rechtstreeks uit de goedgekeurde clip (`tools/grounded/fu_afro.py`).
- **Blazers:** elke stoot van de hele groep is één klank, met alle spelers, begrenzer en ruimte erin. Alle partijen samen bestaan uit maar 9 akkoordvormen. De 11 hardste stoten spelen op twee kanalen tegelijk, zodat het nummer even hard kan als Bleb Florp en Klunp. Hun plek links/rechts is per groep, niet meer per speler.
- **Getest in de emulator** (`fu_afro_check.py`, eerste keer plus het begin van de herhaling): 3846 noten gecontroleerd, 0 niet gespeeld, 0 afgekapt, hooguit 10 van de 12 kanalen (2 vrij voor aanvallen en cries), 0 keer overlopen, piek 112 van 127.
- **Wel korter:** ±200 uitklinkende staarten (trommels, galm), en op 17 momenten in de climax een piano-, bas-, gitaar- of trompetnoot zelf iets korter (nooit minder dan de helft).
- **Klank tegenover de clip**, gemeten per deel: sterkte per deel binnen ±0,6 dB van elkaar; het hoog is vooraf 2 dB opgehaald omdat de GBA dat doffer afspeelt. Het tempo is 0,45% lager, zoals bij elk nummer op de GBA.
- **Ruimte:** nieuwe klanken 605 KB (blazers 437, piano 93, solotrompet 68, rest 7), meer dan de eerder geschatte 300 tot 400. De piano en de solotrompet zijn los te hergebruiken.
- Open: personage en koppeling in `GetBattleBGM`, definitieve naam, jukebox-app verversen.
Maken: `STOTEN=<map met de CC0-samples> python3.11 tools/grounded/fu_afro.py <map afrobeat_battle_theme> <werkmap>`, dan `make`.
