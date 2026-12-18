> **Naam: Poliwhirl (regional)** (vastgelegd; enige naamlijst: `docs/concept/NAMEN.md`; gebruik altijd deze naam)

# Regionale Poliwhirl (Ice/Poison)

Fase 2 van de regionale Poliwag-lijn (harlekijnpad, ijs met cinnaber); pre-evolutie `../poliwag_regional/` (af). Eindvorm: regionale Poliwrath; Politoed blijft gewoon.

## Jordi, letterlijk (25 nov)
- "deze mag al meer afwijken van de normale poliwhirl vorm"
- "ja een beetje hybride, dat het wel nog herkenbaar poliwhirl is, maar wat slanker, scherper etc, de kristallen ook groter uiteraard, kleur zou ik voor de hele lijn hetzelfde blijven houden, twee poten nog, geen zuignap meer, handschoenen behouden, evenals de ogen bovenop het hoofd en een spiraal"

## Keuzes Claude in de prompt (mag Jordi schrappen)
- Kleuren in woorden van de regionale Poliwag: geel/zwart harlekijnpatroon, ijsblauw, rood (cinnaber, spiraal, mond); de pre-evolutie zelf niet als bijlage of naam (les Emolga, GEMINI.md).
- Bijlage: de gewone Poliwhirl (Gen 3, 8×) voor herkenbaarheid; aanzicht/houding zoals die sprite (frontaal staand).
- Kleur van de spiraal en de handschoenen, en waar de kristallen zitten: vrij gelaten.

## Rondes
- Prompt v1: `gemini/PROMPT.md` (bijlage `gemini/bijlage_poliwhirl.png`).
- v1 (`gemini/r1/gemini_v1.png`): Jordi "negeer de ogen want die kan je fixen". Claude: spiraal is ringen + bliksemtekentje, 8–9 kristallen (schouders lezen als vleugels), zwarte borstvlek, iets richting Toxicroak.
- **v1 gekozen als model (Jordi, 25 nov):** "de spiraal is geen spiraal, maar die kan je ook gewoon van poliwhirl copypasten, denk je echt dat de kristallen niet te vertalen zijn? Bij poliwag lukte het met kleinere zelfs, zwarte vlek geen issue, nee ik vind het geen toxicroak". Toegestaan in de sprite: spiraal van de Gen 3-Poliwhirl, ogen fixen ("negeer de ogen want die kan je fixen"). Varianten (Claude, ter keuze): spiraal a = Poliwhirl-vorm in modelrood, b = Poliwhirl letterlijk; ogen 1 = Gen 3-Poliwhirl, 2 = regionale Poliwag r1.
- **r1 (Jordi, 25 nov):** "ogen veel kleiner, spiraal is geen spiraal, is gewoon opnieuw getekend". Vragen aan Jordi: spiraal A (1-op-1 compleet, groter) / B (verkleind) / C; ogen A (Poliwhirl verkleind) / B (modelogen) / C.
- **Ogen (Jordi):** "de ogen moetten de grootte van de normale poliwhirl" → Poliwhirls Gen 3-oogpixels op exacte maat, geen extra ring.
- **Spiraal (Jordi):** "je kan de gemini vorm spiraal pakken, maar dan in de poliwhirl vorm" / "of gewoon die van poliwag maar dan de andere kant op" / "nee niet de andere kant op, hij stopt iets hoger". Varianten r2: S1 = modelspiraal in Poliwhirls verloop; S2 = spiraal van de regionale Poliwag, zelfde draairichting, einde iets hoger.
- **r2 (Jordi):** "ogen zijn nog steeds te groot, spiraal prima" (basis S2); "ogen moeten poliwhirl grootte zijn" → "naar verhouding ja" (oog/kop zoals bij de gewone Poliwhirl).
- **r3 (Jordi):** "E6 grootte goed maar de positie niet" / "kijk ook naar het model, die heeft de positie wel goed" → r4: E6-ogen op de modelpositie.
- **r4 (Jordi):** "linkeroog moet nog iets meer omlijnd worden, die creeert een bolling, vorm is verder goed" → r5: 4 omlijningspixels (index 1) links om het linkeroog (Claude, (20,15) (19,16) (19,17) (20,18)).
- **r5 (Jordi):** "ofnee wacht" / "nu is het te bol" / "het oog" → eindkeuring gestopt; r6-varianten linkeroog: A = rand recht (2 oogwitpixels → omlijning), B = alleen (20,15) en (20,18), C = A + 1 px bolling.
- **Linkeroog: B** (Jordi: "B correct") = `sprite_r6/poliwhirl_regional_r6_B.png`; basis voor de eindkeuring.
- **AF (25 nov):** eindkeuring (DC: omlijning aan de lichtkant in eigen donkerste tint, schaduwsikkel geel 7) → `af/poliwhirl_regional.png`; Jordi: "commit en push naar main". Op het overzichtsvel.
