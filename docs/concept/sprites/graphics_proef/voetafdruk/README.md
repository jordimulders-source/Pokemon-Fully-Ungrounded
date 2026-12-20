# Voetafdrukken (20 dec)

Jordi: "maak maar footprints voor iederen". Alle 137 in `af/<stam>.png` (16×16, 1 bit; stam = bestandsnaam uit NAMEN.md), nog niet in de ROM.

- `python3 maak.py` → `af/` en `vel.png` (sprite + afdruk per soort). Vormen met de hand in `sjablonen.py` (hoef, poot3/4/5, voet, vogel, stip, schoen, laars met spoor, olifant; elk S/M/L), per soort in `vormen.py`; Missingraph.-lijn een kapotte poot (`glitch`).
- Stijl Gen 3: één gevulde vorm, korte tenen eraan vast, grootte naar de soort.
- **Soorten zonder poten (42): afdruk van het deel dat de grond raakt** (Jordi, 20 dec, op "een afdruk is het deel dat de grond raakt, geen spoor en geen icoon": "Ja want dat is bij alle pokemon zo"): wielen van onderen, bodem van kano/kalebas/zandloper, buikschubben, zuignappen, onderkant van slijk enz.; echte zwevers een klein teken zoals Regice en Claydol in Gen 3. Met de hand in `tekens.py` (reden erbij); vel `sporen.png`. Eerste versie (iconen en sporen zoals rails, afgekeurd: "Dit zijn soms meer iconen dan voetafdrukken?", "Rails is toch geen voetafdruk?") in `tekens_v1.py`, Regi-hertekening `sporen_regi_v1_v2.png`.
- `python3 vergelijk.py` → `vergelijk.png`: tien nieuwe naast 40 bestaande Gen 1–3-afdrukken.
- Eerdere proef (5 soorten, hergebruik naast eigen): `proef.py`/`proef.png` (naslag).
