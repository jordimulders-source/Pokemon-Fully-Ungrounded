# Zit er een patroon in de afgekeurde melodieën? (25 dec, onderzoek op verzoek van Jordi)

Vraag van Jordi: vergelijk Bleb Florp v4 versie 6 vanaf 0:51 ("1 instrument wil heel dominant de melodie gaan bepalen, vanaf 51 sec [...] is dat een
specifieke toonladder oid, dat is eentje die eigenlijk continu gebeurt als je muziek maakt, welk genre dan ook") "met allerlein afgekeurde versies waarin ik klaag
over dat een instrument teveel de melodie wil bepalen en kijk of daar een patroon in zit".

## Wat het wél is, volgens Jordi (25 dec, na het luisteren naar de loopjes)
"Dit is het wel, maar misschien is het nog meer dan dat, sick blik theme heeft het niet zo. Het is denk ik niet zo zeer de noten wat het probleem is, maar **1 instrument dat met weinig
begeleiding heel veel noten achter elkaar speelt en op en neer gaat**"; "**Het is dus een patroon wat Claude doet als die muziek maakt zonder sturing**".

| Nummer | Jordi | pauzes van de leider per minuut | langste stuk zonder pauze |
|---|---|---|---|
| Zygarde (= algemeen legendary-thema) | "heeft het echt heel erg", "meteen het hele nummer", "dat nummer heb ik amper gestuurd op"; "nu ik dit weet zou ik dat nummer niet meer goed kunnen vinden" | **0** | **211 noten, 66 s** |
| Landorus / Tornadus | "ook zo" | 2 / 3 | 62 noten, 29 s / 69 noten, 16 s |
| Ho-Oh | "heeft het ook" | 3 | 65 noten, 26 s |
| Zarude | "zelfde issue, terwijl dat voor de rest echt een goed nummer is" | 8 | 62 noten, 11 s |
| Genesect | "heeft het ook" | 16 | 65 noten, 20 s |
| Jirachi | "ook heel erg, maar daar werkt het ook wel ok" | 2 | 135 noten, 36 s |
| Mewtwo | "misschien ook", "de enige waar het echt goed werkt", past bij de sfeer | 6 | 73 noten, 19 s |
| Lugia | "ook een beetje, maar daar zijn er pauzes en meer begeleiding" | 3 | 48 noten, 23 s |
| SickBlik | "heeft het niet zo" | 14 | 46 noten, 10 s |

**Klopt met de meting:** Zygarde speelt als enige door Jordi genoemde nummer nooit een pauze, SickBlik zit het minst in lange stukken (28% van de tijd, Zygarde 92%), en Lugia heeft een van de kortste reeksen. Over alles wat Jordi stoorde (13) tegenover wat werkt of goedgekeurd is (16):
in willekeurige paren heeft het storende nummer in 70% minder pauzes, in 75% meer lange stukken en in 74% meer kleine stapjes (50% = geen verschil). Dat is beter dan alle eerdere kenmerken, maar geen scheidslijn.

**Klopt niet of is niet te meten:**
- Genesect heeft genoeg pauzes en valt dus buiten de meting; bij Lugia zijn het er weinig.
- "Weinig begeleiding" was uit de noten niet te zien; op het geluid zelf wel, zie hieronder.
- Lang doorspelen is op zichzelf niet fout: Realm Trio P ("perfect") en veel Emerald-nummers doen het ook. Emerald gebruikt wel minder kleine stapjes (63% tegen 70-82%).
- **Sturing:** bij de 14 Ungrounded-nummers gaan meer versies samen met meer pauzes (rangcorrelatie 0,59), maar dat hangt op Genesect: v3 is daar weer vanaf v1 gebouwd, en telt hij als v1, dan blijft er 0,28 over (kan toeval zijn). In Fully Ungrounded
  werden de stapjes groter van eerste poging naar goedgekeurd bij Trainer, Mamallpa en Realm Trio; bij Gang wisselend. Het past dus bij wat Jordi zegt, maar bewijst het niet.

Meten: `zin_check.py <song>` toont nu ook de pauzes en het langste stuk van de leider.

## Klopt het? Gemeten op het geluid zelf (25 dec)
Jordi: "het is gewoon 1 instrument die heel dominant heel veel wil doen, waardoor er een chiptune effect ontstaat denk ik, maar dat heb je nog steeds niet kunnen bewijzen of dit wel of niet klopt".
Daarom speelt `tools/grounded/dominant_check.py` elk nummer na met de echte samples, volumes en uitklinktijden, elke partij los (tegen tien echte opnames gecontroleerd: klankbalans meestal binnen 1-2 dB).
**Dominant en druk** = één geluid is minstens 3 dB harder dan alle andere melodische partijen samen, én speelt minstens 2 noten per seconde.

| Groep | deel van de tijd dominant en druk |
|---|---|
| klachten van Jordi in Fully Ungrounded (22) | 56% |
| storend in Ungrounded (6) | 38% |
| goedgekeurd in Fully Ungrounded (12) | 38% |
| Emerald/FireRed (39) | 30% |

- **Klachten tegen goedgekeurd of "werkt wel":** in 68% van de paren is de klacht dominanter (50% = geen verschil), p = 0,045. Zwak, maar in Fully Ungrounded en Ungrounded dezelfde kant op.
- **Zelfde nummer, afgekeurd tegen goedgekeurd: 16 van de 19 afgekeurde versies zijn dominanter.** Trainer 6 van 6 (29-87% -> 20%), Realm Trio 7 van 8 (12-100% -> 37%), Mamallpa v3 54% -> v4 24%, Bleb 6 100% -> 55-62%,
  Gang 1 van 2, bossa 0 van 1.
- **"1 instrument" is vaak een blok:** in Zygarde spelen trompet, hoorn en blokgolf dezelfde lijn, in Tornadus trompet en strijkers. Los geteld is er geen verschil met goede nummers; als één geluid geteld wel.
  Daarom hielp verdubbelen nooit.
- **Klopt niet bij:** Landorus (3%), Ho-Oh (18%), Trio K (13%), Gang op dembow v1 (9%), bossa v1 (0%): daar is iets anders aan de hand. Andersom zijn Altiplano (76%) en Keccles (63%) heel dominant en toch goed.
- **Eerlijk over de methode:** dit is de derde telwijze (eerst per instrument: geen verschil; daarna gelijk ritme samen; daarna ook verdeelde lijnen samen). De p-waarde is dus te gunstig. Alle uitkomsten zijn hier vermeld.
- **Het chiptune-effect zelf is nog niet bewezen:** dat hoort een meting niet. Daarvoor ligt `blindtest/` klaar.

## Uitslag blindtest (25 dec): weghalen maakt het kaler
In Zygarde en Realm Trio C vond Jordi het **origineel het minst kaal**; zachter, met pauzes en zonder verdubbeling waren allemaal kaler (`blindtest/README.md`). Dus:
- De verklaring "de dominante of verdubbelde lijn maakt het kaal" klopt niet. Verdubbeling geeft juist volheid: zonder was Zygarde "al helemaal" kaal.
- Pauzes in de leidende lijn helpen alleen als een andere partij ze vult. Het eerdere regelvoorstel ("echte pauzes voor de leider") vervalt in die vorm.
- Wat overblijft is Jordi's eigen punt: er moet meer náást de melodie gebeuren. Dat is nog niet getest met een versie waar lijnen bij komen.
- Los hiervan: "de typische doom gitaar die me niet bevalt in zon nummer" (Realm Trio C, hoorbaar zodra de melodie zachter staat).

## Het grote punt volgens Jordi: het klinkt kaal (25 dec)
Over de uitleg dat trompet, hoorn en blokgolf in Zygarde dezelfde lijn spelen: "**Dit is het grote issue denk ik, daardoor klinkt het nummer kaal. Ik houd ervan als een sound rijker is, dus een bas die niet
per se hetzelfde doet als een gitaar bijvoorbeeld. Ik luister bijv ook niet vaak naar akoestische muziek**".

Nagemeten per 4 seconden (partijen binnen 12 dB van de sterkste; zelfde ritme = één lijn):

| | hoorbare partijen | verschillende lijnen | partijen per lijn | bas met eigen ritme | bas hoorbaar |
|---|---|---|---|---|---|
| klachten Fully Ungrounded (22) | 4,3 | 3,0 | 1,6 | 41% | 64% |
| goedgekeurd Fully Ungrounded (12) | 4,2 | 3,0 | 1,6 | 41% | 69% |
| Emerald/FireRed (39) | **5,5** | **3,6** | 1,7 | 49% | **89%** |

- **Kaal klopt:** onze nummers hebben minder hoorbare partijen en minder verschillende lijnen dan Emerald, en de bas valt vaker weg. Dat geldt ook voor de goedgekeurde.
- **De bas klopt ook, binnen hetzelfde nummer:** bij 16 van de 19 afgekeurde versies had de bas minder een eigen ritme dan in de goedgekeurde versie (Trainer 28-66% -> 72%, Mamallpa v3 21% -> v4 46%). Tussen
  verschillende nummers is er geen verschil. Er zijn zes kenmerken bekeken, dus dit kan deels toeval zijn.
- **Verdubbelen op zich is niet fout (correctie):** Emerald verdubbelt evenveel (1,7 partijen per lijn). Het verschil is dat daar meer ándere lijnen naast staan. Bij Zygarde zelf zijn het 3,8 lijnen, evenveel als
  Emerald gemiddeld: dat nummer is dus niet kaal in aantal lijnen, wel is één lijn er 44% van de tijd de baas.

## Conclusie (bijgewerkt nadat Jordi vroeg om de eigen, goedgekeurde nummers uit Ungrounded mee te nemen)
1. **Er is een vaste gewoonte:** een melodie gaat vanaf de grondtoon in stapjes omhoog en meteen terug. Die vorm zit in klachten én in goedgekeurde nummers, ook in Ungrounded
   (Tornadus/Thundurus/Landorus, Zarude, SickBlik). De melodie zelf is dus niet de oorzaak van de klacht.
2. **De reeks 1-b3-4-5-4-b3 (E G A B A G) is iets van Fully Ungrounded, niet van alles wat Claude schrijft:** 33 van onze 60 versies hier, 0 van 13 in Ungrounded, 2 van 39 originele.
   Waarschijnlijk komt dat door de Andesrichting (mineur-pentatonisch).
3. **Vervallen:** "een zinnetje dat thuiskomt zonder andere eigen melodie hoort vaker bij een klacht". Met Ungrounded erbij: 9 van 22 klachten en 7 van 25 goedgekeurde. Dat verschil kan toeval zijn.
4. **Sterkste bewijs blijft Mamallpa:** de leidende melodie van v3 ("de fluit draagt de hele melodie") zit noot voor noot in v4 ("echt zoveel beter"); alleen de verdeling veranderde.
5. **Het is geen toonladder:** klacht en goedgekeurd gebruiken hier dezelfde ladders, even vaak.
6. **Uit de noten alleen is dus niet te voorspellen wanneer Jordi deze klacht heeft.** Jordi bevestigde de loopjes 01-07 ("Dit is het wel"), maar zie zijn betere omschrijving hierboven.

De tabellen hieronder zijn van vóór die aanvulling (goedgekeurd = de 12 van Fully Ungrounded), behalve waar Ungrounded genoemd wordt.

## Ungrounded: 13 eigen nummers waarvan vastligt dat Jordi ze goedkeurde
| Nummer | zinnetje | leider | vorm omhoog en terug |
|---|---|---|---|
| Tornadus / Landorus / Thundurus (één thema) | 66 / 50 / 28% | 40 / 33 / 29% | ja: 1 2 b3 5 4 b3 2 1 |
| Zarude | 50% | 37% | ja: 1 b3 5 4 b3 2 ... 1 |
| SickBlik | 41% | 47% | ja, met de b5 erin |
| Mewtwo ("super vet") | 50% | 24% | nee, wel thuis na vier maten |
| Jirachi, Ultra Beast, Zacian ("prima") | 15 / 10 / 10% | 36 / 36 / 37% | nee |
| Shaymin | 0% | 36% | één keer, niet vanaf de grondtoon |
| Magikarp, Lugia, generiek legendary-thema | 0% | 58 / 34 / 35% | nee |

Niet meegenomen: nabouw en bewerkingen (Tapu, Wally, de Beasts, Rayquaza, Regigigas, Ashfrost, gym- en klasse-remixes, Zinnia, Ghetsis, Dave, Mew), en eigen nummers zonder duidelijk akkoord
(Ho-Oh "niet perfect maar voldoende", Darkrai "80%", Victini, Genesect, Heatran, Mitch, Burglar, Route 119). Keccles stond al bij de goedgekeurde.

## De klachten (letterlijk) en wat er gemeten is
"Zinnetje" = deel van de zinnen van 4 maten dat thuiskomt (eindtoon = begintoon) of een boog maakt (omhoog in stapjes en terug), zonder andere partij met een eigen melodie.
"Leider" = zijn deel van de kracht (volume x duur) van alles behalve bas en slagwerk. "Roep" = hoe vaak 1-b3-4-5-4-b3 voorkomt, in alle partijen samen.

| Nummer | Datum | Jordi | zinnetje | leider | roep |
|---|---|---|---|---|---|
| Bleb Florp v4 versie 6, 0:51-1:15 | 25 dec | "1 instrument wil heel dominant de melodie gaan bepalen, vanaf 51 sec" | 100% | 66% | 0 |
| Realm Trio v2 | 18 dec | "de melodie laten bepalen door 1 enkel instrument" | 66% | 33% | 2 |
| Realm Trio v3 | 18 dec | "ik vind nog steeds dat 1 toon teveel de melodie bepaalt" | 66% | 35% | 2 |
| Realm Trio v4 | 18 dec | "gewoon 1 toon met wat instrumentatie erachter, dus nog keihard chiptune" | 66% | 30% | 8 |
| Realm Trio L, rond 0:29 | 22 dec | "rond 29 sec wil de fluit denk ik weer iets teveel de melodie dragen" | 50% | 32% | 10 (hele nummer) |
| Battle! Gang v2 | 22 dec | "nu doe je het weer 1 synth de hele melodie laten spelen" | 50% | 53% | 1 |
| Wild gevecht | 22 dec | "wild battle ook weer dat fluitje" | 40% | 45% | 4 |
| Samba | 22 dec | "1 fluitje het hele nummer bepaalt" | 28% | 49% | 0 |
| Reggaeton (bende) | 22 dec | "reggaeton zelfde" | 0% | 47% | 0 |
| Realm Trio A / B / C | 22 dec | "Wederom is het 1 toon die de algemene melodie drijft" | 11 / 30 / 22% | 33 / 28 / 31% | 2 / 5 / 0 |
| Realm Trio K | 22 dec | "nu wil de elektrische gitaar weer veel te veel doen"; "geen instrument dat heel het nummer wil dragen" | 16% | 30% | 6 |
| Battle! Trainer ronde 1 (A, B, C) | 18 dec | "1 toon vrijwel de hele melodie bepaalt" | 0% | 47-60% | 0 |
| Battle! Trainer ronde 2 | 18 dec | "1 toon die de hele melodie bepaalt en continu aanwezig is" | 12% | 40% | 0 |
| Battle! Trainer ronde 3 | 18 dec | "de hoorn bepaalt de hele melodie en gaat van begin tot eind niet weg" | 0% | 36% | 0 |
| Battle! Trainer ronde 4 | 19 dec | "elke keer dezelfde instrument die veel te lang dezelfde melodie aanhoudt" | 10% | 40% | 0 |
| Battle! Mamallpa v3 | 18 dec | "de fluit draagt de hele melodie" | 0% | 43% | 9 |
| Battle! Gang op dembow v1 | 22 dec | "een fluit toon die weer teveel wil doen" | 0% | 47% | 0 |
| Bossa nova-dorp v1, vanaf 0:36 | 22 dec | "vanaf 36 sec is er ook weer een toon die teveel melodie wil spelen" | 0% | 40% | 0 |

**Goedgekeurd (12):** Altiplano v4, Keccles, Mamallpa v4 en v20, Realm Trio P, Trainer ronde 15, Gang v9, bossa nova-dorp v2, dorp in de nacht (`MUS_FU_RAINFOREST`) en
Bleb Florp v4 versie 1, 2 en 3. Gemiddeld 10% zinnetje, leider 38%; de hoogste is Mamallpa v4 met 37% zinnetje.

## Vergelijking met de controlegroep
Gemiddelden per nummerfamilie (alle Realm Trio-versies samen tellen dus als een), omdat versies van hetzelfde nummer op elkaar lijken.

| Kenmerk | klacht | goedgekeurd | origineel | oordeel |
|---|---|---|---|---|
| zin begint op de grondtoon | 51% | 39% | 25% | gewoonte van Claude, geen verschil met goedgekeurd |
| zin begint én eindigt op de grondtoon | 23% | 1% | 2% | vaker bij klachten (10 van 22 versies; ook in 4 van 12 goedgekeurde) |
| boog vanaf de grondtoon en terug | 26% | 8% | 2% | vaker bij klachten, deels door Bleb 6 zelf |
| begint precies 1-2-b3-1 (of 1-2-3-1) | 14% | <1% | <1% | klachten: alleen Bleb 6; verder een enkele zin in Bleb v4 1-3 en in één origineel nummer |
| zakt via b7 naar 5 | 49% | 34% | 22% | komt overal voor |
| tweede helft in het ritme van de eerste (vraag en antwoord) | 69% | 66% | 52% | geen verschil met goedgekeurd |
| later een octaaf hoger herhaald | 4 van 22 | 2 van 12 | 3 van 39 | geen patroon |
| kleine stapjes in plaats van sprongen | 57% | 51% | 60% | geen verschil |
| noten per maat van de leider | 4,7 | 4,4 | 6,2 | geen verschil met goedgekeurd |
| deel van de noten op de tel | 64% | 59% | 50% | geen duidelijk verschil |
| hetzelfde instrument achter elkaar voorop | 15 maten | 15 maten | 11 maten | geen verschil |
| deel van de kracht bij de leider | 47% | 37% | 35% | vaker hoog bij klachten, maar zie hieronder |
| noten binnen mineur-pentatonisch | 70% | 68% | 54% | geen verschil met goedgekeurd |
| nummer staat in mineur | 77% | 78% | 21% | wij schrijven veel vaker mineur |

- **Aandeel van de leider:** in 5 van de 6 nummers met zowel een klacht- als een goedgekeurde versie lag het bij de klacht hoger. Toch voorspelt het niets: een grens die op de andere
  families is gekozen, herkent maar 7 van de 22 klachten en 9 van de 12 goedgekeurde (met "hoogste stem" als leider: 14 van 22, maar dan 4 van 12). De Realm Trio-versies zitten met 28-35% op het gemiddelde van Emerald en werden toch afgekeurd.
- **Precies op de plekken die Jordi noemde** (bossa v1 0:36, Trio L 0:29, Bleb 6 0:51) heeft geen enkele andere partij een eigen melodie; in de rest van die nummers wel (0,5, 0,8 en
  0,2 per zin). Het gaat om maar acht zinnen, dus een aanwijzing, geen bewijs.
- **Zelfde noten, ander oordeel:** Mamallpa v3 en v4 (hele melodie gelijk; de fluit leidde alles, daarna hoorn + strijkers, fluit, koor en charango om de beurt). Realm Trio K en P
  openen op 0:12 met dezelfde zin E G A B A G E: K op één gitaar, P op de panfluiten met strijkers erbij.
- **Ook tussenversies die om iets anders afvielen** (26, o.a. Trio D-J en M-O, Trainer 5, 6, 12 en 13) hebben de roep (15 van 26) en een even sterke leider (45%). Het kenmerk
  hoort dus bij hoe wij schrijven, niet bij deze ene klacht.

## Controlescript: `tools/grounded/zin_check.py`
`python3.11 tools/grounded/zin_check.py <song>` toont per 4 maten de leider, zijn aandeel, thuis/boog en de andere eigen lijnen; `--toets` herhaalt de meting op alle groepen
(haalt de oude versies uit git; is de geschiedenis niet compleet, haal die eerst op).

| alarm bij zinnetje in minstens | klachten gevonden | goedgekeurd, toch alarm | Ungrounded, toch alarm | origineel, toch alarm |
|---|---|---|---|---|
| 15% van de zinnen | 11 van 22 | 2 van 12 | 7 van 13 | 3 van 39 |
| **25%** | **9 van 22** | **1 van 12** (Mamallpa v4) | **6 van 13** | **0 van 39** |
| 40% | 7 van 22 | 0 van 12 | 5 van 13 | 0 van 39 |

Het is dus **geen keuring**: het mist bij 25% nog 13 van de 22 klachten en slaat bij bijna de helft van de goede Ungrounded-nummers onterecht alarm. Alleen gebruiken om te zien wat de leider doet. De grens is bovendien gekozen op dezelfde
nummers waarop hij getoetst is, dus bij nieuwe nummers zal hij het eerder slechter doen dan beter.

## Hoe zeker is dit?
- **Gemeten:** alle noten hierboven, uit de MIDI van precies die versie (git) of uit de generator (Bleb 2, 3 en 6). 22 klachtversies uit 7 nummerfamilies, 12 goedgekeurde uit 9 en 39
  originele nummers.
- **Aangenomen:** wie de leider is (sterkste partij boven C4 per 4 maten; steekproeven met de hand nagekeken en ook met "hoogste stem" doorgerekend) en waar een zin begint (elke 4 maten vanaf het
  begin van de lus). Met zinnen van 2 maten verdwijnt het verschil in thuiskomen; dat past bij "na vier maten thuis", maar maakt het ook kwetsbaar.
- **Grondtoon:** eigen nummers uit de documentatie en de generator; bij Emerald alleen de 28 nummers waar toonsoortprofiel en bas overeenkwamen. De automatische schatting zat er bij eigen
  nummers een paar keer naast (Trainer r1 C, bossa, dorp in de nacht). De roep, thuis en boog zijn zonder grondtoon gemeten.
- **Toeval:** er zijn ruim dertig kenmerken bekeken op weinig nummers. Het verschil in thuiskomen en aandeel van de leider kan deels toeval zijn; dat de roep van ons is en niet van
  Emerald niet. Wel hebben we vaak om Andesmuziek gevraagd, en die is van zichzelf mineur-pentatonisch: dat verklaart een deel van de roep.
- **Onderschat:** het script mist een deel van de tweede melodieën (ook in Emerald). Vergelijk dus alleen groepen, niet losse percentages.
- **Niet te meten uit noten:** de klank ("een wiebelende gitaar die geen gitaar is") en hoe hard een sample echt klinkt.
- **Niet meegeteld:** Realm Trio v5 (de band is daar een geluidsopname, geen noten, en over v5 is geen letterlijke klacht op dit punt gevonden); de titelcumbia (melodie van het originele
  titelthema, niet van ons); de algemene opmerking van 23 okt "niet elk nummer moet een fluitje de melodie laten spelen" (over dezelfde vijf schetsen). In de documenten van
  Ungrounded is deze klacht bij zoeken op trefwoorden niet gevonden; wat er het dichtst bij komt ging over een storend geluid (sneeuwnummer: "instrument vanaf 7 sec, dominant, heel
  irritant", dat waren de sleebellen; Magikarp: "het eerste dominante deuntje te hoog") en telt dus niet mee.

## Na de proefclip (26 dec)
Jordi over Zygarde met een eigen bas en een tweede melodie: "het is al iets beter, maar het deuntje blijft geowon irritant", "omdat die gewoon te bezig is". Begeleiding toevoegen is dus niet genoeg; het aantal noten van het deuntje zelf telt ook. Ronde 2 (`rijkerproef/README.md`) test minder noten en een octaaf lager.
