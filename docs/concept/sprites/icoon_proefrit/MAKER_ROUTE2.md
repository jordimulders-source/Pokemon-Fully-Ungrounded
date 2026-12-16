# Opdracht maker: party-iconen route 2 (batch, 28 nov)

> **VERVALLEN als werkwijze (16 dec).** Alleen naslag. De enige methodiek voor iconen is `docs/lessen/ICOON_WERKWIJZE.md`; spreekt dit bestand die tegen, dan geldt ICOON_WERKWIJZE.

> **Vervallen (28 nov):** vervangen door `docs/lessen/ICOON_WERKWIJZE.md` (route G). Alleen naslag; niet uitvoeren.

Jordi: "ga alle iconen bouwen waarvan jij zelfvertrouwen hebt dat je een nette versie kan neerzetten, een 6je, 7tje of hoger". Lat: "Ze hoeven niet perfect te zijn, zolang ze maar niet negatief opvallen ... maar ze moeten wel gewoon kloppen".

## Lees eerst
- `docs/lessen/ICOON_WERKWIJZE.md` helemaal (regels bovenaan zijn hard).
- Geslaagde voorbeelden met notities: `docs/concept/sprites/banette_evo/icoon/` (r3/bouw2.py: ogen 1-op-1, kruizen 2×), `docs/concept/sprites/pincurchin_regional/icoon/` (NOTITIES.md: stekels), `docs/concept/sprites/cuyby/icoon/r3/` (NOTITIES.md).

## Gereedschap
`python3 docs/concept/sprites/icoon_proefrit/route2.py <config.json> <naam>` (uitleg bovenin het script). Per soort een `config.json` in `<frontmap>/icoon/`, rondes `r1`, `r2`, … Het script doet: delen weglaten, optioneel exacte 2×-reductie, schrappen met één factor naar de doelhoogte, paletkeuze, opschonen, ogen 1-op-1, frame 2. Jij stelt per soort in: palet/near-overrides (kleurtoon: geel blijft geel, warm blijft warm; donkere lijftinten die op de omlijning vallen één stap lichter), fase/rij- en kolomwissels (zodat oogglans/pupil en kenmerken blijven), ogen (frontcoördinaten van het oogblok), 2× bij dunne diagonale delen, en een paar gelogde pixelfixes. Pas het script niet aan; extra stap nodig: eigen klein script naast de config, en meld het.

## Harde regels (Jordi, letterlijk)
- Zelf tekenen verboden: "tekenen is helemaal nieuw geometrische vormen maken, dan maak je ze veel te recht of te rond". Wel: "er is een verschil tussen een paar pixels fixen en tekenen he". Een paar pixels per soort, gelogd. Inhammen uit het model niet dichtzetten.
- "het oog moet altijd een uitzondering zijn op je algemene regels, want een pupil blijft altijd zichtbaar, zelfs in het icoon".
- Driekwart zoals de front; dezelfde schrapfactor horizontaal en verticaal ("de proporties kloppen niet meer").
- Paletregel streng: alleen `graphics/pokemon/icon_palettes/pal0–5.pal`, niets aanpassen.
- "check ook voor schaduw": licht linksboven, schaduw rechtsonder per deel, zoals de front.
- Geen zwarte stompjes zonder kleur; puntige delen eindigen in hun eigen kleur en zijn 1 px omlijnd (Pincurchin-les).
- Nooit iets "rustiger/egaler/opgeschoond" maken.
- Geen git, niet committen.

## Per soort controleren
`python3 docs/concept/sprites/rug_icoon_studie/icoon_check.py <icon.png> <front.png>` (NEE alleen met reden) en zelf op 8× naast de front bekijken (Read op het `_8x.png`). Vraag jezelf: lijkt het op de front (eis 0), is het een 6 of hoger? Zo niet na ±5 rondes: stoppen, soort overslaan en melden waarom (dan is het voor een latere, aparte aanpak).

## Uitvoer
- Per geslaagde soort `<frontmap>/icoon/af/icon.png` (32×64, modus P, index 0 transparant), `icon_8x.png`, `icon_anim.gif`, en `<frontmap>/icoon/NOTITIES.md` (palet, factor, ogen, pixelfixes, check, rondes).
- Eén keurvel `docs/concept/sprites/icoon_proefrit/batch_<jouw letter>.png`: per soort front (2×) | frame 1 (4×) | frame 2 (4×) met naam, en onderaan alle iconen op 1× en 3× op groen (110,190,160).
- Rapport: per soort palet, check, pixelfixes, cijfer dat je jezelf geeft, overgeslagen soorten met reden.
