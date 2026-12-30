# Joaninha – gymleader 6 (Bug), Rio de Saudade
**Jordi, 30 dec, letterlijk:** "Bug wordt een wetenschapster, maar niet een bug catcher zoals Bugsy, veel hoger niveau dan dat, echt zo'n iemand die als Steve Irwin of Freek Vonk de jungle in gaat op zoek naar dieren, insecten in dit geval. Gekleed om dat te kunnen doen, maar dan overdreven en echt fashionable. Afro Braziliaans uiterlijk, vrolijk en energiek"

- **Front r1 (30 dec):** prompt in `PROMPT_FRONT.txt`, bijlage `bijlage_front.png` (Pokémon Ranger (vrouw) uit Emerald). Taak in de Gemini-balie: `tr-insectenonderzoeker-front`.
- **Van Claude, niet van Jordi:** lange box braids in een hoge staart met gele en groene bandjes, bril met groene glazen als insectenogen, gele jas met panden als dekschilden van een kever, sprong met de bal vooruit.
- **Kapsel (Jordi, 30 dec):** "Grote afro wordt ze iets veel lenora, wil meer een look bij hoe een afro braziliaanse erbij zou lopen qua kapsel". De afro is dus vervallen.
- Naam: voorstel van Claude, akkoord van Jordi (30 dec: "Verder alles goed behalve de naam Belladonna").
- **Model r1 (30 dec), Jordi:** "Leuk maar niet echt een sprite?". Model en omzetting in `r1/`.
- **Ronde 2 (invulling van Claude):** hetzelfde ontwerp opnieuw op een zuiver raster, minder en dikkere vlechten, eenvoudiger gezicht en kleding. Meting: 383 van de 1532 modelpixels (25%) hebben detail dat kleiner is dan een pixel; dat valt weg in de game. Prompt `PROMPT_FRONT_R2.txt`, balietaak `tr-joaninha-r2`, bijlage: het eigen model uit r1.
- **Model r2 (30 dec), Jordi:** "Zelfde issue?" Ja: 306 van de 1532 pixels (20%) hebben nog te fijn detail. Model en omzetting in `r2/`.
- **Ronde 3 (invulling van Claude):** volledig nieuwe prompt zonder eigen beeld als bijlage: vijf dikke vlechten, hurkhouding. `PROMPT_FRONT_R3.txt`, balietaak `tr-joaninha-r3`.
- **Model r3 (30 dec):** in `r3/`. Mening van Claude: zuiver raster (7 van de 1622 te fijn), beste van de drie rondes.
- **Oordeel r3, Jordi (30 dec):** "bij joaninha is alleen gemini qua stijl de fout in gegaan, waardoor mond en ogen niet goed vertalen". Ogen en mond met de hand in Emerald-vorm in `r4/`: A = model, B = kleine open mond, C = lach met tanden. Advies van Claude: C; wacht op Jordi.
- **Keuze (Jordi, 30 dec):** "joaninha A de juiste richting, maar de ogen zijn nog niet perfect, gezicht heeft ook geen tinten". In `r5/`: lichte huidtint erbij (zwart en donkerste haar samengevoegd), drie soorten ogen: A1 hoog, A2 twee pixels hoog, A3 kijkt naar links. Afgekeurd: "A1 tm 3 zijn allemaal onnatuurlijker qua ogen. Op zich is de A versie best oke, alleen het mist iets in de afwerking".
- **Ronde 6:** ogen van A ongewijzigd, alleen afwerking, in `r6/` (`../kleur_r6.py`): A4 huidtinten, A5 ook zachter oogwit, A6 ook mond met diepte. Advies van Claude: A5; wacht op Jordi.
- **AF (Jordi, 30 dec):** "A6 maar kjijk goed naar de gezichtskleur dat die niet overdone wordt". Lichte tint dichter bij de huid en acht vlekken minder: `af/joaninha.png` (`front_r7.py`).
- Overworld pas als de front goed is.
