# Rapport iconen gesprek 1 (modellen; 4–7 dec)

> **VERVALLEN als werkwijze (16 dec).** Alleen naslag. De enige methodiek voor iconen is `docs/lessen/ICOON_WERKWIJZE.md`; spreekt dit bestand die tegen, dan geldt ICOON_WERKWIJZE.
Soorten: Palpaca, Llamauler (viervoeter), Cryomet, Scrapstack, Baltoy (regional) (voorwerp). Dit gesprek levert alleen modellen (ICOON_WERKWIJZE §0 nr. 34).

| Soort | Model | Gemini-prompts |
|---|---|---|
| Palpaca | `palpaca/icoon/gemini/h_a.png` (route H) | 1 |
| Llamauler | `llamauler_lijn/fase2/icoon/gemini/h_p2a.png` (route H) | 2 |
| Baltoy (regional) | de front (HOEK_REGELS §5) | 1 |
| Scrapstack | `scrapstack/icoon/gemini/r1.png` (G+, houding zelfde) | 3 hoek + 1 G+ |
| Cryomet | de front (Jordi: "we houden cryomet gewoon als model") | 5 hoek + 2 G+ |
Totaal 15 prompts (elk 1–2 pogingen).

**Goed:** het viervoeterblok werkte meteen (Palpaca 1 prompt, Llamauler na 1 correctie: omgekeerd oor). Voorwerpen hebben geen bovenaanzicht nodig (Solrock, Bronzong, Rolycoly, Carkol; HOEK_REGELS §5): dat scheelt prompts voor alle voorwerpen verderop.

**Gehaperd:** het voorwerpblok (bovenaanzicht) lukte op geen enkel voorwerp: Gemini legt rechtopstaande delen plat of tekent de front over, en verandert geen verhoudingen. G+ maakt van een bol met staart een bal (r1 "te rond", r2 "nu maakt die er een bal van"; de prompt vraagt om "rounded"). Claude legde eerst vooraanzichten vast als kijkhoekmodel (§0 nr. 35), bouwde iconen in een modelgesprek (nr. 34) en stelde een prompt voor zonder het icoononderzoek te lezen (nr. 36).

**Open voor de icoonfase:** Cryomet is slank (0,54) en er is nog geen recept voor slanke vormen; Jordi: "desnoods wordt dat maar gewoon een simplistische versie" · "dat moet lukken lijkt me". Toolbug: `o_naar_icoon.py` neemt een 3×3-mediaan ook bij pitch 1 (fronts als model vervagen).
