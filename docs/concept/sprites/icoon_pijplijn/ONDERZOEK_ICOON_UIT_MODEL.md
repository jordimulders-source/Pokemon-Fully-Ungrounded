# Onderzoek: iconen rechtstreeks uit het model (7 dec)

> **VERVALLEN als werkwijze (16 dec).** Alleen naslag. De enige methodiek voor iconen is `docs/lessen/ICOON_WERKWIJZE.md`; spreekt dit bestand die tegen, dan geldt ICOON_WERKWIJZE.

Vraag (Jordi): "laten een agent eens onderzoeken of het mogelijk is om iconen te bouwen gewoon vanuit het model en zo ja, voor hoeveel pokemon dat zou werken, ze hoeven niet perfect zijn zoals gen 3 iconen, maar gewoon netjes" · "en dan bedoel ik dat ze vertalen zoals de al goedgekeurde iconen".
"Het model" = wat er per soort al is: de goedgekeurde front en het Gemini-bronmodel waar de front uit gemaakt is. Geen nieuwe Gemini-ronde, niets getekend (§0 nr. 1).

## Kort antwoord
**Netjes (6–7/10, "zoals de goedgekeurde iconen") lukt niet rechtstreeks uit het model.** Wat wel lukt: bij compacte vormen (voorwerp, bol, lang lijf zonder lange ledematen, massieve viervoeter) een herkenbaar icoon van ±5/10: geen balletje, geen breuken, wel lo-fi. Bij slanke viervoeters, tweevoeters en vogels met gespreide vleugels blijft het 2–4/10, zoals in tests B, 2++ en G+ slank. Het Gemini-bronmodel geeft nergens een beter icoon dan de front (gelijk of slechter); de front is de betere bron.
De reden staat in stap 1: elk goedgekeurd icoon van een slanke soort heeft een **bron die al andere verhoudingen of een andere hoek heeft** dan de front (route 1: het Game Freak-icoon; Princadee: kijkhoekmodel; Cholucha/Hexpress: Gemini-icoonmodel; Zapacha en Shuppetto: met de hand). Alleen compacte fronts zijn rechtstreeks verkleind en goedgekeurd (Gumfish, Pincurchin; Cuyby via een driekwartmodel op frontmaat). Een script kan die verandering van verhoudingen en hoek niet maken zonder te tekenen.

## Stap 1: hoe vertalen de 17 goedgekeurde iconen?
Gemeten met `icoon_pijplijn/onderzoek_stap1.py` op front (frame 1) en `icoon/af/icon.png` frame 1. S = icoonhoogte / fronthoogte; opp x en breed x = t.o.v. gewone verkleining met S; IoU = silhouet van de verkleinde front tegen het icoon (beste van gewoon/gespiegeld).

| Soort | Bron van het icoon | vul front → icoon | S | opp x | breed x | IoU | kleuren | recht / trapjes |
|---|---|---|---|---|---|---|---|---|
| Zapacha | met de hand | 0,47 → 0,57 | 0,45 | 1,07 | 0,88 | 0,70 | 7 | 0,10 / 55 |
| Cuyby | route 3: Gemini-driekwart op frontmaat, schrap 0,55 | 0,78 → 0,86 | 0,52 | 1,11 | 1,00 | 0,90 | 9 | 0,36 / 36 |
| Princadee | route H: kijkhoekmodel (natief 38×46), k 2,07 + 13 gelogde fixes | 0,42 → 0,59 | 0,34 | **1,69** | 1,21 | 0,57 | 11 | 0,06 / 61 |
| Cholucha | G+: Gemini-icoonmodel (natief 58×59), k 2,36 | 0,60 → 0,63 | 0,38 | 1,41 | 1,35 | 0,77 | 10 | 0,51 / 34 |
| Hexpress | G+: Gemini-icoonmodel, k ±2,4 | 0,63 → 0,65 | 0,38 | 1,05 | 1,03 | 0,86 | 8 | 0,13 / 51 |
| Shuppetto | met de hand op maten (vóór het verbod) | 0,59 → 0,52 | 0,38 | 0,97 | 1,09 | 0,67 | 6 | 0,23 / 37 |
| Pincurchin | front exact 2× + schrap 0,9, gezicht uit het originele icoon | 0,51 → 0,61 | 0,45 | 1,10 | 0,92 | 0,84 | 7 | 0,11 / 68 |
| Gumfish | front ×0,54 | 0,58 → 0,62 | 0,52 | 1,11 | 1,04 | 0,86 | 6 | 0,29 / 49 |
| Staryu r. | route 1 | 0,58 → 0,61 | 0,40 | 1,09 | 1,02 | 0,87 | 6 | 0,18 / 45 |
| Starmie r. | route 1 | 0,63 → 0,68 | 0,35 | 1,12 | 1,04 | 0,81 | 6 | 0,00 / 62 |
| Oddish r. | route 1 | 0,54 → 0,61 | 0,54 | 1,06 | 0,95 | 0,78 | 7 | 0,14 / 59 |
| Grimer r. | route 1 | 0,59 → 0,56 | 0,45 | 0,97 | 1,02 | 0,67 | 6 | 0,14 / 61 |
| Muk r. | route 1 | 0,60 → 0,69 | 0,48 | 0,97 | 0,84 | 0,62 | 7 | 0,20 / 53 |
| Abra r. | route 1 | 0,45 → 0,54 | 0,43 | 1,33 | 1,12 | 0,60 | 4 | 0,34 / 48 |
| Mr. Mime r. | route 1 | 0,36 → 0,68 | 0,31 | **1,99** | 1,05 | 0,47 | 5 | 0,14 / 59 |
| Silicobra r. | route 1 | 0,65 → 0,65 | 0,49 | 0,94 | 0,95 | 0,76 | 9 | 0,36 / 51 |
| Poliwag r. | route 1 | 0,54 → 0,59 | 0,41 | 1,11 | 1,01 | 0,73 | 10 | 0,07 / 49 |

**De vertaling in regels** (wat Jordi heeft goedgekeurd):
1. **Het icoon is altijd massief**: vulgraad 0,52–0,69 (mediaan 0,61), wat de front ook is (0,36–0,78).
2. **Compacte front (vul ≥ 0,55, IoU ≥ 0,76): bijna gewone verkleining.** Oppervlak ×0,95–1,12, breedte ×0,95–1,05, zelfde pose (Gumfish, Hexpress, Staryu, Starmie, Silicobra, Cuyby, Pincurchin). Hier is "rechtstreeks uit de front" al goedgekeurd (Gumfish, Pincurchin).
3. **Slanke front (vul < 0,55): het icoon krijgt ×1,3–2,0 meer massa en een andere opbouw** (IoU 0,47–0,70): Princadee ×1,69 (kijkhoek van boven, vleugel dicht), Mr. Mime ×1,99 (benen en armen ingetrokken), Abra ×1,33, Cholucha ×1,41. Kop groot (kopgroep 0,37 → 0,57 van de hoogte, `REGELS_PER_BOUW.md`), poten en armen korte dikke blokjes, uitgespreide delen dicht. Die massa komt **nooit** uit de front zelf: altijd uit een andere bron (GF-icoon, Gemini-model met andere verhoudingen of hoek, of de hand).
4. **Factor uit het model is klein**: de goedgekeurde iconen uit een model zijn gemaakt met k 1,9–2,4 vanaf een natief model van 38–59 px dat al icoonverhoudingen heeft. Een front van 60–64 px vraagt k 2,5–2,7; daar verdwijnen poten, snuit en oog (§0 nr. 2).
5. **Kleur**: 4–11 kleuren (mediaan 7), palet op de hoofdkleur, grote vlakken met 1–2 tinten, rand 100 % index 15 bij alle niet-handgemaakte iconen.
6. **Wat wegvalt**: kleine herhaalde details (Shuppets, draden, belletjes, waaierveren van Princadee), alles van 1 px; herkenningstekens blijven als vlak (Pincurchin-mond 1-op-1 uit het originele icoon, ringstaart).
7. **Rondheid is geen harde voorwaarde gebleken**: Cholucha (0,51 / 34), Cuyby (0,36 / 36) en Shuppetto (trapjes 37) zijn goedgekeurd ondanks C4 NEE; herkenbaarheid en "niet negatief opvallen" wegen zwaarder (§1).

## Stap 2: aanpak (script `icoon_pijplijn/onderzoek_um1.py`)
Doel: de punten van stap 1 die een script zonder tekenen kán leveren, anders dan de mislukte pogingen:
- **Geen vervaging**: front 1-op-1 (de 3×3-mediaan van `o_naar_icoon.py` bij pitch 1 is omzeild); het Gemini-model per blok op de meest voorkomende kleur (geen mengranden), daarna gekwantiseerd naar de frontkleuren (onderlaag, `GEMINI.md`), zodat front en model dezelfde kleurkeuze krijgen.
- **Kop groter zonder naden**: een doorlopende lens (vergroting 1,35 in het midden van de kop, 1 op twee kopstralen afstand). Anders dan test B/2++ (losse onderdelen met eigen factor) breekt het silhouet niet. Eén factor h = v ook lokaal (§0 nr. 5).
- **Reductie met overbemonstering** (6×6 monsters per icoonpixel, dekking ≥ 0,4 zodat dunne delen iets voller worden), donker wint bij ≥ 28 %, oogvak met pupil, minst hoekige van 12 varianten (hoogte × rasterfase).
- **C1 op icoonniveau**: een strook die na het omlijnen alleen lijn is, wordt 1 px breder naar buiten en krijgt binnenin de kleur van het deel (gelogd in `rapport.txt`).
- `kleur.py` met het palet met de hand op de hoofdkleur (`vast` per soort, reden in config), hele rand 15, frame 2 met `frame2.py`.
Eerlijk: dit komt in de kern neer op **de front met één factor verkleinen** (§0 nr. 2, test G+ slank), met een lens en dikkere strookjes erbij. De controle zonder lens (`um1/controle_m10/`) verschilt weinig: de lens maakt de kop zichtbaar iets groter (Coathief, Kiskiddo), maar haalt bij lange of rechtopstaande figuren lang niet de kopgroep van 0,57 en verandert niets aan pose en hoek.

## Stap 3: proef op 6 open soorten
Uitvoer: `<soort>/icoon/um1/` (uit de front: `icon.png`, `rapport.txt`, `config.json`; uit het Gemini-bronmodel: `um1/model/`; controle zonder lens: `um1/controle_m10/`). Vel: `icoon_pijplijn/onderzoek_uit_model_vel.png` (`onderzoek_um1_vel.py`).

| Soort | Bouw (vul) | Bronmodel | Front: A / B / cijfer | Model: cijfer | Grootste punten |
|---|---|---|---|---|---|
| Coathief | slanke viervoeter (0,39) | `coathief/gemini/r1_prompt_v1.png` | twijfel / nee / **4** | 3 | lange zwarte snuit wordt een grijs stompje, plat bruin, poten blokjes; model: staart verliest de ringen |
| Mr. Prime | tweevoeter rechtop (0,45) | `mr_prime/gemini/r9.png` | nee / nee / **2,5** | 2 | grijze kluwen, gezicht een wit vlak met een balk, hoed en stok onleesbaar, 28×28 |
| Dundragoon | lang lijf, zwevend (0,48) | `dundragoon/referenties/gemini_gekozen_r7.png` | ja / twijfel / **5,5** | 5 | herkenbaar (geel/blauw, ringoog, vleugels, boor), C1–C5 groen; kop klein, lijf dun |
| Cryomet | voorwerp (0,54) | `ijskomeet/referenties/gemini_gekozen_r7.png` | ja / twijfel / **5** | 4,5 | ijsbol + paarse staart; staart gespikkeld, ogen nauwelijks zichtbaar, C4 NEE |
| Capybarrel | massieve viervoeter (0,66) | `capybarrel/referenties/model_r3.png` | ja / twijfel / **5** | 3 | capibara met ton herkenbaar; hoekig (0,35 / 38), kop niet groter; model: kleur valt op de tonkleur |
| Kiskiddo | vogel, gespreide vleugels (0,47) | `hatun_runa/referenties/model_gekozen.png` | nee / nee / **3** | 3 | vleugels als losse punten, kop en masker onleesbaar; echte vogeliconen klappen de vleugels in |

Cijfers en A/B: eigen strenge keuring van Claude op 8× en 1× tussen echte iconen (Zigzagoon, Nickit, Mr. Mime, Mr. Rime, Dunsparce, Cryogonal, Solrock, Lunatone, Bidoof, Mudbray, Pidgeotto, Taillow, Fletchinder, Staravia), met C1–C8 uit de rapporten. **Een verse keurder-agent was in deze sessie niet beschikbaar** (geen agent-gereedschap); de coördinator moet die keuring nog laten doen vóór Jordi (§0 nr. 26). Geen enkel icoon haalt de lat van 6–7/10; niets is ter goedkeuring.
Front tegen model: model nooit beter. Gemini-bronmodellen zijn hertekeningen op frontmaat met dezelfde pose en hoek (zoals al bleek bij G+ slank en test V); na het terugbrengen naar de frontkleuren verliezen ze details (Coathief-ringen) of krijgen ze verkeerde kleuren (Capybarrel).

## Stap 4: voor hoeveel soorten werkt het?
118 open soorten (WACHTRIJ, kolommen Vorm en Route/blok):

| Groep | Aantal | Oordeel | Onderbouwing |
|---|---|---|---|
| route 1 (eigen route, origineel icoon omkleuren) | 7 | n.v.t. | al bewezen |
| massief voorwerp (13), rond (4), slang (2), liggend (5), zwevend (5) | 29 | **met kanttekening**: herkenbaar, ±5/10 | zelfde soort vorm als Gumfish/Pincurchin/Hexpress (compact, IoU front–icoon ≥ 0,76); proef Cryomet 5. Kanttekening: lo-fi, ogen en fijne patronen vallen weg, haalt zonder nawerk de 6–7 niet |
| slank voorwerp | 9 | **met kanttekening, onzeker** | Cryomet 5; satelliet- en zandloperlijnen hebben antennes/stokken die stompjes worden |
| slank zwevend met lang lijf | (deel van 9) | met kanttekening | Dundragoon 5,5; de andere zwevers (Soulibri, Buzzquito, Kunturay, Picaraio) hebben gespreide vleugels: nee |
| massief viervoeter | 4 | **met kanttekening** | Capybarrel 5 (hoekig, kop te klein) |
| massief rechtop | 25 | **nee, waarschijnlijk** (niet geproefd) | stap 1: rechtop vraagt kopgroep 0,38 → 0,58; de lens haalt dat niet. Compacte rechtopstaande (Sloshie, Gnomini) kunnen dichter bij groep 2 komen |
| slank rechtop | 13 | **nee** | Mr. Prime 2,5; eerder Kadabra (2++) en Abra/Mr. Mime hadden een andere pose nodig |
| slanke viervoeter | 12 | **nee** | Coathief 4; eerder Zapacha/Coathief in B, 2++, G+ slank 3–4 |
| slank liggend (vogels e.d.) | 4 | **nee** | Kiskiddo 3; Princadee lukte alleen via het kijkhoekmodel |
| slank zwevend (vleugels), slang, geen fiche | 8 + 3 + 3 | **nee / onzeker** | gespreide vleugels en dunne lijven zoals Kiskiddo |

Telling: **±29–38 soorten "met kanttekening"** (compact; ±5/10, herkenbaar maar niet netjes), **±29 onzeker** (massief rechtop/viervoeter, niet of nauwelijks geproefd), **±45 nee** (slank met ledematen, vleugels of rechtop), 7 route 1. **Netjes (6–7/10) rechtstreeks uit het model: aangetoond voor 0 van de 6 proefsoorten.**

## Eerlijk antwoord
Nee, niet "netjes zoals de goedgekeurde iconen". Die vertaling (meer massa, grote kop, andere hoek of pose) zit bij elk goedgekeurd icoon van een slanke soort in de bron, niet in het verkleinen; rechtstreeks uit front of Gemini-bronmodel blijft het een verkleining met één factor, en die is voor slanke vormen al drie keer afgewezen (§0 nr. 2, 23, 27). Wat wel kan: voor compacte vormen (±30–40 soorten) een herkenbaar icoon van ±5/10 zonder Gemini, als onderlaag of als "simplistische versie" (Jordi over Cryomet: "desnoods wordt dat maar gewoon een simplistische versie"). Daarboven komen is alleen gelukt met een bron die al icoonverhoudingen heeft (route H/G+) of met handwerk.

## Wat Jordi op het vel moet beoordelen
1. Zijn de compacte proeven (Dundragoon, Cryomet, Capybarrel uit de front) "simplistisch maar oké" genoeg voor die ±30–40 soorten, of te lo-fi (dan blijft route H/G+ nodig)?
2. Bevestigen dat slanke soorten (Coathief, Mr. Prime, Kiskiddo) zo niet kunnen.
