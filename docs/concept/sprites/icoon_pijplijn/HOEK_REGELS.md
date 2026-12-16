# Route H: kijkhoekmodel per soort (regels voor de fiches)

> **Samengevat in `docs/lessen/ICOON_WERKWIJZE.md` §6 (16 dec).** Dit bestand blijft de volledige veldbeschrijving voor `hoek_fiches.json`; bij verschil geldt ICOON_WERKWIJZE.

Doel (Jordi, 29 nov): "ik wil het zodanig voor elkaar hebben dat Claude zelf passende prompts zou kunnen bedenken, dat het niet in 1 keer werkt is prima, maar ik wil voorkomen dat ik continu moet prompten". Bewijs: tests H, H2, H3 (`ROUTES_TESTEN.md`, `RAPPORT_TEST_H2.md`, `RAPPORT_TEST_H3.md`).
Stappen: Claude vult per soort een fiche in `hoek_fiches.json` → `hoek_prompt.py` maakt `prompts/GESPREK_<n>.md` + `front_8x.png` → Jordi plakt per soort de prompt (bijlage alleen `front_8x.png`, nieuw Gemini-gesprek, 2 pogingen) → Claude keurt (§4) → model vastleggen. Daarna het icoonrecept (ICOON_WERKWIJZE).

## 1. Blok kiezen (uit de front af te lezen; de dichtstbijzijnde geteste bouw)
| Blok | Voor | Getest op |
|---|---|---|
| `liggend` | vogels die half liggen, kruipers, lage dieren met lijf horizontaal, zittende dieren | Princadee (test H) |
| `zwevend` | zwevende dieren met kop en lijf (aap, geest met gezicht, vliegende vogel/insect) | Curiqui (H2) |
| `rechtop` | alles wat rechtop staat: lange vogels, humanoïden, tweevoeters, Gnomes, golems | Sunperor (H2) |
| `viervoeter` | dieren die op vier poten staan (hoog of laag) | Kudoro (H3) |
| `slang` | opgerichte slangen en wormen op kronkels | Yakuray (H3) |
| `voorwerp` | voorwerpen, bollen, gebouwen, vormloze massa's zonder kop/lijf; altijd `blok_tekst` | Sputnot (H3, prompt 2), Baltoy (gesprek 1, prompt 1); Cryomet en Scrapstack pas na Jordi's uitleg (prompt 4 en 3) |
| `rond` | ronde soorten (silhouet blijft rond, alleen het gezicht draait; Cuyby-recept G+, geen kijkhoek) | Cuyby (route G+) |
Niet zeker tussen twee blokken: neem het blok van de bouw die het meest lijkt (Jordi: "je vindt niet dat die vergelijkbaar zijn met sunperor?"). Geen nieuwe test (ICOON_WERKWIJZE §0 nr. 32).

## 2. Velden (Engels, wat zichtbaar is in de front; niets eigens invullen)
- `soort`: precies zoals in `WACHTRIJ.md` (kolom Soort).
- `blok`: zie §1.
- `kruin` (optioneel): wat op/achter de kop zit, met ligging, vóór "we look down on the top of its head, ..." — bv. `with the white crescent moon on it`, `with its crest lying back over it`, `with its big crown standing up behind its head, so its whole face is in front of it`.
- `rug` (optioneel): tekening op de rug, bv. `with the white stripes on it`.
- `staart` (liggend/zwevend, optioneel): bv. `its tail is higher in the picture than its head`; bij een lange staart: `its <x> tail curls up at the far right end, just above its back`.
- `blok_tekst`: vervangt het hele "so that"-deel (verplicht bij `voorwerp`; ook bij twee koppen of een vorm die geen blok volgt). Voorwerp-recept (Sputnot): "we look down on the top of its <body>, so the top is the biggest part of the picture; <naad/tekening> is now a curve low on <body>; its eye sits low on the front, looking left and slightly up at us; <uitsteeksels> point backwards away from us, to the upper right".
- **Voorwerp: eerst de bouw van het ding (gesprek 1, 4 dec):** Gemini raadt niet hoe een voorwerp er van boven uitziet; Cryomet en Scrapstack lukten pas met Jordi's uitleg: "van de voorkant een plaat ... de bovenkant is heel dun, het is een soort ijsschots, de rest is het 'vuur'" en "het wiel en de pijp overeind blijven staan, zodat je daar bovenop kijkt". Zet in `blok_tekst` wat plat is, wat rechtop staat en wat erachter zit; twijfel → Jordi vragen vóór de eerste prompt. "flat plate" alleen gaf een zeepkist (Cryomet prompt 3).
- `deel` (optioneel, hooguit één): het ene uitstekende deel dat dicht/naar een gewone stand gaat, bv. `the far wing, which is raised in my image, is now folded down, so it hangs closed along its side`. Rare actiepose (omhaal, uitval, trap): één zin terug naar een gewone stand van het hele dier, bv. `instead of the kick in my image, it now stands on both feet in a simple fighting stance` (Jordi: "Hitmonlee hoeft niet in een omhaal pose"). Niets uitstekends: leeg laten.
- `attributen`: wat moet blijven, met ligging en (bij een kenmerkende vorm) de vorm, bv. `the spiral tail`, `the staff in its right hand`, `the two big metal spiral horns behind its head`. Geen maten.
- `gezicht`: precies één gezichtskenmerk, bv. `the pink muzzle`, `the orange-red mask across its eyes`. Meerdere koppen/gezichten: één frase + `"mv": true`.
- `houding` (optioneel): eigen slotzin als de standaard niet past (standaard per blok in `hoek_prompt.py`).
- `draai` (true/false): front kijkt recht naar de kijker (wachtrij-houding `draai`): de prompt vraagt dan om naar driekwart te draaien.
- `rechts` (true): soort kijkt bewust naar rechts (charlatan-Alakazam, SPEC: niet spiegelen).
- `een_oog` (true/false): één oog.
- `ogen` (optioneel): eigen oogzin als de standaard ("The eyes stay clearly visible, with the same eye style as in my image.") niet klopt: dichte ogen (`The closed eyes stay thin lines, as in my image.`), geen ogen (`It has no eyes; do not add any.`).
- `geen_voeten` (true, rechtop): figuur zonder voeten (mantel, wolk): de zin "only its feet show" vervalt.
- `notitie` (optioneel, Nederlands): waarom dit blok of deze keuze, of een risico.
- `model` (optioneel): pad van een al vastgelegd model; dan geen prompt.

## 3. Nooit in een fiche
"icon", "chibi", "cute", een andere soort of de pre-evolutie, verhoudingen ("bigger", "smaller", "narrower", "round"), camerawoorden zonder beschrijving ("45 degrees"), een tweede poseverandering, eigen invulling van een blik of karakter ("calm look"): beschrijf alleen wat te zien is (Yakuray: "closed mouth").

## 4. Keuren (Claude per poging, daarna een verse keurder-agent op de gekozen poging vóór Jordi, §0 nr. 26; geen tweede ronde tenzij nodig)
Haalt het als: (1) herkenbaar: zelfde design en kleuren, niets nieuws, geen balletje/chibi; (2) hoek: kruin/bovenkant en rug zichtbaar, geen nek (voorwerp: bovenkant groot vlak); (3) het genoemde deel is dicht of in gewone stand, de rest van de pose blijft; (4) gezichtskenmerk en ogen zichtbaar; (5) attributen aanwezig (vereenvoudigd mag: §0 nr. 31, Wyrdeer). Niet keuren op verhoudingen (kop groot / poten kort doet het icoonrecept) of op het exacte aantal dunne uitsteeksels (Sputnot).
Geen van de pogingen haalt het: één tweede prompt (alleen het punt dat misging, één wijziging), daarna de beste poging vastleggen. Nooit een reeks.

## 5. Voorwerpen: geen bovenaanzicht (Jordi, 4 dec, na de promptanalyse `analyse/PROMPT_ANALYSE_GESPREK1.md`)
Jordi: "Solrock heeft geen bovenaanzicht. Dus we kunnen cheaten. Dan is de vraag, wat moeten we doen om het voor deze designs icoon proof te maken" · "En idd rolycoly/carkol/bronzong ook".
Voor voorwerpen is het doel niet de kijkhoek maar een icoon-proof model: ontwerp zoals de front, het grootste deel (met gezicht/ogen) krijgt de ruimte, lange uitsteeksels korter, hooguit iets gedraaid of iets van boven (in-game: Solrock, Bronzong, Rolycoly, Carkol, Sandygast, Palossand; vel `analyse/voorwerp_iconen_ingame.png`). Keurpunt (2) vervalt voor voorwerpen. Gemini negeert verhoudingen; een kortere staart alleen via één poseverandering (bv. naar achteren, van ons af).
