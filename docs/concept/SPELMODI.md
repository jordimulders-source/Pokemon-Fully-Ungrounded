# Spelmodi en meerdere saves

Idee van Jordi (30 dec). Nog niets gebouwd. Citaten zijn letterlijk van Jordi; wat van Claude komt, staat er als voorstel bij.

## Meerdere saves
- Jordi wil ruimte voor meerdere saves. Dat de automatische reservekopie daarvoor vervalt, is akkoord: "lijkt me geen issue omdat iedereen op emulator zal spelen en de meesten via emulator ook gaan save staten".
- **Voorstel Claude: 2 saves.** De GBA-save is 32 sectoren van 4 KB. Eén spel neemt 14 sectoren in en staat er nu twee keer (`src/save.c`, `NUM_SAVE_SLOTS`); 2 saves passen dus met alle pc-boxen. 3 saves kan alleen met ongeveer 8 pc-boxen per save in plaats van 14.
- Techniek: de Hall of Fame (sector 28 en 29) is nu gedeeld; bepalen of die per save wordt.

## Keuze bij een nieuw spel
De modi die Jordi noemde: Story, Quick, Nuzlocke en Randomizer.
**Besloten (Jordi, 30 dec: "Ja, combineerbaar"):** eerst Story of Quick kiezen, daarna Nuzlocke en Randomizer elk aan of uit; ze zijn dus te combineren.

### Story
"story met alles erop en eraan": de gewone game.

### Quick
- "Verschil tussen story en quick wordt puur dat cutscenes, dialogen geskipt worden of heel kort, dus je krijgt wel gewoon items en voortgang, er gaan geen gesprekken weg, maar ze worden ingekort."
- **Volgorde:** "Dit doen we gewoon pas achteraf en dit kan jij dan automatisch doen." Dus als de teksten en scènes van Story af zijn; Claude maakt de korte versies.

### Nuzlocke
- Vooraf een menu met nuzlocke-regels die je kunt kiezen.
- "dat je niks meer zelf moet bijhouden, dat de game dat voor je doet".
- Een extra tabje in het startmenu waar je je nuzlocke-voortgang ziet.
- Open: welke regels in het menu komen en wat het tabje toont.

### Randomizer
- Vooraf een menu: "bepalen wat je allemaal wil randomizen".
- Open: welke onderdelen in het menu komen.
- Techniek (voorstel Claude): een vast willekeurig getal per save, zodat dezelfde plek steeds dezelfde uitkomst geeft; items die je nodig hebt om verder te komen blijven op hun plek, zodat je nooit vastzit.
