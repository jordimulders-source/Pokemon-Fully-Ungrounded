# Go's en no-go's voor de soundtrack (30 dec)

Op verzoek van Jordi: "Ga op basis van de muzieksessies goed analyseren wat gos en no gos zijn voor de soundtrack". Alles tussen aanhalingstekens is van Jordi, uit de sessies van 22 okt t/m 27 dec;
de uitleg erbij is van Claude. Volledige context: `../MUZIEK.md`, `../../lessen/MUZIEK.md` en de README's in deze map. Volgorde van werken: `../../lessen/MUZIEK_KERN.md`.

## In één zin
Een nummer slaagt als meerdere partijen met een eigen lijn elkaar aanvullen boven een ritme dat blijft staan. Het mislukt als één geluid alles vertelt, of als elk deel een ander nummer is.

## No-go's
### 1. Melodie en bezetting
| Niet doen | Jordi | Wat dan wel |
|---|---|---|
| Eén instrument de hele melodie laten bepalen. Veruit de vaakst terugkerende klacht, van gang tot Discogrot | "weer een instrument de hele melodie laten bepalen"; "1 instrument dat met weinig begeleiding heel veel noten achter elkaar speelt en op en neer gaat" | twee of drie zingbare lijnen plus een eigen basriff; zinnen doorgeven, met pauzes. Verdubbelen of alleen van instrument wisselen lost niets op |
| Een druk deuntje redden met meer begeleiding | "gewoon te bezig" | minder noten in het deuntje zelf |
| Partijen die dezelfde lijn spelen | "daardoor klinkt het nummer kaal" | elke partij een eigen ritme en hoogte |
| Een fluitje als drager | "typisch claude dingetje" | fluit hooguit als kort antwoord |
| De melodie elke maat verschuiven | "de melodie verandert te snel van octaaf" | elke toonhoogte twee keer, dan pas verder |

### 2. Klank
- **Doom:** korte noten, steeds terug naar één lage noot, zware vervorming ("doom gitaar"). Ook "afgekapt", "mechanisch" en "robotisch" horen hierbij: laat tonen doorklinken tot de volgende.
- **"irritant hoog":** trompet vanaf ongeveer D5 kort houden. Opgedrukte snaren geven "jankend geluid".
- **Drums** die "steriel, kaal, dof" of "blikkerig" zijn; bij kaseko juist "teveel drums" en "nog te hard". Het genre bepaalt hoeveel slagwerk, niet de gewoonte.
- **Wegvallende noten:** "als er geluid wegvalt heeft het dus geen zin om het toe te voegen, we bouwen voor de gba".

### 3. Opbouw
- **Opbouw zonder beloning:** "drop teasen", en een climax die "meer een dud" is. Na een roffel landt de volle band; het slot is voller dan het begin.
- **Los zand:** ideeën laten vallen, elk deel een andere bezetting ("een troep", "onsamenhangend").
- **Steeds hetzelfde plan:** "je wil bijna altijd hetzelfde idee nummer maken". Wissel wat het nummer draagt.
- **Akkoorden** die "te willekeurig" zijn, of juist te melancholisch voor iets episch.

### 4. Soort nummer
- **Nummers in serie maken** (Jordi, 31 dec: "Vrijwel elk nummer klinkt ook hetzelfde ongeacht genre [...] zelfde toonhoogte van de bas, zelfde ritme, zelfde setje instrumenten"; "muziek echt per nummer moeten gaan bouwen"). Metingen: `kandidaten/README.md`.
- **Een genre-etiket op een vaste begeleiding** (Jordi, 31 dec: "en daardoor zijn het dus geen echte genres"). Bas, slagwerk, bezetting en opbouw komen uit het genre zelf, gemeten aan echte nummers, vóór de eerste melodienoot.
- Een gewoon trainergevecht is geen boss fight. Een gevecht is nooit "melancholisch traag" en ook niet "teveel freestyle, geen battle theme".
- Salsa is van Keccles, dembow van La Banda, de onregelmatige gitaarriff van Bleb Florp en Klunp.
- Geen melodie van een bestaand nummer. Goedgekeurde nummers blijven af. Agents schrijven geen losse partijen ("alsof elke agent een ander nummer wilde maken").
- Afgevallen genres: choro, landó in die vorm.

## Go's
1. **Rijk door eigen lijnen:** "Ik houd ervan als een sound rijker is". Een bas met een eigen partij is het snelste middel. Een lijn toevoegen werkt, een lijn weghalen maakt het kaler (blindtest).
2. **Samenspel rond één idee.** Regenwoud: "echt een goede samenwerking in qua instrumenten". Dorpen: één motief, stapjes, een stiller midden.
3. **Een ritme dat blijft staan, met lagen erbij:** "telkens meer instrumenten erin"; als het ritme staat gaan drums en bekkens los (Klunp).
4. **Vraag en antwoord:** de tweede lijn net iets hoger laten eindigen is "een typisch pokemon battle ding".
5. **Vrolijk mag:** taquirari is "lekker vrolijk en upbeat". Een genre begint bij het gemeten ritme; kawina "schreeuwt jungle" door de percussie.
6. **Variatie over de hele soundtrack:** "niet elk nummer moet verplicht latijns amerikaans te zijn", maar Zuid-Amerikaanse stijlen zijn "super leuk juist".
7. **Mamallpa's negen noten** als leitmotif op bepaalde plekken; welke kiest Jordi. In de kandidaten zit het daarom nergens.

## Spanningen (waar twee regels botsen)
- *Rijker* tegenover *te bezig*: meer lijnen, maar minder noten per lijn.
- *Hypnose* tegenover *hetzelfde*: het ritme mag eindeloos door, de lagen erboven niet.
- *Melodieus* tegenover *geen solist*: er is altijd iets te zingen, maar niet steeds door dezelfde.
- *Epische opbouw* tegenover *licht trainergevecht*: de soort bepaalt het, niet de smaak van het moment.

## Snelle toets vóór iets naar Jordi gaat
Kan ik twee lijnen los zingen? Heeft de bas een eigen riff? Rust elke stem geregeld? Is het slot voller dan het begin? Draagt iets anders dit nummer dan het vorige? Is er 0 weggevallen?
Daarna pas de scripts: `solist_check.py`, `wrijving.py`, `dominant_check.py`, `energie_studie.py`.
