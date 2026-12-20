# Voetafdrukken (20 dec)

Jordi: "maak maar footprints voor iederen". Alle 137 in `af/<stam>.png` (16×16, 1 bit; stam = bestandsnaam uit NAMEN.md), nog niet in de ROM.

- `python3 maak.py` → `af/` en `vel.png` (sprite + afdruk per soort). Vormen met de hand in `sjablonen.py` (hoef, poot3/4/5, voet, vogel, stip, schoen, laars met spoor, olifant; elk S/M/L), per soort in `vormen.py`; Missingraph.-lijn een kapotte poot (`glitch`).
- Stijl Gen 3: één gevulde vorm, korte tenen eraan vast, grootte naar de soort.
- **Soorten zonder poten (42): eigen spoor** (Jordi, 20 dec: "eigen sporen, maar zoals pokemon dat zelf ook doet, bijv de schroef bij magnemite etc"): per soort een teken van een eigen kenmerk, met de hand in `tekens.py` (reden erbij); vel `sporen.png` (`sporen_vel.py`) met Magnemite, Magneton en Dusclops als voorbeeld. Regiaqua en Regicosmo hertekend (v1 en v2: `sporen_regi_v1_v2.png`).
- `python3 vergelijk.py` → `vergelijk.png`: tien nieuwe naast 40 bestaande Gen 1–3-afdrukken.
- Eerdere proef (5 soorten, hergebruik naast eigen): `proef.py`/`proef.png` (naslag).
