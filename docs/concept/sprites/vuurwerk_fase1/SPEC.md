> **Naam: Axolaunch** (vastgelegd; enige naamlijst: `docs/concept/NAMEN.md`; gebruik altijd deze naam)

# Vuurwerklijn fase 1 (Fire/Fairy): vuuraxolotl om de vuurpijl

Lijn: fase 1 (deze) → fase 2 (houdt de pijl vast, nog open) → fase 3 vuurwerkslang (`../vuurwerk_fase3/af/`). Naam: Axolaunch. Ontwerpgeschiedenis en alle citaten: `docs/concept/IDEEEN.md` → Vuurwerk; prompts `gemini/`, rondes `r1/`–`r10/`.

## Model (bevroren)
`referenties/model.png` = Gemini r10 (`r10/gemini_axolotl.png`).

## Jordi, letterlijk (19 nov)
- Lijn: "De vuurpijl blijft heel de lijn terugkomen, maar wat er uit die vuurpijl komt dat verandert telkens per fase."; "in alle 3 de fases komt die uit de pijl"; "het krullen is een goed motief om in alle 3 de fases te laten terugkomen".
- Fase 1: "staat de vuurpijl rechtop en komt er aan de onderkant vuur uit dat eromheen krult"; "en fase 1 moet idd cute zijn"; "Het wezen is volledig van vuur gemaakt".
- Over r8: "het is alleen nu een axolotl, dat vind ik prima".
- Over r9: "geweldige pose".
- "en de sterretjes mogen weg".
- Over r10 (het model): "linkerarm is nu goed, rechterarm moeten we gewoon een lijn uitgummen, dan hebben we die ook, alleen het lichaam is nog niet verbonden, ik denk dat je die wel kan gaan verbinden terwijl je aan een sprite werkt, gemini gaat het toch niet lukken".

## Toegestane afwijkingen van het model (van Jordi; als laatste, als bovenlaag)
1. Losse sterretjes rondom weg.
2. Rechterarm: één lijn uitgummen. Jordi tekende hem in `referenties/rechterarm_jordi_lijn.png` (witte lijn; uitsnede van het model ±x 400–680, y 200–480): "als je dat stuk waar ik de lijn teken gewoon een doorlopend stuk maakt, gaat er prima uit zien denk ik". Dat is de donkere scheidingslijn tussen de rechterarm en het golvende lijf, rechts naast de pijl onder het rechterhandje (model ±x 570–610, y 330–375).
3. Lijf verbinden: het vuur dat onderaan uit de open pijl komt en het golvende lijf vormen één doorlopende lijn (nu loopt het stompje uit de opening los achter het lijf naar een losse vlam onderaan).

## Formaat
Fase 1: 29×62 px (r2; op ±50 px las de kop niet). Oppervlak ±810 px, gelijk aan Charmander/Mudkip; zelfde vorm als Sentret (31×61). Jordi (19 nov): "als sentret ongeveer dezelfde vorm heeft, ga maar verder dan!" → pijl niet inkorten. 3/4 naar links zoals het model.

## Jordi over r2 (19 nov)
"de krullen op het hoofd lijken nog teveel onderdeel van het hoofd, in het model is dat anders, kan je met een scheidslijn/schaduw/kleur misschien oplossen. Verder is die erg blurry, je ziet de handen/vingers niet goed, A gaat wel de betere kant op, dus b is niet meer nodig".
→ Verbinding onderaan: variant A. B vervalt.
- Jordi (19 nov, bij r3): "moet ook nog een onderscheid tussen hand en mond".
- Jordi (19 nov): "r5 maakt de handen wel minder mooi dan r4 he" → handjes terug naar r4 (r6).
- Jordi (19 nov) over de handjes in r5: "hij hertekent ze gewoon". (Oorzaak: Claude gaf in de r5-opdracht een tekenopdracht: "maak elk handje één omlijnd rondachtig vormpje".)

## Jordi over r7 (19 nov)
"je mag de handen best aanpassen, maar ze moeten dynamisch blijven en niet 2 symmetrische vormen. Kijk naar het model. Het gezicht is idd wat hoekig en het mist wat karakter, mond is niet echt zichtbaar en het rechteroog is een beetje een zwarte blur met een witte punt erop. Het idee voor de ogen vooral zwart laten is goed en het perspectief ook wel, maar weet het niet helemaal. Misschien moeten we nog met iets duidelijk maken (met schaduw) dat de krullende vlam onder de rechte arm splitst, dus naar de arm, maar ook nog een keer rondkrult naar de linkerarm. Als je naar de krullen op het hoofd van een afstandje lijkt zijn ze prima, maar hoe langer je kijkt hoe gekker de vorm eigenlijk is".
- Jordi over r8 (19 nov): "ogen beter, tussen de krullen moet ruimte zitten, zie het model".
- Jordi (19 nov): "hoeft maar 1 pixel te zijn golvend he de ruimte".
- Jordi over r9 (19 nov): "de krullen hebben teveel rechte lijnen, kijk of je dat kan oplossen, anders doen we ze gewoon weg".
- Jordi over r10 (19 nov): "laat de krullen maar weg, maar hij lijkt dan wat kaal. Misschien kunnen we in plaats daarvan de sprieten die de axolotl op de zijkant van het hoofd heeft toevoegen? Laten we gemini dat maken, maak een prompt met deze sprite als bron" → basis r10 B; prompt `gemini/PROMPT_v11_sprieten.md`.
- Jordi over Gemini r12 (handen, 19 nov): "dit lukt niet helemaal he, niet echt sprite achtig meer"; "plus dingen overlappen elkaar nu" → niet gebruikt. Sprite r11 = r10 B + alleen de sprieten uit Gemini r11 (`sprite/r11/sprieten.py`).
- Jordi (19 nov): "doe maar 2 [maker-ronde alleen handen], daarnaast moeten we misschien kijken naar kleur etc, want de axolotl is nu niet duidelijk meer een vlam waar fase 3 dat wel is, kan jij dat of wil je dat bij gemini neerleggen?" → Claude/maker (Gemini poetst slecht), met fase 3 (`../vuurwerk_fase3/af/vuurwerkslang.png`) als voorbeeld.
- Jordi (19 nov): "je zou de gills misschien iets meer als vlam eruit kunnen laten zien". "die lenen zich daar goed voor".
- Jordi over r12 (19 nov): "B gaat de goede kant op ja, je ziet er veel meer vlammen in nu, kan je nog iets meer met het hoofd doen qua vlam vorm? Als extra optie naast B".
- Jordi over r13 (19 nov): "C maakt de kop niet meer als vlam, houd B aan en ga naar de kleur en schaduwronde. Probeer de kleuren van fase 3 een beetje aan te houden ook als motief. En trek het vuurpijl patroon nog wat verder door naar boven, want daar stopt die op een gegeven moment".
- Jordi over r14 (19 nov): "r14 is top, ga maar naar de eindkeuring, dragonflycave, goed kijken naar schaduwen, kleuren, vooral bovenste stuk vuurpijl moet nog net even wat beter afgewerkt worden, sluit nog niet perfect aan, plus helemaal bovenin is het nog beige, maar dat is detailwerk".
