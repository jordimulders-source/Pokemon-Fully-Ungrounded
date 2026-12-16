# Party-iconen: de methodiek (enige bron, verplicht voor elk gesprek)

Jordi, 16 dec: "Voeg alle icoon methodiek bestanden samen en maak een eenduidige methodiek van hoe van een model een net icoon gemaakt kan worden. Er dient rekening gehouden te worden met het model, want ogen en mond verschillen natuurlijk per pokemon."
Dit bestand vervangt alle eerdere icoonwerkwijzen. Wat daar stond en nog geldt, staat hier. De oude bestanden zijn alleen naslag en hebben bovenaan een vervallen-regel (§8). Spreekt een ander bestand dit bestand tegen, dan geldt dit bestand.
Werkvoorraad: `docs/concept/sprites/icoon_pijplijn/WACHTRIJ.md` (kolom Route = de bron uit §2). Alle scripts staan in `docs/concept/sprites/icoon_pijplijn/` en worden gedraaid vanuit de repo-root.

## 0. Nooit (correcties van Jordi; een nieuwe correctie komt hier in dezelfde beurt, vóór de reparatie)
Letterlijke citaten van alle 43 eerdere correcties: `docs/lessen/naslag/ICOON_WERKWIJZE_tot_16dec.md` §0.
1. **Niet tekenen.** Elke pixel komt uit een reductie van het model of uit een bestaand Game Freak-icoon. Geen tekstrasters, geen nagetekende vormen. Een paar gelogde pixelfixes aan de omtrek mag ("er is een verschil tussen een paar pixels fixen en tekenen he"); een fix volgt de omtrek van het model.
2. **Nooit een gezicht opbouwen.** Ogen en mond komen alleen via de gezichtstabel (§3) uit het model. Geen pixelfixes in het gezicht. ("Nee echt lachwekkend slecht, stop maar", Blobble/Hauntflare 16 dec.)
3. **Geen eigen afgeleide van het recept.** Per soort precies de bron uit de wachtrij en alle stappen van §4; geen nieuwe verkleiningsregels verzinnen ("Je bent volgens mij maar gewoon wat aan het doen"). Een nieuw idee gaat via de proef (§7).
4. **Niet zelf een pose draaien** en geen recht kijkende front precies verkleinen ("hij staat niet goed in driekwart"). Driekwart of een hoek van iets boven komt uit de bron (front die al zo staat, of Gemini).
5. **Geen ongelijke factoren** horizontaal/verticaal ("de proporties kloppen niet meer"); niet per onderdeel losse factoren (test B, 2++: afgewezen).
6. **Paletten niet aanpassen** (alleen `graphics/pokemon/icon_palettes/pal0–5`); het palet kiezen op de hoofdkleur ("Pikachu hoort altijd geel te zijn"; bijkleuren mogen verschuiven: "Wailmer en Wailord worden ook roze"). Geen grauwe kleuren per pixel-dichtstbij ("de kleuren zijn heel muffled").
7. **Niet plat, geen brei.** Elk deel houdt licht en schaduw (licht linksboven, 2–3 tonen) en de harde lijnen van de sprite ("zodat het niet op een pixel brei lijkt"); ronde delen blijven rond ("de bol is niet eens een bol").
8. **Niets "rustiger" maken** (= verknald) en geen inhammen dichtzetten.
9. **Geen rechthoekige iconen** ("geen enkel icoontje moet rechthoekig zijn"); geen ring van lijnkleur om een oog ("lijkt alsof die een bril draagt").
10. **Niet perfect willen maken, niet eindeloos itereren** ("ze hoeven niet perfect te zijn ... ze moeten gewoon oke zijn en niet negatief opvallen"; "niet tot in den treurigheid itereren"). Max 5 rondes per soort (§5).
11. **Jordi alleen af-versies laten zien, en pas nadat een keurder-agent heeft gekeurd** ("ik wil pas een versie zien als die echt af is"; "dingen die niet eerst mijn kant op hadden gehoeven, omdat een agent dat al had kunnen controleren").
12. **Geen krabbels van Jordi als uitweg** ("maatwerk met krabbels wil ik echt niet gaan doen") en geen nieuwe testreeksen per bouwvorm ("ik wil niet tot in de eeuwigheid tests gaan doen").
13. **"Icon", "chibi", "cute", verhoudingswoorden of de pre-evolutie nooit in een Gemini-prompt**; vereenvoudigen is de icoonstap, niet het model.
14. **Geen vlekken** (Jordi, 16 dec: "Er komen heel vaak vlekken, dat is niet de bedoeling"). Oorzaak (Capykart): de kleurtabel zette tinten van één deel in verschillende kleurfamilies (houtschaduw in het rood van de kart → oranje vlekken op het hout). Voorkomen in de kleurtabel, niet achteraf: **één deel = één kleurfamilie**, en de schaduw van een deel nooit in de familie van een ander deel (§4 stap 3). Proef: met alleen die wijziging verdwenen de vlekken van Capykart, oog bleef. Ronde 2 (keurder): dezelfde fout zat ook in grijs: de donkerste houtschaduw (98,44,42) en Blobbles laagschaduw (126,37,67) stonden op 14, de lijnkleur, en gaven grijze spikkels. **Loop bij elke kleurtabel na welke tinten op 14/15 staan; alleen echte lijn- en omtrektinten horen daar.**
15. **Vlekken niet wegpoetsen tot effen vlakken, en ogen/mond nooit kwijt** (Jordi, 16 dec, over de vlekkenstap: "vlekken weghalen resulteert nu vaak in grote effen vlakken. Bij capykart verdwijnen de ogen weer. Dit kan echt niet. Kijk vooral hoe de andere generaties pokemon iconen gevormd worden. Ogen en mond indien een pokemon deze heeft mogen nooit ontbreken"). Heeft de soort ogen en/of een mond, dan staan ze in de gezichtstabel en zijn ze in het icoon zichtbaar; een icoon zonder is nooit een kandidaat. Geen opruim- of poetsstap na de reductie: de vlekkenstap (groepjes wegpoetsen) en een bandenstap (tonen herschikken) zijn geprobeerd en weggehaald; beide gaven effen vlakken (Capykart-kop). `half_icoon.py` stopt als de config geen gezichtstabel heeft (`ogen`), tenzij `"geen_gezicht": "<reden>"` voor een soort zonder ogen en mond. Hoe echte iconen gevormd zijn: §3b.
16. **Een oog moet een echte pupil houden; nooit een lekkend oog** (Jordi, 16 dec, over Hauntflare m4: "Hauntflares rechteroog is helemaal mislukt. Lijkt net alsof die lekt, geen goed pupil"). Een `pupil`-vak dat in het icoon wit met een uitgelopen donkere vlek geeft is WEG, ook als het script "OK" zegt: dan het vak nameten of een andere fase kiezen.
17. **Gezicht op modelgrootte, compleet** (Jordi, 16 dec, over Blobble m4/m5: "grotere ogen dan in het model, geen neus, een gekke mond"). Een oog wordt in het icoon niet groter dan de helft van het model (een oog van 2×2 = 1 px); een neus die in het model een kenmerk is krijgt een eigen vak; de mond houdt de vorm uit het model (frons blijft frons). Over effen verdeling zei Jordi: "geen idee hoe dat bij andere iconen is hoor dus dat is niet per se fout"; maatstaf blijft de meting in §3b.
18. **Genoeg schaduw; een deel niet effen** (Jordi, 16 dec, over Rowmate, Lunacrim en Wagogogon: "Rowmate zn boot is iets te effen", "Lunacrim beetje meer schaduw, net als wagogogon"). Een groot deel met maar één toon is te effen, ook als het palet weinig tinten in die familie heeft: verdeel de brontinten over de beschikbare tonen zodat de schaduwkant van het model donkerder blijft.
19. **Losse delen blijven los** (Jordi, 16 dec, over Yakuray: "is nu niet goed te zien dat de koppen niet aan elkaar vast zitten"). Delen die in het model los van elkaar staan (twee koppen), houden in het icoon een scheiding volgens het model.
20. **Kenmerkende patronen zoals de officiële iconen** (Jordi, 16 dec, over Regiaqua: "ff kijken hoe de braille puntjes bij andere regis worden gedaan"). Een patroon dat ook bij bestaande soorten voorkomt, wordt nagemeten in hun `icon.png` en zo vertaald.
21. **Verhoudingen van elk deel uit het model; niets afkappen** (Jordi, 16 dec, over Yakuray k4: "Rechterkop is te vroeg afgekapt en die linker is ook nog niet in verhouding"). Een scheidingslijn tussen delen mag een deel niet korter maken dan in het model; elk hoofd houdt zijn eigen maat ten opzichte van het lijf.

## 1. Lat
Twee eisen (Jordi, 29 nov): **A) de Pokémon is herkenbaar, B) het icoon valt niet negatief op.** Niveau: Shuppetto ("herkenbaar en niet negatief opvallen is prima"); Farigiraf is ook geen mooi icoon, "dat maakt niemand uit". Herkenbaar zit vooral in het hoofd, de ogen ("De ogen zijn het belangrijkste") en de onmisbare kenmerken (Kadabra zonder lepel is geen Kadabra). Een vereenvoudigd attribuut is prima (Wyrdeer-gewei → stokjes), kleine herhaalde details mogen weg (Dragapult zonder Dreepy's).
Consistent met de in-game iconen (`icon.png`, Gen 1–9):
| # | Wat | Norm | Check |
|---|---|---|---|
| C0 | Op het oog naast echte iconen | ≥ 6/10 | keurder-agent |
| C1 | Geen deel dunner dan 3 px (lijn–kleur–lijn); snorharen/antennes mogen 1-px stompjes in lijnkleur | — | keurder |
| C2 | Omtrek 1 px, helemaal index 15 (Zapacha blijft zoals goedgekeurd) | 100 % | `rug_icoon_studie/icoon_check.py` |
| C3 | 6–11 kleuren uit één palet, hoofdkleur blijft | — | `icoon_check.py` |
| C4 | Rond, niets hoekig | recht ≤ 0,27, trapjes ≥ 46 (informatief: Cholucha 0,51 is goedgekeurd) | `rug_icoon_studie/hoekig_meet.py` |
| C5 | Maat en plek | hoogte volgens de wachtrij (kolom Icoon h, ±3), onderkant y 27–30, midden x ±15 | `icoon_check.py` |
| C7 | Ogen leesbaar: de opbouw uit de gezichtstabel is er | — | `KEUZE.txt` + keurder |
| C8 | Frame 2: lijf 1 px omlaag, onderste 4 rijen (voeten) blijven | — | `frame2.py` (automatisch) |

## 2. Bron (één keuze per soort, staat in WACHTRIJ.md kolom Route)
"Het model" = het beeld waaruit het icoon verkleind wordt. Welk model, ligt per soort vast:
| Route | Wanneer | Model | Script | Bewezen op |
|---|---|---|---|---|
| `1` | Regional form met dezelfde vorm als het origineel (Jordi bevestigt) | het Game Freak-icoon van het origineel | `icoon_proefrit/route1.py` (omkleuren) + `icoon_proefrit/schaduw.py` | Oddish, Staryu, Starmie, Grimer, Muk, Abra, Mr. Mime, Silicobra, Poliwag |
| `front` | Voorwerpen, bollen, gebouwen, compacte vormen (geen bovenaanzicht nodig, HOEK_REGELS §5) | de goedgekeurde front (64×64) | `half_icoon.py` via `maak_varianten.py` | Cosmodome, Sputnot, Orbiwatch, Capykart, DJ Rotom, Regicosmo, Huacasa, Missingraph., Errorlog, Malhydra, Baltoy, Scrapstack, tempel (15 dec) |
| `kijkhoek: <blok>` | Dieren en figuren (viervoeter, rechtop, liggend, zwevend, slang): een icoon kijkt veel meer van boven dan de front | Gemini-kijkhoekmodel (§6) | `o_naar_icoon.py` + `pixelfix.py` | Princadee, Palpaca, Llamauler (Cholucha, Hexpress met een Gemini-icoonmodel) |
| `rond` | Ronde soorten (silhouet blijft rond, alleen het gezicht draait) | Gemini-driekwartmodel op frontmaat (`cuyby/icoon/r3/PROMPT_DRIEKWART.md`); front zelf als die al driekwart staat | natief raster (zoals `octillery_evo/sprite3/natief.py`; bij een front: niets) → `half_icoon.py` via `maak_varianten.py` | Cuyby (oude reductie); met half_icoon nog niet geproefd |
De route verandert alleen met Jordi's akkoord. Twijfel tussen `front` en `kijkhoek` (een compact dier): eerst `front` proberen; haalt de keurder A niet, dan `kijkhoek`.

## 3. Gezichtstabel (per soort, uit het model; dit is het deel dat per Pokémon verschilt)
Ogen en mond worden niet als gewone kleurvlakken verkleind (dan vallen ze weg of worden ze klodders), maar per onderdeel met een vaste regel die de **opbouw uit het model** bewaart: "hetzelfde idee, kleiner". Claude kijkt naar het model op 8× met raster en vult per oog en per mond één regel in `icoon/NOTITIES.md` en in de config (`"ogen": [[x0, y0, x1, y1, "modus"], ...]`, coördinaten in het model, x1/y1 exclusief):
| In het model | Modus | Wat in het icoon overblijft | Voorbeeld |
|---|---|---|---|
| Donker oog met lichte glans | `glans` | donker oog; het blok met de glans wordt glans (oog te klein: alleen donker, glans valt weg) | Zapacha-type ogen |
| Wit/licht oog met donkere pupil | `pupil` | oogwit; het blok met de pupil wordt pupil | Hauntflare |
| Donker oog zonder glans, dicht oog, ooglijn | `donker` | donkerste pixel per blok | Blobble, Abra |
| Lichtgevend of licht oog zonder pupil, vage ogen | `licht` | lichtste pixel per blok | tempel, glitch-lijn, Missingraph. |
| Gekleurd oog (iris met ring) | `meest` | meest voorkomende kleur per blok | Lunacrim |
| Mond als lijn of grijns | `donker` | de lijn blijft | Shuppetto-grijns |
| Wenkbrauw of ooglid als lijn (boze/blije blik) | `donker` | de lijn blijft; vak strak om de lijn, na de ogen | Hauntflare |
| Open mond (binnenkant met kleur) | geen vak | de gewone reductie houdt omlijning en binnenkleur; alleen een vak (`donker`, strak om de lijn) als de mond dan WEG is. Nooit een vak om de hele mond met `donker` (= zwart blok) | Hauntflare |
| Snavel, snuit, neus | geen vak | gewone reductie; staat als onmisbaar kenmerk in NOTITIES | Princadee-snavel |
| Geen ogen of geen mond | geen vak | niets; nooit iets toevoegen | — |
Regels voor het vak: strak om het oog zelf (oogwit + pupil, of de donkere oogvlek), **zonder** de wenkbrauw of de omlijning eromheen; één vak per oog (twee ogen nooit in één vak); één oog in het model = één vak; **ogen eerst, mond als laatste** in de lijst (`maak_varianten.py` kiest de fase op het kleinste oog). Een oog dat in het model kleiner is dan 2×2 px houdt in het icoon 1 px (`donker`/`licht`). Bij `kijkhoek` zitten de vakken in `natief.png`-coördinaten (`[y, x, h, w]`, `o_naar_icoon.py` doet pupil + ring).
Na het draaien zegt `KEUZE.txt` per vak OK of WEG (WEG ook als het oog tegen de buitenomtrek plakt). Kiest de keurder een andere fase (oog beter los, vorm beter), dan `"fase_vast": [oy, ox]` met reden in NOTITIES. WEG: eerst het vak nalopen (te ruim of te krap, verkeerde modus); blijft het WEG, dan het icoon zoals het is naar de keurder met die opmerking. Nooit het oog met de hand plaatsen.

## 3b. Hoe echte iconen gevormd zijn (gemeten 16 dec op 1027 in-game `icon.png`, Gen 1–9, + Gen 7–8 naast hun front)
- **Niet egaal:** een deel heeft 2–3 tonen en veel kleine stukjes toon (mediaan 34 % van de binnenpixels in groepjes van 1–2 px; onze goedgekeurde iconen 13–27 %). Wegpoetsen maakt het dus juist minder echt.
- **Maar geen eilandjes van een vreemde kleur:** losse groepjes van 1–2 px die helemaal door één andere kleur omringd zijn: mediaan 1,2 %, p90 3,8 %. De kleine stukjes zijn licht- en schaduwtonen van **hetzelfde deel**, langs de vorm (licht linksboven, schaduw onder/rechts, textuurstreepjes bij steen/hout zoals Rolycoly en Carkol). Een vlek ontstaat als een toon van een ándere familie in een deel valt.
- **Ogen en mond altijd** (Mudbray, Rowlet, Yungoos, Grubbin, Fomantis, Skwovet): oog 1–2 px breed, 1–2 px hoog, donker, vaak met een lichte pixel; een mond als die in de front opvalt (Pincurchin-lippen, Rowlet-snavel). Het gezicht is relatief groter dan de rest.
- **Grote vormen schoon, details als stip of streepje:** Dewpider-bel, Bounsweet-blaadjes, Applin-appel.
Vel met front naast icoon: `icoon_pijplijn/analyse/echte_iconen_gen7_8.png`.

## 4. Stappen per soort
| # | Stap | Wat | Uitvoer |
|---|---|---|---|
| 1 | Notities | route (uit de wachtrij), 2–4 onmisbare kenmerken (uit de SPEC/front, niets verzinnen), de gezichtstabel (§3), welk deel eventueel wegvalt (kleine herhaalde details, 1-px-draden) | `<soort>/icoon/NOTITIES.md` (voorbeeld: `banette_evo/icoon/NOTITIES.md`) |
| 2 | Palet | palet 0–5 op de hoofdkleur, één regel reden (`kleurcfg.pal`, `kleurcfg.pal_reden`) | config |
| 3 | Kleurtabel (`front`, `rond`) | `python3 docs/concept/sprites/icoon_pijplijn/kleurtabel.py <model.png> <pal> [staal.png]` geeft een eerste `kleurcfg.vast` (frontkleur → index, via de goedgekeurde `kleur.py`); nalopen: per deel een ladder van 2–3 tonen licht → donker, lijnkleuren 15/14, hoofdkleur in de goede familie; **alle tinten van één deel in dezelfde familie, en geen familie die al bij een ander deel hoort** (anders vlekken, §0 nr. 14). Bij `kijkhoek` doet `o_naar_icoon.py` dit zelf (`donker_marge` 90) | config |
| 4 | Draaien | `front`/`rond`: `python3 .../maak_varianten.py <config.json>`: 4 rasterfasen, kiest automatisch de fase waarin het gezicht er is (`KEUZE.txt`, `varianten_8x.png`). `kijkhoek`: `python3 .../o_naar_icoon.py <config.json>` (basis: `awki/icoon/h_ijk2/config_basis_h_ijk.json`; viervoeters `"verdik": false` als snuit of poten dichtlopen). `1`: `route1.py` + `schaduw.py` | `<soort>/icoon/r<n>/` |
| 5 | Pixelfixes (alleen als nodig) | max 5, alleen aan de omtrek of de aansluiting tussen delen, volgens de omtrek van het model, elk met reden: in `"fixes": [[x, y, index, "reden"]]` (half_icoon) of `fixes.json` + `pixelfix.py` (kijkhoek). Nooit in het gezicht (§0 nr. 2) | config |
| 6 | Zelf kijken | één beeld: het icoon op 8× naast het model en naast een gewone verkleining van het model, en op 1× tussen echte iconen van dezelfde bouw (`raster_vel.py`). Vorm, licht/schaduw en gezicht moeten met het model kloppen | — |
| 7 | Keurder-agent (altijd) | verse agent krijgt: dit bestand §0, §1 en §3, de NOTITIES, het model, `varianten_8x.png`/icoon en de buren. Oordeel: A ja/nee, B ja/nee, vlekken ja/nee (§0 nr. 14), cijfer op 10, per kenmerk en per gezichtsonderdeel aanwezig ja/nee. ≥ 6 en A+B ja = kandidaat; anders één gerichte reparatie (vak, kleurtabel, fase) en opnieuw keuren. Vakken die de keurder voorstelt eerst in het model nameten (Blobble ronde 2: het voorgestelde oogvak lag 2 px naast het oog). Vakken zijn `[x0,y0,x1,y1]` met **x1/y1 exclusief** (een vak van één rij: y1 = y0+1). Een keurdervoorstel dat een eerdere vlekkenreparatie terugdraait (Capykart ronde 3: houtschaduw terug naar rood → rode vlekken op de kop) niet uitvoeren: dan wordt de te donkere tint lijn 15, geen andere familie. Een geler bruin dan de front is geen fout: de gedeelde paletten hebben alleen het tan-bruin van de officiële iconen (Eevee) | punten in NOTITIES |
| 8 | Jordi | één vel per batch met alleen kandidaten (`gesprek_vel.py` of `raster_vel.py`); niet gelukte soorten apart met de reden. Jordi zegt per vorm wat beter kan; dat wordt een regel voor alle soorten van die vorm | akkoord of punten |
| 9 | Af | `icoon/af/` (`icon.png` 32×64, 2 frames, modus P, index 0 transparant; `icon_anim.gif`; config + `BRON.md` met Jordi's woorden), `python3 docs/concept/sprites/icoon_pijplijn/wachtrij.py`, changelog, commit, push | — |

## 5. Grenzen en rollen
- **Max 10 soorten per gesprek**, hele lijnen bij elkaar (wachtrij). Jordi doet per batch hooguit: de Gemini-prompts draaien (alleen `kijkhoek`/`rond` zonder vastgelegd model, alle prompts in één bericht, elk in een eigen codeblok) en één vel bekijken.
- **Max 5 rondes per soort** (ronde = stap 4–7; Jordi: "20 rondes per sprite zijn we weken bezig"). Daarna status `vastgelopen` + reden in NOTITIES en door; Jordi beslist op het vel.
- **Claude** coördineert, kiest route-gegevens, vakken, palet en kleurtabel, draait scripts en tekent niets. **Scripts** doen alles wat herhaalbaar is. **Agents** alleen als keurder of om dit recept voor meerdere soorten tegelijk te draaien (max 3 tegelijk, `docs/lessen/AGENTS.md`).
- **Begin van elk gesprek:** `git fetch` en merge van `origin/main` en de nieuwste branch met iconenwerk (`git for-each-ref --sort=-committerdate --count=5 refs/remotes/origin/claude`).
- **Correctie van Jordi:** eerst in §0 (met zijn woorden), dan pas repareren; geldt ze voor meer soorten, dan ook het script of de tabel aanpassen.

## 6. Kijkhoekmodel via Gemini (alleen route `kijkhoek`; regels uit HOEK_REGELS.md)
Fiche per soort in `icoon_pijplijn/hoek_fiches.json` → `hoek_prompt.py` → `prompts/GESPREK_<n>.md` + `front_8x.png` (de enige bijlage). Jordi plakt per soort de prompt in een nieuw Gemini-gesprek; max 2 pogingen per soort.
- **Blok** (de dichtstbijzijnde geteste bouw, geen nieuwe test): `liggend` (Princadee), `zwevend` (Curiqui), `rechtop` (Sunperor), `viervoeter` (Kudoro), `slang` (Yakuray), `voorwerp` (Sputnot; alleen als de front echt niet volstaat).
- **Velden** (Engels, alleen wat in de front te zien is): `kruin`, `rug`, `staart`, `deel` (hooguit één uitstekend deel dicht of naar een gewone stand; een rare actiepose wordt één gewone stand: "Hitmonlee hoeft niet in een omhaal pose"), `attributen` (wat moet blijven, met ligging), `gezicht` (precies één gezichtskenmerk), `ogen` (alleen als de standaardzin niet klopt: dichte ogen, geen ogen), `draai` (front kijkt recht), `rechts` (soort kijkt bewust naar rechts), `een_oog`, `geen_voeten`, `model` (pad als het model vastligt). Welk deel dicht mag: een geheven vleugel of arm wel; staart en oren meestal niet (die maken de soort herkenbaar).
- **Keuren** (Claude, daarna keurder-agent): herkenbaar (zelfde design en kleuren, niets nieuws, geen balletje), hoek (kruin en rug zichtbaar), het genoemde deel dicht, gezicht en ogen zichtbaar, attributen aanwezig. Niet keuren op verhoudingen (dat doet de reductie). Mislukt: één tweede prompt met één wijziging, dan de beste vastleggen. Een model staat pas vast na Jordi's akkoord op dát model.

## 7. Iets nieuws proberen
Een nieuwe regel of route komt nooit meteen in de wachtrij: eerst op 2 soorten van de bouw waarvoor hij bedoeld is, naast echte iconen van dezelfde bouw, door de keurder; daarna Jordi op één vel. Pas na zijn akkoord in §2–§4 en in de scripts. Een gesprek dat iets nieuws probeert, maakt geen iconen af, en andersom.
Stand van de gezichtstabel (16 dec, proef gedaan): `maak_varianten.py` met de modi `donker` en `pupil` is geproefd op Capykart, Hauntflare en Blobble. Het kostte 4 keurrondes, daarna gaf Jordi akkoord ("Allebei goed", "Capykart prima"; "Ze zijn niet perfect, maar dat hoeft niet"). Uit die proef komen drie automatische controles. Een `donker`-vak telt pas met index 14/15. Een oog dat tegen de omtrek plakt is WEG. Een `pupil` moet aan minstens 2 kanten wit naast zich hebben (vangt het "lekkende" oog). `glans` is nog niet geproefd. **Grens van de front-route:** een gezicht van 1-px lijnen die dicht op elkaar liggen (Blobble: frons en hangneus) wordt bij halveren in elke fase rommelig. Na 5 rondes is dat het eindresultaat, of de soort gaat naar `kijkhoek` (Gemini-model met een gezicht uit grotere vlakken, §6). Dat is Jordi's keuze.

## 8. Gereedschap en naslag
- **In gebruik:** `half_icoon.py` (exacte 2×2-reductie, gezichtsvakken, kleurtabel, rand 15, frame 2), `maak_varianten.py`, `kleurtabel.py`, `kleur.py`, `frame2.py`, `o_naar_icoon.py`, `pixelfix.py`, `hoek_prompt.py` + `hoek_fiches.json`, `wachtrij.py`, `raster_vel.py`, `gesprek_vel.py`; `icoon_proefrit/route1.py`, `schaduw.py`; `rug_icoon_studie/icoon_check.py`, `hoekig_meet.py`; `octillery_evo/sprite3/natief.py` (natief raster van een Gemini-model).
- **Vervallen (niet gebruiken):** `route_f.py` en `maak_icoon.py` (batch F: 2 van 19 haalden de lat), `vlak_naar_icoon.py` (plat, §0 nr. 7), `delen_naar_icoon.py` (test 2++), `model_naar_icoon.py`, `prompt.py` (route G), `icoon_proefrit/route2.py` (in batch afgekeurd), route O.
- **Naslag** (vervallen als werkwijze; bovenaan gemarkeerd): `docs/lessen/naslag/ICOON_WERKWIJZE_tot_16dec.md` (alle correcties letterlijk), `icoon_pijplijn/PLAN.md`, `ROUTES_TESTEN.md` (alle tests en uitkomsten), `HOEK_REGELS.md` (volledige fiche-regels), `ONDERZOEK_ICOON_UIT_MODEL.md`, `OPDRACHT_BATCH_F.md`, `RAPPORT_*.md`, `rug_icoon_studie/EISEN_ICOON.md`, `STUDIE.md`, `verhoudingen/STUDIE_VERHOUDINGEN.md`, `per_bouw/REGELS_PER_BOUW.md`, `icoon_proefrit/*.md`.

## 9. Opdracht voor een iconengesprek (plakken)
```
Iconen, batch <N> uit docs/concept/sprites/icoon_pijplijn/WACHTRIJ.md (of: de soorten <namen>). Doe eerst git fetch en merge origin/main en de nieuwste branch met iconenwerk. Lees alleen docs/lessen/ICOON_WERKWIJZE.md en volg die precies: §0 eerst, per soort de route uit de wachtrij en de stappen van §4, gezicht via de tabel in §3. Niets tekenen, geen gezicht opbouwen, geen nieuwe regels. Keurder-agent vóór mij. Laat mij alleen af-kandidaten zien, op één vel.
```
