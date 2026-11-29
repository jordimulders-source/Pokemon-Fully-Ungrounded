# Rapport test H: kijkhoek van bovenaf (Princadee), 29 nov

Branch: `claude/kind-keller-73bjc1`. Log: `awki/icoon/gemini/HOEK_LOG.md`. Vel: `awki/icoon/gemini/h_vel_r2.png`.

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
Jordi: "kan je een icoon van B maken? Maak er twee: 1 volgens de ijkpunten die we al hebben vastgesteld; 1 gaat de ijkpunten negeren en gaat vooral zijn best doen om r2b zo goed mogelijk te vertalen naar een icoon volgens wat die agent zelf denkt dat een icoon goed maakt" · "ook om te a/b testen of onze ijkpunten wel goed zijn". Uitvoer: `awki/icoon/h_ijk/` (G+-recept + C0–C8) en `awki/icoon/h_vrij/` (vrije vertaling; alleen niet tekenen en in-game paletten). Uitkomst volgt hieronder.

## Open vragen voor het methodiekgesprek
- Wordt "hoek via Gemini" een vaste eerste stap voor slanke soorten (en vogels), vóór het icoonrecept? Nog te bewijzen op een tweede, niet-vogel soort (§3 ijking: Zapacha).
- Welke uitstekende delen moeten dicht (vleugel ja; staart, oren?), en wie bepaalt dat per soort (regel in `icoon/NOTITIES.md`, zoals bij test P).
- Welke van de twee iconen (ijkpunten of vrij) wint, en wat zegt dat over C0–C8?
