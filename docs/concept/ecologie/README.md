# Levend Sielo: proef op drie routes

Jordi, 30 dec: "Bouw de proef". Besluiten van Jordi staan in `../IDEEEN_OPEN.md` (Gameplay). De getallen hieronder zijn invulling van Claude en wachten op zijn oordeel.

**Routes:** Altiplano Trail (Hoogvlakte), Nevado Pass (Bergroute), Riel Road (Spoorroute). Alleen het gras; vissen blijft vast. Code: `src/fu_ecologie.c`, getallen in `include/fu_ecologie.h`, test: `test/grounded/fu_ecologie.c`.

## Zo werkt het
- Verslaan telt 1, vangen telt 2, vluchten niets. De kans op die soort daalt met 1/12 per punt; de andere soorten van de route vullen de ruimte.
- Bij 12 punten is de soort van de route weg. De Pokédex toont die route dan niet meer.
- Na drie dagen rust is hij terug, na zes dagen weer op volle sterkte. Een dag waarop je op die route iets verslaat of vangt, telt niet als rust.
- Zit een soort nu nergens anders in het wild, dan zakt hij hooguit tot een derde van zijn kans. Er blijven altijd minstens zes soorten op een route.
- Kunnen verdwijnen: Mudbray, Minccino, Zapacha en Eevee (Altiplano Trail); Wooper, Delibird, Swablu (regional) en Cryogonal (Nevado Pass); Grimer (Hoenn), Stunky, Flytron, Voltorb, Purrloin, Scraggy, Tinkatink en Rotom (Riel Road; hooguit zes tegelijk). De rest wordt daar alleen zeldzaam.

## Testen
Debugmenu > Utilities, onderaan: **Eco: empty next** jaagt de volgende soort van deze route leeg, **Eco: rest 1 day** geeft één dag rust.

`pokedex_mudbray.png`: links voor, rechts na het leegjagen van Altiplano Trail (uit de emulator).

## Grens
Elke route kost 12 bytes in de save; er zijn er nog ±890 vrij. Alle 57 gras- en grottabellen passen dus (±650 extra), maar dan is er weinig over. Compacter opslaan kan.
