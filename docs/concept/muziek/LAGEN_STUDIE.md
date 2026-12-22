# Studie: hoe de originele Gen 3-gevechtsnummers uit lagen bestaan (22 dec)

Aanleiding, Jordi over de Realm Trio-schetsen A/B/C: "Ze zijn niet slecht, maar de manier waarop het nummer is samengesteld
blijft weer telkens hetzelfde"; hij citeert: "Don't you just love the multiple musical sections and how you can pick each one
out and hear them all clearly? That's what lots of the themes in the newer games are missing.."; "Wederom is het 1 toon die de
algemene melodie drijft. Als je de Gen 3 nummers die origineel zijn ontleedt zal je zien dat het anders is. Elite Four theme
misschien als uitzondering, maar die hoenn trumpets kunnen dat nummer goed dragen, plus er gebeurt genoeg anders op de
achtergrond. Maak niet meteen nieuwe versies maar ontleed het allemaal even".

Meten/lezen: `python3.11 tools/grounded/lagen_studie.py [--tweede | --score maat0 maat1] <song>` (partituur per spoor met
kracht w = volume x velocity; zegt niets over hoe hard de sample zelf is).

## Wat er in de originelen gebeurt
1. **Twee melodieën tegelijk, bijna even sterk.** Trainer (maat 10-19): hoorn/trompet zingt lange tonen (w 100-104), de
   strijkers spelen tegelijk een ándere, lopende melodie (w 96) met een eigen ritme. Wild (maat 10-15): trompet 100 +
   strijkers 92, die op andere momenten bewegen. Aqua/Magma (10-13): orgel 108 + strijkers 96. Gym Leader (10-13):
   strijkers 100 + hoorn 100. Je kunt beide los meezingen.
2. **De bas is een eigen partij:** altijd doorlopende achtsten (w 108), 3-5 verschillende tonen per 2 maten; in de
   riffdelen draagt hij het nummer (Trainer maat 8: C F# F D# F D# D# F).
3. **De pauken spelen een vast eigen figuur** (Trainer: 0-6-16-22-30), geen drumbegeleiding; in Super-Ancient 8 slagen per
   maat, en in maat 4-7 en 32-39 zijn pauken (met bas) vrijwel alles wat je hoort.
4. **Delen zonder leidende melodie:** Super-Ancient (0-7 klok + pauken, 32-39 pauken), Trainer (44-55 paukenroffels met losse
   hoorn- en blokgolffiguren), Aqua/Magma (44-67: harp, golf en tuba als verweven patronen).
5. **Een deel is een andere samenstelling, niet dezelfde band met een andere solist.** Aqua/Magma: strijkersstoten ->
   orgel + strijkers -> accordeon + twee blokgolven -> strijkersduet -> harp/golf/tuba -> accordeon. Motieven verhuizen ook:
   Super-Ancient geeft hetzelfde blok van trompet (12-15) aan strijkers een kwart hoger (16-19), dan antwoordt de fluit.
6. **Weinig, heldere lagen:** 3-4 verschillende stemmen, elk in een eigen register. Regi (12-13): de melodie komt een halve
   tel later zacht terug als echo, met twee blokgolfpatronen erboven en een slapbas eronder.
7. **Elite Four** (Jordi's uitzondering): de trompet is inderdaad de baas (w 112), maar een tweede trompet (106) loopt eerst
   gelijk op en breekt dan los in een eigen dalende lijn (maat 10-13); daarna strijkers + een chromatisch lopende
   blokgolf (14-17).

## Wat wij doen (A/B/C)
1. **Eén melodie, de rest volgt de akkoorden.** Schets A, refrein (16-19): hoorn 90 + gitaar 77 spelen precies hetzelfde; de
   tweede melodie (strijkers) staat op 53, dus ±40% zwakker, en valt vooral in de gaten.
2. **De bas en de ritmegitaar zijn samen één partij** (zelfde ritme en grondtoon), 2,1-2,6 verschillende tonen per 2 maten.
3. **De "drukke" laag is een gebroken akkoord** (charango/zampoña): beweging, maar geen eigen melodie.
4. **Wisselen van instrument is geen gelaagdheid.** `melodie_check.py` meet alleen wie de bovenste stem speelt; A/B/C haalden
   die eis terwijl er nog steeds één lijn het nummer trekt.
5. **De ritmesectie loopt vrijwel overal door:** alleen de solist wisselt.

| | 2e melodie: sterkte t.o.v. de 1e | bas: tonen per 2 maten |
|---|---|---|
| Trainer | 0,85 | 3,1 |
| Aqua/Magma-leider | 0,83 | 4,5 |
| Aqua/Magma | 0,73 | 5,1 |
| Elite Four | 0,72 | 3,6 |
| Wild | 0,65 | 3,7 |
| **Trio A / B / C** | **0,61 / geen / 0,54** | **2,5 / 2,1 / 2,6** |
| Mamallpa `_b` (goedgekeurde richting) | 0,89 | 5,2 |

(Automatische meting: de aanwezigheid van een tweede melodie onderschat hij, bijvoorbeeld bij Super-Ancient en Champion die op
0 uitkomen; de voorbeelden hierboven zijn uit de partituur gelezen. Bij Mamallpa telt het zampoña-patroon mee als tweede stem.)

## Voorstel voor de volgende poging (Jordi, 22 dec: "Ik denk dat je analyse klopt ja")
- Eerst twee of drie partijen schrijven die elk los te zingen zijn, dan pas instrumenten kiezen; geen partij verdubbelen.
- Tweede melodie minstens 85% van de kracht van de eerste, ander ritme, ander register.
- Bas eigen riff, los van de ritmegitaar; gitaar een eigen riff of een melodie, geen doorlopende grondtoon.
- Minstens twee delen zonder leidende melodie, en per deel een andere bezetting inclusief de ritmesectie.
- Toets: elke partij alleen afspelen; is hij los niet herkenbaar, dan is het vulling.

## Vorm: hoe vaak komt een melodie terug? (22 dec, `tools/grounded/vorm_studie.py`, benadering per 2 maten)
Aanleiding: Jordi over trio I: "Betere melodie maar is nu weer gek dat het continu van instrumenten switcht maar niet van melodie, dat moet misschien wat minder. Dus twee keer dat doen en naar de andere fase van het nummer en terugkeren oid, wat doen andwre nummers?".
- Gewone gevechten (wild, trainer, gym, rivaal, champion, Elite Four; Hoenn en Kanto): 10-43% van de lus herhaalt een eerder stuk; een stuk klinkt per lus meestal 1-2 keer, daarna volgen lang nieuwe stukken.
- Herhaling op een ander instrument bestaat (Vs. Trainer, Vs. Gym Leader), maar dan één keer per stuk, niet het hele nummer door. Vs. Rival, Vs. Regi en de meeste Kanto-nummers wisselen vrijwel nooit.
- Kyogre/Groudon, Rayquaza en Regi herhalen veel (70-75%), maar houden daarbij grotendeels hetzelfde instrument en zijn kort.
- Trio I: het begin van de roep 5 keer (inclusief canon), 7 van de 8 herhalingen op een ander instrument.

## Klopt het dat één dragend instrument het probleem is? (22 dec, `tools/grounded/drager_studie.py`)
Jordi: "nee bedoel meer geen instrument dat heel het nummer wil dragen", "want daar loop ik telkens tegenaan" "als ik iets afkeur", "in ungrounded is dat wel anders", "maar een fluit is mogelijk een beter dragend nummer dan een wiebelende gitaar die geen gitaar is". Gemeten op 17 Ungrounded-nummers (de meeste goedgekeurd), 3 goede nummers van nu, en 13 afgekeurde of niet gekozen nummers.

| mediaan | aandeel vaakste drager | aantal dragers | zonder drager | andere lijnen met eigen ritme |
|---|---|---|---|---|
| Ungrounded | 45% | 4 | 6% | 1,9 |
| goed in Fully Ungrounded | 59% | 4 | 0% | 1,8 |
| afgekeurd | 48% | 3 | 0% | 1,4 |

- **Aandeel alleen verklaart het niet:** Shaymin (85%), Zinnia (90%) en Altiplano (72% één programma) hebben ook één duidelijke drager en zijn goedgekeurd.
- **Kleine verschillen:** de goede nummers hebben wat meer andere lijnen en meer dragers, en in Ungrounded vaker stukken zonder drager (Regi-honden 23-30%, Wattson 29%, Wallace 29%). Geen harde grens (Samba heeft 1,7 andere lijnen).
- **Niet te meten uit de noten:** of de klank echt is en past ("1 fluitje" in Samba, "een gitaar die geen gitaar is" in K).
- **Elektrische gitaar in de goede nummers:** geen in Altiplano en Mamallpa; Keccles 8 maten korte droge riffjes met bends. Trio K: 45 maten melodie zonder bend.

## Waarom Groudon/Kyogre een geheel is (22 dec, uit `mus_vs_kyogre_groudon.mid`)
- **Een motor:** pauken op twee tonen (G/C) spelen 40 van de 49 maten hetzelfde soort ritme; ook als het motief omhoog gaat blijven ze liggen.
- **Geen melodie maar een motief:** 2 maten, drie of vier noten, en alle hoge partijen spelen het tegelijk in hetzelfde ritme (kwinten).
- **Vraag en antwoord met stilte:** in de tweede maat zwijgt het blok en speelt een lage stem herhaalde achtsten.
- **Ontwikkeling = verplaatsen:** hetzelfde motief een kwart hoger met andere klank, geen nieuw deel met nieuwe instrumenten en een nieuw ritme.
- Trio K en L deden het omgekeerde: elke 8 maten andere bezetting en ander ritme ("een troep"). Correctie op de tabel hierboven: Zinnia heeft wel steeds dezelfde sterkste partij, maar orgel en strijkers spelen daar even druk naast elkaar.

## De boog van een legendary-thema (22 dec, `tools/grounded/boog_studie.py`)
Jordi: "de meeste legendary themes bouwen op naar iets rond de minuut waar er een flinke climax in komt"; "kijk vooral naar deoxys": "die heeft een hoofd melodie, deze ontwikkelt en rond de 50sec-1 minuut komt daar een climax, dan even tot rust, dan hoor je de melodie op een andere manier terugkomen en dan krijg je een soort reset"; "35 sec is idd nog de melodie 1 keer op de climax en dan rond 45 sec de ultieme climax"; "niet kopieren he, ons ritme aanhouden, we hebben al een basis, maar nu moet het een hele theme worden".
- **Deoxys (`mus_rg_vs_deoxys`):** een snel loopje van een maat draait vrijwel het hele nummer door met vaste bas en drums; het thema is langzaam (vaak een noot per maat) en komt een halve toon hoger terug met een tweede stem; rond 35 s de drukste piek; dan valt de bas weg en klimmen lange koornoten over het loopje; daarna reset.
- **Regi:** ostinato door, laatste kwart hele noten die trap voor trap stijgen. **Dogs, Giratina:** vol, rond de minuut een dal van 30-45%, dan opnieuw opbouwen.
- **Trio M:** bijna steeds 75-100%, geen loopje en geen dal, dus geen climax.
- **Overnemen is de werkwijze, niet de noten:** de eerste slagen van N leken in noten en ritme te veel op Deoxys (maat 30-31) en zijn vervangen door de kop van onze eigen roep.
