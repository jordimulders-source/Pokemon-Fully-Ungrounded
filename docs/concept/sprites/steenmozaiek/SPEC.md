> **Namen:** **Chiselcub** = steenjaguar-welp fase 1; **Mosaguar** = steenmozaïek-jaguar fase 2 (vastgelegd; enige naamlijst: `docs/concept/NAMEN.md`; gebruik altijd deze namen)

# Steenmozaïek-jaguar (eigen lijn, 2 fases): SPEC

Werkwijze: `docs/lessen/GEMINI.md` + `docs/lessen/SPRITE_WERKWIJZE.md` (Gemini-model namaken) + `docs/lessen/SPRITE_KERN.md`. Idee: `docs/concept/IDEEEN.md` (Steenmozaïek-katachtige). Gemini-rondes: `gemini/README.md`.

## Jordi's woorden (letterlijk)
- 10 nov: "ok we maken een nieuwe" · "het is sowieso een katachtige. en dan zou ik daar een rock type van willen maken" · "hier een pokemon van maken lijkt me ook wel tof"
- 13 nov: "Ik wil een soort rock jaguar lijn maken gebaseerd op mijn beeldje uit mexico, 2 fases"
- 13 nov (keuzes): type **beide puur Rock**; **beide fases uit het beeldje**; verschil **welp → volwassen**; pose **staand op 4 poten**; werkwijze **Claude schrijft Gemini-prompts**, Jordi draait Gemini en kiest.
- 13 nov: "Beide zijn geinspireerd door die beelden, maar fase 2 is nog mooier en geavanceerder qua materiaal en kleur dan 1"

## Bron
- `referenties/beeldje_jordi_mexico.png`: het beeldje. Wat de foto toont: een kop met open muil en witte hoektanden, een rond zwart oog, ingelegd met hoekige stukjes blauw/lila, roodbruin, zwart en crèmekleurig gesteente, gescheiden door dunne voegen.

## Model (fase 2, gekozen 13 nov)
- `referenties/model_gekozen.png` (= `gemini/fase2_ronde5.png`). Jordi (letterlijk): "De staart groter maken was mijn eigen touch. Ik ben tevreden op een soort van extra oog na op de wang, maar die kan je zelf wel weghalen, dat blijft die doen gek genoeg, bouw hier maar een sprite van, net zoals bij de poedelmot. Dus niet zelf onderdelen opnieuw gaan tekenen"
- Wangoog: het oog zonder glans op het crèmestuk (native x40–43, y35–38) is weggehaald (13 pixels → crème van dat stuk); het oog met glans blijft. Keuze welk oog "extra" is: Claude (ter controle aan Jordi).
- Sprite-onderlaag: `sprite/natief.png` (Gemini-raster terug, 120×95 modelpixels, `sprite/natief2.py`), `sprite/natief_zonder_wangoog.png`; sprite = 2×-reductie (±60×48).

## Sprite
- 13 nov, na 2 rondes, keuze Jordi: "Doorgaan zoals nu" (alle stukken van het model houden, geen vereenvoudiging).
- Jordi op r2 (letterlijk): "ik vind het zeker niet lelijk, beetje slim met shading omgaan en misschien sommige kleuren verwisselen als dat het model ten goede komt" · "en het oog iets gedefinieerder".

- Op r3: "bovenkant oog is wat afgekapt" → oogvarianten (`sprite/r4/oog_varianten.png`); op variant 3 rood kruis: "haal deze pixels eens weg en toon me het resultaat" → (14,18), (14,19), (15,19) weg (`sprite/r4/oog_3b.png`). "en klopt de schaduw op de buik volledig?" → 22 px correctie (`sprite/r4/buik.py`); Jordi: "buik is goed". Samen: `sprite/r4/steenjaguar_r4.png`.

- Eindkeuring Dragonfly Cave + Gen 3 (`af/steenjaguar.png.eindkeuring_dfc.md`): **PASS**. Toegepast: voorpoot-onderkant 8→7 (5 px), crèmepixel achterpoot 13→12, staartpunt 2 px 5→4. Jordi: "de buitenste lijn is helemaal zwart, kijk daar ook nog eens goed naar" · "of dat werkt of niet past" → gemeten: Gen 3 heeft 45–68% zwart in de buitenlijn; voorstel B (lichtkant: rand langs lila → 2, langs rood → 3, langs crème/zwart/muil zwart; 72 px). Jordi: "ja rechts is echt beter".

## Af (13 nov)
- **`af/steenjaguar.png`** (+ `steenjaguar_8x.png`, `normal.pal`, eindkeuring). Fase 2 (eindvorm), pure Rock, 60×48, 15 kleuren + transparant. Rondes: r1–r2 (maker, 2×-reductie van het Gemini-raster), r3 (shading), r4 (oog en buik met Jordi, selout).

## Open
- Fase 1 (welp): eigen patroon, geen kleinere mozaïek (Jordi, 15 nov); twee Gemini-prompts (A ruwe luipaardjaspis, B Chavín-reliëf) in `gemini/README.md` → "prompt v3".
- Naam, formaat per fase (pas bij het silhouet), welk Gemini-model gekozen wordt.

## Fase 1 (welp)
- Jordi (15 nov, letterlijk): "Ik wil daar niet een kleinere versie van maken, hij moet er wat anders uit zien en ook een ander soort patroon hebben. Liever niet dezelfde mozaiek stijl, maar een ander leuk patroon met een idee erachter" · "het wordt een soort cub". Gekozen idee: **B, ingekerfd Chavín-reliëf** (welp = gegraveerde steen, bij de evolutie ingelegd tot mozaïek). Pose: zittend, speels, likt zijn poot (Jordi).
- **Model:** `referenties/model_welp_gekozen.png` (= `gemini/fase1B_ronde3.png`, Gemini-rondes in `gemini/README.md`).
- **Toegestane afwijking (Jordi, 15 nov, letterlijk):** "kan jij dan versie 1 nog wat meer belijning en spiralen geven? Denk het wel he. Dat je de huidige wat groter maakt en het lichaam wat meer bedekt. dat gaan we in de sprite doen, dus niet eerst een nieuw model bouwen". Alles daarbuiten volgt het model.
- Sprite: `welp/` (rondes `welp/rN/`).
- **Chavín-inkleuring (Jordi, 15 nov, letterlijk):** "zoiets als op deze foto bedoelde je dan? Kan je de inkleuring niet opnieuw doen, op het gebied van chavin de huantar, zoals jij het in gedachten hebt? Want ik vind nu ook het hele rock patroon niet goed te zien, houd het silhouet en de vorm verder hetzelfde". Foto: `referenties/chavin_jaguar_beeld_jordi.png` (stenen jaguarbeeld bij Chavín de Huántar, het hele lijf bedekt met gegraveerde voluten in panelen). Ronde: `welp/c1/`.
- Koplijnen: Jordi (15 nov): "A heeft de lijnen die ik wil" (c6/c7 variant a: wenkbrauwvoluut + boog verre oog + middenlijn naar de kruin) → bevroren.
- Kleuren (Jordi, 15 nov): "beide kleuren goed, dus links is het origineel en rechts wordt de shiny" → greige = normaal, grijs = shiny.
- Kop (Jordi, 15 nov): "nee ik bedoel een halve cirkel naast het oog, zoals op het beeld in de bron foto" (geen hele cirkel).
- Kleuren aanvulling (Jordi, 15 nov, letterlijk): "of ja 1 van de andere 7 kleuren, misschien dat we de shiny kristal maken, maar behoud beide kleuren". Beide tinten (greige, grijs) bewaren in `welp/c*/`; shiny/kleurvarianten komen pas in de latere fase voor alle soorten.
- Formaat (15 nov): welp 1244 px (50×45), vergelijkbaar met Hippopotas 1197 / Drilbur 1240; volwassen vorm 1552 px (1,25×). Jordi: "prima, zo behouden".
