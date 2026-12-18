> **Naam: Bibuilder (Bibarel)** (vastgelegd; enige naamlijst: `docs/concept/NAMEN.md`; gebruik altijd deze naam)

# Bibarel-evolutie (Water/Fighting)

## Jordi, letterlijk
- Eerder (IDEEEN.md): bouwvakker-bever, Water/Fighting (Bibarel nu Normal/Water).
- 23 nov: "bibarel evolutie"; type en idee: "Ja, zo houden".
- 23 nov, over hoe de bouwvakker terugkomt: "ja dit vind ik het lastigste, doe wat suggesties, gemini gaat hem gewoon een dier met bouwvakker kleding maken".
- 23 nov, pose: "druk baasje, heel hard aan het werk, zoals echte bevers".
- 23 nov: "niet per se gespierd doen, dat is vaak lelijk".
- 23 nov: "filter al je suggesties in of het goed vertaalt naar een sprite, niet te klein, niet te moeilijke vormen, niet teveel details".

## Rondes
- Jordi (23 nov) op het spritefilter: "probeer maar". Prompt r1 met 1, 2, 4, 6: `gemini/PROMPT.md` (nieuw gesprek, geen bijlage).
- r1 (`gemini/r1.png`), Jordi: "het is nog iets teveel bidoof, niet eens bibarel, moet echt een fase 3 zijn, zoals alphyena dat ook is". Prompt r2 (nieuw gesprek, alleen fase 3-blok erbij): `gemini/PROMPT_r2.md`.
- Jordi deelde fanart "Bibuzzer" (`referenties/fanart_bibuzzer.png`, Rock/Water, rotshelm, stam op de schouder): "deze fanart had een vergelijkbaar idee, alleen vind ik deze een beetje lelijk overdesigned".
- r2 (`gemini/r2.png`), Jordi: "ok de tanden vertalen duidelijk niet, de houten log mag een punt hebben alsof die er goed aan heeft geknaagd, hij mag wel wat groter en meer buff denk ik, op zich is het bouwvakkerstuinbroek idee als lichaamspatroon wel een goede, evenals een helm die onderdeel van het hoofd lijkt te zijn, grotere ogen zoals bibarel". Daarna: "tanden weer gewoon wit". Prompt r3 (nieuw gesprek): `gemini/PROMPT_r3.md`.
- r3 (`gemini/r3.png`), Jordi (met `referenties/bibarel_officieel.png`): "ok dat is al wat beter, maar het is kleding en geen lichaampatroon, de ogen zijn te klein, wat bibarel hier om de ogen heeft die vacht, dat mag doorlopen en een helm worden. De vacht onder zijn kin dat mag de vorm van de tuinbroek worden. De staart mag dan een soort van pylonkleur krijgen, oranje met wit gestreept". Prompt r4 (nieuw gesprek): `gemini/PROMPT_r4.md`.
- r4 (`gemini/r4.png`), Jordi: "ik vind die potlood wel geniaal, maar de helm moet van vacht zijn". Bijstuurprompt r5 (zelfde gesprek): `gemini/PROMPT_r5_bijsturen.md`.
- r5 (`gemini/r5.png`, pluizige crème muts bovenop), Jordi: "dit is niet wat ik bedoel".
- Daarna: "de helm moet geen accessoire zijn"; gekozen optie "A: hoofd zélf is de helm" (kop = koepel met rand, niets erbovenop, crème oogvlak loopt over de koepel). Prompt r6 (nieuw gesprek): `gemini/PROMPT_r6.md`.
- r6 (`gemini/r6.png`), Jordi: "potlood is weg, helm wel iets beter, maar nog steeds net iets teveel een losse helm denk ik". Bijstuurprompt r7 (zelfde gesprek): `gemini/PROMPT_r7_bijsturen.md`. Terugval: potloodstam uit r4 in de spritefase erop plakken.
- r7 (`gemini/r7.png`, helm weg, stam onveranderd), Jordi: "nu is die kaal".
- Keuze (23 nov): samenstellen uit de rondes; lijf/pose r4, kop r6 met de donkere lijn onder de rand eruit. Daarna Jordi: "en hij lijkt niet voldoende een bibarel evo"; "en het is geen potlood".
- Toelichting Jordi: "nee ik bedoel dat het geen fase 3 is nog genoeg"; "geen potlood" gaat over r6/r7. Methode: "wat werkt het beste? hebben 80 designs gemaakt, mag hopen dat je ondertussen een beste manier weet" → nieuwe startprompt r8 (`gemini/PROMPT_r8.md`), daarna samenstellen.
- r8 (`gemini/r8.png`), Jordi: "beste tot nu toe, alleen we missen een helmklep en de tuinbroek is halverwege afgekapt, dat tweede is puur inkleuren". Bijstuurprompt r9 (zelfde gesprek, alleen klep): `gemini/PROMPT_r9_bijsturen.md`; tuinbroek doorkleuren over de benen in de spritefase.
- r9 (`gemini/r9.png`, klep erbij), Jordi: "hij doet wat we vragen maar het ziet er net een beetje gek uit, hij mist ook oren denk ik". Daarna: "onee bibarel heeft geen oren". Daarna: "bibarel heeft wel fur om het hele hoofd heen, misschien dat ook doen". Bijstuurprompt r10 (klep + vachtkraag): `gemini/PROMPT_r10_bijsturen.md` (diagnose "scheve platte pet" is van Claude).
- r10 (`gemini/r10.png`), Jordi: "ok prima, vertaalt dit?". Vertaaltest: natief raster 99×99 (pitch 10,24), figuur 98×81 → 64 breed = factor 0,65; kale reductie `plak/r10_64_8x.png`.
- Jordi: "het is meer een pet dan een helm, maar dat kunnen we in de afwerking fixen".
- Jordi: "akkoord" (r10 bevroren: `referenties/gemini_gekozen_r10.png`; geen prompt meer, staart als los onderdeel 8 natieve px achter het lijf geschoven: `model/r10_k8.png` (script `model/compact.py`), figuur 90×81 → factor 0,71; vergelijking `model/vergelijk_compact.png`). Jordi: "pylonstaart achter het lijf is geen enkel issue" → Claude koos eerst k12 zonder het te tonen; Jordi: "o dit is wel heel veel" · "meer dan je liet zien" · "de staart erachter" · "8 px naar binnen doen" → **werkmodel `model/r10_k8.png`** (90×81, factor 0,71).

- Frontsprite r1 (`sprite_r1/`, maker): tuinbroek A (tot de enkels) / B (halve dij); Jordi: "A maar moet netter"; "geen rechte lijnen". Vachtkraag (valt uiteen bij 0,71): Jordi: "ja kraag van bibarel overnemen" (pixel voor pixel uit de Bibarel-sprite op de kraagplek).
- r2 (`sprite_r2/`), Jordi: "het patroon van het bovenlichaam en de kleur van het onderlichaam zijn niet meer goed in r2 en de kraag is in r2 helemaal verknald, blurry mess. Het moeten geen effen vlakken zijn". Ronde 3 vanaf r1: bovenlichaam r1, broek crème van r1 met relatieve modeltonen, kraag als losse proef.
- r3 (`sprite_r3/`, broek met modeltonen, kraagproeven); Jordi: "moet ik elke keer dezelfde kritiek gaan geven". Claude: r3 had nog rechte lijnen (onderkant borststuk, zijkanten broek), effen crème vlakken en een kraag die niet leest. Vanaf nu elke ronde vóór Jordi toetsen aan de checklist hieronder.

## Checklist (alle kritiek van Jordi, elke ronde toetsen)
- "geen rechte lijnen" (tuinbroekgrenzen, borststuk, broekspijpen volgen de ronding).
- "Het moeten geen effen vlakken zijn" (gezegd bij de r2-kraag).
- "A maar moet netter" (tuinbroek tot de enkels; vervangen 24 nov: vorm van Gemini r5, tot het kruis, benen bruin, kleuren van r10).
- Kraag: "kraag van r1 was prima" (na de Bibarel-kraagproeven; eerder "ja kraag van bibarel overnemen" en r2 "blurry mess").
- Broek: "broek weer precies hetzelfde fout" (r3: extra modelschaduw, zoals r2) → tinten en verdeling van r1, alleen netter en zonder rechte lijnen.
- Bovenlichaam-patroon en broekkleur van r1 ("niet meer goed in r2").
- "het moet gewoon een tuinbroekvorm zijn, niet met volledig rechte lijnen, het bovenlichaam moet geen pixelblur zijn, gewoon nette vormen, kijk naar het model en zorg voor genoeg kleurtinten en schaduw" (24 nov).
- "ja als de tuinbroek niet zoals het model nagemaakt wordt qua vorm is de sprite niet geslaagd" (24 nov): borststuk, zakje en bandjes 1-op-1 uit het model; alleen de broek over de benen is inkleuren.
- r5: "ik zie al dat die afgekeurd mag worden vanwege dat de tuinbroek nog niet goed is" · "kijk maar beter naar het model" (vergelijking `sprite_r5/tuinbroek_model_vs_r5.png`).
- Jordi daarna: "o wacht ik zie het al" · "het model doet het ook niet goed" · over Gemini r5 (`gemini/r5.png`): "hier wel de juiste vorm, maar niet de juiste kleuren".
- Keuzes (24 nov): benen "Zoals r5" (tuinbroek tot kruis/bovenbeen, benen bruin; enkels vervalt), kleuren "Kleuren van r10".
- "en let op kleurtinten en schaduw" (24 nov, bij r6).
- Tanden wit; ogen zoals Bibarel; neus rood.

- r7 keurder BIJNA → r8 (nieuwe maker, 6 reparaties) BIJNA → r9 (onderbuik) BIJNA → **r10** = r9 + 7 px donkere crème-sikkel onder de hand (Claude, keurderreparatie) = keurder-PASS. Naar Jordi: `sprite_r10/model_r10_8x.png`.

- r10, Jordi: "lichaam ben ik bijna tevredden over, onderin sluit die niet helemaal goed aan en de puntjes in het miden boven lijken 1 pixel teveel naar rechts te zitten. De tanden zijn ook 2 rechthoeken, dat is niet nodig, potlood en staart uitstekend, gezicht verder ook tevreden over, behalve de twee bollen onder en linksonder de tanden, die zijn wat vervaagd, die mogen overlappen over het lichaam. Daarna de helm fixen en nog beter inkleuren/schaduwen etc". Bevroren: potlood, staart.

- r11, Jordi: "tanden goed, helm beter, alleen is teveel 1 rechte horizontale lijn. Evenals aan de rechterkant van de wollen kraag, ook iets teevel 1 verticale lijn. Aan de linkerkant zie ik trouwens dat de bollen ook ietwat afgekapt zijn. De onderkant van het lichaam is nu prima, het zakje ziet er nog een beetje gek uit, dus misschien kan die ook iets minder rechte lijnen en een tint donkerder? Dan heb je aan de bovenkant van de tuinbroek een paar pixels die naar beneden gaan, zou je dat stuk 1 pixel naar links kunnen verschuiven, weet je wat ik bedoel?". Bevroren: tanden, onderkant lichaam (A+B), potlood, staart.

- r12, Jordi: "ja beter, alleen zijn de bollen links opnieuw getekend ipv gewoon bollen zoals in het model, de klep van de helm mag net iets breder" · "en het is niet erg als die klep een klein beetje overlapt".

- r13, Jordi: "top, stuur maar naar de eindkeuring, let op lijnen, schaduwconsistentie, kleurtinten. Ook dat de bollen om het hoofd heen goed gelijnd zijn. Verder onder de staart een paar onnodige pixels".

- r14 (eindkeuring PASS), Jordi: "maar kloppen de vlekjes op het lichama ook met de dragonflycave rgels?" → nee, niet getoetst; ronde r15 toetst elke vachtvlek aan de gids (r.1459–1465).

- r15, Jordi: "ja de hele sprite moet goed gekeurd woren, hij moet consistent zijn met andere sprites".

- r16 (keuring PASS op getallen), Jordi: "ik kan me er toch niet aan ontlenen dat het lijnen en kleurengebruik anders is dan bij andere sprites" · "gen 1 t/m 3 he" (alleen Gen 1–3 als maatstaf; Bibarel zelf is Gen 4) · "dat is geen goed vergelijkingsmateriaal, pak er 1 met een buikvlak" → hoofdreferentie Kangaskhan (Claude koos).

- r17: palet en overgangen naar Gen 3 Kangaskhan (`_gba`; eerdere keuringen gebruikten de Gen 4/5-bestanden). Open: lange binnenlijnen zoals Kangaskhan = nieuwe lijnen, keuze Jordi.

- r17, Jordi: "de lijnen mogen ook iets harder, iets donkerder, kijk naar kangaskhan en ivm daarmee hoe weinig belijnd onze sprite is" · "zelfs het buikvlak bijv" · "er zit iets tussen zwart en heel licht nog he" → r18: meer binnenlijnen (plek uit het model), ook rond het crème vlak, lijntint tussen zwart en licht.

- Jordi (24 nov): Dundragoon, Princadee, Zapacha, Skinguin zijn de beste ("die 4 lijken het meest alsof ze uit een pokemon game komen"); "dus doe een studie naar wat het kleurgebruik zo goed maakt in die sprites en pas het toe op de bibarel evo" → `stijl_gen123/STUDIE_BESTE4.md`, toegepast in r18.

- r18, Jordi: "je hebt sommige dingen nu overfixed, de lijnen moesten niet andere vormen alleen andere kleuren, verder prima wat je hebt gedaan, vind het resultaat nog niet super maar zou niet feedback kunnen geven wat anders moet" · "de kleur hoefde niet per se te veranderen van het geheel, het ging om de overgangen, hoe de sprite eruit zag" → r19 = basiskleuren r16, overgangen r17, donkerdere lijntinten, lijnindeling r17.

## Open
- Welke suggesties (Claude, 23 nov): 1 oranje beiteltanden, 2 staart als troffel, 3 schepklauwen, 4 sjouwt tak/stam of modder tegen de borst, 5 knagend aan een stam, 6 waarschuwingskleuren (geel-zwarte staart), 7 helm van modderkorst/twijgjes.
- Spritefilter (Claude, 23 nov): over 1 (zonder slijtage), 2 (alleen de vorm), 4 (alleen tak/stam), 6 (alleen 1–2 brede banden); af 3 (klauwen 1–2 px), 5 (snuit achter de stam, spaanders = details), 7 (twijgjes te klein, korst leest als muts), modder tegen de borst (bruin op bruin).
- Herkenbaar Bibarel (gezicht, kleuren)?
- Naam, evolutiemethode.
- **Af** (24 nov, Jordi: "helemaal prima, commit maar en push naar main"): `af/bibarel_evo.png` (= `sprite_r19/sprite.png`), op het overzichtsvel. Gaat mee in de opknapronde (TODO "Sprites opknappen").
