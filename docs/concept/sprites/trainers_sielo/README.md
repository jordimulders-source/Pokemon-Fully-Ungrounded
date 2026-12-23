# Trainers van Sielo (gestart 22 dec)
Bestaande Emerald-trainerklassen krijgen een uiterlijk dat bij Sielo past. Route: Gemini maakt het model met de oude sprite als bijlage, Claude zet het om (zelf tekenen is afgekeurd, zie `../trainers_proef/`).

| Klasse | Stand | Map |
|---|---|---|
| Hiker | af (22 dec): front r1, overworld C, in de ROM | `hiker/` |
| Fisherman | in de ROM (23 dec): front en overworld r3, kleuren A; variant B wacht op Jordi | `fisherman/` |
| Gaucho (nieuwe klasse) | design r2 ok, vorm "niet in de stijl"; prompt ronde 3 klaar, wacht op Gemini-model van Jordi | `gaucho/` |
| Kabouter (nieuwe klasse, `TRAINER_CLASS_GNOME`) | klasse in de code (23 dec), altijd iemand uit de Gnomini-lijn (`klasse_check.py`); kleine volwassen man verkleed als kabouter; frontprompt r1 klaar, wacht op Gemini-model van Jordi | `kabouter/` |

**Overzicht (23 dec):** `overzicht/alle_trainers.png`, alle trainerfoto's genummerd; Jordi kiest per nummer: blijft, verandert of gaat eruit. De nummers liggen vast (`overzicht/maak_vel.py`; besloten eruit = `ERUIT`).
- **Hoenn en Kanto samen (Jordi, 23 dec):** "Kanto en Hoenn sprites zijn anders, dus vanaf nu clusteren we die voor de inspiratie als we een class veranderen." Bij elke klasse die verandert dus beide versies bekijken en als bijlage meegeven. Battle Girl/Crush Girl en Guitarist/Rocker staan ook samen (koppeling van Claude).
- **Vervangen = andere regio's weg (Jordi, 23 dec):** "Zodra we een class vervangen hebben mogen de sprites uit de andere regio's weg, dus bij de hiker bijv." Zodra de Sielo-versie in de ROM zit: `python3 klasse_eruit.py <KLASSE>_FRLG <KLASSE>` en ERUIT in `maak_vel.py`. Hiker en Fisherman gedaan.
- **Alle evil teams eruit (Jordi, 23 dec):** 102–124. Foto's en overworlds zitten niet meer in de game; hun 15 Ungrounded-teams zijn ook uit de battle sim (Jordi: "die mogen ook uit de battle sim"). Daarna ook Cyrus, Mars, Jupiter, Saturn en N (Jordi: "Galactic teams en N mogen ook weg"). PNG's blijven in de repo. Kleine resten: klassenamen, muziek en de transities van Aqua/Magma.

## Recept (bewezen op de Hiker, 22 dec)
1. Bijlagen: de oude front op 12x, zowel de Hoenn- als de Kanto-versie van de klasse, en de drie stilstaande overworldframes op 16x, wit erachter. Prompt met KEEP / CHANGE / GRAPHICS / AVOID (`hiker/PROMPTS.md`). Gemini leverde meteen een zuiver raster: front precies 64×64, overworld 14×21 per aanzicht.
2. `python3 omzet.py <naam>` (repo-root): neemt elke modelpixel over, voegt kleuren samen tot 15, maakt de zes loopframes (bovenlijf 1 px lager, een voet omhoog) en een overworldversie in de kleuren van de front. Per trainer invullen: `REPARATIE`, `OP`, `FRONTKLEUR`, en de plek van de vakken in de overworldplaat.
3. In de ROM: `graphics/trainers/front_pics/<naam>.png`, `graphics/object_events/pics/people/<naam>.png`, eigen palettag (`OBJ_EVENT_PAL_TAG_HIKER` als voorbeeld, 4 plekken).
   Daarna de versies uit andere regio's eruit (`klasse_eruit.py`).
4. Testen op een kaart met zo'n trainer: aanlopen, gevecht en (als die er is) de klasse-intro; die gebruikt vanzelf de nieuwe front.
5. **Overworld altijd naast andere trainers leggen vóór Jordi hem ziet** (`hiker/r1/vergelijking_overworld.png`): Gemini-kleuren zijn te vlak. Doel: spreiding van de helderheid ±56 of meer (Emerald 57–84), donkere rand, een licht vlak, en hoed/haar/rugzak van achteren uit elkaar te houden. Alleen kleuren aanpassen, nooit de vorm (`hiker/overworld_c.py`). De pixelgrootte is het lastigste (Jordi): 1 modelpixel = 1 gamepixel, elke keer nameten.
6. **Gezicht in de prompt (Jordi, 23 dec, Fisherman r1: "die blik vind ik heel typisch AI"):** geen "comic panic", uitpuilende ogen of opeengeklemde tanden vragen. Emerald-gezichten zijn een paar pixels; vraag om één droge uitdrukking en benoem het standaardgezicht in AVOID. Tegen "generiek": een concreet persoon (leeftijd, bouw, eigen kledingstuk), niet losse gewone kleren. De grap moet helemaal in beeld staan ("je kan ook niet goed zien waarom die zo raar kijkt"): niets laten raden wat buiten beeld is. De pose moet bij een gevecht passen ("Slapende trainer is een raar idee voor een battle"). Na een afgekeurd idee eerst korte ideeën laten kiezen, dan pas een prompt. Jordi over een Krabby aan de hoed: "Nee geen pokemon in de sprite".
7. **Weinig accessoires (Jordi, 23 dec, Gaucho):** "Niet overdrijven met alle accessoires." Maar wel een kenmerkende look: kies de kledingstukken die het silhouet maken (hoed, wijde broek) en bedek ze niet.
8. **Overworld te lang (Jordi, 23 dec, Fisherman: "Nee niet gelukt"):** "about 21 pixels tall" is te vaag; Gemini maakte 25 px met een lijf van 14 rijen. Nieuwe aanpak: nieuw gesprek met de goedgekeurde Hiker-overworld als vaste mal ("edit image 1") plus de front, en het aantal rijen per deel noemen. **Werkte meteen:** precies 14×21.
9. **Stijl meten:** `python3 docs/concept/sprites/trainers_sielo/stijl_check.py` (tegen 32 fronts en 68 overworlds uit Emerald). Gemini-modellen zijn vooral te flets: rand niet zwart genoeg, lichtste tint te donker.
10. **Altijd een echt gevecht testen:** klasse-intro's kunnen soorten tonen die niet in de dex zitten (blauw scherm "disabled species").
11. **Vorm eerst, dan de meting (Gaucho r2, Jordi: "Rechte lijnen enso"):** `stijl_check.py` meet geen vorm; een zuiver raster en goede kleuren zeggen niets over een blokhoofd, rechte rug of paalbenen. Zelf naast Emerald kijken naar contouren. Een nieuwe trainer krijgt een echte Emerald-sprite als bijlage, niet het vorige Gemini-beeld.
