# Methodiek party-iconen (de enige bron; verplicht)

Dit bestand is de enige werkwijze voor iconen. Andere bestanden zijn naslag: `rug_icoon_studie/EISEN_ICOON.md` (viscacha-studie, normen, citaten), `rug_icoon_studie/verhoudingen/STUDIE_VERHOUDINGEN.md` (meetstudie), `icoon_proefrit/` (proefrit 28 nov). Spreken die dit bestand tegen, dan geldt dit bestand.
Werkvoorraad: `docs/concept/sprites/icoon_pijplijn/WACHTRIJ.md`. Opdracht voor een uitvoerend gesprek: `docs/concept/sprites/icoon_pijplijn/SESSIE.md`.

## 0. Nooit meer (Jordi heeft dit al gecorrigeerd; elke nieuwe correctie komt hier, in dezelfde beurt)
| # | Fout | Jordi | Wat wél |
|---|---|---|---|
| 1 | Zelf tekenen: tekstrasters, vrij geplaatste pixels, nagetekende vormen of gezichten | "maar dat komt omdat je weer zelf aan het tekenen bent" · "dat moet echt verboden worden" · "tekenen is helemaal nieuw geometrische vormen maken, dan maak je ze veel te recht of te rond" | Elke pixel komt uit een reductie van een model of uit een bestaand icoon. Een paar gelogde pixelfixes mag: "er is een verschil tussen een paar pixels fixen en tekenen he"; een fix volgt de omtrek van het model |
| 2 | Schrappen van de front (rijen/kolommen weg, één factor): lo-fi, rechte lijnen, geen schaduw | "het zijn allemaal teveel verkleiningen ... lo fi sprites, zonder schaduw die niet lekker meescalen" · "cholucha is een en al rechte lijnen" · "dat is bij geen enkele icoon zo" | Route G (Gemini-model in icoonverhoudingen + exacte 2×-reductie). Schrappen alleen nog bij route 1-reparaties |
| 3 | Een precieze verkleining van een recht kijkende front | "want dat is een precieze verkleining en hij staat niet goed in driekwart" · Shuppetto: "niet driekwart" | Driekwart komt uit het model (houding "draai") |
| 4 | Een ronde soort hoekig of uitgebold gemaakt | "jigglypuff en marill blijven namelijk netjes rond en cuyby is wat uitgebold" | Houding "rond": alleen het gezicht draait |
| 5 | Ongelijke factoren horizontaal/verticaal | "de proporties kloppen niet meer" | Eén factor (exacte k×k) |
| 6 | Pupil of oogkleur verloren | "het oog moet altijd een uitzondering zijn op je algemene regels, want een pupil blijft altijd zichtbaar, zelfs in het icoon" | Oogvak in de config: pupil wint bij ≥ 1, glans blijft; oogkleur via `near` op kleurtoon |
| 7 | Plat, zonder schaduw | "Verder allemaal prima, alleen ze missen schaduw" · "check ook voor schaduw" | Model met schaduw (licht linksboven); bij route 1 `schaduw.py` |
| 8 | Inhammen uit het model dichtgezet | "ah ik zie het, je hebt gelijk" (Cuyby r9 werd een blok) | Omtrek van het model blijft |
| 9 | Paletten aangepast of omzeild | "ik wil niet met de paletten gaan klooien" · "Wailmer en Wailord worden ook roze" | Alleen `icon_palettes/pal0–5`; kleurtoon kiezen met `near` (crème → lichtgeel/kaki zoals Sandygast) |
| 10 | Kop/gezicht vrij bedacht, niet herkenbaar | "de rest van het hoofd is volledig verknald" · "je herkent de viscacha niet goed meer terug" | Eis 0: lijkt op de front. Model afkeuren en opnieuw vragen, niet repareren |
| 11 | Werk dat niet af is aan Jordi laten zien | "ik wil pas een versie zien als die echt af is" | Alleen af-versies; alleen echte keuzes (A/B) eerder |
| 12 | Iets "rustiger/egaler" maken | "als je iets 'rustig' vindt is dat een ander woord voor ... verknald" | Nooit gladstrijken |
| 13 | Batches bouwen voordat het recept bewezen is | (41 route 2-iconen afgekeurd, 28 nov) | Eerst de proef (gesprek 1) en Jordi's akkoord |
| 14 | Een werkwijze schrijven op een verouderde stand | (28 nov: twee tegenstrijdige methodieken) | Eerst `git fetch` en recente `claude/*`-branches nalopen (AGENTS.md) |
| 15 | Gemini het icoon laten tekenen (route G: chibi-model in icoonverhoudingen), ook met alleen de front als bijlage | Zapacha route G naast het goedgekeurde icoon: "compleet anders" | Gemini herontwerpt zodra het om een icoon/chibi gaat (ook 18 nov al). Gemini alleen nog om een recht kijkende front naar driekwart te draaien, op frontgrootte (Cuyby). Het icoon zelf komt uit de front |

## 1. Lat
"Ze hoeven niet perfect te zijn, zolang ze maar niet negatief opvallen ... maar ze moeten wel gewoon kloppen." Eis 0: hij lijkt op de front ("dat is het belangrijkste van de hele eisenlijst"). Consistent tussen de echte iconen, geen kunststuk.

## 2. Routes (per soort vastgelegd in WACHTRIJ.md)
- **Route 1, bestaand icoon** (regional form met dezelfde vorm; Jordi bevestigt): het originele icoon omkleuren (`icoon_proefrit/route1.py`), kenmerken uit dat icoon, schaduw met `schaduw.py`. Bewezen: Oddish, Staryu, Starmie, Grimer, Muk, Abra, Mr. Mime, Silicobra, Poliwag.
- **Route G, Gemini-icoonmodel: VERVALLEN (28 nov, §0 nr. 15; Zapacha "compleet anders").** Oude tekst ter naslag: Gemini tekent de soort in icoonverhoudingen op 2× de icoonmaat; het script verkleint exact 2× en doet de rest. Zelfde aanpak als de frontsprites ("model = overnemen", Krassault, Hanan Pacha: "top methode") en de overworld (Gemini won "no contest"). Verschil met de mislukte Gemini-pogingen van 18 nov: toen werd om een icoon van 32 px gevraagd (Gemini herontwierp); nu om een model op 2× met alleen de front als bijlage, zoals bij Cuyby (goedgekeurd: "hoger dan 6-7"). **Nog te bewijzen in gesprek 1.**
- Houding in de prompt: `zelfde` (front staat al in driekwart: zelfde houding, chibi), `draai` (front kijkt recht), `rond` (alleen het gezicht draait), `voorwerp` (mag recht, zoals Baltoy/Claydol).

## 3. Stappen route G
| # | Stap | Wie | Hoe |
|---|---|---|---|
| 1 | Prompt | script | `python3 docs/concept/sprites/icoon_pijplijn/prompt.py <frontpad> <houding> "kenmerk; kenmerk"` → `<soort>/icoon/gemini/PROMPT.md` + `front_8x.png`. Kenmerken: 2–4 onmisbare (vorm + maat, Engels), uit de SPEC van de soort, niets erbij verzinnen |
| 2 | Model | Jordi | Nieuw Gemini-gesprek per soort, alleen `front_8x.png`; opslaan als `gemini/r1.png`. Tip: alle prompts van een gesprek in één keer draaien |
| 3 | Modelkeuze | Claude → Jordi | Claude kijkt eerst zelf: eis 0, houding, kenmerken, ogen. Fout → nieuwe poging (r2) met één benoemde wijziging in de prompt, niet repareren. Jordi beslist of het model goed genoeg is ("ietsje anders ... niet erg voor een icoon") |
| 4 | Icoon | script | `config.json` in `<soort>/icoon/` (front, model, uit = `g1`, pal, near, ogen, buren), dan `python3 docs/concept/sprites/icoon_pijplijn/model_naar_icoon.py <config>` → icon.png (2 frames), icon_anim.gif, natief.png, rapport.txt (check + elke ingreep), vel.png |
| 5 | Afstellen | Claude | Alleen config: palet, `near` (kleurtoon), oogvakken (in natief.png-coördinaten), `k` als de maat niet klopt. Nooit pixels tekenen. Klopt de maat niet: nieuw model met de juiste hoogte in de prompt |
| 6 | Keuren | Claude, daarna verse keurder | Eerst rapport.txt (alle NEE met reden), dan één blik op vel.png: lijkt het op de front, valt het niet negatief op tussen de buren, pupil zichtbaar, schaduw, geen rechte stukken, geen losse pixels. Keurder krijgt §0 en vel.png, eis 0 eerst |
| 7 | Jordi | Jordi | Eén vel per gesprek met alle af-kandidaten. Krabbel = pixel voor pixel uitvoeren, als gelogde pixelfix |
| 8 | Af | Claude | `g<n>/` naar `<soort>/icoon/af/`, palet in NOTITIES.md, `wachtrij.py` opnieuw, changelog, nieuwe correcties in §0 |

Frame 2 maakt het script (bovenkant 1 px omlaag, voeten blijven; "alle sprites doen hetzelfde!"). Een klein gebaar (oor/pluim 1 px) alleen als het uit het model komt.

## 4. Rollen
- **Claude** coördineert, schrijft kenmerken en config, draait scripts, keurt eerst zelf en houdt §0 bij. Tekent niets.
- **Script** doet alles wat herhaalbaar is: prompt, reductie, palet, omlijning, oog, frame 2, check, vel.
- **Gemini** levert het model; **Jordi** draait Gemini, kiest modellen en keurt af-versies.
- **Verse keurder** (agent) alleen bij twijfel van Claude; geen makers meer (er valt niets te tekenen).

## 5. Grenzen van één gesprek
- **Max 6 soorten per gesprek, hele lijnen bij elkaar** (indeling staat in WACHTRIJ.md). Complex of gedoe: liever 3.
- **Max 3 modelpogingen per soort.** Lukt het dan niet, dan noteren in WACHTRIJ (status `vastgelopen` + reden) en door; niet uitwijken naar tekenen of schrappen.
- **Claude bekijkt per soort per ronde één beeld** (vel.png), en pas als rapport.txt gelezen is.
- **Correctie van Jordi = eerst §0 bijwerken, dan pas repareren.** Geldt de correctie voor meer soorten, dan ook de prompt- of scriptregel aanpassen.
- **Na elke soort die af is: commit en push** (changelog). Een gesprek dat vastloopt verliest zo niets.
- Begin elk gesprek met `git fetch` + merge van `main` en de iconenbranch; nooit bouwen op een oude stand.

## 6. Gereedschap
- `icoon_pijplijn/prompt.py`, `model_naar_icoon.py`, `wachtrij.py` (dit gesprek, 28 nov; `model_naar_icoon.py` getest op Cuyby-model r1: werkt technisch, het echte bewijs volgt met icoonmodellen).
- `rug_icoon_studie/icoon_check.py` (17 checks), `vorm_meet.py`, `hoekig_meet.py`.
- Route 1: `icoon_proefrit/route1.py`, `schaduw.py`.
