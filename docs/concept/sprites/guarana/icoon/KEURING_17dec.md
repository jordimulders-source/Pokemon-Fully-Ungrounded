# Keuring party-iconen Guaraneye en Guarangle (gesprek 8, 17 dec)

Keurder-agent. Ik heb niets getekend of gewijzigd. Getoetst op ICOON_WERKWIJZE §0 (nr. 7, 14–17, 22, 29–31, 38 en de regel over effen vlakken), §1 (A/B, C0–C8) en §3/§3b. Ik heb alle 36 `icon.png` op 8–14× bekeken, naast Weepinbell, Victreebel, Bellsprout en Tangela (`icon_gba` + `anim_front_gba`) gelegd, de indexrasters uitgelezen en `icoon_check.py` gedraaid.
Jordi kiest. Ik filter alleen.

## Algemene metingen
- **Rondes die van elkaar afhangen:** bij Guaraneye hebben m1, m2 en m3 per fase **identieke indexrasters**. Alleen het palet verschilt: m1 pal1, m2 pal4 (rood 213,98,65, doffer), m3 pal5 (rood 10 = 213,98,65, licht = oranje 246,148,41). m4 (`gf`) wijkt alleen een paar oogpixels af. Bij Guarangle geldt hetzelfde voor m1, m2 en m3. m5 = m1 waarin 58,86,46 naar 4 gaat in plaats van naar 14.
- **Lichte vruchttint 240,136,104 (zalm) staat op 7 = roze 238,115,156**, een andere kleurfamilie (§0 nr. 14). Dat geeft losse roze eilandjes van 1 px in het rood. Guaraneye heeft er 1–4 per fase (bijv. m1 f01: (10,12) en (12,17)), Guarangle 8–10 per fase. In m3 (pal5) is die tint oranje. Oranje hoort bij dezelfde warme familie, dus daar is het geen vlek.
- **Donker vruchtrood 120,28,32 → 14 (grijs).** In het model is dat de rand en de binnenlijn van de bolletjes (nagemeten: rij 16–34 van de front). Het is dus terecht een lijntint. Na het halveren wordt het in de tros wel een grijs ruitpatroon (Guaraneye m1 f00, rij 16–17: `dededd`/`ededddeded`). Formeel is dat geen vlek, maar het maakt de kop wel tot een brei.
- **De vruchtschaduw valt weg:** 224,80,56 en 176,56,48 staan allebei op 13, dus de vrucht heeft één rode toon. De vrucht is klein en daarom geen groot effen vlak, maar ze heeft ook geen eigen licht of schaduw.
- **Groen:** 122,160,80 en 84,122,64 staan allebei op 4, dus de schaduwkant van de rank valt weg. Het licht is 5 (156,205,74). De officiële buren gebruiken in pal1 de ladder **6/5/4** (Victreebel: 47 px op 6, 46 op 5, 22 op 4; Weepinbell: 28 op 6, 35 op 5). Onze iconen hebben geen 6 en zijn dus donkerder en vlakker dan de buren.
- **C5 Guarangle:** alle 20 fasen zijn 25–26 hoog (doel 22 ± 3) en 31–32 breed (norm 16–27), dus het icoon raakt de rand van het vak. De oorzaak is 2× op een front van 63×52 (§0 nr. 5 verbiedt een andere factor). Ik meld dit alleen.
- **C4:** Guaraneye f10 is te hoekig (rechte randstukken 0,34) en f11 ook, met te weinig trapjes (44). Guarangle f00/f01 zijn in de meeste rondes te hoekig (0,33).
- Losse pixels: geen. Alle iconen zijn één samenhangend geheel.

## 1. Guaraneye (model `guarana/af/guaraneye.png`)
Kenmerken uit de NOTITIES: S-krul-rank met grijpranken, tros rode vruchten, 3 ogen (wit + pupil).
De rank en de S-krul zijn in alle fasen goed. De grijpranken zijn stompjes in lijnkleur, wat mag (C1). Het verschil tussen de fasen zit in de kop.

| Ronde/fase | A | B | Vlekken | Effen vlak | Oog als oog (leesbaar) | Kenmerken | Cijfer | Filter |
|---|---|---|---|---|---|---|---|---|
| m1 f00 | ja | nee | ja (2 roze) | nee | nee (wit in 5 snippers; ±1 van 3) | 3 ogen nee | 5 | af: ogen versnipperd |
| m1 f01 | ja | ja | ja, licht (2 roze) | nee | deels: 3 witte ogen, losse pupil alleen bij het bovenste; rechts en linksonder plakt de pupil aan de omtrek (3/3 als wit, 1/3 met pupil) | ja | 6 | roze px |
| m1 f10 | ja | nee | ja (1 roze) | nee | nee (5 snippers) | 3 ogen nee | 4,5 | af: ogen versnipperd, hoekig |
| m1 f11 | ja | nee | ja (3 roze) | nee | deels (2/3; middelste wit zonder pupil) | deels | 5 | af: 1 oog zonder pupil, hoekig |
| m2 f00 | ja | nee | ja (2 roze, op het doffe rood harder) | nee | nee (±1/3) | nee | 4,5 | af: ogen |
| m2 f01 | ja | ja | ja (2 roze) | nee | deels (3/3 wit, 1/3 pupil) | ja | 5,5 | roze px; rood doffer dan m1 |
| m2 f10 | ja | nee | ja (1) | nee | nee | nee | 4 | af |
| m2 f11 | ja | nee | ja (3) | nee | deels (2/3) | deels | 4,5 | af |
| m3 f00 | ja | nee | nee (oranje = zelfde familie) | nee | nee (±1/3) | nee | 5 | af: ogen versnipperd |
| m3 f01 | ja | ja | nee | nee | deels (3/3 wit, 1/3 pupil) | ja | 6 | **geen vlek**; rood doffer (213,98,65) |
| m3 f10 | ja | nee | nee | nee | nee | nee | 4,5 | af: ogen, hoekig |
| m3 f11 | ja | nee | nee | nee | deels (2/3) | deels | 5 | af: 1 oog zonder pupil |
| m4 f00 (gf) | ja | nee | ja (2) | nee | nee (5 snippers van 1–3 px) | nee | 4,5 | af: ogen |
| m4 f01 (gf) | ja | ja | ja (2) | nee | deels (3 witgroepen; oog linksonder heeft rood i.p.v. pupil op (9,19)) | ja | 5,5 | roze px |
| m4 f10 (gf, KEUZE-fase) | ja | nee | ja (1) | nee | nee (6 snippers) | nee | 4,5 | af: ogen versnipperd |
| m4 f11 (gf) | ja | nee | ja (4) | nee | deels (2/3) | deels | 4,5 | af |

**Top-3 Guaraneye**
1. **m3 f01**: drie ogen als drie witte vlakjes, en als enige vrij van vreemde kleur, omdat het licht in de vrucht oranje is en niet roze.
2. **m1 f01**: hetzelfde raster met het felste rood (hoofdkleur blijft), maar met 2 roze pixels op (10,12) en (12,17).
3. **m4 f01**: bijna gelijk aan m1 f01. Het `gf`-oog levert hier niets extra op.

Geen enkele fase heeft drie ogen met een losse pupil. Zelfs in de beste fase plakken twee pupillen aan de omtrek (§0 nr. 16 en 29).

## 2. Guarangle (model `guarana_fase2/af/guaraneye_fase2.png`)
Kenmerken uit de NOTITIES: vertakte liaan met lussen en blad, drie trossen, veel ogen (13).
Lussen, drie trossen en de liaan zijn in alle fasen aanwezig. De ogen worden in alle fasen een wit zigzagpatroon zonder leesbare pupil. De maat haalt C5 niet (zie boven).

| Ronde/fase | A | B | Vlekken | Effen vlak | Oog als oog (leesbaar van 13) | Kenmerken | Cijfer | Filter |
|---|---|---|---|---|---|---|---|---|
| m1 f00 | ja | nee | ja (10 roze) | nee | nee (±3–4 als witte stip; pupillen in lijnen opgelost) | ogen nee | 4 | af: grijs blad (binnenlijn 0,268), ogen |
| m1 f01 | ja | nee | ja (8 roze) | nee | nee (±4) | ogen nee | 4,5 | af: idem |
| m1 f10 | ja | nee | ja (8 roze) | nee | nee (±3) | ogen nee | 4 | af |
| m1 f11 | ja | nee | ja (8 roze) | nee | nee (±4) | ogen nee | 4 | af |
| m2 f00–f11 | ja | nee | ja (8–10 roze, op dof rood harder) | nee | nee (±3–4) | ogen nee | 3,5–4 | af: als m1, rood doffer |
| m3 f00–f11 | ja | nee | nee (oranje) | nee | nee (±3–4) | ogen nee | 4–4,5 | af: grijs blad, ogen |
| m4 f00 (gf) | ja | nee | ja (12 roze + ±10 losse witte px als spikkels) | nee | nee (1-px stippen, middelste tros bijna zonder wit) | ogen nee | 3,5 | af: spikkels |
| m4 f01 (gf) | ja | nee | ja (11 + spikkels) | nee | nee | ogen nee | 3,5 | af |
| m4 f10 (gf) | ja | nee | ja (14 + spikkels) | nee | nee | ogen nee | 3,5 | af |
| m4 f11 (gf) | ja | nee | ja (12 + spikkels) | nee | nee | ogen nee | 3,5 | af |
| m5 f00 | ja | nee (trossen brei) | ja (10 roze) | **ja, grens**: liaan bijna één toon (4 = 88 px, licht 5 = 8 px, geen groene schaduw) | nee (±3–4) | ogen nee | 4,5 | af: effen liaan, ogen |
| m5 f01 | ja | twijfel | ja (8 roze) | ja, grens (4 = 87, 5 = 9) | nee (±4) | ogen nee | 5 | af: effen liaan, ogen |
| m5 f10 | ja | nee | ja (8) | ja, grens (4 = 91, 5 = 11) | nee | ogen nee | 4,5 | af |
| m5 f11 | ja | nee | ja (8) | ja, grens (4 = 93, 5 = 13) | nee | ogen nee | 4,5 | af |

**Top-3 Guarangle** (relatief, want geen enkele fase haalt het filter)
1. **m5 f01**: het blad is groen in plaats van grijs, en het silhouet met lussen en drie trossen is het best te lezen. De liaan is wel bijna effen.
2. **m1 f01**: liaan met licht en schaduw, maar het blad wordt grijs (14 = 90 px).
3. **m3 f01**: dezelfde vorm als m1 f01, zonder roze eilandjes (oranje licht).

## Gerichte reparatie (alleen als Jordi het groen benoemt; §0 nr. 26/37: geen proberen-rondes)
Eén reparatie in de kleurtabel, zoals de officiële buren het doen (§0 nr. 24). Gemeten in de modellen en in `victreebel/icon_gba.png` en `weepinbell/icon_gba.png` (pal1).
- De **groenladder 6/5/4** in plaats van 5/4/14:
  - `166,198,108 → 6` (148,246,74)
  - `122,160,80 → 5`
  - `84,122,64 → 4`
  - `58,86,46` blijft zoals in de ronde: 14 (m1) of 4 (m5)
- Dan houdt de rank licht, midden en schaduw, zoals Victreebel en Weepinbell (§0 nr. 22). Bij Guarangle m5 verdwijnt dan ook de effen liaan.
- Voor de roze vlekjes is geen reparatie nodig: m3 is hetzelfde raster met oranje licht.
- De ogen kan ik binnen de regels niet repareren. Het probleem zit in de fase en de maat, niet in de vakken: die kloppen met het model (bijv. Guaraneye-oog 1 [17,19,22,22], pupil 2×2 op x18–19, y20–21).

## Herkeuring (na de reparatie met de groenladder: Guaraneye m5, Guarangle m6)
De groenladder 6/5/4 is toegepast:
- Guaraneye m5: 4 = 26–31 px, 5 = 31–36 px, 6 = 9–11 px.
- Guarangle m6: 4 = 54–64 px, 5 = 29–37 px, 6 = 8–13 px.

De rank heeft nu licht, midden en schaduw, net als Victreebel en Weepinbell. De effen liaan van Guarangle m5 is weg. De lime pixels (6) liggen in dezelfde familie als de rest van het groen en zijn dus geen vlek.

De kop is ongewijzigd: hetzelfde raster, dezelfde roze pixels (dezelfde coördinaten als m1/m5) en dezelfde ogen.
- Guaraneye m5 f00/f01 geven bij de binnenlijnen nu NEE: er staat minder grijs (14 = 9–11 px) in de rank. Ik zie dat als informatief, niet als fout.
- Guarangle m6 haalt C5 nog steeds niet: 25–26 hoog, 31–32 breed.

| Ronde/fase | A | B | Vlekken | Effen vlak | Oog als oog | Kenmerken | Cijfer | Filter |
|---|---|---|---|---|---|---|---|---|
| Guaraneye m5 f00 | ja | nee | ja (2 roze) | nee | nee (5 snippers) | 3 ogen nee | 5 | af: ogen |
| Guaraneye m5 f01 | ja | ja | ja, licht (2 roze: (10,12), (12,17)) | nee | deels (3/3 wit, 1/3 pupil) | ja | 6,5 | roze px |
| Guaraneye m5 f10 | ja | nee | ja (1) | nee | nee | nee | 4,5 | af: ogen, hoekig |
| Guaraneye m5 f11 | ja | nee | ja (3) | nee | deels (2/3) | deels | 5 | af: oog zonder pupil, hoekig |
| Guarangle m6 f00 | ja | nee (trossen brei) | ja (10 roze) | nee | nee (±3–4 van 13) | ogen nee | 4,5 | af: ogen |
| Guarangle m6 f01 | ja | twijfel | ja (8 roze) | nee | nee (±4) | ogen nee | 5,5 | af: ogen |
| Guarangle m6 f10 | ja | nee | ja (8) | nee | nee | ogen nee | 4,5 | af |
| Guarangle m6 f11 | ja | nee | ja (8) | nee | nee | ogen nee | 4,5 | af |

**Bijgewerkte top-3 Guaraneye**
1. **m5 f01**: drie witte ogen en nu een rank met licht en schaduw zoals Victreebel. Er staan nog 2 roze pixels in.
2. **m3 f01**: geen vlek (oranje licht), maar de rank is donkerder en vlakker.
3. **m1 f01**: hetzelfde raster als m5 f01, met de oude, donkere groenladder.

**Bijgewerkte top-3 Guarangle** (relatief; nog steeds geen fase door het filter, want de ogen zijn er in geen enkele fase)
1. **m6 f01**: groen blad met drie tonen, het beste silhouet en geen effen liaan meer.
2. **m5 f01**: hetzelfde silhouet, maar een bijna effen liaan.
3. **m1 f01**: liaan met schaduw, maar grijs blad.
