# Interieurs (gestart 27 dec)

**Jordi:** "laten we de interieuren van gebouwen gaan aanpassen, vetter, mooier, interessanter maken".

Uitgangspunt: 143 huizen delen nu vier Emerald-kamers; alle Pokémon Centers en winkels zijn ook hetzelfde.

## Ronde 9 (31 dec, alleen het Pokémon Center, wacht op Jordi)
Beelden: `r9/` (`center.png`, `center_genezen.png`, `ballen.png` = naast Emerald, `pc.png` = vorige, A en B). Jordi: "de pokeballs zijn een beetje te willekeurig verspreid voor mijn gevoel, plus de pc is nog steeds teveel 2d en de vending machine te vlekkerig. Hoe doet het oorspronkelijke poke center het met de balls? Die verschijnen pas bij healen toch?"
- **Klopt:** in Emerald is de machine leeg; `FldEff_PokecenterHeal` (`src/field_effect.c`) zet per Pokémon om de 25 frames een bal neer, twee naast elkaar en drie onder elkaar, laat ze knipperen en haalt ze weer weg. Vast staan er alleen twee grote sierballen op de uiteinden van de balie.
- **Overgenomen:** machine leeg met zes gelijke houders, twee sierballen op de balie; alle andere losse ballen zijn weg.
- **Voor de ROM:** `tFirstBallX/Y`, `sPokeballCoordOffsets` (nu 6 bij 4 px) en `tMonitorX/Y` aanpassen aan deze machine (houders 13 bij 9 px uit elkaar), alleen voor deze nieuwe Centers. De lichtbalk die tijdens het genezen aangaat is een extra sprite.
- **Pc:** opnieuw met ronde vormen, twee versies; A staat in de kamer. **Automaat:** zes grote effen blikjes in plaats van twaalf kleine.
- **Blinde keuring:** netjes, niets ernstigs. Klein: de automaat blijft vlakker dan de pc.

## Ronde 8 (30 dec)
Beelden: `r8/` (`vel.png` = alles, `banken.png` = vier banken in de kamer, `voor_na.png` = Pokémon Center, boven ronde 7, onder ronde 8). Jordi over ronde 7: "de bank is nog steeds niet mooi, de rest wel nu", daarna "en kijk ook naar de andere plekken want daar is ook veel te vlekkerig nu" en "de pc en de wereldbol zijnook nog niet netjes bijv".
- **Bank:** vier versies, Jordi kiest: A groen en recht, B als A met crèmekleurige zitting en twee sierkussens, C rood met witte armen, D groen en rond. D staat in de kamer. Jordi (30 dec): "de nieuwe bank is goed", opgevat als D; dus afblijven. Wereldbol daarna echt rond (30 bij 30 px) na "de wereldbol is ook niet rond".
- **Opnieuw gemaakt:** pc, wereldbol, wandkaart, sokkels, poefen, zoutberg. **Rustiger:** genezingsmachine, kasten, bollen wol, manden, potten, kuipen, houtstapel, veren, bloemen, uitzichten. Uit de hangmat is het kussen weg.
- **Tintvlekjes onder 6 pixels** gaan vanzelf op in het vlak eromheen (`tinten()` in `volume.py`); de donkere binnenlijnen blijven staan. Nieuwe eis VLEK in `assetkeur.py`.
- **Blinde keuring:** ernstig waren de hologrammen (gelaten zoals ze zijn, Jordi: "dan wel weer tof"), hangmat en zoutberg (beide daarna gemaakt, niet opnieuw blind gekeurd). Klein en nog open: druk hart van de planten, weinig contrast in het zouthuis, platte trap en ladders.

## Ronde 7 (30 dec)
Beelden: `r7/` (`vel.png` = alles, `voor_na.png` = boven ronde 6, onder ronde 7). Jordi over ronde 6: "je hebt nu veel lijnen uitgegumd. Bijv bij de bank en de poef etc, de boom rechtsonder, dit vind ik geen mooie stijl. Te overdreven 'zacht'".

- **Oorzaak:** de 3D-meubels hadden alleen een lijn om de buitenkant, en de opruimstap voor vlekjes gumde schuine lijnen uit. Bank, poef en veertien andere stukken hadden 0% donkere lijnen binnenin; bij Emerald is dat gemiddeld 15%.
- **Nu:** elk onderdeel en de vouw tussen bovenkant en voorkant krijgt dezelfde donkere lijn als de buitenrand (`lijnen()` in `volume.py`). Nieuwe eis BINNEN in `assetkeur.py`.
- **Ook aangepast:** ribben in de kristallen, lijn om het bad, slee met een krul in plaats van twee, rood kussen in de hangmat, geweven band op de drogende doeken, eenvoudiger ton onder de spar.

## Ronde 6 (30 dec, te zacht volgens Jordi)
Beelden: `r6/` (`vel.png` = alles). Jordi over ronde 5: "veel dingen zijn toch te 2d", "Alle poke balls kloppen niet, daar hebben we toch gewoon bestaande goede assets voor?", "Mag echt nog strenger gecheckt worden". Goed volgens hem: de boom, de berghut als geheel, het hologram met de blauwe Pokémon.

- **Alle staande meubels opnieuw als volume** in `tools/concept/kaarten/meubels.py`; de met de hand getekende versies zijn uit de code.
- **Center:** buizen met Pokémon weg (boekenrek en automaat ervoor in de plaats), nieuwe pc, bank, poefs, wereldbol op een steel, balie en genezingsmachine; alle Poké Balls uit de game. De wandkaart is de echte kaart van Sielo en krijgt in de ROM `MB_REGION_MAP`: druk op A en de kaart gaat open, zoals in Hoenn (nog niet in de emulator getest).
- **Sambaschool:** Sunflora recht van voren, afgewerkte veren, DJ Rotom op het podium, kaptafel af, drie verschillende kledingstukken.
- **Ovens** (La Caltura, Salterra) en de stookplaats in de boomhut: koepel met diepte en een donkere vuurmond.
- **Salterra:** onregelmatige kristallen, bed op een blok in de nis.
- **Berghut:** ski's met ronde punt, binding en stokken; slee met twee glij-ijzers; gekloofd hout met verschillende diktes.
- **Het ronde gat in de boomhut:** uitkijk op de rivier, met een touwladder. Voorstel van Claude: maak de ladder de echte in- en uitgang en haal de deurmat onderaan weg. Nog niet gedaan.
- **Controle:** `../ASSET_EISEN.md` (eisenlijst) en `assetkeur.py`; begonnen op 153 fouten, nu 0.

## Ronde 5 (30 dec, alle zes de kamers, wacht op Jordi, niet in de ROM)
Vel: `r5/vel.png`. Jordi over ronde 4: "waarom hebben we daar een willekeurige zon en geen sunflora gezicht? De boomhut boom vind ik niet heel consistent", "ik zie ook npcs in objecten staan en het perspectief is nog niet altijd consistent. Bijv de boom in het onderste huisje is gewoon een 2d tekening", "doe echt alles veel strenger controleren".
- **Gemeten:** `kamercheck.py` controleert per pixel poppetjes, overlap, kleedranden, muurranden en loopbare cellen. Begin: 126 fouten in de zes kamers (ook in de goedgekeurde drie van ronde 3), nu 0. De dichte cellen komen uit de getekende voeten (`cellen()`).
- **Volume:** spar, skirek, slee, houtrek, kledingrek, droogrek, hangmat, boekenkast, spinnewiel, bedden en krukjes komen uit `volume.py`, allemaal door dezelfde camera.
- Sunflora's hoofd komt van de eigen sprite (praalwagen en vaandel); de boom is één geheel met schorsribben tot in de wortels en hetzelfde blad als het bos.
- Ook de drie kamers van ronde 3 zijn aangepast; in het Pokémon Center is de tweede automaat weg en zijn plant, bank en poefen verzet.
- Vier blinde keuringen; aan het eind alle zes "ja". De laatste kleine reparaties daarna zijn alleen door Claude nagekeken.

## Ronde 4 (28 dec, afgekeurd op details)
`r4/vel.png` (los: `r4/samba.png`, `boom.png`, `berghut.png`). Jordi over de lat van ronde 3: "Ja, maak de rest".

- **Sambaschool (Rio de Saudade):** praalwagen met lachende zon en reuzenveren op een podium, geluidsboxen, verenkostuums, trommels, golvende dansvloer, kaptafel, jurkenrek, vaandel. Hitmongroove danst mee.
- **Boomhut (Astrazonas):** reuzenboom door de hut met holte vol drankjes, rond gat in de vloer met touwladder naar de jungle eronder, hangmat, ketel op vuur, kruidenkast, drogende bloemen, raam op de waterval. Met Nocticue.
- **Berghut (Helado Heights):** natuurstenen haard tot het plafond, fonduetafel, raam met noorderlicht, hoogslaper boven het haardhout, skirek, slee, spar. Met Globsnail.
- 466, 610 en 562 tegels, 7 tot 13 paletten, niets samengevoegd of afgeweken; elke open plek bereikbaar. Twee keer blind gekeurd door een agent; de reparaties na de tweede keuring zijn alleen door Claude nagekeken. Emulator nog niet gedaan.

## Ronde 3 (27 dec, lat goedgekeurd door Jordi, niet in de ROM)
`r3/vel.png` (los: `r3/center.png`, `wever.png`, `zout.png`). Jordi: "liever dat de poke center opeens super geavanceerd wordt".

- **Center:** genezingskern met lichtzuil, twee genezingstanks met onze Pokémon, gebogen balie met schermen, pc-terminal met opslagboxen, twee drankautomaten, weerkaart, hologramtafels en lichtlijnen in de vloer.
- **Wevershuis:** groot getouw, wolkast, lemen oven, verfkuipen, droogrek, spinnewiel, verhoogde slaapvloer met trap, uitzicht op de kloof met de kabelbaan.
- **Zouthuis:** pekelpoel die de lucht weerspiegelt, kristallen, zeshoeken van de zoutvlakte als vloer, bednis uit zout, panoramaraam.
- Elk een eigen tegelset: 741, 430 en 579 tegels, hoogstens 13 paletten, niets samengevoegd of afgeweken. Elke open plek bereikbaar. Emulator nog niet gedaan. Eén keer door een agent gekeurd; de reparaties daarna zijn door Claude zelf nagekeken.
- Techniek: `tools/concept/kaarten/hightech.py` (Center en bouwstenen) en `huizen_binnen.py` (klasse `Huis`, huizen).

## Ronde 2 (afgekeurd)
Jordi: "super saai en simplistisch, poke center is echt een achteruitgang, klopt ook helemaal niks van, assets die half niet af zijn, geen pc, hele minimalistische balie, de huisjes zien er echt saai uit ook".
Dezelfde zes plekken, helemaal opnieuw: `r2/vel.png` (los: `r2/<naam>.png`). Beelden teruggelezen uit de GBA-data: 12–13 paletten, 430–480 tegels per twee kamers, niets samengevoegd. Elke open plek is bereikbaar; in de emulator nog niet belopen.

- **Meubels en vloeren van Game Freak zelf** (Emerald en FireRed), los van hun vloer geknipt en omgezet naar de kleurenset van de kamer. Zo hebben ze allemaal dezelfde kijkhoek, lijnkleur en schaduwkant.
- **Eigen stukken alleen waar het moet** (weefgetouw, lemen oven, haard, trommels, verenkostuums, kristallen, boom, kleden, ramen), in dezelfde regels: leiblauwe omlijning, groot bovenvlak, smalle voorkant, licht van links.
- **Ovale kleden zijn weg**, kleden zijn rechthoeken die plat liggen. Per kamer twee of drie hoofdkleuren.
- **De boom** staat niet meer op een kleed: hij groeit bij de achterwand door de hut en verdwijnt bovenin in zijn kruin.

## Ronde 1 (afgekeurd)
Jordi: "kijk er eens kritischer naar, inconsistente assets, lo fi, perspectief klopt niet, kleuren die vloeken, dingen die niet goed staan, een boom in een stuk tapijt, moet echt beter". Oorzaak: elk meubel was los door een script als volume gebouwd. Beelden in `r1/`.

| Kamer | Plek | Idee van Claude |
|---|---|---|
| center | La Caltura | Pokémon Center van leem, uitzicht op de bergen, geweven kleden, zithoeken |
| wever | La Caltura | wevershuis: groot weefgetouw, wol, lemen oven, slaapnis |
| samba | Rio de Saudade | sambaschool: verenkostuums, trommels, golven zoals de stoep van Copacabana |
| zout | Salterra | huis en meubels van zoutblokken, kristallen |
| boom | Astrazonas | ronde boomhut met een levende stam dwars door de kamer, jungle eromheen |
| berghut | Helado Heights | blokhut met open haard en een slaapvloer met trap |

## Techniek
- **Nieuwe kamer:** meubels uit `meubels.py` (rekenen in `volume.py`), kamer in `huizen_binnen.py` (eindig met `return cellen(k)`), dan `assetkeur.py` en `kamercheck.py` tot 0 (`../ASSET_EISEN.md`), dan omzetten, dan blind keuren.
- `tools/concept/kaarten/echt.py`: knipt echte meubels uit de tilesets (`ST` = de lijst, kolom en rij op het metatile-blad). Vel met alles: `python3 -B echt.py uit.png`.
- `tools/concept/kaarten/interieur.py`: kleurenreeksen (`W`), omkleuren per kleurgroep (`st('sofa',h='rood')`), eigen stukken en de klasse `Kamer`. `interieur_r2.py`: de kamers.
- Indelen: `python3 -B interieur_r2.py <uitmap> snel` (meldt onbereikbare cellen). Echt omzetten: zonder `snel`.
- `binnen.py` levert alleen nog `set_maken` en `bereik`; de meubels daarin niet meer gebruiken.
- Naar de ROM: `BIN`, `MAT` en de Centers/winkels in `tools/grounded/maptools/sielo_wereld.py`; de zuster staat op (7,1) van het plan achter de balie (`k.achter`).
