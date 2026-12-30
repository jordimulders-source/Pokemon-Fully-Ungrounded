# Protagonist: 4 mannen, 4 vrouwen en een geheime alien (22 dec)
## Stand en volgende stap (23 dec) – hier beginnen
- **Alle negen fronts af** (Jordi): `af/<m1..m4, v1..v4, alien>_front.png` (64×64, max. 15 kleuren), samen op `af/vel_fronts.png`. Niet meer wijzigen.
- **Alle negen ruggen af (Jordi, 23 dec):** `af/<naam>_rug.png` (64×256: laag, hoog, los, stil; eigen palet per rug), vel `af/vel_ruggen.png`, gif `af/worp_ruggen.gif`. Niet meer wijzigen. Weg ernaartoe: `rug/` (`rug64.py`, `kleur_r1.py`, `blond_r2.py`, `riem_*.py`, prompts in `rug/PROMPTS.md`). In de chat personages bij uiterlijk noemen, niet V4 e.d.
- **Overworlds af** (9 frames van 16×32), vakkenrecept van de goedgekeurde proef: `ow_d.py`, prompt in `r3/PROMPTS.md` → "Overworld". Figuur 19-21 pixels hoog en 14-16 breed. Eigen prompt en bijlage per protagonist klaar in `ow/PROMPTS.md` (`ow/maak.py`), **ronde 1 van alle negen omgezet** (`ow/<naam>_overworld_r1.png` 144x32 met loopframes, vel `ow/vel_r1.png`, `ow/loop_r1.gif`, script `ow/lees.py`), Jordi: "Alien, sombrero, rugzak, hawaii vind ik al meteen uit de toon vallen, te lang" (lijf 10-12 rijen, Emerald 8): ronde 2 met vaste maat en een gelijkend officieel personage als beeld 2 (`ow/PROMPTS_R2.md`, eerst proef met de sombrero). Loopframes van `lees.py` schuifelen vergeleken met Emerald (`ow/vergelijk_loop.gif`): opnieuw, via Gemini met Emerald-passen als voorbeeld. Man met de gele muts: op de kaart zonder koffer (Jordi: "koffer is niet goed, weglaten misschirn?"), **stilstaand af, versie C gekozen door Jordi** (`af/m3_overworld_stil.png`, 48x32; loopframes nog te maken). Sombrero r2 (Gemini met Bug Catcher als beeld 2): bouw goed, maar Jordi: "kleuren niet goed, hoed klopt niet qua kleuren, geen schaduw, voeten kloppen niet, onderkant hoed afgekapt"; r3 = hoofd r1 op lijf r2 (`ow/sombrero_r3.py`, `ow/vel_m2_r3.png`), Jordi: "Ronde 3 klopt qua perspectief niet"; r4 = kijkhoek van r2/Bug Catcher met kleuren en schaduw van r1 (`ow/sombrero_r4.py`, A een band, B extra zwarte band, `ow/vel_m2_r4.png`): **stilstaand A gekozen door Jordi** (`af/m2_overworld_stil.png`); loopframes op de pasjes van de Bug Catcher (`ow/sombrero_loop.py`, `ow/sombrero_loop.gif`, `ow/m2_overworld_r5.png`, r5 = achterste voet in de eerste pas opzij hersteld) wachten op Jordi. **Voetregel (Jordi):** voor en achter nooit een losse pixel naast de schoen (0 van 165 Emerald/FRLG-sprites van voren, 2 van achteren); nog fout bij Hawaii r1. Alien kwam van Gemini op dubbele fijnheid en is verkleind. **Sombrero met loopframes goedgekeurd** (`af/m2_overworld.png`, 144x32). **Gele muts:** loopframes op de pasjes van Wally (`ow/gele_muts_loop.py`, `ow/m3_overworld_r4.png`, `ow/gele_muts_loop.gif`), **goedgekeurd** (`af/m3_overworld.png`). **Blonde man** (`ow/m1_overworld_r2.png`, pasjes School Kid) en **blonde vrouw** (`ow/v1_overworld_r2.png`, pasjes May): `ow/blond_loop.py`. **Rugzak, vissershoedje, alien** naar nieuwe Gemini-modellen (`ow/v2_overworld_r2.png`, `ow/m4_overworld_r2.png`, `ow/alien_overworld_r2a.png` en `r2b`): `ow/lees_r2.py`, `ow/ronde2_loop.py`. **Goedgekeurd door Jordi:** blonde man, blonde vrouw, vissershoedje en alien **B** (`af/m1_overworld.png`, `af/v1_overworld.png`, `af/m4_overworld.png`, `af/alien_overworld.png`). Rugzak: "Gezicht rugzak is teveel een effen vlak", r3 "Te blokkerig. Lijkt nu een zieke kaaklijn"; r4 A/B/C zonder rand om de kaak (`ow/rugzak_gezicht.py`, `ow/rugzak_gezicht_r4.png`): "Het probleem is niet opgelost", de onderkant van het hoofd oogt vierkant door de lichtere kleur in de twee hoeken; r5 A/B met inlopende kin (`ow/rugzak_kin.py`, `ow/rugzak_kin_r5.png`); Jordi: "De nek moet nog donkerder? Dat is bij alle sprites?"; r6 A/B met donkere hals (`ow/rugzak_nek.py`, `ow/rugzak_nek_r6.png`): **B met donkere hals gekozen door Jordi, af** (`af/v2_overworld.png`). **Ogen (Jordi: "Let op consistentie in ogen"):** elk mens 1 breed en 2 hoog, donker, zonder wit, van voren kolom 6 en 9, opzij kolom 5. **Vlechten en baret:** Gemini-modellen r2 goedgekeurd door Jordi (30 dec: "andere twee wel"), omgezet met loopframes op de pasjes van Lass en Rocket Grunt (`ow/vlechten_baret_loop.py`, `ow/v3_overworld_r2.png`, `ow/v4_overworld_r2.png`, `ow/vlechten_baret_loop.gif`). **Consistentie (Jordi, 30 dec: "pas allemaal maar aan indien nodig. Zodat ze consistent zijn"):** alle negen in `af/`. Vlechten = r3 C (`ow/vlechten_r3.py`; keuze van Claude, A en B staan op `ow/vlechten_r3_frames.png`); gele muts, rugzak, blonde vrouw en baret meer contrast en donkerdere rand (`ow/consistent_r1.py`, voor en na: `ow/consistent_voor_na.png`, oude versies in `ow/voor_consistentie/`). Silhouetten ongewijzigd. Meten en vergelijken met Emerald: `ow/vergelijk_alle.py`. **Daarna Jordi (30 dec): "Ik heb het gevoel dat de blonde man ook nog niet perfect is", "Eigenlijk allemaal nog niet", "Maar misschien zit ik fout".** Gemeten tegen 141 Emerald/FRLG-mensen (`ow/meet_emerald.py`, vel `ow/door_elkaar.png`): hoofden, maat en ogen goed; te veel losse pixels in de kleren bij zes: baret 41%, vlechten 37, rugzak 35, blonde man 32, vissershoedje 29 (Emerald 12-28), sombrero over de hele figuur 27 (12-22). Gele muts, blonde vrouw en alien binnen de marge. Proef: blonde man versie D, kleren in hele vlakken (`ow/blond_man_r3.py`, `ow/blond_man_r4.py`, vel `ow/blonde_man_r4_frames.png`), Jordi: "De achterkant van de pet is alleen bij A goed bij de pet, verder lijken ze goed": D met kraag en schouders achter van A staat in `af/`; sombrero, vissershoedje, rugzak, vlechten en baret op dezelfde manier (`ow/kleren_r1.py`, `ow/kleren_voor_na.png`, oude versies in `ow/voor_kleren/`). **Losse handpixels bij het lopen (Jordi) weg** bij rugzak, vlechten en vissershoedje (`ow/handen_r1.py`, controle `ow/handen_check.py`). **Klep blonde man (Jordi: "de klep is niet goed gekleurd"):** daarna "de klep was eerst goed", "nu weer fout", "pak gewoon de eerste": hoofd achter en opzij is exact de allereerste versie (`ow/klep_r1.py`, `ow/klep_voor_na.png`). Niet meer aan de klep zitten. Draaivolgorde: `consistent_r1.py`, `kleren_r1.py`, `handen_r1.py`, `klep_r1.py`.
- **In de ROM (30 dec; Jordi: "vanaf nu mag brendan uit de game verdwijnen, we hebben alle protags af"):** `graphics/protagonist/<naam>/`, gemaakt door `tools/grounded/protagonist/maak.py`; code in `src/fu_protagonist.c`. Rennen, surfen, vissen, field move en duiken = eigen sprite met Brendans armstand, herkleurd (Jordi: "desnoods gewoon pixel copypasten van armen en benen en dan herkleuren"), vellen `vel_lopen_rennen.png` en `vel_surfen_bal.png`. **Goedgekeurd door Jordi (31 dec): lopen, rennen, surfen, vissen en Poké Ball.** Duiken (`vel_duiken.png`): Brendans duik-Pokémon, lijf en handen letterlijk, in zijn onderwaterpalet, met het eigen hoofd; goedgekeurd door Jordi (31 dec). De loopframes van Donna, Selena (losse handpixel) en Ophélie (zwaaide niet) wijken daarom licht af van `af/`. De fiets gebruikt staande frames (is in de game niet te krijgen).
- **Standaard (Jordi, 30 dec: "Ik wil Eduardo en Selena de standaard maken qua protags"):** zij staan vooraan in het keuzescherm (Eduardo eerst); oude saves en de snelstart krijgen hen ook. Daarna Mads, Juninho, Carlos, Kylie, Donna, Ophélie.
- **Xzoyc vinden (Jordi, 30 dec: "per ongeluk of met goed opletten in het menu moet kunnen vinden"; uitwerking Claude):** na een vol rondje in dezelfde richting staat een seconde "Xzoyc" in het naamvak terwijl het personage gewoon blijft staan. Druk dan op A of blader terug en hij verschijnt. Wie drie rondjes doorbladert, komt hem vanzelf tegen. Daarna staat hij in het rijtje. Code: `sXzoyc` in `src/main_menu.c`.
- **Nog open:** eigen aftiteling. In teksten met een geslacht telt Xzoyc als man (keuze Claude).
- Regels van Jordi: elke Gemini-prompt alleen in de Gemini-balie (30 dec), alle versies op één vel tonen, geen poses die op elkaar lijken, elke protagonist houdt zijn eigen tas.
- Controle per beeld: ogen, mond en buitenrand op 64×64 nakijken (`docs/lessen/GRAPHICS.md`); een technische fout herstellen, outfit en pose met rust laten.

**Jordi, letterlijk:** "Ik wil iig voor de protag 4 mogelijke mannen en 4 mogelijke vrouwen, beide blond haar, blauwe ogen, witte huid, zwarte huidskleur en haren, meer afro zuid amerikaans uiterlijk, wat meer mestizo of hoe ze dat in zuid amerika noemen en wit met bruine haren en groene ogen. Het moeten geen pallette swaps worden en ik heb front, back en overworld nodig." · "als secret character een alien toevoegen, die je dan als een soort geheim kan ontdekken in het begin (dus voordat je character en naam gekozen hebt al)" · "ik ben niet goed in gedetailleerd menselijke characters te designen, wordt vaak te saai".

Vast uit `VERHAAL.md`: dertiger uit Castelia City, kantoorbaan opgezegd, nooit gereisd, weet weinig van natuur; alle keuzes dezelfde achtergrond.

## Namen (gestart 30 dec)
Max. 7 tekens (`PLAYER_NAME_LENGTH`). Jordi, 30 dec, letterlijk: "Vrouw met de baret noemen we Ophélie. De man met de gele muts zat ik aan Juninho te denken. De alien krijgt een niet-mensen naam. Vlechten een latina naam, sombrero ook een spaanstalige naam"

| Protagonist | Naam |
|---|---|
| vrouw met de baret | **Ophélie** |
| man met de gele muts | **Juninho** |
| alien | **Xzoyc** (Jordi, 30 dec) |
| vrouw met de vlechten | **Selena** (Jordi, 30 dec) |
| man met de sombrero | **Eduardo** (Jordi, 30 dec) |
| man met het vissershoedje | **Carlos** (Jordi, 30 dec) |
| vrouw met de rugzak | **Donna** (Jordi, 30 dec) |
| blonde vrouw | **Kylie** (Jordi, 30 dec) |
| blonde man | **Mads** (Jordi, 30 dec, naar Mads Mikkelsen) |

**Inspiratie (Jordi, 30 dec: "had een beetje inspiratie bij bekende mensen gezocht"):** Mads = Mads Mikkelsen, Donna = Donna Summer, Kylie = Kylie Minogue, Selena = de zangeres Selena (Quintanilla; Jordi hoorde haar in Peru), Juninho = Juninho Pernambucano. Carlos, Eduardo en Ophélie klonken gewoon lekker; Ophélie was de eerste die Jordi bedacht. Alleen de naam; de ontwerpen blijven zoals ze zijn.

### Keuzelijst in het naammenu
Voorstel Claude; Jordi (30 dec): "zuri mag nog vervangen worden", daarna "Naomi is goed". Volgorde: "New name", de eigen naam, drie suggesties; leeg invoerscherm = de eigen naam.

| Eigen naam | Suggesties |
|---|---|
| Mads | Mikkel, Björn, Anders |
| Eduardo | Esteban, Javier, Paco |
| Juninho | Thiago, Caio, Romário |
| Carlos | Diego, Rafa, Hugo |
| Kylie | Britt, Daisy, Tess |
| Donna | Imani, Naomi, Cleo |
| Selena | Nayra, Camila, Ximena |
| Ophélie | Colette, Margot, Amélie |
| Xzoyc | Zuvo, Oolu, Human |

Gebouwd in `src/main_menu.c` (30 dec).

## Oordeel ronde 1 (Jordi, 22 dec; beelden in `r1/`)
M2: "die gast lijkt echt 100% op een andere game character en kan mn vinger niet erop leggen wie, maar teveel." V1 en M2: "Zijn ook beide een beetje saaie designs, pokemon gaat vaak wat gekker met de fashion". De ontwerpen van ronde 1 (gewone kleding met een accessoire) zijn vervallen.

## Voorstel Claude, ronde 2 (open tot Jordi kiest; namen zijn werktitels)
Zelfde rode draad (verkeerd voorbereid), maar nu is het reisding de hele outfit in plaats van een accessoire: een vreemd groot silhouet, twee felle kleuren en iets asymmetrisch.

| Nr | Uiterlijk (Jordi) | Werktitel | Haar | Outfit | Kleuren |
|---|---|---|---|---|---|
| V1 | blond, blauwe ogen, wit | De Koffer | bob, een kant kort en een kant lang met scherpe punt | cape als een harde geribbelde koffer, hoekbeschermers als schouders, rits als riem, bagagelabels als oorbellen, plateaulaarzen met wieltjes | rood, crème |
| M2 | zwarte huid en haren, Afro-Zuid-Amerikaans | De Jetlag | scheve hoge flat-top | reiskussen als reusachtige kraag van een kort jack, slaapmasker op het voorhoofd, wijde satijnen pyjamabroek, pluizige plateausloffen | turquoise, roze |
| M1 | blond, blauwe ogen, wit | De Overpakker | omhooggewaaide kuif | harnas van riemen en opgerolde matten, afritsbroek met een pijp eraf, rugzak als een toren | kobalt, limoen |
| M3 | mestizo | Geen Bereik | grote golvende kuif, krulsnor | gilet met hoge puntkraag als antennes, telefoonkrulsnoer als sjerp, lieslaarzen | bordeaux, mint |
| M4 | wit, bruin haar, groene ogen | De Toerist | wilde krullen onder een enorme strohoed | wijde tuniek met een reuzenbloem, opklapbrilglazen, sokken tot de knie in kantoorschoenen | koraal, bladgroen |
| V2 | zwarte huid en haren, Afro-Zuid-Amerikaans | De Première | enorme ronde afro met een halve-zonvizier | ballonmouwen, broekspijpen als klokken met plooien in een andere kleur | paars, oranje |
| V3 | mestizo | De Plattegrond | heel lange paardenstaart in segmenten met ringen | jas in zigzagplooien als een uitgevouwen landkaart, een mouw, kraag als een papieren vliegtuigje | zeegroen, wit |
| V4 | wit, bruin haar, groene ogen | De Regenjas | knot met een reuzenpotlood erdoor, sproeten | regenjas als een opengeklapte paraplu met geschulpte rand, veel te grote laarzen | geel, hemelsblauw |

**Alien, "De Bezoeker":** doet alsof hij gewoon van kantoor in Castelia komt en niemand in de wereld zegt er iets van. Veel te groot pak met bungelende mouwen, das verkeerd om, bezoekerspasje. Rond hoofd met twee enorme ronde ogen op een dun nekje, los geïnspireerd op de Nazca-lijn "El Astronauta". Huid lichtlila.

**Ontdekken (voorstel):** op het titelscherm beweegt 's nachts soms één ster verkeerd. Druk je dan op een knop (niet Start of A), dan landt hij en staat de alien als extra keuze bij de personages.

## Meting ronde 1: importeerbaar? (`meting/meet.py`, beeld `meting/r1_op_64.png`)
- Zuiver raster van precies 8 beeldpixels; figuren 109–124 eigen pixels hoog, dus twee keer zo fijn als GBA. Halveren geeft front 55–57 hoog (Brendan en May: 55) en 14–15 kleuren: technisch importeerbaar.
- Verlies bij halveren: gezicht (ogen worden vlekken), handen en Poké Ball. Daarnaast doffer van kleur dan Brendan en May, zachtere omlijning, en de rug van verder weg getekend (kop kleiner, tot onder de heup).

## Oordeel ronde 2 (Jordi, 22 dec): gym leaders, geen protagonisten
"ik wil deze ontwerpen wel behouden, al zijn dit geen protags, gemini vond ze zelf gym leaders en daar zouden ze idd beter voor in aanmerking komen, al vind ik de dame meer dan de man, welk type zou bij haar kunnen passen?"
- **30 dec, Jordi: "De koffer en jetlag hoeven we geen gymelader te maken".** De ontwerpen blijven bewaard zonder rol; de regels hieronder over een type zijn vervallen.
- V1 (De Koffer) en M2 (De Jetlag) blijven bewaard als kandidaat-gym leader; V1 heeft de voorkeur. De acht protagonistplekken zijn weer open; ontwerpen van ronde 2 zijn te veel gym leader.
- Type V1: **geen Bug (gym 6) en geen Fire (gym 3)** (Jordi: "nee ze past niet bij deze twee gyms", "maar we bewaren het design"). Voorstel Claude: Steel (Elite 4), dan mag het kofferidee blijven; type open.
- **Wat elk personage nodig heeft (Jordi, 22 dec):** "werp bewegingen alleen voor protags en allies". Gym leaders en andere tegenstanders: front en overworld.

## Meting ronde 2b: importeerbaar (`omzet.py`, resultaat `r2/uit/`, vel `r2/uit/vel.png`)
Jordi: "voordat we iets over de sprites designs zeggen, kan je iets met de sprites op technisch vlak?" (over het ontwerp nog geen oordeel).
- Zuiver raster van 80×80 (12,8 beeldpixels per pixel). Natief: V1 front 55×70, rug 70×67; M2 front 38×74, rug 63×66.
- Naar 64×64 en 15 kleuren zonder hertekenen: losse rijen/kolommen geschrapt, gezicht en Poké Ball-hand beschermd. V1 front 49×62, M2 front 33×62; ruggen onderaan 2-3 rijen geknipt, V1-rug 6 kolommen smaller.
- Rug krijgt een eigen palet (front en rug apart op 15 kleuren).

## Overworld De Koffer en De Jetlag (Gemini, 22 dec)
Jordi: "ze zijn te groot of niet?" Gemeten (`ow_raster.py`): zuiver raster, maar 18×28 en 17×31 pixels; Emerald-gym leaders zijn 14×20 à 21 in een vak van 16×32. Passend gemaakt (`ow_omzet.py`) tot 16×22 en 16×23 door rijen en kolommen te schrappen, hoofd en ogen heel: `r2/overworld/vel.png`, `*_standen.png`. Jordi: "dat is best goed gelukt".
Tweede proef van Jordi (b): "met alleen norman/flannery en de tekst". Natief 19×26 en 18×32, ook ingekort (`r2/overworld/vel_a_b.png`). Ogen en lijnen zijn bij b meer Emerald, maar het personage klopt niet: De Jetlag kreeg een lichte huid en verloor de oogjes op zijn masker, de cape van De Koffer hangt achter haar rug in plaats van om haar schouders. Advies Claude: a (met eigen sprites). Proef c (alleen Flannery/Norman, personage voluit in de tekst): `r2/overworld/vel_abc.png`. De Koffer c 18×32 natief: cape, schouderblokken en gekleurde benen kloppen, maar er moeten 10 rijen uit. De Jetlag c is dubbel zo fijn getekend (34×62) en verliest bij halveren de haarband achter en de broekstreep. Jordi: "gok dat dit de minste van de 3 is". Jordi na het vel: De Jetlag c "het meest uit verhouding, te breed ten opzichte van de lengte en mist detail, B is erg netjes imo, A lijken de schouders en arm afgeknipt?"; De Koffer "is A het beste in verhouding lijkt het op. alleen met de handen onderin ietwat afgeknipt". Klopt: de inkorting haalde de kolom met bovenarm en hand weg.
Versie 2 (`r2/overworld/vel_v2.png`, `*_v2_standen.png`): kolommen uit het midden, armen en handen heel, 24 en 25 hoog. Extra: De Jetlag b met de donkere huid van a (`m2b_v2_huid_standen.png`, alleen palet). Advies Claude: De Koffer a, De Jetlag b met donkere huid. Keuze wacht op Jordi, dan loopframes.
Jordi over v2: "schouders lijken bij A wederom afgekapt", "a lijkt wel goed bij de vrouw, al is ze wat smal nu? en de man is ietwat gek qua verhouding? ze zijn ook allemaal langer dan norman en flannery?" Versie 3 (`ow_v3.py`, `r2/overworld/vel_v3.png`): vak 32x32, geen kolommen weg, geen trapje van schouder/arm weg; lang (24/26) en kort (22/23). Gemeten: 208 van de 239 staande mensen in de repo zijn 19-21 hoog, breedte 14 (120x) of 16; alle gemeten gym leaders/Elite Four 19-21; uitschieters N 29, Ghetsis 26, Colress 25. Jordi: N, Ghetsis en Colress komen niet uit Gen 3, "dus dan zijn deze nog niet goed genoeg": maat is 19-21 hoog, 14-16 breed. Proef d in `PROMPTS.md` volgt de opzet van de Hiker (die kwam op 14x21 uit Gemini): één Emerald-persoon in drie vakken van 16x32.
**Resultaat proef d:** allebei meteen 14x21 op een zuiver raster (22,2 beeldpixels). `ow_d.py` neemt elke pixel over (15 kleuren) en maakt de zes loopframes: `r2/overworld/v1d_overworld.png`, `m2d_overworld.png` (144x32, klaar voor de game), vellen `vel_d.png` en `vel_d_emerald.png`, `loop_d.gif`. Enige ingreep: de oogjes op zijn slaapmasker van halve naar hele pixels. Wacht op Jordi; nog niet in de ROM.

## Ronde 3 (22 dec): ideeën van Jordi
Claude's eerste acht voorstellen (De Kraag, De Tuinbroek enz.) zijn vervallen: "ah ik wilde eigenlijk zelf met ideeën komen". Jordi, letterlijk:
- M1: "blonde man met blauwe ogen in shorts, lange sweater met cappuchonmet daaroverheen een soort van voetbalshirt in opvallende kleuren aan (fictief ontwerp), petje achterstevoren, kuifje eruit, sneakers met veters los en backpack over 1 schouder"
- M2: "mestizo met soort van fashionable cowboy hoed, niet praktisch ogende trui met rafels, ripped jeans en slippers, zelfverzekerde look en halflang haar, gym bag over 1 schouder"
- M3: "zwarte man met zwart kort haar, beanie half op zijn hoofd, zodat je nog een stukje haar kan zien, nette kleding, beetje business casual maar dan net wat meer anime stijl want het is pokemon, en makkelijk genoeg om in te reizen, ook business casual tas in 1 hand en in de ander gooit die net zelfverzekerd een pokeball de lucht in, draagt nette trenchcoat"
- M4: "Witte man met bruin haar, bucket head, hawaii blouse met een knoopje teveel open, linnen broek, sandalen, echt overdreven zomerse outfit en een tote bag"
- Vrouwen: "mag jij kiezen, maar geef ze goede opvallende fashion keuzes, echt goed gekleed maar dan diverse stijlen". Claude: V1 blond roze oversized pak; V2 zwart glamoureuze seventies met grote afro; V3 mestiza rood motorjack; V4 bruin/groen groene cape met baret.
- Alien: "daar pakken we het geschrapte cosmic/normal sigilyph counterpart en daar maken we een trainer van, dus die maken we iets beter een trainer sprite, die hoeft dus niet meer precies hetzelfde ontwerp te hebben" (`../nazca_astronaut/`, laatste stand r17). De Bezoeker is vervallen.
- Kleuren van de mannen zijn van Claude. Prompts en bijlagen: `r3/PROMPTS.md`, `r3/maak.py` (vakkenrecept). De rugprompt met vier vakken is nog niet bewezen.

### Fronts v1 (23 dec)
- Alle negen fronts binnen: `r3/<m1..m4,v1..v4,alien>_front_v1.png` (Gemini) → `_front_64_v1.png` (64×64, 15 kleuren, via `r3/front.py`; vellen `r3/vel_front_*.png`). Raster 15,05, 55–60 px hoog, alles binnen het vak.
- Jordi over de mannen: "Ze hebben nu ewl allemaal precies Brendan's pose" / "niet per se negatief hoor" / "maar check eerst of deze goed zijn". Mannen, eindoordeel: "ja dus de poses van de mannen zijn eigenlijk het enige ding"; nieuwe poses via `r3/PROMPTS_POSE.md`.
- Jordi over de vrouwen en de alien (23 dec): "ik vind de vrouwen designs een beetje saai, op de baret na, maar die lijkt wel heel erg op sword/shield, maar doe alsnog checken of ze kloppen. Als de alien erdoorheen komt dan is die wat mij betreft goed". **Alien goedgekeurd** (technische controle gehaald). Vrouwen kloppen technisch, maar het ontwerp gaat opnieuw: "nee doe ik morgen wel" (Jordi).
- Eindoordeel per ontwerp (Jordi, 23 dec): "blonde man is wel mislukt he, zwarte vrouw ogen ook, baret, zwarte man en alien vind ik de beste, bruine haren man ook wel, maar het design is net wat te saai". Dus: V4, M3 en alien = beste; M1 opnieuw; V2 alleen de ogen; M4 uitbundiger. Prompts: `r3/PROMPTS_V2.md`. V1, V3 en M2 niet genoemd.
- Claude: M1 en M4 hebben vrijwel dezelfde houding; de slippers van M2 lezen als blote voeten of dichte schoenen. De rest klopt met de beschrijving.

## Ronde 4 (23 dec): zes ontwerpen opnieuw
Jordi, letterlijk (op de vraag wat er met de cowboy, het roze pak en het motorjack moest gebeuren: "Ja opnieuw."):
- M1: "De blonde man mag iets unieker eruit zien. Iets meer als een pokemon trainer."
- M2: "De cowboy mag wat meer zuid Amerikaans eruit zien, dus ook een hoed die wat meer in colombia voor komt en ietsje interessantere kleding, wel zelfde idee."
- M4: "Die gast met de Hawaii blouse mag ook iets unieker, iets relaxter nog, geen onder shirt, iets meer free spirit idee"
- V3: "De Latina dame mag twee vlechtjes hebben naar beide zijkanten diagonaal gericht. En dan zo'n soort bont puffer die open is tot boven de navel met een topje eronder, zelfverzekerde speelse pose, lange broek met pumps eronder"
- V1: "De blonde dame draagt een off shoulder top, space buns als haar met roze highlights, rokje en gympen, tas over 1 schouder en een pose met de hand met pokeball een beetje open, hoofd meer diagonaal gericht naar de verre schouder"
- V2: "De zwarte dame heeft krulletjes in een soort knot, dus geen volledige afro, maar zeker niet recht haar, draagt een blazer met hoge schouders en de onderkant van die blazer heeft een soort gordel, zakelijke skirt die erbij past en hakken."
- Allemaal: "een beetje de pokemon kant op, als in niet te regulier uitziend, stylish, leeftijd eind 20/begin 30, ze hebben allemaal ook een bag nodig in stijl voor de immersie"
- Jordi: "Beschrijf de poses ook, zodat ze niet hetzelfde zijn": elke prompt heeft een eigen POSE-regel.
- Van Claude (mag weg): alle kleuren, de soort tas, handschoenen/kniebrace/riem van M1, sombrero vueltiao en mochila van M2, schelpenketting en stoppels van M4. "Bont puffer" gelezen als nepbont. Prompts: `r3/PROMPTS_R4.md`.

### Ronde 4: oordeel en ronde 5 (23 dec)
- Jordi: "Het zijn echt precies dezelfde poses. Vgm heeft de cowboy teveel detail. De latina heeft alleen een bontkraag, maar de hele jas moest van een soort nepbacht zijn. Ben geen fan van de schelpenketting, de zwarte vrouw is net iets te zakelijk, net niet genoeg pokemon trainer protag"; en "Ik vroeg nog om dat niet te doen" (over de poses).
- Fout van Claude: de prompt vroeg de houding van de Emerald-bijlage te behouden. Ronde 5 (`r3/PROMPTS_R5.md`): alleen het eigen beeld als bijlage, nieuw bedachte houding per personage. Beelden ronde 4: `r3/*_front_v2.jpg`, vel `r3/vel_front_r4.png`.
- Cowboy r4: getekend met halve pixels (dubbel zo fijn raster), daardoor onbruikbaar op 64×64.

### Ronde 5: oordeel (23 dec)
- Jordi: "Beter. De 3 mannen vind ik prima als die kloppen. Zwarte vrouwen vraag ik me af of de ogen kloppen. Latina is perfect op de jas na en de blonde dame heeft door de pose een gek recht oog, die moet misschien meer naar links kijken. Met de jas bedoel ik bijgevoegd, maar dan niet grijs, maar lichter" (foto: korte, open jas zonder kraag, helemaal van langharig nepbont).
- Controle: alle zes op het raster, 64×64, 15 kleuren, één geheel. **M1, M2 en M4 kloppen** (`*_front_64_v3.png`). Vellen: `vel_front_r5.png` (alle versies), `vel_front_negen_r5.png`.
- Ogen zwarte dame klopten niet (halve pixels van Gemini, één oogwit weg) en blonde dame: varianten A/B/C in `vel_ogen_r5.png`, wacht op keuze. Jas: `PROMPTS_R6.md`.

- **Oogkeuze (23 dec):** Jordi: "Blond kan B goed. Zwarte dame is niet te redden ben ik bang, nieuwe prompt". Blonde dame = `v1_front_64_v3b.png`. Zwarte dame opnieuw (`PROMPTS_R6.md`): haar gezicht was 7 px breed (M3: 10), één huidtint naast zwart haar, oog tegen het haar aan.

- **Latina met nepbontjas (23 dec, `v3_front_v4.jpg`):** Jordi: "Deze is goed, alleen weet niet of ik de kleuren van de broek en schoenen er goed bij vind passen"; "Probeer wat pallette swaps en check of deze goed is". Klopt technisch (64×64, 15 kleuren, één geheel); acht kleurcombinaties in `vel_kleur_latina.png` (`kleur_latina.py`). Keuze Jordi: "Ik vind 8" → lichte jeans, crème schoenen: `v3_front_64_v4_af.png`. Daarna: "En toon nog wat donkere schoen kleuren" → `vel_schoen_latina.png` (`schoen_latina.py`). Jordi: "Cognac schoenen, kan je nog haar proberen naar links te laten kijken ook" → cognac (8e); blik links = `v3_blik_b.png`, blik rechts = `v3_schoen_e.png`, naast elkaar in `vel_blik_latina.png`. "Kan naar linksbeneden ook?" → C (`v3_blik_c.png`) en D (`v3_blik_d.png`). Keuze Jordi: "Nee a rechts is her beste" → af = `v3_front_64_v4_af.png`.

- **Zwarte dame versie 4 (23 dec, `v2_front_v4.jpg`), afgekeurd.** Jordi: "Ik ben geen fan van haar hoofd. Plus ik had voor het kapsel iets anders in gedachten. Wat meer een knot die lager zit, achter onderkant hoofd/nek en iets lichtere haarkleur. Echt wat meer Braziliaans/Colombiaanse look als ik dat goed zeg. De blik mag naar ons en nu ziet ze er te simplistisch uit in vergelijking met de anderen. De kleding is ook net teveel een onesie". Alle versies: `vel_zwarte_dame.png`; nieuwe prompt `PROMPTS_R7.md` (keuzes van Claude: crème rok met blad, open blazer met blote buik, bruine tas, geen handschoenen).

- **Zwarte dame versie 5 (23 dec, `v2_front_v5.jpg`), afgekeurd.** Jordi: "Ik vraag me of die technisch klopt. Ben toch ook niet helemaal fan van de stijl, ze valt uit de toon, huid iets te licht, beetje gekke secretaresse outfit. Laten we de outfit overboord gooien en voor iets meer stylish sportief travel wear gaan". Controle: raster goed, maar ±34 kleuren, ogen ongelijk breed (2 en 3 px), lippen vallen weg, bruine in plaats van zwarte omlijning. Nieuwe prompt `PROMPTS_R8.md`; kleuren (geel/paars), kledingstukken en houding zijn invulling van Claude.

### Zwarte dame, versie 6 (23 dec)
- Jordi: "Outfit en pose goed, maar klopt ie?" en "Haar huid mag nog wel een tint donkerder".
- Klopte niet: linkeroog 3 pixels breed en rechteroog 2, bruine in plaats van zwarte buitenrand, ±30 kleuren, lippen vielen weg bij het omzetten. Hersteld met `r3/zwarte_dame.py`; outfit en pose ongewijzigd.
- Drie huidtinten (`r3/vel_v2_v6.png`): b = Gemini, c = een tint donkerder, d = nog donkerder (dicht bij M3, voorstel van Claude). Jordi koos **C** ("C is goed"): `af/v2_front.png`.

## Techniek
- Gemini tekende ronde 1 op een raster van ±8 beeldpixels (128×128): halveren past in 64×64.
- `playerGender` blijft M/V (teksten gebruiken het overal); het uiterlijk komt in een nieuw veld achteraan SaveBlock1.
- Nodig per personage: front 64×64; rug 64×256 (stilstaan + 3 frames balworp); overworld lopen en rennen (elk 9 frames van 16×32), daarna fiets, surfen, vissen en field move.
- Keuzescherm: `src/main_menu.c` (`Task_NewGameBirchSpeech_ChooseGender`).

## Volgorde
1. Recept testen op V1 en M2, ronde 2 (`PROMPTS.md`): front, dan rug in hetzelfde gesprek.
2. Overige zes + alien met hetzelfde recept.
3. Omzetten naar sprites; overworld-prompt met onze front + rug als bijlage (`docs/lessen/OVERWORLD_WERKWIJZE.md`).
4. Keuzescherm en geheim in de ROM.
