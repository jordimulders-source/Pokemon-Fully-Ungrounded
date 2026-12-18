# Plan overige graphics (27 nov, Jordi akkoord: "begin maar met je plan")

Doel (Jordi): "zo efficient mogelijk zo goed mogelijk alle andere graphics van de nieuwe designs maken". Lat: "alle extra designs allemaal net wat minder belangrijk dan de frontsprite 1, dus lichte afwijkingen zijn geen ramp".

1. Proefserie Gumfish / Sunperor / Hexpress (rug af als kandidaat; frame 2 Sunperor via Gemini).
2. Inventaris alle soorten (`INVENTARIS.md`): bouw, frame 2-categorie (G = Gemini, S = script).
3. Frame 2 per script (categorie S) door Claude/agents; categorie G in de Gemini-pakketten.
4. Iconen: algemeen bouwscript (`icoon/`), test op Gumfish en Sunperor, daarna batches.
5. Shiny's per lijn op vellen (skins-regel), Jordi keurt per vel.
6. Gemini-pakketten per batch van 8 (`pakketten/batch_NN/`): 8×-bijlagen + rug- en frame 2-prompts; Jordi plakt, Claude neemt over (`gereedschap/natief.py` → paletomzetting → benoemde reparaties).
Overworld: pas na rug (prompt heeft front + rug nodig); voor welke soorten is nog open.

## Stand frame 2 per script (27 nov)
- Af als kandidaat: 35 soorten in `frame2/batch_a/` en `frame2/batch_b/` + Gumfish/Hexpress (`frame2/`).
- Zwak per script: Cryomet, Spoetnik, satelliet, ruimtestation (zwakst), Purrpillar, guaraná 1, Swablu, Pincurchin, DJ Rotom.
- Eigenlijk Gemini (lokale pose): Muk regional, Shuppetto; eventueel ruimtestation. Prompts toevoegen aan de pakketten als Jordi dat wil.

- Jordi (27 nov): "Je kan gifs gaan maken voor designs waarbij dat goed past. Maar weet dat Gemini heel goed is in frame 2 maken dus dat wordt het issue niet" → zwakke script-soorten (+ Muk, Shuppetto) krijgen een Gemini frame 2-prompt in de pakketten.

- Batch E (18 dec): de 8 soorten van na 27 nov (Tillegs, Harvestilt, Stellet, Supernyx, Singulord, Pumakay, Yakuray, Mamallpa) per script in `frame2/batch_e/`; Pumakay is twijfel (alleen staarten). Alle script-soorten hebben nu een frame 2. **Goedgekeurd (Jordi, 18 dec: "alle 7 goedgekeurd", één gif per animatiesoort = hele batch): batch A–E af**, ook de eerder zwakke; hun Gemini frame 2-prompts in de pakketten zijn niet meer nodig. Open: 54 G-soorten (Soulibri was al af; Sunperor goedgekeurd; Picapau, Gnomini, Gnomad, Pecklith, Terroraxe per script in batch E, 18 dec). Bewegingen voor de Gemini frame 2-prompts (Jordi, 18 dec: "Picapau kan je laten springen, gnomini en gnomad op en neer laten waggelen. Terroraxe lijn ook een soort sprong. De rest eens dat die vetter kunnen"; "Met Gemini, dus die komen nog"): Picapau springt; Gnomini en Gnomad waggelen op en neer; Pecklith en Terroraxe een soort sprong. **Gemini batch 01 (18 dec): 7 goedgekeurd** (Palpaca, Llamauler, Cholucha, Bandolingo, Coathief, Nocticue, Moonkey; in `frame2/af/`, omzetting `frame2/gemini/batch_01/` met `rooster64.py` + `omzet.py`). Vigiloot opnieuw (Jordi: "Nu zijn de klauwen geen koevoeten meer en blijft de staande pose toch hetzelfde. Dit vind ik niks"). Gemini batch 02 (18 dec): Hummlet, Picaraio, Lanymph, Chiselcub, Mosaguar goedgekeurd (in `frame2/af/`); Picaraio met `ANIM_V_SLIDE_WOBBLE` (Jordi: "Picaraio mag meer golven zoals vliegende pokemon doen"; "die eerste het beste"). Gemini batch 03 (18 dec, nieuwe prompts met beweging door het hele lijf): Kiskiddo, Princadee, Vigiloot goedgekeurd; bij Princadee oog en stuk boven het oog uit frame 1 teruggezet (`batch_03/oog_princadee.py`). Gemini batch 04 (18 dec): Pitaling, Pitaleap, Pitarex, Gnometrotter (Ice, Grass, Rock) goedgekeurd. Gemini batch 05 (18 dec, nieuwe prompts): Impyre (`ANIM_V_JUMPS_SMALL`) en Blasphlamous (`ANIM_V_SLIDE_SLOW`) goedgekeurd. Gemini batch 06 (18 dec): Capybarrel, Hornlet, Impalar, Kudoro, Yetitowel, Stinkling, Hoatoxin, Skinguin goedgekeurd; Capybarrel, Hornlet, Impalar en Kudoro later eventueel meer beweging (Jordi: "Kunnen altijd nog in de toekomst aangepast worden"). Gemini batch 07 (18 dec, Jordi: "Bijgevoegde afbeeldingen zijn goed"): Ludicolo (gaucho), Bibuilder, Alphyena, Silicobra (regional), Krickestro, Salticonda, Poliwhirl (regional), Poliwrath (regional) in `frame2/af/`; Harpiary niet, want Jordi vraagt een nieuwe prompt ("spreidt beide vleugels. De linker was niet goed duidelijk in de Gemini optie"). Poliwag (regional) per script in batch E (Jordi: "Poliwag kan je zelf doen, op en neer laten bewegen"; lijf zakt 2 px, `ANIM_V_SQUISH_AND_BOUNCE`). Nieuwe prompts naar Jordi's woorden voor Abra, Kadabra, Alakazam, Rufflet (regionals), Harpiary, de drie Oricorio's, Lombre, Mr. Mime, Mr. Prime, Jynx, Hitmonchan, Kunturay. Kunturay "zelf ook een beetje waggelen, zoals andere legendary birds": animatie kiezen zodra frame 2 er is. Open: 14.

## Overworld
- Jordi, 27 nov: "Voor overworld sprite moet je sowieso de legendaries en de ghost tempel. Rayquaza is vgm ook groter dan een normale sprite dus dat mag je met deze ook doen. De tempel mag zelfs zeer groot, dat men erin zou trappen alsof het een echte poort is naar een gebouw".
- Jordi: "We gaan toch geen following pokemon doen" → overworldsprites alleen voor wat in de wereld staat (legendaries, tempel, eventuele andere statics); niet voor alle soorten. Rayquaza-OW is 64×64 (gewoon 32×32).

## Iconen (27 nov)
- Jordi: "ik heb ondertussen een ander gesprek gestart voor de iconen, dit is het punt waar ik me het meest zorgen om maak". Iconen lopen in die sessie; deze sessie maakt geen iconen meer. Stand bij overdracht: Gumfish af (`icoon_af/`), Sunperor geparkeerd (r3/r4 en Gemini-pogingen mislukt), recept per bouw in `rug_icoon_studie/per_bouw/`.

## Werkwijze ruggen per batch (28 nov, na batch 01)
- Jordi: "ik heb nu al voldoende geprobeerd om te weten dat het elke keer hit or miss gaat zijn". Batch 01: 5/8 in één keer, 1 bij de tweede, 2 na 3–5 pogingen nog niet.
- Per batch: elke prompt 2× draaien, alles in één keer sturen; Claude kiest de beste per soort en controleert per onderdeel (kop, gezicht/mond/neus, staart, attributen) tegen de front; Jordi ziet één vel. Twee keer mis → lijst "lastig", aan het eind samen beslissen.
- Lijst lastig: Cholucha (gezicht/vlechten), Nocticue (v5 ook mis: gezicht weg, kopvorm).
