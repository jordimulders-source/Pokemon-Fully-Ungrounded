# Sprites vanaf een Gemini-ontwerp (Jordi, 7 nov: "pas de regels maar aan voor gemini modellen die sprites gemaakt worden")

**Eerst:** `SPRITE_WERKWIJZE.md` → "Gemini-model namaken" (poedelmot/poedellarve: meetgereedschap px.py/box1x/lijnkaart vanaf ronde 1, één keurder met alleen de twee eisen, 8× naar Jordi, verse maker > ±400k tokens). Dit bestand vult aan.

Wanneer Jordi een ontwerp in Gemini laat maken en kiest, gelden deze regels **in plaats van** stap 1–3 van `SPRITE_KERN.md` (ontwerp, bron, silhouet). De rest van SPRITE_KERN (netheid, belijning, ogen) blijft gelden.

## Ontwerp in Gemini
- Claude schrijft de prompt (Engels); Jordi plakt hem in Gemini en stuurt het resultaat. Voorbeeld en rondes: `docs/concept/sprites/zapacha/gemini/README.md`.
- Vast in elke prompt: echte diersoort als anatomie (in woorden; **geen extra referentiefoto's meer**, zie de regel hieronder), "official Gen 3 front sprite (Ruby/Sapphire/Emerald style)" (Jordi, 7 nov: Gen 3, niet Gen 5; Gen 5 is 96×96 en botst met 64×64/≤16 kleuren), 3/4 naar links, geen elektriciteit/gloed/effecten, **geen rots/ondergrond/schaduw**, witte achtergrond, ≤16 kleuren, 64×64, een AVOID-regel (Neopets/knuffel, konijn, enz.).
- **Ook geen eerdere ronde als bijlage bij een nieuw ontwerp (Jordi, 22 nov, vuurduivel): "nee gewoon zonder bijlage, dan werkt gemini beter"; schrijf een volledige nieuwe prompt met alle feedback erin.**
- **Geen extra referentiefoto's meesturen (Jordi, 19 nov, letterlijk):** "gemini heeft echt een prima referentie kader dus die andere fotos zijn niet nodig". Geldt vanaf nu; de oudere lessen hieronder over foto's als bijlage (jaguar, vuurwerk) zijn daarmee achterhaald.
- **Gemini is slecht in verbeteren:** korte bijstuurfeedback werkt hooguit 1–2 keer; daarna drijft hij af (viscacha werd Raichu). Beter: de beste versie als bijlage in een **nieuw gesprek** met een nieuwe startprompt.
- **Een lichaamsdeel verplaatsen via bijsturen geeft extra ledematen** (awki, 7 nov: "vleugel omhoog" gaf een derde vleugel). Zeg in de prompt hoeveel vleugels/armen er zijn en welke welke is (nabij/ver), en noem de fout in de bijlage.
- **Geometrische patronen lukken Gemini niet** (awki, 7 nov: trapdriehoeken werden zaagtand of gladde driehoeken die erop "plakken"). Vraag kleur per veerrij/lichaamsdeel; een patroon zet de maker-agent zelf.
- **Opknappen = eerst de hele SPEC lezen** (Llamauler r1, 19 nov, Jordi: "niet bepaald een vooruitgang"): prompt v1 ging tegen bevroren besluiten in (fluffy lijf, droog ooglid, pose F) en "open fingers"/"not thin sticks" gaven vingers en een buffe lama. Zet alle bevroren besluiten uit de SPEC in de prompt; geen bouwwoorden die Jordi niet zei.
- **Nieuw idee van Jordi = eerst overleggen, dan pas een prompt** (awki, 7 nov: "nee eerst overleggen"). Leg de open keuzes voor; schrijf de prompt pas na zijn antwoord.
- "Meer Pokémon"/"cuter" laat Gemini naar bekende soorten glijden (Pikachu/Raichu); noem expliciet wat níet mag lijken.
- Jordi's keuze = **bevroren ontwerp**: pose, verhoudingen (kopgrootte, oren), kenmerken en kleuren. Opslaan als `referenties/gemini_gekozen_*.png`, feedback per ronde in `gemini/README.md`, Jordi letterlijk in SPEC.
- Een bestaande frame laten verbeteren: noem de houding die moet blijven als uitgangspunt. "Alles zoals in frame 1" laat Gemini de beweging terugdraaien (Hummlet, 30 dec: de hoge vleugel werd weer dichtgevouwen).
- Eerst kijken of Gemini nodig is: wit vlak, ogen, een los onderdeel terug uit frame 1, indrukken of verschuiven kan met een script (Krickestro, 30 dec).

## Van Gemini-plaatje naar sprite
- De sprite is een **vertaling** van het Gemini-plaatje naar 64×64, geen nieuw ontwerp. Silhouet = masker van het plaatje verkleind (massa heilig), kleuren = de Gemini-kleuren.
- Kwantiseren naar het palet mag als **onderlaag** (Gemini-plaatjes zijn al pixelachtig); daarna met de hand opschonen volgens SPRITE_KERN (tinten, sikkelschaduw, selout, ogen van een echte sprite). Geen kale scriptuitvoer opleveren.
- **Niet afwijken van Gemini** behalve wat Jordi expliciet toestaat (viscacha: alleen het oog). Ook niet uit eigen zorg ("leest als kraag"): Jordi 7 nov "je mag alleen met ogen afwijken". Twijfel = Jordi vragen, niet zelf of via de keurder besluiten.

## Keuren
- De keurder toetst **trouw aan het Gemini-plaatje + spritetechniek**, niet het ontwerp. Ontwerppunten (kop klein, minder cute) zijn géén FAIL; **elke afwijking van Gemini wel** (vorm, maat of plek van een onderdeel, iets weggelaten).
- Vergelijk op 8× naast het Gemini-plaatje (verkleind) én 2–3 echte sprites.
- Geen "na 2 rondes stoppen": met de poedelmot-methode gaan de rondes door tot het resultaat uitstekend is (Jordi, 10 nov: "die twee rondes misgaan mag je weghalen, want de poedelmot methode heeft bewezen dat er meer rondes nodig zijn, maar het resultaat dan uitstekend is").

## Naslag
Alle losse lessen per soort en de proefserie met rugsprites staan in `naslag/GEMINI_lessen.md` (146 KB): niet in zijn geheel lezen, maar zoeken op de Pokémon of het probleem (`grep -n -i "rugsprite\|palet\|perspectief"`). Nieuwe lessen: een algemene regel hierboven, een voorval per soort daar.
