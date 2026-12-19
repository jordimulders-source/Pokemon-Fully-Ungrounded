# Cries van eigen soorten – lessen

Bron en voorbeeld: Gnome-lijn (18 dec), `docs/concept/cries/README.md` (alle rondes + Jordi letterlijk), script `tools/grounded/fu_cries.py` (`r4()`–`r6()` = de goedgekeurde aanpak).

## Welke soorten
- **Regional forms krijgen geen nieuwe cries, behalve de Dustly-lijn** (Dustly, Hauntflare, Gengas); Salticonda, Harpiary, Mr. Prime en DJ Rotom krijgen ook eigen cries (Jordi, 19 dec: "Ja eigen cries"), Jordi 19 dec: "helemaal goed, noteer dat regional forms geen nieuwe cries krijgen, behalve de dustly lijn, want dat zijn geen regional forms".

- **Cosmodome krijgt de langste cry van de game** (Jordi, 19 dec: "cosmodome krijgt de langste cry in de game", "hij moet langer dan cetitan"): langer dan Cetitan (4,01 s, langste stock-cry) en dan elke eigen cry (Cryomet 4,44 s); meet bij een nieuwe lange cry opnieuw.

## Kern (Jordi, 18 dec)
- **Het geluid van de inspiratie namaken, overdreven:** "wat pokemon doet is vaak een beetje geluiden namaken als de inspiratie. Bijvoorbeeld, meowscarada is een soort kat, dus heeft een soort overdreven miauwwwww, quaquaval heeft een aantal kwak achtige geluiden met wat gespetter". Eerst uitzoeken hoe het echte dier klinkt; de synthese (eigen klankbron per soort, r2-bouwstenen in `fu_cries_starters.py`) is goed: "De manier waarop je de geluiden genereert is goed".
- Type-effecten niet laten overheersen: Curiqui r2 klonk "bijna materiaal achtig hoe space-achtig", meer iets voor de Sputnot-lijn.

## Wat werkt (goedgekeurd)
- **Starters (18 dec, 6 rondes):** per soort een eigen klankbron die het echte dier overdreven nadoet (alpaca-hum, lama-lach, paardenhinnik voor de muriqui, wasbeer-gekwetter, nachtaap-hoots); typelaag erachter mag (Curiqui: space-laag + fonkeling vanaf het begin). Jordi's punten gingen vaak over lengte (Vigiloot, Curiqui, Cholucha "te vroeg afgekapt"): liever iets te lang dan te kort. Script: `fu_cries_starters.py` (`r3()`–`r6()`-functies).
- **Synth-motiefje, geen stem:** een kort melodietje per soort (Gnomini "bwo-HUP!" = laag-hoog hupje). Pulsgolf met pulsbreedte-modulatie, snelle toonbuiging bij de aanzet, lichte grom (AM ±30 Hz), octaaf eronder, twee iets ontstemde lagen; de "klinker" zit in het toonverloop, niet in formanten.
- **Helder filteren** (±3,5 kHz, `helder=True`); ±1,9 kHz was "te dof".
- **Evolutielijn:** zelfde motief, lager en met een extra stap per fase; fase 3 mag Jordi's woorden als ritme volgen ("hu-hu-hey-ho" als marsje).
- **Typelagen erachter, los van het ritme:** Rock = willekeurig gebrokkel + losse breuken (krak + lage rommel), niet op de tel (Jordi: "mag afwijken van het ritme"); Grass = korte ritselstootjes, zacht; Ice = getoonde krakjes + ijstinkels.
- Formaat: 8-bit mono 13379 Hz (zoals latere-gen-cries in de expansion).

## Wat niet werkt
- **Menselijke stem nabootsen** (klinkerformanten, ademruis): "echt mensen stemmen", ook als FM-creature-stem: "uncanny, nog steeds te menselijk".
- **Ruis als galm of ademlaag:** "teveel ruis klinkend". Galm = een paar korte echo's.
- **Bestaande cries knippen/stapelen:** "tja dit is gewoon makuhita", "nee stop met deze methode". Noemt Jordi een bestaande cry, dan is dat een richting, geen bron.

- **Eén generator voor een hele batch:** starters r1 (18 dec) gebruikten allemaal dezelfde pulsgolf-`tone()` met andere melodietjes. Jordi: "allemaal slecht. Het lijkt nu alsof je voor elke pokemon een soort muffled synth stem UHUHU sound gaat maken waardoor vrijwel elke cry hetzelfde klinkt". Wat bij de Gnome-lijn werkte is geen sjabloon: elke soort een eigen klankbron/klankkleur, niet alleen een ander motief.

- **Eén melodiesjabloon voor een batch:** batch 2 r1 (18 dec) had verschillende klankbronnen, maar zes van de acht volgden kort-kort-LANG omhoog. Jordi: "ze maken bijna allemaal dezelfde melodie?". Per soort ook een eigen ritme en toonverloop (één doorlopende kreet, dalend, eerst lang dan kort, ratel...); vergelijk de ritmes van de hele batch vóór je ze laat horen.

- **Holle sinus/driehoek met wiebel = bubbel:** Yakuray r2 (spookkoppen als theremin-toon + bellen) klonk "zwakjes", "meer als een soort van bubbel pokemon, niet als een enorme legendarische spookhydra". Groot/legendary = lage, vervormde, raspende bron die voorop staat; sissen en lagen ondergeschikt (meet het rms-verschil).
- **Schone sinus/FM-fluit = vogel:** Cuyby/Cuychu r2 (cavia-wheek als fluit) klonken "teveel als vogels". Zoogdier-piep: zaag met ruwe ondertoon, vaste nasale resonantie, haperingen (`piep_knaag()` in `fu_cries_batch2.py`).

- **Evoluties volgen de cry van de voorganger (Jordi, 19 dec):** evos r1 gingen alleen uit van de inspiratie. Jordi: "volgen ze ook het principe van dat ze uit een evolutie voortkomen? Ze hoeven niet allemaal hetzelfde te zijn, maar bijv Alphyena zou beetje het idee van Poochy -> mighty moeten volgen en krickestro zou zo tof zijn als we de delelewhoop orchestraal en groter en vetter maken". Meet ritme en toonverloop van de voorganger (`sound/direct_sound_samples/cries/<soort>.wav`, toonhoogte per 30 ms) en bouw dat motief na met eigen klanken, groter; niet knippen.

- **Remix van de voorganger = de echte cry als basis (Jordi, 19 dec):** bij evoluties van bestaande soorten vroeg Jordi zelf om remixen: "Pak het geluid erbij van Kricketune en remix die echt orchestraal". Dit is de uitzondering op "niet knippen" (die gold voor de stem van nieuwe soorten, Gnome-lijn). Gereedschap in `fu_cries_evos3.py`: `laad()` (naar 13379 Hz), `rek()` (phase vocoder), `tape()`, `toon()`, `melodie()` (gemeten lijn) en `volume()`, zodat orkest/koper/grom precies de voorganger volgen. Alleen motief volgen met eigen klanken (evos r2) was niet genoeg.

- **Phase vocoder: synthese-hop < venster** (evos r4, 19 dec): `rek()` met factor 5 en hop 128 bij venster 512 liet gaatjes tussen de frames ("heel laag geratel", Jordi over Ledinaut). `rek()` verkleint de hop nu zelf; controleer bij sterk rekken altijd het volumeverloop op een regelmatig aan/uit-patroon.
- **Orkest: het origineel eronder overstemt het** (Krickestro r3/r4: "ik hoor nog steeds geen blazers en strijkers"). Werkte beter (r5, nog niet beoordeeld): de noten van de voorganger meten en ze met de instrumenten zelf naspelen, zonder het origineel; elke noot een eigen streek/aanblaas, koper met een filter dat opengaat met de aanblaas.

- **Maat van de cry past bij de rol:** Cuyby r3 was "wat té voor een early route knaagdier". Vroege, kleine soorten: kort, klein toonbereik, weinig ruwheid; groots/ruw pas bij evoluties en legendaries.

## Werkwijze
- **`reso()` (Chamberlin-filter in `fu_cries_starters.py`) ontploft bij hoge frequentie + lage q** (bijv. 4,5 kHz bij q 1,5): na normaliseren blijft er bijna stilte over. Gebruik `reso_stabiel()` boven ±3 kHz; controleer elke cry op een piek die het hele bestand domineert (energie in 20 ms).
- **Bitcrush (sample-and-hold) vouwt over het hele spectrum:** legendaries r1 (Regi-bliepjes) werd volle-band-gruis op het spectrogram; crush ≤ 4 en daarna lowpass ±3,5 kHz. Ook boventonen boven 6,7 kHz (Nyquist bij 13379 Hz) vouwen terug: let op `bel()` (2,76× boventoon).
- **"Lijkt op Pokémon X" = meet de echte cry van X** (19 dec): Picapau/Picaraio r2–r3 bouwde ik op de anime-stem uit het geheugen; Jordi: "ben je maar wat aan het doen [...] of ben je het echt aan het baseren op de chu's?", "ja dat was het hele idee". De game-cries staan in `sound/direct_sound_samples/cries/<naam>.wav`: meet de sterkste toon per 20 ms (harmonisch-productspectrum) en de ruisigheid, neem die vorm over in de eigen klank (niets knippen) en meet het resultaat na. Zeg eerlijk waar een vorm op gebaseerd is.
- **Bij een aanpassing het goede houden:** Picapau/Picaraio r2 (19 dec) kregen de Pikachu/Raichu-vorm, maar de roffel, lach-ketting en donder uit r1 waren weg: "de goede dingen die je deed zijn weg". Een nieuwe vorm bouw je óp de vorige ronde. En alleen een toonverloop (kort-kort-lang) maakt een bekende cry niet herkenbaar; medeklinkers (klik, sis) en klinkerkleur (bewegend filter) wel eerder.
- **Kale zaag/blokgolf vouwt terug** (batch 3, 19 dec): `saw()`/`np.sign()` op een hoge toon (spechtroep, pup-yip) gaf zigzaglijnen door het hele spectrogram (vals gesis); FM met index > 1 boven ±3 kHz ook. Gebruik `bl_saw()`/`bl_sq()` uit `fu_cries_batch3.py` (alleen boventonen < 6 kHz) en een lowpass ±4,5 kHz na `tanh`.
- Ik kan niet luisteren: controleer met een spectrogram (PIL, geen matplotlib/scipy in de container) op overmatige ruis of scherpte; zeg Jordi eerlijk dat het niet beluisterd is.
- **Altijd ook in de chat (Jordi, 19 dec: "zet ze hier in de chat, en doe in de instructies vermelden dat dit voortaan altijd moet"):** elke ronde de wav's met SendUserFile in het chatbericht, naast de luisterpagina.
- Luisterpagina: `tools/grounded/fu_cries_pagina.py` (sprite uit NAMEN.md + wav, alles ingebed; zie docstring), publiceren met publish_files.
- Elke ronde in eigen map `cries/<lijn>/rN/`, oude rondes laten staan; eindversies in `cries/<lijn>/af/<naam>.wav`.
- **Niet in de ROM tot Jordi het zegt** (18 dec: "zet ze nog niet in de rom"). Stappen voor later in de README.
- Eén gesprek per lijn of groep houdt het overzichtelijk; nieuwe lijn = nieuwe `rN()`-functie of eigen script naast `fu_cries.py`.

- **Geen zaag-"uhhhhuuuh" als hoofdtoon voor elke soort:** Mainglass r2 (djinn als warme zaagtoon met bewegend filter) was "dezelfde uhhhhhuuuh als bij de meeste cries, dat is geen genie" (Jordi, 19 dec). Effectsoorten (genie, gloeilamp) krijgen het effect zelf (belletjes, glissando, tekenfilm-pling), geen zaagtoon eronder; en effecten tekenfilmachtig, niet mechanisch (Brainglass-bliep "te mechanisch").
- **Orkest = de samples van de game zelf:** een zelf gesynthetiseerd orkest (zaag/puls met filters) klonk na drie rondes nog als "amper een orchestra, alsof er geluiden wegvallen" (Krickestro r3–r5). Gebruik de sc88pro-samples uit `sound/direct_sound_samples/` (loop uit de smpl-chunk, sample speelt op eigen samplerate voor MIDI 60); sampler in `tools/grounded/fu_cries_evos6.py`.
- **wav inlezen voor controle:** `np.frombuffer(..., np.uint8) - 128` loopt over (uint8) en geeft een spectrogram vol ruis; eerst `.astype(float)`. `knock()` heeft een 2,7×-boventoon: boven ±2,2 kHz vouwt die terug, gebruik dan `klik()` uit `fu_cries_batch5.py`.
- **Geen geluidseffecten zonder stem** (batch 5 r1/r2, 19 dec): ijsslak, beitel, mozaïek en pudding als losse foley-collage, zonder doorlopende stem; Jordi: "allemaal precies dezelfde kritieken". Echte cries hebben altijd een stem met een toonlijn; het materiaal hoort ín die stem (de slak plakt en glipt in zijn stem, de cry zelf wordt gebeiteld). Een referentiecry voorstellen om op te meten werd afgewezen ("nee voor allemaal"): eigen toonlijnen.
- **Twee rondes dezelfde kritiek = de klank zelf klopt niet, niet de details** (batch 5, 19 dec: "allemaal precies dezelfde kritieken, niks beter"). Niet nog een gok met andere effecten: vraag Jordi per soort een referentie (bestaande cry of echt geluid) en meet die. Ruisigheid (spectrale vlakheid) was niet de oorzaak: r2 lag in dezelfde orde als goedgekeurde cries.
- **Roest, snelheid en een blije geest moet je horen, niet alleen bedenken** (batch 6 r1, 19 dec): Wagogogon r1 had heldere metalen bellen als wielen, een rustig versnellend ritme en een dun FM-giechel achteraan; Jordi: "geen roest, geen snelheid, geen blije juichende ghost, verschrikkelijk". Roest = knarsende stick-slip-klikjes, schrapen en doffe klonken (`knars()`, `schraap()`, `roestklonk()` in `fu_cries_batch6.py`); snelheid = razend ritme vanaf het begin, meestijgende gierende toon en rijwind/voorbijrazen; een juichende figuur luid en vooraan in de mix.
- **Een groot eind mag niet lief worden door een toetje:** Pyrowyrm r1 eindigde na de knal met een piepje: "veel te lief en te zwak", "zonder hoge cry erna".
- **Meer lagen ≠ meer karakter:** Hexpress r2 kreeg roest én snelheid als zes extra lagen over alles heen (knarsen, schrapen, gieren, wind, remmen, gerammel): "een bende met allerlei willekeurige dingen door elkaar heen". Eén verloop met delen na elkaar (aanrazen → bocht → klap) en per moment één of twee hoofdgeluiden.
- **Hemellichamen klinken als de ruimte, niet als gas of een stemmetje** (regionaal r1, 19 dec): de Dustly-lijn als sissende gaswolk met pulsgolf-lachje was "echt vreselijk, klinken helemaal niet zoals de pokemon eruit zien, het zijn een soort hemellichamen he". Klink zoals de soort eruitziet (wat hij ís), niet alleen zoals de voorganger: wijde klankwolken, echte ruimtegeluiden (whistlers, chorus, radio-uitbarstingen) en lange galm (`nevel()`, `ruimtegalm()` in `fu_cries_regionaal.py`).
- **Groot dier = lage cry:** Harpiary r1 (kreet 1,2–1,75 kHz) was "veel te hoog in alles".

- **Ruis door een bewegend filter = wind** (batch 6, drift-proef 2): "het is meer wind dan echt metaal op metaal" / "door dat op en neer gaan". Metaal op metaal is getoond en schokkerig (krijs vol boventonen die springt, of snelle harde tikjes die metaaltonen laten rinkelen), zonder zwaaiende ruisband.
- **Een remix is ordelijk, geen effectenparade** (DJ Rotom r2, 19 dec): wikka's, stotter-edits, transformer en backspin door elkaar was "echt een bende [...] eerder als een glitch". Werkt beter: alles op de tel, de cry eerst heel en herkenbaar, vloeiende scratches (cosinusbeweging) op de achtsten.
- **Een cry is geen muziekje:** Mr. Prime r2 (losse noten als frasetje met cadans) was "teveel een muziekje". Bij instrumenten één doorlopende, glijdende lijn als stem, niet een melodie van losse noten.
- **Sample ver omlaag spelen geeft spiegelbeelden:** de hobo twee octaven onder zijn basistoon (lineaire interpolatie) gaf zigzaglijnen boven in het spectrogram; lowpass ±2,6 kHz erna.

- **Getoonde metaalkrijs = vogel** (drift-proef 3, 19 dec): krijs, flens-gil en metaaltonen die verspringen "klinken als vogels"; de zoemende rasp van harde metaaltikjes (`rasp()`, M2) kwam het dichtst bij metaal op metaal. Roestig driften bleef na vijf rondes lastig met synthese (Jordi: "ik denk gewoon dat je dit niet kan"); voor zulke mechanische geluiden eerst met Jordi overleggen over een andere bron.
- **Op de tel = de inzet op de tel, niet het begin van het bestand** (DJ Rotom r3, 19 dec: "net wat beter getimed op de tel"): een cry of stukje begint met een paar ms stilte/aanloop; meet de inzet (`inzet()` in `fu_cries_regionaal.py`) en zet die op de tel.
- **Hard vervormen zonder terugvouwen:** `vervorm()` (4x overbemonsteren, tanh, brickwall, terug) voor scherpe, sterke kreten; tanh op 13379 Hz vouwde terug (Harpiary r1).
- **Snelheid = doppler, niet tempo alleen** (batch 6 r6, 19 dec): sneller ritme en stijgende tonen bleven "te mild" en "random shit". Eén voertuig met alle geluiden erop, door `doppler()` in `fu_cries_batch6.py` langs de luisteraar (toon en luidheid stijgen, vallen in één keer weg); `bijsnijden()` haalt de stilte weg die de doppler aan het eind achterlaat.
- **"Te zwak" bij een roofvogel = meet de cry die Jordi noemt** (Harpiary r4, 19 dec: "lijkt nergens op, veel te zwak, braviary krijst veel meer"): vier rondes eigen synthese misten de kracht van een echte krijs; r5 vertrekt van Braviary's cry zelf (A) of zijn gemeten lijn en volume (B).
- **Een remix begint meteen met remixen** (DJ Rotom r4): eerst de hele cry en daarna pas scratchen klonk als "pas als die klaar is".
- **Ruis-lagen verstoppen een stem op het spectrogram** (batch 7 r2, 19 dec): vuur (ruis) op gelijke piek als de duivelstem bedekte die helemaal. Schaal een laag op rms tegen de stem (`onder()` in `fu_cries_batch7.py`, ±0,45×), niet op piek; een rasp-AM met `np.sign()` geeft harde klikken over de hele band, gebruik `tanh(3·sin)`.

