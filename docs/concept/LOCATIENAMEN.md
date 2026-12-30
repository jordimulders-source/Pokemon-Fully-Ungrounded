# Locatienamen – de enige lijst

Elke locatienaam staat hier; gebruik in de chat en in documenten altijd deze namen. De werktitels ("Startstad") blijven alleen in codenamen, logboeken, proeven en citaten staan.
Nieuwe of gewijzigde naam: eerst hier, dan `python3 tools/grounded/plaatsnamen.py --zet` (documenten) en `python3 tools/concept/regiokaart6.py` (regiokaart met namen).
Plek voor meer plaatsen in de game: ongebruikte MAPSEC's van Hoenn en Kanto mogen worden hergebruikt (Jordi, 30 dec: "Die hebben we toch niet meer nodig dus geen probleem").

| Naam | Werktitel | Woordgrap |
|---|---|---|
| **La Caltura** | Startstad (inspiratie La Paz) | *cultura* + *altura* (hoogte) |
| **Rio de Saudade** (naam van Jordi) | Strandstad (gym 6, inspiratie Rio de Janeiro) | *saudade* = Portugees voor weemoed |
| **Salterra** | Zoutvlakte (gym 1 Ground) | *sal* (zout) + *terra* (aarde) |
| **Helado Heights** | Sneeuwbergen (gym 2 Ice) | *helado* = ijskoud en ijsje |
| **San Picante** | Woestijndorp (gym 3 Fire) | *picante* = pittig, met San zoals San Pedro |
| **Las Ruincas** | Ruïnestad (gym 4 Dragon) | *ruinas* + Inca; "Las" van Jordi |
| **Astrazonas** | Diepe jungle (gym 8 Cosmic) | *astra* (sterren) + Amazonas |
| **Malos Aires** | Havenstad (gym 5 Poison, inspiratie Buenos Aires) | Buenos Aires, maar dan *malos* (slecht): slechte lucht |
| **Switi Moksi City** (met City, Jordi 25 dec) | Smeltkroes (gym 7 Grass, inspiratie Paramaribo) | Sranantongo: *switi* (fijn, lekker) + *moksi* (gemengd) |
| **Locro Lagoon** (naam van Jordi) | Rode lagune | *locro* = oranjerode stoofpot uit de Andes |

- Jordi (23 dec) wilde bij de beginstad "een verwijzing naar de hoogte doen en laten starten met La", "wel pokemon stijl houden", met "woord grappen met alt of altura"; op La Caltura: "is wel vet ja".
- **Zonder City/Town achter de naam** (Jordi, 23 dec): "Ik merk dat sinds gen 8 er geen city of town meer wordt gebruikt", "Maar alles daarvoor wel", "Ja het kan dus zonder. Zoals irl ook veel steden dat niet hebben". Uitzondering: Switi Moksi City (Jordi, 25 dec).
- **Werknamen** (Jordi, 23 dec): "het zijn in eerste instantie werknamen. Als het niet bevalt kan het altijd veranderd worden".
- **Routes krijgen ook een naam, geen nummer** (Jordi, 23 dec: "Ik wil routes ook namen gaan geven en niet route 301 oid").
- No-go's voor locatienamen (voorstel Claude, nog niet bevestigd): echte plaatsnamen; een kaal woordenboekwoord; een grap die alleen met uitleg werkt; lang of lastig uit te spreken; volken, geloof, politiek, drugs of schuttingtaal; lijkt te veel op een Pokémon, move of bestaande plaats; overal dezelfde truc (niet elke stad "La ...").
- **Vorm van routenamen** (Jordi, 23 dec): "Ik zou het een beetje zoals de alternatieve route namen in kalos willen doen". In Kalos: Frans woord + Engels wegwoord (Parterre Way, Versant Road, Rivière Walk, Menhir Trail, Muraille Coast).
- **Niet alleen Spaans** (Jordi, 23 dec, "Ja" op de zeven routenamen): "en dan dus niet exclusief Spaans, maar waar het goed past wel".

## Routes
| Naam | Werktitel | Betekenis |
|---|---|---|
| **Altiplano Trail** | Hoogvlakte | hoogvlakte van de Andes |
| **Nevado Pass** | Bergroute | *nevado* = besneeuwd, besneeuwde bergtop |
| **Liana Drop** | Jungle-afdaling (was Bajada Path) | liaan + afdaling |
| **Orilla Walk** | Meerroute | *orilla* = oever |
| **Riel Road** | Spoorroute | *riel* = rails |
| **Corriente Walk** | Rivierroute | *corriente* = stroming |
| **Marea Coast** | Strandroute | *marea* = getij |
| **Rocoto Road** (naam van Jordi) | Laguneroute | *rocoto* = scherpe rode peper uit de Andes |
| **Azul Strait** | Zeeroute | *azul* = blauw ("Azul strait goed") |
| **Dulce Dunes** | Woestijnroute | *dulce de leche*, zandkleurig ("is eigenlijk wel tof", 30 dec) |
| **Pincho Road** | Cactuswoestijn | *pincho* = stekel ("Pincho Road ook", 30 dec) |
| **Cumbia Canyon** | Kloven | *cumbia*, de dans (ook het titelthema) |
| **Poncho Pass** | Hoge pas | poncho, tegen de kou |
| **Tango Coast** | Kustpad | op weg naar Malos Aires |
| **Yerba Road** | Watervalroute | *yerba* = het blad van mate |
| **Inti Trail** | Inkapad | *Inti* = zonnegod van de Inca's |

**Bajada Path (Jordi, 25 dec; op 30 dec vervangen door Liana Drop):** "ik moet nog wennen aan de namen en sowieso is dit nog een werknaam die ik nog niet eens expliciet had goedgekeurd, dus daarom blijft die sws nog niet hangen". Noem in gesprekken met Jordi altijd de werktitel erbij, zodat hij weet welke plek het is.

In de game wijzigen: `src/data/region_map/region_map_sections.json` (naam), de borden in `data/maps/*/scripts.inc` en `scherm` in `tools/grounded/maptools/sielo_wereld.py`. Max. 16 tekens.

## Cape Quechua (naam van Jordi)
- "Cape Quechua zou ook een toffe naam zijn trouwens"; Cape Cocha (voorstel Claude) "vind ik niet goed. Je zou niet een cape kunnen verstoppen in de bergen?"
- Voorstel Claude: een landtong in het **Hoog meer** (hoog in de Andes, waar het Quechua vandaan komt), verstopt en pas later bereikbaar. Jordi (30 dec): "Cape Quechua moeten we wel iets mee doen ja", "Cape Quechua was geen nee" (op het uitgewerkte voorstel hieronder).
- Uitgewerkt voorstel Claude (30 dec): je ziet de landtong al bij je eerste bezoek liggen, met één licht aan het eind; de stroming is te sterk tot je beter kunt surfen. Er woont een oude vuurtorenwachter, waar nooit een schip komt; hij weet niet meer voor wie het licht brandt. 's Nachts blijkt het voor Mamallpa te zijn. Details open.

## Gymsteden: stand 30 dec
- Jordi: "Salterra, Helado Heights, San Picante, Las Ruincas, Astrazonas vind ik goed."
- **Smeltkroes (gym 7 Grass) = Switi Moksi City (Jordi, 25 dec).** Uitgangspunt was "Moksi maar iets erbij". Betekenis, letterlijk: "Het moet vooral een teken in de game zijn voor een melting pot die goed werkt ondanks dat dit irl in suriname mogelijk anders is politiek, zijn de mensen daar goed van elkaar". *Moksi patu* = "melting pot", ook gezegd van een gemengde gemeenschap (Google, via Jordi). Afgevallen: Moksi Wiri ("Wiri is slang voor wiet haha"), Paramoksi, Moksi Alesi, Moksi Patu, Nieuw Moksi, Moksiana, Moksi Foto.
- **Havenstad (gym 5 Poison) = Malos Aires (Jordi, 30 dec: "is eigenlijk wel geniaal hoe meer ik erover nadenk").** Eerder (23 dec): "is wel grappig, maar dan moeten we er wel echt een smerige stad van maken en daar ben ik nog niet 100% zeker van".
- **Alliteratie:** "Daarnaast hoeven niet alles alliteratie".

## Routes die nog een naam nodig hebben
Vervallen: Duna Trail, Camanchaca Way, Apacheta Pass, Condor Pass, Cardon Trail, Espina Road, Quebrada Road, Faro Walk, Brisa Coast, Garua Way, Rocio Walk, Chasqui Trail, Tambo Trail (Jordi, 23 dec: "voor de rest nog niet overtuigd"); Eco Canyon (Jordi, 30 dec: "klinkt meer als ecologisch"). Bij Dulce Dunes en Pincho Road vervielen Mirage Trail en Tuna Trail.

Op 30 dec niet gekozen: Pisco Pass, Soroche Pass, Wayra Pass, Siesta Pass, Ceviche Coast, Pampero Coast, Alfajor Shore, Viento Walk, Guava Grove, Rugido Way, Tereré Trail, Tucano Way, Choclo Climb, Chaski Road, Quipu Trail, Quinoa Climb, Caipora Path, Cacao Descent.

Kloven = Cumbia Canyon (Jordi, 30 dec). Niet gekozen: Canela Canyon, Churro Canyon, Charango Canyon, Zonda Gorge, Bandido Gulch (Jordi: "ik heb nog niet besloten wat ik met La Banda doe"), Guanaco Gulch, Grito Gorge, Rojo Ravine.

## Dorpen en bijzondere plekken (Jordi, 30 dec)
De dorpen en natuur kregen een akkoord; bij de laatste zeven (Hormiga Fields t/m Station Unknown) zei Jordi "dacht ik aan". Alles in de game; het blijven werknamen.

| Naam | Werktitel | Betekenis |
|---|---|---|
| **Copa Cabaña** | Oerwouddorp | *copa* (boomkruin) + *cabaña* (hut), Copacabana |
| **Buenas Tazas** | Koffiedorp | *buenas tardes* + *taza* (kopje); Jordi typte "Buenes" |
| **Chocolago** | Meren | chocola + *lago* (meer) |
| **Mercanoa** | Rivierdorp | *mercado* (markt) + *canoa* |
| **Último Puerto** | Vissersdorp | laatste haven |
| **Puerto Siesta** | Haven | haven waar niets gebeurt |
| **Alto Bay** | Hoog meer | *alto* = hoog; naam van Jordi |
| **Terrazul** | Kloofdorp | *terraza* + *azul* |
| **Aguarriba** | Watervalstad | *agua* + *arriba* (boven) |
| **Malbeca** | Wijnvallei | malbec (wijn) |
| **Islas Curiosas** | Galápagos | nieuwsgierige/merkwaardige eilanden |
| **Machu Pikachu** | League | Machu Picchu + Pikachu |
| **Luna Seca** | Kratervallei | droge maan |
| **Mesa Perdida** | Tafelberg | verloren tafel |
| **Dientes Blancos** | Sneeuwtoppen | witte tanden |
| **Hielo Viejo** | Gletsjer | oud ijs |
| **Garganta Falls** | Waterval | *garganta* = keel; naam van Jordi |
| **Painted Mountains** | Kleurenberg | naam van Jordi |
| **Shady Woods** | Nevelwoud | naam van Jordi |
| **Igapó Forest** | Verdronken woud | *igapó* = overstroomd bos in de Amazone |
| **Canopia** | Kruinwoud | canopy + utopia |
| **Hormiga Fields** | Krimpwereld | *hormiga* = mier |
| **Shroomville** | Zwammenrijk | naam van Jordi |
| **Gnometopia** | Fairy wereld | naam van Jordi |
| **Cloud Concourse** | Wolken | naam van Jordi; past (84 van de 96 pixels) |
| **Silent Ruins** | Verlaten ruïnes | naam van Jordi |
| **Temple of Change** | Psychic tempel | naam van Jordi |
| **Station Unknown** | Schroothoop | naam van Jordi |
| **Placeholder Town** (naam van Jordi) | Glitch city | alsof iemand vergat de naam in te vullen; "Glitch City" is al een move van de Missingraph.-lijn |
| **Blackout Bog** | Onweersmoeras | stroomuitval in het moeras ("is tof ja") |
| **Rusty Rails** | Spoortunnel | de mijnkar |
| **Mirror Cave** | IJsgrot | je spiegelbeeld loopt mee |
| **Geyser Grotto** | Lagunegrot | de vier geisers |
| **The Stargazer** (naam van Jordi) | Kratergrot | sterrenbeelden lopen |
| **Midnight Line** | Spooktunnel | de trein van toen, begint bij Station Unknown |
| **Meltwater Cave** | Gletsjergrot | drijvende ijsblokken |
| **Cueva Club** | Discogrot | *cueva* = grot |
| **Outer Sielo** | Ruimte | |

Een naam mag hooguit 96 pixels breed zijn (regiokaart); Painted Mountains is met 95 het breedst.

Accenten horen erin (Jordi: "nee mogen best met accenten. ik was lui").

**Nog open:** de Salt Cave (werknaam, nog niet gebouwd) en onder water (heet nu gewoon Azul Strait).
