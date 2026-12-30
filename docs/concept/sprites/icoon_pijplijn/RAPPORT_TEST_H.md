# Rapport test H: kijkhoek van bovenaf (Princadee), 29 nov

> **VERVALLEN als werkwijze (16 dec).** Alleen naslag. De enige methodiek voor iconen is `docs/lessen/ICOON_WERKWIJZE.md`; spreekt dit bestand die tegen, dan geldt ICOON_WERKWIJZE.

Branch: `claude/kind-keller-73bjc1`. Log: `princadee/icoon/gemini/HOEK_LOG.md`. Vel: `princadee/icoon/gemini/h_vel_r2.png`.

## Uitkomst: geslaagd
Jordi: "Je mag in elk geval alvast een rapport maken voor het hoofdgesprek dat deze test met de hoek voor r2b met vlag en wimpel is geslaagd". Op de keuze r2b/r2c: "voor het blote oog is het ook B."
Gemini kan een slanke soort in de icoonhoek (veel meer van bovenaf, §0 nr. 28) zetten, herkenbaar en met de opbouw van het Pidgeotto-icoon: kop vóór zonder nek, rug als grootste vlak, staart het hoogst, korte poten, kuif over de kruin; hoogte/breedte 0,83 (Pidgeotto-icoon 0,90). 2 rondes, 6 prompts.

## Wat werkte en wat niet
- Camerawoorden alleen: niets (front opnieuw, net als test V).
- Beschrijven wat zichtbaar is: werkt.
- Uitstekend deel (opgeheven vleugel) dicht laten doen: nodig; anders wordt het een zijaanzicht. Jordi: "De pose mag in dit geval afwijken, dat gebeurt bij pidgeotto ook."
- Eén gezichtskenmerk noemen (witte wang): gezicht draait naar de kijker; gaf de beste versie.
- Niet herhaalbaar: dezelfde prompt gaf ook een gespiegelde duikvlucht (3 van 4 bruikbaar). Per soort 2–3 pogingen.

## Beste prompt
Sjabloon in `HOEK_LOG.md` → "Sjabloon"; les in `docs/lessen/GEMINI.md` (onderaan).

## Loopt nog (A/B-test van de ijkpunten)
Jordi: "kan je een icoon van B maken? Maak er twee: 1 volgens de ijkpunten die we al hebben vastgesteld; 1 gaat de ijkpunten negeren en gaat vooral zijn best doen om r2b zo goed mogelijk te vertalen naar een icoon volgens wat die agent zelf denkt dat een icoon goed maakt" · "ook om te a/b testen of onze ijkpunten wel goed zijn". Uitvoer: `princadee/icoon/h_ijk/` (G+-recept + C0–C8) en `princadee/icoon/h_vrij/` (vrije vertaling; alleen niet tekenen en in-game paletten). Vel: `princadee/icoon/gemini/h_vel_icoon_ab.png` (Pidgeotto, A, B, model; 8× en 1×).

| | A: ijkpunten (`h_ijk`) | B: vrij (`h_vrij`) |
|---|---|---|
| Methode | G+-recept: o_naar_icoon + kleur.py, pal5, exacte 2×, C1-verdikken, frame 2 per script; geen pixelfixes | eigen reductie op schaal 0,55 (grootste vlak wint, wit/paars dubbel), pal5, rand donker gemaakt, 2 gelogde pixelfixes (oogrand, snavelpunt), frame 2 = 1 px omlaag |
| Maat | 22×20 | 25×21 |
| icoon_check | 14/17 (NEE: hoogte, frame 2-verschil, pose = front) | 11/17 (NEE: 12 kleuren, omlijning 0,93 en niet overal 15, trapjes 45,7, frame 2-verschil, pose = front; voeten schuiven mee in frame 2) |
| Hoekig | recht 0,10, trapjes 52,4 | recht 0,20, trapjes 45,7 |
| Cijfer agent | 6/10: "Op 1× leest de kop vooral als een geel-oranje kuifvlak" | 7/10: kuif, witte wang, oog, rode staart, buik op 1× herkenbaar; rug grijzer dan het model door het palet |

Eerste indruk Claude (nog niet door een keurder of Jordi): A haalt meer meetpunten, B is beter herkenbaar (gezicht met oog, witte wang en snavel leest; kuif met paarse punt duidelijker; buik tan zoals het model). Als dat klopt, meten de ijkpunten vooral techniek (rand, rondheid, kleurtal, frame 2) en niet de leesbaarheid van het gezicht, terwijl de techniekpunten van B met een paar regels te repareren zijn.
Jordi: "A is op alle fronten beter. Hele nette vertaling van r2b. Ik vind alleen de snavel niet scherp genoeg en ik mis een pupil, al is die bij pidgeotto ook niet super duidelijk. De klauwen zijn ook niet top, want die zijn bij pidgeotto wel nog netjes bijv. Werk hieraan en doe in het volgende vergelijkplaatje ipv B nog fletchinder ernaast zetten". Jordi daarna: "Ik vind b ook niet herkenbaarder". Mijn eerste indruk (B beter herkenbaar) klopte dus niet; de ijkpunten kozen goed.

## Open vragen voor het methodiekgesprek
- Wordt "hoek via Gemini" een vaste eerste stap voor slanke soorten (en vogels), vóór het icoonrecept? Nog te bewijzen op een tweede, niet-vogel soort (§3 ijking: Zapacha).
- Welke uitstekende delen moeten dicht (vleugel ja; staart, oren?), en wie bepaalt dat per soort (regel in `icoon/NOTITIES.md`, zoals bij test P).
- Welke van de twee iconen (ijkpunten of vrij) wint, en wat zegt dat over C0–C8?

## A afgewerkt: h_ijk2 (Jordi's drie punten)
- `princadee/icoon/h_ijk2/`: 13 gelogde pixelfixes op frame 1 (snavel als wig, gele oogring naast de pupil, tenen met klauw), `fix.py`. Vel: `princadee/icoon/gemini/h_vel_icoon_a2.png` (Pidgeotto, Fletchinder, A, A2).
- Jordi: "frame 1 vind ik goedgekeurd. Frame 2 knip je alleen de onderste pixelrij weg, hoort dat? Is dat bij andere iconen ook zo?" Nagekeken: in-game iconen laten de voeten (onderste 3-4 rijen) staan en laten een rij op de overgang buik/poten vallen; ons script liet alleen de laatste rij staan, zodat de klauwrij verdween. Varianten: `h_ijk2/frame2_varianten.png`. Jordi: "zoals tranquill". Nieuwe regel `icoon_pijplijn/frame2.py` (onderste 4 rijen blijven), nu in `o_naar_icoon.py`, `model_naar_icoon.py` en `h_ijk2/fix.py`; ICOON_WERKWIJZE §0 nr. 30.
- Verse keurder (kwam binnen na Jordi's akkoord op frame 1, dus niet toegepast): pupil PASS; snavel nog "een symmetrisch ruitje", voorstel 4 px naar een wig met lichte tip; rechtervoet mengt bruin en donkergrijs, voorstel alles bruin 6. Ter info; frame 1 blijft zoals Jordi het goedkeurde.
- **Stand:** h_ijk2 = frame 1 goedgekeurd, frame 2 volgens de Tranquill-regel. Jordi: "uitstekend, flinke doorbraak".

