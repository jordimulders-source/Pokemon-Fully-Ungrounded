# Ligging: hoe Sielo in elkaar zit (27 dec)

> Gemeten vóór v.0.0.2197 (tien dorpen in de ROM). Wat daardoor achterhaald is en welke keuzes gelden: `README.md`.

Onderzoek van Claude naar waar plekken liggen en hoe je ertussen loopt. **Alle wijzigingen zijn voorstellen, Jordi heeft er niets van gekozen.** Plaatsnamen: `docs/concept/LOCATIENAMEN.md`; "stappen" = kortste looppad tussen twee uitgangen, gemeten op de echte botsingsdata. "Hoofdpad" volgt de legenda van regiokaart v5, omdat het in de game nog niet wordt afgedwongen.

## 1. Kort oordeel
De regio heeft een goede kern: een kloofstad in het midden, bergen in de rug, jungle eronder, en een afdaling die dat alles verbindt. Vier dingen houden dat klein:
1. **Elke wandeling duurt even lang.** De buitenroutes op het hoofdpad zijn bijna allemaal 44–93 stappen, vrijwel recht. In onze Hoenn-meting lopen landroutes van 34 (Route 101) tot 160 (Route 111).
2. **Je loopt het begin drie keer.** Tussen gym 2 en gym 3 zijn 272 van de 424 stappen een herhaling.
3. **Klimaten wisselen op een zwarte overgang, niet op de kaart.** Zand → sneeuw gebeurt op twee plekken tussen twee schermen.
4. **De mooiste terugkeer van de regio zit er al in, maar niemand merkt het:** vanuit de jungle omhoog klimmen en onder in je beginstad uitkomen.

Meer plekken lossen geen van deze vier op. Andere lengtes, betere aansluitingen en een paar samenvoegingen wel.

## 2. De echte verbindingengraaf
Afgeleid uit `v=`/`uit=` (`sielo_regio.py`, `sielo_inhoud.py`) en nagekeken op de warps in `data/maps/*/map.json`. 65 kaarten (delen apart). `~` = grot, `[ ]` = loopt dood, `/` = twee wegen.

```
BEGIN   La Caltura -Hoogvlakte/~Rusty Rails- Salterra -Laguneroute- Locro Lagoon -Woestijnroute/~Geyser Grotto- San Picante
        San Picante -Hoge pas- La Caltura          San Picante -Kratervallei-~The Stargazer- Poncho Pass -[Cueva Club]
        La Caltura -Bergroute/~Mirror Cave- Helado Heights -Kleurenberg- Las Ruincas      Painted Mountains -Wolken-[Outer Sielo]
        La Caltura -Meerroute- Alto Bay - Las Ruincas
WEST    San Picante - Pincho Road - Cumbia Canyon - Malbeca - Chocolago - Hielo Viejo -~Meltwater Cave- Tango Coast - Malos Aires
        Pincho Road -Sneeuwtoppen- Chocolago        Salterra -Spoorroute- Station Unknown - Cumbia Canyon
ZUID    Malos Aires -Watervalroute- Garganta Falls - Hormiga Fields - Marea Coast - Rio de Saudade -[Placeholder Town]
        Station Unknown -~Midnight Line- Garganta Falls        Malos Aires -Zeeroute- Rio de Saudade
NOORD   Las Ruincas - Temple of Change - Puerto Siesta -[Islas Curiosas]    Puerto Siesta - Shady Woods -[Gnometopia]
        Shady Woods - Blackout Bog - Switi Moksi City         Shady Woods - Mesa Perdida - Switi Moksi City
JUNGLE  Switi Moksi -Rivierroute- Igapó Forest - Astrazonas - Liana Drop 4     Mesa Perdida - Canopia - Igapó Forest
        Liana Drop 1-2-3-4 = La Caltura / Helado Heights <-> Rio de Saudade      Igapó Forest -~Shroomville- Afdaling 4
SLOT    Las Ruincas - Inti Trail 1-2-3 - Machu Pikachu                 Inti Trail 2 -[Silent Ruins]
```
- **Las Ruincas is het echte kruispunt van het oosten** (vier uitgangen: meer, kleurenberg, noorden, League), La Caltura dat van het westen (vijf). Jordi zei (9 dec) dat de beginstad geen hub is; in de graaf is hij dat met vijf uitgangen nu wel.
- **De graaf zelf is goed.** Er zijn genoeg lussen. Ze voelen alleen niet als lussen, omdat je onderweg niets herkent.
- **Bijna niets houdt je tegen.** Alleen Poncho Pass (Hoge pas) en Liana Drop (Jungle-afdaling) zijn van één kant dicht. Inti Trail (Inkapad; lv 34–38) hangt open aan Las Ruincas, terwijl het voor na gym 8 is (daar lv 68–70). Prima voor een beta, maar het verbergt het ritme: niemand ervaart nu "dit was dicht en nu niet".

### Hoeveel loop je per gym
| Stuk | Stappen | Waarvan bekend | Opvallend |
|---|---|---|---|
| start → gym 1 | 68 | 0 | goed kort |
| gym 1 → 2 | 216 | 124 | Altiplano Trail (Hoogvlakte) en stad terug |
| gym 2 → 3 | 424 | 272 | Nevado Pass (Bergroute), stad, Altiplano Trail én Salterra opnieuw |
| gym 3 → 4 | 271 | 0 (stad via een andere kant) | beste deel van het begin |
| gym 4 → 5 | ±435 vanaf San Picante (na Fly) | 0 | zeven gebieden, **geen enkel Pokémon Center** |
| gym 5 → 6 | 284 | 0 | geen Center tot Rio de Saudade |
| gym 6 → 7 | ±270 vanaf Las Ruincas (na Fly) | 0 | zonder Fly moet je eerst de jungle omhoog |
| gym 7 → 8 | 163 | 0 | korter dan gym 1 → 2; het "diepe" binnenland ligt om de hoek |
| Machu Pikachu (League) | ±200 vanaf Las Ruincas | 0 | klim is goed, de top niet (§3) |

Vergelijk Kanto: Fuchsia bereik je over de Cycling Road of over de lange omweg langs routes 12–15. Dezelfde bestemming, een heel ander tempo. In Sielo zijn twee wegen naar dezelfde plek nu bijna altijd even lang.

## 3. Kloppen klimaat en hoogte?
| Overgang | Oordeel |
|---|---|
| San Picante → Poncho Pass | **Breuk.** Je loopt de woestijn uit en staat in volle sneeuw met dennen. Op v6 ligt de pas (11,2) bovendien in zandkleur, zonder wit. Woestijn naast sneeuw kan best (de Atacama ligt tegen besneeuwde vulkanen), maar je moet de hoogte *lopen*: zand → kale rots → eerste sneeuwplekken → pas → rand van La Caltura. |
| Pincho Road (Cactuswoestijn) → Dientes Blancos (Sneeuwtoppen) | **Breuk**, zelfde fout en twee keer hetzelfde idee. Vervalt in v6 met Pincho Road; de nieuwe aansluiting Cumbia Canyon (Kloven) → Dientes Blancos heeft het dan weer nodig. |
| Inti Trail 3 → Machu Pikachu | **Breuk en de duurste.** Je klimt drie kaarten door sneeuw, gaat door de tempeldeur en staat op een vlak grasveld met een bomenhaag. De League hoort hoger en smaller te voelen dan de weg ernaartoe. |
| Cumbia Canyon → Malbeca (Wijnvallei) → Chocolago (Meren) | Zand → felgroen → herfst, elk op een schermwissel. Zou in één dal moeten verkleuren. |
| Liana Drop 1–4 | **Zo moet het.** Sneeuw → rots → bloemen → donkergroen, met één rivier die meeloopt. Maatstaf voor de rest. |
| Locro Lagoon (Rode lagune) ↔ Rocoto Road (Laguneroute) | Goed: naadloos aan elkaar, zout en rood lopen in elkaar over. |
| Puerto Siesta (Haven) → Shady Woods (Nevelwoud) | Palmstrand → grijsgroene mist: kan, met een helling ertussen. |

**Kleur per streek is het grotere probleem.** Altiplano Trail, Nevado Pass (onderkant), Riel Road (Spoorroute), Orilla Walk (Meerroute), Alto Bay (Hoog meer), La Caltura, Painted Mountains (Kleurenberg) en Las Ruincas hebben allemaal dezelfde oker grond. Van La Caltura via het meer naar gym 4 en terug over Painted Mountains zijn dat vijf okeren gebieden achter elkaar; juist Painted Mountains is oker met gekleurde randjes. In het westen zijn San Picante, Dulce Dunes (Woestijnroute), Pincho Road en Cumbia Canyon vier keer hetzelfde zand met dezelfde cactushaag. Mesa Perdida (Tafelberg), Yerba Road (Watervalroute), Malbeca, Placeholder Town (Glitch city), Switi Moksi en League delen hetzelfde gras.

## 4. Klopt de windrichting met de kaart?
Elke uitgang (118 richtingen, delen meegeteld) vergeleken met de ligging op v6. Voor plekken zonder eigen vak is een punt langs hun weg genomen. 21 wijken meer dan 50° af; de meeste zijn schuine hoeken en onschuldig. Deze niet:
| Waar | Wat er mis is | Reparatie |
|---|---|---|
| **Liana Drop 1** | gespiegeld: La Caltura komt binnen aan de **oostkant**, Helado Heights aan de noordkant. Op de kaart ligt La Caltura noordwest en Helado Heights oost. Je verlaat de stad naar het zuiden en komt van rechts binnen. | alle vier de delen in de tekening spiegelen (coördinaten in `proef7.py`, niet het beeld, anders draait het licht mee) |
| **Las Ruincas → Temple of Change (Psychic tempel)** | uitgang heet `noord` maar zit in de oostmuur, boven de uitgang naar Inti Trail | echte noordpoort |
| **Painted Mountains → Las Ruincas** | uitgang oost, stad ligt noord | bovenaan eruit: de berg op naar de stad |
| **Gnometopia (Fairy wereld)** | je gaat Shady Woods aan de noordwestkant uit, op de kaart ligt hij er twee vakken onder | alleen de naam verplaatsen |
| **Shady Woods** | in de game móét je erdoor naar Blackout Bog (Onweersmoeras); op v6 is Buenas Tazas (Koffiedorp) een zijtak en loopt de weg er bovenlangs | kaart aanpassen, de game is hier beter |
| **Blackout Bog → Switi Moksi** | oost eruit, noord erin | uitgang onderin rechts |

v5 (nu in de game) zet Cloud Concourse (Wolken) nog op (15,10), onder Helado Heights; de ROM en v6 hangen ze boven Painted Mountains.

## 5. Waar het ritme eentonig is
- **Gym 4 → 5** is het lange middenstuk dat Jordi bewust groot wil. Nu is het zeven keer een kaart van ±75×62. Lang voelt pas als reis wanneer één stuk écht lang is en een ander bijna niets. Hoenn doet dat rond Route 119: eerst een smalle oversteek (118), dan een route van 140 hoog door regen en gras, dan een stadje in de bomen.
- **v6 legt drie dorpen op rij:** Terrazul (Kloofdorp; 7,9), Malbeca (5,9), Chocolago (3,9), steeds één vak ertussen. Dan wordt het dorp-route-dorp-route. Ook Mercanoa (Rivierdorp) en Último Puerto (Vissersdorp) liggen twee vakken uit elkaar.
- **Vier meren als hart van een plek** in één helft van de regio: Alto Bay, Locro Lagoon, Chocolago, Igapó Forest (Verdronken woud). Alleen Locro Lagoon en Igapó Forest zijn duidelijk iets anders.
- **Drie sneeuwgebieden met hetzelfde beeld:** Poncho Pass, Dientes Blancos, Hielo Viejo (Gletsjer). De pas hoort wind en afgrond te zijn, Hielo Viejo blauw ijs aan zee.
- **De vier afspraken in `WERELDPLAN.md`** (vondst + beloning + uitzicht + andere uitgang bij élke optionele plek) maken van verrassing een formulier. Na drie plekken weet je wat er komt. Advies: laat ze los. Soms is de beloning alleen dat je ineens ergens bekend staat.

## 6. Schrappen en samenvoegen
| Nu | Voorstel | Winst |
|---|---|---|
| Pincho Road + Cumbia Canyon | **één lange afdaling:** bovenin de cactussen, onderin de kloof. Zo blijft de "met cactus omringde woestijn route" uit Jordi's schets bestaan en verdwijnt er toch een woestijnkaart | twee matige kaarten worden de langste route van het westen |
| Terrazul (nieuw) + Malbeca | **één dorp:** wijngaarden op de terrassen van de kloofwand (`proto3/terrassenstad` ligt er) | geen drie dorpen op rij |
| Riel Road + Station Unknown (Schroothoop) | **één kaart:** je volgt vanaf Salterra het spoor en de wrakken worden steeds talrijker | Riel Road heeft nu alleen een vijver en rails |
| Orilla Walk + Alto Bay | **één oever**, van de stadsrand tot het dorp op het water | weer een oker tussenkaart minder |
| Dientes Blancos | houden als **echte optionele top** met kort pad en zwaar gevecht, niet als tweede weg van gelijke lengte | nu een kopie van Poncho Pass |
| Placeholder Town | van de kaart en de borden af; verstopt achter iets kleins in Rio de Saudade | een geheim met een oostpoort en een bord is geen geheim |
| Nachtwoud + Lianenkloof (v6) | bodem en rand van dezelfde kloof | twee kaarten die boven elkaar liggen, zoals Canopia (Kruinwoud) |
| Zwartwaterkreek (v6) | de lage-waterstand van Igapó Forest | geen extra gebied |
| Vlindervallei (v6) | open plek halverwege Corriente Walk (Rivierroute) | geen extra gebied |
| Reuzenwortels (v6) | de boom staat in de Overwoekerde stad en breekt er doorheen | twee ideeën maken één beeld |

De jungle gaat zo van twaalf naar acht plekken. **Jordi's "massiever" zit in oppervlak en dichtheid, niet in het aantal namen:** maak de overblijvende groter en laat ze in elkaar overlopen. Dorpen: negen in plaats van tien erbij.

## 7. Van ver zien, en terugkomen van de andere kant
Een GBA-scherm is 15×10 cellen, dus "van ver" werkt alleen met iets dat *in* de kaart ligt: een onbereikbare rand, een lijn die doorloopt, of een plek waar je onderdoor of langs gaat. Nu komt dat vrijwel alleen voor in Canopia en in de schets van La Caltura.

| Andere games | Waarom het blijft hangen | Variant voor Sielo |
|---|---|---|
| **Route 110**, Hoenn: de Cycling Road hangt boven het gras waar jij loopt | je ziet een weg die je nog niet mag nemen | **De gele kabelbaan boven Nevado Pass.** Je loopt naar Helado Heights onder de cabines door; na gym 2 stap je daar in en zweeft over je eigen route terug naar het midden van La Caltura. De lijn gaat op schets r8 al naar het oosten en heeft nog geen bestemming |
| **Route 111**: de woestijn ligt open naast het pad, de zandstorm houdt je tegen | je weet de hele tijd dat hij er is | **Inti Trail boven Las Ruincas.** De trap naar de League begint zichtbaar in de stad en loopt boven langs het pad naar het noorden. Tot na gym 8 kijk je ertegenaan |
| **Route 112 – Mt. Chimney – Jagged Pass – Lavaridge – 112**: omhoog met de kabelbaan, omlaag over de berg, onderaan spring je terug op bekende grond | een lus die je pas snapt als hij dichtgaat | **San Picante – Poncho Pass – rand van La Caltura.** Bestaat al. Na de sneeuw kom je boven op de kloof uit en zie je onder je het plein waar je begon |
| **Mt. Coronet**, Sinnoh: je gaat er meermaals dwars doorheen, pas laat naar de top | één berg ordent de hele regio | **De kloof en zijn rivier.** Geen nieuwe berg: de rivier onder in La Caltura loopt door in Liana Drop en komt bij Rio de Saudade in zee. Waar je die rivier ziet, weet je welke kant je beginstad op is |
| **Diglett's Cave / Route 21**, Kanto: je komt bij Pewter en in Pallet uit | terug op een plek die klein geworden is | **Midnight Line (Spooktunnel).** Vroeg een dichte tunnelmond op Station Unknown; veel later kom je er vanaf Garganta Falls (Waterval) uit, bij trainers die je nog als beginner kennen |
| **Johto → Kanto** (Tohjo Falls, later de Magnet Train) | de wereld blijkt groter én het oude blijkt er nog te zijn | **De klim naar huis.** Vanuit de jungle vier kaarten omhoog, het wordt lichter, koeler, je hoort de markt, en je staat op de bodem van La Caltura. **Hét moment van Sielo.** Geen bord vooraf, geen tekstvak |
| **Dark Souls**: de lift van de Undead Parish naar Firelink | een deur die thuis blijkt te zijn | zelfde moment; na één keer blijft de weg open |

**Keuze die bij Jordi ligt:** wanneer je die klim voor het eerst doet.
- **Na gym 6, van Rio de Saudade omhoog (advies).** Dan heeft gym 6 → 7 een echte weg in plaats van "vlieg maar", en ben je midden in de game even thuis. De levels van de afdaling moeten dan van 66–69 naar ±54–57.
- **Na gym 8.** Sterker als slot vóór de League, maar dan moet de noordpoort van Rio de Saudade dicht blijven.
- v6 opent de afdaling al na gym 4 **van boven**. Dat past bij Jordi's schets ("een route bergafwaarts de jungle in"), maar geeft de verrassing weg. Tussenweg: van boven mag je na gym 4 deel 1 en 2 in, tot een ingestorte brug met zicht op de jungle; deel 3 en 4 sluiten pas van onderaf aan.

## 8. Gewenste lengte en karakter, hoofdpad
"Nu" is gemeten; "wens" is stappen kortste pad. Maten passen binnen (b+15)×(h+14) ≤ 10240.
| Verbinding | Nu | Wens | Karakter |
|---|---|---|---|
| Altiplano Trail | 68 | **40** | Kort en open: je eerste route is voorbij voordat hij went, met Rusty Rails (Spoortunnel) als lange weg ernaast. |
| Nevado Pass | 92 | **110** (±46×90, staand) | Klimmen onder een kabelbaan door; elke bocht een beetje witter. |
| Rocoto Road + Locro Lagoon | 51+25 | **85**, doorlopend | Zout dat rood wordt; rustig, weinig gevechten, het meer krijgt de aandacht. |
| Dulce Dunes | 76 | **±70, zonder pad** (±100×60) | Een open vlakte waar je op een rotspunt koerst en trainers van ver ziet aankomen. |
| Poncho Pass | 60 | **130** (±130×24) | Smal en lang, afgrond aan één kant; geen zijpaden behalve de discodeuntjes uit de rots. |
| Meeroever (Orilla Walk + Alto Bay) | 154 | **90** | Slenteren langs water, huisjes, vissers; ademruimte na de pas. |
| Painted Mountains (tweede weg) | 70 | **120** | Steil zigzag door echt gekleurde grond; korter hemelsbreed, zwaarder om te lopen. |
| Cactuskloof (samengevoegd) | 150 | **170** (±40×140) | De langste route van de regio, alleen omlaag, met richels die een snelle weg terug naar beneden geven. |
| Terrasdorp → Chocolago | 60 | **30** | Een wandelingetje tussen wijnranken; er hoeft hier niets te gebeuren. |
| Chocolago | 66 | **75** | Herfstbos waarin je het pad kwijtraakt tussen kleine waters, geen ronde om één meer. |
| Hielo Viejo | 56 (raming) | **35** | Eén blauwe ijswand die het scherm vult; dan meteen de grot in. |
| Tango Coast (Kustpad) | 68 | **100** (±110×26) | Lang, vlak en winderig, met de vuurtoren van Malos Aires (Havenstad) als eindpunt: uitrennen na de grot. |
| Yerba Road | 68 | **110** | Fabrieksrook maakt plaats voor waterdamp; het pad wordt smaller naarmate het groener wordt. |
| Garganta Falls | 85 | **85** | Niet langer maken; dit is de plek waar je stilstaat. |
| Hormiga Fields (Krimpwereld) | 66 | **120, kronkelend** | Petalburg Woods, maar jij bent het insect: dicht, onoverzichtelijk, veel blikken om de hoek. |
| Marea Coast (Strandroute) | 65 | **25** | Eén scherm strand en dan de stad: na het dichte bos meteen lucht. |
| Liana Drop (omhoog) | 242 | **240** | Blijft zoals hij is, met hoogstens één hut halverwege. |
| Las Ruincas → Puerto Siesta (Temple of Change) | 44 | **45** | De doorgaande weg kort houden en de tempel er *naast* leggen, zodat je hem voorbij kunt lopen. |
| Shady Woods | 65 | **100** | Mist; de koffiehelling hoor je eerder dan je hem ziet. |
| Blackout Bog | 68 | **±60 recht, 150 als je zoekt** | Flitsen tonen even de snelste weg; het lange pad is altijd te vinden. |
| Corriente Walk | 70 | **150** (±140×40) | Weg uit de bewoonde wereld: laatste Center aan het begin, daarna alleen water en bos. |
| Igapó Forest | 93 | **110** | Vanaf hier geen borden meer. |
| Inti Trail 1–3 | ±200 | **200** | Goede lengte; laat één keer Las Ruincas onder je zien. |

**Pokémon Centers in het middenstuk:** één in het Terrasdorp en een slaaphut zonder winkel bij Chocolago. Dat hakt 435 stappen in drie delen zonder een stad toe te voegen.

## 9. De twaalf wijzigingen met de meeste winst, op volgorde
1. **Klim naar huis afmaken:** Liana Drop spiegelen, laten uitkomen op de bodem van La Caltura (r8) en Jordi laten kiezen wanneer hij opengaat (§7). *Grootste moment, kaarten bestaan al.*
2. **Gele kabelbaan boven Nevado Pass, open na gym 2.** Scheelt 92 stappen herhaling en geeft Sielo zijn eigen Route 110.
3. **Tweede westuitgang op Altiplano Trail, rechtstreeks naar Rocoto Road** (ligt op v6 al schuin ernaast), open na gym 2. Salterra hoef je dan niet nog eens door; samen met punt 2 zakt het bekende stuk tussen gym 2 en 3 van 272 naar ±120 stappen.
4. **Lengtes uit elkaar trekken** volgens §8. Begin met de drie uitersten: Marea Coast 25, Poncho Pass 130, Cactuskloof 170.
5. **Pincho Road + Cumbia Canyon samenvoegen** tot die ene lange afdaling, met een kleur die onderweg verandert.
6. **Poncho Pass opnieuw op hoogte:** begint in zand, eindigt in sneeuw, komt uit op de rand van La Caltura met zicht naar beneden.
7. **League boven op de berg:** smalle terrassen, wolken onder de rand, geen bomenhaag. Trap ernaartoe zichtbaar vanuit Las Ruincas, dicht tot na gym 8.
8. **Oker opbreken:** Meeroever koel en rietgroen, Painted Mountains echt gekleurde grond, Las Ruincas grijze steen. Altiplano Trail en La Caltura houden het oker.
9. **Terrasdorp met Center** in plaats van Terrazul én Malbeca; slaaphut bij Chocolago.
10. **Midnight Line tot vaste terugkeer maken:** vroeg een dichte mond op Station Unknown, pas vanaf Garganta Falls te openen; Riel Road in Station Unknown opnemen.
11. **Jungle van twaalf naar acht grotere plekken** (§6), en de weg gym 7 → 8 van 163 naar ±260 stappen.
12. **Windrichtingen** van Las Ruincas, Painted Mountains, Blackout Bog en Gnometopia gelijktrekken met de kaart, en v6 aanpassen aan de weg door Shady Woods.

Punt 1, 2, 3, 10 en 12 zijn vooral uitgangen en poorten, geen nieuwe gebieden. 4 tot 9 kun je per kaart doen op het moment dat die toch opnieuw getekend wordt.

## 10. Wat ik niet weet
- Aantallen zijn het kortste pad; omwegen, gevechten en puzzels tellen niet mee. Hielo Viejo en grotten zijn ruw (losse kaartdelen, ladders); Azul Strait (Zeeroute) is niet gemeten (water).
- "Bekend" gaat uit van dezelfde weg terug. Wie Rusty Rails of Mirror Cave (IJsgrot) neemt, ziet iets anders, maar loopt niet minder.
- Hoenn-lengtes komen uit de Ungrounded-versie en meten tussen de verste uitgangen op een kaart. De vergelijkingen met Kanto, Johto, Sinnoh en Dark Souls komen uit kennis, niet uit een meting.
