# Cueva Club (Discogrot; proef, 22 dec)
Jordi: "Ik had net iets raars bedacht en wil kijken of zoiets echt gaat werken, een disco cave, met disco lampen, ballen en wilde pokemon in dans themas". Over de eerste versie: "Vind het ook nog niet kleurrijk genoeg".

**Uitkomst: het werkt op de GBA.** In de emulator belopen, met dansende Pokémon op de kaart en een wild gevecht. De kaart staat niet in de ROM; plek in de regio, naam en vindlijst zijn geen besluit.

- **Beeld:** versie 2 `discogrot_v2.png` en `discogrot_v2.mp4` (emulator); versie 3 `discogrot_v3a.png`, `discogrot_v3b.png`, `discogrot_v3_a_b.mp4` (gerenderd uit de GBA-bestanden, nog niet in de emulator).
- **Versie 3:** Jordi: "de vloer lijkt nu wel een beetje los te geven en de cirkels zijn ook niet echt lekker verdeeld, soms heel veel, soms geen, die stalagmieten, stalactieten zijn ook precieze driehoeken". Vlekken op vaste afstand, druipsteen in plaats van kegels, dansvloer A (gloed) of B (gelijk met de grond; `RAND=B`).
- **Versie 4:** `discogrot_v4c.png`, `discogrot_v4d.png`, `discogrot_v4_c_d.mp4`; D in de emulator: `discogrot_v4d_emulator.mp4`. Jordi over 3: "ja de vloer die van kleur verandert is tof, alleen hij is een beetje out of place met de rest van de grot, qua perspectief denk ik, weet niet of dat te fixen valt hoor" en "en de cirkels moesten juist niet volledig op vaste afstand". Tegels nu 16×12 (schuin van boven) zonder opstaande randjes; C = podium met voorkant, D = verzonken in de rots met de achterwand van de kuil in beeld (standaard, `RAND=C` voor het podium). Vlekken los gestrooid met wisselende afstand, zonder kale plekken.
- **Versie 5:** `discogrot_v5d.png`, `discogrot_v5c.png`, `discogrot_v5d.mp4` (gerenderd). Jordi over 4: "ja nice! zorg dat de spotlichten op de grond elkaar voldoende afwisselen qua kleur, dus niet dat er 4 in dezelfde kleur naast of onder elkaar zitten". Kleur per vlek gekozen op basis van de buren; het script drukt de controle af. **Gekozen: D** (Jordi: "D, in de rots"). In de emulator belopen: `discogrot_v5d_emulator.mp4`.
- **Techniek:** alle lichten zijn paletwissels, er bewegen geen tegels. Elk licht heeft een vaste plek in een palet; `palanim.bin` heeft 96 stappen van 4 frames (6,4 s, tel van 32 frames = 112 bpm). Kost 39 KB en vrijwel geen rekentijd.
- **Budget:** 785 (C) of 823 (D) van 1008 tegels, 13 van 13 paletten, 659 of 684 van 1024 metatiles. **De paletten zijn vol:** nog een extra lichtkleur kan alleen als er ergens een af gaat.
- **Kleurrijker (versie 2):** elke lichtvlek een eigen kleur, regenbooglicht langs de wanden en stalagmieten, kristallen in de rots, gloed om de dansvloer, fellere stralen.
- **Geen stroboscoop:** kleuren vloeien in elkaar over, geen hard geflits (fotosensitiviteit).
- **Keuzes van Claude (geen besluit):** de dansvloer; wilde Pokémon alleen op de dansvloer (de vloer is hier het hoge gras); lampjesslinger; twee zijkamers.
- **Wild in de proef:** alle zeven Oricorio's, Spinda, Lotad en Lombre (gaucho), Hitmontop. Dansend op de kaart: de vier gewone Oricorio's, Spinda, Quaquaval. Onze eigen soorten hebben geen overworldsprite en kunnen dus alleen in gevechten verschijnen.
- **Nog niet:** eigen muziek (de proef heeft de gewone testmuziek), gevechtsachtergrond, trainers.

```
python3 tools/concept/kaarten/disco.py
python3.11 tools/concept/kaarten/disco_rom.py bouw <werkmap>
python3.11 tools/concept/kaarten/disco_rom.py film <werkmap>
```
