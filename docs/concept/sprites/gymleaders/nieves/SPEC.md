# Nieves – gymleader 2 (Ice), Helado Heights
**Jordi, 30 dec, letterlijk:** "Ik denk bij ijs aan een ijsprinses. Ook andes look maar dan met een soort sorbet kapsel incl lichtblauwe kleur met highlights, jurk waardoor ze op een lopend ijsje lijkt en tegelijkertijd op een koele koude ijsprinses."

- **Front r1 (30 dec):** prompt in `PROMPT_FRONT.txt`, bijlage `bijlage_front.png` (Lady uit Emerald). Taak in de Gemini-balie: `tr-ijsprinses-front`.
- **Van Claude, niet van Jordi:** rok als wafelhoorntje dat naar de voeten smaller wordt, kraag en schouders als bollen ijs met druppels, kroontje van ijs, lange handschoenen, houding.
- Naam: voorstel van Claude, akkoord van Jordi (30 dec: "Verder alles goed behalve de naam Belladonna").
- **Model r1 (30 dec), Jordi:** "Het hoorntje is iets te letterlijk. Hoe loopt ze?". Model en omzetting in `r1/`.
- **Ronde 2 (invulling van Claude):** wijde jurk met lagen als smeltend ijs, voor kort en achter lang, benen en laarzen zichtbaar in een stap; van de wafel blijft alleen een sjerp over. Prompt `PROMPT_FRONT_R2.txt`, balietaak `tr-nieves-r2`, bijlage: het eigen model uit r1.
- **Model r2 (30 dec), Jordi:** "Ice heeft nog wat andere dingetjes in de sprite die ik niet top vind, hoofd en haren kloppen niet goed vgm", "nieves qua design idee is perfect, alleen de uitvoering qua spritewerk niet, gewoon wat nettere belijning en vormen enzo". Het ontwerp (ook de nieuwe jurk) staat dus vast. Model en omzetting in `r2/`.
- **Ronde 3 (invulling van Claude):** volledig nieuwe prompt zonder eigen beeld als bijlage: zelfde ontwerp, hoofd en haar als één geheel beschreven. `PROMPT_FRONT_R3.txt`, balietaak `tr-nieves-r3`.
- **Terugval (Jordi, 30 dec):** "Nieves is zeker niet slecht, mocht er nu niet iets beters komen dan committen we deze" (= r2).
- **Model r3 (30 dec):** in `r3/`. Mening van Claude: haar recht op het hoofd, gezicht en lijnen netter dan r2; kroontje valt bijna weg en het haar is wat puntig.
- **Oordeel r3, Jordi (30 dec):** "Ik vond nieves ronde 2 meer karakter hebben, zet ronde 2 in de kleuren en belijning vna ronde 3, dan is ze klaar". **AF:** `af/nieves.png` (`../kleur_r4.py`).
- **Riem (Jordi, 30 dec):** "nieves haar riem mag beter afgemaakt worden". Goud met glans, schaduw en donkere lijn (`../kleur_r5.py`); verwerkt in `af/nieves.png`.
- **Bovenkant (Jordi, 30 dec):** "nieves riem beter, maar bovenkant lijkt onaf". N1 (blauwe zoomlijn onder het lijfje, boven de riem) in `r6/`; N2 (rand aan de riem zelf) en N3 (allebei) in `r6/`. **Gekozen (Jordi): "N3 ook het beste"**, staat in `af/nieves.png`.
- Overworld pas als de front goed is.
