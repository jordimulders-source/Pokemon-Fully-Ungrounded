# Gezicht fase 2
Jordi over ek1 (30 nov): "vind hem best oke, alleen ogen en mond hebben een hele andere vorm".
`model_vs_ek1_raster.png`: model met spriteraster (x 12–29, y 22–37) naast ek1.

## Ronde g (30 nov): oog en mond uit het model overgenomen op ek1
Bestanden: `g1.png`, `g2.png` (+ `_8x`), `vel.png` (per rij: model met spriteraster x 12–29 / y 22–37 op 16× | sprite met
raster | sprite zonder raster; onderaan ek1/g1/g2 op 8×, 2× en 1×). Opnieuw bouwen: `python3 maak.py; python3 vel.py`.
`maak.py` bewijst met asserts: silhouet (index 0) identiek aan ek1, alle gewijzigde pixels binnen x 14–29, y 26–36
(dus diff 0 daarbuiten). g1 = 23 px, g2 = 22 px t.o.v. ek1. Geen pupil (ontwerpregel), alleen bestaande paletindexen.

Gemeten in het model (spritecoördinaten, geometrie zoals in de opdracht; crème = r>235, g>200):
- **Oog**: schuine amandel/parallellogram, crème kern x 19,9–22,8 × y 29,7–31,6, met oranjegele rand vanaf y 29,4.
  Bovenkant schuift naar rechts (rij 29: x 21,2–22,8), onderkant naar links (rij 31: x 19,9–21,8). Netto ±3 × 2,2 px
  (niet 4 × 2: de donkere "ring" eromheen is de bestaande paarse schaduw). Op spritecellen: rij 29 x21–22, rij 30 x20–22,
  rij 31 x20–21 = 7 px (ek1 had 5: rij 30 x20–22, rij 31 x20–21, zonder de schuine bovenrij).
- **Verre oog**: x 15,1–15,7 × y 29,4–30,95 = 1 × 2 px (ek1 had alleen (15,30)).
- **Mond**: lichte oranje lijn van de snuitpunt naar achteren omhoog, middens: x17 34,5 · x18 34,2 · x19 34,0 · x20 34,0 ·
  x21 33,5 · x22 33,0 · x23 donkerrood ±32,5–33,5 (einde). Eronder een rode band (7) ±1 px (x18–23), daaronder een
  zwarte lijn op y ±35,2 van x17 tot x22 (bij x21 zit in het model een wit gaatje naar de achtergrond; silhouet blijft,
  dus zwart). Snuitpunt (16,34) is in het model zwart (buitenlijn). Kleur loopt van licht (b bij x18) naar rood (x22–23).

### Gelijk in g1 en g2 (oog + zwarte lijn), 15 px
| pixel | ek1 → g | modelcel (4×4 subcellen, dichtstbijzijnde paletindex) |
|---|---|---|
| (21,29), (22,29) | 5, 4 → b | bovenrij amandel: oranjegeel boven, crème onder (`7bbb`/`bddd`, `bbb7`/`ddc4`) |
| (20,30) | d → c | linkerpunt: `ebcc`/`ccdd` |
| (22,30) | c → d | kern: `ddc4`/`ddce` |
| (21,31) | b → c | onderrij: `dddc`/`cccb` ((20,31) c en (21,30) d bleven) |
| (15,29) | 5 → b | verre oog bovenhelft, oranjegeel/crème |
| (16,34) | a → 1 | snuitpunt zwart (`1f11`) |
| (17–22,35) | 7,2,2,2,3,2 → 1 | zwarte lijn onder de mond (`1111`, `11ff`, `ffff`, `fff3`, gaatje, `6fff`) |

### Mond: de echte keuze zit bij x19–20 (lijn valt in het model precies op y 34,0, de grens tussen rij 33 en 34)
- **g1** (rode band zoals het model): lijn (17,34) a, (18,34) b, (19,33) a, (20,33) a, (21,33) 9, (22,33) 9, (23,32) 7;
  rode band (19–22,34) 7 en (23,33) 7. Lijnstappen 2-4-1; band en lijn allebei zichtbaar zoals in het model.
- **g2** (lijn als één doorlopende boog): lijn (17–20,34) a b a a, (21,33) 9, (22,33) 9, (23,32) 7; rode band alleen
  (21–22,34) 7 en (23,33) 7; (20,33) a → e (oud ek1-oranje boven de lijn weg). Lijnstappen 4-2-1 (vloeiende kromming
  omhoog), maar onder x19–20 geen rode band.
