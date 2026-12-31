---
paths:
  - "docs/concept/kaarten/**"
  - "tools/concept/kaarten/**"
  - "data/maps/**"
  - "data/layouts/**"
  - "data/tilesets/**"
  - "docs/lessen/KAARTEN.md"
  - "tilesets/**"
---
# Vaste regels: Kaarten, gebouwen, interieurs, tilesets

Letterlijk uit Jordi's afspraken; geef ze mee aan agents die aan dit onderwerp werken. Stand: `docs/stand/`.

- **Kaarten versieren en vol zetten: filosofie van de hele game (Jordi, 25 dec):** "ik wil meer decoratie van dat soort dingen" (over vlaggenmasten en vlaggetjes), "dat wordt sowieso een filosofie van de hele game", "pokemon is altijd relatief kaal, wij gaan meer versieren en vol zetten". Techniek: `docs/lessen/KAARTEN.md` (onderaan).
- **Kaart-assets elke ronde samen met een agent keuren (Jordi, 26 dec: "controleer alle assets daarop vanaf nu samen met een agent"):** op onafgemaakt, 2D en vlekjes, vóór Jordi het ziet; werkwijze `docs/lessen/KAARTEN.md` (onderaan, `assets_vel.py`). "Alles wat je gebruitk moet wel netjes zijn, dus geen vlekjes." De keuring is blind: de agent krijgt geen uitleg en zegt per voorwerp wat het is en of het daar hoort ("het moet allemaal goed zijn, niet 80%", Jordi, 27 dec).
- **Steden en dorpen niet vierkant (Jordi, 31 dec):** "alle steden zijn vierkant, dat moet niet", "elke plek moet echt tof en uniek voelen". Elf plaatsen kregen een vorm die uit de plek zelf komt; daarna: "prima, houd de rest maar zo", dus de andere niet omvormen (lijst: `docs/concept/kaarten/dorpen/README.md`).
- **Aankleding is regionaal (Jordi, 30 dec, over de kramen, was, cactussen, bank en parasol van La Caltura):** "is beter, maar niet in alle dorpen, want dit is allemaal regionaal toch".
- **Assets nooit plat 2D, strenger keuren (Jordi, 30 dec, over de Ice-gym):** "de assets zijn echt spuuglelijk 2d, daar mag je in het algemeen echt even wat strenger op gaan worden". Geldt voor alles, ook gyms en dungeons: voorwerpen maken met de 3D-camera (`tools/concept/kaarten/volume.py`, `meubels.py`), de berghut (`docs/concept/kaarten/interieur/r8/berghut.png`) ernaast leggen, en `assetkeur.keur()` op 0 vóór Jordi het ziet.
- **Bij kaarten niet alle versies tonen (Jordi, 30 dec: "nee bij een kaart is dat teveel detail werk"):** alleen de nieuwe ronde, met de vorige ronde ernaast; tussenversies alleen als er echt iets te kiezen valt. Uitzondering op "Alle versies tonen" in `CLAUDE.md`.
- **Kaarten zelf tekenen (Jordi, 31 dec: "We hebben allang besproken dat we alles zelfgaan doen en niet uit emerald en firered halen, dan lopen we tegen de ene na de andere beperking aan"):** gebouwen, bomen en spullen maken we zelf en we itereren tot ze goed zijn, zoals bij La Caltura ("je mag best dingen tekenen, dat kan je wel"). Mensen en Pokémon op de kaart zijn wel altijd de echte overworldsprites, ook in een boot (Jordi, 31 dec: "nep mensen in een boot in een game waar je ook echte mensen hebt, waarom?").
- **Pokémon-modellen via Gemini, de rest zelf (Jordi, 31 dec):** over de standbeelden van de Dragon-gym: "als je meer graphics nodig hebt dan moet je stoppen en dan gaan we dat aan gemini vragen", "die kan dat veel beter"; over een wolk met een opening: "dat doe ik alleen voor pokemon modellen". Eerst kijken of het model er al is: Gemini-balie en `docs/concept/sprites/extra_sprites/LIJST.md`.
- **Per asset keuren (Jordi, 31 dec):** "per asset kijken of alels klopt, niet afgekapt is, consistente artstijl en als allerbelangrijkste: het perspectief"; "het moeten geen zwevende jpgs zijn maar echt onderdeel van de werld"; "houd vooral de goede artstijl aan van wat we al goedgekeurd hebben" (nu: La Caltura r10).
- **Goede assets hergebruiken (Jordi, 31 dec):** "als assets eenmaal goed zijn dan kunnen ze hergebruikt worden", "een goede palmboom kan op meerdere mappen". Regionale aankleding blijft regionaal.
- Emulatortests en screenshots alleen voor wat echt nieuw of riskant is (warps, scripts, nieuwe mechanics); niet voor elke kleine kaartwijziging. Eén render van de hele kaart aan het eind is genoeg; stuur die zonder ze zelf eerst vaak te bekijken.

## Kaartenwerkbank
- https://claude.ai/artifact/TwYXL5jtZb8tauAjmyat4o: alle kaarten bekijken, rondlopen, notities prikken en zelf aanpassen (Jordi). Zegt hij "verwerk de kaarten": volg `tools/concept/kaarten/werkbank/README.md`. Na elke wijziging aan kaarten de werkbank verversen, maar eerst zijn openstaande aanpassingen verwerken.
