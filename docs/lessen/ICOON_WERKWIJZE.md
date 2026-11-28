# Methodiek party-iconen (verplicht volgen)

Bewezen op de viscacha (19 nov, af: `docs/concept/sprites/viscacha/icoon/af/icon.png`; ±22 rondes v1–v9 + a1–a14, waarvan de meeste nodig waren om de regels te vinden). Dit bestand maakt van die ene proef een werkwijze voor de hele dex (123+ frontsprites). Naslag en bewijs: `docs/concept/sprites/rug_icoon_studie/EISEN_ICOON.md` (alle citaten, normen, studievellen), `STUDIE.md`, `verhoudingen/STUDIE_VERHOUDINGEN.md`.

**Wanneer:** iconen horen bij de latere fase "frame 2, rug, icoon, shiny, naam en data, voor alle soorten samen" (Jordi, 5 nov). Pas beginnen als Jordi die fase start; tot dan alleen gereedschap bouwen (§6, fase 0).

## 1. Kern (Jordi; gaat boven alles hieronder)
- **Eis 0: hij lijkt op de front.** "dat is het belangrijkste van de hele eisenlijst, hij moet lijken op de echte pokemon". Het icoon is onze front in het klein: kopvorm, gezicht, oren, kenmerken en kleurverdeling overnemen, niets verzinnen. Een icoon dat alle scriptpunten haalt maar niet op de front lijkt, is afgekeurd (viscacha v5).
- **Rekenen, niet schatten.** "de wiskunde is ontzettend belangrijk voor het icoon". Elke maat en plek volgt uit de front × de regels uit de meetstudie, binnen p25–p75. Opdrachten geven doelgetallen, rapporten gemeten waarden.
- **Niet koppig zijn en niet opnieuw tekenen.** Wat goed is blijft pixel voor pixel staan; alleen benoemde punten repareren.
- **Jordi ziet alleen een af-versie:** "geen losse pixels, een icoon die net zo goed is als degene die al in de game zitten". Alleen echte keuzes (A/B) eerder.
- **Consistent, geen kunststuk:** "itt de battle sprites gaan mensen hier niet minutenlang naar kijken en analyseren". De lat is: valt niet op tussen de echte iconen en is herkenbaar.
- **Paletten niet aanpassen** ("ik wil niet met de paletten gaan klooien"): één van de 6 gedeelde paletten (`graphics/pokemon/icon_palettes/pal0–5`); een kleur die er niet in staat wordt de dichtstbijzijnde (Wailord, Sinistcha).
- **Bewezen mislukt:** Gemini (ook met voorbeeld, chibi-model of bewerk-prompt: herontwerpt, glijdt naar Raichu/Dedenne); de hele front in één keer verkleinen (blur); een maker die de kop "vrij" tekent (verzonnen kop); krabbels letterlijk rasteren (een krabbel van Jordi op het icoon wordt wél pixel voor pixel uitgevoerd, zie §5 stap 8).

## 2. Rollen
| Wie | Doet | Doet niet |
|---|---|---|
| **Claude (coördinator)** | wachtrij bijhouden; per soort de fiche schrijven (kenmerken, oog, onderdelen, klasse); scripts draaien; per ronde één vel bekijken (eis 0); opdrachten aan maker en keurder; Jordi-vel per lijn; status, changelog en lessen | zelf pixels poetsen of kleuren; een kop "mooier" maken; een ronde naar Jordi sturen die de poort niet haalt |
| **Script (poort)** | onderlaag bouwen, palet kiezen, alle meetbare eisen keuren, frame 2 schuiven, vellen maken | smaak |
| **Maker-agent** (één per soort tegelijk) | poetsen per zone op de onderlaag, met dit bestand + de fiche + doelgetallen; levert `icon_rN.png` + kort rapport met gemeten waarden | onderdelen opnieuw tekenen die goed zijn; kenmerken toevoegen |
| **Keurder** (vers per ronde, streng) | eis 0 eerst, daarna de lessenlijst (§4) afvinken op 8× naast front en 1× tussen buren; PASS of genummerde punten | ontwerpen, alternatieven tekenen |
| **Jordi** | keurt af-versies per lijn; kiest bij echte A/B; krabbels als correctie | rondes zien die niet af zijn |

## 3. Grenzen van één gesprek (voorstel)
Een gesprek heeft een beperkt geheugen; de viscacha liep vol op rondes en vellen. Daarom:
- **Eenheid = één evolutielijn per gesprek** (1–3 soorten; zelfde palet waar het past, onderling consistent). Losse soorten zonder lijn: max 3 per gesprek. **Klasse C (complex, §5 stap 1): 1 soort per gesprek.**
- **Max 3 agents tegelijk** (AGENTS.md): bijv. 2 makers op verschillende soorten + 1 keurder.
- **Claude bekijkt per ronde precies één beeld:** het poortvel (8× naast front + 1× tussen buren). Eerst het tekstrapport van de poort lezen; een rood rapport gaat terug naar de maker zonder dat Claude het beeld opent.
- **Agents rapporteren kort** (≤ 15 regels: gemeten waarden, wat veranderd is, open punten); beelden blijven in bestanden.
- **Rondelimiet per soort: 8 maker-rondes.** Haalt een soort dan nog geen PASS, of blijven dezelfde punten terugkomen, dan zit de fout in de fiche (verkeerde kenmerken, onderdelen of factoren), niet in de pixels: terug naar stap 1 met een nieuwe onderlaag, niet doorpoetsen. Dat is geen stopregel; het is van richting wisselen.
- **Overdracht:** alles wat een volgend gesprek moet weten staat in `<soort>/icoon/STATUS.md` (fase, ronde, gekozen palet en factoren, open punten, Jordi's citaten). Een nieuw gesprek leest alleen dat bestand + dit bestand.
- **Commit en push na elke soort die af is** (changelog-sectie); bij een lopende soort ook halverwege, zodat een afgebroken gesprek niets kost.

## 4. Lessenlijst (de keurder vinkt dit af; bron en citaten in EISEN_ICOON.md)
**Herkenning**
1. 2–4 onmisbare kenmerken per soort, met vorm én maat ("lange rechtopstaande oren dicht bij elkaar"); minstens even groot als bij verkleinen, liever overdreven. "kadabra zonder lepel is geen kadabra, poliwag zonder roze neus is geen poliwag".
2. Kopvorm = de front-kop verkleind (met kopfactor), daarna alleen opgeschoond; nooit bedenken.
3. Gebaren boven verhoudingen: hoe iets krult, buigt en staat blijft; de maat mag chibi worden ("de staart is perfect omdat de manier waarop die krult onmiskenbaar dezelfde manier is").
4. Kleine details hoeven niet perfect: aanwezig en op de goede plek is genoeg ("herkenbaarheid zit hem vaak in het hoofd en aanwezigheid van belangrijke features").
5. Bij een keuze tussen kenmerken: kijk wat bestaande iconen doen.

**Maten (meetstudie)**
6. Doelhoogte volgens fronthoogte: 25→15, 35→18, 45→21, 54→22, 61→24 (±3); breedte 16–27 (complex tot ±30); onderkant y 27–30, midden x 14,5–16,5.
7. T.o.v. gewone verkleining: kop ×1,25 (±40–50% van de figuur bij kleine zoogdieren), lijf ×0,95, snuit ×1,27; oog verschuift niet in de kop.
8. Minimummaten (f = maat in de front): oog 1,0 + 0,26f; oor 2,0 + 0,29f; voorpoot 1,2 + 0,28f (≥ 2); staart 3,0 + 0,32f. Kleine kenmerken als aandeel van de kop berekenen (viscacha-wangpluk 3,8%).

**Gezicht**
9. Oog = opbouw van de front, kleiner (4–5 px genoeg): wit met pupil óf donker met glanspixel, plus ooglid en kleur; op de plek uit de front (transformatie, niet gokken); nooit het oog van een andere soort.
10. Het gezicht en de oogstijl veranderen nooit.

**Vorm**
11. Rond waar het dier rond is, alles iets boller; punten blijven punten (45°-trapjes naar een tip van 1 px, vaak met lichte pixel).
12. Geen rechte randen ≥ 4 px (≤ 0,27), ≥ 46 trapjes per 100 randpixels.
13. Poten als stompjes van 2–3 px met teenlijn; opgeheven poot = rond wantje; buik kleiner; nek mag weg.
14. Echt diagonaal (driekwart, zoals Rattata/Dedenne); verre delen kleiner, donkerder, hoger.
15. Aanhechtingen vast: niets zweeft ("1 oor vliegt ook").
16. Geen losse pixels, geen blur: elk cluster een bewuste vorm (altijd op 8× bekijken).

**Detail en kleur**
17. Gepaarde kenmerken: wat aan de verre kant achter de kop valt, verdwijnt (één wang).
18. Dunne details (1 px in de front): korte stompjes van 1–3 px in de lijnkleur, alleen buiten het silhouet; over het lijf vallen ze weg (Dragapult laat zijn Dreepy's weg). Alleen een onmisbaar kenmerk mag dikker (Venonat-antennes).
19. Gekleurde vlekken binnen het silhouet: geen donkere binnenlijn, 2–6 px.
20. Binnenlijnen: een bruine plooi wordt schaduwtint; donkere binnenlijn alleen waar in de front deel over deel ligt; "witter" = de lichte tint, niet puur wit.
21. Niet plat: licht linksboven, schaduw rechtsonder per deel; omlijning dicht, boven index 15, onder 14; 6–11 kleuren, 10–42 kleurvlakken, binnenlijnen 9–26% van het oppervlak.
22. Elke kleurzone van het ontwerp blijft, desnoods als vlakje van 2–4 px.

**Smokkelruimte (mag, want staat al in de game)**
23. Lange/uitgespreide figuur compacter neerzetten (Gardevoir, Milotic, Flygon); lastige delen achter het lijf wegstoppen ("handige poses, dingen wegstoppen, zolang het maar consistent is en niet raar eruit ziet").
24. Overlappende kleine delen tot één massa; ledematen samenvoegen; lange delen inkorten; doorkijkjes dicht (0–2 gaten).
25. Herkenningsteken overdrijven (Tinkaton's hamer, Kingambit's kroon); kleur mag flink verschuiven binnen het icoonpalet.
**Nooit:** iets toevoegen, een herkenningsteken laten vallen, gezicht/oogstijl veranderen, omlijning openlaten.

**Frame 2**
26. Uit frame 1 door alleen te schuiven: alles boven de poten 1 px omlaag, één pootrij vervalt, voeten blijven op dezelfde rij, plus één klein gebaar (pluim of oor 1 px). Geen pixel verdwijnt, geen rand valt open; 10–50% anders ("alle sprites doen hetzelfde!").

## 5. Pijplijn per soort
| # | Stap | Wie | Uitvoer |
|---|---|---|---|
| 1 | **Fiche** | Claude | `<soort>/icoon/fiche.json` + `STATUS.md` |
| 2 | **Onderlaag** | script | `onderlaag_{a,b,c}.png` (3 factorvarianten) |
| 3 | **Poetsen** | maker | `icon_rN.png` + rapport |
| 4 | **Poort** | script | `poort_rN.txt` + `poort_rN.png` |
| 5 | **Blik** | Claude | eis 0 op het poortvel |
| 6 | **Keuring** | verse keurder | PASS of punten → terug naar 3 |
| 7 | **Frame 2** | script + maker | `icon.png` 32×64 |
| 8 | **Jordi** | Jordi | lijnvel; krabbels → 3 |
| 9 | **Af** | Claude | `af/`, changelog, lessen, push |

1. **Fiche (Claude, ±10 min per soort).** Lees de front op 4× en schrijf:
   - 2–4 onmisbare kenmerken (vorm + maat) en de opbouw van het oog;
   - de onderdelen als polygonen (zoals `viscacha/icoon/onderdelen/delen.py`); de kopgroep = kop, oren, gezichtsmotief; controleer op het delenvel;
   - **klasse:** A = compact (viervoeter, zittend, rond lichaam): onderdelen-methode met standaardfactoren; B = lang/hoog/uitgespreid (slang, vogel met open vleugels, staande figuur): eerst compacte pose kiezen (§4.23, voorbeeld uit de in-game set noemen); C = complex/druk (meerdere delen, Krassault, spooktrein): Gen 9-smokkel (§4.22–25), 1 soort per gesprek;
   - 3 pose-buren uit de in-game set (voor het buurvel).
2. **Onderlaag (script).** Schaal elke groep met een vaste factor rond het halsgewricht; drie varianten rond de meetstudie (viscacha a2: lijf 0,38, kop 0,50, oren 0,56), op doelhoogte/onderkant/midden, gekwantiseerd naar het best passende icoonpalet (foutscore), omlijning gesloten (boven 15, onder 14). Claude kiest de variant die het meest op de front lijkt (één vel).
3. **Poetsen (maker).** Opdracht = dit bestand + de fiche + de gekozen onderlaag + doelgetallen + `SPRITE_KERN.md`-regel "model = overnemen, nooit hertekenen" (letterlijk). Volgorde per zone: oog → gezichtsmotief → oren/kop → poten → staart → schaduw → omlijning. Na ronde 1 alleen de genummerde punten.
4. **Poort (script).** `icoon_check.py` (17 checks) + `vorm_meet.py` + `hoekig_meet.py` + IoU met de verkleinde front, in één rapport. Alles OK → vel maken; niet OK → rapport terug naar de maker.
5. **Blik (Claude).** Eén vraag: zou je de soort op 1× tussen de buren aanwijzen, en staan de kenmerken van de fiche erin? Nee → punten naar de maker.
6. **Keuring.** Verse agent met de lessenlijst (§4) en het poortvel; eis 0 eerst. PASS of genummerde punten.
7. **Frame 2.** Script schuift volgens §4.26; maker kiest alleen het kleine gebaar; poort opnieuw.
8. **Jordi (per lijn).** Eén vel per evolutielijn: elk icoon 1× tussen 4 echte iconen op groen, 8× naast de front, en de animatie-gif. Feedback per soort. Een krabbel: registreren met template matching (schaal en offset kalibreren), pixel voor pixel uitvoeren, niets anders veranderen; kleurwoorden letterlijk ("de kleur van de buik" = de buiktint uit de front).
9. **Af.** `<soort>/icoon/af/icon.png` (32×64, modus P, index 0 transparant) + `icon_anim.gif`; palet in `STATUS.md` (wordt later `.iconPalIndex`); changelog; nieuwe lessen in EISEN_ICOON.md (en in §4 als ze algemeen zijn). Inbouwen in de ROM gebeurt pas met naam/data.

## 6. Automatisering
**Bestaand gereedschap** (`docs/concept/sprites/rug_icoon_studie/`): `icoon_check.py`, `vorm_meet.py`, `hoekig_meet.py`, `front_icoon_8x.py`, `icon_onderlaag.py` (paletfoutscores), `pose_buren.py`, `verhoudingen/analyse.py`; viscacha-specifiek: `viscacha/icoon/onderdelen/delen.py` + `bouw2.py`.

**Fase 0: te bouwen vóór de iconenfase (één gesprek), in `docs/concept/sprites/icoon_pijplijn/`:**
- `wachtrij.py`: leest de soorten uit `showcase/maak_vel.py` (SECTIES) en schrijft `WACHTRIJ.md` (soort, lijn, frontpad, klasse, status). Werkvoorraad voor elk gesprek.
- `bouw.py <fiche.json>`: generieke onderdelen-methode (uit `bouw2.py`), 3 varianten, paletkeuze, omlijning, onderkant/midden; plus delenvel om de polygonen te controleren.
- `poort.py <icon.png> <fiche.json>`: alle checks in één tekstrapport (OK/FOUT per regel, met gemeten waarde en norm) + het poortvel (8× naast front, 1× tussen de 3 pose-buren). Exit-code 0 = groen.
- `frame2.py <icon.png> <gebaar>`: bouwt frame 2 volgens §4.26 en keurt het.
- `lijnvel.py <lijn>`: Jordi-vel voor een hele lijn.
- **Proef:** de pijplijn eerst op één klasse A-soort (de viscacha opnieuw bouwen moet ±a13 opleveren) en daarna één klasse C (voorstel uit EISEN_ICOON.md: Krassault of spooktrein fase 3). Pas daarna de wachtrij af.

**Doorlopend automatisch (voorstel):** zodra de pijplijn staat, kan een workflow per lijn stap 2–7 zelf herhalen (maker ↔ poort ↔ keurder) en alleen Claude's blik (stap 5) en Jordi's vel (stap 8) als vaste momenten houden. Een workflow start alleen als Jordi daar zelf om vraagt ("gebruik een workflow"); hij kost veel tokens.

## 7. Open (Jordi)
- Gesprekseenheid "één evolutielijn per gesprek, klasse C apart" en de rondelimiet van 8 (§3): goed zo?
- Jordi-keuring per lijn in één vel in plaats van per soort?
- Fase 0 (gereedschap) nu al bouwen, of wachten tot de iconenfase?
- Workflow-automatisering voor de wachtrij: ja/nee.
