# Rapport test P (compacte pose) voor het methodiekgesprek (29 nov)

> **VERVALLEN als werkwijze (16 dec).** Alleen naslag. De enige methodiek voor iconen is `docs/lessen/ICOON_WERKWIJZE.md`; spreekt dit bestand die tegen, dan geldt ICOON_WERKWIJZE.

Branch: `claude/vigilant-brahmagupta-seeb1p`. Details en alle citaten: `ROUTES_TESTEN.md` → "Test P". Vellen: `icoon_pijplijn/test_P_vel.png` (drie soorten) en `test_P_princadee_vel.png` (Princadee, drie versies naast echte vogeliconen). `ICOON_WERKWIJZE.md` is in dit gesprek niet aangepast (Jordi: "de icoon werkwijze pas je niet aan, je schrijft alleen een rapport").

## Uitkomst
**De hoofdbevinding komt van Jordi:** "de hele poses niet kloppen, nu met de pidgeotto vergelijking zie je het perfect, de hele hoek is veel meer van bovenop". Een party-icoon bekijkt de soort veel meer van bovenaf dan de front, en dat geldt ook voor het compacte Gemini-model, dat op frontmaat en in de fronthoek staat. De pose compacter maken lost dat niet op.

**Per soort**

| Soort | Iconen | Uitkomst |
|---|---|---|
| Zapacha | `zapacha/icoon/p2/` | Afgekeurd. Jordi: "ziet er niet uit en lijkt totaal niet op een van de andere 3 vergelijkpunten". In het model is de soort een opgerolde broodvorm zonder oren en staart geworden. |
| Coathief | `coathief/icoon/p1/` | Jordi: "helemaal niet slecht, is echt nog goed te herkennen, al twijfel ik over de lig pose" · "coathief komt beter uit de verf met zijn staart zoals in de sprite, maar als we geen methode kunnen vinden die dat netjes namaakt, dan is dit een optie". Claude en de keurder hadden hem op meetpunten afgekeurd (C0 3–4). |
| Princadee | `princadee/icoon/p1/`, `p1_net/`, `p_pidgeotto/` | p1 is volgens Jordi "zeker niet slecht, maar slordig afgewerkt". Daarna kwamen er twee versies via agents: p1_net (p1 netjes afgewerkt naar het model, keurder 6/10) en p_pidgeotto (Princadee gebouwd op het Pidgeotto-icoon, keurder 6,5/10). Beide afgekeurd door Jordi vanwege de kijkhoek. |

**Vulgraad:** het compacte model maakte van alle drie een massieve vorm (front → model).

| Soort | Front | Compact model |
|---|---|---|
| Zapacha | 0,47 | 0,62 |
| Coathief | 0,39 | 0,69 |
| Princadee | 0,42 | 0,65 |

**Recept:** G+ zoals goedgekeurd voor massieve vormen:
- `o_naar_icoon.py` + `kleur.py`;
- palet per soort met de hand (`vast`), `donker_marge` 90;
- rand helemaal 15, oogvak met pupil, `verdik`;
- frame 2 per script.

Niets getekend. De `k` is per soort gesweept (1,8–2,4).

## Lessen
1. **Kijkhoek:** zie de hoofdbevinding. Het vergelijken met een bestaand icoon van een soort met dezelfde bouw maakte dat zichtbaar: de Princadee-versie van Pidgeotto naast de versie uit het model.
2. **Gemini laat kenmerken vallen in een compacte pose:** de oren en staart van Zapacha, de rechtopstaande staart van Coathief, de vleugels van Princadee.
3. **Rastermaat:** de modellen staan op een raster van 64 (pitch 16 op 1024), met een figuur van 38–43 px. De reductie is dus maar ×1,6–2,2. Met de standaard `k` (minimaal 2) werd Coathief te klein.
4. **Weging:** Jordi weegt herkenbaarheid zwaarder dan losse meetpunten. Coathief werd door Claude en de keurder op meetpunten afgekeurd, maar Jordi vond hem goed te herkennen. Jordi: "icoontjes hoeven niet perfect te zijn, we moeten verder en we moeten iets hebben dat A) de pokemon herkenbaar is en B) niet negatief opvalt".

## Open vragen voor het methodiekgesprek
1. Hoe komt de kijkhoek van bovenaf in een route? Bijvoorbeeld een Gemini-prompt die de hoek van een echt icoon van dezelfde bouw vraagt, of een bestaand icoon van dezelfde bouw als basis (zoals p_pidgeotto, maar dan ook met de eigen vorm).
2. Coathief p1 als optie houden, of wachten op een methode die de staart zoals in de front netjes namaakt?
3. Verder: een map `/home/tmp/claude-0/` met twee testruns staat per ongeluk buiten de repo, aangemaakt door een agent. Die kon hem niet weghalen; hij is niet verwijderd.
