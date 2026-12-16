# Rapport test H2: kijkhoek van bovenaf voor Sunperor en Curiqui, 29 nov

> **VERVALLEN als werkwijze (16 dec).** Alleen naslag. De enige methodiek voor iconen is `docs/lessen/ICOON_WERKWIJZE.md`; spreekt dit bestand die tegen, dan geldt ICOON_WERKWIJZE.

Branch: `claude/wonderful-carson-bz3qwd`. Opdracht (Jordi): "Iconen, test H2: kan Gemini ook Sunperor en Curiqui in de icoonhoek zetten? Alleen de kijkhoek; het icoon bouwen pas als ik daarom vraag." Werkwijze van test H ongewijzigd (sjabloon h_r2b, checklist per soort, 2–3 varianten per ronde, elk in een nieuw Gemini-gesprek met alleen `front_8x.png`).
Logs (prompts, metingen, checklist per resultaat, Jordi letterlijk): `koningstiran/icoon/gemini/HOEK_LOG.md`, `nachtaap_fase3/icoon/gemini/HOEK_LOG.md`. Referentievels: `h_ref.png` per soort (`icoon_pijplijn/h2_ref.py`).

## Uitkomst per soort
| | Curiqui (aap, zwevend) | Sunperor (rechtopstaande vogel met grote kroon) |
|---|---|---|
| Vergelijking | Aipom, Infernape, Ambipom (`nachtaap_fase3/icoon/gemini/h_ref.png`) | Empoleon, Noctowl, Kingambit; achteraf Decidueye (`koningstiran/icoon/gemini/h_ref.png`, `h_vel_decidueye.png`) |
| Model | **`h_r2b.png`** | **`h_r3a.png`** |
| Rondes / prompts | 2 / 6 | 4 / 11 |
| Wat lukte | kruin met maan, rug met V-strepen, gezicht naar de kijker, staart rechtsboven, healerhand; h/b 0,78 (Aipom 0,79) | gezicht vrij onder de kroon, kruin zichtbaar, vleugel dicht, alleen voeten, staf blijft; herhaalbaar (r2c ≈ r3a) |
| Open | 2 ledematen in beeld i.p.v. 4; kop ±26 % van de breedte (apen-iconen 40–50 %: recept) | geen verkorting van bovenaf (front zonder vleugel 1,55, r3a 1,63); kop groter en poten korter: recept |
| Jordi | "ja 2b is herkenbaar, maar heeft maar 2 poten in beeld ipv 4 en is ietwat liggend ... Curiqui een hele unieke pose heeft, bijna geen enkele pokemon heeft dat verder, dus dat is niet zo'n ramp" | "gemini kantelt het dier wel, alleen de kroon vindt hij lastig om te interpreteren ... Imo wijkt dit niet zo erg af van andere lange rechtopstaande pokemon, vergelijk het eens met decidueye?" · "ja je mag 3a dan vastleggen." |

Fouten van Claude onderweg: de kroongrens S2 (40 %) was geschat, niet gemeten (Empoleon-kroon 56 %); Empoleon/Noctowl als vergelijking waren te gedrongen voor een lange rechtopstaande soort (Decidueye: 1,42 → 1,32, alleen verhoudingen veranderen); daarna gaf Claude Jordi te snel gelijk dat de hoek gelukt was (Jordi: "klopt dit echt of probeer je me te pleasen?"); nagemeten: geen hoek, maar bij deze bouw is die ook niet nodig.

## Wat algemeen is en wat soortspecifiek
**Algemeen (werkte bij alle drie, Princadee meegerekend):**
- Beschrijven wat zichtbaar is ("we look down on the top of its head", "no neck showing"); camerawoorden alleen doen niets (test H).
- **Precies één** uitstekend deel dicht laten doen (Princadee verre vleugel, Sunperor geheven vleugel, Curiqui opgeheven been). Twee of meer veranderingen gaat mis: Curiqui r1c (alle ledematen) verloor de armen, Curiqui r2c (arm erbij) kantelde naar recht van boven.
- Eén gezichtskenmerk noemen "which stays visible" (witte wang, masker met snavel, roze snuit): het gezicht blijft naar de kijker.
- "its legs are hidden under its belly, so only its feet show" werkt (Sunperor r2c); "legs look short" alleen niet.
- Attributen noemen met hun ligging, niet met hun maat (kroon "standing up behind its head", spiraalstaart, healerhand "under its head").
- Verhoudingen vragen werkt niet (Sunperor: "narrower arc", "ends at eye height", "short and round": geen verschil). Een andere houding om korter te worden ook niet: voorover leunen / laag zitten (r4a/b, Jordi: "raar perspectief"), liggend lijf bij een rechtopstaande soort (r1c, Jordi: "een heel ander soort dier"). Kop groter en poten korter horen bij het icoonrecept.
- Niet herhaalbaar per beeld (Curiqui: dezelfde prompt gaf diagonaal en vlak), wel bruikbaar: 2–3 pogingen per soort, kiezen op de checklist.

**Per bouw (één keuze, uit de front af te lezen):**
- **Liggend** (vogels die al half liggen of vliegen, apen, kruipers, zwevende soorten): hele rug, buik als strook, kop vóór, staart het hoogst. Princadee, Curiqui; Aipom/Infernape gaan in het icoon zelfs liggen terwijl ze in de front staan.
- **Rechtop** (lange rechtopstaande soorten, Decidueye-type): kruin, schouders en rug aan de verre kant, kop direct op het lijf, alleen voeten. Het spel verandert hier vooral verhoudingen, nauwelijks de hoek.

**Per soort (in te vullen):** welk deel dicht moet; het gezichtskenmerk; de attributen met ligging; de kleur-/tekeningkenmerken die moeten blijven.

## Sjabloon v2
Bijlage: alleen de eigen front (8×), nieuw gesprek per poging, 2–3 pogingen. `<...>` per soort; `[LIGGEND]` of `[RECHTOP]` per bouw.
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head<, with ...>; [BLOK]. One pose change: <the one part that sticks out, e.g. "the far wing, which is raised in my image, is now folded down, so it hangs closed along its side">. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including <attributes, with where they are>, and <one face feature>, which stays visible. [HOUDING] The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```
- `[BLOK]` LIGGEND: `we see its whole back from neck to tail<, with ...>; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; <its body lies flat and level behind its head, and> its tail is higher in the picture than its head; its legs are hidden under its belly, so only its feet show`
- `[BLOK]` RECHTOP: `<its crest/crown ..., so its whole face is in front of it and clearly visible;> we see the top of its shoulders and part of its back on the far side; its head sits directly on its body, with no neck showing; its body looks shorter; its legs are hidden under its belly, so only its feet show`
- `[HOUDING]`: "It stands; it does not lie down or curl up." (rechtop: "It stands upright; ..."; zwevend: "It floats in the air; it does not curl up into a ball.")
- Niet in de prompt: "icon", "chibi", een andere soort, verhoudingen ("smaller", "narrower", "round"), een tweede poseverandering.
Opmerking: bij Curiqui gaf "its arms and legs look shorter in perspective" (zonder "only its feet show") het winnende beeld; voor een zwevende soort met ledematen opzij kan "only its feet show" te veel vragen. Niet getest.

## Kan het met 1 prompt per design?
Jordi: "ik wil er uiteindelijk wel naartoe dat ik niet 9 keer per design gemini prompts hoef te copy pasten he, dat is puur voor de test nu".
Achteraf zou sjabloon v2 bij alle drie (Princadee, Curiqui, Sunperor) in één keer de winnende prompt hebben gegeven: de winnaars zijn telkens het sjabloon met het juiste bouwblok en één deel dicht. Dat is achteraf geredeneerd, niet bewezen. Nog niet gedekt: viervoeters (Zapacha, Coathief), ronde soorten (Cuyby-les: alleen het gezicht draait), voorwerpen/vormloze soorten (Hexpress, Gumfish), soorten zonder uitstekend deel.

## Open vragen voor het methodiekgesprek
- Blinde proef: sjabloon v2 in één prompt (2–3 pogingen, geen rondes) op 3–4 nieuwe soorten van verschillende bouw (bv. Cholucha rechtop, Coathief viervoeter, Gumfish rond/vis, Hexpress voorwerp). Haalt het per soort de checklist zonder tweede ronde, dan kan `prompt.py` het genereren (bouw + deel + kenmerk per soort uit WACHTRIJ.md).
- Welke bouwblokken zijn er nog nodig (viervoeter, rond, voorwerp), en wie kiest het blok: Claude uit de front (hoogte/breedte, rechtop of niet) of een vaste kolom in WACHTRIJ.md?
- Checklist per soort: Claude schreef hem nu met de hand (±15 min per soort). Kan één checklist per bouw volstaan, zodat Jordi alleen nog de gekozen poging ziet?
- De kop groter en poten korter (Curiqui kop 26 % vs 40–50 %, Sunperor) moet het icoonrecept doen: test bij het bouwen van de iconen van r2b en r3a.

## Na het rapport
Keuze test H3 (blinde proef): Kudoro, Sputnot, Yakuray. Zapacha en Hexpress vielen af ("nee zapacha is al af"); Jordi: "het is niet meer nodig om zapacha te vergelijken omdat we hele andere methodes aan het doen zijn" (§0 nr. 30; §3 stap 1 vervallen).
