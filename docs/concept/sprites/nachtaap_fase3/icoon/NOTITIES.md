# Curiqui-icoon

## k1–k2 (16 dec, ICOON_WERKWIJZE)
- Route: `kijkhoek: zwevend (model vast)`, model = `nachtaap_fase3/icoon/gemini/h_r2b.png`, `o_naar_icoon.py`.
- Onmisbare kenmerken (SPEC/front): lavendelblauwe muriqui met witte boogstrepen op de rug; wit maansikkelhaar op de kop; roze snuit; cyaan oog; opgerolde spiraalstaart; hand met cyaan glans.
- Gezichtstabel (natief.png, [y,x,h,w]): oog [21,8,2,4]. Mond: in de roze snuit, geen vak.
- Palet pal2. k1: kleur.py zette het lijf in paars 11/12 (te paars) → k2 `vast`: lijf blauw 5/4, snuit 12, donkerste lijftint 15.

## k4 (16 dec)
- Keurder ronde 3: k3 4,5/10 (lijf indigo, ogen lezen niet: pal2 heeft geen cyaan). k4 pal4: lijf wordt grijsblauw (hoofdkleur kwijt). **Status: vastgelopen** (4 rondes). Ogen in het masker en de spiraalstaart overleven de reductie van dit model niet; volgende stap (ander model of andere route) is aan Jordi.

## Geparkeerd (16 dec)
- Jordi: "Curiqui en sunperor even parkeren. Die hebben wss een andere aanpak nodig. Ronde 3 voor curiqui is wel best aardig. Ga ik in een nieuw gesprek mee verder".

## k5, m1 (16 dec, tweede gesprek)
- Jordi: "Curiqui en Sunperor iconen maken. Let op de juiste aanpak en de definitie in de iconen."
- k5: o_naar_icoon met `k: 2` (exacte 2×), oog cyaan → licht 3/5. m1: natief raster (ruis dE<8 samengevoegd) → half_icoon via maak_varianten, pal2, oogvakken `licht` (fase oy1 ox1, beide OK). Beide: kop verwassen, masker en spiraal weg. Oorzaak: masker, ogen en snuit zijn in het model lijnen van 1–2 px; die overleven geen enkele halvering.
- Volgende stap: nieuw kijkhoekmodel met het gezicht uit grote vlakken en de figuur op 2× icoonmaat: `icoon_pijplijn/prompts/CURIQUI_SUNPEROR_16dec.md`. Wacht op Jordi (Gemini).

## Front als model (16 dec, §0 nr. 24)
- Ronde f1: front `docs/concept/sprites/nachtaap_fase3/af/nachtaap_fase3.png` via maak_varianten, pal2, gezichtsvakken zie `f1.json`.
