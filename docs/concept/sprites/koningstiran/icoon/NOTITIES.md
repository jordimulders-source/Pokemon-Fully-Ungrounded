# Sunperor-icoon

## k1–k2 (16 dec, ICOON_WERKWIJZE)
- Route: `kijkhoek: rechtop (model vast)`, model = `koningstiran/icoon/gemini/h_r3a.png`, `o_naar_icoon.py`.
- Onmisbare kenmerken: grote rode waaierkuif met paarse rand en gele stippen; rood masker met oog; donkerbruin lijf met gele buik; gouden staf.
- Gezichtstabel (natief.png): oog [24,15,2,3]. Snavel: geen vak.
- Palet pal5. k1: bruin lijf op 14 (grijs, §0 nr. 14) en buik oranje → k2 `vast`: lijf 6, buik 9/8, kuiflicht 13.

## k3 (16 dec)
- Keurder ronde 3: 4,5/10. Donkere oogtint = dezelfde brontint als de lijfschaduw (52,38,36): op 15 vlekken in het lijf, op 6 verdwijnt het oog; breedte 15, snavel wordt een witte klodder. **Status: vastgelopen** (3 rondes; past bij de eerdere conclusie over Sunperor). Ander model of andere route is aan Jordi.

## Geparkeerd (16 dec)
- Jordi: "Curiqui en sunperor even parkeren. Die hebben wss een andere aanpak nodig. Ronde 3 voor curiqui is wel best aardig. Ga ik in een nieuw gesprek mee verder".

## 16 dec, tweede gesprek
- Jordi: "Curiqui en Sunperor iconen maken. Let op de juiste aanpak en de definitie in de iconen."
- Oorzaak gebrek aan definitie: model h_r3a is 62 natieve px hoog, icoon 24 → factor 2,6; bij een niet-hele factor vallen binnenlijnen weg (k3: binnenlijnen 0,017, in-game 0,16) en de oogtint is dezelfde als de lijfschaduw. Een exacte 2× gaat niet (31 px hoog, doel 24).
- Volgende stap: nieuw kijkhoekmodel op 2× icoonmaat (±48 px hoog) met het gezicht uit grote vlakken: `icoon_pijplijn/prompts/CURIQUI_SUNPEROR_16dec.md`. Wacht op Jordi (Gemini).

## s1–s2 (16 dec, from scratch op h_r3a, o_naar_icoon)
- Jordi: "Sunperor heel raar. Meermaals niet het juiste model gebruikt. Daarna heel vaak een vlek zonder belijning. Elke keer de methode fout. Doe die from scratch met het model dat niet de front sprite is."
- s1/s1b: `donker_deel` 0,34/0,25 (binnenlijn van 1 natief px telt bij k 2,67); s2/s2b/s2c: k 2,3 (h 26), met/zonder verdikken. Binnenlijnen 0,10–0,13 (was 0,017), maar lijf nog één effen bruin vlak.
- Jordi daarna: "Nov_r4 komt nog het dichtst in de buurt qua methode, de rest is gewoon alelmaal effen vlekken." r4 = front in delen, kop 1,25/1,45 en kroon 1,05 apart geschaald, elk deel omlijnd, lijf 14, gezicht per pixel gezet. Botst deels met §0 nr. 1, 2, 5 en 14 → vraag aan Jordi welke delen van r4 gelden.

## s3–s5 (16 dec)
- Jordi: "Ja want je was weer bezig met effen vlakken maken zonder lijnen, dat was toch niet de afgesproken methode?" Klopt: s1–s2 gebruikten de k3-kleurtabel (alle lijfbruinen op 6). s3: ladder per deel (lijf 6/14, buik 9/8, kuif 13/10, rand 12/11). s4: alleen de donkerste lijftint op 14.
- Keurder ronde 4: s4 5, s4b 4,5 (kuif en masker één rood vlak, snavel witte klodder, oog weg). s5: kuifhoofdtint 13, snavel grijs 2/1. Keurder ronde 5: s5 5,5, s5b 5, s4 5; geen haalt B (gezicht klein, oog zwak); r4 blijft beter in gezicht en kuifrand.
- Status na 5 rondes: vel aan Jordi. Vel `icoon_pijplijn/vel_sunperor_s.png` (model | nov_r4 | s4 | s5 | s5b). Keuze aan Jordi.
- Jordi koos s3b ("S3b, alleen er zit nog een wit vlak tussen staf en hoofd, daar hoort gewoon niks te zitten"): ingesloten achtergrond tussen staf en kop werd wit; 4 pixels leeg → `af/`.
- Jordi: "Ok we zijn er bijna. Verleng de staf zodat de vleugel die vast houdt en zorg dat de linker poot terugkomt en er iets van het kleurpatroon in de kroon terug komt" → s6 (`s6_fix.json`, alle pixels gelogd): kroon rij 4–11 uit s5b (zelfde reductie, kuifhoofdtint 13: oranje stralen links/rechts, rood midden, gele stippen), staf x8–9 rij 17–19 tot de vleugel, linker poot x12–14 rij 28–29 zoals de rechter. Wacht op Jordi; `af/` is nog s3b-fix.
- Jordi over s6: "De kroon is minder goed geworden, de rest goed" → s7 (s3b-kroon, staf en linker poot uit s6) in `af/`.
