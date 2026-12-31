# Werkwijze overworldsprite (compact, verplicht)

Bewezen op de viscacha (19 nov): `docs/concept/sprites/zapacha/overworld/gemini_route/af/overworld.png`. Test met twee routes naast elkaar: **Gemini-route** (A) tegen **eigen route** zonder Gemini (B, uit front/rug/icoon + meetregels). Jordi: "Gemini is echt zeer goed" · "en de eigen route echt heel matig" · "dit is no contest". Dus: altijd via Gemini.

**Oordeel Jordi (19 nov), letterlijk:** "alles is in de eigen route slechter, behalve misschien de staart positie, maar de staart vorm klopt ook niet. Plus gemini is wel consistent met andere sprites. Zijaanzicht is goed, hoofd naar verhouding, rug naar verohuding, aan de voorkant is die herkenbaar, met alle belangrijke elementen, terwijl eigen route het hoofd verschrikkelijk is, en de ogen wederom gewoon niet goed zijn, met te dikke heupen. Gemini geef ik een 9 tot 9,5 en de eigen route hooguit een 4". Naslag: `docs/concept/sprites/rug_icoon_studie/overworld/` (meetstudie) en `zapacha/overworld/PROMPT_OW.md` (prompts en rondes).

## Gemini is leidend (Jordi, 19 nov)
- Overworldsprites maken we via Gemini; Gemini is leidend.
- **Nog niet getest:** wanneer Gemini de fout in gaat (bij welke bouw of welk ontwerp hij afglijdt). Getest is alleen de viscacha. Jordi: in de praktijk zal dat wel goedkomen. Gaat het mis: eerst de prompt aanscherpen (bouw in woorden, AVOID-regel), zoals van r1 naar r2.
- **Volgorde (Jordi):** eerst front, rug en icoon maken, zodat we die tezamen kunnen doorsturen naar Gemini voor de overworld. (In de viscacha-proef gingen alleen front + rug mee; het icoon bleef weg om het gedeelde icoonpalet.)

## Zo is er geprompt (viscacha, ronde 2, het resultaat dat Jordi 9–9,5 gaf)
Nieuw gesprek, alleen de bijlage met onze sprites op 8× naast elkaar (geen voorbeeldsoort). Sjabloon (vul <…> in):
> The image shows the battle sprites (front and back) of my own Pokémon, <echte diersoort + korte omschrijving>. Draw its overworld sprite in the style of Pokémon HeartGold/SoulSilver walking Pokémon: three views of the SAME creature, each in its own 32×32 pixel square, side by side on one baseline:
> 1. facing down toward the viewer: straight front view, both eyes visible, symmetrical;
> 2. facing up away from the viewer: straight back view, we see the back of the head, <oren/kenmerken van achteren>, the back and the tail;
> 3. facing left: side view.
>
> Body plan (keep it): <bouw in hoofdletters waar het misging, bv. a FOUR-LEGGED rodent, crouched low with a long body and a round arched back, standing on all fours, NOT upright on two legs>. <alle kenmerken: staart, oren, oog, wangen, vacht/kleuren>. Copy the colors from the image.
>
> AVOID: <soorten waar hij naartoe glijdt>, <houdingen/kenmerken die niet mogen>, any electricity or effects.
>
> Chibi proportions like HGSS walking sprites: head a bit larger, body compact, each view about <0,43 × fronthoogte> pixels tall. Black outline, flat colors with one shade. Show it enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no text.

Wat het verschil maakte met r1 (Raichu): beide battle-sprites als bijlage in plaats van alleen de front, de bouw expliciet in woorden, en een AVOID-regel. Volledige tekst en rondes: `docs/concept/sprites/zapacha/overworld/PROMPT_OW.md`.

## Tweede bijlage als hij niet draait (Jordi, 31 dec: "ik denk dat we bijlagen erbij moeten doen")
- Vogels, viervoeters en symmetrische vormen draaide Gemini goed met alleen front + rug (Pumakay, Kunturay, Regiaqua, Regicosmo). Een hoop, berg of figuur zonder duidelijke voorkant (Scrapstack, Mamallpa) kwam drie keer in de schuine gevechtsstand terug.
- **Altijd eerst naast echte overworlds leggen, dan pas oordelen (Jordi, 31 dec: "regi's vind ik niet goed, die moeten op de andere regi sprites lijken"):** ronde 1 vroeg 43-56 px hoog, terwijl echte legendaries 34-40 px zijn in een vak van 64 en de Regi's 29×24 in een vak van 32. Te groot, te veel detail. Maat, vak en pixelgrootte komen dus uit het voorbeeld in bijlage 2; familie bij familie (Regi's bij Regi's).
- Dan bijlage 2: een echte overworld uit de game met dezelfde bouw (bijvoorbeeld Varoom bij Scrapstack, Dialga bij Pumakay), drie grijze vakken, plus per vak in woorden wat je ziet. Script: `docs/concept/sprites/extra_sprites/ronde2.py`. Bewezen bij Regiaqua ronde 2 (31 dec): meteen de bouw en pixelmaat van de Regi's; let op het aantal stippen (6 in plaats van 7) en hij tekent iets te groot (35x27 in plaats van 29x24).
- Nooit automatisch rijen en kolommen weglaten om op maat te komen (Jordi, 31 dec: "hij werd erg matig in de versie"): neem het raster van Gemini pixel voor pixel over, of teken hem op maat opnieuw uit; altijd naast echte overworlds tonen.
- Stippen van een Regi: 1 pixel per stip in twee of drie tinten; de binnenste of bovenste licht, de buitenste en onderste donkerder (gemeten bij Regirock, Regice, Registeel; Jordi, 31 dec).
- Eigen soort aansluiten (voorbeeld Regiaqua): `extra_sprites/aansluiten.py <soort>:<beeld>` doet alles: `overworld.png` (3 vakken: 96×32 of 192×64, met `sAnimTable_Stilstaand`) en twee paletten in `graphics/pokemon/<soort>/`, regels in `graphics/pokemon.h`, `object_event_pic_tables_followers.h` en `OVERWORLD(...)` in `fu_families.h`. Hij gaat pas mee in de ROM als een kaart of script hem gebruikt (`ow_species_keep.py`).
- Blijft Gemini te groot of te los (Regicosmo r2): prompt per lichaamsdeel ("schouders = waar die van Registeel zitten") en een eigen schets op het ware raster als derde bijlage (`regicosmo/overworld/ronde3.py`; werkte: ronde 3 volgde de schets op 1 pixel na, alleen de kleuren weken af).
- Overnemen: meet het rooster per beeld (Pumakay 8,67 px, Yakuray 9,02), zet kleuren om naar het palet van de front, en repareer een enkel fout deel met de hand (kop Kunturay, derde rank Pumakay) in plaats van een nieuwe ronde.
- **Grote overworlds kosten sprite-VRAM (31 dec):** met zes vakken gaf een tweede 64×64-soort al een zwart blok; met drie vakken passen er twee op één scherm, drie (het hele Realm Trio) niet. Voor zo'n scène per soort alleen het ene beeld laden dat nodig is, en altijd in de emulator bekijken.
- Zegt Jordi "opnieuw", dan vervalt ook een eigen reparatie met de hand. Bijlage met de kop groot ernaast en een voorbeeld met net zo'n kop (Mandibuzz bij Kunturay): `extra_sprites/ronde3.py`.
- **Scènes en modellen (31 dec):** hoe meer beelden in één plaat, hoe kleiner elk beeld uitkomt. Groot nodig (Hexpress): één beeld vragen en de beweging zelf maken. Klein voor op de kaart lukt met alleen front + rug niet: Gemini geeft dan bijna de front terug (Skinguin, Batango).
- **Groot en klein concreet beschrijven (Jordi, 31 dec: "beschrijf aan gemini wat groot en klein is", "maak het concreet"):** niet alleen "32×32 pixels", maar per deel vergelijken met de speler ("elk wiel is zo hoog als het poppetje", "een oog is 1 pixel"), en in de bijlage de speler naast een leeg vak op dezelfde pixelmaat zetten (`extra_sprites/r5/bijlagen_maat.py`, `taken_maat.py`). Werkt bij één beeld per taak (Skinguin, Bibuilder, Hexpress); met twee beelden naast elkaar niet (Batango). Heeft de soort al een overworld, zet die dan als maat in de bijlage (`r6/taken_maat2.py`).
- **"Van opzij" controleren per onderdeel:** Gemini neemt de schuine bouw van de front over in het lijf en tekent alleen de nieuwe delen recht (bak van Wagogogon). Let op een lichte voorkant en randen die weglopen.
- **Krijgt Gemini een kop niet goed, neem dan de kop van de eigen front pixel voor pixel over** op het lijf van Gemini (Kunturay, 31 dec). Wacht op Jordi's oordeel.
- **Een frontsprite is geen standbeeld (Jordi, 31 dec, over Mosaguar):** een gevechtshouding in steenkleuren past niet; een beeld krijgt een eigen, rustende houding.
- Gemini-beeld terug naar echte pixels: `extra_sprites/raster.py` meet het rooster zelf.
- Vraag nooit om iets waardoor een kenmerk van plaats verandert (Singulord "rond een zwart gat", terwijl dat gat zijn buik is): kijk eerst op de front wat elk deel is.
- **Eerst bepalen waar een beeld voor dient, dan pas een opdracht maken (Jordi, 31 dec: "denk goed na waar je ze voor wil gebruiken"):** plek, scène, maat naast wat er al op die kaart staat, aantal beelden.
- **Geen losse plaatjes over een schermfoto schuiven als "proef" (Jordi, 31 dec, over de trein: "daar klopt niks van"):** een bewegend beeld pas tonen met echte frames, op een plek waar het hoort (rails, juiste diepte, niet door speler of rotswand) en met een reden waarom het in beeld komt. Kijk zelf eerst een paar momenten van de gif na.
- Vraag bij een voertuig altijd om wielen en minstens drie of vier beelden, en leg de front ernaast voor onderdelen die ontbreken.
- Kleine voorwerpen (knuffel, beeldje) maakt Gemini twee keer te groot als er geen voorbeeld op maat bij zit; geef de knuffels van Emerald mee (`extra_sprites/ronde3/knuffels_voorbeeld.png`).
- Kijk eerst zelf naar de front op 8x voordat je kenmerken opschrijft: bij Scrapstack stond "one round eye" in de prompt, maar hij heeft er twee.

## Staat hij op de grond? (Jordi, 31 dec: "ik twijfel namelijk over het perspectief, of ze echt op de map staan of zweven")
- De schaduw beslaat de onderste vijf pixelrijen van het vak. De onderste poot hoort daar middenin: 1 of 2 lege rijen onder de sprite (Dialga, Groudon, Rayquaza: 1; Regi's: 2). Bij 4 lege rijen raken de voeten alleen de bovenrand en zweeft hij.
- `createvobject` geeft geen schaduw: beoordeel een overworld alleen als echt object op een kaart (`OBJ_EVENT_GFX_VAR_0` in `map.json`, tijdelijk).
- **De hoogte op de schaduw "maakt echt een enorm verschil" (Jordi, 31 dec):** eerst goed neerzetten (`extra_sprites/lager.py`), dan pas oordelen over het perspectief. De rok van Mamallpa leek een rechte streep, maar bleek daarna goed. Bij viervoeters staan de achterpoten van voren gezien iets hoger dan de voorpoten.
- **Kleur bij draaien:** alle aanzichten delen één palet van vijftien kleuren, dus tinten veranderen niet; alleen de verdeling licht en schaduw. Van achteren iets donkerder is normaal (Groudon 13%, Yakuray 8% op het lijf).
- **Lat voor gewone Pokémon (Jordi, 31 dec, over Varoom):** "ook geen mooie sprite, dus we hoeven niet extreem kritisch te zijn voor de reguliere pokemon, al is het streven wel beter dan varoom te bouwen".
- Vergelijking: `extra_sprites/perspectief/`.

## Lat (Jordi, 19 nov)
"ik vind hem ook gewoon af, de overworld sprites hoeven allemaal niet perfect te zijn, ze moeten herkenbaar zijn en consistent". Dus weinig rondes: zodra hij herkenbaar is en consistent met de bestaande overworldsprites, is hij af.

## Wanneer
- **Sowieso: de legendaries en de levende tempel** (Jordi, 27 nov: "Voor overworld sprite moet je sowieso de legendaries en de ghost tempel. Rayquaza is vgm ook groter dan een normale sprite dus dat mag je met deze ook doen. De tempel mag zelfs zeer groot, dat men erin zou trappen alsof het een echte poort is naar een gebouw"). Legendaries mogen groter dan een gewone overworldsprite (zoals Rayquaza, `graphics/object_events/pics/pokemon_old/rayquaza_still.png`); de tempel heel groot, als een echte poort naar een gebouw.
Alleen voor soorten die in de wereld staan (`OBJ_EVENT_GFX_SPECIES`); volgers blijven uit (Jordi). Drie aanzichten (voor, achter, opzij naar links), stilstaand. **Loopframes alleen als hij echt rondloopt (Jordi, 31 dec: "we doen geen following pokemon dus pokemon hebben alleen loopframes nodig als ze ook echt in de overworld gaan lopen").** Verwacht de engine zes frames, dan het stilstaande beeld dubbel zetten.

## Stappen
1. **Gemini-prompt** (nieuw gesprek), bijlage = onze **front én rug op 8× naast elkaar** (geen icoon: het gedeelde icoonpalet geeft verkeerde kleuren; geen voorbeeldsoort). Voorbeeld: `PROMPT_OW.md` ronde 2, variant A. Vast erin:
   - "HeartGold/SoulSilver walking Pokémon", drie aanzichten in eigen 32×32-vakken op één basislijn: voor recht van voren (beide ogen, symmetrisch), achter recht van achteren, opzij naar links.
   - **De bouw in woorden** (viervoeter/tweevoeter, houding, lijfvorm) plus de kenmerken. Zonder bouw maakte Gemini er een rechtopstaande Raichu van (r1).
   - AVOID-regel met de soorten waar hij naartoe glijdt (bij knaagdieren: Raichu, Pikachu, Pachirisu, Dedenne, konijn, op twee poten).
   - Chibi, ±21 px hoog, zwarte omlijning, vlak met één schaduw, uitvergroot, witte achtergrond.
2. **Jordi kiest** en zegt wat afwijkt (viscacha: alleen de ogen; snorharen weglaten mocht). Opslaan als `<soort>/overworld/gemini_rN.png`.
3. **Overnemen, niet hertekenen** (één maker-agent, SPRITE_KERN meegeven): natief raster terughalen (Gemini-pixel ±5 px; per aanzicht ±46 px hoog), **exacte 2×2-reductie** (masker bij 2 van 4 gevuld, rand = omlijning, binnen = meerderheidskleur; kies de schoonste fase), dan opschonen op een tekstraster. Kleuren uit het frontpalet (`normal.pal`); omlijning onder/opzij zwart, bovenrand een donkere vachttint (mag als extra kleur in het eigen overworldpalet). De maker meldt per zone hoeveel pixels afwijken van de kale reductie.
4. **Ogen** (en andere toegestane afwijkingen): opbouw van het front-oog, kleiner (viscacha voor: [bruin, zwart] boven [zwart, glans], gespiegeld; opzij zwaar lid van 3 px boven zwart + glans).
5. **Loopframes** (alleen voor wie echt loopt): zelfde figuur op dezelfde plek en hoogte; alleen de voeten 1 px (voor/achter een voet omhoog, opzij voorpoot naar voren en achtervoet naar achteren), 10–15 px verschil.
6. **Claude vergelijkt** model (verkleind) | sprite per aanzicht. Valkuil r1: de reductie werd hoekig (ronde oren werden staafjes, kop en lijf blokken, staart stijf, wangplukken streepjes); terug naar de ronde modelvormen. Daarna een **verse keurder** (eerst blind naast echte overworldsprites, dan trouw aan het model + normen), alleen benoemde reparaties. Viscacha: 3 rondes, 1 keuring.
7. **Opleveren** in `<soort>/overworld/gemini_route/af/`: `overworld.png` (192×32, P, index 0 transparant; frames 0–1 voor, 2–3 achter, 4–5 opzij), `overworld_normal.pal`, `overworld_8x.png`, `loop.gif`.

## Normen (meetstudie, 775 sprites + handmeting 15 viervoeters)
- Hoogte voor ±0,43 × front, achter/opzij ±0,39 × front (p25–p75 tot ±0,48); ≈ icoonhoogte. Onderkant y 29, midden x 15–16.
- Kop is een vaste maat: opzij ±9×9, voor ±13×11, achter ±13×8; beslaat 55–58% van de figuur (voor/opzij). Opzij altijd een echt profiel (15/15).
- Oog 1×2 px (groter front-oog: 2×2), ogen voor ±5 px uit elkaar; oren opzij 3 px boven de kop; poten 2–3 px.
- Voor/achter ±98% symmetrisch; 9–15 kleuren; binnenlijnen in elk frame.

## Wat niet werkte (eigen route B, cijfer hooguit 4)
Jordi: kop "verschrikkelijk", ogen "wederom gewoon niet goed", heupen te dik, staartvorm klopt niet (staartpositie misschien beter). Zonder model, uit front/icoon/rug + rekenregels: rechtopstaande kat (r1), daarna hoekig en stijf (r2). Rekenregels alleen zijn geen ontwerp: een nieuw aanzicht (recht van voren/achteren) heeft een model nodig. Gemini r1 zonder bouw in woorden faalde ook.

## Serie consistent houden (Jordi, 30 dec, protagonisten)
- Een serie altijd samen op één vel onder Emerald leggen en meten vóór je hem laat zien (`docs/concept/sprites/protagonist/ow/vergelijk_alle.py`): hoogte, ogen, voeten, spreiding van de helderheid (Emerald 59-90) en randhelderheid (28-71). Dat had het vlakke haar van de vlechten meteen laten zien.
- Donker haar: minstens drie tinten (zwart, basis, glans); van achteren nooit een rechte balk als onderkant.
- Kleren in hele vlakken: hoogstens 28% losse pixels (geen buur in dezelfde kleur) op het lijf, Emerald-mediaan 21% (`ow/meet_emerald.py`). Gemini-modellen met veel kledingdetails zitten op 30-40% en ogen op ware grootte als ruis.
- Loopframes: geen losse pixel aan het eind van een hand of tas; een uitstekende hand is minstens 2 pixels hoog (115 van 142 Emerald-sprites hebben er bij voor en achter geen). Controle: `ow/handen_check.py`.
- **Sprite opzij controleren op de eigen handpixels:** bij een nieuwe armstand eerst de oude hand uit de romp halen (mouwkleur), anders heeft een figuur drie handen (protagonisten, 30 dec).
- **Speciale standen (surfen, vissen, Poké Ball; Jordi, 31 dec: "zwevende hand", "onnodig stukken geknipt"):** nooit een losse hand plakken of benen afknippen. Teken per frame arm, hand en been als één vorm aan de schouder vast, laat de hengel tot in de hand doorlopen en beweeg het hoofd mee zoals bij Brendan (`tools/grounded/protagonist/standen.py`).
- **Eerst groot kijken wat de houding ís (Jordi, 31 dec: "Brendan zit, hij staat niet", "Kijk nou eens goed"):** zet het voorbeeldframe op 14x naast het staande frame en mét de blob erachter voordat je iets overneemt, en meet per frame ook de ogen (hij kijkt niet steeds hetzelfde).
- **Overnemen = kopiëren, niet natekenen (Jordi, 31 dec: "Zucht doe dat dan", "lekker weer opnieuw tekenen wat je niet kan"):** neem een houding pixel voor pixel over uit het voorbeeldframe en verander alleen de kleur per deel (`tools/grounded/protagonist/brendan.py`), en controleer met een script dat elke pixel klopt. Een gedraaid hoofd bij de worp is maar een klein stukje (Jordi, 31 dec: "zo ver draait het hoofd ook weer niet"), dus niet het zijhoofd: gezicht 2 pixels opzij, muts of haar 1, linkeroor weg, rechteroor 1 breder, ogen 1 rij omhoog (`kwartslag()` in `standen.py`). Alleen de ogen verschuiven is te weinig. Schrijf nooit "overgezet" als het nagetekend is.
- **Gymleader-prompt werkt (Jordi, 31 dec: "design is bij allemaal goed"):** alleen het front plus een originele Emerald-sprite als mal gaf acht van de acht keer een zuiver raster (`gymleaders/ow/maak.py`). Hoge kapsels en brede lijven worden 22 tot 25 hoog: het maximum is 21. Haal hele rijen weg die op hun buur lijken, nooit kolommen (`gymleaders/ow/r2.py`), en meet met `gymleaders/ow/meet.py`.
- **Niet inkorten in het haar (Jordi, 31 dec, over Nieves: "deflated doordat uit haar kapsel gesneden is"):** rijen weghalen kost volume en schaduw. Is een model te lang, vraag dan een nieuw model met vakken van precies 16x21 cellen (`gymleaders/ow/maak_r3.py`); rijen weghalen mag hooguit bij 1 rij. Controleer daarna gezicht en haar op drie tinten (licht midden, schaduw onder het haar, donkere kaak).
- **Klopt alleen de tint niet, doe het dan zelf (Jordi, 31 dec: "dat kan jij toch zelf?"):** geen nieuwe Gemini-ronde. Leg een Emerald-sprite ernaast en verander per pixel alleen de tint, met een controle dat het silhouet gelijk blijft (`gymleaders/ow/r3_salvador.py`).
- **Vakken van 16x21 werken (31 dec):** Nieves kwam meteen precies 21 hoog terug. In kleine details tekent Gemini soms halve pixels: neem dan de kleur met het grootste oppervlak in de cel (`gymleaders/ow/r4_nieves.py`), niet het gemiddelde.
- **Klein beeld van Gemini: vraag weinig detail (Jordi, 31 dec: "hij wil teveel detail maken waardoor de sprites dus te groot worden"):** verkleinen achteraf kost te veel ("gaat denk ik teveel verloren"). Geef geen gevechtssprite mee, wel een ruwe versie op maat plus een echte overworld op hetzelfde raster, en noem kort wat erin moet en wat weg moet (`extra_sprites/r7/bijlagen.py`). Werkt: alle vier kwamen precies op maat terug. Zet daarna zelf de tinten en de omlijning om naar die van de overworld van dezelfde soort (`kleur_r8.py`), want Gemini neemt de kleuren van de gevechtssprite over.
- **Reeks die bij elkaar moet passen (praalwagens, 31 dec):** één vaste prompt per stuk met alleen het onderwerp anders gaf vijf van de zes meteen op dezelfde maat; valt er één uit de toon, geef dan twee goede uit de reeks mee als voorbeeld. Zet een taak die van een andere uitkomst afhangt pas in de balie als die uitkomst er is: Jordi maakt anders alles achter elkaar.
- **Achtergrond met figuren (werkplaats Bug-gym, 31 dec):** meet de indeling in het beeld dat je meegeeft, verzin geen tweede die ermee botst. Maak de lege ruimte eerst zelf af op echte maat en laat Gemini de figuren **los, één per taak, op wit** maken; zet ze zelf in de ruimte. Alles tegelijk (acht figuren in genummerde vakken) mislukte ook. Geef je frontsprites mee, zeg dan dat ze alleen voor vorm en kleur zijn en geef een voorbeeld van het materiaal, anders plakt hij de sprite.
- **Niet specifiek = Gemini neemt de sprite over (Jordi, 31 dec: "als je niet specifiek prompt dan neemt gemini dus de sprite over"):** moet een Pokémon een andere houding krijgen, beschrijf dan kijkrichting, houding en elk lichaamsdeel met een maat; alleen "neem de houding niet over" helpt niet. Toets een gevechtsachtergrond altijd met de balken eroverheen vóór je figuren vraagt (`extra_sprites/r10/gevecht.py`).
