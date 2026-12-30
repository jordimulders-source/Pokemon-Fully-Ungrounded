# Kabouter (nieuwe trainerklasse)
**Jordi, letterlijk (23 dec):** "Ik wil graag een kabouter trainer class. Deze hebben altijd iemand uit de gnomini lijn"

**In de code:** `TRAINER_CLASS_GNOME`, in de game "GNOME" (Engelse naam en prijzengeld 10 van Claude). In een `.party`-bestand: `Class: Gnome`. Nog geen trainers met deze klasse, nog geen front of overworld.

**Teamregel:** altijd minstens één Gnomini, Gnomad of Gnometrotter (Rock/Ice/Grass). `python3 tools/grounded/klasse_check.py` controleert alle `.party`-bestanden; draaien na elke nieuwe kabouter.

**Voorstellen uiterlijk (Claude, 23 dec; beantwoord, zie onder):**
1. Echt kabouter: piepklein oud mannetje met baard en puntmuts, zelfde wereld als de Gnomini-lijn.
2. Mens die zich als tuinkabouter kleedt: grote volwassen man, te kleine puntmuts, doodserieus.
3. Wandelaar die met de Gnomini-lijn meeloopt: puntmuts, wandelstok, versleten schoenen.

**Jordi, letterlijk (23 dec):** "Eerder Leprechaun, of is dat iets anders. Ik wil een beetje een hybride. Dus wel een volwassen man, maar een kleine die als een kabouter verkleed is en een beetje stereotype kabouter idee als humor"

**Front r1 (23 dec), Jordi: "Klopt deze sprite?"** Model `r1/gemini_front.jpg`: raster exact 64x64 (cel 16), 48 breed, 59 hoog (gevraagd 50-54; zonder muts wel een stuk kleiner dan de anderen). `front_r1.py` maakt drie versies, vorm 1:1 (`r1/vel.png`): A = zwart en donkerblauw apart, stoppels in huidkleur; B = stoppels eigen kleur, zwart en donkerblauw samen; C = als B, baardtouwtje als lijn van 1 pixel. Het touwtje is in het model dunner dan 1 pixel en valt in A en B grotendeels weg. Wit gat onder de arm is doorzichtig gemaakt.
Meting tegen Emerald: hoogte, contrast en helderheid erbinnen; verzadiging (53, Emerald tot 44), donkere pixels (26%, tot 21) en donkere rand (85%, tot 80) erboven, losse pixels eronder (2,7%, vanaf 4,4).

**Stijl, Jordi (23 dec): "Klopt de stijl ook goed? Belijning en vormen".** Gemeten tegen 22 Emerald-fronts: rechte randstukken, gekleurde rand aan de lichtkant en donkere binnenlijnen vallen binnen Emerald. In B en C was de zwarte schaduwrand donkerblauw geworden; daarom versie D (zwart, donkerblauw en stoppels alle drie apart; mutsrand en donker haar delen een kleur). Zwakker volgens Claude: gladde muts met weinig plooien en een gezicht met meer schaduwvlakken dan Emerald (`r1/stijl.png`).

**Jordi, letterlijk (23 dec), over r1:** "Nee we maken een nieuwe sprite, met een knapzak ook. De ruin maniac is geen goed model, doe een andere". R1 (A t/m D) vervalt.

**Jordi, letterlijk (23 dec), over r2** (`r2/gemini_front.jpg`): "Hij is saai, geen karakter, ook niet echt een kabouter". R2 vervalt. Daarna, letterlijk: "Echt een man in een outfit", "Maar dan jiet grappig", "Het moet echt een comic relief trainer zijn".

**Stand (30 dec): front af.** Jordi: "ja kabouter is imo goed". `af/kabouter.png` = r4 versie A met de ogen uit zijn Gemini-model r5; precies 12 pixels anders, allemaal in de ogen (`front_r5.py`). Overworld nog maken; nog niet in de ROM.
