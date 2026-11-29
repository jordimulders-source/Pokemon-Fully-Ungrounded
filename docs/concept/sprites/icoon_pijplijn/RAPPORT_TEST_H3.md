# Rapport test H3: blinde proef sjabloon v2, 29 nov

Branch: `claude/focused-feynman-dzmy3m`. Opdracht (Jordi): sjabloon v2 (`RAPPORT_TEST_H2.md`) in één prompt per soort op Kudoro, Sputnot en Yakuray; alleen de kijkhoek; geen tweede ronde. Jordi draaide één poging per soort (`h3_a.png`).

## Uitkomst
| | Kudoro (staande viervoeter) | Sputnot (voorwerp: bol met antennes) | Yakuray (opgerichte slang) |
|---|---|---|---|
| Blok | geen paste; eigen viervoeterblok | geen paste; eigen voorwerpblok | RECHTOP, aangepast (kronkels i.p.v. schouders, geen voeten) |
| Poseverandering | geen (niets uitstekends dat dicht kan) | geen | gevorkte nek omlaag |
| Vergelijking | Sawsbuck, Stantler, Wyrdeer | Magnemite, Beldum, Bronzor | Arbok, Zweilous, Seviper |
| Gemeten | h/b 1,25 → 1,14; poten 0,23 → 0,17 | h/b 0,89 → 0,89 | h/b 0,97 → 0,95 |
| Uitkomst | **lukt in één prompt** | prompt 1 **lukt niet**: front overgetekend; prompt 2 loopt (H3) | **lukt in één prompt** |
| Jordi | "kudoro vind ik grotendeels non issues, als het design klopt en de hoek goed staat vind ik het prima, de hoorns zien er ook nog prima uit. Het gaat toch niet perfect naar een icoon vertalen. Kijk eens naar hoe Wyrdeer vertaald is, is dat consistent?" | "Sputnot is volgens mij helemaal niet veranderd, dus daar is een andere prompt voor nodig." | "yakuray is wel netjes he, geen kritiekpunten" |

## Wat sjabloon v2 nog mist, per bouw
- **Staande viervoeter:** een eigen blok (nu in de Kudoro-log): "we see the top of its back from its shoulders to its tail ...; its belly is only a thin strip ...; its head sits at the front end of its body, a little higher than its back, with its neck hidden behind its head ...; its legs look shorter in perspective, with its hooves close under its body" + houding "It stands on four legs; it does not lie down." Geen poseverandering nodig. Een attribuut (hoorns) wordt vereenvoudigd; dat is consistent met echte iconen (Wyrdeer: gewei → simpele stokjes) en geen afkeur. Kop hing laag (stierhouding); Jordi: geen probleem zolang design en hoek kloppen.
- **Opgerichte slang:** RECHTOP werkt als de zinnen over schouders en voeten vervangen worden door de kronkels, met als ene poseverandering de nek omlaag. Vleugeltjes en de vork in de nek worden kleiner/vager; Jordi: geen kritiekpunten.
- **Voorwerp:** zwakke woorden ("a little from above", "the seam curves lower") doen niets; Gemini tekent de front over. Nodig: een voorwerpblok dat de bovenkant als groot vlak beschrijft (test H-les: beschrijven wat zichtbaar is). Echte voorwerp-iconen kantelen weinig (h/b-verschil 0,04–0,14), maar Jordi wil wel een zichtbare verandering. Prompt 2 doet dat; uitkomst volgt.
- **Algemeen:** de keuze van het blok is uit de front af te lezen (staat het dier op poten, is het een slang/kruiper, is het een voorwerp); één prompt per soort lukte bij 2 van 3 bouwvormen. Te weinig pogingen om iets over herhaalbaarheid te zeggen (één per soort).
- **Eigen invulling van Claude vermijden in de prompt:** in de Yakuray-prompt stond eerst "calm look" (niet door Jordi gezegd); vervangen door wat zichtbaar is ("closed mouth").

## Open
- Sputnot hoort bij H3 (Jordi: "Nee dit is onderdeel van H3, sputnot moeten we ook een methode voor vinden"): prompt 2 (voorwerpblok v2, in de Sputnot-log) loopt; daarna ook ronde soorten (Cuyby) en vormloze (Gumfish) blind toetsen.
- `prompt.py` uitbreiden met de blokken viervoeter, slang en (na de proef) voorwerp.
