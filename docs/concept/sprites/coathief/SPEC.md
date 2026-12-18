> **Naam: Coathief** (vastgelegd; enige naamlijst: `docs/concept/NAMEN.md`; gebruik altijd deze naam)

# Coathief (coati, Dark-starter fase 2): SPEC

Werkwijze: `docs/lessen/SPRITE_WERKWIJZE.md`. Basis en stijl: de goedgekeurde olinguito v2 (`../olinguito_v2/`: SPEC, referenties, `af/olinguito.png`, 3D-poppetje in `silhouet_kolibriemethode/`). Kopie van fase 1: `referenties/fase1_olinguito.png`.

## Gegeven
- **Naam: Coathief** (Jordi, 25 okt). 8 tekens, past (max. 12).
- **Lijn** (POKEMON.md, besloten): olinguito → **coati** → krabbenetende wasbeer; van kleine criminaliteit naar een nobel thema (Robin Hood). **Lange klauwen in elke vorm**, 2 per poot zoals Sandslash/Linoone (USP van de lijn).
- **Type:** de lijn is Dark; de soort staat nog niet in de repo (`src/data/pokemon/species_info/`), data volgt in een aparte taak.
- **Formaat fase 2:** 1100–1550 px, box ±47–53 (FAKEMON_CHECKLIST D1; fase 1 = 1174 px).

## Jordi's woorden (letterlijk)
- (24 okt, olinguito ronde 2) "Misschien een optie om de neus toch in te korten en pas bij de coati evolutie te vergroten."
- (23 okt, POKEMON.md) Olinguito-concept Haakstaart: "de coati-staart eindigt achter zijn rug in een grijphaak: de dief zit in de staart".
- (IDEEEN.md) "kit dat bessen pikt → tiener-bandiet met gestolen toeristentas aan de staart".

## Jordi's woorden (25 okt, stap 1, letterlijk)
- "belangrijk is de lange snuit en de staart incl patroon. Klauwen aan de poten moeten blijven. Coati's in het echt lopen rond in gangs en zijn echt irritant. Als je begint te eten rennen ze op je af en kunnen ze je naar open krabben. Tof van de olinguito moet het lichaam langer worden, de staart mag krullen, zolang het maar dit patroon heeft. We doen geeen gestolen tas oid in beeld."
- "ik neig ernaar om de kleuren van het gezicht in een soort bivakmuts patroon te maken, dus dat het hoofd aantoonbaar zwarter is (op een kring rondom de ogen na), heb 1 in een andere kleur toegevogd maar die toont wel aan hoe hij loopt."
- "Ik wil dat die in een driekwart positie naar je toeloopt alsof die een confrontatie met je aangaat, met 1 poot dus een beetje opgetild in een looppose"
- "nasua nasua doen we" · "de neus moet zwart zijn, bivakmuts idee"
- "het oog moet minder groot. zie referenties" (foto 6–8)
- "maak een A/B/C test van B1. huidige ontwerp, tegenover hoofd met natuurlijke kleuren ipv de bivak en 1 met de vlekken die je voorstelt. Het oog moet in de praktijk niet puur een rode stip zijn, want dat is niet des pokemons, maar kunnen we mogelijk zodra we gaan spriten aanpassen"
- "ik vind c wel tof! ik dacht eraan om het hele oog te omcirkelen, maar wat jij zegt klopt, dit is een echte coati vlek"
- "akkoord, laten we hiermee werken" (silhouet ronde 1)
- "ja en 1 extra keuring, we moeten kijken of de sprite sterker lijkt dan de olinguito, of het logisch is dat die in coathief evolved"
- (over kleur ronde 3b + evolutiekeuring) "vrijwel perfect, alleen de oren lijken aan de bovenkant afgeknipt he, tegenover een donkere achtergrond net wat minder, maar misschien nog een klein beetej aanpassen de oren. Lijfkleur mag warm en klauwen alleen aan de voorpoten. De olinguito heeft een groot hoofd en grote staart, maar als je het vergelijkt met zigzagoon naar linoone lijkt die niet heel gek heel toch? [...] een lachmondje wat er een beetje gek uit ziet. De klauwen idd mag nog aan gewerkt worden, en de staande voorpot ziet er een beetje gek uit. [...] Ik denk niet dat we vlekkeloos de olinguito kunnen verknleine. Kleine kleurreparaties kan je onthouden en evt later met een a/b doen"

## Referenties (`referenties/`)
- `foto1_rots_snuffelend.webp`: kleur, kopvorm, staartringen. `foto2_zijaanzicht_render.webp`: verhoudingen (lang lijf, lange poten, staart).
- `foto3_boom_frontaal.webp`: gezicht frontaal. `foto4_gang_lopend.png`: staart rechtop bij het lopen, gangs.
- `foto6_zittend_kop.png`, `foto7_kop_closeup.webp`, `foto8_zittend_kop_groot.webp`: kop en oog (klein, donker; lichte vlekken boven en onder het oog), staartringen.
- `foto5_witneus_naar_je_toe.webp`: andere soort/kleur, maar de loop naar je toe (pose) en het donkere gezicht met lichte oogkringen.

## Besloten
- Soort: rode neusbeer (*Nasua nasua*): warm roodbruin lijf, donkere onderpoten, geringde staart (licht/donker).
- Kop als **bivakmuts**: zwart, op een lichte kring rond het oog na; **neus zwart**. Oog **klein** (foto 6–8), donker roodbruin (van de olinguito).
- Lange snuit (één oog in beeld), lichaam langer dan de olinguito, staart met ringpatroon (mag krullen), 2 lange lichte klauwen per poot.
- Geen tas of ander voorwerp.
- Pose: driekwart naar de kijker toe lopen, confrontatie, één voorpoot opgetild (diagonale gang).

## Ontwerp (stap 1)
- 3D-poppetje `ontwerp/pop3d_coati.py` (op basis van het olinguito-poppetje); hoekenraster `ontwerp/hoeken.png` (lijf 30/42/54°, kop +10/+22°), Jordi koos **B1** (lijf 42°, kop 52°) als basis voor een kop-test: `ontwerp/kop_abc.png` (A bivakmuts + kring, B natuurlijke kop + vlekken, C bivakmuts + vlekken), wacht op Jordi.
- Oog bij het spriten: geen platte rode stip, maar een Pokémon-oog (bovenlid, iris donker boven/licht onder, glans).

## Bevroren
- **Hoek B1** (lijf 42°, kop 52°) en **kop C**: zwarte bivakmuts met lichte coati-vlekken boven en onder het oog, zwarte neus (Jordi, 25 okt).

## Silhouet (stap 2)
- Bij het verkleinen las de opgetilde poot als staand en verdween de verre voorpoot achter de nabije; daarom in het poppetje: kop 14° omhoog (kijkt de speler aan, poot blijft onder de kop zichtbaar), nabije voorpoot hoger (klauwen vrij van de grond), verre voorpoot en verre achterpoot naar achteren (eigen kolom). Onderlaag: `silhouet/onderlaag_b1c_256.png`.
- Ronde 1: `silhouet/ronde1.txt` / `ronde1_1x.png` / `vel_ronde1.png` (1297 px). Basis = direct verkleind (`direct.txt`, 1303 px, `silhouet_direct.py`); handreparaties alleen in zone 1 (voorpoten x 15–33, y 50–63: 2 hangende klauwen, 2 kolommen lucht tot de verre poot) en zone 2 (nabije achtervoet); 46 px gewijzigd, 0 buiten de zones (`repareer.py`).
- **Silhouet ronde 1 goedgekeurd en bevroren** (Jordi, 25 okt: "akkoord, laten we hiermee werken"): `silhouet/ronde1.txt` = `silhouet/ronde1_1x.png` (1297 px). Alle kleurrondes: alpha-diff 0 hiermee.

## Besluiten na ronde 3b (Jordi, 25 okt)
- Lijfkleur blijft warm (*Nasua nasua*). Klauwen alleen aan de voorpoten, aan **beide** voorpoten (Jordi over ronde 4: "hij heeft nu 1 poot met klauwen en 1 zonder"); silhouet ronde 3 (`silhouet/ronde3.py`, +13 px: 2 klauwtjes aan de staande voet met lucht ertussen (voorstel maker ronde 5), 1332 px).
- Formaat blijft (precedent Zigzagoon → Linoone ×0,97); olinguito niet verkleinen.
- Te doen: oren rond (niet afgeknipt), geen lachmondje, klauwen beter/langer, staande verre voorpoot natuurlijker → silhouet ronde 2 (`silhouet/ronde2.py`, 46 px in 3 zones, 1319 px) + kleur ronde 4.
- **Bewaard voor later (A/B-test):** bovenste vlek een tint terug zodat het oog het helderste punt is; frons/wenkbrauwlijn boven het oog; klauwen bijna-wit zoals de olinguito; sterkere lichtvlekken schouder/heup; familiebrug in oudroze (mondhoek of oorbinnenkant). Bron: `kleur/ronde3/EVOLUTIEKEURING.md`.

## Afgekeurd (niet herhalen)
- Lachmondje (mondhoek omhoog, ronde 3): "ziet er een beetje gek uit".
- Opgetilde voorpoot ver naar links gestrekt met de klauwen vooruit (silhouet ronde 2–3): moet zoals de onderlaag, compact onder de kin met hangende klauwen (Jordi: "nee de voorpoten zijn omgewisseld, kijk maar goed" en bij de krabbel `referenties/krabbel_jordi_voorpoten.png`: "nee dat wordt te scherp dan. [...] Misschien kan je even de twee poten opnieuw met een silhouet maken terwijl de rest hetzelfde blijft, want de rest is helemaal goed").
- **Silhouet ronde 4 goedgekeurd en bevroren** (Jordi: "ja nu klopt ie"): `silhouet/ronde4.txt` (1321 px), voorpoten zoals de onderlaag.
- Kleur ronde 6 week af van de onderlaag (Jordi: "haha maar nu doe je dus weer hetzelfde"; bij het silhouet over de onderlaag: "hier gaat ie goed"; die afbeelding kwam alleen in de chat binnen, het is `silhouet/vel_ronde4.png`, paneel 4). Daarom kleurt ronde 6b de voorpoten pixel voor pixel naar de onderlaag-indeling `silhouet/labels_voorpoten.txt` (o.a. grote crème klauwen ook aan de staande voet, naar voren op de grond).
- Ronde 6c (Jordi, krabbel `referenties/krabbel_jordi_belijning.png`): "het zit hem in de belijning. Ik heb hier een zwarte lijn getrokken die het wat dichter in de buurt doet komen van afbeelding 'onderlaag'. Daar zit de poot ook nog iets meer over de ander heen" → lijn (schaal 6x, gemeten via het oog) als omlijning tussen nabije schouder en staande poot, 7 px (`kleur/ronde6c/lijn.py`).
- Over 6c: "het sluit nog niet helemaal perfect aan. Kijk naar de non sprite. puur alleen de lijn trekken is niet voldoende, moet iets betere afwerking" → ronde 6d (maker): ronde curve, roodbruine bovenarm over de verre poot, gebogen naad naar de donkere manchet, slagschaduw (vergelijking `kleur/ronde6c/onderlaag_vs_6c_zoom.png`). Jordi erbij: "in het origineel zijn de voorpoten ook ietsje dikker" → voorpoten ±1 px dikker, nieuw silhouet `silhouet/ronde5.txt` (1326 px, +5 px, maker ronde 6d).
- Over 6d (krabbel `referenties/krabbel_jordi_belijning2.png`): "het is dichterbij, maar de vorm mag iets geleidelijker aan lopen. Ik heb geprobeerd de lijnen van onderlaa redelijk na te tekenen op 6d" (Jordi: "mijn lijn is een indicatie he, onderlaag heeft de correcte lijn") → ronde 6e volgt de omlijning van de onderlaag (bovenarm breder, rechts bijna recht omlaag tot y ±52, dan een ruime boog naar de manchet op (25,57)).
- Over 6e (krabbel `referenties/krabbel_jordi_belijning3.png`): "bijna, heb nog een nieuwe lijn ter indicatie getekend, mag iets rechter qua vorm, ipv een bolling" → ronde 6f: omlijning op x 31 (y 50–53) i.p.v. de bolling naar x 32, 10 px (`kleur/ronde6f/rechter.py`).
- Jordi gumde op 6f de strook (32, 50–54) weg (`referenties/krabbel_jordi_gum.png`): "heb nu onnodige pixels uitgegumd" → ronde 6g + silhouet ronde 7 (1323 px). Daarna: "de onderkant van de staande voorste poot mag nog wat netter afgewerkt worden, iets minder recht, mag klein beetje naar achter buigen en de klauwen mogen iets netter afgewerkt worden. Misschien kan je dit combineren met de laatste agent check die we altijd doen" → ronde 7 (maker) + verse eindkeuring.
- Over 7b (krabbel `referenties/krabbel_jordi_voorpoten2.png`): "de ene voorpoot is nu wel een stuk groter dan de ander he, plus de vorm van de gebogen poot klopt niet meer. Ik heb weer twee indicatie lijnen getekend, blijf vooral naar de meest linkse kijken, daar zijn de lijnen van de poten echt perfect. De sprites wijken daar telkens net teveel van af. De oren mogen trouwens ook weer zwart worden, bivakmuts idee." → ronde 8: voorpoten cel voor cel overtrekken van de onderlaag op een 64-raster (`kleur/ronde8/overtrekvel.png`), oren zwart.
- Jordi tekende cellen af op het overtrekvel (op 7b, `referenties/krabbel_jordi_overtrek1.png`): "ik heb wat pixels slecht ingekleurd, twee bij de bovenste poot om het uiteinde wat ronder te maken, de rest om de achterste poot wat breder te maken zoals bij onderlaag. Jij moet dan zorgen dat de kleur en shading klopt" → (28,52),(28,53) donker; (32,54–56) en (27,57–58) bij de staande poot.
- Op overtrekvel r8 (`referenties/krabbel_jordi_overtrek2.png`): "je hebt het een beetje aangepast waardoor dit weg kan, rood omcirkelde 3 pixels. Enige wat je dan mag doen is een laatste check met een agent tegenover al onze genoemde richtlijnen om het rond te maken, klauwcheck hoort daarbij" → ronde 8b: (32,54–56) weg, silhouet ronde 10; daarna eindkeuring.
- **Helderheid (Jordi):** "hij moet donkerder tonen dan linoone en furret, want het is een dark type" → niet lichter maken; keurdersadvies "meer licht op schouder/flank" vervalt.
- Mijn interpretaties die niet klopten: verre achterpoot schuin (`silhouet/variant_loop.*`), staande poot vóór de opgetilde (`silhouet/variant_wissel.*`).

## Af (25 okt)
- **`af/coathief.png`** (+ `af/vel.png`) = ronde 9: ronde 8b + 5 klauwpixels uit de laatste keuring (`kleur/ronde8b/LAATSTE_KEURING.md`, BIJNA → AF). Silhouet `silhouet/ronde10.txt` (1315 px), 16 kleuren, luma 80 (tussen Mightyena en Houndour; donkerder dan Linoone/Furret). Jordi: "Enige wat je dan mag doen is een laatste check met een agent tegenover al onze genoemde richtlijnen om het rond te maken".
- Ter info uit de laatste keuring (geen opdracht): staande klauwen lezen als liggende nagels (volgt de onderlaag); hangende klauwen 4–5 rijen (olinguito ±6); staart 11–14 rijen recht omhoog; verre poten nauwelijks donkerder dan nabije.
- Open: A/B-test kleine kleurreparaties (zie boven), frame 2, rug, icoon, shiny, data.
- **Kosten (gemeten uit de sessielogs):** hoofdsessie ±0,40M output + 0,75M nieuwe input; maker (13 rondes) ±0,57M + 3,6M; 5 keurders ±0,4M + 1,0M. Duurste deel: 6 voorpootrondes zonder pixelraster.

## Opknapronde via Gemini (19 nov)
- Jordi: "we gaan coathief fixen, hoeft niet veel gefixed te worden, paar kleine dingetjes" · "nee het is de pose vooral, die is zijwaarts" · "en een wat nettere afwerking" · "het design concept is prima". Pose: zelfde als in oktober, nu echt driekwart. Bijlage: "alleen de sprite die we nu hebben".
- Gemini r1 (`gemini/r1_prompt_v1.png`): "beter, maar hij heeft het hoofd iets teveel aangepast" · "de vorm ben ik wel tevreden mee overigens" · "lijkt meer op een echte coati" · "maar het is de kleur van het oog" · "maar dat kunnen we fixen" · "eigenlijk is die heel goed he".
- Klauwen: "klauwen laten zoals ze zijn, maak de sprite maar. De klauwen zijn juist goed nagemaakt. Je mag dit als nieuwe model hanteren, maar wat gemini nog niet heeft gedaan is goed kleurgebruik/schaduwen etc. Daar mag je meteen mee gaan werkren ipv wachten op mijn akkoord".
- **Nieuw model = r1 (bevroren vorm).** In de sprite: oog rood zoals de oude sprite (`8c2418`/`b04a2c`); oren zwart (Claude stelde voor, Jordi oktober: "De oren mogen trouwens ook weer zwart worden, bivakmuts idee"); kleur/schaduw naar Gen 3; donkerder tonen dan Linoone/Furret.
- Onderlaag: `sprite/natief.png` (pitch 8, 104×124) → `sprite/reduce.py` (2×2, fase 1,1 = Gemini's eigen pixels) → `sprite/onderlaag_rgb.png` (52×62, 1262 px). Oude versie blijft in `af/` tot de nieuwe af is.
- Sprite r3 (`sprite/r3/`): "zeer goed, alleen schaduw/kleur/belijning kan nog beter, doe dragonflycave/gen 3 keuring".
- Over r5: "ik twijfel nog een beetje over het bruine lichaam, die is wel erg effen 2 kleuren, past dat bij alle keuringen en andere gen 3 sprites?" → voorstel (lijf volume: schouder/dij rond, 4e lichte tint, gekartelde vachtgrenzen): "ja doe maar".
- **Af (19 nov): `af/coathief.png` = sprite r7** (Jordi: "akkoord, zet hem maar in af"). Vorm = Gemini r1 (alpha-diff 0 met de onderlaag op 2 hakpixels na), oog rood, oren zwart, 15 kleuren, lijf met volume (schouder/dij, 4e hooglichttint). Keuringen: `sprite/r2/KEURING.md`, `r3/KEURING_DFC.md`, `r4/KEURING.md`, `r6/KEURING.md`. Oude sprite: `af/oud_voor_gemini/`.
