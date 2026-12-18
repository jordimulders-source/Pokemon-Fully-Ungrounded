> **Naam: Gnomad** (vastgelegd; enige naamlijst: `docs/concept/NAMEN.md`; gebruik altijd deze naam)

# Gnomad (Fairy), fase 2 van de gnome-lijn (Gnomini → Gnomad → Gnometrotter)

## Jordi (letterlijk)
- "Dan gnomad die bekend erom staan ontzettend veel te lopen." (22 nov)
- Fase 1 Gnomini af: `../gnomini/af/gnomini.png` (lavendel muts over de ogen, grote ronde roze neus, roze lijf, hemelsblauwe "broek" als 2e kleur met streep, ronde armpjes, geen baard, waggelend; "gewoon een gnome, maar dan cartoony, niet een ventej in kleding").
- Fase 3 Gnometrotter: past zich aan de omgeving aan (Rock/Flying/Steel), "niet in een stuk vervoer", "zijn lichaam verandert mee" (IDEEEN.md → Gnome-lijn).
- 22 nov: "gnomad" (start ontwerp).

## Open (overleggen vóór de Gemini-prompt)
- Antwoorden (22 nov): lopen in het lichaam: geen voorkeur; muts: "Groter en langer" (blijft over de ogen, langer, slappe punt die meezwiept); kleuren: "Zelfde kleuren"; baard: "iets anders" (nog niet gespecificeerd).
- "ja ronde lijf blijft, maar hij wordt iets meer volgroeid, hij krijgt nu een wollige snor ook onder zijn neus, wat groter en wat langere benen"
- "we gaan een paar dingen in het design toevoegen die Gnometrotter vervolgens type specifiek kan maken" (prompt v1 wacht daarop)
- "cremewit, plukjes haar ook goed, de armpjes worden nu een bolle hand met een ovaal armpje"
- r1 (`r1/gemini_r1.png`, prompt v1): "de snor mag wat rafeliger, we geven hem ook een soort riem"
- "verder erg goed"
- "alleen de muts mag nog iets meer weathered"
- r2 (`r2/gemini_r2.png`, bijsturen snor + muts): "dit is too much qua details, dit vertaalt niet naar een sprite, laat de muts maar normaal. De riem wordt gewoon een streep van paar pixels diep, kleur die goed past tussen de kleuren die we al hebben"
- **Bevroren model: `r1/gemini_r1.png`** (muts normaal). In de sprite: snor iets rafeliger (r1: "de snor mag wat rafeliger"; niet zo gedetailleerd als r2), riem = streep van een paar pixels diep, kleur die past bij het palet (varianten).
- Geslacht (vraag Claude: gnomes altijd mannen? opties gemengd / snor alleen bij mannetjes / alleen mannetjes): "er zijn genoeg pokemon met een snor, maar niet zoals deze. Dus daar moet ik nog even over nadenken" (open).
- sprite r1 (`sprite_r1/`, A riem bruin / B donkerblauw): "de riem is nog iets teveel gewoon een lijn, verder bijna goed, rechts naast de neus iets teveel zwarte pixels, lijkt net een oog" (keuze A/B nog niet genoemd)
- sprite r2: "kijk eens hoe machoke de riem goed doet" (Machoke Gen 3: riem = donkere band met zwarte lijn erboven en eronder, gouden gesp in het midden als blikvanger met eigen omlijning).
- Jordi stuurt een foto van een gesp (`referenties/gesp_jordi.png`): zilveren, rechthoekige frame-gesp met een pin in het midden, zonder tekst.
- "doe beetje deze vorm dan" (gesp naar de foto).
- Jordi stuurt daarna een tweede foto (niet als bestand binnengekomen): kabouterkostuum met een **zwarte riem** en een **grote vierkante gele gesp** die boven en onder de riem uitsteekt, met in het midden een **donker rechthoekig gat** (staand) waar de zwarte riem doorheen zichtbaar is; geen pin. Jordi: "onee" · "gewoon dit" · "dat moet makkelijk zijn" (vervangt de zilveren gespfoto).
- Jordi: "qua vorm" → de foto geldt alleen voor de vorm (groot vierkant dat boven en onder uitsteekt, staand gat), niet voor de kleuren zwart/geel.
- sprite r4: "ja het zwart moet afnemen, maar dat doet de eindkeuring. Daarnaast is de riem nu wel wat blurry en de gesp is nu niet goed in perspectief met de rest van het lichaam, gezien het driekwart is"
- sprite r5: "nee want hij is nu iets te vierkant, voor het ontwerp is het goed als dat net afwijkt, evenals de riem zelf die niet moooi op zichzelf aansluit"
- sprite r6 (krabbel `sprite_r6/jordi_krabbel_riem.png`: gele lijnen langs boven- en onderrand van de riem rechts van de gesp, streepjes bij het rechteruiteinde boven en onder): "deze lijnen zijn te egaal en daar zitten pixel gaten"
- "de gesp is nu beter" (r6; A of B niet genoemd)
- "ik stel voor om op de andere 2 hoeken ook 1 zwarte pixel weg te halen bij de gesp"
- r7: "akkoord, naar de eindkeuring" (zwart omlaag door de eindkeuring, Jordi bij r4).
- Eindkeuring r7: PASS na reparaties 1–7 (zwart 21,4 → 18,2 %, alleen binnenlijnen muts/snor) → **af: `af/gnomad.png`** (+ `_8x`), op het overzichtsvel (New).
- Na af: "rechtsonderin in de snor zijn wat onnodige zwarte pixels, evenals onderin de rechtse haarpluk, aan de linkerkant de hand en arm, rechteram, zijn echt veel zwarte pixels nog, kijk daar strenger naar, ook dragonflycave"
- "als de zwarte lijnen nodig zijn, behouden, maar ik vraag me dat echt af"
- r8: "maar die snor met roze omringd ziet er ook raar uit"
- "dat is toch niet hoe het hoort" (over de roze snorrand)
- r9: "ja en doe nu de hele sprite volgens dragonflycave"
- r10: "beter, maar nu lezen de zwarte lijn onder de dneus en de zwarte pixels onder de snor niet zo goed, horen die daar nog? de rest is prima"
- r11: "a heeft nog 1 verdwaalde zwarte pixel links in de snor. Dat is verder wel de beste" → (11,37) zwart → bruin; **af = r11-A + die pixel** (`af/gnomad.png`).
