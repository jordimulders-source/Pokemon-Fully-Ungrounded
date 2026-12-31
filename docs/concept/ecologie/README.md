# Levend Sielo

Besluiten van Jordi staan in `../IDEEEN_OPEN.md` (Gameplay). **In de ROM sinds 31 dec** (Jordi: "Bouw het zo"); wat er beweegt staat in `LIJST.md`.

## Leegjagen: gebouwd en eruit gehaald (30 dec)
De proef maakte een soort schaars op een route als je hem veel versloeg of ving. Jordi: "hmm als je het zo stelt twijfel ik, gezien ev trainen, zoeken naar een bepaalde kleur (met de gewogen shinies), abilities etc ook een ding zijn", daarna: "Haal leegjagen eruit". Wat de speler verslaat of vangt, heeft dus geen invloed op de vindplaatsen. Niet opnieuw voorstellen.

## Rondtrekkers (Jordi, 30 dec, letterlijk)
- "en bijv ook sommige soorten die uit zichzelf bewegen"
- "bijv de gnomad lijn loopt overal heen", "maar die komen wel op diverse plekken voor", "zodat je ze niet de hele game misloopt of pas end game tegenkomt"; op de regel dat er altijd een plek bij zit die je al kunt bereiken: "ja behalve helemaal aan het begin".
- 31 dec: "ja ze moeten op veel plekken zijn maar wel lage percentages", "behalve in dat kabouterbos".
- Dus: op meerdere plekken tegelijk, de plekken wisselen, na het begin altijd minstens één bereikbare plek, en de Pokédex toont ze allemaal.

## Zo werkt het
- **Aanpassen:** `tools/grounded/vindplaatsen/trek.txt`, dan `python3 tools/grounded/vindplaatsen/vindplaatsen.py` en `make -j4`. Dat maakt `src/data/fu_ecologie.h` en het stuk Levend Sielo in `../VINDPLAATSEN.md`. Het script weigert een soort die in een seizoen nergens meer zit.
- **Code:** `src/fu_ecologie.c`. Alles volgt uit de klok (`GetSieloSeason`, `GetTimeOfDay`, het dagnummer), dus niets in de save. Gasten komen vóór de gewone tabel aan de beurt; een schaarse bewoner wordt vaker opnieuw getrokken.
- **Altijd een bereikbare plek:** de plekken van een rondtrekker staan in duo's en elke dag zit hij op precies één van de twee.
- **Zelf bekijken:** debugmenu Utilities → "Clock: +6 hours" en "Clock: +1 day" (een maand verder).
- **Pokédex zegt ook wanneer** (Jordi, 31 dec: "ja in de pokedex ook gewoon zetten als dat kan wanneer je ze tegenkomt", "weer en tijden"): rechtsboven op het gebiedsscherm, bijvoorbeeld "Mostly at night", "Only by day, best in spring", "Also in snow, fog, storms" of "Moves daily"; zonder regel "Any time". De tekst volgt vanzelf uit `trek.txt` (`FuEco_GetWhenText`). Beeld: `pokedex_wanneer.png`.
- Tests: `test/grounded/fu_ecologie.c`. Beeld: `gnomini_twee_dagen.png` (gebiedsscherm op twee dagen na elkaar, en Gnomad in Gnometopia).

## Weer (voorstel, 31 dec)
Wisselend weer en welke soorten daarop reageren: `LIJST_WEER.md`, wacht op Jordi.

## Later
- Kappen en herstellen uit Jordi's verhaal; weer dat per dag wisselt (Castform volgt nu het vaste weer van de kaart, die staan bij het draaien van het script vast).
