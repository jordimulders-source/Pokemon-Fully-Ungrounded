# Testkaarten in de eigen stijl, ronde 3 (22 dec)

Jordi: "Ik wil testmaps zien in de eigen stijl van Sielo" en "je kan niet dingen maken die niet in de game kunnen". Elk beeld hier is daarom **teruggelezen uit echte GBA-bestanden** (tegels, paletten, metatiles, kaart): wat de hardware niet kan, kan ook niet op het beeld staan.

| Kaart | Script | Maat | Tegels (max 1024, 16 vrij voor deuranimaties) | Paletten (max 13) | Metatiles (max 1024) | Zichtbaar anders dan de tekening |
|---|---|---|---|---|---|---|
| `zoutvlakte.png`: spoordorp van oude treinwagons op een zoutvlakte | `zout.py` | 48×42 | 1008 (getekend 1345) | 13 | 920 | 0,88% |
| `paaldorp.png`: paalwoningen en een maloca in de jungle | `jungle.py` | 46×46 | 1008 (1064) | 13 | 765 | 0,12% |
| `terrassenstad.png`: Inca-stad rond ronde terrassen | `terras.py` | 46×50 | 1008 (1261) | 13 | 872 | 0,35% |
| `ruines.png`: verlaten ruïnes met de slapende Huacasa | `ruine.py` | 44×48 | 1008 (1030) | 4 | 805 | 0,01% |
| `watervalstad.png`: de stad uit proto2 opnieuw, gebouwen met volume | `waterval.py` | 46×50 | 1008 (1275) | 13 | 891 | 0,84% |

- **Emulator** (`emulator.png`): alle vier hebben tijdelijk in de ROM gestaan; de speler liep zelf naar vier plekken per kaart (deuren, over trappen, door de poort) en kwam overal aan. De kaarten staan **niet** in de ROM; er zijn geen warps, NPC's, wilde Pokémon of deuranimaties. De bomenrand buiten de kaart is een noodvulling.
- **Watervalstad** is later toegevoegd en apart belopen (acht punten, `emulator_watervalstad.png`); plattegrond uit `watervalstad.py`, oevers en eiland grilliger gemaakt.
- **Zoutvlakte is het krapst:** 337 bijna gelijke tegels zijn samengevoegd; dat geeft kleine vlekjes (dak van het Center, blokken van de gym, waterkant). Minder verschillende gebouwen lost dat op.
- **Huacasa staat nooit in een bewoonde stad** (Jordi: "hele idee is dat huacasa op een verlaten ruine lijkt"), maar tussen natuur en andere ruïnes. Huacasa alleen kost ±262 tegels en 1 palet.
- **Verbonden kaarten** delen in de game hun primaire tileset. Hier gebruikt elke kaart het hele budget alleen; een stad met een aansluitende route moet dus gezamenlijk worden ingedeeld.
- Inhoud (gebouwen, indeling, NPC's van Emerald) is voorbeeld, geen besluit over steden.

## Werkwijze
`tools/concept/kaarten/`: `gba.py` (omzetter en teruglezer), `veld.py` (ondergrond, water, kliffen, trappen, objecten, botsing, bereikbaarheid), per kaart een script (±20 s; `python3 zout.py`), `tel.py <script>` (waar gaan de tegels heen), `rom_test.py` (tijdelijk in de ROM, zet alles terug):
```
python3.11 tools/concept/kaarten/rom_test.py bouw <werkmap>
python3.11 tools/concept/kaarten/rom_test.py beeld <werkmap> terrassenstad 7,41 22,10 UPx3
```
`data/<kaart>/` bevat de GBA-bestanden (`tiles.png`, `paletten.pal`, `metatiles.bin`, `lagen.bin`, `map.bin`, `botsing.bin`).

## Feedback van Jordi (22 dec)
"voor deze prima, er zitten nog wat typische AI dingetjes in die beter kunnen, wat inconsistenties, maar met deze stijl kunnen we vooruit". **De stijl staat dus; dit is de basis.** Later netter maken (Jordi: "dat komt allemaal wel"):
- **Zoutvlakte:** "moet wat netter, met wat gekke driehoeken, de treinen zijn niet zo super mooi gelukt, maar het is een basis, de poke center en mart daar vind ik dan wel weer geinig".
- **Ruïnes:** "een aantal van de huisjes niet consistent en mooi".
- **Alle kaarten:** "ja dingen té geometrisch maken wordt sws een aandachtspunt".
