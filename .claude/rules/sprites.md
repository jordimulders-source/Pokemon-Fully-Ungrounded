---
paths:
  - "docs/concept/sprites/**"
  - "graphics/pokemon/**"
  - "graphics/trainers/**"
  - "graphics/object_events/**"
  - "docs/lessen/SPRITE*.md"
  - "docs/lessen/ICOON_WERKWIJZE.md"
  - "docs/lessen/OVERWORLD_WERKWIJZE.md"
  - "docs/lessen/GEMINI.md"
---
# Vaste regels: Sprites, iconen, overworlds, ontwerp van Pokémon

Letterlijk uit Jordi's afspraken; geef ze mee aan agents die aan dit onderwerp werken. Stand: `docs/stand/`.

- **SPRITES: lees eerst `docs/lessen/SPRITE_KERN.md` (één pagina, alle lessen samengevat) en geef dat bestand aan elke sprite-agent mee.** De andere spritebestanden zijn naslag. "Pokémon designen is geen cirkels en driehoeken werk."
- **BELANGRIJKSTE SPRITEREGEL (Jordi, 6 nov): een model van Jordi namaken = alleen twee eisen:** (1) heel accuraat op het origineel (niets toevoegen/weglaten/herinterpreteren), (2) een Gen 3-sprite volgens al onze eisen. Keurders toetsen alleen die twee. Zie bovenaan `docs/lessen/SPRITE_KERN.md`. **Zegt Jordi dat hij een model (van Gemini) heeft om na te maken: volg `docs/lessen/SPRITE_WERKWIJZE.md` → "Gemini-model namaken".**
- **Model = overnemen, nooit hertekenen (Jordi, 15 nov: "moet ik dat in elk gesprek opnieuw aangeven?"):** de sprite is de verkleining van het model zelf, alleen technisch opgeschoond; staat bovenaan SPRITE_KERN en moet letterlijk in elke makeropdracht.
- **Werkwijze is verplicht, Coathief is het voorbeeld (Jordi, 2 nov: "zorg er voor dat alle volgende sessies dit wel doen").** Claude bouwt zelf géén silhouetten uit buizen/collages van bestaande sprites en kleurt nooit per script; silhouet (als één geheel, van een echte bron) en kleur (met de hand, na een Game Freak-studie) maakt **één maker-agent**; Claude coördineert, vergelijkt elke ronde zelf met de bronfoto's en een keurder vóór Jordi. Geen stopregel na 2 rondes: met de poedelmot-methode zijn meer rondes nodig en is het resultaat uitstekend (Jordi, 10 nov: "die twee rondes misgaan mag je weghalen, want de poedelmot methode heeft bewezen dat er meer rondes nodig zijn, maar het resultaat dan uitstekend is"). **Ontwerp uit Gemini** (Jordi, 7 nov): dan gelden de aangepaste regels in `docs/lessen/GEMINI.md` (Jordi's Gemini-keuze is het bevroren ontwerp, de sprite is een trouwe vertaling, kwantiseren als onderlaag mag).
- **"Rustig" = verknald (Jordi, 27 nov: "nieuwe regel, als je iets 'rustig' vindt is dat een ander woord voor hertekend naar pixelblur en dus compleet verknald"):** nooit iets rustiger/egaler/opgeschoond maken of vragen, ook niet in een makeropdracht; drukte oplossen = per pixel tegen het model meten.
- **Iconen: één methodiek, verplicht (Jordi, 16 dec: "Zorg dat alle gesprekken hierna deze instructies volgen").** Enige bron: `docs/lessen/ICOON_WERKWIJZE.md` (bron per soort, gezichtstabel voor ogen/mond uit het model, stappen, opdracht om te plakken in §9). Zelf tekenen en gezichten opbouwen zijn verboden ("dat moet echt verboden worden"); elke nieuwe correctie van Jordi meteen in §0, vóór de reparatie. Alle oudere icoonbestanden zijn naslag.
- **Iconen: effen vlakken zijn nooit goed (Jordi, 17 dec: "maak als een van de belangrijkste regels dat effen vlakken gewoon nooit goed zijn").** Elk deel houdt licht, schaduw en binnenlijnen. Een icoon met een effen vlak gaat niet naar de keurder of naar Jordi (bovenaan `ICOON_WERKWIJZE.md`, §0 nr. 38).
- **Volgorde sprites (Jordi, 5 nov):** "frame 2, rugsprite, icoon, shiny, naam en data allemaal later, ook in het vervolg, we bouwen eerst designs met sprites". Per nieuwe Pokémon eerst alleen ontwerp + frontsprite tot af; de rest pas in een latere, aparte fase voor alle soorten samen.
- **Overige graphics zijn minder belangrijk dan frontsprite 1 (Jordi, 27 nov: "ik vind alle extra designs allemaal net wat minder belangrijk dan de frontsprite 1, dus lichte afwijkingen zijn geen ramp"):** rug, frame 2, icoon, overworld en shiny: lichte afwijkingen van het model mogen; weinig rondes. Proefserie in `docs/concept/sprites/graphics_proef/`.
- **Pokémon ontwerpen (Jordi, 23 okt):** elk ontwerp van een nieuwe Pokémon (fakemon, regional form, sprite) gebeurt met de Dragonfly Cave-gidsen in het achterhoofd: `docs/lessen/FAKEMON_DESIGN.md`, `docs/lessen/SPRITING.md` en de bronnen in `docs/lessen/bronnen/` (*Making Fake Pokémon* en *Spriting Guide*). Geef ze aan elke ontwerp- of sprite-agent mee. Maatstaf: **Cuyby** (ronde 3) is een geslaagde fakemon; referenties in `docs/concept/ontwerp/referenties/`. **Volg de vaste werkwijze bovenaan FAKEMON_DESIGN.md** (ontwerp → silhouet op echt skelet → sprite + checklist → onafhankelijke keuring vóór Jordi → alleen benoemde reparaties; doel ≤ ±5 rondes).
- **Prompts alleen in de app (Jordi, 30 dec: "voortaan allemaal alleen in de app"):** elke Gemini-prompt voor Jordi als taak in de Gemini-balie zetten (hieronder) en in de repo bewaren, niet in de chat; daar alleen de naam van de taak noemen. Hij pakt ze op wanneer hij wil. Rugprompts staan in de werkbank (Jordi, 18 dec: "zet de prompts in de werkbank, niet hier"). Vervangt de regel van 27 nov (altijd in de chat).
- **Kleurvarianten zijn skins** (Jordi, 15 okt): herkenbaar anders, passend bij de soort, hoe zeldzamer hoe opvallender. Nooit een variant die nauwelijks van normaal verschilt; geen vloekende kleuren tenzij het een grap is. Recepten en filosofie: `tools/grounded/variants/AGENT_BRIEF.md`.

## Gemini-balie (telefoon)
- https://claude.ai/artifact/2fp12DkoNtVRCY8qo4WUTj: Jordi's werkplek voor al het Gemini-werk (89 frame 2's, open trainerprompts, zelf taken toevoegen). Nieuwe Gemini-prompts alleen daar als taak klaarzetten; zegt hij "verwerk de Gemini-balie": volg `tools/grounded/gemini_app/README.md`.
