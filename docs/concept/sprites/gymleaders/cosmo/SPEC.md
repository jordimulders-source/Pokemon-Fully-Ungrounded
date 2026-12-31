# Cosmo – gymleader 8 (Cosmic), Astrazonas
**Jordi, 30 dec, letterlijk:** "Cosmo is gewoon een klein ventje met een grote bril in een astronauten pak, met helm onder zijn arm, motief is master ball kleuren en wederom is de fashion overdreven"

- **Naam (Jordi, 30 dec):** "Voor Cosmic zou het bizar zijn als we de gym leader niet Cosmo noemen".
- **Front r1 (30 dec):** prompt in `PROMPT_FRONT.txt`, bijlage `bijlage_front.png` (School Kid uit Emerald: klein, met bril). Taak in de Gemini-balie: `tr-cosmo-front`.
- **Van Claude, niet van Jordi:** pak boven paars en onder wit met zwarte riem, roze bollen op de schouders, helm in dezelfde kleuren (geen letter M), warrig zwevend haar, houding met een vinger naar de sterren, geen Poké Ball in de hand. Leeftijd is niet genoemd en staat niet in de prompt.
- **Model r1 (30 dec), Jordi:** "Lijkt nog net wat teveel op de schoolkid". Model en omzetting in `r1/`.
- **Ronde 2 (invulling van Claude):** zilverwit haar als een kometenstaart, bril twee keer zo groot en rond, pak boller en extremer; School Kid gaat niet meer mee als bijlage. Prompt `PROMPT_FRONT_R2.txt`, balietaak `tr-cosmo-r2`, bijlage: het eigen model uit r1.
- **Model r2 (30 dec), Jordi:** "Cosmo wel geinig, maar de bril lijkt niet helemaal goed en het kapsel is toch een beetje gek nog". Model en omzetting in `r2/`.
- **Ronde 3 (invulling van Claude):** volledig nieuwe prompt zonder eigen beeld als bijlage: donkerpaars haar met één zwevende lok, twee gelijke ronde glazen, jong gezicht. `PROMPT_FRONT_R3.txt`, balietaak `tr-cosmo-r3`.
- **Leeftijd (Jordi, 30 dec):** "Cosmo is idd van een jong ventje naar een oude man gegaan, dan was de vorige leuker". Dus jong; r1 is leuker dan r2. "Teenage genius" in prompt r3 is van Claude.
- **Model r3 (30 dec):** in `r3/`. Mening van Claude: jong, pak boller en stijlvoller; haar valt over de bril.
- **Oordeel r3, Jordi (30 dec):** "Cosmo vind ik tof, ziet er in game goed uit, klaar". **AF:** `af/cosmo.png` (r3, met drie paarse pixels in zijn gezicht terug naar huidkleur, `af.py`).
- Overworld pas als de front goed is.
