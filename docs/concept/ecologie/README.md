# Levend Sielo

Besluiten van Jordi staan in `../IDEEEN_OPEN.md` (Gameplay). Er zit nu niets van in de game.

## Leegjagen: gebouwd en eruit gehaald (30 dec)
De proef maakte een soort schaars op een route als je hem veel versloeg of ving. Jordi: "hmm als je het zo stelt twijfel ik, gezien ev trainen, zoeken naar een bepaalde kleur (met de gewogen shinies), abilities etc ook een ding zijn", daarna: "Haal leegjagen eruit". Wat de speler verslaat of vangt, heeft dus geen invloed op de vindplaatsen. Niet opnieuw voorstellen.

## Rondtrekkers (Jordi, 30 dec, letterlijk)
- "en bijv ook sommige soorten die uit zichzelf bewegen"
- "bijv de gnomad lijn loopt overal heen", "maar die komen wel op diverse plekken voor", "zodat je ze niet de hele game misloopt of pas end game tegenkomt"; op de regel dat er altijd een plek bij zit die je al kunt bereiken: "ja behalve helemaal aan het begin".
- Dus: op meerdere plekken tegelijk, de plekken wisselen, na het begin altijd minstens één bereikbare plek, en de Pokédex toont ze allemaal.
- **Nu in de ROM klopt dat nog niet:** Gnomini zit alleen op Altiplano Trail (Hoogvlakte), de eerste route (1%), en Gnomad alleen in Terrazul (Kloofdorp) (1%, lv 40-41). Welke andere soorten rondtrekken: aan Jordi voorleggen.

## Volgende stap (voorstel Claude)
- De wereld beweegt uit zichzelf: seizoen en nacht, later kappen en herstellen uit Jordi's verhaal.
- Eerst een lijst voorleggen: de plekken van de Gnomad-lijn, welke andere soorten rondtrekken, welke soorten trekken met het seizoen, welke zijn er 's nachts niet (of juist wel), welke blijven altijd op hun plek.
- Soorten met maar één plek meestal alleen zeldzamer maken, zodat een verzamelaar niet voor niets komt.
- Techniek: de stand volgt uit de klok (`GetSieloMonth`, `GetTimeOfDay`; rondtrekkers uit het dagnummer), dus niets in de save. Wisselende kansen en de koppeling met het gebiedsscherm van de Pokédex staan klaar in commit `a1b3449af` (`ChooseWildMonIndex_Land`, `TryGetRandomWildMonIndexByType`, `MonListHasSpecies`).
