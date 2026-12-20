# Voetafdrukken (20 dec)

Jordi: "maak maar footprints voor iederen". Alle 137 in `af/<stam>.png` (16×16, 1 bit; stam = bestandsnaam uit NAMEN.md), nog niet in de ROM.

- `python3 maak.py` → `af/` en `vel.png` (sprite + afdruk per soort). Vormen met de hand in `sjablonen.py` (hoef, poot3/4/5, voet, vogel, stip, schoen, laars met spoor, olifant; elk S/M/L), per soort in `vormen.py`; Missingraph.-lijn een kapotte poot (`glitch`).
- Stijl Gen 3: één gevulde vorm, korte tenen eraan vast, grootte naar de soort. Soorten zonder poten krijgen geen afdruk, zoals in Gen 3 (Gastly, Ekans, Zubat, Glalie, Magikarp): 43 soorten (`'geen'` in `vormen.py`).
- `python3 vergelijk.py` → `vergelijk.png`: tien nieuwe naast 40 bestaande Gen 1–3-afdrukken.
- Eerdere proef (5 soorten, hergebruik naast eigen): `proef.py`/`proef.png` (naslag).
