# Sfeerbeeld bij het eerste bezoek (proef La Caltura, 30 dec)
- **Jordi (letterlijk):** "Misschien de eerste keer als je op een nieuwe locatie komt dat je snel naar een ander scherm switcht waar je een soort sfeerbeeld te zien krijgt?"; "ja en ik twijfel of we dat dan kort animeren, dus dat je bijv een rivier ziet stromen of dat we een kort filmpje maken wat iets avontuurlijker is".
- **Twee varianten, wacht op Jordi's keuze; niet in de ROM:** `A_bewegend_beeld.mp4` (3,6 s: rivier stroomt, kabelbaan rijdt, wolken drijven) en `B_filmpje.mp4` (5,4 s: door de wolken met een cabine mee omlaag tot hij het station in de stad binnenrijdt). De `eerste_versie`-films zijn van vóór de blinde keuring.
- Vóór en na het sfeerbeeld staan echte spelbeelden; de overgang (wolkenveeg) en het beeld zelf zijn gemonteerd.
- **Voorstel Claude (nog niet bevestigd):** alleen bij bijzondere plekken, met A over te slaan, de naam staat in het beeld en vervangt daar de grote band; kleuren voor avond en nacht.
- **GBA:** ongeveer 735 verschillende tegels in twee lagen, cabines en wolken als sprites. Enkele tegels hebben meer dan 15 kleuren en moeten bij het inbouwen vereenvoudigd worden; de grote wolken van B zijn het zwaarst en nog niet op de GBA beproefd.
- Maken: `python3 tools/concept/sfeerfilm.py A|B <uitmap> [loop.npy]`; tekening in `tools/concept/sfeerbeeld.py`.
