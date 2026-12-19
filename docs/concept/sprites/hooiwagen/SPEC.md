> **Naam: Harvestilt** (vastgelegd; enige naamlijst: `docs/concept/NAMEN.md`; gebruik altijd deze naam)

# Hooiwagen (fase 2 van langpootmug → hooiwagen)

Besluiten en citaten: `docs/concept/IDEEEN.md` → "Early route bug + tweede Dragon-lijn" (29 nov – 1 dec). Overdracht: `langpootmug/OVERDRACHT_HOOIWAGEN.md`.

- **Type:** Bug/Ground. Evolueert tussen lv 20 en 30 uit de langpootmug (puur Bug).
- **Concept (Jordi):** "vreedzame boer"; "de hooiwagen ploegt dan met zijn eigen poten"; misbegrepen, "beetje absol achtig".
- **Eisen (Jordi):** "enigszins anders eruit laten zien dan de al bestaande spinnen, belangrijk is dat het lijf groot genoeg is en dat je de ogen kan lezen, want het is een pokemon"; "het moet allereerst een evolutie zijn, geen klein schattig spinnetje"; "maak er maar een soort landbouwvoertuig van met lange poten"; "het moet iets zijn dat past bij het silhouet"; "dat die een hybride is"; "het moet goed vertalen naar een sprite, dus teveel detail in de poten kan niet".
- **Ontwerprondes:** r1–r4 afgekeurd (zie IDEEEN.md); prompt v6 B (portaalmachine, rood/crème, aarde aan de poten) → `gemini/r5_v6B.png`.
- **Model (Jordi, 1 dec):** r5 = `model/model.png`. "dit is wel een geinig idee, maar wat is het witte bovenop?" · "nee de ogen op het lichaam zijn prima, dit is een leuk design" · **"nee houd hem maar zo en bouw er maar een sprite van, op dat witte dingetje na"**.
  - Enige toegestane afwijking: het witte torentje bovenop (met de drie stipjes) gaat weg; de bovenrand van het rode lijf loopt daar door zoals de rest van de rug.
  - Alles verder = het model (lijf, gezicht, crème onderkant, 8 poten, crème knieën, aarde aan de pootpunten, donkere verre poten).
- **Stand (Jordi, 19 dec: "Harvestilt heeft in beide sprites 6 poten"):** de af-front en de rug hebben 6 poten; de regels over 8 poten hieronder zijn geschiedenis.
- **Poten (Jordi, 1 dec, later herzien, zie hieronder):** "o shit het moeten er 8 worden, doe nieuwe prompt" (r5 toont er 6). Bijstuurprompt `gemini/BIJSTUUR_r5_8poten.md`; sprite r1 (6 poten) vervalt.
- **Model 8 poten (6 dec):** Gemini lukte 8 poten niet (r5b, r5c, v7). `model/model.png` = r5b (torentje al weg) + twee kopieën van de eigen donkere achterpoten, voeten hoger (variant 2, `model/poten8/stapel.py`). Jordi: "nee het is prima, we hebben alleen 8 poten nodig" (variant = keuze Claude). Oude model met 6 poten: `model/model_r5_6poten.png`. **Daarna (Jordi, 6 dec): "o wacht het gesprek liep achter" · "ik was er al bang voor, jij kan de poten niet op een natuurlijke wijze plakken"** → plakvarianten afgekeurd. **Besloten (Jordi, 6 dec): "shit je hebt gelijk, ariados 4 zelfs. Bouw maar met 6 poten dan"** (Game Freak tekent spinachtigen met minder poten). `model/model.png` = weer r5 met 6 poten; torentje gaat er in de sprite af.
- **Maat (keuze Claude, eindvorm):** zo groot als het vak toelaat, ±64 breed (model is breder dan hoog). Langpootmug is 48 hoog.
- **Overzichtsvel (Jordi):** na de langpootmug (na Cuychu).
- **Naam:** **Harvestilt** (Jordi, 8 dec; langpootmug = Tillegs).
- **Jordi over r6 (7 dec):** "de sprite is nog wat hoekerig, boven de ogen is ook nog niet helemaal rond. De ogen zijn groter dan in het model, maar dat vind ik juist wel mooi. Verder veel rechte lijnen in de poten, teveel". Ogen-maat r5/r6 = goedgekeurd.
- **Jordi over r7 (8 dec):** "Onderkant poten zijn rechte lijnen en de achterste links staat ook verticaal". Achterste linkerpoot mag dus schuiner dan het model.
- **Jordi over r8 (8 dec):** "Niks verbeterd". Claude las "onderkant poten" als de voetzolen; vermoedelijk bedoeld: de onderpoten (aardedeel) zijn rechte kolommen van gelijke breedte, terwijl ze in het model naar onderen breder uitlopen (stammetjes/laarzen). r9 werkt daarop.
- **Jordi over r9 (8 dec):** "Het is zeker niet mogelijk om de poten wat minder korrelig te maken? Hoe doen andere sprites dat met hele korte benen of sprieten oid" → voorstel Claude (Gen 3: weinig tinten, geen textuur op dunne delen, strakke kleurgrens). Jordi: "Ja maar geen lijnen opnieuw hertekenen, alleen pixel fixes".
- **Jordi over r10 (8 dec):** "R9 is netter gek genoeg. Maar de lijnen van de poten zijn een beetje schokkerig. Nu ben ik mogelijk gewoon te kritisch, want het lijkt erop dat andere lijnen van een paar pixels breed hetzelfde hebben" → r9 is de basis; eindkeuring op r9 (incl. gelijkmatige pootstappen, alleen pixel fixes).
- **AF (8 dec): `af/harvestilt.png` = eindkeuring op r9** (pootranden gelijkmatig, omlijning per Dragonfly Cave, 74 px pixel fixes). Jordi: "ja zet in af en push naar main, laten we namen voor de lijn bedenken". Op het overzichtsvel na de langpootmug.
