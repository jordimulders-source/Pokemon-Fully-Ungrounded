# Badges van Sielo (gestart 30 dec)
- **Jordi (30 dec, letterlijk):** "we moeten nog badges ontwerpen", "dat moet wel zonder gemini kunnen he".
- **Daarna:** plaatje van elke gymleader met ace, level, namen en type van de gym (Jordi, 30 dec); wacht op de badges.
- **Techniek:** 16×16 per badge, samen één palet van 15 kleuren; `graphics/trainer_card/badges.png` (128×16), getoond door `src/fu_trainer_card.c`. Kleur kan zonder codewijziging.

## Ronde 1 (Claude, met de hand; wacht op Jordi)
`r1/vel.png`, `r1/badges.png`, tekeningen als pixelraster in `r1/badges.py`. Motieven en namen zijn voorstellen van Claude.

| Gym | Naam | Motief |
|---|---|---|
| 1 Ground, Salvador | Salt Badge | zoutkristal |
| 2 Ice, Nieves | Cone Badge | ijsje |
| 3 Fire, Ignacio | Fuse Badge | chilipeper met een brandende lont (gympuzzel De Lont) |
| 4 Dragon, Amara | Gong Badge | gouden gong in de vorm van een chakana (Andeskruis) |
| 5 Poison, Siouxsie | Coffin Badge | doodskist met een druppel gif |
| 6 Bug, Joaninha | Spot Badge | lieveheersbeestje |
| 7 Grass, Ray | Stew Badge | kookpan waar een plant uit groeit |
| 8 Cosmic, Cosmo | Orbit Badge | planeet met ring in Master Ball-kleuren |

- Afgevallen eerste versies (onderaan het vel): kist las als een slak, wok als een vergrootglas.

- **Oordeel ronde 1 (Jordi, 30 dec, letterlijk):** "salt is te voor de hand liggend, wok is meer aziatisch voor mijn gevoel, coffin meer ghost, rest akkoord", "ah je doet al stew dat is prima".
- **Goedgekeurd, niet meer wijzigen:** Cone, Fuse, Gong, Spot, Stew, Orbit (`r1/badges.png`).
- Kleur of zilver heeft Jordi niet apart beantwoord; Claude gaat uit van kleur (zo stonden ze groot op het vel).

## Ronde 2 (Claude; wacht op Jordi)
`r2/vel.png`, `r2/badges.py`. Salvador: Hourglass (zijn gympuzzel De Zandloper), Pickaxe, Flex. Siouxsie: Thorn (paarse roos met doorns), Kiss (lippen met hoektanden en een druppel gif), Vial (gifflesje).
- **Salvador (Jordi, 30 dec, letterlijk):** "nee wel iets met zout, maar niet zout zelf". Hourglass, Pickaxe en Flex vallen dus af.

## Ronde 3 (Claude; wacht op Jordi)
`r3/vel.png`, `r3/badges.py`. Salvador: Shaker (zoutvaatje), Sack (zak zout), Shovel (schep in een berg zout). Siouxsie: dezelfde drie als in ronde 2.
- **Salvador = Shaker Badge (Jordi, 30 dec, letterlijk):** "shaker badge is wel humor ja".
- **Siouxsie (Jordi, 30 dec, letterlijk):** "de poison badges weet ik nog net niet, thorn is meer grass, vial is een beetje gek, kiss iets te flirterig voor een goth personage".

## Ronde 4 (Claude; wacht op Jordi)
`r4/vel.png`, `r4/badges.py`. Siouxsie: Plague (pestmasker), Mascara (oog met zware oogmake-up en een giftraan, naar Siouxsie Sioux), Chalice (gifbeker).
- **Siouxsie = Plague Badge (Jordi, 30 dec, letterlijk):** "plague badge maar iets beter design".

## Ronde 5 (Claude; wacht op Jordi)
`r5/vel.png`, `r5/badges.py`: Plague Badge met pestdokterhoed, A van opzij, B van voren, naast de eerste versie.
- **Siouxsie = Plague Badge A (Jordi, 30 dec, letterlijk):** "A".

## Af (30 dec)
Shaker, Cone, Fuse, Gong, Plague, Spot, Stew, Orbit. Eindversie `af/badges.png` (`af/maak.py` schrijft ook `graphics/trainer_card/badges.png`), in kleur. In de ROM en in de emulator bekeken: `af/trainerkaart_in_de_game.png`. Niet meer wijzigen. De namen staan nog in geen enkele speltekst; dat komt bij de scripts van de gymleaders.
