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

### Hard mode
Jordi (30 dec), over twee ideeën van Claude (1 = zelflerende AI, 2 = een kampioen die jou kent): "2, 3 en mogelijk 1 zie ik wel zitten. 1 en 2 is dan wel een soort hard mode, dus die moet je wel uit en aan kunnen zetten voordat je een game start denk ik".
- **Kampioen die jou kent (ziet Jordi zitten):** de game houdt bij hoe je speelt (met wie je opent, wanneer je wisselt, welke moves je vaak gebruikt) en de tegenstanders in de League spelen daarop in.
- **Zelflerende AI (mogelijk):** een klein neuraal netwerk dat buiten de game traint op gevechten in onze eigen motor (`tools/grounded/toernooi/`) en in de ROM meedraait. Eerst een proef tegen de huidige AI; onbekend of hij wint en hoeveel ruimte en rekentijd hij kost.
- **Voorstel Claude (open):** één schakelaar Hard mode naast Nuzlocke en Randomizer, dus met alles te combineren. De game houdt je speelstijl ook bij als Hard mode uit staat.
