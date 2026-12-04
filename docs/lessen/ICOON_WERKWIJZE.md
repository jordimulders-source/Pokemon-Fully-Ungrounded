# Methodiek party-iconen (de enige bron; verplicht)

Dit bestand is de enige werkwijze voor iconen. Andere bestanden zijn naslag: `rug_icoon_studie/EISEN_ICOON.md` (viscacha-studie, normen, citaten), `rug_icoon_studie/verhoudingen/STUDIE_VERHOUDINGEN.md` (meetstudie), `icoon_proefrit/` (proefrit 28 nov). Spreken die dit bestand tegen, dan geldt dit bestand.
Werkvoorraad: `docs/concept/sprites/icoon_pijplijn/WACHTRIJ.md`. Opdracht voor een uitvoerend gesprek: `docs/concept/sprites/icoon_pijplijn/SESSIE.md`.

## 0. Nooit meer (Jordi heeft dit al gecorrigeerd; elke nieuwe correctie komt hier, in dezelfde beurt)
| # | Fout | Jordi | Wat wél |
|---|---|---|---|
| 1 | Zelf tekenen: tekstrasters, vrij geplaatste pixels, nagetekende vormen of gezichten | "maar dat komt omdat je weer zelf aan het tekenen bent" · "dat moet echt verboden worden" · "tekenen is helemaal nieuw geometrische vormen maken, dan maak je ze veel te recht of te rond" | Elke pixel komt uit een reductie van een model of uit een bestaand icoon. Een paar gelogde pixelfixes mag: "er is een verschil tussen een paar pixels fixen en tekenen he"; een fix volgt de omtrek van het model |
| 2 | Schrappen van de front (rijen/kolommen weg, één factor): lo-fi, rechte lijnen, geen schaduw | "het zijn allemaal teveel verkleiningen ... lo fi sprites, zonder schaduw die niet lekker meescalen" · "cholucha is een en al rechte lijnen" · "dat is bij geen enkele icoon zo" | Per soort (nooit in batch): kop/gezicht als eigen onderdeel met grotere factor, oog 1-op-1, schaduw per deel (`schaduw.py`), rechte stukken meten (`hoekig_meet.py`) |
| 3 | Een precieze verkleining van een recht kijkende front | "want dat is een precieze verkleining en hij staat niet goed in driekwart" · Shuppetto: "niet driekwart" | Claude draait nooit zelf een pose (Jordi: "claude kan voor zover ik gezien heb van een zijwaartse pose geen driekwart pose maken"). Driekwart komt uit de bron: een front die al driekwart staat, of Gemini |
| 4 | Een ronde soort hoekig of uitgebold gemaakt | "jigglypuff en marill blijven namelijk netjes rond en cuyby is wat uitgebold" | Houding "rond": alleen het gezicht draait |
| 5 | Ongelijke factoren horizontaal/verticaal | "de proporties kloppen niet meer" | Eén factor (exacte k×k) per onderdeel, horizontaal = verticaal; kop/gezicht mag wel een grotere factor dan het lijf (nr. 2, meetstudie kop ×1,25) |
| 6 | Pupil of oogkleur verloren | "het oog moet altijd een uitzondering zijn op je algemene regels, want een pupil blijft altijd zichtbaar, zelfs in het icoon" | Oogvak in de config: pupil wint bij ≥ 1, glans blijft; oogkleur via `near` op kleurtoon |
| 7 | Plat, zonder schaduw | "Verder allemaal prima, alleen ze missen schaduw" · "check ook voor schaduw" | Model met schaduw (licht linksboven); bij route 1 `schaduw.py` |
| 8 | Inhammen uit het model dichtgezet | "ah ik zie het, je hebt gelijk" (Cuyby r9 werd een blok) | Omtrek van het model blijft |
| 9 | Paletten aangepast of omzeild | "ik wil niet met de paletten gaan klooien" · "Wailmer en Wailord worden ook roze" | Alleen `icon_palettes/pal0–5`; kleurtoon kiezen met `near` (crème → lichtgeel/kaki zoals Sandygast) |
| 10 | Kop/gezicht vrij bedacht, niet herkenbaar | "de rest van het hoofd is volledig verknald" · "je herkent de viscacha niet goed meer terug" | Eis 0: lijkt op de front. Model afkeuren en opnieuw vragen, niet repareren |
| 11 | Werk dat niet af is aan Jordi laten zien | "ik wil pas een versie zien als die echt af is" | Alleen af-versies; alleen echte keuzes (A/B) eerder |
| 12 | Iets "rustiger/egaler" maken | "als je iets 'rustig' vindt is dat een ander woord voor ... verknald" | Nooit gladstrijken |
| 13 | Batches bouwen voordat het recept bewezen is | (41 route 2-iconen afgekeurd, 28 nov) | Eerst de proef (gesprek 1) en Jordi's akkoord |
| 14 | Een werkwijze schrijven op een verouderde stand | (28 nov: twee tegenstrijdige methodieken) | Eerst `git fetch` en recente `claude/*`-branches nalopen (AGENTS.md) |
| 15 | Gemini-icoonmodel (route G) zonder te kijken naar de vorm van de soort | Zapacha: "compleet anders" · "Zapacha is echt een balletje geworden, waar die dat niet is, ook in de goedgekeurde versie niet" · "Cholucha en Hexpress zijn versimpeld, maar geen balletjes geworden" · "het ligt heel erg aan de pokemon vorm" | Route G alleen voor vormen waar hij geen balletje maakt (proef: lang/hoog, complex); compacte dieren niet. Na het model: kleuren niet muffled, vormen ronder, pupillen terug, nette afwerking |
| 16 | Rechthoekige iconen | "Wel erg rechthoekig, geen enkel icoontje moet rechthoekig zijn" | Omtrek rond, geen rechte stukken (`hoekig_meet.py`: ≤ 0,27 recht, ≥ 46 trapjes) |
| 17 | Grauwe, "muffled" kleuren (per pixel de dichtstbijzijnde paletkleur) | "de kleuren zijn heel muffled he" | Hoofdkleur eerst: "Pikachu hoort altijd geel te zijn", "Wailmer en Wailord zijn roze, dus dat is wat minder belangrijk". Palet kiezen op de hoofdkleur, tinten op licht/donker-volgorde |
| 18 | Veel rondes per icoon | "20 rondes per sprite zijn we weken bezig en heb ik weinig zin in" | Liever kiezen uit varianten dan repareren |
| 19 | Een zijaanzicht (profiel) als icoon voorstellen, met Zigzagoon als "opzij" | "ik vind zigzagoon echt driekwart staan" · "zigzagoon wordt alleen wat meer van boven bekeken, dat maakt niet zo uit of het van boven is of niet" | Iconen staan in driekwart (§0 nr. 3); een profiel is geen icoonpose. Of het van iets boven bekeken is, maakt niet uit |
| 20 | Route O: Gemini-driekwartframe in overworldstijl als icoonbron (test O, Zapacha + Coathief) | Zapacha: "een andere interpretatie, wat meer op 4 poten staand dan onze sprite, niet heel slecht, maar voor dat specifieke ontwerp lukt het niet" · Coathief: "hallucineert gemini er meer een brilbeer hoofd op" | Route O niet voor slanke vormen. Wel bewezen en herbruikbaar: `icoon_pijplijn/kleur.py` (kleurvertaling, Jordi: "in alle andere afbeeldingen is geel nog geel") |
| 21 | Omlijning boven 15 / onder 14 (regel uit de vanilla GBA-iconen, die de game niet toont) | Na de Gen 7–9-vergelijking (test A): "1 ja, maar pas zapacha maar niet meer aan" | Hele omtrek index 15, zoals alle in-game iconen (`icon.png`, Gen 1–9); `icoon_check.py` toetst dat, `o_naar_icoon.py` doet het standaard. Goedgekeurde iconen (Zapacha) niet aanpassen |
| 22 | Een icoon perfect willen maken | "ze hoeven niet perfect te zijn, kijk bijv naar farigiraf, dat is ook geen mooi icoontje, maar dat maakt niemand uit. Ze moeten gewoon oke zijn en niet negatief opvallen" | Lat §1; een restpunt dat niet negatief opvalt (Cholucha iets hoekig) laten staan |
| 23 | Route 2+ (test B): front per onderdeel verkleinen met losse factoren | Zapacha: "Zapacha is duidelijk minder mooi dan het goedgekeurde icoon, omdat de verhoudingen telkens net anders een beetje lijken af te wijken en het goedgekeurde icoon netjes en smooth is" · "vergelijk de staarten met de al bestaande staarten in pokemon van gen 7-9, evenals belijning en de vormen" | Staarten, belijning en vormen toetsen aan echte Gen 7–9-iconen (`icoon_pijplijn/staart_vergelijk.py`) |
| 24 | Maatwerk per soort met krabbels van Jordi als uitweg | "maatwerk met krabbels wil ik echt niet gaan doen, dan zullen we een andere methode moeten gaan zoeken nog" | Lukt een recept niet: een andere methode zoeken via de ijking (§3), niet uitwijken naar krabbels |
| 25 | Per soort itereren tot het goed is | "niet tot in den treurigheid itereren" | Iconen in bulk tot 80–90 %; Jordi loopt één vel door en zegt per vorm wat beter kan (§4) |
| 26 | Jordi iets voorleggen wat een agent of script al had kunnen controleren | "ik merk dat Claude steeds laagdrempeliger om mijn mening gaat vragen met dingen die niet eerst mijn kant op hadden gehoeven, omdat een agent dat al had kunnen controleren" | Vóór elke vraag aan Jordi: scripts (C1–C8) groen en een verse keurder-agent met §0 en C1–C8 heeft gekeurd; wat fout is wordt eerst gerepareerd. Naar Jordi gaat alleen wat geen agent kan beslissen: smaak, herkenbaarheid op het eindvel, echte keuzes |
| 27 | Route 2++ (test 2++): route 2+ met vaste regels (C1 verdikken in de front, C4 gladregels, C6 factoren per bouw) | "ja ook voor het oog zijn dit echt geen mooie sprites en ze halen de 6-7/10 ranking niet" | Front per onderdeel verkleinen vervalt voor slanke vormen; meetpunten halen is niet genoeg, de lat is ook het oog (6–7/10). Andere route zoeken (§3), niet verder tunen |
| 28 | De kijkhoek van de front aanhouden | "de hele poses niet kloppen, nu met de pidgeotto vergelijking zie je het perfect, de hele hoek is veel meer van bovenop" (test P, Princadee naast Pidgeotto) | Een party-icoon kijkt veel meer van bovenaf dan de front; de bron moet die hoek hebben (test H, `ROUTES_TESTEN.md`) |
| 29 | Een afwijkende pose afkeuren alleen omdat hij afwijkt van de front | "Maar dat is het hele idee van test P, het is blijkbaar lastig om voor elke sprite de pose na te maken, de game zelf doet dat ook niet" · "ik bedoel coathief komt beter uit de verf met zijn staart zoals in de sprite, maar als we geen methode kunnen vinden die dat netjes namaakt, dan is dit een optie, maar daarom is het een test" | Keur op herkenbaarheid (§1 A/B); kenmerken zoals in de front blijven beter als een methode dat netjes kan |
| 30 | Frame 2 per script: alles 1 px omlaag en alleen de allerlaatste rij laten staan (de klauwrij verdween) | "Frame 2 knip je alleen de onderste pixelrij weg, hoort dat? Is dat bij andere iconen ook zo?" · keuze: "zoals tranquill" | Zoals de in-game iconen (Tranquill, Pikachu, Bulbasaur): lijf 1 px omlaag, onderste 4 rijen (voeten) blijven, de rij erboven valt weg; `icoon_pijplijn/frame2.py`, gebruikt door `o_naar_icoon.py` en `model_naar_icoon.py` |
| 31 | Een kijkhoekmodel afkeuren omdat een attribuut vereenvoudigd is (Kudoro-hoorns: staven met een knik i.p.v. spiralen) | "kudoro vind ik grotendeels non issues, als het design klopt en de hoek goed staat vind ik het prima, de hoorns zien er ook nog prima uit. Het gaat toch niet perfect naar een icoon vertalen. Kijk eens naar hoe Wyrdeer vertaald is" | Keur op design + hoek; een vereenvoudigd attribuut is consistent met echte iconen (Wyrdeer-gewei → simpele stokjes) |
| 32 | Voor elke nieuwe bouwvorm een aparte test voorstellen (H4: humanoïde, vleugels, vormloos, laag) | "ik wil niet tot in de eeuwigheid tests gaan doen, ik wil het zodanig voor elkaar hebben dat Claude zelf passende prompts zou kunnen bedneken, dat het niet in 1 keer werkt is prima, maar ik wil voorkomen dat ik continu moet prompten, voor elke uitzondering 9 tests draaien helpt dan niet" · "je vindt niet dat die vergelijkbaar zijn met sunperor? Hitmonlee hoeft niet in een omhaal pose." | Een nieuwe bouw afleiden van de dichtstbijzijnde geteste bouw (rechtop, liggend, viervoeter, slang, voorwerp); rare frontpose = één poseverandering naar een gewone stand. Uitzonderingen oplossen in de pijplijn zelf, niet met nieuwe tests |
| 33 | Een nieuwe route op Zapacha ijken (§3 stap 1) terwijl de methode helemaal anders is | "het is niet meer nodig om zapacha te vergelijken omdat we hele andere methodes aan het doen zijn" (29 nov, na test H2) | Een nieuwe route toetsen op soorten van de bouw waarvoor hij bedoeld is, naast echte iconen van dezelfde bouw; Zapacha (af) niet als verplichte ijking |
| 34 | In een modelgesprek (route H, stap 1) zelf iconen gaan bouwen uit de vastgelegde modellen en een nieuwe Gemini-ronde voorstellen omdat de reductie tegenviel (gesprek 1, 4 dec) | "Jij moet geen iconen bouwen. Dat komt later. We maken alleen de modellen. Iconen bouwen komt later. Nieuwe modellen zijn niet nodig want de modellen zijn goed" | Een iconengesprek uit de wachtrij levert alleen de kijkhoekmodellen (vastgelegd in `hoek_fiches.json`); het icoonrecept op die modellen is een latere, aparte fase |
| 35 | Een kijkhoekmodel als goed vastleggen dat nog (bijna) het vooraanzicht is, en "de modellen zijn goed" lezen als akkoord op modellen die Claude net voorstelde (Cryomet h_p4a, Scrapstack h_p3a, gesprek 1) | "Scrapstack is gewoon het vooraanzicht. Cryomet klopt ook niet. Die zijn niet af. We kunnen niet verder tot die wel af zijn" | Keurpunt (2) hoek strikt toetsen: de bovenkant moet echt te zien zijn, anders mislukt; een model staat pas vast na Jordi's akkoord op dát model. Een gesprek is pas klaar als alle modellen af zijn |

## 1. Lat
**Twee eisen voorop (Jordi, 29 nov, test P):** "ja wederom, icoontjes hoeven niet perfect te zijn, we moeten verder en we moeten iets hebben dat A) de pokemon herkenbaar is en B) niet negatief opvalt". Keurders wegen A en B zwaarder dan losse meetpunten (C1–C8); een gemist meetpunt is geen afkeur als A en B goed zijn (Coathief p1: op meetpunten afgekeurd, door Jordi "echt nog goed te herkennen").
"Shuppetto niveau is voor alle 119 prima, het hoeven geen geweldige icoontjes te zijn, herkenbaar en niet negatief opvallen is prima" (28 nov). Iconen zijn "minder belangrijk, maar het moet er wel zijn": zo weinig mogelijk werk voor Jordi en Claude. Kleine aanpassingen keuren is prima. "Ze hoeven niet perfect te zijn, zolang ze maar niet negatief opvallen ... maar ze moeten wel gewoon kloppen." Eis 0: hij lijkt op de front ("dat is het belangrijkste van de hele eisenlijst"). Consistent tussen de echte iconen, geen kunststuk.

**Consistent, niet perfect (Jordi, 29 nov):** "ze hoeven niet perfect te zijn, wel consistent. Dat zit hem in dingen als niks kleiner dan 3 pixels dik (indien dat echt zo is) hetzelfde belijnd en gekleurd, smooth ronde vormen en niks hoekig en misschien nog andere consistenties die ik gemist heb". Meetbaar als consistentielijst (alle iconen hetzelfde; gemeten op de in-game `icon.png`, Gen 1–9):
| # | Consistentie | Norm | Check |
|---|---|---|---|
| C0 | **Eerst op het oog:** zou dit icoon een 6–7/10 halen naast echte iconen? Keurder toetst dit vóór C1–C8; meetpunten halen is niet genoeg (test 2++: alles bijna binnen de norm, toch afgekeurd) | Jordi: "ja ook voor het oog zijn dit echt geen mooie sprites en ze halen de 6-7/10 ranking niet" | keurder-agent op het vel (1× tussen echte iconen + 8×) |
| C1 | Geen deel dunner dan 3 px: ook een dunne staart of poot is lijn – kleur – lijn. Uitzondering (Gen 3-data, `EISEN_ICOON.md` 13e): snorharen, antennes en draden buiten het silhouet mogen 1-px stompjes in de lijnkleur zijn (Meowth, Persian, Cutiefly) | dunne delen (strook ≤ 2 px, alleen lijn) ≤ 0,05 (Gen 7–9 mediaan) | `staart_vergelijk.py` (dunne delen) |
| C2 | Zelfde belijning: omtrek 1 px, helemaal index 15, zonder inkepingen; weinig binnenlijnen | rand 100 % 15 (§0 nr. 21); binnenlijnen 0,09–0,26 | `icoon_check.py` |
| C3 | Zelfde kleuring: 7–11 kleuren uit één icoonpalet, grote vlakken met 1–2 tinten, licht linksboven, hoofdkleur blijft | kleuren 6–11; palet = hoofdkleur | `icoon_check.py`, paletregel §2 |
| C4 | Smooth en rond, niets hoekig | recht ≤ 0,27, trapjes ≥ 46 (mediaan 52) | `hoekig_meet.py` |
| C5 | Zelfde maat en plek | hoogte volgens fronthoogte (±3), onderkant y 27–30, midden x 15 | `icoon_check.py` |
| C6 | Zelfde verhoudingen per bouw: grote kop, compact lijf, korte poten | factoren uit `REGELS_PER_BOUW.md`, één set per bouw | handmatig op het vel |
| C7 | Ogen leesbaar | pupil of glans zichtbaar (§0 nr. 6) | handmatig op het vel |
| C8 | Zelfde frame 2 | lijf 1 px omlaag, onderste 4 rijen (voeten) blijven (`frame2.py`, §0 nr. 30) | `icoon_check.py` |
C0 komt uit test 2++; C1, C6 en C7 zijn aanvullingen van Claude op Jordi's lijst ("misschien nog andere consistenties"); C1 en C6 nog niet in één script.

## 2. Recepten (wat bewezen is; per soort vastgelegd in WACHTRIJ.md)
Uitgangspunt (Jordi, 29 nov): "1 methodiek die voor alle vormen werkt gaat niet lukken denk ik". De werkwijze (§0, ijking, stappen, grenzen) is voor alle soorten gelijk; het recept verschilt per vormklasse (route 1, massief, slank, recht kijkend), vastgelegd per soort in WACHTRIJ.md.
Een recept is pas bruikbaar als Jordi het op een echte soort heeft goedgekeurd. Bewezen op 28 nov:
| Route | Wanneer | Recept | Bewijs |
|---|---|---|---|
| 1 | Regional form met dezelfde vorm als het origineel (Jordi bevestigt) | Origineel icoon omkleuren (`icoon_proefrit/route1.py`), kenmerken uit dat icoon, schaduw met `schaduw.py` | Oddish, Staryu, Starmie, Grimer, Muk, Abra, Mr. Mime, Silicobra, Poliwag |
| 2 | Front staat al in driekwart of opzij | `icoon_proefrit/route2.py`, per soort: oog 1-op-1, dunne diagonalen via exacte 2×, alleen gelogde pixelfixes; daarna `schaduw.py` | Shuppetto ("6 of 7"), Pincurchin. In batch afgekeurd (§0 nr. 2, 13) |
| 3 | Front kijkt recht | Eerst Gemini-driekwartmodel op frontgrootte (prompt: `cuyby/icoon/r3/PROMPT_DRIEKWART.md`; rond: alleen het gezicht draait), dan route 2 op dat model | Cuyby ("hoger dan 6-7") |
| G+ | Massieve vorm (vulgraad ≥ 0,55, kolom Vorm in WACHTRIJ) | Gemini-icoonmodel (prompt: `icoon_pijplijn/prompt.py`, houding per soort) → `o_naar_icoon.py` + `kleur.py`, recept a2: palet vast op de hoofdkleur (één regel reden), `donker_marge` 90, hele rand index 15 (§0 nr. 21); config per soort zoals `lama/fase3/icoon/a1/config.json` | Cholucha, Hexpress (test A, 29 nov: "oké") |
| slank | Slanke vorm (vulgraad < 0,55) | nog geen: 2+ (test B) en 2++ (test 2++) afgewezen (§0 nr. 23, 27) | — |
| H (stap 1: model) | Alle open soorten behalve rond en route 1 (§0 nr. 28: de bron moet de icoonhoek hebben) | Kijkhoekmodel via Gemini per soort: fiche in `icoon_pijplijn/hoek_fiches.json` → `hoek_prompt.py` → `prompts/GESPREK_<n>.md`; regels, blokken en keuring in `icoon_pijplijn/HOEK_REGELS.md`; max. 2 prompts per soort | Princadee, Curiqui, Sunperor, Kudoro, Yakuray, Sputnot (tests H, H2, H3) |
| — | Hand-poetsen per zone (onderdelen-methode, ±20 rondes) | Niet kopieerbaar (nagelopen 29 nov): a2 = onderdelen-onderlaag, daarna per zone met de hand geplaatste pixels (`poets_a2.py`, tekstraster `bouw_a4.py`) en drie rondes krabbels van Jordi (`bouw_a10–a12.py`). Dat is tekenen + krabbels (§0 nr. 1, 24). Wat wél herbruikbaar is: de lessen in `EISEN_ICOON.md` en de meetstudie | viscacha |
Schrappen met één factor in batch vervalt (§0 nr. 2). Route G (Gemini-icoonmodel) hangt af van de vorm (§0 nr. 15). Route O (Gemini-driekwartframe in overworldstijl) vervalt voor slanke vormen (§0 nr. 20). Kleurvertaling voor elke route die niet uit een bestaand icoon komt: `icoon_pijplijn/kleur.py` (goedgekeurd 28 nov). Kandidaat-routes en hun tests: `docs/concept/sprites/icoon_pijplijn/ROUTES_TESTEN.md`.

**Welke delen dicht of anders (Jordi, 29 nov):** "Grote onderdelen die ervoor zorgen dat een sprite niet goed naar een icoon vertaalt, maar die niet de herkenbaarheid van de pokemon verknallen, een staart of oren dus vaak niet". Dus: een geheven of gespreide vleugel of arm wel (Princadee); staart en oren meestal niet, want die maken de soort vaak herkenbaar. Claude schrijft per soort in één regel in `icoon/NOTITIES.md` welk deel en waarom; een agent toetst dat op de front.

**Pose (Jordi, 29 nov): "een andere pose een noodoplossing".** Eerst de eigen pose houden met icoonverhoudingen (paradoxvel: 16 van de 20 houden de pose); een andere pose alleen als dat niet werkt (lange rechtopstaande figuren zoals Iron Valiant).

**Palet (Jordi, 28 nov: "ja, maar let op de hoofdkleuren"):** Claude kiest per soort het icoonpalet met één regel reden; de hoofdkleur van de soort moet erin blijven (Pikachu geel), bijkleuren mogen verschuiven (Wailmer roze).

## 3. Een nieuw recept invoeren (ijking)
Een idee om het beter of sneller te doen wordt nooit meteen op de wachtrij gezet:
1. *(Vervallen, Jordi 29 nov, §0 nr. 30: "het is niet meer nodig om zapacha te vergelijken omdat we hele andere methodes aan het doen zijn".)* Draai het op **Zapacha** en zet het naast het goedgekeurde `viscacha/icoon/af/icon.png` (8×, zelfde vel). Niet duidelijk minstens zo goed → afgewezen, met Jordi's woorden in §0.
2. Goed → nog één soort van het type waarvoor het bedoeld is (complex: Hexpress; recht kijkend: Cholucha). Jordi keurt.
3. Pas dan in §2 en in `wachtrij.py`.

## 4. Stappen per soort
| # | Stap | Wie | Uitvoer |
|---|---|---|---|
| 1 | Route en 2–4 onmisbare kenmerken (vorm + maat, uit de SPEC; niets verzinnen); oogopbouw | Claude | `icoon/NOTITIES.md` |
| 2 | Recept uit §2 uitvoeren | script (+ Gemini bij route 3, door Jordi) | `icoon/r<n>/` |
| 3 | `icoon_check.py` + `hoekig_meet.py`; elk NEE met reden | script | rapport in NOTITIES |
| 4 | Eén blik op 8× naast de front en 1× tussen echte iconen: eis 0, pupil, schaduw, geen rechte stukken, geen losse pixels | Claude | — |
| 5 | Altijd een verse keurder-agent met §0 en C1–C8 vóór Jordi (§0 nr. 26); punten eerst repareren | agent | PASS of punten |
| 6 | Jordi: één vel met een hele lijst iconen die 80–90 % kloppen; hij zegt **per vorm** wat beter kan (Jordi, 29 nov); dat wordt een regel in het script en geldt voor alle soorten van die vorm; niet "tot in den treurigheid itereren" (geen vast aantal rondes: "1 reparatieronde wil ik niet hard maken") | Jordi | punten per vorm |
| 7 | `icoon/af/` (icon.png 32×64, 2 frames, modus P, index 0 transparant; `icon_anim.gif`), palet in NOTITIES, `wachtrij.py`, changelog, push | Claude | — |
Frame 2: bovenkant 1 px omlaag, voeten blijven ("alle sprites doen hetzelfde!").

## 5. Rollen
- **Claude** coördineert: route, kenmerken, config, scripts draaien, zelf eerst keuren, §0 bijhouden. Tekent niets.
- **Scripts** doen alles wat herhaalbaar is. **Gemini** alleen voor het draaien naar driekwart (route 3). **Jordi** keurt af-versies en nieuwe recepten.
- **Agents** alleen als verse keurder of om een al bewezen recept voor meerdere soorten tegelijk te draaien (max 3, AGENTS.md); nooit om een recept te bedenken.

## 6. Grenzen van één gesprek
- **Max 6 soorten, hele lijnen bij elkaar** (WACHTRIJ.md). Een nieuw recept invoeren (§3) is een gesprek op zich.
- **Max 5 rondes per soort** (Jordi: "20 rondes per sprite zijn we weken bezig"). Dan status `vastgelopen` + reden in WACHTRIJ en door; niet uitwijken naar tekenen.
- **Claude bekijkt per soort per ronde één beeld**, na het tekstrapport.
- **Correctie van Jordi: eerst §0, dan repareren.** Geldt ze voor meer soorten, dan ook het script of de prompt aanpassen.
- **Push na elke soort die af is.** Begin met `git fetch` + merge van `main` en de nieuwste iconenbranch.
- **Nieuwe routes testen in een eigen gesprek** (Jordi: "beter misschien om in andere gesprekken te doen ... om te zorgen dat jouw context niet vervuild wordt"). Opdrachten: `ROUTES_TESTEN.md`.
- **Focus:** een gesprek dat een methodiek maakt, maakt geen iconen af, en andersom (Jordi: "de focus van dit gesprek is een methodiek maken, niet iconen helemaal perfect maken").

## 7. Gereedschap
- `icoon_pijplijn/wachtrij.py` → `WACHTRIJ.md`; `SESSIE.md` = opdracht voor een uitvoerend gesprek.
- `rug_icoon_studie/per_bouw/REGELS_PER_BOUW.md` (recept per bouw, 55 Gen 3-paren gemeten: vis/bol/object bijna verkleining; vogel/tweevoeter/plant/viervoeter chibi, kop ×1,25 breed ×1,45 hoog; attributen schalen met de kop; lange dunne delen ×0,3–0,65, ≥ 2 px). Echte GBA-icoonpalet = eerste waarde van `iconPalIndex = P_GBA_STYLE_SPECIES_ICONS ? x : y`.
- `icoon_proefrit/route1.py`, `route2.py`, `schaduw.py` (optioneel `masker` + `aandeel`: schaduw per onderdeel); `rug_icoon_studie/icoon_check.py`, `vorm_meet.py`, `hoekig_meet.py`.
- Vervallen (test 2++, §0 nr. 27; naslag): `icoon_pijplijn/delen_naar_icoon.py` (front per onderdeel verkleinen; types per onderdeel, factoren vast per bouw, C1-verdikking in de front, C4-gladregels; `pip install scipy scikit-image`) + `test_2pp_vel.py`. Let op: `kleur.py` kan een donkere hoofdkleur naar grijs 14 sturen (Coathief); dan per soort `vast` in de kleurconfig.
- Naslag/vervallen: `icoon_pijplijn/prompt.py` en `model_naar_icoon.py` (route G; de natief-raster- en reductiestappen zijn herbruikbaar voor route 3).
