# Promptanalyse voorwerpblok (gesprek 1, 4 dec): Cryomet en Scrapstack

Aanleiding (Jordi): "Wacht laten we eerst even een prompt analyse doen ipv blind proberen". Vel met alle pogingen: `gesprek1_voorwerpen_alle_pogingen.png`; in-game voorwerp-iconen: `voorwerp_iconen_ingame.png`.

## Wat Gemini per prompt deed
| Soort | Prompt (kern) | Resultaat |
|---|---|---|
| Cryomet | p1 Sputnot-blok ("top of its icy body is the biggest part", "does not tilt over") | front overgetekend, één oog |
| Cryomet | p2 = p1 + gezicht met twee ogen benoemd | front overgetekend, twee ogen |
| Cryomet | p3 "its icy body is a flat plate" | plaat **ligt plat** (zeepkist) |
| Cryomet | G+ | chibi-figuurtje met lijfje |
| Cryomet | p4 ijsschots, "top is very thin", van boven | a: schots **ligt plat**; b: front overgetekend |
| Scrapstack | p1 Sputnot-blok ("top of the scrap heap is the biggest part") | **echt van boven**, maar schoorsteen en wiel **liggen plat** |
| Scrapstack | p2 "chimney stays standing straight upright, as in my image" | front-achtig, onderdelen herschikt |
| Scrapstack | G+ | vooraanzicht |
| Scrapstack | p3 "wheel and chimney stay standing upright, exactly as in my image, so we look down on top of them" | a/b: vooraanzicht |

## Patronen
1. **Gemini beweegt bij een voorwerp niet de camera, maar het voorwerp.** Waar het echt van boven tekende (Scrapstack p1, Cryomet p3/p4a) legde het de rechtopstaande delen neer: "van boven gezien" wordt "plat op de grond". Bij dieren gaat dat goed, omdat het lijf al horizontaal is (Princadee, Kudoro).
2. **Ankerzinnen winnen van de camerazin.** Elke prompt heeft 3–4 ankers ("as in my image", "exactly as in my image", "Nothing about the pose changes", "Three-quarter view ... as in my image") tegen één camerazin. Zodra ook "stays upright exactly as in my image" erbij kwam (Scrapstack p2/p3, Cryomet p4b), tekende Gemini de front over. Dat is de tweede stand uit test H3 (Sputnot): front overtekenen.
3. **De houdingszin van het blok werkt tegen ons.** Het voorwerpblok zegt altijd "it does not tilt over or roll". Juist kantelen (de bovenkant naar de kijker) is wat een camera van boven laat zien. We verboden dus de enige beweging die Gemini wel goed uitvoert (GEMINI.md: pose wel, camera/verhoudingen niet).
4. **Woorden met een vaste ligging.** "plate", "floe" zijn voor Gemini liggende dingen; daardoor lag de schots plat.
5. **Wat echte voorwerp-iconen doen** (`voorwerp_iconen_ingame.png`): geen bovenaanzicht. Sandygast, Carkol, Rolycoly, Klinklang: front-ontwerp iets naar driekwart gedraaid en iets meer van boven (de ring van Klinklang wordt ronder, de top van Carkol zichtbaar); Solrock en Bronzong: gewoon de front. Dat sluit aan bij test H3 ("echte ronde iconen hebben geen bovenaanzicht").

## Twee richtingen (keuze Jordi)
- **A. Doel zoals de in-game voorwerp-iconen:** iets van boven en iets gedraaid, geen echt bovenaanzicht. Dan keurt punt (2) voor voorwerpen milder (bovenkant iets zichtbaar), en past het kantelen hieronder in kleine maat.
- **B. Echt van boven (zoals Jordi vroeg: "zodat je daar bovenop kijkt"):** de camerabeweging omschrijven als een kanteling van het voorwerp zelf: "the whole creature is tilted backwards, so its top turns towards us", zonder ankerzinnen over de pose en zonder "does not tilt over". Eén zin over wat dan zichtbaar wordt (Scrapstack: de ronde opening van de schoorsteen en de bovenrand van het wiel; Cryomet: de dunne bovenrand van de rechtopstaande schots, het vuur erachter van boven).
In beide gevallen: geen "plate/floe" maar "a flat upright disc, standing on its edge" (Cryomet), en het aantal ankers terug naar één ("Keep exactly the same design and colors").
