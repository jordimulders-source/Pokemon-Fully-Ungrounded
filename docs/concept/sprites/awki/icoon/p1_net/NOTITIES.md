# Princadee (awki) – icoon p1_net (afwerking van p1)

Opdracht (Jordi): "Princadee is ook zeker niet slecht, maar slordig afgewerkt ... 1 gaat gewoon zijn best doen om de sprite netjes te maken tov het model en de icoonregels (pupil ontbreekt bijv)".
Model = `../gemini/r1_compact.png` (natief raster 42×43 in `../p1/natief.png`). Palet pal5 (ongewijzigd, zelfde als p1).

## Bestanden
- `icon.png` (32×64, modus P, index 0 transparant, frame 1 boven), `icon_8x.png`, `icon_anim.gif`
- `vergelijk.png`: model | p1 | p1_net op 8× (beide frames), daaronder 1× en 2× tussen Pikipek, Trumbeak, Fletchling, Taillow, Rookidee, Pidgeotto, Spearow en Talonflame
- `gereedschap/`: de stappen als scripts (`bouw.py` → `fix1.py` → `fix2.py A` → oogkeuze E3 → `fix3.py` → `plaats.py`; `recht.py` toont de rechte randstukken). Paden in de scripts wijzen naar de scratchpad, ze zijn naslag.

## Stappen
1. **Andere reductie in plaats van de meerderheidsstem van `o_naar_icoon.py`.** Met o_naar_icoon (k 1,87 of 2,0, nieuwe kleurtoewijzing) bleef de kop een brij: bij een niet-gehele k krijgen de blokken wisselende maten. Nieuw: per icoonpixel het blok uit `natief.png` nemen, elke modelpixel naar een kleurgroep (omlijning, donkerbruin, bruin, goud, oker, geel, oranje, rood, grijs, wit, paars), lijnkleur alleen bij ≥ 60 % van het blok, anders de meest voorkomende vulkleur; 22×21, daarna 1 px rand 15 eromheen (`bouw.py`). Daarmee staan alle vormen op dezelfde plek als in het model.
2. **Kleuren tegen het model** (in het model gemeten waar welke tint zit):
   - buik: goud (224,167,82, bovenste deel) → 7, oker (176–188, onderste deel) → 8. Citroengeel 9 alleen nog waar het model echt geel is: voorkant van de kuif en het gele puntje onder de staart (244,224,110).
   - lichtpaars (12) eruit, de kuifpunt is alleen 11. Daarmee 11 kleuren.
3. **Kop (`fix1.py`), per pixel naar het model**: onder de gele kuifvoorkant een donkere maskerrij; snavel 2×2 grijs (2) met donkere onderkant (14) en rand; oog rechts van de snavel; witte wang eronder (3, grijs 2 als schaduwrand).
4. **Oog (§0 nr. 6)**: in de front is het oog rood met een donkerrode kern en een witte glans. In het icoon 2×2: glans (3) linksboven, rood (10) rechtsboven en linksonder, pupil (15) rechtsonder; rechts van het oog bruin (6) zodat de pupil afsteekt. Vier varianten bekeken (`E1`–`E4`), E3 gekozen.
5. **Staart**: dubbele rand weg, grijze (14) streepjes in het rood → rood, zoals in het model (daar zijn het donkerrode lijnen).
6. **Voeten (`fix2.py`)**: linkervoet onder de buik zoals in het model; de onderste rij was een dichte zwarte plaat van 2 px, nu alleen rand onder de tenen.
7. **Rond (`fix3.py`, C4, §0 nr. 16)**: alleen hoeken weggehaald waar rechte randstukken van ≥ 4 px zaten, steeds getoetst aan de modelomtrek: staarttop smaller (model loopt toe), rechterhoeken van de staartveer eraf, linkerrand van de staart schuin zoals in het model, buik links twee hoekpixels eraf, hals één pixel in (model: x 2 op die hoogte), rand onder de tenen open, hoek onder de gele staartpunt eraf. Geen inhammen dichtgezet, geen nieuwe vormen.
8. **Frame 2**: zoals het script: bovenkant 1 px omlaag, voeten blijven.

## Meetwaarden (icoon_check.py, hoekig_meet.py, staart_vergelijk.py)
| | p1 | p1_net | norm |
|---|---|---|---|
| hoogte / breedte | 23 / 23 | 24 / 23 | ±23 / 16–27 |
| onderkant, midden | 29, 15,0 | 29, 15,0 | 27–30, 14,5–16,5 |
| kleuren | 11 | 11 | 6–11 |
| omlijning dicht, = 15 | 1,00 / 1,00 | 1,00 / 1,00 | 1,00 |
| binnenlijnen | **0,289** | 0,206 | 0,09–0,26 |
| recht | **0,36** | 0,00 | ≤ 0,27 |
| trapjes | **39,1** | 51,8 | ≥ 46 |
| kleurvlakken | 17 | 23 | 10–42 |
| dunne delen (C1) | 0,02 | 0,03 | ≤ 0,05 |
| frame 2 anders | 0,03 (NEE) | 0,05 (NEE) | 10–50 % |
| pose-IoU met front | 0,42 (NEE) | 0,47 (NEE) | ≥ 0,55 |

De twee NEE's blijven over: frame 2 volgt de vaste regel (1 px omlaag), wat dit script altijd onder de 10 % houdt; de IoU komt doordat het model bewust een compacte pose heeft en de front de vleugel omhoog heeft (bij p1 al zo).

## Eigen keuring
- **C0: 6/10.** Naast Pikipek/Trumbeak/Pidgeotto leest hij als een bruine vogel met kuif, witte wang en rode staartveer; de vormen zijn rond en de vlakken groter dan in p1. Hij is wel voller/massiever dan de meeste vogeliconen (komt uit de compacte pose van het model).
- C1 OK (0,03) · C2 OK · C3 OK (11 kleuren, één palet, licht boven/links op de buik) · C4 OK · C5 OK · C6: kop en lijf op één factor (model zelf is al chibi) · C7: pupil en glans zichtbaar, maar op 1× klein · C8 volgens de regel.
- Geen verse keurder-agent gedraaid (niet beschikbaar in deze opdracht); dat moet nog vóór Jordi (§0 nr. 26).

## Twijfels
- Borst in 7 (licht goud) leest op 1× als vrij bleek crème; met alles in 8 (variant B) wordt de buik vlak olijfgeel. Gekozen voor 7/8 omdat het model daar ook twee tinten heeft.
- Het lijf is bruin 6 met grijs 14 als donkere tint; pal5 heeft geen donkerbruin, dus de schaduw is grijzig.
- Het oog is op 1× vooral een donker vlekje met een wit puntje.
