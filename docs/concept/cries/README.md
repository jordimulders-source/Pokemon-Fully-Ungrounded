# Cries van eigen soorten

**Alle cries af (Jordi, 19 dec: "alle cries af").** Ze zitten in de ROM (via `fu_soorten.py`; gecontroleerd 21 dec).

**Regional forms krijgen geen nieuwe cries, behalve de Dustly-lijn (Dustly, Hauntflare, Gengas); Salticonda, Harpiary, Mr. Prime en DJ Rotom krijgen ook eigen cries (Jordi, 19 dec, op de vraag: "Ja eigen cries")** (Jordi, 19 dec: "helemaal goed, noteer dat regional forms geen nieuwe cries krijgen, behalve de dustly lijn, want dat zijn geen regional forms").

Gemaakt met `tools/grounded/fu_cries.py` (synthese: stem uit harmonischen onder klinkerformanten + gevormde ruis, korte galm). Formaat zoals de latere-gen-cries in de expansion: 8-bit mono 13379 Hz. Eindversies per lijn in `<lijn>/af/`.

## Starters (`starters/`, 18 dec, prototype-batch)
Jordi: "ik stel voor dat jij er een batch maakt als prototype en dat ik ga kijken wat ik ervan vind en waar nodig feedback geef". Script `tools/grounded/fu_cries_starters.py` (bouwstenen uit `fu_cries.py`, aanpak van de goedgekeurde Gnome-lijn). Luisterpagina: https://claude.ai/artifact/AtdwbWtuv9vdCFDzqU2KgU

Ronde 1 (`starters/r1/`, voorstel Claude): per lijn één motief, elke evolutie lager, zwaarder en een stap langer.
- Palpaca → Llamauler → Cholucha (Fighting): stuiterend "meh-HEH!" met een vuiststoot (kick + klapje) op de klemtoon; Cholucha "ha-ha-HA-haah!".
- Bandolingo → Coathief → Vigiloot (Dark): snel gekwetter, dan een sluwe glijder omlaag; lage brom eronder vanaf Coathief; Vigiloot met laag nagrommetje.
- Nocticue → Moonkey → Curiqui (Psychic): hoe-oe met vibrato dat omhoog glijdt, zweverige belletjes; Curiqui hoe-hoe-hoe-oeh met octaaf erboven en sterrenfonkeling (Cosmic).

Jordi over r1: "allemaal slecht. Het lijkt nu alsof je voor elke pokemon een soort muffled synth stem UHUHU sound gaat maken waardoor vrijwel elke cry hetzelfde klinkt". (Meting bevestigt: zwaartepunt van alle negen 190–475 Hz.)

Ronde 2 (`starters/r2/`, voorstel Claude): geen gedeelde generator meer; elke soort een eigen klankbron, geïnspireerd op het geluid van het echte dier, synthetisch (geen opnames, geen stem). Zwaartepunten nu 600–2100 Hz, onderlinge spectrale gelijkenis 0,67 → 0,46.
- Palpaca: nasale, piepende alpaca-"hmm" die omhoog schiet (zaag door een smal, bewegend wah-filter).
- Llamauler: rauwe balk-schreeuw (blokgolf, raspende trilling, ringmodulatie) die zakt, met een stoot.
- Cholucha: trompetterende koperachtige FM-brul met zware onderlaag, twee stoten, eindigt hoog.
- Bandolingo: hoge vogelachtige piepjes die omhoog vegen.
- Coathief: twee korte neussnuifjes + een schelle, krullende squeal.
- Vigiloot: lage purr-triller die overslaat in een snauw met korte sis.
- Nocticue: heldere fluit-hoot die omhoog glijdt, met een glans.
- Moonkey: wiebelende, zwevende "woo-oo" in twee bogen (ringmodulatie).
- Curiqui: hinnikende trilling omlaag (muriqui's hinniken als paarden) + sterrenfonkeling (Cosmic).

Jordi over r2: "wat pokemon doet is vaak een beetje geluiden namaken als de inspiratie. Bijvoorbeeld, meowscarada is een soort kat, dus heeft een soort overdreven miauwwwww, quaquaval heeft een aantal kwak achtige geluiden met wat gespetter" · "De manier waarop je de geluiden genereert is goed, maar ik vind de geluiden niet echt bij de pokemon passen." · "Palpaca moet idd een cute alpaca geluid maken, maar alpacas maken een beetje rare geluiden, dus dat mag ook licht raar zijn, palpaca zit in de buurt, maar is iets te hoog, llamauler zit qua toon hoogte goed, maar mag iets meer zo'n lachend herhalend geluid maken dat lamas doen, cholucha is iets te donker en muffled denk ik, dat kan meer een uhuuuuuu geluid zijn dat een lama maakt" · "Bandolingo klinkt bijna als een vogel, klinkt dat dier echt zo? Coathief mag wat sneakier met een soort snatch geluid alsof die iets steelt op de achtergrond, vigiloot, mag ook net wat meer op het dier lijken qua geluid en ietsje langere cry, de toon is goed. Nocticue klinkt iets teveel als een sentret oid, moonkey zit in de richting met dat zweverige, maar curiqui is bijna materiaal achtig hoe space-achtig die klinkt, dat had ook bijv in de sputnot lijn kunnen zitten, maar ik weet niet hoe de dieren in deze lijn echt klinken normaal"

Ronde 3 (`starters/r3/`): alleen het genoemde aangepast.
- Palpaca: lager; alpaca-hum met een licht rare, wiebelende piep erachter.
- Llamauler: toonhoogte gelijk; herhaalde balkstootjes "mwa-ha-ha-ha" (lama-lach).
- Cholucha: lang "uhuuuuuu" (lama-hum/alarmroep), helderder en open.
- Bandolingo: olingo's/kinkajoes piepen, schreeuwen en blaffen kort; nu zoogdier-piepjes + neus-huff + kort blafje i.p.v. vogel.
- Coathief: sluipende tipteentjes, snatch (zwiep + grijptik), dan een giechelende squeal.
- Vigiloot: zelfde toon, langer (1,6 s); purr-triller → wasbeer-gekwetter (chitter) → grom-sis.
- Nocticue: nachtaap-hoots, laag en rond ("hoo-HOOP") i.p.v. de hoge fluit.
- Moonkey: ongewijzigd (r2).
- Curiqui: aardse paarden-hinnik zonder ruimte-effecten, kort proestje aan het eind.

Jordi over r3: "curiqui mag best dat paard gehinnik met wat space geluiden erachter, maar dat was het net niet, dus doe dat nu wel, cholucha prima, maar mag wat zwaarder in toon worden, dus niet 1 consistente toon de hele tijd, maar dat die gedurende de cry iets zwaarder wordt, coathief tof maar ik hoor de snatch niet, de rest vind ik prima"

Ronde 4 (`starters/r4/`, alleen deze drie; de rest blijft r3):
- Curiqui: hinnik van r3 vooraan + space-laag erachter (zwevende ringmodulatie en fonkeling, ±35%).
- Cholucha: r3, maar wordt zwaarder in de loop van de cry: toon zakt (340 → 200 Hz), wah sluit, onderoctaaf en vervorming groeien (zwaartepunt per derde 1529 → 1276 → 664 Hz).
- Coathief: snatch luider en langer (zwiep + "fwip"-glijder + harde "tsjak"), nu even luid als de gil (r3: een derde).

Jordi over r4: "zelfde issues nog, cholucha cry wordt iets te zwaar en net te vroeg afgekapt, ik hoor geen snatch (misschien gebruik je het verkeerde geluid) en het gefonkel komt te laat"

Ronde 5 (`starters/r5/`):
- Cholucha: wordt nog steeds zwaarder, maar minder ver (eindtoon ±255 i.p.v. 200 Hz, half zoveel onderoctaaf, minder vervorming) en langer (1,8 s) met een rustige uitklank.
- Coathief, twee snatch-geluiden: **A** = "yoink" (snelle fluit omhoog + plop), **B** = harde zwiep (ruis die snel omhoog veegt) + grijpklikjes; de gil komt pas na een korte stilte. Oorzaak gevonden: het filter van de zwiep werd boven ±3 kHz numeriek instabiel (zie `docs/lessen/CRIES.md`).
- Curiqui: fonkeling hoger en luider, vanaf het begin (eerste 0,6 s) i.p.v. willekeurig verspreid; space-laag zwelt meteen aan.

Jordi over r5: "ja de zwiep, curiqui cry is nog wat te kort, cholucha prima". Gekozen: Coathief B (zwiep), Cholucha r5.

Ronde 6 (`starters/r6/`, alleen Curiqui): hinnik 1,1 → 1,7 s (geheel met galm 2,0 s), space-laag en vroege fonkeling als r5.

**Goedgekeurd (Jordi, 18 dec: "Ja naar af"): `starters/af/`** = Palpaca, Llamauler, Bandolingo, Vigiloot, Nocticue, Moonkey uit r3; Cholucha uit r5; Coathief = r5-B (zwiep); Curiqui uit r6. Nog niet in de ROM (stappen onder de Gnome-lijn).

## Batch 2 (`batch2/`, 18 dec): Cuyby, Cuychu, Tillegs, Harvestilt, Kiskiddo, Princadee, Sunperor, Zapacha
Jordi: "volgende batch cries". Volgorde van NAMEN.md na de starters. Script `tools/grounded/fu_cries_batch2.py`, aanpak van de goedgekeurde starters (geluid van het echte dier overdreven, eigen klankbron per soort, typelaag erachter). Luisterpagina: https://claude.ai/artifact/S7Qd6MZQD9h7moCrrHdLep

Ronde 1 (`batch2/r1/`, voorstel Claude, niet beluisterd, alleen spectrogram):
- Cuyby: cavia-"wheek": "wiek-wiek-WIEEEK!" (FM-fluitgil die omhoog schiet), 1,1 s.
- Cuychu: lager en langer; cavia-rumble (lage ratelende pulsjes) → volle wiebelende gil → rumble; stro-geknisper erachter (hooiberg), 1,5 s.
- Tillegs: langpootmug: dunne, wankele vleugelzoem die zenuwachtig omhoog bibbert, tikkende pootjes, "iep!" van schrik (bang, misbegrepen), 1,2 s.
- Harvestilt: hooiwagens zijn stil, dus het landbouwvoertuig: tuffende motor slaat aan, zware lage zoem, vier stampende poten in de aarde (ploegen), 1,7 s.
- Kiskiddo: de kiskadie roept zijn naam: "kis-ka-DEE!" (twee korte fluitjes + lange uithaal), 1,1 s.
- Princadee: koningstiran-gekwetter "pip-pip-pip" → lange triller; Fire: knetteren + opflakkerende vlam, 1,4 s.
- Sunperor: bergcaracara: schorre kakel-reeks "kra-kra-kra-KRAAAH" (blokgolf met raspende ruis-AM); zonnegloed (warm zwevend akkoord, Psychic) + vlam, 1,9 s.
- Zapacha: viscacha-alarmroep: nasale "kwiek!"-piepjes (smalle pulsgolf, eigen bron, geen fluit), laatste lang met een hikje; vonkjes (Electric), 1,1 s.

Jordi over r1: "op zich prima, maar ze maken bijna allemaal dezelfde melodie?" (zes van de acht: kort-kort-LANG omhoog).

Ronde 2 (`batch2/r2/`): elk een eigen ritme/toonverloop; Kiskiddo ("kis-ka-DEE", de echte roep), Tillegs en Harvestilt blijven r1.
- Cuyby: één doorlopende gil die in drie traptreden omhoog springt ("wieee-EEE-IEEEK!").
- Cuychu: rumble → één lange gil die hoog inzet en langzaam omlaag zakt → rumble eronder door.
- Princadee: omgekeerd: eerst een lange triller die omlaag duikt, dan twee harde "pip! pip!".
- Sunperor: één doorlopende ratel-kakel als boog (omhoog, dan zakken), ratelen vertraagt naar het eind.
- Zapacha: eerst één lange, vallende "KWIEEEK", dan een struikelend "kwi-kwi-kwi-kwi" steeds lager.

Jordi over r2: "allemaal prima, al vind ik cuyby en cuychu iets teveel als vogels klinken". Princadee, Sunperor, Zapacha uit r2 en Kiskiddo, Tillegs, Harvestilt uit r1 zijn dus prima.

Ronde 3 (`batch2/r3/`, alleen Cuyby en Cuychu): melodie van r2, maar knaagdier-piep i.p.v. fluit: zaag met ruwe ondertoon (halve toon die aan- en uitgaat), vaste nasale resonantie ("ie"), kleine haperingen in de toon.

Jordi over r3: "cuyby is wat té voor een early route knaagdier".

Ronde 4 (`batch2/r4/`, alleen Cuyby): zelfde knaagdier-piep, kleiner: 0,65 s i.p.v. 1,0 s, twee kleine treetjes omhoog i.p.v. drie grote sprongen, minder ruwe ondertoon en vervorming, zachter einde.

Jordi over r4: "het klinkt nog niet genoeg als een cavia he, mag nog korter".

Ronde 5 (`batch2/r5/`, alleen Cuyby, 0,5 s): de echte cavia-"wheek" nagedaan: begint laag en glijdt steil omhoog ("oe-ìèk"), houdt kort de hoge toon vast en knakt een fractie omlaag; twee keer kort achter elkaar (0,13 + 0,2 s), een klein beetje lucht bij de aanzet. Geen traptreden meer.

**Goedgekeurd (Jordi, 19 dec: "goed zo, zet batch 2 naar af"): `batch2/af/`** = Cuyby r5, Cuychu r3, Kiskiddo/Tillegs/Harvestilt r1, Princadee/Sunperor/Zapacha r2. Nog niet in de ROM (stappen onder de Gnome-lijn).

## Batch 3 (`batch3/`, 19 dec): Hummlet, Soulibri, Picapau, Picaraio, Pupoodle, Purrpillar, Lanymph, Bootoo
Jordi: "tijd voor de volgende batch cries". Volgende acht in NAMEN.md na batch 2 (de legendaries lopen in een ander gesprek). Script `tools/grounded/fu_cries_batch3.py` (aanpak van de goedgekeurde batches; nieuw: bandbegrensde zaag/blokgolf `bl_saw()`/`bl_sq()`, zie `docs/lessen/CRIES.md`). Luisterpagina: https://claude.ai/artifact/RfQd5MsFYE5HD1E6wXwuCc

Ronde 1 (`batch3/r1/`, voorstel Claude, niet beluisterd, alleen spectrogram); elk een eigen ritme:
- Hummlet: kolibrievleugelzoem (de "hum") zwelt aan, dan een struikelend "tsi-tsi-tsi-tsip" dat zakt, 0,85 s.
- Soulibri: krakerig kolibriegekwetter, dan één ijle spookfluit die golvend omlaag zweeft; vleugelzoem blijft eronder hangen (zweeft stil), 1,7 s.
- Picapau: versnellende roffel op hout met vonkjes, dan één schelle nasale "kie-EW!" die omhoog knikt, 1,2 s.
- Picaraio: lachende spechtroep "kie-ke-ke-ke-ke" die steeds lager tuimelt, donderslag als slot, trage roffel erachter, 1,8 s.
- Pupoodle: één schel poedelpup-"yip!", dan een klein jankend piepje dat wiebelend wegzakt; knabbelende rups erachter, 0,8 s.
- Purrpillar: doorlopend kattenspinnen (laag, mysterieus) dat eindigt in een rollend vraagtrilletje "brrrp?" omhoog; pluisgeritsel en een paar zachte feeënbelletjes, 1,4 s.
- Lanymph: zacht motgefladder zwelt aan uit het niets, daaruit één lange ijle poedelhuil die stijgt en weer zakt; feeënstof, 2,1 s.
- Bootoo: plotseling één harde, rauwe potoo-brul "BWAAARR" die zakt (de echte roep van de great potoo is berucht eng), ijle dalende spookfluit erachteraan, 2,0 s.

## Batch 4 (`batch4/`, 19 dec): Sloshie, Saunowman, Yetitowel, Stinkling, Hoatoxin, Grainglass, Brainglass, Mainglass
Jordi: "we gaan meer cries bouwen, ga ongeveer in het midden verder" (= midden van NAMEN.md: sneeuwmonster-, hoatzin- en zandloper-lijn). Script `tools/grounded/fu_cries_batch4.py`, aanpak van de goedgekeurde batches (geluid van de inspiratie overdreven, eigen klankbron én eigen ritme per soort, typelaag erachter; vroege soorten kort en klein). Luisterpagina: https://claude.ai/artifact/VKSWWwZTHN2hsgHX4VvUoC

Ronde 1 (`batch4/r1/`, voorstel Claude, niet beluisterd, alleen spectrogram):
- Sloshie: twee waggelstapjes in knerpende sneeuw, dan een kort koud pufje (fluitende luchtstroom) dat omhoog gaat en knakt; ijskrakjes erachter, 0,9 s.
- Saunowman: tok van de houten emmer, stoom sist op de gloeiende stenen, dan één lange tevreden "zucht" (warme zaag, filter sluit) die rustig omlaag zakt, 1,7 s.
- Yetitowel: groot en gevaarlijk: ruwe brul die aanzwelt en omhoog gaat, dan een gemoedelijk "ho-ho-ho" (drie lage borststootjes, hij is vriendelijk); stoom en knappende stenen erachter, 2,2 s.
- Stinkling: hoatzins kwaken hees (geen zang): vier hese kwaakjes (klikjestrein door twee resonanties) die steeds sneller en hoger worden, dan een piepend snakje, 1,0 s.
- Hoatoxin: sis door het snavelmasker, dan één lange krakende kras die vertraagt en omlaag zakt; zuur borrelt na, 2,0 s.
- Grainglass: zand rinkelt, twee klopjes van binnenuit tegen het glas, dan een wiebelende glasharmonica-toon (op-neer-op): er zit iets in, 1,1 s.
- Brainglass: het glas barst (krak + springende scherfjes), zand stroomt; een vragende FM-toon omhoog ("?"), dan een felle steek ("!"), 1,5 s.
- Mainglass: zandhoos (rondcirkelende ruis) zwelt aan, de djinn zwiept eruit als grote glazige toon (omhoog, zakt, nog hoger), zand rinkelt neer, 2,3 s.

Jordi over r1: "ik vind alleen sloshie goed, Saunowman moet veel relaxter klinken, met een korte ow, alsof die gewoon aan het chillen is met wat gloeiende stenen. en yetitowel trekt dat helemaal naar het extreme. Stinkling moet een paar korte krgrghhrgh als een klein smerig vogeltje. Hoatoxin prima maar meer poison gebubbel. Grainglass moet eerst het geluid van snel lopend zand zijn en dan een kort geluidje daarna, dat zand wordt steeds aanweziger bij brainglass en mainglass. Brainglass is gewoon puur lopend zand en dan zon gloeilamp geluidje alsof die een idee heeft. Mainglass is een combi van lopend zand en wat genie geluids effecten, die mag best 3 sec duren"

Ronde 2 (`batch4/r2/`, Sloshie = r1 erbij gekopieerd):
- Saunowman: zacht sissende gloeistenen (geen harde opgieting, geen emmertok meer) en één korte, lome "ow" (zaag, filter gaat even open en valt dicht) omlaag, 1,5 s.
- Yetitowel: hetzelfde naar het extreme: diepe, heel lange, lome "OOOOW" (150 → 95 Hz) die ver wegzakt; stenen sissen en knappen volop, 2,6 s.
- Stinkling: drie korte "krgrghhrgh's": hese kwaakbron met een natte gorgel-ratel (30–40 Hz), elk iets anders, 1,0 s.
- Hoatoxin: r1 (sis + lange krakende kras), gif borrelt nu de hele cry door (dichte lage + hoge bellen) en blijft na, 2,2 s.
- Grainglass: eerst snel lopend zand (gestage "sssh"-stroom + korrels), dan een kort glazig geluidje, 1,1 s.
- Brainglass: puur lopend zand (meer dan Grainglass), dan een gloeilamp-geluidje (klikje + heldere "ting" die omhoog glanst), 1,5 s.
- Mainglass: zand loopt de hele tijd en is het meest aanwezig; genie-effecten: magische belletjesglissando omhoog, "poef", zwevende djinn-toon met glans, glissando omlaag, 3,1 s.

Jordi over r2: "saunowman mag iets langer het gloei geluid, yetitowel ook, stinkling mag iets meer krgkrg keel geluid, iets minder vol, Grainglass iets minder hard zand en iets langer, de brainglass bliep is te mechanisch en niet genoeg tekenfilm oh ik heb een idee lightbulb. Mainglass bijna goed, maar je doet dezelfde uhhhhhuuuh als bij de meeste cries, dat is geen genie" (Hoatoxin r2 geen punten).

Ronde 3 (`batch4/r3/`, Sloshie r1 en Hoatoxin r2 erbij gekopieerd):
- Saunowman: r2, gloeistenen langer (sissen voor en na de ow), 2,1 s.
- Yetitowel: r2, gloeistenen langer (sissen en knappen ver na de OOOOW), 3,2 s.
- Stinkling: dunne "krgkrg": losse droge keelklikjes die je apart hoort, hoogdoorlaat (minder vol), 1,0 s.
- Grainglass: zand zachter (half zo luid, minder korrels) en langer (0,85 s), dan hetzelfde glasgeluidje, 1,4 s.
- Brainglass: tekenfilm-idee i.p.v. de bliep: fluitje dat omhoog schiet + warme "pling" met vibrato en drie fonkeltjes, 1,9 s.
- Mainglass: de djinn-toon (de "uhhhhhuuuh") eruit; in de plaats een rondwervelende wolk magie-belletjes tussen de glissando's, 3,1 s.

**Goedgekeurd (Jordi, 19 dec: "zet batch 4 naar af"): `batch4/af/`** = Sloshie r1, Hoatoxin r2, Saunowman/Yetitowel/Stinkling/Grainglass/Brainglass/Mainglass r3. Nog niet in de ROM (stappen onder de Gnome-lijn).

Jordi over r1: "wat is dat gebrom bij hummlet en soulibri? Soulibri mag iets langer ook qua cry. Picapau en Picaraio super cool idee, maar zou grappig zijn om de cries qua vorm iets meer op pikachu en raichu te laten lijken, maar wel met het soundfont dat je nu doet. Pupoodle moet lekker cozy klinken alsof die een beetje aan het schuifelen is met die dikke vacht, purrpillar ook, maar net ietsje kruiperiger en viezer. Lanymph mag echt een lange cry, wat meer fairy cryptid achtig, maar uitbouwend uit de huidige basis. Bootoo mag nog iets mysterieuzer/ghost achtiger, iets hoger en iets minder luid". (Het gebrom was de vleugelzoem: een lage toon van ±75 Hz.)

Ronde 2 (`batch3/r2/`, alle acht):
- Hummlet: zelfde tsips; gebrom vervangen door luchtig, hoog vleugelgeruis.
- Soulibri: zonder gebrom, langer (2,5 s): spookfluit zweeft in twee golven omlaag.
- Picapau: vorm van Pikachu, "pi-ka-CHUUU" (twee korte lettergrepen + een lange die omhoog buigt en zakt), in de spechtroep-klank van r1; korte roffel vooraf, vonkjes.
- Picaraio: vorm van Raichu, "rai-CHUUU" (korte zware lettergreep + lange die hoog inzet en ver zakt), lager; donderslag als slot.
- Pupoodle: cozy: schuifelt in de dikke vacht (zachte warme zwiepjes), een warm zacht "yip", tevreden dalend piepje.
- Purrpillar: ook schuifelend, maar kruiperiger en viezer: korrelig, ongelijk spinnen, trage kruipstappen, natte smakjes, sluw trilletje omhoog en terug.
- Lanymph: uitgebouwd uit r1, 3,7 s: zelfde fladderen en huil, dan een tweede, hogere huil, een verre ijle echo van de huil (cryptid in de mist) en dwarrelend feeënstof.
- Bootoo: spookfluit vooraf, de roep hoger (330–420 Hz i.p.v. 240–300) en minder rauw, lange spookgalm, ±40% zachter.

Jordi over r2: "purrpillar moet die kreet aan het einde weg, dat moet gewoon viezig gerommel alleen zijn, picapau en raio zijn minder goed, de goede dingen die je deed zijn weg en hoor er nog steeds geen pikachu of raichu in". Hummlet, Soulibri, Pupoodle, Lanymph en Bootoo: geen opmerking (r2 blijft).

Ronde 3 (`batch3/r3/`, alleen deze drie):
- Picapau: r1-basis terug (volle versnellende roffel met vonken), dan "pi-ka-CHUUU" herkenbaarder: medeklinkers (p-klikje, harde k, "tsj"-sis) en de klinkers i / a / oe als bewegend filter op de spechtklank.
- Picaraio: "rai-CHUUUU" (rollende r, a die naar i glijdt, tsj-sis, lange lagere CHUU die ver zakt), die uitbreekt in de lachende "ke-ke-ke-ke" van r1; donderslag, roffel en vonken erachter zoals in r1.
- Purrpillar: r2 zonder de kreet: alleen viezig gerommel (korrelig spinnen, kruipende schuifelstappen, natte smakjes).

Jordi over r3: "ben je maar wat aan het doen met picapau en raio of ben je het echt aan het baseren op de chu's?" (r2/r3 waren gebaseerd op de anime-stem uit het geheugen, niet op de echte cries) · "ja dat was het hele idee".

Ronde 4 (`batch3/r4/`, Picapau en Picaraio): vorm gemeten op `sound/direct_sound_samples/cries/pikachu.wav` en `raichu.wav` (sterkste toon per 20 ms; alleen de vorm, niets geknipt), in de spechtklank; toonverloop van het resultaat nagemeten.
- Pikachu gemeten (0,78 s): lage zoem glijdt omhoog 120 → 300 Hz, hoge piek ±900–1060, dipje 760 → 460 → 620, dan lang rondtollend getril (elke ±0,08 s 630 → 370 → 270 → 320) dat wegzakt. Picapau: r1-roffel met vonkjes vooraf, dan precies die vorm ×1,5 omhoog.
- Raichu gemeten (1,12 s): vaste hoge toon ±1160 Hz met beving (0,55 s), ruisige brul met zwervende klankkleur 570 → 1500 → 700 → 1080 Hz (0,4 s), lagere zoem die wegebt. Picaraio: die vorm ×0,8 (vaste spechtkreet ±920 Hz met beving, ruisige brul + donderslag uit r1), de uitloop als de lachende "ke-ke-ke" uit r1; trage roffel en vonken erachter.

**Goedgekeurd (Jordi, 19 dec: "zet batch 3 naar af"): `batch3/af/`** = Hummlet, Soulibri, Pupoodle, Lanymph, Bootoo uit r2; Purrpillar uit r3; Picapau en Picaraio uit r4. Nog niet in de ROM (stappen onder de Gnome-lijn).

## Batch 5 (`batch5/`, 19 dec): Globsnail, Clionice, Cryomet, Chiselcub, Mosaguar, Gumfish, Blobble, Scrapstack
Jordi: "Tijd voor de volgende groep cries". Volgende in NAMEN.md na batch 3: drie hele lijnen (Scrapstack-lijn volgt). Script `tools/grounded/fu_cries_batch5.py`, aanpak van de goedgekeurde batches; per lijn een gedeeld motief uit het echte geluid. Luisterpagina: https://claude.ai/artifact/5H8sVGemM9UkGPPAv1HsoE

Ronde 1 (`batch5/r1/`, voorstel Claude, niet beluisterd, alleen spectrogram):
- Lijnmotief sneeuwbolslak = zingend ijs (bevroren meren maken dalende laser-achtige "piuuw"-chirps).
- Globsnail: slakje rekt zich nat uit (sjlurp), twee kleine ijs-piuw's (de tweede hoger), sneeuwglobe rinkelt na, 1,0 s.
- Clionice: vier regelmatige zwemslagen onder water, op elke slag een piuw die hoger inzet; dan barst de bol en raast de storm erin (gedempt door het glas), 1,8 s.
- Cryomet: komeet zwelt aan, kern ontploft; grote sinistere piuw's (twee lagen een tritonus uit elkaar) rollen weg over kreunende ijsschotsen, kosmisch gefonkel; aan het eind nog één klein Globsnail-piuwtje (het tragische), 3,2 s.
- Lijnmotief jaguar = de echte zaagroep (raspende grommen, uit- en inademend) + mozaïeksteentjes.
- Chiselcub: twee beiteltikjes, klein grommetje, raspend welpen-"mrrah" omhoog en omlaag, 1,0 s.
- Mosaguar: zeven raspende grommen (uit/in), eerst versnellend dan vertragend, de laatste lang; na elke uitademing klikt een steentje; slot: gepolijst gesteente klinkt na, 2,8 s.
- Lijnmotief blobfish = rubberachtige winegum-"boing".
- Gumfish: dikke lippen gaan open (mwap), één wiebelende boing die omhoog veert, twee blije belletjes, 1,1 s.
- Blobble: slobberige sjloerp, de boing zakt traag als pudding in (steeds lager, wiebel vertraagt), gemopper van dikke bellen, drie lagen ploffen neer (elke lager), 2,3 s.

## Batch 6 (`batch6/`, 19 dec): Wagogogon, Hexpress, Pitaling, Pitaleap, Pitarex, Axolaunch, Pyrowyrm, Sipmate, Rowmate
Jordi: "ga verder met de volgende batch cries, startend bij wagogogon. Belangrijk bij die en zijn evolutie dat de geestelijke snelheid echt uit de cry gemaakt moet worden. Alsof bij wagogogon echt een roestige mijnkart veel sneller gaat dan zou moeten met een bijna kinderlijk lachende ghost en bij hexpress moet het hels en gevaarlijk klinken alsof die veel te hard gaat en het fout gaat, met ghoul achtige geluiden erbij". Negen i.p.v. acht, zodat de Mate-lijn heel blijft. Script `tools/grounded/fu_cries_batch6.py`. Luisterpagina: https://claude.ai/artifact/1GaMdsd3NtjyP9rWCcnCVi

Ronde 1 (`batch6/r1/`, voorstel Claude, niet beluisterd, alleen spectrogram):
- Wagogogon: roestige wagon die over de railnaden ratelt en steeds sneller gaat (5 → 26 slagen per seconde, toon van het ijzer stijgt mee), wielen piepen (stick-slip), planken rammelen; de geest giechelt hoog en huppelend "hi-hi-hi-hi-hi-hi" en juicht dan "wieee!" omhoog; groen spookgas zweeft eronder, 2,0 s.
- Hexpress: stoomstoten jagen op (5 → 18 per seconde), wielen dreunen; een valse helse stoomfluit (akkoord met tritonus, gillend, zakt weg alsof de ketel het begeeft), remmen snerpen zonder te houden; ghouls kreunen (lage raspende ringgemoduleerde kreun) en gillen; klap (metaal + dreun + schroot) en een laatste ghoul-kreun die wegzakt, 2,9 s.
- Pitaling: kort rollend "grrr" en een ondeugend "IP!" omhoog (klein, Gible/Axew-maat), 0,9 s.
- Pitaleap: zelfde motief, gemener: blazende teju-sis, lagere grom, snauw met de bek open, kaken klappen dicht, 1,4 s.
- Pitarex: komodo: zware sis, lange lage grom die openbreekt in een brede drakenbrul omlaag, staartknots dreunt, 2,5 s.
- Axolaunch: lont knettert, klein pijltje fluit omhoog, "pop", sterretjes en een piepje van het axolotlje, 1,1 s.
- Pyrowyrm: zelfde motief groot: lange lont, gillende pijl die kronkelend omhoog schiet, BOEM, knetterkroon, glitter regent omlaag, sis en piep na, 2,8 s.
- Sipmate: twee zachte tikjes op de kalebas, slurp door de bombilla omhoog, klein "bloep", 1,0 s.
- Rowmate: twee peddelslagen, holle tik op de kano, lange vastberaden slurp die omlaag gorgelt, water klotst, 1,8 s.

Jordi over r1: "wagogogon hoor ik geen roest, geen snelheid, geen blije juichende ghost, verschrikkelijk, hexpress is al wat beter, maar ik hoor geen roest, geen snelheid, het moet gevaarlijk snel klinken. De pitahaya lijn mag wat meer dragon en wat meer plant/fruit achtig klinken. Axolaunch mag wat meer sizzling vuurwerk klinken en pyrowyrm is veel te lief en te zwak. Mag veel meer een gillende keukenmeid met harde explosie, zonder hoge cry erna. Sipmate prima, Rowmate goede basis, maar die moet echt klinken alsof die door zware stromen water roeit"

Ronde 2 (`batch6/r2/`, Sipmate = r1 erbij gekopieerd):
- Wagogogon: roest = knarsende stick-slip-klikjes door metalen resonanties, ijzer dat schraapt, doffe roestige klonken (geen heldere bellen meer); snelheid = klonken razendsnel (28 → 40 per seconde), gierende as en rijwind stijgen tot hij voorbijraast en alles in toon zakt; blije geest vooraan en luid: cartoon-pulsgolf (Gen 3-achtig) "hi-hi-hi-hi-hi", dan "jiee-HAAA!" met groot vibrato, 2,2 s.
- Hexpress: dezelfde roest (knarsen, schrapen, roestklonken) en snelheid die doorversnelt (stoomstoten 8 → 30 per seconde, as gierend naar overtoeren, rijwind raast aan); fluit, remmen, ghouls en klap als r1, 3,0 s.
- Pitaling / Pitaleap / Pitarex: draak = grom en snauw met suboctaaf, harde vervorming en reptielenrasp; plant/fruit = sappige "squish", knapperige pitjes, krakende cactusrank, blad. Pitaling: squish → raspend "grrah" → snauw omhoog, pitjes na. Pitaleap: sis, rank kraakt, drakengrom, snauw, kaken klappen dicht in de vrucht (squish + pitjes). Pitarex: sis, ranken, diepe drakengrom → enorme raspende brul omlaag, staartknots dreunt en spat sappig open.
- Axolaunch: sputtert de hele cry als een sterretje (dicht knetteren + fladderend gesis), pijltje fluit erdoorheen, pop met knetterkroontje, klein piepje, 1,3 s.
- Pyrowyrm: korte lont, dan een gillende keukenmeid (snoeihard, schel, tollend, steeds schriller, 1,25 s) en een harde explosie (dreun + klap + rommel) met neerkomend knetterpuin; geen piepje of sis meer erna, 2,8 s.
- Rowmate: r1 als basis tegen een woeste stroming in: bulderende rivier de hele cry, twee zware peddelslagen (diepe plons + zuigende sleep) met krakend hout, een golf slaat tegen de kano, dan de slurp omlaag, 2,1 s.

Jordi over r2: "Pyrowyrm mag wat harder, rowmate iets minder hard. De pitahaya's zijn goed, axolaunch lijkt te vroeg afgekapt. Wagogogon lijkt nergens op, hoe maak je roestig drifting geluid? want dit is het niet. Hexpress is nu ook een bende met allerlei willekeurige dingen door elkaar heen"

Ronde 3 (`batch6/r3/`, alleen Wagogogon, Hexpress, Axolaunch, Pyrowyrm, Rowmate; Pitaling/Pitaleap/Pitarex r2 "goed", Sipmate r1 "prima"):
- Antwoord Claude op "hoe maak je roestig drifting geluid?": driften op rails is het gillen van een wielflens die door een bocht glijdt (zoals een tram in een krappe bocht). Dat is geen ruis maar een paar vaste hoge tonen (trillingen van het wiel) waartussen het geluid springt, fladderend van luidheid, met de toon die meezakt terwijl het wiel glijdt; roest = schurend grind eronder en haperingen. Nagebouwd in `drift()`.
- Wagogogon: één verloop: aanrazen (roestige klonken razendsnel, geest giechelt "hi-hi-hi"), de bocht in (lange roestige drift-gil 1,05 s, geest juicht "jiee-HAAA!" eronder), uit de bocht (klonken rammelen weg), 2,2 s.
- Hexpress: na elkaar in plaats van door elkaar: stoomstoten jagen op (6 → 26 per seconde) met de helse fluit erboven en één ghoul-kreun eronder; veel te hard de bocht in (zware, lagere drift-gil) met een gillende ghoul; klap en de ghoul kreunt weg. Knarsen, schrapen, gieren, wind, remmen en gerammel zijn eruit, 3,0 s.
- Axolaunch: r2 zonder afkappen: het sputteren loopt door en dooft langzaam uit, 1,9 s.
- Pyrowyrm: r2 luider (compressie; gemiddelde luidheid ±75% hoger bij dezelfde piek).
- Rowmate: r2 op 70% volume.

Jordi over r3: "Vuurwerk duo is af. Rowmate hoor je nu de eerste poging niet meer in, die was goed, maar moest gecombineerd worden met roeien door een stroom heen. Wagogogon en Hexpress wil ik dat je even stopt en mij eerst gaat laten horen wat je denkt dat roestige wielen die driften over een roestig spoor heen klinken"

**Af:** Axolaunch en Pyrowyrm (r3) in `batch6/af/`. Nog niet in de ROM.

Ronde 4 (`batch6/r4/`, alleen Rowmate): r1 ongewijzigd en voorop; eronder de stroming (zachter dan in r2) en bij elke peddelslag een zuigende sleep door het zware water, 1,9 s.

Geluidsproef roestig driften (`batch6/drift_proef/`, géén cry, geen geest; Wagogogon en Hexpress liggen stil tot Jordi kiest). Elk 2,0 s: roestige wielen rollen over de naden, 1,2 s driften, weer rollen.
- A `drift_a_flensgil`: wielflens-gil (tram in een krappe bocht): een paar vaste hoge tonen die verspringen en fladderen, roestgrind eronder.
- B `drift_b_schuren`: geen toon, roestig ijzer dat dwars over het spoor schuurt, met vonkjes; de schuurtoon zakt.
- C `drift_c_krakende_assen`: piepende, krakende roestige assen (stick-slip, als een piepende deur) die versnellen, lichte flens-gil erboven.
- D `drift_d_alles`: A, B en C samen.

Jordi over de proef: "rowmate ok, b is het meeste driften maar nog niet genoeg, en die percussie klopt niet"; daarna: "het driften moet scherper klinken als metaal dat met metaal schuurt". Rowmate r4 is dus goed.

Proef 2 (`batch6/drift_proef2/`, alles verder op B; de tikkende klonken zijn weg):
- B2 `drift_b2_slinger`: B langer (1,7 s) en meer driften: de schuurband slingert op en neer (de wagon stuurt bij), uithalen golven, meer vonken; alleen een lage rolrommel ervoor en erna.
- B3 `drift_b3_scherper`: B2 met een smallere, gierender schuurband.
- B4 `drift_b4_kedeng`: B2 met andere percussie: doffe lage "ke-deng" per railnaad.
- B5 `drift_b5_metaal_op_metaal`: B2's slingeren, maar snelle schuurkorrels laten harde, hoge metaaltonen rinkelen (metaal dat over metaal schuurt), hard vervormd.
- B6 `drift_b6_nog_scherper`: B5 nog scherper en ruwer (hogere metaaltonen, sneller schuren, meer schuurruis).

Jordi over proef 2: "het is meer wind dan echt metaal op metaal" / "door dat op en neer gaan".

Proef 3 (`batch6/drift_proef3/`): geen op-en-neer zwaaien en (bijna) geen ruis meer; metaal op metaal als getoonde ruwe krijs en/of zoemende rasp (`krijs()`, `rasp()` in `fu_cries_batch6.py`):
- M1 `drift_m1_krijs`: getoonde, ruwe metaalkrijs vol boventonen die schokt, tussen standen springt en af en toe een ondertoon krijgt (vork over een bord); zakt een stukje naar het eind.
- M2 `drift_m2_rasp`: zoemend schrapen: onregelmatige harde metaaltikjes, zo snel dat ze zoemen, die vaste metalen tonen laten rinkelen (vijl, slijpen).
- M3 `drift_m3_krijs_rasp`: M1 boven, M2 eronder.
- M4 `drift_m4_zwaar`: lager en zwaarder (groot ijzer, trein), krijs + rasp: richting Hexpress.
- M5 `drift_m5_b5_zonder_zwaaien`: B5 zonder het zwaaien en zonder schuurruis, met de rasp eronder.

Jordi over proef 3: "2 het beste, werk daar maar mee, de rest klinken als vogels"; daarna: "nog steeds niet helemaal tevreden, maar ik denk gewoon dat je dit niet kan".

Ronde 5 (`batch6/r5/`, alleen Wagogogon en Hexpress, drift = M2-rasp, geen tikkende klonken):
- Wagogogon: roestige wielen grinden aan en versnellen (trage rasp), geest giechelt "hi-hi-hi"; de bocht in met de M2-drift, geest juicht "jiee-HAAA!"; rollend weg, 2,3 s.
- Hexpress: r3-opbouw (stoomstoten 6 → 26/s, helse fluit, ghouls, klap) met zwaar grindende wielen eronder en een zware M2-drift in de bocht i.p.v. de flens-gil, 3,0 s.

Jordi over r5: "wagogogon moet meer snelheid in zitten, hij gaat echt veel sneller dan zon kart zou moeten en dan een hele blije ghost erin, het is te mild, hexpress zelfde probleem, is allemaal random shit, het moet gewoon een grote dodemansrit zijn qua cry"

Ronde 6 (`batch6/r6/`): snelheid = het voorbijrazen zelf. Alles zit op één voertuig dat met een echte doppler (`doppler()`: vertraging en luidheid per moment uit de afstand) langs je heen raast: toon en luidheid stijgen bij nadering en vallen in één keer weg ("NIEEEE-OOOW"). Eén samenhangend geluid, geen losse lagen; hard gecomprimeerd.
- Wagogogon: kar op hoge toeren (M2-rasp snel + rolrommel), de geest schatert een aaneengesloten "hahahaha" die steeds hoger en sneller klimt en gilt dan "wiiiie!"; raast op 95 m/s langs, 2,2 s.
- Hexpress (dodemansrit): op hol geslagen spooktrein die op je af komt en blijft versnellen (stoomstoten 8 → 30/s, wielen grinden steeds hoger, de helse fluit gilt aan één stuk, ghouls huilen mee), raast langs en valt in toon weg; geen klap meer, 2,5 s.

Jordi over r6: "wagogogon komt in de buurt, nog net wat chaotischer en de ghost hahaha mag iets duidelijker, hexpress prima idee, maar mag iets langer met een iets hardere climax, alsof die dus voorbij komt scheuren"

Ronde 7 (`batch6/r7/`):
- Wagogogon: r6 chaotischer: de rasp hapert en schiet onregelmatig op en neer, losse planken en bouten rammelen en bonken willekeurig, de kar slingert (wiebel in toon); "hahaha" duidelijker: luider, wat lager, elke "ha" langer met een stilte ertussen, langere ketting, 2,4 s.
- Hexpress: r6 langer (2,9 s i.p.v. 2,5 s, langere aanloop van ver) met een hardere climax: dichterbij en sneller langs (scherpere piek, diepere toonval), luchtstoot op het moment van passeren, hardere compressie.

Jordi over r7: "ik hoor het gegrind van het metaal niet goed genoeg bij wagogogon, hexpress mag 3,5 sec duren"

Ronde 8 (`batch6/r8/`): Wagogogon = r7 met het metaalgegrind (rasp) naar voren: luider en dichter, bonken en rolrommel zachter, geest iets terug in de mix. Hexpress = r7 uitgerekt naar 3,5 s (langere aanloop, die minder zacht begint; zelfde climax).

**Goedgekeurd (Jordi, 19 dec: "zet batch 6 naar af"): `batch6/af/`** = Wagogogon en Hexpress r8, Pitaling/Pitaleap/Pitarex r2, Axolaunch en Pyrowyrm r3, Sipmate r1, Rowmate r4. Nog niet in de ROM.

Jordi over r1 (letterlijk): "Globsnail moet veel meer als een ijsslak klinken, kruipend, beetje slimy, met sneeuvlok geluiden en clionice trekt dat door. Cryomet is erg goed, maar mag iets desastreuzer klinken. Chiselcub en Mosaguar slaan nergens op. Chiselcub moet echt klinken alsof zijn cry ook gechiseld wordt. Mosaguar is veel te twinkly, moet wat meer klinken alsof mozaiek klakt terwijl die loopt. Blobfish gemiste kans, die moet echt als een ultieme splashende chagrijinige pudding klinken die op de grond landt min of meer" (Gumfish geen opmerking; "Blobfish" opgevat als Blobble, de pudding).

Ronde 2 (`batch5/r2/`, Gumfish = r1 erbij gekopieerd):
- Globsnail: geen ijs-piuw meer; drie trage kleverige kruipgolven (nat uitrekken, slijmdraadjes laten los), ijskorst knispert eronder, sneeuwvlokjes dwarrelen (zachte kristaltinkjes), 1,5 s.
- Clionice: trekt dat door: vier slijmerige zwemslagen tussen de vlokken, dan de barst en de storm uit r1, nu vol vlokken, 2,0 s.
- Cryomet: r1, desastreuzer: zware inslag (dreun + lange rommel + knal), piuw's ruwer en in drie dissonante lagen met meer echo's, ijsbrokken regenen neer, schotsen kreunen luider; klein piuwtje aan het eind blijft, 3,6 s.
- Chiselcub: de cry zelf wordt gebeiteld: het welpen-"mrrah" (omhoog en omlaag) bestaat uit twaalf beitelslagen op toonhoogte (hamertik + klinkende steen + gruis), eerst voorzichtig, dan snel; gruis valt af, 1,3 s.
- Mosaguar: loopt in viertakt; elke stap een zware poot + trosje droog klakkende mozaïekstukjes (geen naklank); halverwege de raspende zaagroep eroverheen; geen steentjes-getinkel of edelsteen meer, 2,5 s.
- Blobble: valt (zwiep), landt als een enorme natte SPLETS, spetters vliegen rond en kletsen neer, drilt na, dan chagrijnig blubberend gemopper dat inzakt, 2,6 s.

Jordi over r2: "allemaal precies dezelfde kritieken, niks beter". Niet opnieuw gegokt: Claude vraagt per soort een referentie (bestaande cry of echt geluid) om te meten.

Claude stelde voor bestaande cries (Snom, Nacli, Swalot e.d.) op te meten; Jordi: "maar je kan toch niet luisteren, wat is dit voor dom voorstel?" · "maak het gewoon beter" · "nee voor allemaal" (geen bestaande cries als basis) · "een slak is slijmerig, kruiperig" · "een pudding klinkt plakkerig en een geluid dat ik niet beschrijven wat echt typicsh is, dat heb je gewoon niet goed nagemaakt" · "dus maak alle cries beter, ik kan het niet beter beschrijven" · "en je bent scrapstack vergeten".

Ronde 3 (`batch5/r3/`, Gumfish = r1 erbij gekopieerd). Nieuw: elke soort een eigen stem (eigen toonlijn, niets gemeten of geknipt) waar het materiaal zelf in zit; r1/r2 waren alleen losse effecten zonder stem.
- Globsnail: de stem kruipt zelf: drie golven waarin hij plakt (toon staat stil, dun) en nat losglipt (toon schiet door, natte wah gaat open), steeds een stapje hoger; slijm laat los bij elk losglippen, ijskorst, sneeuwvlokjes, 1,5 s.
- Clionice: dezelfde kruipende slijmstem, groter en langer (vier golven naar een hoge zwemroep), slijmerige slagen; bol barst, storm, 2,3 s.
- Cryomet: r2 rampzaliger: tweede ineenstorting, en een tragische vervormde jammerstem (bevend omhoog, dan instortend, tritonus eronder) dwars door het puin, brokken regenen lang neer, 4,1 s.
- Chiselcub: welpen-"mia-aauw" in een stenen stem (holle steenresonanties), in acht stukken gehakt die elk met een beitelslag beginnen; gruis valt af, 1,4 s.
- Mosaguar: loopt (tegels klakken droog bij elke stap), brult halverwege met een raspende jaguarstem terwijl de tegels op zijn lijf meeratelen, loopt door, 2,5 s.
- Blobble: fluit omlaag, enorme SPLETS, spetters; de chagrijnige stem drilt zelf mee in toon en volume ("blbblbblb", vertragend), en hij zuigt telkens plakkerig los van de grond ("sjlop"), 2,8 s.
- Scrapstack (nieuw, Steel, zwakke levende schroothoop zonder geest): schroot schuift, roestige kras-stem (stick-slip als een roestig scharnier, "krie-uh" omhoog en moe omlaag), schroot glijdt af, zwak schoorsteenpuffje, 1,4 s.

Jordi over r3 (letterlijk): "Cryomet klinkt nu als een valse gillende keukenmeid, stap achteruit. Chiselcub is te licht, klinkt niet alsof iemand echt in steen aan het hakken is. Mosagaur klinkt meer als iemand die op een deur klopt dan echt het geklak van mozaieken. Globsnail heb je nog steeds niet het slijmerige slakkengekruip, clionice samen. Blobble zelfde probleem. Scrapstack mag klinken als een hoop roestig afval dat op een hoop gesmeten wordt"

Ronde 4 (`batch5/r4/`, Gumfish = r1):
- Globsnail: het gekruip is het hoofdgeluid: dichte stroom natte, kleverige korrels (plopjes die omhoog glippen, tikjes waar slijm loslaat) + taaie zuig, in drie trage kruipgolven; kort slijmstemmetje aan het eind; vlokjes, 1,7 s.
- Clionice: hetzelfde gekruip dat zwemmen wordt (vier golven, natter), slijmstem zwelt op; barst, storm, 2,4 s.
- Cryomet: stap terug, de jammerstem eruit: komeet, inslag + tweede ineenstorting, grote ijs-piuw's met meer echo's, brokken, schotsen, 3,8 s.
- Chiselcub: zware hakslagen (hamerdreun, splijtende krak, knerp, wegspringende brokjes) met tussen de slagen stukken van de stenen welpenstem, lager en voller, 1,4 s.
- Mosaguar: geen lage klakken (= kloppen) meer: per stap een vlaag piepkleine heldere klakkende steentjes (2-4,5 kHz), zachte poot; brul uit r3 met ratelend mozaïek, 2,6 s.
- Blobble: na de SPLETS blijft hij nat en kleverig nadrillen en loszuigen (zelfde natte korrels, in drilgolven), drilstem zachter eronder, sjlops, 2,9 s.
- Scrapstack: hoop roestig afval op een hoop gesmeten: klap, tuimelende platen/buizen/bouten (inharmonische, door roest doffe metaalklanken), rammel, geschraap, slot het roestkrasje, 2,0 s.

Jordi over r4 (letterlijk): "Slakken prima, cryomet mag echt nog veel desastreuzer klinken, alsof die heel hard door de lucht vliegt en er geen terugweg is, maar houd de basis. Chiselcub nog steeds niet genoeg chisel steen geluid, Mosaguar prima voor nu. Blobble klinkt nog steeds niet plakkerig, pudding, plop-achtig genoeg" (Scrapstack, Gumfish: geen opmerking).

Ronde 5 (`batch5/r5/`; Globsnail, Clionice, Mosaguar, Scrapstack = r4, Gumfish = r1, erbij gekopieerd):
- Cryomet: r4 als basis, maar eerst raast hij 1,6 s keihard door de lucht (brullende luchtstroom die steeds hoger, sneller en luider wordt, turbulentie versnelt, ijs brandt knetterend af); vlak voor de inslag zuigt alles even weg, dan inslag + tweede ineenstorting, piuw's, brokken, schotsen, 5,3 s.
- Chiselcub: veel meer beitel: snel tik-tik-tik van hamer op beitel (heldere stalen "tsjink" + steentik + splinters), de beitel schraapt tussendoor over de steen, stenen welpenstem zachter in stukjes, harde laatste slag, brokjes, 1,6 s.
- Blobble: plop en plakkerig voorop, weinig ruis: landt met een gigantische dikke PLOP, drilt in een reeks puddingplops (lage stroperige "bloop" die snel omhoog schiet; groot-klein, steeds trager en lager) met telkens een plakkerige "tsjak" waar hij loskomt; drilstem zacht eronder; laatste dikke plop, 2,9 s.

Jordi over r5 (letterlijk): "blobble mag korter en nog wat overdrevener, cryomet ietsje korter, chiselcub goed".

Ronde 6 (`batch5/r6/`, alleen Cryomet en Blobble nieuw; de rest erbij gekopieerd):
- Cryomet: r5 ietsje korter: razen 1,3 s (was 1,6), tweede ineenstorting eerder, puin en schotsen korter, uitfaden; 4,4 s (was 5,3).
- Blobble: korter en overdrevener: kortere val, MEGA-PLOP (nog dikker) met harde plakkerige tsjak, vier grote drilplops die wijder zwiepen met vette tsjaks, dikke slotplop; 1,9 s (was 2,9).

**Af (`batch5/af/`):** Globsnail en Clionice (r4, "Slakken prima"), Mosaguar (r4, "prima voor nu"), Chiselcub (r5, "goed"). Nog niet in de ROM.

**Goedgekeurd (Jordi, 19 dec: "zet batch 5 naar af"): `batch5/af/`** = Gumfish r1, Globsnail, Clionice, Mosaguar, Scrapstack r4, Chiselcub r5, Cryomet en Blobble r6. Nog niet in de ROM (stappen onder de Gnome-lijn).

## Batch 7 (`batch7/`, 19 dec): Flytron, Buzzquito, Impyre, Blasphlamous, Sputnot, Orbiwatch, Cosmodome
Jordi: "tijd voor cries, vanaf rowmate" / "dus erna bedoel ik" (= de soorten na Rowmate in NAMEN.md; de Gnome-lijn heeft al cries). Tijdens het werk: "cosmodome krijgt de langste cry in de game" / "hij moet langer dan cetitan" (Cetitan 4,01 s is de langste stock-cry, Cryomet 4,44 s de langste eigen cry). Script `tools/grounded/fu_cries_batch7.py`. Luisterpagina: https://claude.ai/artifact/FMP5wj4TBqoyHkRL3PE5Ga

Ronde 1 (`batch7/r1/`, voorstel Claude, niet beluisterd, alleen spectrogram):
- Flytron: één zoemende stem (smalle pulsgolf) die twee rondjes om je hoofd vliegt, toon in robottreetjes, stopt met een vonkje, 0,95 s.
- Buzzquito: Flytrons twee rondjes als muggengezeur dat steeds dichterbij komt, hoogspanning bromt mee; dan de steek (vonk omlaag) en drie gifbelletjes, 1,6 s.
- Impyre: mekkerende sater: kort vragend "mè?", dan een giechelende mekker-cascade die versnelt en omlaag huppelt, vlammetje laait op, 1,15 s.
- Blasphlamous: vuur laait op in zijn hand, zware "MÈ" omhoog, dan een lange diepe duivelse mekker die zakt (Impyres giechel als trage dreigende trilling), 2,8 s.
- Sputnot: het Spoetnik-signaal als stem: vier piepjes om en om hoog-laag, het laatste vragend omhoog ("bie-oop?"), kortegolfgeruis, 1,1 s.
- Orbiwatch: het oog zoomt in (servo), Sputnots piepjes lager en voller, het vragende eind als lange scan-piep omhoog en omlaag; ruimtegalm, 2,2 s.
- Cosmodome: koppelt aan (zware klonk), de ring gaat draaien; de piepjes als akkoorden waarin steeds meer modules meedoen, dan één enorme lange akkoordpiep die omhoog zwaait en langzaam zakt, 5,7 s (langste cry van de game).

Jordi over r1 (letterlijk): "flytron wordt te vroeg afgekapt, buzzquito mag meer een muggen gezoem, is iets te vriendelijk, impyre slaat nergens op, dat moet een vuurduiveltje zijn, hoor beide niet erin, blasphlamous lacht niet, hij is gewoon evil en je hoort zijn vuur te horen, cosmodome mag sneller en rijker, alsof een hele zooi sputnots lopen te zenden" (Sputnot, Orbiwatch: geen opmerking).

Ronde 2 (`batch7/r2/`; Sputnot, Orbiwatch = r1 erbij gekopieerd):
- Flytron: het zoemen loopt na het vonkje door en vliegt zoemend weg, 1,45 s.
- Buzzquito: echt muggengezoem (hoog, dun, zeurend, scherpe boventonen, twee vleugelparen net niet gelijk, nerveuze toonschokjes), komt dichterbij tot bij je oor; steek en gifbelletjes, 1,7 s.
- Impyre: geen mekker meer; vlammetje springt aan, gemene raspende, metalige duivelse snik-lach "khe-khe-khe-KHEE", knetterend vuur onder zijn stem, vuurbal-"fwoesj" als slot, 1,45 s.
- Blasphlamous: geen trilling die als lachen klinkt; vuurbal vlamt op, één lange diepe duivelse brul die dreigend zakt, vlammen razen luid de hele cry, 3,2 s.
- Cosmodome: sneller en rijker: klonk, draaiende ring, tien Sputnots vallen één voor één in met eigen toon en tempo tot een drukke wolk piepjes, dan samen één groot "bie-oop?"-akkoord, 5,2 s (langer dan Cetitan).

Jordi over r2 (letterlijk): "flytron goed, buzzquito moet nog meer als een robotmug zoemen, impyre is iets te vrolijk, die moet geniepig zijn, blasphlamous moet ook nog meer evil, duivels. Cosmodome is prima, maar er moeten nog meer signalen over elkaar heen lopen. Het hele idee van cosmodome is dat het op een nette ordenlijke satelliet lijkt, maar dat die helemaal rogue is gegaan"

Ronde 3 (`batch7/r3/`; Flytron r2, Sputnot/Orbiwatch r1 erbij gekopieerd):
- Buzzquito: het muggengezeur als machine: harde toontreetjes, metalige motorklank (ringmodulatie), 100-Hz-netbrom die het zoemen hakt, digitaal korrelig (sample-and-hold); steek en gifbelletjes, 1,7 s.
- Impyre: geniepig: vuur smeult, laag binnensmonds gegniffel "hn-hn-hn" dat omlaag sluipt (r2 ging omhoog), één sluw uitgerekt "hehhhh" dat wegzakt in een sis, 1,6 s.
- Blasphlamous: brul uit drie stemmen tegelijk (eigen stem, octaaf eronder, tritonus erboven), harde ringmodulatie, zakt aan het eind diep weg; vlammen razen mee, 3,6 s.
- Cosmodome: eerst piepen de Sputnots keurig samen in de maat (vier akkoordpiepjes), dan gaat hij rogue: tot 24 zenders, elk eigen tempo, versnellen, schuiven en stotteren over elkaar heen; het slot-"bie-oop?" trekt vals uit elkaar, 5,6 s.

Jordi over r3 (letterlijk): "buzzquito moet nog meer de bzzzzt van een mug, blasphlamous nog meer duivels, alsof je de vlammen van de hel hoort, cosmodome is nog niet chaotsich genoeg, het is te netjes, er moeten echt geluiden over elkaar heen gaan alsof dat niet hoort" (Impyre: geen opmerking).

Ronde 4 (`batch7/r4/`; Flytron r2, Impyre r3, Sputnot/Orbiwatch r1 erbij gekopieerd):
- Buzzquito: de "bzzzzt": zoemende pulsgolf met een raspend "zzz" (70 Hz), robot alleen licht; komt aan en vliegt langs je oor (toon schiet omhoog en valt), draait om, komt terug "bzzzzZZZT" en steekt; gifbelletjes, 1,9 s.
- Blasphlamous: de hel gaat open: diep rommelend inferno met vlagen die opvlammen (`hellevuur()`), brul uit drie stemmen nog lager met wiebel, zakt weg in de vlammen; grote donkere galm, 3,4 s.
- Cosmodome: na de nette maat lopen er dingen doorheen die er niet horen: de maat in twee tempo's tegen elkaar in, dertig zenders, modem-datastoten, ruisuitbarstingen, piepjes achterstevoren, vastlopende stotterende zenders, kieperende toonglijders; slot-"bie-oop?" vals, digitaal gekraakt en stotterend afgebroken, 5,1 s.

Jordi over r4 (letterlijk): "buzzquito klinkt nog steeds niet als een mug, klinkt veel meer als een apparaat, weet je niet hoe een mug klinkt? Cosmodome is nog steeds te veilig, mag luider, chaotischer". Antwoord Claude: een mug zoemt niet raspend; het is een dunne, bijna zuivere hoge fluittoon van de vleugels (400-700 slagen per seconde, zwakke boventonen); het typische zit in de vlucht: vlak bij je oor zwelt hij sterk aan en af en wiebelt de toon mee (doppler). De rasp, pulsgolf en robottreetjes uit r2-r4 maakten er een apparaat van.

Ronde 5 (`batch7/r5/`; Flytron r2, Impyre r3, Blasphlamous r4, Sputnot/Orbiwatch r1 erbij gekopieerd):
- Buzzquito: echte mug (`echtemug()`: fluittoon 560 Hz, luidheid en toon volgen een vliegpad langs je oor), zwiept langs, komt terug en blijft zeurend hangen; robot alleen in het vonkje bij de steek; gifbelletjes, 1,95 s.
- Cosmodome: luider (chaos hard samengeperst, gemiddeld ±2x zo luid als r4) en chaotischer: nette maat hapert al, drie maten tegen elkaar in, zestig zenders, dubbel zoveel modemkraak, knallende ruisuitbarstingen, duikende tonen, gierende feedbacktoon die klimt; kapot slot, 5,2 s.

Jordi over r5 (letterlijk): "cosmodome ietsje zachter, nu is het net iets te hoog volume, verder perfect. Buzzquito beter, maar het gezoem is net niet irritant mug genoeg qua toon"

Ronde 6 (`batch7/r6/`; Flytron r2, Impyre r3, Blasphlamous r4, Sputnot/Orbiwatch r1 erbij gekopieerd):
- Buzzquito: r5, irritanter van toon: hoger (680 i.p.v. 560 Hz), 2e-5e boventoon sterker plus een scherpe resonantie rond 2,8 kHz (dun, nasaal, schel), twee vleugelparen net niet gelijk (zeurend zwevend), 1,95 s.
- Cosmodome: precies r5 (zelfde willekeur, nagemeten), alleen minder samengeperst: ±20% zachter (rms 40 i.p.v. 50; r4 was 22), 5,2 s.

Jordi over r6 (letterlijk): "buzzquito is nog steeds niet muggengezoem, misschien moet die iets langer"; daarna: "cosmodome goed".

**Af (`batch7/af/`):** Flytron (r2, "flytron goed") en Cosmodome (r6, "cosmodome goed"). Nog niet in de ROM.

Ronde 7 (`batch7/r7/`, alleen Buzzquito, twee versies; de rest erbij gekopieerd):
- Buzzquito A: langer, klank van r6 (680 Hz, schel, nasaal): zeurt ±2,3 s rond je hoofd (een paar keer vlak langs je oor, weg, terug), dan de steek en gifbelletjes, 2,95 s.
- Buzzquito B: zelfde vlucht, rijkere en iets zoemeriger klank (bandbegrensde zaag, boventonen 1/k^0,9), 620 Hz, 2,95 s.

Jordi over r7: "B, nu mag je die iets elektrischer maken en dan zijn we er".

Ronde 8 (`batch7/r8/`, alleen Buzzquito): B met het zoemen licht meetrillend op een 100-Hz-brom, zachte hoogspanningsbrom eronder (±0,18× de mug in rms) en af en toe een klein vonkje (±0,25×); de mug blijft voorop, 2,95 s.

**Goedgekeurd (Jordi, 19 dec: "Batch 7 naar af"): `batch7/af/`** = Flytron r2, Buzzquito r8, Impyre r3, Blasphlamous r4, Sputnot en Orbiwatch r1, Cosmodome r6. Nog niet in de ROM (stappen onder de Gnome-lijn).

## Batch 8 (`batch8/`, 19 dec): Stellet, Supernyx, Singulord, Capybarrel, Capykart, Huacasa, Hornlet, Impalar, Kudoro
Jordi: "volgende groep cries, vanaf stellet". Negen i.p.v. acht, zodat de impala-lijn heel blijft. Script `tools/grounded/fu_cries_batch8.py`. Luisterpagina: https://claude.ai/artifact/RAQuDKJ9XXfPasgX71SBt8

Ronde 1 (`batch8/r1/`, voorstel Claude, niet beluisterd, alleen spectrogram; Singulord en Impalar daarna minder ruisig gemaakt):
- Lijnmotief ster-lijn = buitenaardse drakenroep in één boog omhoog-omlaag (ringmodulatie: metalig, zonder mond); de ster zoemt eronder.
- Stellet: korte heldere boog, sterrenlicht fonkelt, zachte zoem en ruimtegalm, 1,4 s.
- Supernyx: Stellets roep lager en raspender; zwelt op (zoem stijgt, klopt steeds sneller) en ontploft; schil dijt uit als dalende klankwolk, 3,2 s.
- Singulord: alles wordt ingezogen (galm achterstevoren, spiraal van tjirps die sneller en lager gaan), dan de boog als diepe roep die in de horizon duikt; de kreunende brom van het zwarte gat in Perseus (NASA-sonificatie) blijft na, 3,8 s (korter dan Cosmodome).
- Lijnmotief capibara = tevreden klik-spinnen (tuk-tuk-tuk op een neuzige brom), hol in het hout.
- Capybarrel: kort klik-spinnetje, luie zucht omlaag, ton bonkt zacht, 1,1 s.
- Capykart: het spinnen wordt de motor (kinder-brrrrum: optrekken, schakelen, optrekken), de blokjes wiebelen (driehoekje het hoogst), dan dezelfde luie zucht, 2,0 s.
- Huacasa: deur schuurt open (steen over steen), dan blaast de tempel door zijn deur als een pututu (Inca-schelphoorn): holle hoorntoon omhoog, houden, zakken; twee zware stenen zakken terug, 3,5 s.
- Lijnmotief impala-lijn = twee korte roepjes en een derde die anders is.
- Hornlet: "zik-zik… ziii?" (dikdik-alarmfluit door de neus, de derde vragend omhoog), tikje van de speerpunt, 1,0 s.
- Impalar: drie zware snuifgrommen (impalabok) op een vaste tel, de laatste lang en dalend; staal glanst ertussen, 1,7 s.
- Kudoro: één diepe kudu-blaf, dan blaast hij zijn eigen kudu-hoorn: één lange glijdende hoorntoon omhoog, houden, waardig omlaag; goudglans, 2,8 s.

Jordi over r1 (letterlijk): "stellet lijn veel te generiek, dezelfde soort cry die je elke keer probeert te doen, moet veel meer een soort van creepy outerspace dragon zijn, super saaie cries, capybarrel moet eigenlijk klinken als een hulpeloze capybara die alleen maar kan rollen. Capykart is geluid van wat vallende toyblocks en dan moet die eigenlijk heel snel wegrijden alsof die in een mario kart oid zit en snel een mushroom krijgt. Huacasa moet lange cry, dikke 3 sec van een soort feestig deuntje met andes instrumenten. Impalar en Kudoro klinken totaal niet als hun diersoorten".

Ronde 2 (`batch8/r2/`, `*2()` in `fu_cries_batch8.py`; Hornlet = r1 erbij gekopieerd; niet beluisterd):
- Nieuw lijnmotief ster-lijn = creepy ruimtedraak: krakende keelrochel (losse klikjes, `rochel()`), valse glazen akkoorden (kleine secunde + tritonus), buitenaardse krijs (scheve FM, `kras()`), haperend signaal (`stotter()`), Singulord met eindeloos vallende shepard-toon.
- Stellet: vals akkoord zwelt en zakt, hoog krakend gekwetter omhoog, haperend signaal, 1,8 s. Supernyx: rochel versnelt van losse klikjes tot een gillende haperende krijs, klap, vals akkoord zakt weg, 3,3 s. Singulord: krijs achterstevoren ingezogen, diepe trage doodsrochel boven de shepard-toon, valt uiteen in losse klikjes, 3,8 s.
- Capybarrel: ton rolt weg (bonken steeds sneller), zielig piepje op elke hobbel, klap, zuchtpiepje, 1,7 s.
- Capykart: blokjes kletteren van de achterbak, mushroom-boost "vwoep", motortje gilt omhoog, blije piep, scheurt langs (doppler), 2,4 s.
- Huacasa: huayno in E-mineur met onze eigen Andes-samples (`sound/direct_sound_samples/fu/`: zampoña's melodie, charango-rasgueo, bombo), roffel naar slotnoot, 3,4 s.
- Impalar: harde snuif, versnellende brullende keelgrommen (stembandstoten door snuitresonanties, `keelgrunt()`), ratelende uitblaas-snuif, 2,0 s. Kudoro: twee schorre koedoeblaffen met savannegalm, de tweede dieper, zwaar uitblazen, 2,7 s.

## Batch 9 (`batch9/`, 19 dec): Missingraph., Errorlog, Malhydra, Guaraneye, Guarangle, Pecklith, Terroraxe, Glyptot, Glyptitan
Jordi: "begin met de laatste cry ronde, missingraph. tot glyptitan". Tijdens het werk: "pecklith en terroraxe mogen echt krijsen" en "en de missingraph. lijn moeten allemaal echt heel glitchy klinken". Script `tools/grounded/fu_cries_batch9.py`. Luisterpagina: https://claude.ai/artifact/XFLGvRRnyDqHudbVyvNrK7

Ronde 1 (`batch9/r1/`, voorstel Claude, niet beluisterd, alleen spectrogram):
- Lijnmotief glitch-lijn = digitale GBA-blokgolfstem ("bwii-oo?") die kapotgaat als een gecorrumpeerde ROM: blijft hangen, toonsprongen, achterstevoren, uitvallers, grof (minder bits/samplerate); de corruptie zit door de hele cry, niet als laag erover. Hoogspanning bromt zacht mee.
- Missingraph.: klein vragend "bwii-oo?" dat hapert, een octaaf omhoog springt, achterstevoren speelt, wegvalt, op de verkeerde toon terugkomt en hard afkapt, 1,2 s.
- Errorlog: Missingraph.'s "bwii" hapert, dan een gemene schaterlach die zakt; elk "ha" anders kapot, de laatste loopt vast en versnelt tot een zoem; twee lage foutbiepjes, 1,8 s.
- Malhydra: Errorlogs lach lager, dan kopieert hij zich (2, 4, 6 kopieën die over elkaar heen lachen), alles loopt vast in één hapering die omlaag zakt (crash), klik, stilte, één lage foutbiep, 3,4 s.
- Lijnmotief guaraná = de liaan kraakt als stem (getoonde stick-slip-kraak, zoals een deur die langzaam opengaat), daarna gaan de ogen open (natte "plik"-jes).
- Guaraneye: ritselend aankruipen, langzame vragende kraak omhoog, drie ogen gaan één voor één open, 1,5 s.
- Guarangle: drie trossen draaien zich na elkaar naar je toe (drie kraakstemmen, eigen toon), kraken vals door elkaar, de liaan zakt laag weg; overal gaan ogen open, 2,7 s.
- Lijnmotief terreurvogels = seriema-krijs (nauwste levende verwant) als hoofdstem, hard en vervormd (`roofkreet()` van Harpiary r5), met een stenen bijlsnavel die klakt.
- Pecklith: harde kuikenkrijs "KRIIEE" die onhandig overslaat naar een lager "-èèh", snavelklak, nog één korte "krie!", 1,4 s.
- Terroraxe: sprint aan (poten steeds sneller), vier versnellende krijsen die zakken, één lange harde krijs die laag overslaat (zoals bij Pecklith), dan hakt de bijlsnavel, 2,3 s.
- Lijnmotief glyptodons = gordeldier: snuffelen en knorren; het schild klinkt hol (bot/steen).
- Glyptot: twee keer snuffelen, kort knorretje "hmh-HRM", kop in het schild (holle klop), 1,2 s.
- Glyptitan: twee diepe snuiven, knor, lange lage brul die aanzwelt en zakt; dan zet hij zich schrap: schild op de grond, steen rommelt, knor rommelt na, 2,5 s.

Jordi over r1 (letterlijk): "missingraph ok idee, maar het is een soort van early route rodent die glitcht, dat klinkt nergens naar, het moet veel meer computer geluiden zijn, terroraxe krijst niet, de rest prima" / "de hele missingraph lijn bedoel ik dus he". **Af (`batch9/af/`):** Guaraneye, Guarangle, Pecklith, Glyptot, Glyptitan (r1). Nog niet in de ROM.

Ronde 2 (`batch9/r2/`, `*2()` in `fu_cries_batch9.py`, niet beluisterd):
- Lijnmotief glitch-lijn = alleen computergeluiden, nagebouwd (niets geknipt): diskettestation (stappenmotor die toon zingt = de stem met toonlijn, `stappenmotor()`), harde schijf (opspinnen, leeskop ratelt), modem (DTMF, antwoordtoon, FSK-datagepiep, "kshhh"), pc-speaker, BIOS-foutcode; de corruptie uit r1 (hangen, toonsprong, achterstevoren, grof) zit erdoorheen.
- Missingraph.: schijfje spint op, kop ratelt, de stappenmotor zingt het vragende motief en blijft hangen, modemgepiep op de verkeerde snelheid en achterstevoren, pc-speaker-biepje dat hapert en afkapt, 1,1 s.
- Errorlog: de stappenmotor lacht "ha-ha-ha-ha" (zakkende floppy-toontjes, elk anders kapot), blijft hangen tot een gierende biep, BIOS-foutcode lang-kort-kort, 2,2 s.
- Malhydra: belt in (kiestonen, antwoordtoon, handshake, kshhh), verspreidt zich (floppy-lach in 2, 4, 6 kopieën, ratelende schijven, datagepiep), crasht: hapering zakt weg, pc-speaker blijft hangen, stroom eraf, 3,9 s.
- Terroraxe A: twee sprintstappen, één lange harde krijs die het verloop van Archeops' krijs volgt (gemeten: ±0,9 s rond 740→600 Hz, piek 1,25 kHz bij de aanzet), octaaf eronder voor gewicht, dan de bijlsnavel, 2,1 s. B: drie echte krijsen na elkaar (820–1050 Hz, de laatste 0,8 s), bijlsnavel, 2,1 s.

Jordi over r2 (letterlijk): "zelfde issues, missingraph lijn klinkt nergens naar, nog steeds niet glitchy genoeg, te hoog, terroraxe krijst niet, moltres krijst, of ho oh, nu moet het niet als een legendary klinken maar dit is te synthetisch".

Ronde 3 (`batch9/r3/`, `terroraxe3()`, niet beluisterd): alleen Terroraxe, op de manier van Harpiary r5-A (goedgekeurd): de krijs van de cry die Jordi noemde zelf als basis, iets lager, ingekort tot 0,95 s, droog (geen legendary-galm), licht vervormd; twee sprintstappen ervoor, stenen bijlsnavel erna, 1,6 s. A = Moltres (2 halve tonen lager), B = Ho-Oh (3 halve tonen lager). Missingraph.-lijn: twee rondes dezelfde kritiek, dus eerst per soort een referentie aan Jordi gevraagd (`docs/lessen/CRIES.md`).

Jordi over r3 (letterlijk): "nee je moet niet de cries overnemen...." / "en nee die richtingen heb ik niet voor missingraph, je moet niet cries overnemen, je maakt een soort elektrisch vastslaande computer geluid voor missingraph. en voor de evoluties breid je dat uit en maak je het meer virus achtiger, meer creepy, de hartaanval die je krijgt wanneer je pc door een trojan wordt overgenomen".

Ronde 4 (`batch9/r4/`, `*4()` in `fu_cries_batch9.py`, eigen synthese, niets overgenomen, niet beluisterd):
- Missingraph.: vonk, de computer pruttelt even (lage chipstem "bwo-oo?" 170–280 Hz met datagepiep), slaat vast: dat stukje blijft brommend en knetterend hangen (lus + netbrom + vonkboog), hapert, schiet even omhoog en zakt, afgekapt met een vonk, 1,3 s.
- Errorlog: slaat vast zoals Missingraph., maar komt niet meer los: de vastgeslagen brom gaat vanzelf bewegen en zakt tot een lage haperende lach, het toetsenbord typt vanzelf, een lage dreun komt op, 2,1 s.
- Malhydra: vonk, vastslaan, dan neemt hij alles over: ventilator jaagt op, schijf ratelt, toetsenbord typt vanzelf, foutvensters springen open (biepjes die zich vermenigvuldigen), de vastgeslagen lus lacht in steeds meer kopieën boven een lage dreun; alles valt in één klap weg (stroom eraf), 3,7 s.
- Terroraxe: eigen ruwe krijs (`ruwe_krijs()`), even ruw als Moltres/Ho-Oh (gemeten vlakheid 0,46 tegen 0,20 in r1/r2), energie tot 6,3 kHz. A: één lange krijs, 1,6 s; B: drie krijsen (seriema), de laatste het langst, 2,1 s. Beide met sprintstappen en stenen bijlsnavel.

Jordi over r4 (letterlijk): "het begin van malhydra is ok, maar dan stop je met het stuk crashen en wordt het opeens heel iets anders, de twee ervoor niet goed, te random, terroraxe a goed". **Af:** Terroraxe (r4-A, `batch9/af/terroraxe.wav`).

Ronde 5 (`batch9/r5/`, `*5()` in `fu_cries_batch9.py`, niet beluisterd): geen willekeurige corruptie meer, vaste ritmes en één verloop.
- Missingraph.: vonk, kort pruttelen (lage chipstem), vastslaan: gelijkmatig brommen en knetteren dat langzaam zakt; vonk, uit, 1,3 s.
- Errorlog: zelfde begin, dan hapert de vastgeslagen brom in een vast ritme: zes stoten op gelijke afstand, elk een stap lager, de laatste lang (lage gemene lach), dreun eronder, 2,2 s.
- Malhydra: begin = r4 (uit de r4-wav), daarna blijft hij crashen: de lus loopt door tot het eind, om de 0,4 s een lus erbij op een eigen toon (vals brommend koor), alles zakt, vonken en dreun groeien; in één klap weg (vonk, stroom eraf), 3,7 s.

Jordi over r5 (letterlijk): "errorlog heeft dat crash geluid niet meer, alsof je pc vastslaat" / "de rest wel ok maar niet heel geweldig".

Ronde 6 (`batch9/r6/`, `errorlog6()`, niet beluisterd): alleen Errorlog. Vonk, kort pruttelen, vastslaan; de vastgeslagen lus loopt zonder onderbreking door tot het eind; de lach = zes harde sprongen omlaag van de lus zelf (elk met een tik), de laatste lang; lage dreun eronder; eindigt in één klap (vonk, stroom eraf), 2,5 s. Missingraph. en Malhydra = r5.

Jordi over r6 (letterlijk): "niet wat ik bedoel maar heb voor nu geen betere suggesties, commit maar". **Batch 9 af (`batch9/af/`):** Missingraph. (r5), Errorlog (r6), Malhydra (r5), Terroraxe (r4-A), Guaraneye, Guarangle, Pecklith, Glyptot, Glyptitan (r1). De Missingraph.-lijn is voorlopig: "niet wat ik bedoel" (Jordi); opnieuw zodra hij een betere richting heeft. Nog niet in de ROM.

Jordi over r2 (letterlijk): "stellet lijn beter, maar het is nog iets te zwakjes, net niet episch genoeg. Dit zijn draken die op extreme snelheden door de kosmos vliegen. Capykart klinkt nergens naar, totaal nog niet wat ik vroeg, je hoort totaal niet dat die als een kart wegrijdt. Huacasa iets meer andesfluitjes nog. Klinkt een impala echt zo zwaar?" (Claude: nee, een impala weegt ±50 kg; r2 was te zwaar.)

Ronde 3 (`batch8/r3/`, `*3()` in `fu_cries_batch8.py`; Capybarrel, Kudoro = r2 en Hornlet = r1 erbij gekopieerd; niet beluisterd):
- Ster-lijn: bouwstenen van r2 + zware vervormde laag (`sub()`) + echte doppler (`raas()`, 110–170 m/s): de draak raast langs en de toon duikt; lichtstreep = vals akkoord dat in één ruk duikt. Stellet 1,7 s, Supernyx 3,0 s (krijs valt samen met het passeren, daarna de klap), Singulord 3,8 s (kolos dendert langs).
- Capykart: blokjes, tweetakt-kartmotortje (`kartmotor3()`) slaat aan en blipt twee keer, mushroom-vwoep + vlamstoot, toeren omhoog, schakelen, en wegrijden (doppler van je af), 3,1 s.
- Huacasa: quena-loopje als aanloop, tweede fluit in tertsen, zampoña-hoquetus eronder, charango zachter, quena-triller op het slot, 3,2 s.
- Impalar: zelfde verloop als r2, grommen ruim een octaaf hoger (190 Hz) en korter, 1,8 s.

Jordi over r3 (letterlijk): "stellet lijn klinkt nog steeds te lief en niet buitenaards genoeg. Capykart bijna, maar mag nog iets meer als een echte kart klinken ipv een synth die een kart nadoet, huacasa nog iets meer van steen klinkend, impalar goed" → **Impalar = r3 (goed)**.

Ronde 4 (`batch8/r4/`, `*4()` in `fu_cries_batch8.py`; Capybarrel, Kudoro = r2, Hornlet = r1, Impalar = r3 erbij gekopieerd; niet beluisterd):
- Ster-lijn: zoete klanken eruit (glazen akkoorden, fonkels, lichtstreep); de hele stem door drie kamfilters op scheve vertragingen + ringmodulatie op een vaste vreemde toon (`buitenaards()`); krijs lager, harder, valser (FM-verhouding 1,73). Snelheid en zware laag uit r3 blijven. Stellet 1,4 s (krijs sterft metalig weg), Supernyx 2,7 s, Singulord 3,8 s.
- Capykart: motor fysiek opgebouwd (`motor_echt()`: ontstekingsknalletjes met kleine onregelmatigheid en af en toe een mislukte, uitlaatpijp als kamfilter, blikresonanties, geratel) + backfires, 3,2 s.
- Huacasa: r3 + stenen deur schuurt open, steendreun op de bombo-tel, stenen klakken, gruis, holle galm, slotdreun, 3,4 s.

Jordi over r4 (letterlijk): "stellet lijn goed, singulord mag nog terugkomen aan het eind, alsof die door zwarte gaten heen reist zelf, de rest goed".
**Goedgekeurd → `batch8/af/`:** Stellet, Supernyx, Capykart, Huacasa (r4), Capybarrel, Kudoro (r2), Hornlet (r1), Impalar (r3). Nog niet in de ROM.

Ronde 5 (`batch8/r5/`, `singulord5()`; niet beluisterd): Singulord r4 tot hij wegdendert, dan het einde achterstevoren ingezogen (wormgat), en hij schiet er weer uit: rochel en krijs razen opnieuw langs (doppler, sneller en dichterbij) en slaan dicht met een zware dreun, 4,7 s (korter dan Cosmodome 5,19 s).

Jordi over Singulord r5 (letterlijk): "het mag nog iets meer klinken als het king crimson geluidseffect uit jojos bizarre adventure als je die kent" / "ja want dat wormgat geluid is tof maar het mag nog net iets meer namelijk".

Ronde 6 (`batch8/r6/`, `singulord6()`; effect uit het geheugen, niet gemeten; niet beluisterd): het wormgat van r5 blijft eronder, daarover een tijdsprong (`tijdsprong()`: omgekeerde galm + omgekeerde dreun, flanger, bandvertraging, harde knip), een korte stilte, dan raast hij weer langs en slaat dicht, 5,05 s (net korter dan Cosmodome 5,19 s).

Jordi over Singulord r6 (letterlijk): "hij mag korter, maar het zijn vooral meer poefjes nu, maar ze mogen korter en meer impact hebben".

Ronde 7 (`batch8/r7/`, `singulord7()`; niet beluisterd): elke aanzwelling kort en eindigend in een harde inslag (`inslag()`: lage klap die omlaag duikt + ruisklap, vervormd): wormgat → klap, korte tijdsprong → klap op de knip, stilte, terugkeer → klap; 4,3 s.

Jordi over Singulord r7 (letterlijk): "je doet steeds meer dreunen, maar het moeten er niet meer worden, de impact moet groter" / "ja en meer bas ertussen" / "alsof je een zwart gat in vliegt en dan weer uit".

Ronde 8 (`batch8/r8/`, `singulord8b()`; `singulord8()` = tussenversie, niet getoond; niet beluisterd): tweede deel als één beweging. Erin: passage + rochel steeds trager en lager (`bandrem()`), flanger zwiept steeds sneller, omgekeerde galm, harde knip in de kern. Eén klap: hij schiet eruit, toon van laag omhoog (`bandversnel()`), doppler. Doorlopende zware bas die aanzwelt, in het gat blijft en bij eruit ontlaadt; 4,5 s.

Jordi over Singulord r8 (letterlijk): "nee weer fout, de impact moet in en uit met diepe bas ertussen, nu doe je alleen in aan het einde".

Ronde 9 (`batch8/r9/`, `singulord9()`; niet beluisterd): erin → klap erin; diepe golvende bas in het gat (`gatbas()`, 0,6 s) → klap eruit, toon schiet omhoog, raast weg; 4,5 s.

Jordi over Singulord r9 (letterlijk): "nee weer fout, jezus man / KLAP IN / BASSSSS / KLAP UIT"; tijdens r10: "nu doe je dreun, dreun klap in, dreun dreun".

Ronde 10 (`batch8/r10/`, `singulord10b()`; `singulord10()` = tussenversie, niet getoond; niet beluisterd): passage zonder zware laag en shepard-toon (`passage_zonder_dreun()`), dan KLAP IN (`klap_droog()`: krak, geen lage body) – BASSSS (`basss()`, 1,1 s, 50 Hz met boventonen; 34 Hz uit r8/r9 valt op kleine speakers weg) – KLAP UIT; 3,2 s. Gemeten: onder ±130 Hz alleen energie tijdens de BASSSS.

Jordi tijdens r10 (letterlijk): "en klap 1 komt op 2 seconden, dan bas en klap uit is het einde" / "ja niet precies op 2,0, maar zodra dat intro stuk klaar is" / "want die is goed".

Ronde 11 (`batch8/r11/`, `singulord11()`; niet beluisterd): intro = r10 (tot 1,9 s), klap in precies daar, bas 1,1 s, klap uit = einde (geen echo erna); 3,3 s.

Jordi over r11 (letterlijk): "nee nu is de klap in en klap uit helemaal weg" / "kom op zeg".

Ronde 12 (`batch8/r12/`, `singulord12()`; niet beluisterd): klappen groot (`klap_groot()`: krak + vol middengebied 120-320 Hz en ±900 Hz, korte staart, geen sub), bas zachter en houdt in rond de klappen; gemeten: klappen ±70 tegen bas ±43 (rms); 3,5 s.

- **Singulord r13:** Jordi: "pak ronde 5 erbij, daar heb je een dreun waar je in gaat, maar dan een paar kleine dreuntjes tussendoor, daar moet je met bas in blijven en dan dezelfde dreun eruit, en dan allebei iets harder". r5 tot en met de dreun erin, de dreuntjes van r5 met bas eronder, dezelfde dreun eruit; beide dreunen ×1,35; 4,05 s.

- **Singulord r14:** Jordi over r13: "de dreun zit tussen 1 en 2 seconden in, daarna komen er nog allemaal kleine dreunen". Dreun erin = r5 bij 1,45 s, kleine dreunen met bas eronder, dezelfde dreun eruit; beide ×1,35; 4,25 s.

- **Singulord r15:** Jordi over r14: "nee geen kleine dreunen godverdomme", "in en uit". Intro van r5 met de dreun erin, alleen bas, dezelfde dreun eruit; beide ×1,35; 3,45 s.

- **Singulord r16:** Jordi over r15: "prima, maar je kapt hem nu te vroeg af en die eind dreun is raar". Dreun eruit klinkt nu helemaal uit, bas klinkt mee weg; 4,25 s.

- **Singulord r17:** Jordi over r16: "die moet juist gespiegeld klinken, niet precies hetzelfde zijn", "want je gaat dus uit het zwarte gat en niet nogmaals erin". Dreun eruit = dreun erin achterstevoren; 3,95 s.

- **Singulord r18:** Jordi over r17: "ja maar je kapt hem nu net te vroeg af". Na de klap eruit een uitklink tot ±4,4 s; 4,7 s.

- **Singulord r19:** Jordi over r18: "ok bijna perfect, de bas die is nu nog net te consistent, die vertraagt en komt heel kort stil te staan, voordat die weer versnelt en je het zwart gat uit gaat". Bas remt af, staat kort stil, versnelt tot de klap; 4,7 s.

- **Singulord r20:** Jordi over r19: "nu zwakt de bas te snel af, vrijwel meteen". Bas blijft vol, remt geleidelijk, staat later kort stil; 4,7 s.

- **Singulord r21:** Jordi over r20: "nu klopt het einde weer niet meer". Bas als r20 maar versnelt terug naar 50 Hz; einde vanaf 3,3 s = r18; 4,7 s.

- **Singulord af (r21):** Jordi: "prima, nog niet perfect, maar dit duurde veel te lang". Batch 8 helemaal af.

## Legendaries (`legendaries/`, 19 dec): Regiaqua, Regicosmo, Kunturay, Pumakay, Yakuray, Mamallpa
Jordi: "begin achteraan met een aantal pokemon cries maken" (= achteraan NAMEN.md). Script `tools/grounded/fu_cries_legendaries.py`, aanpak van de goedgekeurde batches (geluid van de inspiratie overdreven, eigen klankbron én eigen ritme per soort, typelaag erachter); legendaries langer (2,3–3,0 s met galm). Luisterpagina (gebouwd met `tools/grounded/fu_cries_pagina.py`): https://claude.ai/artifact/39PzjKbmSJTo3JQALfyVkh

Ronde 1 (`legendaries/r1/`, voorstel Claude, niet beluisterd, alleen spectrogram):
- Regiaqua: de echte Regi's piepen elektronisch, dus digitale bliepjes (smalle pulsgolf, licht gebitcrusht). Sonar-ping, dan een stroom bliepjes die als een draaikolk rondtolt en steeds sneller gaat, duikt aan het eind omlaag; luchtbellen erachter.
- Regicosmo: zelfde Regi-familie, andere vorm: stotterende bliepjes die in vijf treden omhoog klimmen (planeet na planeet), dan één lange glinsterende toon met ringmodulatie-beving die omlaag zwiept; pulsar-tikjes erachter (Cosmic).
- Kunturay: condors zijn bijna stom (ze sissen), dus een overdreven grote roofvogelkreet: twee vleugelslagen, één lange heroïsche kreet die stijgt en langzaam zakt, sis aan het eind; brullende vlammen zacht erachter.
- Pumakay: poema's brullen niet maar krijsen; lage grom, dan de poemagil die omhoog schiet en blijft hangen, twee dalende tjirpjes (poema's fluiten echt); Psychic-gedachtegolf + bladgeritsel erachter.
- Yakuray: aanzwellende slangensis, dan beide koppen tegelijk: holle, theremin-achtige tweeklank die uit elkaar glijdt (één omhoog, één omlaag), lange spookgalm; bellen onder water.
- Mamallpa: levende berg: aardrommel, daaruit zwelt traag één grote warme hoorntoon die een kwint omhoog gaat; op de top bloeien feeklokjes (Fairy), dan zakt alles terug.

Jordi over r1: "yakuray mag meer hissend nog, en dan dubbel, dat je echt duidelijk hoort dat die twee koppen heeft, vind m wat zwakjes, mamallpa is wel grappig want klinkt bijna als een soort console start up, maar mag nog iets meer almighty klinken"

Ronde 2 (`legendaries/r2/`, alleen deze twee): luisterpagina https://claude.ai/artifact/39PzjKbmSJTo3JQALfyVkh (bijgewerkt)
- Yakuray: kop 1 sist (lagere, ratelende band) en roept, kop 2 antwoordt met een hogere, gladde sis en roep, dan beide tegelijk (twee sissen + de twee uit elkaar glijdende kreten); kreten krachtiger (zaag-ruwheid, minder gedempt, lichte vervorming).
- Mamallpa: diepe inslag vooraan, een muur van koper (grondtoon, kwint, octaaf, elk drie ontstemde lagen) i.p.v. één hoorn, lager (73 → 110 Hz); de lichte feeklokjes (waarschijnlijk het "console start up"-gevoel) vervangen door diepe tempelklokken.

Jordi over r2: "ik vind yakuray nog erg zwakjes klinken, de rest is goed. Yakuray klinkt meer als een soort van bubbel pokemon, niet als een enorme legendarische spookhydra".

**Goedgekeurd: `legendaries/af/`** = Regiaqua, Regicosmo, Kunturay, Pumakay uit r1 en Mamallpa uit r2. Nog niet in de ROM.

Ronde 3 (`legendaries/r3/`, alleen Yakuray): bellen en holle wiebeltoon (het bubbel-gevoel) weg. Zelfde opbouw (kop 1, kop 2, samen), maar elke kop brult nu: lage zaag + blok (±95–190 Hz), raspende AM, flinke vervorming, bandfilter dat opengaat, met een zachte jankende spooktoon erboven; sissen zwaarder (lage luchtstroom eronder) maar ondergeschikt aan de brullen (brul ±3× zo luid); diepe golf i.p.v. bellen; langere galm.

Jordi over r3: "helemaal goed, noteer dat regional forms geen nieuwe cries krijgen, behalve de dustly lijn, want dat zijn geen regional forms". **Alle zes legendaries af** (`legendaries/af/`, Yakuray uit r3). Nog niet in de ROM.

## Evolutions of existing Pokémon (`evos/`, 19 dec): Hitmongroove t/m Ledinaut
Jordi: "Tijd om cries te bouwen, ga verder met de nieuwe evolutions van bestaande pokemon". Script `tools/grounded/fu_cries_evos.py`, aanpak van de goedgekeurde batches (geluid van de inspiratie overdreven, eigen klankbron én eigen ritme per soort, typelaag erachter); allemaal eindevoluties, 1,7–2,3 s met galm. Luisterpagina: https://claude.ai/artifact/3yE5BPTzxAcS7PnjiJgb1s

Ronde 1 (`evos/r1/`, voorstel Claude, niet beluisterd, alleen spectrogram en volumeverloop):
- Hitmongroove: capoeira-berimbau (geplukte snaar + kalebas-wah) in een toque "tsj-tsj DONG-DING", draaitrap-zwiep, landing in de aarde.
- Krassault: rupsband van stalen schakels die steeds sneller rammelt, hydraulische kreun omhoog, twee kanonschoten met een plens water.
- Shuppetto: twee houten klakjes, krakende marionettedraden, "heh-heh-heh-heh" in halve tonen omlaag, lange lage uithaal; twee mini-Shuppets piepen mee.
- Skinguin: korte skizwiep met ijsgeknisper, dan één lange trompetterende koningspinguïnroep (twee zwevende stemmen die snel pulseren).
- Dundragoon: lui brommend wakker worden, één trage gaap-brul die opengaat en wegzakt, "brrrt" van de boorstaart en een klein hupje.
- Alphyena: hyena-whoop die omhoog trekt, dan gegiechel dat versnelt en zakt, grom en stoot eronder.
- Bibuilder: staartklap op het water, druk geknaag/getok, kort zeurtje omhoog-omlaag, harde laatste tik.
- Sunova: zon komt op (warme majeurgloed), blij huppelend gegiechel dat stijgt, bloei van belletjes (drieklank omhoog), zacht blad.
- Krickestro: tik-tik met het stokje, drie krekels in een majeurakkoord zwellen aan, slotakkoord met feeënfonkeling.
- Solclipse: lange, langzaam stijgende zon-dreun met schurende stenen; op de top de "diamantring" (één heldere klank) + coronavlam.
- Lunacrim: drie hartslag-dreunen, elke keer lager, met een klagende tremolo-maantoon die meezakt; gebrokkel los van het ritme.
- Volugo: wind die aanzwelt (de duik), één schelle gil die voorbijscheert (doppler), vonken in het kielzog.
- Batango: ondersteboven: gekwetter zwelt áán uit niets en knapt af, twee honks (hamerkopvleerhond), vleugels klappen dicht, stroomzoem.
- Ledinaut: fanfare "ta-DAAA" (kwart omhoog), dan wegraketten met keverzoem en sterrenfonkeling.

Jordi over r1: "Ze zijn best tof, maar volgen ze ook het principe van dat ze uit een evolutie voortkomen? Ze hoeven niet allemaal hetzelfde te zijn, maar bijv Alphyena zou beetje het idee van Poochy -> mighty moeten volgen en krickestro zou zo tof zijn als we de delelewhoop orchestraal en groter en vetter maken bijv"

Ronde 2 (`evos/r2/`): per soort het motief (ritme + toonverloop) van de cry van de voorganger, gemeten met een toonhoogtemeting op `sound/direct_sound_samples/cries/`, nagebouwd met eigen klanken (niets geknipt), groter/lager, karakter van r1 erin. Ook r1 is bandbegrensd opnieuw gemaakt.
- Hitmongroove (Hitmontop: drie korte noten omhoog, lange lage brom): trapje op de berimbau, lange open DONG, draaitrap, landing.
- Krassault (Octillery: ruisige inzet, lange vaste toon, sprong omhoog): rupsband → hydraulische kreun → kanon spant (sprong) → BOEM-BOEM.
- Shuppetto (Banette: zoemende zigzag ±210–260 Hz): lach heh-HEH-heh-HEH-heh op die zigzag, lange uithaal.
- Skinguin (Delibird: trapje omhoog, vasthouden, dip, vasthouden, brom): als pinguïntrompet, een octaaf lager.
- Dundragoon (Dunsparce: korte noot, lange langzaam zakkende toon, dip, lager eind): als lome gaap-brul; de dip is het boortje.
- Alphyena (Poochyena → Mightyena: korte blaf; lange ruwe gepulste snauw + kort tweede deel): blaf, lange snauw waarvan de pulsen als gegiechel omlaag trappen, kort tweede deel = whoop omhoog; grom eronder.
- Bibuilder (Bibarel: korte ruwe stootjes, lange toon die stijgt en lang zakt): staartklap + getok, dan de lange zeur.
- Sunova (Sunflora: twee vaste frasen met een gaatje): twee blije frasen op vaste hoogte, dan de bloei.
- Krickestro (Kricketune "de-le-le-le… whoop"): de-le-le als strijkers (vijf ontstemde stemmen) + koper, aanzwellend, krekels erdoor, paukenroffel, grote whoop een octaaf omhoog met strijkers en koper, bekken, slotpauk.
- Solclipse (Solrock: vaste lage dreun met een diepe dip): dreun een octaaf lager, dip in het midden, diamantring.
- Lunacrim (Lunatone: toon, diepe dip, hoger, laag eind): drie hartslag-dreunen op die tonen, de laatste valt diep.
- Volugo (Emolga: pi-pi-PIE omhoog): dat trapje, dan de duik (wind + doppler-gil).
- Batango (Emolga-lijn): gekwetter uit Emolga-trapjes, ondersteboven; twee honks.
- Ledinaut (Ledian: twee noten omlaag, sprong omhoog en terug): fanfare da-da, ta-DAAA-aa, dan wegraketten.

Jordi over r2 (letterlijk): "Hitmongroove zou een remix mogen zijn van de hitmontop cry maar dan beetje samba achtig en een stuk langer. Krassault ook een grotere, epischere versie van Octillery met wat rupsband geluid erdoorheen, het idee van shuppetto is tof en mag je nog iets lager en langer laten gaan zelfs. Skinguin wordt meer een ski geluid dat die snel van een piste afglijdt. Dundragoon een remix van dunsparce, maar dan trager, luier, groter, sterker." · "Bibuilder vind ik heel vet, maar mag iets meer het motief van bidoof en bibarel volgen, dat tikken aan het begin moet er sws in blijven, super vet. Sunova is gewoon goed. Solclipse mag een langere, epischere, sterkere, meer eclipse versie van solrock. Lunacrim versie 1 goed. Volugo mag dat gliden aan het begin net wat langer duren. Batango mag wat meer fruitvampire achtig. Ledinaut mag wat meer Ledian remixen, maar dan langer, heroischer, kosmischer, mag best een seconde of 3 duren" · "Krickestro is geen goede remix van de delelewhoop. Pak het geluid erbij van Kricketune en remix die echt orchestraal, of lukt dat niet? Ik hoor in Alphyena ook nog steeds niet goed een Mightyena evolutie, die dat knorrige gegrom heeft, Alphyena zou eigenlijk machtiger en langer moeten zijn met typisch hyena gegiechel"

**Af:** Sunova (r2), Lunacrim (r1) in `evos/af/`. Nog niet in de ROM.

Ronde 3 (`evos/r3/`, script `tools/grounded/fu_cries_evos3.py`): waar Jordi "remix" of "versie van" zegt, is nu de echte cry van de voorganger de basis (phase-vocoder-rek, toonhoogte, lagen die de gemeten melodie en het volume volgen).
- Hitmongroove: samba-remix van Hitmontop (±100 bpm): fluitje telt af, surdo, tamborim, agogô, shaker; Hitmontops tik-tik-tik drie keer gechopt op de groove (laatste een toon hoger), berimbau-DONG, dan de hele Hitmontop-cry trager als draaiende tol, landing, fluittriller. 3,0 s.
- Krassault: Octillery x1,5 trager en 4 halve tonen lager, een octaaf lager verdubbeld met staal, rupsband rammelt de hele cry door (versnelt), de sprong omhoog = twee kanonschoten, galm. 3,1 s.
- Shuppetto: r2 lager (±20 %) en langer, uithaal 1,25 s. 2,8 s.
- Skinguin: stokprikken, bochten (ruis door een meebewegend filter + sneeuwkorrels) die steeds sneller en hoger gaan, wind, sprongetje, afremmen met sneeuwspray, klein trompetje als "jippie". 2,6 s.
- Dundragoon: Dunsparce als bandje vertraagd (lager, luier) en extra gerekt, ruwe drakengrom een octaaf lager die zijn melodie volgt, boortje. 2,7 s.
- Alphyena: Mightyena 3 halve tonen lager en x1,3 trager met een lage grom die zijn volume volgt, dan hyenagegiechel (hi-hi-hi, per noot kort omhoog-omlaag, steeds sneller) over grom, slot: Mightyena-staartje laag. 2,9 s.
- Bibuilder: tikken blijven; dan Bidoof-motief (stijgt, springt op) en Bibarel-slot (lange golvende val), als bever-zeur een kwint lager. 2,5 s.
- Krickestro: Kricketune zelf als stem (x1,25 gerekt), orkest volgt precies zijn melodie en volume: strijkers (octaaf en duodecime lager), koper (twee octaven lager), bassen; paukenroffel naar de whoop, bekken, slotakkoord. 3,4 s.
- Solclipse: Solrock x2,2 trager en 3 halve tonen lager met de zon-dreun die zijn melodie volgt; halverwege de eclips (filter sluit, donker en dun), dan diamantring + corona en de dreun komt terug. 3,0 s.
- Volugo: r2 met het glijden (wind) 0,7 → 1,25 s. 2,5 s.
- Batango: kwetter-trapjes ondersteboven, HAP in een vrucht, leegslurpen, krijsende vleerhonden (gekrakeel), één honk, vleugels dicht. 2,3 s.
- Ledinaut: Ledian origineel als opening, dan zijn melodie x2,5 trager als heldenfanfare (koper + strijkers, origineel gerekt eronder), slotnoot lang, raket, kosmische glans. 3,3 s.

Jordi over r3 (letterlijk): "Hitmongroove goed idee, maar veel meer samba geluid nog eroverheen. Krassault moet nog een klein beetje meer rupsbanden gerol over de cry heen. Shuppetto moet aan het einde echt ghostly opeens wegzakken, gewoon eerie snel. Skinguin goed. Dundragoon ook op die kleine hoge cry aan het einde na. Bibuilder geen idee wat er daar voor valse kreet komt na het goede bouw/kauw geluid, Solclipse mag nog net wat langer duren. Klinkt Batango echt als een fruitvampier en niet als een vogel? Ledinaut is nu teveel de cry van ledian en dingen erna, de cry moet de basis zijn, niet de voorkant. Krickestro aardig begin, maar het geluid moet rijker en meer orkestraal, strijkers, blazers"

**Af:** Skinguin (r3) erbij in `evos/af/`. Alphyena en Volugo (r3) kregen geen nieuwe opmerking: wachten.

Ronde 4 (`evos/r4/`, script `tools/grounded/fu_cries_evos4.py`), alleen het genoemde:
- Hitmongroove: volle batucada over de hele cry (surdo's 1e/2e, caixa in 16en met accenten, repinique-roepjes, tamborim, agogô, chocalho, cuíca, fluitjes), groove loopt door tot het slot. 3,5 s.
- Krassault: doorlopend rupsbandgerol (lage rommel die op het tempo van de schakels pulseert + klanken) over de hele cry.
- Shuppetto: lach als r3, uithaal korter, dan stort hij ineens weg (toon valt in 0,3 s naar ±30 Hz, holle zwevende boventoon, ruis die mee omlaag zuigt).
- Dundragoon: r3 zonder het boortje (het hoge eindje).
- Bibuilder: tikken ongewijzigd; de zelfgemaakte zeur ("valse kreet") vervangen door de echte Bidoof-stijging en de Bibarel-val (stukken uit hun cries, 4 halve tonen lager, iets gerekt).
- Krickestro: rijker orkest in akkoorden: violen 1 en 2 (octaaf en terts eronder), altviolen, celli, bassen (strijkers met eigen vibrato per stem, klankkast-resonanties, strijkruis), fluiten en klarinetten op de de-le-le, hoorns en trompetten op de whoop; Kricketune zelf zachter erin.
- Solclipse: Solrock x2,8 i.p.v. x2,2. 3,6 s.
- Batango: geen toon-trapjes meer (die klonken als vogel): tongklikjes, schor raspend gekrakeel dat aanzwelt en afknapt, hap, slurp, ruziënde krijsen, honk, vleugels.
- Ledinaut: de Ledian-cry is de ruggengraat over de hele lengte (bandje x0,65, x3,5 gerekt); koper en strijkers spelen zijn melodie tegelijk, kosmische laag zwelt mee, raket onder de laatste noot. 3,2 s.

Jordi over r4 (letterlijk): "shuppetto moet nog meer eerier eindigen, het is nog te veilig, bibuilder goed, maar blijf dat bouwen van aan het begin doorzetten tot het einde. Ledinaut gaat denk ik iets fout, dat is nu heel laag geratel. Krickestro hoor ik nog steeds geen blazers en strijkers, of gaat dat niet lukken? Kan je niet de tonen van Kricketune nabouwen met orkestrale instrumentatie en iets uitrekken?" · "de rest is goed".

**Af (`evos/af/`):** Hitmongroove, Krassault, Dundragoon, Solclipse, Batango (r4), Skinguin, Alphyena, Volugo (r3), Sunova (r2), Lunacrim (r1). Nog niet in de ROM.

Ronde 5 (`evos/r5/`, `tools/grounded/fu_cries_evos5.py`):
- Krickestro: Kricketune zelf eruit. Gemeten noten: ±22 snelle aanslagen op D6 (±1150 Hz), vier keer op C5 (±530 Hz), dan een glijder 620 → 1060 Hz. Die x1,3 uitgerekt nagespeeld: violen 1 en 2 (een en twee octaven lager, elke noot een nieuwe streek), fluiten op Kricketunes eigen hoogte, hobo's, akkoordbed (G-C-D) van altviolen/celli + bassen, hoorns op de grondtoon, trompetten (koper met openend filter) op de whoop, paukenroffel, bekken, slotakkoord C groot (strijkers + koper + fluit). 4,0 s.
- Shuppetto: lach als r4, de uithaal breekt hard af, korte stilte, omgekeerde galm van de lach zwelt aan, valse drieklank (tritonus + kleine secunde) zakt traag en dan snel de diepte in met bevende ringmodulatie, van ver een fluisterende lach. 3,7 s.
- Bibuilder: r4, maar het bouwen/knagen loopt door tot het einde (zachter onder de cry, af en toe een hamerklap).
- Ledinaut: het geratel kwam door een fout in het uitrekken (gaatjes tussen de frames bij sterk rekken, nu gerepareerd in `rek()`) en de verlaging; nu Ledian op eigen hoogte, alleen boven 250 Hz, x4,5 gerekt, koper (nieuw, filter gaat open met de aanblaas) en strijkers mee, slotnoot met koper, raket, kosmische glans. 3,6 s.

Jordi over r5 (letterlijk): "Krickestro hoor je nog steeds amper een orchestra erin, alsof er geluiden wegvallen? Ledinaut is echt een teringbende, daar moet je opnieuw beginnen, andere 2 goed".

**Af (`evos/af/`):** ook Shuppetto en Bibuilder (r5). Twaalf van de veertien af.

Ronde 6 (`evos/r6/`, `tools/grounded/fu_cries_evos6.py`): geen zelfgebouwd orkest meer, maar de echte orkestsamples van de game zelf (sc88pro-strijkers, trompet, hoorn, tuba, fluit, hobo, pizzicato, pauk, bekken, klokkenspel, buisklok; per sample de loop uit de smpl-chunk).
- Krickestro: Kricketunes gemeten noten (22 aanslagen, vier lage) x1,3 nagespeeld door fluit (eigen hoogte), hobo (octaaf lager), pizzicato en een legato strijkerslijn; hoorns (G-C-D) en tuba eronder, paukenroffel naar de whoop; whoop 620 → 1060 Hz op strijkers, trompetten en fluit, bekken op de top; slot C groot tutti met pauken en klokkenspel-arpeggio. 4,2 s.
- Ledinaut (helemaal opnieuw): Ledians motief (lang ±500 Hz, dan 693 → 757 Hz) x1,3, verdubbeld door trompetten en strijkers; tweede keer een kwart hoger met hoorns, tuba en pauken; slotakkoord groot (trompetten, strijkers, hoorns, tuba, roffel, bekken, buisklok, klokkenspel, raket en glans). 3,7 s.

Jordi over r6 (letterlijk): "ledinaut moet niet zo orkestraal, moet meer heroisch, hoeft ook niet per se een namaak van ledian te zijn. Krickestro bijna goed, doe toch maar het tempo van kricketune aanhouden en dan idd die finish erna".

Ronde 7 (`evos/r7/`, `tools/grounded/fu_cries_evos7.py`):
- Krickestro: r6, maar de noten van Kricketune op zijn eigen tempo (niet meer x1,3); whoop en slot als r6. 3,9 s.
- Ledinaut: geen orkest; heldenroep in D (opmaat A4-A4, sprong naar D5, F#5, lange A5 met vibrato), powerakkoorden, kick + snare, bekken, kosmische staart (raket + glans). Drie varianten: A synth-koper (3,1 s), B elektrische gitaar uit de game met powerchords (3,1 s), C als A met vooraf een kort Ledian-tjirpje (3,5 s).

Jordi over r7 (letterlijk): "Krickestro goed, Ledinaut variant met de gitaar".

**Alle veertien af (`evos/af/`, 19 dec):** Krickestro (r7) en Ledinaut (r7-B, gitaar) erbij. Nog niet in de ROM (stappen onder de Gnome-lijn).

## Regionaal (`regionaal/`, 19 dec): Dustly, Hauntflare, Gengas, Harpiary, Mr. Prime, DJ Rotom, Salticonda
Jordi: "volgende groep cries, begin van achter, vanaf de dustly lijn". Alle regionale soorten die een eigen cry krijgen. Script `tools/grounded/fu_cries_regionaal.py`; evoluties volgen het gemeten motief van de voorganger (Gastly 2,4 kHz sissen → tonen omhoog; Haunter laag 160–200 Hz → 550–650; Gengar 350 > 267 > 575 > 290 > 520; Rufflet 1480 → 900; Mr. Mime stapjes 176 → 514; Silicobra dalend gesis 1560 → 650, Sandaconda ±450 Hz met dip). Luisterpagina: https://claude.ai/artifact/LqvkWUQqcRmZcRSzZAzYMv

Ronde 1 (`regionaal/r1/`, voorstel Claude, niet beluisterd, alleen spectrogram):
- Dustly: stofwolkje dat fluitend rondwervelt (smalle draaiende ruisband) met knisperende stofkorrels, dan een klein sluw "ke-ke-kee" omhoog (Gastly-vorm), 1,4 s.
- Hauntflare: protoster klopt laag op Haunters hoogte, twee jets "FWOOSH, FWOOSH" (tweede hoger), spookjank omhoog naar ±650 Hz; de wervel van Dustly eronder, 1,9 s.
- Gengas: Gengars lachfiguur (mid-laag-HOOG-laag-hoog) langer en raspend (pulsgolf door meebewegende wah), diepe golvende wolkenbanden van een bruine dwerg, wervel en radioknetter (aurora), 2,2 s.
- Harpiary: "SJING" van de stalen klauwen, één lange klagende harpijkreet (de echte harpij-arend roept dun en jammerend) die hoog inzet en wegzakt, twee zware vleugelslagen met staalklank, 2,2 s.
- Mr. Prime: zwiep-zwiep met de wandelstok, TOK (houtklap van de game), deftig "hm-hm-HMM" op tuba en hoorn (game-samples) langs Mr. Mimes stapjes omhoog, monocle-pling, 2,2 s.
- DJ Rotom: scratcht de echte Rotom-cry op een beat van 140 bpm (kick, snare, hihat uit de game): vooruit, "wikka-wikka" over de hoge noot, baby-scratch over de lage, drop met vonk, plaat stopt. Remix van dezelfde soort (zoals bij de evos toegestaan), 2,2 s.
- Salticonda: drie zware windingen schuiven met knarsend zout, dan een lage raspende kreun (Sandaconda-vorm) met dalend gesis (Silicobra-vorm), accu zoemt aan en ontlaadt in een vonk met doffe plof, 2,5 s.

Jordi over r1: "dustly lijn echt vreselijk, klinken helemaal niet zoals de pokemon eruit zien, het zijn een soort hemellichamen he. Harpiary veel te hoog in alles, mr prime moet veel meer gentlemanly en correct klinken, dj rotom ok idee, maar mag veel meer scratches, remix achtig, alsof die actief een hele vette mix van de cry aan het maken is. Salticonda goed"

**Af:** Salticonda (r1) in `regionaal/af/`. Nog niet in de ROM.

Ronde 2 (`regionaal/r2/`, `dustly2()` t/m `djrotom2()`):
- Dustly-lijn als hemellichamen: wijde, zwevende klankwolken (drie licht ontstemde lagen per toon), echte ruimtegeluiden (whistlers, chorus-tjirps, radio-uitbarstingen) en lange ruimtegalm; geen gas-gesis, stofgeknisper of pulsgolf-lachje meer. Dustly: stofwolk die samentrekt (klankwolk zwelt aan en stijgt een halve toon) + twee tjirpjes omhoog. Hauntflare: kloppende kern, ontbranding (whistler), twee lichtstralen omhoog, gloed naar 550–880 Hz. Gengas: enorme klankwolk die traag draait, Gengars lachfiguur als planeetklokken (buisklok + strijkers uit de game), radio-uitbarstingen.
- Harpiary: zelfde opbouw, alles een octaaf lager, meer rasp.
- Mr. Prime: nette tik, "ahum" op tuba, keurig frasetje als buiging (hobo + strijkers, IV–V–I) langs Mr. Mimes stapjes, monocle-pling, nette tik; geen zwiepen meer.
- DJ Rotom: live mix (3,7 s): filterintro, wikka's, stotter-edits, chirp, transformer, backspin, drop met 808-bas op Rotoms melodie (laag-hoog-laag), scratch-rol, plaat stopt.

Jordi over r2: "harpiary is te hoog en niet staal genoeg, de dustly lijn goed begin, maar moeten nog iets giftiger en fouter klinken, mr prime is nu teveel een muziekje, dj rotom is nu echt een bende, het klinkt niet als een fatsoenlijke remix maar eerder als een glitch"

Ronde 3 (`regionaal/r3/`, `dustly3()` t/m `djrotom3()`):
- Dustly-lijn: r2 als basis + valse klankwolken (tritonus, kleine secunde) met zure ringmod-zweem, borrelende gifbellen, slotjes die omlaag wegzakken; Gengas met een valse tweede buisklok.
- Harpiary: kreet 330–580 Hz, door metalen resonanties (`staalstem()`), metaal schraapt mee, KLANG van de klauwen, vleugelslagen met staalklank.
- Mr. Prime: geen frasetje meer maar één cry: tik, Mr. Mimes stapjes als één glijdende toon, monocle-ting. A = hobo uit de game een octaaf lager; B = Mr. Mimes eigen cry trager en lager.
- DJ Rotom: nette remix op 120 bpm, alles op de tel: cry heel, vier vloeiende baby-scratches op de achtsten, stukjes op de tel, slot met bas, plaat stopt (3,4 s).

Jordi over r3: "harpiary mag scherper, strenger, sterker, meer een roofvogel kreet met staal erin, mr prime b mag je nog iets strakker en netter, dan is die goed, dj rotom beter, maar kan nog iets meer een dj-beat worden, met een drum beat op de scratches en net wat beter getimed op de tel". Over de Dustly-lijn (r3) nog geen reactie.

Ronde 4 (`regionaal/r4/`, `harpiary4()`, `prime4b()`, `djrotom4()`):
- Harpiary: roofvogelkreet "KRIE-AAAH" met harde aanzet, snerpende bovenresonantie (2–3 kHz), raspend en hard vervormd zonder terugvouwen (`vervorm()`, 4x overbemonsterd), grondtoon laag (480–680 Hz); staal erin via metalen resonanties en metaalglans; KLANG vooraf, stalen vleugelslagen.
- Mr. Prime B: cry precies bijgesneden, tik vlak ervoor, ting precies op het eind, minder galm.
- DJ Rotom: boom-bap-beat (kick, snare + klap op 2 en 4, hihats op de achtsten) die ook onder de scratches doorloopt; elke klank met zijn gemeten inzet precies op de tel (`inzet()`).

Jordi over r4: "harpiary lijkt nergens op, veel te zwak, braviary krijst veel meer, dat mag harpiary ook, maar dan iets meer metallic, mr prime mag iets de mr mime cry in iets langzamer, zodat het meer classy klinkt. dj rotom moet de rotom cry veel eerder remixen, niet pas als die klaar is, wel 4 sec lengte idd"

Ronde 5 (`regionaal/r5/`, `harpiary5()`, `prime5()`, `djrotom5()`):
- Harpiary: KLANG + krijs naar Braviary, metallic (`metaal()`: staalplaat-resonanties + ringmod-glans). A = Braviary's eigen cry iets langer en licht vervormd, metallic gemaakt; B = eigen klank die Braviary's gemeten toonlijn en volume volgt.
- Mr. Prime B: als r4, Mr. Mimes cry een kwart langzamer (phase vocoder, zelfde toonhoogte).
- DJ Rotom: remix vanaf tel 1 (de cry speelt niet eerst heel): stukjes, scratches, begin van de cry, scratches laag, slot, plaat stopt; 4 s.

Jordi over r5: "harpiary a maar, dj rotom is nu echt heel goed, mr prime ook prima". **Af (`regionaal/af/`):** Salticonda (r1), Harpiary (r5-A), Mr. Prime (r5), DJ Rotom (r5). Dustly-lijn (r3) wacht nog. Nog niet in de ROM.

Jordi over de Dustly-lijn r3: "dustly lijn is goed, zet naar af". **Alle zeven regionale cries af (`regionaal/af/`, 19 dec):** Dustly, Hauntflare, Gengas (r3), Salticonda (r1), Harpiary (r5-A), Mr. Prime (r5), DJ Rotom (r5). Nog niet in de ROM.

## Gnome-lijn (`gnome/`, 18 dec)
Jordi (letterlijk): "Gnomini een korte cry beetje lijkend op Makuhita, maar meer alsof het een latere gen pokemon is, wel beetje kabouter achtig maar geen hoge stem. Beetje houah geluid." · "Gnomad wordt iets zwaarder en iets langer." · "Gnometrotter wordt echt een huhuhheyho net iets zwaarder. En dan rock versie beetje geblokkeld steen geluid erachter. Grass geritsel van bladeren en ijs een beetje krakend ijs"

Ronde 1 (`gnome/r1/`): stem met menselijke klinkers, ademruis, ruisgalm.

Jordi over r1: "Ik vind ze een beetje teveel ruis klinkend, plus de stemmen zijn echt mensen stemmen en niet genoeg pokemon cries"

Ronde 2 (`gnome/r2/`): FM-synthese (creature-stem met grommende onderboon, lichte vervorming), geen ademruis, galm = 3 korte echo's; Rock = getoonde steenkloppen, Grass = korte ritselstootjes (zachter), Ice = getoonde krakjes + ijstinkels. Zelfde lettergrepen en toonverloop.

Jordi over r2: "ik ben geen fan van de stem sample, klinkt echt uncanny, nog steeds te menselijk, niet als andere pokemon cries"

Ronde 3 (`gnome/r3/`): geen zelfgemaakte stem meer, maar bestaande cries geknipt, in toonhoogte verschoven en gestapeld (`r3()` in het script). Gnomini A = Makuhita (iets hoger) + Impidimp-laag; B = Makuhita + begin van Hatenna. Gnomad = Makuhita lager/langer + Morgrem. Gnometrotter = hu-hu (Bonsly, lager) + hey (Makuhita hoog) + ho (Hariyama lager), Grimmsnarl zacht eronder; lagen Rock/Grass/Ice uit r2.

Jordi over r3: "tja dit is gewoon makuhita"; daarna, over bestaande cries knippen en stapelen: "nee stop met deze methode". Die methode niet meer gebruiken. Volgende aanpak: nog open bij Jordi.

Jordi: "doe eens een suggestie, je kan prima geluiden maken, maar misschien stuur ik je een verkeerde kant op". Ronde 4 (`gnome/r4/`, voorstel Claude): geen stem, een synth-motiefje. Gnomini "bwo-HUP!" (laag-hoog hupje = waggelstap), Gnomad lager met een extra stapje, Gnometrotter het hu-hu-hey-ho-ritme als marsje; pulsgolf met snelle aanzet-buiging, lichte grom, octaaf eronder, houten/aardewerk tikje op de hoofdtel. Lagen Rock/Grass/Ice uit r2.

Jordi over r4: "stuk beter, misschien iets te dof nog? En bij rock hoor je iets te weinig gebrokkel". Ronde 5 (`gnome/r5/`): zelfde motiefjes, helderder (filters ±3,5 kHz i.p.v. ±1,9 kHz, iets meer drive); Rock: kloppen + gebrokkel (veel kleine vallende steentjes), laag harder.

Jordi over r5-Rock: "het gebrokkel bij rock mag afwijken van het ritme, gewoon wat gebrokkel los op de achtergrond van rotsen die breken". Ronde 6 (`gnome/r6/`, alleen Rock): ritmische kloppen weg; willekeurig vallende steentjes + drie losse breuken (krak + lage rommel), niet op de tel. Overige vier: r5.

**Goedgekeurd (Jordi, 18 dec: "goedgekeurd"; "zet ze nog niet in de rom", "maar wel goed in de repo"): `gnome/af/`** = Gnomini, Gnomad, Gnometrotter (Grass), Gnometrotter (Ice) uit r5 + Gnometrotter (Rock) uit r6. Nog niet in de ROM.

**Later in de ROM (zodra de soorten erin staan):** wav naar `sound/direct_sound_samples/cries/<naam>.wav`; `CRY_<NAAM>` in `include/constants/cries.h` vóór `CRY_COUNT`; `cry Cry_<Naam>` en `cry_reverse Cry_<Naam>` in `sound/cry_tables.inc` (na Pecharunt, binnen `P_CRIES_ENABLED`); label + `.incbin` in `sound/direct_sound_data.inc`; `.cryId = CRY_<NAAM>` in de soortdata.

Ronde 1:

| Soort | Bestand | Wat |
|---|---|---|
| Gnomini | `gnomini.wav` (0,7 s) | "houah": h → oe → a, toon ±205 Hz, gegrom |
| Gnomad | `gnomad.wav` (0,9 s) | zelfde, ±165 Hz, langer, lage laag eronder |
| Gnometrotter (Rock) | `gnometrotter_rock.wav` (1,6 s) | "hu-hu-hhey-ho" ±140 Hz + hobbelig steengeklop |
| Gnometrotter (Grass) | `gnometrotter_grass.wav` | idem + bladgeritsel |
| Gnometrotter (Ice) | `gnometrotter_ice.wav` | idem + ijsgeknisper, lage kreun, ijstinkels |

Aanpassen: toonhoogte/lengte in `main()` en `gnome_voice()`/`heyho()`; mengverhouding van de laag is het derde argument van `finish()`.
