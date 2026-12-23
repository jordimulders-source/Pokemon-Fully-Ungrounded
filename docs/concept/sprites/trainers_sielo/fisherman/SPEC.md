# Fisherman
**Jordi, letterlijk (22 dec):** "De fisherman, maar ik weet nog niet zo goed wat ik daarmee wil, kom met ideeen" · op de vijf voorstellen van Claude: "3 en 5 vind ik wel humor, wel die strohoed look ook"

Gekozen: 3 (de vlotvisser, jangadeiro uit noordoost-Brazilië: Afro-Braziliaans, grote strohoed, blote voeten, verweerd hemd) met 5 (de pechvogel: iets veel te groots aan de haak, hij wordt bijna meegetrokken).
Niet gekozen: 1 rietbootvisser (caballito de totora), 2 netwerper, 4 oude zeebonk (Zuid-Chili).

**Ingevuld door Claude (geen besluit van Jordi):** hoed blijft op zijn hoofd; hengel in plaats van handlijn; oranje open hemd over wit (kleuren van de oude Fisherman), opgerolde blauwe broek; de Poké Ball blijft als dobber aan de lijn; geen vlot of vis in beeld.

Bijlagen: `bijlage_front.png` (12x), `bijlage_overworld.png` (16x). Prompts: `PROMPTS.md`.

## Oordeel ronde 1 (Jordi, 23 dec; `r1/gemini_front.png`)
"ik vind hem ietwat generiek, plus die blik vind ik heel typisch AI"
Analyse Claude: de prompt vroeg om "comic panic" (uitpuilende ogen, opeengeklemde tanden = standaardgezicht) en om losse gewone kleren; de lijn hangt slap, dus je ziet niet dat er iets trekt. Pixelgrootte was goed (64×64).
Daarna Jordi: "en je kan ook niet goed zien waarom die zo raar kijkt" · "dus het idee moet anders". De pechvogel (iets onzichtbaars dat trekt) is dus vervallen.
**Voorstel ronde 2 (Claude, `PROMPTS.md`):** oude vlotvisser die slaapt op zijn eigen vlotje, strohoed over zijn gezicht, hengel tussen zijn tenen. Alternatief: de opschepper, armen wijd ("zó groot!") met iets piepkleins aan de haak.

**Slapende visser afgekeurd (Jordi, 23 dec):** "Slapende trainer is een raar idee voor een battle". De frontprompt van ronde 2 in `PROMPTS.md` is vervallen; Jordi kiest eerst een nieuw idee, daarna pas een prompt.

**Idee "Krabby aan zijn hoed" afgekeurd (Jordi, 23 dec):** "Nee geen pokemon in de sprite". Nog open: de misworp (haak in zijn eigen hoed), de uitwerper (zwaait de hengel naar voren), en nieuw voorstel van Claude: de uitwerper met zijn eigen teenslipper aan de haak.

## Gekozen idee (Jordi, 23 dec)
"Die Braziliaanse visser is prima. En dan een soort makeshift hengel van riet met een lijn eraan, met een pokeball eraan, die heeft die over zijn schouder heen, big smile, blouse aan, geen shirt, wel laarzen zodat die het water in kan"
Ingevuld door Claude (mag Jordi wijzigen): strohoed, oranje blouse en blauwe broek, broek in de laarzen, donkergroene rubberlaarzen, vrije hand in de zij.
Het r1-model is een geschrapt ontwerp (Jordi: "Alleen de emerald visser is genoeg [...] Dat is een geschrapt ontwerp"): niet als bijlage gebruiken.

## Front r3 omgezet (23 dec)
Model van Jordi: `r3/gemini_front.jpg` (raster exact 64×64, cel 24). Sprite: `r3/uit/front.png` (`front_r3.py`), vel: `r3/vel.png`. Vorm 1:1; alleen kleuren samengevoegd tot 15 en het gat tussen arm en blouse doorzichtig gemaakt. Nog niet in de ROM: gaat samen met de overworld. Wacht op het overworldmodel van Jordi.
Los grijs pixeltje naast de lach weggehaald (Jordi, 23 dec: "ja haal dat grijze pixeltje maar weg").

## Overworld r3 en in de ROM (23 dec)
Model poging 2 (`r3/gemini_overworld_2.jpg`, Hiker als mal) is precies 14×21; `ow_r3.py` maakt de 9 frames, eigen palettag `OBJ_EVENT_PAL_TAG_FISHERMAN`. Getest op Meren en Hoogvlakte (samen met de Hiker): lopen, spiegeling, gevecht, klasse-intro. Oude sprites in `oud/`.
**Crash opgelost:** de klasse-intro toonde Goldeen (niet in de dex, komt er ook niet in: Jordi), dus elk gevecht met een Fisherman gaf een blauw scherm; nu Feebas. In de Collector-intro Charizard → Dragonite.
**Stijlcontrole (Jordi: "Check of de stijl consistent is van deze sprite"):** maat, pixelgrootte, rand, aantal kleuren en vlakverdeling binnen Emerald; contrast lager (front 50, Emerald 60–77; overworld voor 54, Emerald 63–81). Variant B (`kleur_b.py`, zelfde pixels, sterkere kleuren): 64 en 66. **B gekozen door Jordi (23 dec) en in de ROM** (`r3/vel_a_b.png`, `r3/vel_a_b_ingame.png`). De Hiker-front wijkt meer af: contrast 40 en geen bijna-zwarte rand.
