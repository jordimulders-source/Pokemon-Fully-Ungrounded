> **Naam: Flytron** (vastgelegd; enige naamlijst: `docs/concept/NAMEN.md`; gebruik altijd deze naam)

# Vlieglijn fase 1 (vlieg) – SPEC

Lijn (besloten 20 nov): **vlieg → mug, 2 fases** (reguliere vlieg; fruitvlieg en horzel vervallen). Mug = Poison/Electric (Jordi, 22 okt). Vlieg = **Bug/Electric** (Jordi, 20 nov). Naam: Flytron.

## Jordi letterlijk
- 8–10 nov: "Vlieg → mug-lijn: denk ik nog wel een goede"
- 20 nov: "misschien kunnen we fruitvlieg -> huisvlieg -> mug"
- 20 nov: "Waar ze voorkomen is niet belangrijk, we gaan aan het design werken"

## Model
`model/model.png` (20 nov): r8 (ogen, bolle achterlijfvorm, rest) met strepen zoals r7 op het achterlijf (`model/plak.py`: gebogen banden met de r7-tinten). Bevroren ontwerp (Jordi akkoord, 20 nov).

## Toegestane afwijkingen van het model
1. Zes poten in de sprite (Gemini tekende er 4; Jordi: "Gemini kan namelijk niet tellen"). Optie A (Jordi, 20 nov): twee extra verre poten, half verstopt achter de nabije, overgenomen van de bestaande modelpoten in schaduwtint (niet vrij tekenen).

## Rondes
- r1 (`gemini/r1.png`), Jordi: "dit is net beedrill, al lijkt die stiekem best veel op een ingezoomde fruitvlieg haha"
- Jordi over r1 (20 nov, met Beedrill en een fruitvliegfoto erbij): "op zich gaat het al best wel richting een pokemon ontwerp, maar het mist nog iets. De kleuren iets anders. WE hebben hier beedrill en een fruitvlieg en het lijkt bijna ongelukkig veel op elkaar, dus ik moet ook even nadenken"
- Jordi (20 nov) na r1: "vleugels plat naar achteren en amber kleur, laten we de ogen paars maken. En we doen nog een feature waardoor het meer op een pokemon lijkt, de poten komen schokken vanaf, dus die maken we iets meer zoals stroomkabels" → `gemini/PROMPT_r2_nieuw_gesprek.md`
- r2 (`gemini/r2.png`), Jordi: "ik denk niet dat we een fruitvlieg en huisvlieg voldoende van elkaar kunnen gaan onderscheiden"
- Jordi (20 nov): "correct, dus we doen 2 fases, ook de horzel maken we niet onderscheidend genoeg. Met een reguliere vlieg komen we met wat meer zwart ook weg in het ontwerp. De elektriciteitskabels als poten wil ik graag wel behouden, dat is tof"
- Jordi (20 nov): "en we kunnen misschien ook een elektrisch apparaat motief in de vlieg ogen verwerken"
- Jordi (20 nov) over LED-ogen: "ja led lampjes zijn tof"; patroon: "B zou ik wel tof vinden denk ik" (B = de brandende lampjes vormen een expressie, zoals robotogen op een scherm)
- Keuzes (20 nov): expressie **blij** (^ ^), lampjes **paars**, lijf **amber + zwart** → `gemini/PROMPT_r3_vlieg.md`
- r3 (`gemini/r3.png`), Jordi: "ok dit is een begin, ik vind het lichaam wat te harig, dat vertaalt sws niet goed naar een sprite, de posities van de vleugels zijn nog niet zo goed. Het oog heeft die niet perfect gedaan zoals je vroeg, denk dat de oogstrepen ook dikker mogen, zijn zn voelsprieten normaal ook niet groter? Daarnaast mag het zwart geel gestreept, amber gaat weg"
- Jordi (20 nov): "en de poten moeten wat groter denk ik, om het naar een sprite te vertalen"
- Jordi (20 nov): vleugels "mea culpa, behoud maar zo"; "Poten moeten ietsje dikker, anders worden het 1 pixel lijnen. Strepen alleen op het achterlijf, daarvoor maar zwart doen dan?" → kop/borststuk zwart, achterlijf zwart-geel gestreept; voelsprieten kort zoals een echte huisvlieg (niet gewijzigd) → `gemini/PROMPT_r4.md`
- r4 (`gemini/r4.png`), Jordi: "beter, hij hoort alleen geen mond te hebben en het oog idee werkt nu niet, je wilde de led lampjes zwart maken? Dan moeten we misschien het hoofd een andere kleur geven?"
- Jordi (20 nov): "de kabels vloeken nu wel met het achterlichaam, dus misschien moeten we het achterlichaam ook aanpassen"
- Jordi (20 nov): "kop wordt grijs dan"
- Jordi (20 nov) "akkoord": achterlijf grijs met een paar grote zwarte vlekken (donkere middenlijn + 2–3 vlekken per kant, vereenvoudigd huisvliegpatroon; exacte vlekken zet de maker), vleugels lichter (bijna wit, koel blauw) → `gemini/PROMPT_r5.md`
- r5 (`gemini/r5.png`), Jordi: "wat vind je ervan"
- Jordi (20 nov) na de ontwerpanalyse van r5: "ja het klopt wel wat je zegt. Laten we er een bug/electric van maken, misschien dat we wel nog iets meer de robotische kant op moeten en dan het ontwerp iets gladder/mechanischer konnen maken om hem uniek te maken. Ik zie ook dat gemini de poten neit goed heeft geteld" → `gemini/PROMPT_r6.md`
- r6 (`gemini/r6.png`), Jordi: "laten we het achterlijf ook iets mechanischer maken en de vleugels misschien ook wel, ietsje scherper. De kabelpoten zijn eigenlijk nog niet echt mooi he, misschien moeten we dat iets meer in vorm doen, hoe doet xurkitree dat?"
- Jordi (20 nov) over het kabelvoorstel naar Xurkitree (ronde kabel met glans, ringen bij de knieën, voeten = twee koperdraadjes, geel lijntje weg): "ja zo, schrijf r7 maar" → `gemini/PROMPT_r7.md`
- r7 (`gemini/r7.png`), Jordi: "kijjk nu begint het op een pokemon te lijken. Het achterlichaam is alleen nog iets teveel bij en te weinig vlieg met dat scherpe uiteinde, hoort dat? Als dat nog boller kan dan zijn we er wel denk ik, wat vind jij?" → `gemini/PROMPT_r8.md`
- r8 (`gemini/r8.png`), Jordi: "Ogen zijn beter, stippen minder mooi dan strepen, lichaamsvorm wel goed, kan je die twee op elkaar plakken en hebben we dan een model? Ik tel wel maar 4 poten, maar gemini gaat dat niet meer beter doen"; "Gemini kan namelijk niet tellen" → `model/model.png`
- Jordi (20 nov): "akkoord, A, begin maar met de sprite" → model bevroren; zes poten via optie A: twee extra verre poten, half verstopt achter de nabije (rest zoals het model)
- Jordi (20 nov) over sprite r1: "linkerkant hoofd en oog mag wat ronder"
- Sprite r1–r2 op 42 px: ronde kop en gebogen kabels gaan verloren. Maatvergelijking `maat/maten.png`. Jordi (20 nov): "50px akkoord. Omdat het maar 2 fases is kan die ook prima op lvl 30 pas evolueren ofzo" → sprite ±50 px breed; evolutie rond lv 30 (data later)
- Jordi (20 nov) over sprite r4: "de achterste poten kloppen niet"
- Jordi (20 nov): "staan allebei naar rechts"
- Jordi (20 nov) over sprite r5: "de poten staan niet goed, maar dit lijkt me een ideaal moment voor een gemini ronde" → `gemini/PROMPT_r9_poten.md`
- Gemini r9 (`gemini/r9.png`), Jordi: "ok de achterpoten zijn gefixed, maar de achterste middelste poot twijfel ik nog over?"
- Jordi (20 nov): "nog 1 keer prompten om te kijken of het gemini lukt, met de versie die we net kregen" → `gemini/PROMPT_r10_verre_middenpoot.md`
- Gemini r10 (`gemini/r10.png`), Jordi: "nee dit gaat fout, kijk maar of jij het kan oplossen" → poten uit r9 in de sprite overnemen, verre middenpoot zelf oplossen (optie A: achter de nabije middenpoot, omlaag)
- Jordi (20 nov) na de vondst dat r9 alleen een extra donkere poot toevoegde: "ja 1 extra achterpoot is dus toch gewoon achterpoten gefixed?" → r9-poot wordt de verre achterpoot (sprite r7)
- Jordi (20 nov): "we missen alleen 1 duidelijke middelste poot"
- Jordi (20 nov) over r7: "lol mijn instructies waren fout, we missen aan de voorkant een poot, die kan netjes tussen de twee poten in en mag de achterpoot overlappen waar dat nodig is" · "dus ik bedoel voor rechts" · "moment"
- Jordi (20 nov), krabbel `sprite_r7/krabbel_jordi.png`: "geel mag weg en rood is ruwweg waar we een poot missen"
- Jordi (20 nov): "met geel bedoel ik dus dat stukje naast de voorpoot he"
- Jordi (20 nov) over sprite r8: "de poot mag iets hoger uit het lichaam komen, de rest is prima" → r9: alleen aanzet nieuwe poot hoger; rest (ook r9-restanten) bevroren
- Jordi (20 nov): "je laat het als zwevend voetje staan, maar kleurt en schaduwt het zodanig dat het echt als twee losse poten zien"
- Jordi (20 nov) over r10, krabbel `sprite_r10/krabbel_jordi_r10.png` (horizontale kabel onder het achterlijf omcirkeld): "nu valt dit stuk me op, is dit biologisch kloppend? Het zwevend voetje moet donkerder qua schaduw" → r11: voetje donkerder (index 8 vrijgemaakt als diepe koperschaduw)
- Jordi (20 nov): "A" → r12: horizontale kabel onder het achterlijf weg; achterpoot komt onder de voorkant van het achterlijf vandaan
- Jordi (20 nov): "de eerste voorpoot rechts begint ook wat te hoog in het lichaam?" → r13: nabije middenpoot (x27–30) begint onder het borststuk i.p.v. op rij 37
- Jordi (20 nov) over r13: "verder mogen de voorpoten links misschien allebei een klein beetje naar achteren voor de verhouding? Of klopt die zo? Kijkens rekenkundig. Darnaast heeft elke poot een soort min teken wat niet heel netjes eruit ziet. De aansluiting van de poten mag ook iets minder met rechte lijnen. Er zit een zwart vak van 4 pixels boven het rechter oog en zijn d eogen wel duidelijk ledlampjes zo?"
  - Meting Claude (r13): kop x8–23, borststuk x21–33, achterlijf vanaf x35. Aanzet voorpoten x19–23 (onder de achterkant van de kop), middenpoot x28–31, nieuwe poot x33–36, achterpoot x39–42. Voeten op x9–13, 17–20, 32–37, 40–45, 47–52: gat tussen verre voorvoet en middenvoet 15 px, de andere ±7 px. Voorpoten 2–3 px naar achteren = aanzet onder de voorkant van het borststuk, gat ±12 px.
- Jordi (20 nov) over r14: "L2, maar het rechter oog is nu te hoekig, niet meer mooi rond. Plus waar de poten op het lichaam aansluiten mag iets smoother, minder rechte lijnen" (ringen A/B en welk zwart vak: nog open)
- Jordi (20 nov): "ringen a, zwart vak is weg maar je hebt de vorm van het rechteroog veranderd"
- Jordi (20 nov) over r15: "kleurgebruik in rechteroog moet beter, schaduw, etc, hoe je het led effect creeert" · "Aansluiting van de poten is niks verbeterd"
- Jordi (20 nov) over r16: "p1 ok, maar het zijn nog steeds akllemaal rechte lijnen, die mogen iets schuiner. Oog o2"
- Jordi (20 nov) over r17, krabbel `sprite_r17/krabbel_jordi_r17.png`: "de pixels in deze lijn lezen op een afstand als een rechte lijn, dat is waar eerst de buis zat, die moeten consistenter met de rest van de sprite"
- Jordi (20 nov) over r18: "1 issue nog, de linkerpoten zitten iets te ver naar voren nog" (borststuk hoger: niet beantwoord, dus niet gedaan)
- Jordi (20 nov), `sprite_r19/krabbel_jordi_r19.png`: "p2, de rood gestipte pixel weg en dan naar de schaduw/kleurtinten/belijning/dragonflycave etc eindkeuring"
- Jordi (20 nov) na eindkeuring r21: "tussen de 2 vleugels moet nog wel een duidelijker verschil zitten" (keuze lichter zwart en blauwe reflectie nog open)
- Jordi (20 nov): "misschien lijn met lichte kleur"
- Jordi (20 nov) over r22: "je hebt de vleugel verkleurd / dadt was niet de taak" · "de lijn tussen de vleugel in is het enige wat je moet veranderen" · "zodat ze los van elkaar zijn" · "niet de hele vleugel herkleuren" → r23: alleen de lijn (12 resp. 21 px), vleugels verder als r21
- Jordi (20 nov) over r23 L12 (krabbel `sprite_r23/krabbel_jordi_r23.png`, rode streepjes op rechte lijnen): "top, ik vind dat er nog wt teveel rechte lijnen in het ontwerp zitten, als je dat kan fixen en alles wat smoother, geleidelijker kan maken, en nog een definitieve kleur/schaduw ronde kan doen, dan is die klaar. Niks hertekenen, behalve wat pixelwerk om rechte lijnen iets minder recht te maken"
- Jordi (21 nov): "24 akkoord" → **af**: `af/flytron.png` (= sprite_r24, normaal zwart), op het overzichtsvel als "Robotvlieg".
