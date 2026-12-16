# Rapport test G+ slank voor het methodiekgesprek (29 nov)

> **VERVALLEN als werkwijze (16 dec).** Alleen naslag. De enige methodiek voor iconen is `docs/lessen/ICOON_WERKWIJZE.md`; spreekt dit bestand die tegen, dan geldt ICOON_WERKWIJZE.

Branch: `claude/inspiring-curie-c8c9lu` (gemerged met `claude/jolly-pascal-qcslsh`). Details en cijfers: `ROUTES_TESTEN.md` → "Test G+ slank". Vel: `icoon_pijplijn/test_Gslank_vel.png`.

## Uitkomst
Geen van de zes iconen haalt C0 (6–7/10): niet uit het Gemini-model en niet uit de front. Jordi heeft het vel nog niet beoordeeld; §0/§2 zijn daarom niet aangepast.
- **Gemini voegt niets toe.** Jordi: "Gemini heeft de modellen nauwelijks veranderd (net als bij Sunperor tekent hij de front opnieuw op frontmaat)". Op zijn verzoek is dezelfde pijplijn ook direct op de front gedraaid: even goed (of even slecht). Met dit recept heeft slank dus geen Gemini-ronde nodig.
- **Het recept zelf faalt voor slank.** Een slanke figuur van ±60 px met één factor (×2,3–2,7) verkleinen geeft dunne poten, een kleine kop en geen binnenlijnen, ook met C1-verdikken. Zelfde grens als test B en 2++ (§0 nr. 2, 23, 27).
- **Stand slank:** nog steeds geen route. G (balletje), O (andere interpretatie), 2+ en 2++ (per onderdeel) en nu G+ slank / front-reductie vallen af.

## Wat getest is
- **Recept:** `o_naar_icoon.py` + `kleur.py`, palet per soort met de hand (`vast`), `donker_marge` 90, hele rand 15, oogvak met pupil (alle zes een pupil), plus C1-verdikken op het model vóór het verkleinen. Niets getekend, 0 pixelfixes.
- **Soorten:** Zapacha (ijking, naast het goedgekeurde icoon), Coathief, Princadee.
- **Uitvoer:** `<soort>/icoon/gs2/` (uit het model) en `gf2/` (uit de front), elk met `config.json` + `rapport.txt`.
- **Rondes:** 3. Daarna een sweep van `donker_deel` (0,5/0,6/0,7): geen verschil van betekenis.

| | C4 recht / trapjes | C2 binnenlijnen (0,09–0,26) | keurder C0 |
|---|---|---|---|
| Zapacha model · front | 0,17 / 48 · 0,20 / 40 | 0,03 · 0,02 | 4 · 3,5 |
| Coathief model · front | 0,32 / 37 · 0,26 / 41 | 0,34 · 0,36 | 3 · 3,5 |
| Princadee model · front | 0,16 / 47 · 0,15 / 54 | 0,22 · 0,07 | 3 · 4 |

- **Keurder-agent:** alle zes NEE.
  - Zapacha: herkenbaar maar lo-fi, duidelijk onder het goedgekeurde icoon.
  - Coathief: de kop is een klont, de staart rafelig.
  - Princadee: de vleugel overheerst, leest niet als vogel. De model-versie haalt 16/17 meetpunten en is toch 3/10, precies §0 nr. 27.
  - Keurder: "Voor slanke vormen is een bron nodig die al op icoonformaat is ontworpen (grote kop, dikke poten, eigen schaduw), niet uit een verkleining. Anders blijft het bij 3–4/10."

## Nieuw gereedschap (herbruikbaar)
- `o_naar_icoon.py`, optie `verdik`: C1-verdikken langs de middellijn op het hele model. Alleen delen waar geen schijf van 3 icoonpx past (niet de romp). Alleen index 15 telt als lijn, dus zwarte poten (14) blijven vulkleur. `uitsluit`-vakken voor snorharen. Vereist `pip install scipy scikit-image`.
- `o_naar_icoon.py`, optie `model_crop`: de front zelf als model; zonder alfa geldt de hoekkleur als achtergrond. Na het verdikken komt k opnieuw op de doelhoogte.
- `test_Gslank_vel.py`: vel met echte Gen 7–9-iconen op 1× en 3×; index 0 transparant, want echte iconen hebben geen tRNS.

## Lessen
1. **Gemini op icoonmaat werkt niet voor slank:** met een slank-prompt tekent hij de front opnieuw (Zapacha, Coathief, Princadee, eerder Sunperor). Zonder slank-prompt wordt het een balletje (route G).
2. **Verdikken op een heel model:** beperk het tot echt dunne delen. Skeletuitlopers langs de romp maken anders de hele figuur dikker, en zwarte vulkleur is geen omlijning.
3. **Kleur:** `kleur.py` heeft per soort een `vast`-override nodig. Coathief: bruin lijf 7/6/14 en zwarte kop 14/1; met 15 wordt de kop één omlijningsvlek. Princadee: geel 9/8, oranje 13, rug 6/14.

## Open vragen voor het methodiekgesprek
1. Bevestigt Jordi dat G+ slank en de front-reductie afvallen voor slanke vormen? Dan komt dat in §0.
2. Welke richting nu? De keurder wil een bron die al op icoonformaat ontworpen is. De reserve in `ROUTES_TESTEN.md` is route B (icoon van een soort met dezelfde bouw als mal), alleen na een eigen ijking op Zapacha. Krabbels zijn uitgesloten (§0 nr. 24).
3. Gemini nog op een andere manier vragen (bijv. expliciet 24 px met grote kop en dikke poten), of niet meer voor iconen?
4. Technisch: de check "frame 2 10–50 % anders" geeft NEE bij alle iconen, ook goedgekeurde (staat nog open uit v0.0.1016).
