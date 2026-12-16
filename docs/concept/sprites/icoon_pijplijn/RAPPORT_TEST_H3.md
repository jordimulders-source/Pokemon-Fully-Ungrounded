# Rapport test H3: blinde proef sjabloon v2, 29 nov

> **VERVALLEN als werkwijze (16 dec).** Alleen naslag. De enige methodiek voor iconen is `docs/lessen/ICOON_WERKWIJZE.md`; spreekt dit bestand die tegen, dan geldt ICOON_WERKWIJZE.

Branch: `claude/focused-feynman-dzmy3m`. Opdracht (Jordi): sjabloon v2 (`RAPPORT_TEST_H2.md`) in één prompt per soort op Kudoro, Sputnot en Yakuray; alleen de kijkhoek; geen tweede ronde. Jordi draaide één poging per soort (`h3_a.png`).

## Uitkomst
| | Kudoro (staande viervoeter) | Sputnot (voorwerp: bol met antennes) | Yakuray (opgerichte slang) |
|---|---|---|---|
| Blok | geen paste; eigen viervoeterblok | geen paste; eigen voorwerpblok | RECHTOP, aangepast (kronkels i.p.v. schouders, geen voeten) |
| Poseverandering | geen (niets uitstekends dat dicht kan) | geen | gevorkte nek omlaag |
| Vergelijking | Sawsbuck, Stantler, Wyrdeer | Magnemite, Beldum, Bronzor | Arbok, Zweilous, Seviper |
| Gemeten | h/b 1,25 → 1,14; poten 0,23 → 0,17 | h/b 0,89 → 0,89 | h/b 0,97 → 0,95 |
| Uitkomst | **lukt in één prompt** | **gelukt met prompt 2** (voorwerpblok v2; prompt 1 tekende de front over, 3–6 niet beter); model `h3_v2_a.png` vastgelegd | **lukt in één prompt** |
| Jordi | "kudoro vind ik grotendeels non issues, als het design klopt en de hoek goed staat vind ik het prima, de hoorns zien er ook nog prima uit. Het gaat toch niet perfect naar een icoon vertalen. Kijk eens naar hoe Wyrdeer vertaald is, is dat consistent?" | "Sputnot is volgens mij helemaal niet veranderd, dus daar is een andere prompt voor nodig." | "yakuray is wel netjes he, geen kritiekpunten" |

## Wat sjabloon v2 nog mist, per bouw
- **Staande viervoeter:** een eigen blok (nu in de Kudoro-log): "we see the top of its back from its shoulders to its tail ...; its belly is only a thin strip ...; its head sits at the front end of its body, a little higher than its back, with its neck hidden behind its head ...; its legs look shorter in perspective, with its hooves close under its body" + houding "It stands on four legs; it does not lie down." Geen poseverandering nodig. Een attribuut (hoorns) wordt vereenvoudigd; dat is consistent met echte iconen (Wyrdeer: gewei → simpele stokjes) en geen afkeur. Kop hing laag (stierhouding); Jordi: geen probleem zolang design en hoek kloppen.
- **Opgerichte slang:** RECHTOP werkt als de zinnen over schouders en voeten vervangen worden door de kronkels, met als ene poseverandering de nek omlaag. Vleugeltjes en de vork in de nek worden kleiner/vager; Jordi: geen kritiekpunten.
- **Voorwerp (bol met uitsteeksels): werkend blok = prompt 2** (Jordi: "sputnot is toch gewoon wel gelukt?"). Prompt 1 was te zwak; 3–6 probeerden antennes en oog beter te krijgen en werden niet beter. Verloop (log: `satelliet_lijn/fase1/icoon/gemini/HOEK_LOG.md`, vel `h3_vel_rond.png`):
  - prompt 1 (zwak "a little from above"): front overgetekend;
  - prompt 2 (bovenkant als grootste vlak, naad en oog laag, antennes naar achteren): hoek lukt in 3/3, antennes 2–4 of als kammetje; Jordi: "hij heeft moeite met de stokken/poten";
  - prompt 3 (antennes zoals in de front): 4 antennes, maar front-richting past niet bij de hoek; Jordi: "voor mijn gevoel klopten ze in de vorige ronde wat beter voor de hoek die we willen, plus wat makkelijker om een icoon van te maken, maar het hoofd klopt hier nu wel goed";
  - prompt 4 (antennes als open waaier naar achteren, elk eigen steilheid): antennes opgelost, oog te laag; Jordi: "dat doen magnemite en beldum ook niet";
  - prompt 5 (oog net onder het midden): weer de front;
  - prompt 6 (geen kijkhoek, alleen antennes naar achteren): front met 5 antennes.
  - Patroon: Gemini koppelt bij een bol "van boven" aan "oog onderaan"; zonder die koppeling tekent hij de front. Echte ronde iconen (Magnemite ±0,45, Meltan ±0,5, Beldum ±0,6 oog in de bol) tonen geen kijkhoek: oog in het midden, de vorm draait of ligt anders. Aantal dunne uitsteeksels is bij Gemini niet stabiel (2–5).
  - Gevolg voor het sjabloon: voorwerpblok = prompt 2 (bovenkant als grootste vlak, naad en oog laag, uitsteeksels naar achteren); reken op een vereenvoudigd aantal dunne uitsteeksels en een laag oog, en stop daar (3–6 maakten het niet beter).
- **Algemeen:** de keuze van het blok is uit de front af te lezen (staat het dier op poten, is het een slang/kruiper, is het een voorwerp); één prompt per soort lukte bij 2 van 3 bouwvormen. Te weinig pogingen om iets over herhaalbaarheid te zeggen (één per soort).
- **Eigen invulling van Claude vermijden in de prompt:** in de Yakuray-prompt stond eerst "calm look" (niet door Jordi gezegd); vervangen door wat zichtbaar is ("closed mouth").

## Open
- Sputnot: model `h3_v2_a.png` vastgelegd (Jordi: "ja, leg v2_a maar vast"; 3 i.p.v. 4 antennes, oog laag, leest op icoonmaat het best); Jordi: "Nee dit is onderdeel van H3, sputnot moeten we ook een methode voor vinden" · "genoeg prompts gedaan nu, laten we evalueren, het wordt niet beter".
- Ronde soorten (Cuyby) en vormloze (Gumfish) blind toetsen; verwachting na Sputnot: ook daar geen kijkhoek via Gemini.
- `prompt.py` uitbreiden met de blokken viervoeter, slang en (na de proef) voorwerp.
