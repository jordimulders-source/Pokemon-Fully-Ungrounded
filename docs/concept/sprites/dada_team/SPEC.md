# Bleb Florp (dadaïstisch team; werknaam, Jordi, 25 dec: "doe voor nu maar Bleb Florp")
**Namen (Jordi, 25 dec: "roze blauw heet slunk, geel rood heet Ooump, vierkant heet Floyl en de leider Klunp, met een hele lichte verwijzing naar angine"):**
| Naam | Hoofd | Bestanden |
|---|---|---|
| **Klunp** (leider) | piramide | `zwartwit` |
| **Floyl** | kubus | `witzwart` |
| **Slunk** | bol | `blauwroze` |
| **Ooump** | cilinder | `roodgeel` |

**Een lid heet een "florp"** (Jordi, 25 dec: "zo noem ik ze vanaf nu").

Verhaal, gedrag en muziek: `../../VERHAAL.md` → Tegenstanders, `../../MUZIEK.md`.

## Besluiten van Jordi (24 dec, letterlijk)
- "we maken 4 verschillende van deze gasten, zwart-wit, wit-zwart, blauw-roze en rood-geel, betekent niet dat er maar 1 daarvan is."
- "midden van de ring zit in het midden van het lichaam. Maar ik moet wel ff kijken hoe dit uitpakt. Als dat niet lukt kunnen we altijd nog vierkantjes ervan maken ipv stippen."
- "de hoofden worden dan geometrische vormen zoals bij angine de poitrine"
- Patroon: A, ringen om elkaar heen (`patronen_r1.png`).
- **Scheve ogen** (24 dec): "zijn de ogen diagonaal door de pose of is dat uberhaupt zo, dat moeten we ook bedneken, ik denk dat uberhaupt wel humor is". Dus vast kenmerk, los van de pose, ook op de overworld. **Twee aan twee (Jordi, 24 dec):** "ja maar laten we 2 van de 4 dan de ogen de andere kant op schuin hebben". Rechteroog in beeld lager: zwart-wit en rood-geel. Linkeroog lager: blauw-roze en wit-zwart (keuze van Claude voor wit-zwart, als tegenhanger van zwart-wit). Gedaan in de fronts met `ogen.py` (alleen de oogpixels, 2 px verschil); versies van Gemini in `r1/<naam>_64_gemini.png`. Overworld: 1 px verschil, zelfde kant.
- **Backsprite zwart-wit** (24 dec): "de driehoek man wil ik straks ook een backsprite van, voor het geval we een dubbel battle met hem erin zetten". Alleen zwart-wit (piramide); Jordi over de twee worpen: "prima, wil beide backsprites wel proberen te maken". A = achterstevoren (draait zich om en gooit de bal over zijn schouder), B = laten vallen (alleen de arm beweegt). Prompts `rug/PROMPT_<achterstevoren|laten_vallen>.txt`, bijlagen `rug/bijlage_1_zwartwit_front.png` en `rug/bijlage_2_brendan.png` (originele Emerald-sprite); vakken in gamevolgorde (`sBackAnims_Hoenn`: 0, 1, 2, 0, 3). **Modellen binnen (24 dec, `rug/gemini_<naam>_r1.png`)**, omgezet met `rug/omzet.py` naar `rug/<naam>_64.png` (64×256, 7 kleuren uit het frontpalet); vel `rug/vel_r1.png`, gif `rug/worp_r1.gif`. B staat zuiver op het raster (8 beeldpixels); hoofd, neus en rug in alle vakken gelijkgemaakt. Bij A zijn de drie voorvakken grover getekend (12 beeldpixels, dus 42 px per vak) en in vak 3 en 4 is het lijf 3 en 2 px verschoven naar een vaste plek. **Allebei, om en om** (Jordi: "ik vind ze allebei wel goed, kan je ze ook laten alternaten?"). De game laat een trainer een keer per gevecht werpen (`BtlController_HandleIntroTrainerBallThrow`, animatie 1), dus wisselen gaat per gevecht: teller of kans in de code. Alles op een vel met een gedeeld stilstaand beeld: `rug/samen_64.png` (64×448; `rug/samen.py`), gif `rug/worp_om_en_om.gif`. **Rug af:** A blijft zoals hij is (Jordi: "nee dat grover getekend valt me niet op"); `rug/PROMPT_achterstevoren_r2.txt` is niet nodig. B heeft in de code nog een val van de bal nodig in plaats van de boog. Als bondgenoot valt hij onder de regel "werpbewegingen alleen voor protagonisten en bondgenoten"; recept: `../protagonist/SPEC.md`.
- "de overdreven grote hoofden, kostuums en lange neuzen zou ik wel over willen nemen", "niet volledig overnemen".

## Hoofden (voorstel van Claude; fronts door Jordi goedgekeurd)
| Kleur | Hoofd |
|---|---|
| zwart-wit | piramide |
| wit-zwart | kubus |
| blauw-roze | bol |
| rood-geel | cilinder |

Ook van Claude: ringen op het pak maar niet op het hoofd, pose op één been, handen en voeten effen, twee ronde ooggaten.

## Rondes
- **r1 zwart-wit: goed (Jordi, 24 dec):** "dit werkt imo goed, rare pose, duidelijke angine de poitrine inspiratie maar ook zeker niet hetzelfde". Prompt `PROMPT_front_r1.txt`, bijlage `bijlage_front.png` (Pokémaniac uit Emerald), model `r1/gemini_zwartwit.png`, 64×64 met 7 kleuren `r1/zwartwit_64.png` (`front.py`, zuiver raster van 16), vel naast Emerald en kleurproef `r1/vel_r1.png` (`vel_r1.py`). Ringen werken, vierkantjes zijn niet nodig.
- **Andere drie (Jordi, 24 dec):** "nu nog 3 andere met iets andere poses en andere hoofden, zullen we deze als basis gebruiken voor de volgende prompts?" Zelfde prompt met ander hoofd, neus, kleur en pose: `PROMPT_front_witzwart.txt`, `_blauwroze.txt`, `_roodgeel.txt`; Jordi over alle drie: "uitstekend". Poses en neusvormen van Claude.
- **Alle vier de fronts af (24 dec):** `af/<zwartwit|witzwart|blauwroze|roodgeel>_front.png` (64×64, 7-10 kleuren, zuiver raster), vel `af/vel_fronts.png`. Niet meer wijzigen.
- **Overworld r1:** eerst zwart-wit als proef, mal = originele Emerald-overworld Man 1 (Jordi: "doe een originele overworld sprite uit emerald, niet de hiker voor nu"; `PROMPT_overworld_zwartwit.txt`, bijlagen `bijlage_1_emerald_overworld.png` en `bijlage_2_zwartwit_front.png`), wacht op Gemini-model van Jordi. Daarna de andere drie en loopframes.
- **Overworld r1, Jordi:** "te groot en te frontaal denk ik?", "maar lastig te zeggen doord e vorm". Gemeten (`ow/vel.py`, vel `ow/vel_r1.png`): 24 px hoog tegen 19-20 bij Emerald; hoofd 12 rijen (goed), lijf 12 in plaats van 8. Frontaal door de vlakke driehoek met rechte onderrand.
- **Overworld r2:** `PROMPT_overworld_zwartwit_r2.txt` (lijf van Man 1 vastgezet, twee vlakken, onderrand als ondiepe V, minder ringen), model binnen (24 dec): 21 px hoog, 14 breed, vel `ow/vel_r2.png`. A = Gemini, B = oog 1 px lager (`ow/r2_b.png`). **B gekozen** (Jordi: "als jij zegt dat die goed is en past dan vind ik dat ook [...] kloppen de voeten en hoe die loopt? want die zijn wel een beetje smal he"). Voeten waren te smal (8 px tegen 10 bij Emerald, opzij 4 tegen 6): `ow/loop.py` zet de beenvorm en de zes pasjes van Man 1 onder het lijf. **Af:** `af/zwartwit_overworld.png` (144×32, 9 frames), vel `ow/vel_loop.png`, gif `ow/loop.gif`. Nog niet in de emulator getest.
- **Overworld andere drie:** `PROMPT_overworld_<witzwart|blauwroze|roodgeel>.txt`, bijlagen `bijlage_1_emerald_overworld.png` en `bijlage_2_<naam>_front.png`. Modellen binnen (24 dec, `ow/gemini_<naam>_r1.png`) en omgezet met `ow/bouw3.py`: hoofd van het model, lijf en pasjes van de zwart-witte (dus alle vier hetzelfde lijf in eigen kleuren), 20-21 px hoog. De cilinder was 26 px; vijf rijen eruit. Af: `af/<naam>_overworld.png`; vel `ow/vel_vier.png`, gif `ow/loop_vier.gif`. **Goedgekeurd** (Jordi, 24 dec: "overworlds akkoord"); nog niet in de emulator getest.
- Nog niets in de ROM.

## In de game (25 dec, Jordi: "zet maar erin")
- Klasse `TRAINER_CLASS_BLEB_FLORP` ("BLEB FLORP"), trainers `TRAINER_KLUNP`, `TRAINER_FLOYL`, `TRAINER_SLUNK`, `TRAINER_OOUMP` (nummers 2-5, oude Aqua-grunts), foto's `TRAINER_PIC_*`, overworlds `OBJ_EVENT_GFX_*`. Sprites opnieuw zetten: `python3 docs/concept/sprites/dada_team/in_rom.py`.
- Klunp als bondgenoot: `PARTNER_KLUNP`. Worpen om en om per gevecht (laten vallen, achterstevoren; na opnieuw opstarten begint hij met laten vallen). De bal komt uit zijn hand, hij blijft staan tot de bal los is. Code: `KlunpWorp` in `src/battle_controllers.c`, `SpriteCB_KlunpBalValt` in `src/pokeball.c`. Opname: `rug/in_gevecht.gif`.
- Een tweede Klunp op de testkaart (29, 16) vecht op zijn eigen nummer (`FLAG_KLUNP_EIGEN_THEMA`).
- Ze staan nu alleen op de testkaart (`warp MAP_TEST_MAP, 31, 18`), steeds opnieuw te bevechten; daarna kan Klunp meevechten tegen Floyl en Slunk. **Nog niet in de wereld:** plekken zijn aan Jordi.
- Muziek: Battle! Bleb Florp voor iedereen; Klunp krijgt zijn eigen nummer met `FLAG_KLUNP_EIGEN_THEMA`. Teksten op de testkaart zijn placeholders.

## Pokémon van het team (Jordi, 25 dec)
Jordi, letterlijk: "elgyem en beheeyem wel, alle mr mimes en familie, capykart, beide baltoy lijnen, sigilyph, blobble, guarangle sowieso wel". Over het eerdere voorstel van Claude (Unown, Probopass, Porygon2, Smeargle enz., op vorm en kleur gekozen): "hier hebben we totaal een andere visie in"; vervallen, niet opnieuw voorstellen.

**De groep:** Elgyem, Beheeyem; Mime Jr., Mr. Mime (gewoon, Galar en regional), Mr. Rime, Mr. Prime; Capykart; Baltoy en Claydol (gewoon en regional); Sigilyph; Blobble; Guarangle.

Verdeling van Claude, akkoord van Jordi (26 dec: "Verdeling is goed", "maar dat wordt later nog meer"): een basis, geen eindstand.
| Wie | Team |
|---|---|
| Klunp | Sigilyph, Beheeyem, Claydol (regional), Guarangle |
| Klunp als bondgenoot | Guarangle, Sigilyph, Claydol (regional) |
| Floyl | Sigilyph, Claydol, Mr. Mime |
| Slunk | Elgyem, Blobble, Mr. Rime |
| Ooump | Beheeyem, Capykart, Mr. Prime |

## Teams voor de battle sim (27 dec, voorstel van Claude, wacht op Jordi)
Jordi: "verder mogen ze allemaal 6 pokemon krijgen, voor de battle sim is iedereen hetzelfde level trouwens". Nog niet in de sim en niet in de game. De goedgekeurde basis per lid blijft erin; alle 16 soorten en vormen uit zijn groep komen voor. Gecontroleerd op moves, abilities en items.

### KLUNP
| Pokémon | Item | Ability | Moves |
|---|---|---|---|
| Beheeyem | Cosmic Plate | Dimensional Warp | Abduction, Laser Beam, Dark Pulse, Wormhole |
| Sigilyph | Life Orb | Magic Guard | Wormhole, Air Slash, Heat Wave, Hypnosis |
| Claydol Regional | Leftovers | Solid Rock | Petrify, Extrasensory, Earth Power, Recover |
| Guarangle | Sitrus Berry | Caffeine Kick | Decoy Drop, Shadow Claw, Sucker Punch, Swords Dance |
| Mr Rime | Never Melt Ice | Ice Body | Frosty Tap Dance, Psychic, Focus Blast, Slack Off |
| Capykart | Silk Scarf | Full Throttle | Pole Position, Extreme Speed, High Horsepower, Iron Head |

### FLOYL
| Pokémon | Item | Ability | Moves |
|---|---|---|---|
| Sigilyph | Leftovers | Wonder Skin | Cosmic Power, Stored Power, Wormhole, Recover |
| Claydol | Soft Sand | Well Baked Body | Earth Power, Laser Beam, Stealth Rock, Explosion |
| Mr Mime | Light Clay | Filter | Reflect, Light Screen, Psychic, Moonblast |
| Baltoy | Eviolite | Magic Bounce | Earth Power, Laser Beam, Rapid Spin, Toxic |
| Mime Jr | Focus Sash | Technician | Fake Out, Teeter Dance, Encore, Healing Wish |
| Guarangle | Rocky Helmet | Caffeine Kick | Leech Seed, Strength Sap, Shadow Claw, Protect |

### SLUNK
| Pokémon | Item | Ability | Moves |
|---|---|---|---|
| Elgyem | Eviolite | Dimensional Warp | Pulsar, Dark Pulse, Ice Beam, Nasty Plot |
| Blobble | Leftovers | Unaware | Scald, Body Press, Yawn, Slack Off |
| Mr Rime | Life Orb | Tangled Feet | Frosty Tap Dance, Psychic, Thunderbolt, Hypnosis |
| Mr Mime Galar | Focus Sash | Screen Cleaner | Fake Out, Freeze Dry, Psychic, Encore |
| Baltoy Regional | Weakness Policy | Solid Rock | Power Gem, Psychic, Earth Power, Explosion |
| Claydol | Sitrus Berry | Magic Bounce | Earth Power, Laser Beam, Ice Beam, Recover |

### OOUMP
| Pokémon | Item | Ability | Moves |
|---|---|---|---|
| Beheeyem | Power Herb | Dimensional Warp | Meteor Beam, Abduction, Signal Beam, Pulsar |
| Capykart | Life Orb | Full Throttle | Pole Position, Double Edge, Wood Hammer, Super Fang |
| Mr Prime | Expert Belt | Filter | Bartitsu, Zen Headbutt, Sucker Punch, Swords Dance |
| Mr Mime Regional | Black Belt | Technician | Mach Punch, Drain Punch, Dim Mak, Knock Off |
| Claydol Regional | Leftovers | Magic Bounce | Petrify, Psychic, Stealth Rock, Recover |
| Blobble | Sitrus Berry | Oblivious | Belly Drum, Super Splash, Earthquake, Aqua Jet |
