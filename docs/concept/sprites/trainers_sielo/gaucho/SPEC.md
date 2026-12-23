# Gaucho (nieuwe trainerklasse)
**Jordi, letterlijk (23 dec):** "Ik wil een nieuwe trainer. Een gaucho" · op de vijf voorstellen van Claude: "Niet overdrijven met alle accessoires. Ik wil 3 zonder kalebas"

Gekozen voorstel 3 (de oude baas): gedrongen opa met een witte baard, een baret en een poncho tot over zijn knieën, nonchalant een Poké Ball in zijn hand; hij kijkt alsof je zijn pauze verstoort. Geen kalebas. Kleuren (dieprode poncho met één zwarte band, zwarte baret) zijn van Claude.

**Ronde 1 (`r1/gemini_front.jpg`), Jordi:** "Is dit echt een gaucho? Ik vind het niet heel kenmerkend". Oorzaak (Claude): baret en dichte poncho kwamen uit Claudes voorstel; de poncho bedekt juist het silhouet (hoed, wijde bombacha).

**Ronde 2, Jordi:** "Ik wil veel meer een kenmerkende look, maar dan wel een oudere man".

**Front r2, Jordi:** "Design ok, maar hoe is de sprite?" Model `r2/gemini_front.jpg` staat zuiver op 64x64 (cel 16), figuur 41 breed en 60 hoog. Omgezet met `front_r2.py` naar 15 kleuren, vorm 1:1: `r2/uit/front.png`, vel `r2/vel.png`. Zwakste punt volgens Claude: de Poké Ball (witte helft maar een paar pixels) en de hand eronder.

**Stijlmeting (`stijl_check.py`, tegen Emerald p10-p90):** hoogte 60, contrast 76 (60-77), verzadiging en vlakverdeling binnen Emerald. Erbuiten: rand donker 95% (42-80; Emerald kleurt de rand aan de lichtkant), donkere pixels 37% (9-21, hoed + laarzen + rand), losse pixels 2,8% (4,4-9,1). Varianten B (gekleurde rand) en C (rand + Emerald-kleuren) gemaakt (`kleur_bc.py`, `r2/vel_abc.png`); C valt op rand, donker en contrast binnen Emerald.

**Jordi:** "Ik vind hem behoorlijk uit de toon vallen qua stijl idd" · "Misschien nieuwe prompt met die veteran als bijlage" · "Ik vind namelijk ook de vorm niet in de stijl" · "Rechte lijnen enso". Kleuren lossen de vorm niet op.

**Front r3, Jordi (23 dec): "Qua stijl en ontwerp vind ik deze subliem. Maar past die in de game".** Model `r3/gemini_front.jpg`: raster exact 64x64 (cel 32), 59 hoog, 39 breed. `front_r3.py` maakt vier kleurverdelingen (`r3/vel.png`); D is het trouwst (drie poncho-roden, eigen balrood, zandkleur van het model; alleen huidlicht en huidmidden samen). Stijlmeting binnen Emerald, op donkere pixels na (hoed, laarzen).

**In een echt gevecht getest** (tijdelijk op de plek van de Gentleman): `r3/gevecht.png`, kleuren en maat kloppen.

**Kleuren, Jordi (23 dec): "Ik vind c het beste".** Gekozen: `r3/uit/front_c.png` (het gevechtsbeeld hierboven toont nog D).

**Stand:** front C klaar, nog niet in de ROM; overworldprompt klaar (`PROMPTS.md`, Hiker als mal), wacht op het overworldmodel van Jordi. Daarna nieuwe trainerklasse in de code. Daarna: omzetten, nieuwe trainerklasse in de code, front + overworld in de ROM.

## Overworld r3 (23 dec)
Model van Jordi: `r3/gemini_overworld.jpg` (cel 26, 14x21, zelfde maat als de Hiker). Jordi: "Hoed is een beetje afgekapt in allemaal he", "Nee de onderkant", "De bovenkant is juist gord". Dus de bovenkant niet wijzigen. `ow_r3.py` maakt vier versies van de onderkant (`r3/hoed.png`): A = model, B = onderste randrij donker, C = donkere rij onder de rand over de bovenste gezichtsrij, D = die rij erbij met de hoed 1 rij omhoog. Wacht op Jordi's keuze; daarna loopframes en in de ROM.

**Onderrand hoed, Jordi (23 dec): "C maar de onderste rand moet niet zo breed. Kijk naar de andere sprites".** Gemeten: de donkere rij onder de hoed is 8 breed bij Hiker en Fisherman, 6 bij Gentleman en Camper; C was 10. Gebruikt: E = 8 breed, in het donkerblauw van de hoed (bij de anderen is die rij ook lichter dan de ogen; in zwart vielen de ogen weg). F = 6 breed staat ook op `r3/hoed.png`.

**In de ROM (23 dec):** `TRAINER_CLASS_GAUCHO` ("GAUCHO", prijzengeld 10), `TRAINER_PIC_GAUCHO` (front C), `OBJ_EVENT_GFX_GAUCHO` met eigen palettag. Getest met Octavio (Wijnvallei) tijdelijk als Gaucho: aanlopen, alle vier de richtingen, gevecht (`r3/in_game.png`, `r3/loopt_in_game.gif`). Geen klasse-intro.

**Octavio (Wijnvallei) is een Gaucho** (Jordi, 23 dec: "Ja, maak Octavio voorgoed een Gaucho"). Code `gau` in `sielo_regio.py`; team en teksten ongewijzigd.
