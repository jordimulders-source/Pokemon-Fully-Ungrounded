# Ronde 8: Kruinwoud (26 dec)

Proefstuk voor de grotere jungle: twee kaarten van 88×80 die precies boven elkaar liggen. Beloopbaar in de ROM, tussen Tafelberg en Verdronken woud. Wacht op Jordi.

| Beeld | |
|---|---|
| `kruinwoud.png` | de bosbodem |
| `kruinen.png` | de laag erboven, over takken en kruinen |
| `bloesemdal.gif`, `bloesemdal_nacht.png` | het verborgen dal in het spel, overdag en 's nachts (opgenomen vlak vóór de laatste bijwerking van de boomkruinen) |

- **Hoe het werkt:** via lianen klim je naar de kruinen. Gaten in het bladerdak laten je vallen op het punt er recht onder. De bodem bestaat uit vier delen die beneden niet met elkaar verbonden zijn (nagerekend op de kaartdata); het bloesemdal bereik je alleen door het goede gat. Terug via richels.
- **Limiet:** 1003 van 1024 metatiles en 13 van 13 paletten op de bodem; de kruinen 757 en 6. Water, waterval, regenboog en vuurvliegjes bewegen via paletkleuren en kosten dus geen tegels.
- **Getest in de emulator:** alle lianen, gaten, richels en uitgangen, dag en nacht, de TM en het gevecht met Dragonair (blijft staan als je wegloopt, verdwijnt na vangen). Daarna zijn alleen kleuren en tegels nog bijgewerkt; die laatste versie bouwt, maar is niet opnieuw belopen.
- **Voorlopige keuzes van Claude:** de naam Kruinwoud, alle teksten, Dragonair lv 60, TM Energy Ball. Geen trainers: de nummers zijn op (`WERELDPLAN.md`).
- **Aanpassen:** `tools/concept/kaarten/kruinwoud.py` en `sielo_regio.py`; daarna `spel.py` → `sielo_wereld.py` → `debug_zone_warps.py` → `make`.
