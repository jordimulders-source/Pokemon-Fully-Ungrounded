# Hooiwagen: eindkeuring (Dragonfly Cave) op r9

**Basis:** `r9/sprite.png` (Jordi: "R9 is netter gek genoeg. Maar de lijnen van de poten zijn een beetje schokkerig" · "geen lijnen opnieuw hertekenen, alleen pixel fixes").
**Bestanden:** `sprite.png`, `sprite_8x.png`, `vel.png` (eindkeuring | r9 | model op 8×; 1× en 2× op licht en donker naast Ariados, Surskit, Kingler, Scizor en Crawdaunt, `_gba`). Scripts staan in `gereedschap/` (`stap1_poten.py`, `stap2_lijnen.py`, `stap3_eind.py`, `vel.py`). Tussenstappen: `stap1.png` en `stap2.png`.

## Oordeel
**PASS.** Er is niets hertekend. De vorm, het silhouet en de kop zijn gebleven:
- kop en lijf (rij ≤ 27) wijken 0 px af van r9;
- palet ongewijzigd: 15 kleuren + transparant;
- geen zwarte 2×2-blokjes.

**Wat de pootlijnen schokkerig maakte:** het was niet zozeer één slechte trap. Beide randen van een poot stapten op verschillende rijen. Daardoor sprong de breedte heen en weer (L1: 3,3,4,3,3,4,4,3…), en het glanspixel verscheen en verdween mee. Ariados en Surskit laten beide randen tegelijk stappen.

**De fix, per poot:**
- Per rand is een gelijkmatige traplijn gekozen. Elke rij schuift hooguit 1 px.
- De breedte van boven naar onder neemt nu alleen toe (de uitloop naar de laars blijft) en springt nooit terug.
- Dezelfde rij-opbouw als in r9:
  - rood 3 px = selout, basis, zwart;
  - rood 4 px = met glans;
  - verre poot = b(b)ce.

## Wat er veranderde (74 px t.o.v. r9)
| Zone | px |
|---|---|
| Kop/lijf (rij ≤ 27) | 0 |
| Bovenpoten + knieën (rij 28–36) | 22 |
| Onderpoten (rij 37–55) | 48 |
| Voeten (rij 56–63) | 4 (alleen de aansluiting van L1/L4) |

Het silhouet verschilt 29 px van r9. Dat zijn allemaal pootranden die 1 px verschoven.

### 1. Onderpoten: trappen (rij 37 tot aan de voet)
Elke trap is het aantal rijen dat een rand op dezelfde x blijft.

| Poot | Links: r9 → nu | Rechts: r9 → nu | Breedte nu | Randen verplaatst |
|---|---|---|---|---|
| L1 (voor links) | 2-3-3-3-2-3-2-2 → 3-2-3-3-2-3-2-2 | 3-4-4-4-5 → 3-5-5-5-2 | 3→4→5→6, niet-dalend (was 3,3,4,3,3,4,4,3…) | 7 |
| L2 | 3-3-4-3-3-3 (gelijk) | 4-6-6-3 → 3-7-6-3 | 3→4→5 | 1 |
| L3 (ver links) | 2-4-3-3-4-3 → 3-2-3-4-4-3 | 3-4-5-5-2 → 3-5-4-4-3 | 3→4 | 5 |
| L4 (voor rechts) | 4-8-7-4 → 4-8-8-3 | 3-5-4-4-5-2 → 4-4-4-4-4-3 | 3→4→5 | 3 |
| L5 (ver rechts) | 6-7-6 → 4-8-7 | 3-5-4-4-3 → 4-4-4-4-3 | 3→4→5 | 4 |
| L6 (rechts) | 2-4-4-4-4-2 → 3-3-4-3-4-3 | 2-3-3-2-3-2-3-2 → 3-3-2-2-3-2-2-3 | 3→4→5 | 6 |

Gecontroleerd: tussen alle poten blijft 1 px lucht.

### 2. Omlijning (gids r. 80–170 en 340–470)
- **Trapfouten in de bovenpoten:**
  - L2: een uitstekende pixel weg (18,32). De linkerrand loopt nu evenwijdig aan de rechter.
  - L6: rij 29 is 1 px naar rechts geschoven. Er zat een sprong van 2 px in; de randen lopen nu 45-46-47-48-49 / 48-49-50-51.
- **Zwart en bruin om en om op één rand → overal zwart aan de schaduwkant:** 12 px van bruin `a` naar zwart:
  - L1 bovenpoot rechts: 3 px;
  - L2 bovenpoot en knie rechts: 6 px;
  - L6 bovenpoot en knie rechts: 2 px;
  - één bruine pixel in de zwarte buiklijn (28,28).
- **Lichtkant L6-bovenpoot:** daar stonden bruin `a` en bordeaux `c` door elkaar. Nu alle 5 px de eigen donkerste rode tint `4` (outline base).
- **Aansluiting buiklijn op L4:** losse bruine pixel (36,29) → selout rood `3`.

### 3. Schaduw en tinten (gemeten, niets veranderd)
- **Licht en schaduw:**
  - licht linksboven met een glansband;
  - schaduw als sikkel rechtsonder op het lijf, met gebogen grens;
  - crème buik met de schaduwkant rechtsonder.
- **Helderheidsstappen** (Taillow ±30–40):

  | Groep | Stappen |
  |---|---|
  | Rood (1-2-3-4) | 39 / 29 / 25 |
  | Aarde (8-9-a) | 38 / 33 |
  | Crème (5-6-7) | 38 / 62 |

- **Hue shift** zit erin: rood loopt van oranjerood naar paarsrood, aarde van oker naar roodbruin.
- **Losse pixels:** geen nieuwe. De overgebleven "losse" tinten liggen diagonaal aaneen (glansstreep, aardevlekken uit het model).
- **Niet gedaan:** gladstrijken of middelen.

## Ter info voor Jordi (ontwerpvragen, niet uitgevoerd)
- De onderste helft van de aardepoten heeft een donkerbruine lijn `a` aan de schaduwkant, het rode deel een zwarte. Volgens de gids is de schaduwlijn zwart. Dit is in r9 zo gelaten: het wisselt alleen bij de overgang van materiaal, niet om en om.
- De verre laarzen (L3, L5) zijn één vlakke antraciettint zonder lichtrand, zoals in het model.
- L4 houdt aan de binnenkant twee lange rechte stukken van 8 px (de modelhelling is bijna verticaal, zie het r9-rapport). Die kunnen alleen korter als L4 schuiner gaat dan het model.
