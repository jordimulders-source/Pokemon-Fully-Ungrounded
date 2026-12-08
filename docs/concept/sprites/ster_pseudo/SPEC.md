# Ster → supernova → zwart gat (tweede pseudo, Dragon/Cosmic)

Alle citaten en besluiten: `docs/concept/IDEEEN.md` → "Ster → supernova → zwart gat".

## Vast (Jordi, 29 nov)
- Dragon/Cosmic, alle drie de fases. Wyvern; fase 3 "echt een complete wyvern", fases ervoor "met gradaties" ernaartoe.
- Fase 1 blauw-wit. Alle fases "echt al kosmisch/buitenaards".
- Buitenaards: ogen zonder pupil, geen gewone mond of een gloeiende mond, glad lijf zonder schubben, zweven. Géén sterrenhemel in de vliezen ("in een sprite niet te tonen").
- Ideeën van Claude die Jordi "zien zitten" (geen detailbesluiten): kleurverloop blauw-wit → rood/oranje/paars → zwart met oranje schijf; vleugeltabel (voorpoten met vliezen → gescheurde halve vleugels → volle vleugels); fase 3 met horizon in de borst, accretieschijf, jets.

## Volgorde
Fase 3 eerst (voorstel Claude), dan fase 1 en 2 ernaartoe laten groeien.

## Fase 3 (zwart gat): model bevroren (29 nov)
- Model = `fase3_zwart_gat/model/model.png` (= Gemini r5: r3b met kopscherven (r4) en zonder mond). Jordi: "verder vind ik hem prima"; r5 zonder opmerkingen doorgestuurd.
- Jordi letterlijk per ronde: r1 "iets teveel een charizard vorm, het zwart gat wordt nog niet heel lekker uitgebeeld"; r2-richting "outer wilds achtig, wat gewoon een kern is die alles om zich heen opzuigt, zonder ring", "het lijf is het zwarte gat", "Het silhouet is teveel charizard"; vleugels "nog niet cyber genoeg" (= "buitenaards/kosmisch"); r3b "duidelijk beter door de vleugels", "de kopstekels zijn ook nog teveel charizard"; kopstekels "scherven net als de vleugels"; r4 "onnodig een mond toegevoegd".
- Ontwerp: zwarte bol als romp met spiraal oranje → blauw-wit naar de kern, blauw-witte rand; zwevende scherven als vleugels en achter de kop; oranje ogen zonder pupil, geen mond; twee poten, staart met lichtblauw-witte spies; zweeft; 3/4 naar links.
- Fase 3 = eindvorm pseudo: volle 64-px-maat. Sprite: model overnemen (zie SPRITE_KERN), aandachtspunten: losse scherven leesbaar houden (niet samenvoegen), zwarte kern niet laten opgaan in de omlijning (blauw-witte rand behouden), dunne staartspies.
- Sprite r4b (keurder PASS). Jordi: "ik vind hem zelf ook al erg netjes alleen het gezicht is nog niet netjes rond" → in de eindkeuring de kopomtrek rond naar het model.
- Jordi over het gezicht: "de vorm van het model mag daar iets meer terug komen".
- Jordi over ek1: "de hoofdvorm is nog steeds nie rond genoeg" → ek2: kop als geheel uit het model (varianten).
- Jordi over ek2a/ek2b/ek1 (letterlijk): "ze zijn allemaal nog niet goed, ook omdat de mond te hoekig is. Kijk naar het model, hetzelfde geldt voor de platen, daarvan zijn er ook een stel niet smooth diagonaal. De vormen in het model zijn leidend, dat het niet pixel voor pixel overgenomen kan worden is niet erg" → ek3: vormen (kop, mond/snuit, scherven) als vloeiende pixellijnen naar het model.
- Jordi over ek3: "ne edit is hem! eindkeuring?" → ek3 = vorm bevroren; eindkeuring op ek3 (alleen tinten/lijnen), dij-ronding als losse variant.
- Jordi over ek4/ek4_dij: "ze zijn bij beide nog wat hoekig, de staart heeft ook nog 1 lange horizontale lijn die smoother mag" → ek5.

## Fase 1 (ster): richting (Jordi, 4 dec)
- Jordi koos uit de voorgestelde opties: romp "heldere bol" (gladde blauw-witte bol die van binnenuit straalt, nog zonder barsten); houding "op twee poten" (zelfde bouw als fase 2 en 3, kleiner en jonger); vleugels "kleine vliezen aan voorpoten"; kop "gladde kop".
- Prompt r1: `fase1_ster/gemini/PROMPT_r1.md` (twee achterpoten + voorpootjes met vlies, diepblauwe ledematen, lichtblauwe ogen, geen mond en ±40 px zijn ingevuld door Claude, niet door Jordi).
- Fase 2 (supernova) staat af op branch `claude/upbeat-ptolemy-2pfj01` (nog niet in main); model daar: `fase2_supernova/model/model.png`.

## Fase 1 (ster): model bevroren (6 dec)
- Model = `fase1_ster/model/model.png` (= Gemini r8: r2 met de vleugel in sterlicht-materiaal). Jordi: "bouw deze maar".
- Rondes: r1 kop bal + vleermuisvleugel; r2 kop met snuit (Jordi koos later deze kop: "ik wil het hoofd zoals bij het 2e model"); r2-vleugel "Te dierlijk" → lichtvlies; r3 vliezen weg; r4 "Hoofd minder, deze heeft ook een mond. Vleugel wel goed maar te laag en horizontaal"; r6 kop "te dolfijn/zeehond achtig", "vleugels wel goed"; r7 "het hoofd is echt slecht weer"; plakmodel r2+r6 "prutswerk".
- Sprite: Jordi (6 dec): "binnenkant van de vleugel is typisch gemini té high def, dus daar mag je afwijken qua kleur etc".
- Natief raster: getekende pixels 15,355 px (1,5 × Gemini-raster 10,24) → 66×66, dier ±39×35 px (`fase1_ster/sprite_r1/natief.png`, `natief2.py`); dat is meteen de spritemaat.
- Sprite r1–r3 (maker; r3 keurder PASS, `keuring_r3/KEURING.md`), naar Jordi.
- Jordi over r3 (7 dec): "ja er zijn nog iets teveel rechte lijnen en de bol is niet netjes helemaal recht, wijkt soms een beetje af. Plus de onderkant van de vleugel klopt qua kleur niet helemaal met de bol. Het model gaat daar iets geleidelijker qua kleur over, staart heeft een iets te rechte lijn, plus het hoofd is net iets teveel ingedeukt, maar dit zijn allemaal hele kleine wijzigingen nog maar. Let ook op de nek, die gaat nog niet helemaal netjes over" → r4.
- Jordi over r4: "In de staart zit nog een rechte lijn bovenop wat niet moet. Het hoofd is ook te rechthoekig" → r5.
