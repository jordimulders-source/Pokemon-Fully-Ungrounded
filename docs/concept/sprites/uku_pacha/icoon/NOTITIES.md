# Yakuray-icoon

## k1–k2 (16 dec, ICOON_WERKWIJZE)
- Route: `kijkhoek: slang (model vast)`, model = `uku_pacha/icoon/gemini/h3_a.png`, `o_naar_icoon.py`.
- Onmisbare kenmerken (fiche): twee koppen (links open bek, rechts dicht); gele ogen; blauwgrijze kronkels; lichte geestenstaart rechts; kleine vleugels bij de splitsing.
- Gezichtstabel (natief.png): linkeroog [5,8,3,3], rechteroog [7,27,3,3]. Open bek links: geen vak.
- Palet pal3. k2 `vast`: ogen geel 10 (kleur.py gaf khaki), bek 7.

## k3 (16 dec)
- Keurder ronde 2: 5,5/10, donkere lijftint 31,45,72 op 15 gaf spikkels → k3: 31,45,72 → 4. Keurder ronde 3: 6/10, kandidaat.

## k4 (16 dec)
- Jordi: "Yakuray is nu niet goed te zien dat de koppen niet aan elkaar vast zitten" (§0 nr. 19) → 4 gelogde pixelfixes (`k4_fixes.json`, `pixelfix.py`): lijn 15 langs de achterrand van de linkerkop (model natief x16-20, y2-12).

## k5–k7 (16 dec)
- Jordi over k4: "Rechterkop is te vroeg afgekapt en die linker is ook nog niet in verhouding" (§0 nr. 21). Geprobeerd: k5 `verdik` uit, k6/k7 `donker_deel` 0.75 (met/zonder verdikken). Geen van drie lost het op: bij k=2 van een 52 px breed model blijven van beide koppen alleen oog en een stukje snuit over; de linkerkop verliest zijn lange kaak en open bek, de rechterkop zijn lange snuit. **Status: vastgelopen** (7 rondes, boven de grens van 5). Jordi beslist: nieuw kijkhoekmodel (koppen groter en verder uit elkaar) of parkeren.
- Jordi: "K5 is het netst, doordat de binnenlijnen er nog zijn. Ik weet dat ik die eerder afkeurde, maar hij is beter dan de rest" → k5 af (status vastgelopen vervalt).
