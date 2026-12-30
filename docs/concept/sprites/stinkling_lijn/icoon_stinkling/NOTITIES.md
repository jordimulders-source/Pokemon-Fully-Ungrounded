# Icoon Stinkling (hoatzin fase 1) (17 dec, gesprek 9)
- Route: front als model (ICOON_WERKWIJZE §0 nr. 28/32). Model = `stinkling_lijn/af/stinkling.png`.
- Onmisbare kenmerken (SPEC/front): uncanny hoatzinkuiken: te lange grijze poten, kale gevouwen grijze vleugels, klein zwart donslijf met gelige tinten, kromme grijze snavel, oog met grijze ring (OVERDRACHT_KUIKEN).
- Gezichtstabel: oog `donker` [22,25,24,27] (2×2 zwart oog in een grijze ring; GF-donkere vogels zoals Murkrow/Spearow: 1 donkere pixel); geen mond (snavel = gewone reductie).
- Wegvallen: niets bewust.
- Rondes (configs `m<n>.json`, alle rasterfasen in `m<n>/`):
  - m1 pal0: vleugels/poten/snavel grijs 2/1, lijf 1/14, donkerste schaduw 15 (model is daar bijna zwart), olijf dons 4
  - m2 = m1, lijf: 53,56,64 van 15 naar 14 (keurder: lijf was één blok 15)
- Keurder 17 dec: m1 geen kandidaat (lijf één blok 15, effen); m2 kandidaat f01 (6,5), f00 en f11 (6); f10 oog gaat op in de lijnen (5). Rapport: `icoon_pijplijn/keurder_gesprek9_17dec.md`. Vel: `icoon_pijplijn/vel_gesprek9_alle_rondes_17dec.png`.
- m3 = m2 met oog `pupil` [20,24,24,28] (zwart oog + grijze ring; oud vak [22,25,24,27] lag 1 px naast); na Jordi 17 dec: "Terroraxe 2.3, mainglass 2.4 zijn de enige met goede ogen" (§0 nr. 39).
- Keurder m3: oog goed (nr. 39) in alle fasen; kandidaat f00/f01/f11 (6,5), f10 (6). Vel: `icoon_pijplijn/vel_gesprek9_alle_rondes_17dec_b.png`.
- Jordi 17 dec: "Stinkling linksonder" -> m3 f00 in af/.

---
Oudere pogingen (vervallen routes, naslag):

# Hoatzin fase 1-icoon (route 2, batch B, 28 nov): OVERGESLAGEN
- Rondes r1–r4 (pal2 grijs; r3/r4 exacte 2× + schrappen, oog 1-op-1 [25,20,2,4]); beste poging r3, eigen cijfer 5.
- Waarom niet af: de ronde donkere romp wordt een smal blok dat niet van de omlijning te onderscheiden is (front bijna geheel donkergrijs met zwarte lijnen, palet heeft maar 14/15 in dat bereik); het geheel leest als een streepjesfiguur. Lichtere toewijzing (r4) helpt niet.
- Voorstel latere aanpak: onderdelen-methode (romp als ronde vorm groter houden, poten als stompjes).
