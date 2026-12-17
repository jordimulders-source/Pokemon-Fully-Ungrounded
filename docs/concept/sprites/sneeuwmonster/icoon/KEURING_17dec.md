# Keuring iconen sneeuwmonster-lijn (gesprek 8, 17 dec)

Keurder-agent. Ik heb niets getekend of gewijzigd. Ik heb gekeurd op ICOON_WERKWIJZE §0 (nr. 7, 14–17, 22, 29–31, 38 en de regel bovenaan: effen vlakken zijn nooit goed), §1 (A/B, C0–C8) en §3/§3b.
Bekeken: alle 44 `icon.png` (frame 1) op 12× met raster en op 3×, naast het model en naast Snorunt/Glalie/Slaking/Snorlax/Abomasnow. Gemeten met PIL: `gezicht.json` per fase (oogpixels en of ze tegen 14/15 aan liggen), het aandeel per kleur, de bbox en de modelkleuren per plek.
Kolommen: A = herkenbaar, B = valt niet negatief op, Vl = vlekken (nr. 14), Ef = effen vlak (nr. 38), Oog = als oog te zien, Mond = mond/neus, Kenm. = kenmerken uit NOTITIES, Cijfer = cijfer op 10.

## 1. Sloshie (model `sneeuwmonster/af/sneeuwmonster.png`, hoogte 21–22, wachtrij 20: C5 ok)
Voor alle fasen geldt:
- Twee knopen zichtbaar als donkere klompjes. Het onderste klompje hangt aan de beenlijn.
- De kuifpunt wordt een spitse top.
- De glans van het oog wordt overal 14 (grijs) en is als glans verdwenen.
- Het oog wordt 5–6 donkere px, terwijl het model 4×4 heeft (nr. 17: max ±2×2).
- Het linkeroog raakt in elke fase de kopomtrek (2–4 px contact).
- Het sneeuwlijf heeft vrijwel 2 tonen (3 en 6). 5 en 4 samen zijn maar ±2 %.

| Ronde/fase | A | B | Vl | Ef | Oog | Kenm. | Cijfer | Opmerking |
|---|---|---|---|---|---|---|---|---|
| m1 f00 | ja | ja | nee | grens (kop wit, schaduw alleen 1-px rand) | zwak: links een "+"-kruisje vast aan de omtrek | knopen ja | 5 | kruisoog |
| m1 f01 | ja | ja | nee | grens | ja (2×3 en 3×2, links nauwelijks aan de omtrek) | ja | 6 | |
| m1 f10 | ja | ja | nee | grens | ja (2×2 en 2×3; links via 1 grijze px aan de omtrek) | ja | 6 | |
| m1 f11 | ja | ja | nee | grens | zwak: rechts een "+"-kruisje | ja | 5 | kruisoog |
| m2 f00 | ja | ja | nee | grens | zwak: kruisje links, volle blokken | ja | 5 | |
| m2 f01 | ja | ja | nee | grens | rechts een balk van 3×2 (oogt als vizier) | ja | 5,5 | |
| m2 f10 | ja | ja | nee | grens | ja, maar zwaar | ja | 6 | |
| m2 f11 | ja | ja | nee | grens | zwak: kruisje rechts | ja | 5 | |
| m3 f00 | ja | ja | nee | lichtblauw vlak 0,25–0,34 (boven p90); wel licht links en schaduw rechts | zwak: kruisje links | ja | 5 | blauwer dan het model (208,226,244 op 6: 6 = 36 %, wit 26 %; in het model is wit de hoofdtoon) |
| m3 f01 | ja | ja | nee | zie f00 | ja | ja | 6 | |
| m3 f10 | ja | ja | nee | zie f00 | ja | ja | 6 | |
| m3 f11 | ja | ja | nee | zie f00 | zwak: kruisje | ja | 5 | |

**Afgekeurd:** f00 en f11 van alle rondes, omdat het oog een "+"-kruisje is en geen oog. Geen fase is helemaal vrij van een effen-grens. m1/m2 hebben een witte kop met alleen een randschaduw; m3 heeft een groot lichtblauw vlak.
**Top-3:**
1. **m1 f10**: beide ogen zijn compacte blokjes met kop- en lijfschaduw zoals het model.
2. **m1 f01**: de ogen staan het meest los van de omtrek.
3. **m3 f10**: het meeste volume (licht links, schaduw rechts), maar blauwer dan het model.

**Gerichte reparatie:** geen binnen de regels. De fasekeuze lost het kruisoog op.

## 2. Saunowman (model `sneeuwmonster_fase2/af/sneeuwmonster2.png`)
Voor alle fasen geldt:
- **C5:** hoogte 28–29, terwijl de wachtrij 23 ±3 noemt. Alle fasen liggen boven de norm, door de vaste halvering van een model van 56 px.
- **Linkeroog:** in f00/f10 een rij FFFF die vastzit aan de kopomtrek; in f01/f11 is het los met 1 witte px.
- **Rechteroog:** een donkere lidlijn boven grijs (F over E). Dat leest goed als dicht oog.
- **Mond:** een golvende lijn over de hele breedte. Die is er in alle rondes (m1/m3/m4 blauw 4, m2 grijs 14).
- **Stenen:** één donkere keten aan de armlijn met 2–3 oranje px. Als "twee ronde gloeistenen" is dat zwak; als gloed nog net te lezen.

| Ronde/fase | A | B | Vl | Ef | Oog | Mond | Kenm. (emmer/stenen) | Cijfer | Opmerking |
|---|---|---|---|---|---|---|---|---|---|
| m1 f00–f11 | ja | nee | licht (rode emmerdelen) | **ja** (wit 41 %, 0,31–0,40) | ja (links vast in f00/f10) | ja | emmer **rood**, niet als hout te herkennen / stenen zwak | 4 | donker hout 132,78,42 op 8 (213,98,65) |
| m2 f00/f10 | ja | ja | **ja** (donkergrijze stipjes: blauwe sneeuwlijnen 62,96,140 op 14) | **ja** (0,31–0,40) | ja (links vast) | ja | emmer **hout ja** (bruin 6/7) / stenen zwak; sneeuw grijs i.p.v. blauw | 4,5 | |
| m2 f01/f11 | ja | ja | ja (zie boven) | **ja** | ja | ja | emmer hout ja | 5 | enige ronde met een houten emmer |
| m3 f00–f11 | ja | ja | nee | **ja** (0,31–0,40) | ja (links vast in f00/f10) | ja | emmer **donkergrijs** (hout op 14, tegen nr. 14 in; band valt weg) | 4 | |
| m4 f00/f10 | ja | ja | nee | nee (0,17–0,24; blauw onder, licht boven) | links vast aan de omtrek | ja | emmer donkergrijs met tan (hout zwak) / stenen zwak | 5,5 | |
| m4 f01 | ja | ja | nee | nee | ja (links los met 1 px) | ja | zie boven | 6,5 | |
| m4 f11 | ja | ja | nee | nee | ja | ja | zie boven | 6 | |

**Afgekeurd:**
- m1: effen vlak, en de emmer is rood (geen hout).
- m2: effen vlak, plus grijze stipjes (een sneeuwtint op 14).
- m3: effen vlak, en de emmer is donkergrijs (hout op 14).
- m4 f00/f10: het linkeroog zit vast aan de omtrek. Dit is een grensgeval en niet hard afgekeurd.

**Top-3:**
1. **m4 f01**: de enige zonder effen vlak met beide ogen los. De schaduw volgt het model.
2. **m4 f11**: hetzelfde, met iets minder strak gezicht.
3. **m4 f00**: hetzelfde lijf, maar het linkeroog zit aan de omtrek.

Voor Jordi: **m2 f01** is de enige met een herkenbaar houten emmer, maar is afgekeurd op effen wit en vlekjes.
**Gerichte reparatie (binnen de regels):** er is geen reparatie van één tint die emmer en sneeuw samen goed maakt. Pal3 heeft geen bruin; pal5 heeft geen blauwe sneeuw. Wel kan de m4-sneeuwladderstap op m2 (pal5): 208,226,244 → 2 en 162,191,222 → 1 (120,156,190 staat al op 1). Dat is dezelfde stap die m4 van effen 0,31–0,40 naar 0,17–0,24 bracht, en de houten emmer blijft. De paletkeuze (blauwe sneeuw of houten emmer) is aan Jordi.

## 3. Yetitowel (model `sneeuwmonster_fase3/af/sauna_yeti.png`)
Voor alle fasen geldt:
- **C5:** hoogte 25 (f00/f01) of 26 (f10/f11), terwijl de wachtrij 22 ±3 noemt. f10/f11 zitten 1 px boven de norm.
- **Breedte:** 31–32. f01/f11 lopen van x 0 tot en met 31 en raken dus beide randen.
- **Gezicht:** in het model zelf al subtiel. Elk oog is 1 px (24,32,56) onder een blauwe lidlijn op rij 23–24, x 28 en x 33. In het icoon is elk oog 1 F-pixel met 4 erboven, maar het gaat op tussen grijze en blauwe spikkels. Op 1× en 3× is geen gezicht te zien.
- **Vlekken:** 96,140,156 (121 px, teal schaduw in gezicht, knieën en voeten) staat op **1 (grijs 115)** en 136,170,180 staat op 2 (grijs). Dat geeft grijze spikkels in het blauwwitte gezicht en lijf (nr. 14: één deel = één kleurfamilie).
- **Stenen:** de steenkern 52,50,58 (85 px) staat op 15 (lijnkleur). De schouderstenen worden zwarte klompen in de omtrek, de buik- en kniestenen zwarte streepjes met losse oranje stippen. Als "gloeiende stenen" is dat zwak.
- **Emmer:** klein maar aanwezig: tan met rood (m1/m2) of tan met grijs (m3).

| Ronde/fase | A | B | Vl | Ef | Oog | Neus/mond | Kenm. | Cijfer | Opmerking |
|---|---|---|---|---|---|---|---|---|---|
| m1 f00 | **nee** (geen gezicht te zien) | nee | **ja** | nee (0,14) | **nee** (1 px in spikkels) | 1 px, niet te zien | emmer ja (klein) / stenen zwak | 4 | |
| m1 f01 | nee | nee | ja | nee (0,15) | nee | nee | idem; raakt beide randen | 3,5 | |
| m1 f10 | nee | nee | ja | **ja** (0,26) | nee (lidlijn loopt door als één balk, pupil 1 px) | nee | idem; h 26 | 3,5 | |
| m1 f11 | nee | nee | ja | ja (0,27) | nee | nee | raakt randen; h 26 | 3 | |
| m2 f00 (gf) | nee | nee | ja | nee | nee (pupil + 1 witte px, verdwijnt in de spikkels) | nee | emmer ja | 4 | |
| m2 f01 | nee | nee | ja | nee | nee | nee | raakt randen | 3,5 | |
| m2 f10 | nee | nee | ja | ja | nee | nee | h 26 | 3,5 | |
| m2 f11 | nee | nee | ja | ja | nee | nee | raakt randen | 3 | |
| m3 f00 | nee | nee | ja | nee | nee | nee | emmer tan/grijs (hout op 14) | 4 | |
| m3 f01 | nee | nee | ja | nee | nee | nee | raakt randen | 3,5 | |
| m3 f10 | nee | nee | ja | ja | nee | nee | h 26 | 3,5 | |
| m3 f11 | nee | nee | ja | ja | nee | nee | raakt randen | 3 | |

**Afgekeurd:** alle 12. Er is geen oog te zien (A), er zijn grijze spikkels in gezicht en lijf, en f10/f11 hebben daarnaast een effen vlak.
**Top-3 (relatief):**
1. **m1 f00**: het minst effen, en de emmer is het duidelijkst.
2. **m2 f00**: het gf-oog heeft een witte px, wat het dichtst bij een officieel icoonoog komt.
3. **m3 f00**: dezelfde vorm als m1 f00, met een minder rode emmer.

**Gerichte reparatie (één tint, nagemeten in het model):** zet in de kleurtabel **96,140,156 → 5** in plaats van 1. Pal3 index 5 is 98,148,164, vrijwel dezelfde kleur. Deze tint is teal schaduw van de sneeuw (gezicht rij 21–29 en de benen) en geen steen. Dat haalt de grijze spikkels uit het gezicht, zodat de oogpixels (lid 4, pupil 15) niet meer opgaan in vreemd grijs. Ter info, geen tweede reparatie: de steenkern 52,50,58 staat op 15, en nr. 14 zegt dat alleen lijntinten op 15 horen. Daardoor smelten de stenen in de omtrek.

## Samenvatting
| Soort | Top-3 | Afgekeurd |
|---|---|---|
| Sloshie | m1 f10, m1 f01, m3 f10 | f00/f11 van alle rondes (kruisoog); overal een effen-grens (witte kop of lichtblauw vlak) |
| Saunowman | m4 f01, m4 f11, m4 f00 (m2 f01 = enige houten emmer, maar effen + stipjes) | m1 (effen, rode emmer), m2 (effen, stipjes), m3 (effen, grijze emmer); alle te hoog (28–29, C5) |
| Yetitowel | m1 f00, m2 f00, m3 f00 (alle onder de lat) | alle 12: geen gezicht te zien, grijze spikkels (96,140,156 op 1); f10/f11 effen; f01/f11 raken beide randen |

## Herkeuring (na de gerichte reparaties)
**Saunowman m5:** m2 (pal5) met 208,226,244 → 2 en 162,191,222 → 1. Hoogte 28–29, dus C5 blijft te hoog.
- **Wat beter is:** de emmer is overal als hout te herkennen (bruin/tan met grijze band). De sneeuw heeft nu een ladder: wit 33–34 %, grijs 2 en 1 onderaan 13–14 %. Licht boven, schaduw onder; geen groot effen vlak meer (zelfde witaandeel als m4).
- **Wat blijft:** donkergrijze stipjes, omdat de blauwe sneeuwlijnen 62,96,140 nog op 14 staan (E 11–13 %). Ze liggen wel langs de vorm (binnenlijnen) en zijn minder storend dan in m2. Het linkeroog zit vast aan de omtrek (contact 5–7 px).

| Fase | A | B | Vl | Ef | Oog | Mond | Kenm. | Cijfer |
|---|---|---|---|---|---|---|---|---|
| m5 f00 | ja | ja | licht (grijze stipjes) | nee | links vast | ja | emmer hout ja / stenen zwak (rood-oranje) | 5,5 |
| m5 f01 | ja | ja | licht | nee | ja (links het minst vast) | ja | ja | 6,5 |
| m5 f10 | ja | ja | licht | nee | links vast | ja | ja | 5,5 |
| m5 f11 | ja | ja | licht | nee | ja | ja | ja | 6 |

**Yetitowel m4:** m1 met 96,140,156 → 5.
- **Wat beter is:** de grijze spikkels zijn weg (1 staat niet meer in de top; 5 is 7–9 %). Gezicht en benen zijn nu één blauwe familie.
- **Wat blijft:** het gezicht blijft een mengeling van 4/5/6. De ogen zijn 1 px onder een lidlijn. Alleen in f10 en f11 zijn twee donkere oogvlekjes onder een lidbalk min of meer te zien. De stenen blijven zwarte klompen (kern op 15). f01/f11 raken beide randen, f10/f11 zijn 26 hoog.

| Fase | A | B | Vl | Ef | Oog | Neus/mond | Kenm. | Cijfer |
|---|---|---|---|---|---|---|---|---|
| m4 f00 | zwak | nee | nee | nee | nee (1 px) | nee | emmer ja / stenen zwak | 4,5 |
| m4 f01 | zwak | nee | nee | nee | nee | nee | raakt randen | 4 |
| m4 f10 | zwak | ja-ish | nee | grens (0,26 in m1) | net (lid + pupil) | nee | h 26 | 5 |
| m4 f11 | zwak | ja-ish | nee | grens | net | nee | raakt randen, h 26 | 4,5 |

**Bijgewerkte top-3:**
- **Saunowman:**
  1. **m5 f01**: houten emmer, schaduwladder, ogen het meest los.
  2. **m4 f01**: blauwe sneeuw zoals het model, maar de emmer is grijs.
  3. **m5 f11**
- **Yetitowel** (alles nog onder de lat A):
  1. **m4 f10**: als enige zijn de ogen net te zien en er zijn geen spikkels.
  2. **m4 f00**
  3. **m4 f11**
- **Sloshie:** ongewijzigd (m1 f10, m1 f01, m3 f10).
