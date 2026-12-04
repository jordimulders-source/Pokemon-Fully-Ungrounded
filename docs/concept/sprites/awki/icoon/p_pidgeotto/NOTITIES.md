# Princadee: Princadee-versie van het Pidgeotto-icoon (29 nov)

Opdracht (Jordi): "de ander pakt het icoon van pidgeotto erbij en gaat deze met elkaar vergelijken en een princadee versie van het icoon van pidgeotto maken".
Bron: `graphics/pokemon/pidgeotto/icon.png` (vanilla Gen 3, pal0). Bouw: `bouw.py` (omkleuren per onderdeel + gelogde fixes), vel: `vel.py`. Uitvoer: `icon.png` (32×64, P, index 0 transparant, pal5), `icon_8x.png`, `icon_anim.gif`, `vergelijk.png`, `check.txt`.

## 1. Vergelijking
**Pidgeotto-front ↔ Pidgeotto-icoon.** Het icoon is geen verkleining: de front staat rechtop naar rechts, het icoon is gespiegeld (kijkt links) en staat in een vliegende/springende houding, kop links-midden, lijf diagonaal, staart als waaier rechtsboven. Over blijft: kuif (als roze/rode massa met donkere strepen, 2 lobben, waait naar achter-boven), snavel (4 px, lichtroze), oog (1×2: grijs boven, wit onder, in zwarte lijn), lichte borst (geel 5, kleine vlek onder de kop), lijf + gevouwen vleugel (rood 6 met oranje 7-veerstrepen en donkergrijze e-schaduw), staartwaaier (geel/roze/rood in strepen), één poot onderaan met witte klauwtjes. Weg: de losse vleugelveren, de bruine kleur (pal0 heeft geen bruin → rood/oranje), alle fijne veertekening. Frame 2: poten blijven, kop + kuif 1 px links/omlaag, staart en lijf 1 px omhoog, vleugelpunt zakt linksonder (fladderen).
**Princadee ↔ Pidgeotto.** Zelfde bouw (vogel, kijkt links in de front en het model). Correspondentie: kuif ↔ kuif (Princadee: één gesloten vlammende wig van voorhoofd schuin naar achter-boven, geel → oranje → rood, paarse punt bovenaan); snavel ↔ snavel (donker, lichte bovenkant); oog ↔ oog (rood, witte glans, pupil, in zwart masker); borst ↔ witte keel; onderlijf ↔ goud/okerbuik; lijf/vleugel ↔ bruine rug/vleugel; staartwaaier ↔ rode staart (staat in het model ook omhoog achter het lijf); poten ↔ donkere poten. De opgeheven vleugel van de front heeft geen tegenhanger in het icoon (het model laat hem ook weg).

## 2. Wat veranderd is
- Vorm, houding, omlijning (hele rand 15) en schaduwopbouw = Pidgeotto, pixel voor pixel; alleen omkleuren per onderdeel (tabel `KLEUR` in `bouw.py`), donker blijft donker, licht blijft licht.
- Kuif: roze → oranje 13, rode/donkere strepen → rood 10, voorhoofdrij geel 9/oranje 13; punt 2 px paars 11 (bovenste pixels van de rechterlob). **Fix:** linkerlob weggehaald (6 px per frame) en 2 px rand dicht, zodat het één gesloten wig wordt zoals in de front/het model (Pidgeotto heeft 2 punten).
- Oog: **fix** = front-oog 1-op-1 als 2×2 op Pidgeotto's oogplek: [rood 10, glans 3 / rood 10, pupil 14]; pupil 14 omdat de front-pupil ook lichter is dan het masker. Masker: pixels rond het oog 14/15, rij boven het oog (donkere kuifstreep) → 14, 2 px eronder → 15.
- Snavel: lichtroze → donker 14 met lichtgrijze bovenrij 2. Keel: Pidgeotto's gele borst + roze kinvlek → wit 3 met lichtgrijs 2. Buik: rood/geel → geel 9 met donkergoud 8. Lijf/vleugel: rood 6 → bruin 6, oranje veerstrepen 7 → tan 7, schaduw e → 14. Staart: alles → rood 10, oranje 7 → 13, schaduw → 14. Poten: 14 met klauwtjes 2.
- Frame 2 met dezelfde regels uit Pidgeotto's frame 2 (verschuivingen per onderdeel in `F`); 1 randpixel (7,25) dicht (Pidgeotto heeft daar zelf grijs op de rand).

## 3. Meetwaarden (`check.txt`, `hoekig_meet.py`)
15/17 OK. Kleuren 11, rand 100 % 15, binnenlijnen 0,233, recht 0,06, trapjes 52,4, kleurvlakken 25, onderkant 30, midden 15,0, frame 2: voeten gelijk, bovenkant −1, 50 % anders.
NEE: hoogte 20 (doel ±23 bij front 59; Pidgeotto's eigen icoon is ook 20, de front van 59 komt door de opgeheven vleugel); pose-IoU 0,48 (zelfde reden: icoon volgt Pidgeotto's houding, niet de front met vleugel omhoog). Frame 2 volgt Pidgeotto (bovenkant 1 px omhoog i.p.v. omlaag, C8).

## 4. Palet
pal5: het enige icoonpalet met bruin (rug) én oranje + rood (kuif/staart), geel (buik) en paars (kuifpunt); hoofdkleuren blijven dus allemaal.

## 5. Eigen oordeel
C0 ± 6/10: leest als een Gen 3-vogelicoon (net zo druk als het Pidgeotto-icoon zelf), kuif met paarse punt, bruin lijf, witte keel, gele buik en rode staart herkenbaar. Twijfels: rug lichter bruin dan de chocoladebruine front (pal5 heeft geen donkerbruin); buik citroengeel i.p.v. oker; kuif en staart vrij druk gestreept (overgenomen streepstructuur van Pidgeotto); pupil 14 naast zwart masker is op 1× nauwelijks te zien. Geen keurder-agent gedraaid.
