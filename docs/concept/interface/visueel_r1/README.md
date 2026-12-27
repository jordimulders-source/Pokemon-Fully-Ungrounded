# Minder Emerald: visuele ronde 1 (27 dec)

Vraag van Jordi: "Het moet visueel eigenlijk vrijwel niks meer weg hebben van pokemon emerald". Negen ideeën van Claude; hieronder zijn reactie en wat er te zien is. Niets zit in de ROM. Alles gemaakt zonder Gemini.

| Nr. | Idee | Jordi (27 dec) | Te zien |
|---|---|---|---|
| 1 | Gevecht in het landschap, zonder schijven | "1 prima, maar wordt dat niet een beetje too much, dat dingen elkaar gaan blokkeren" | emulator: `1_gevecht_dag_avond_nacht.png`, `1_dubbelgevecht.png`, `1_gevecht_surf_regen_beving.mp4` |
| 2 | Uitzichtpunten | "lijkt me tof, dat we een aantal geijkte uitzichtpunten pakken, maar moeten we wel denken waar, hoe we dat in de map visualiseren ook" | nog niets |
| 3 | Plaatsnaam groot bij het eerste bezoek | "ja super vet" | schets `3_…gif` |
| 4 | Lucht en weer per gebied | "hoe ga je dat tonen?" | schetsen `4a`–`4c` |
| 5 | Wereld die reageert | "wat kunnen we zonder dat we allerlei gemini assetes moeten creëren?" | schets `5_…gif` (bestaande Wingull) |
| 6 | Overgang naar een wild gevecht per gebied | "dat wil ik eerst in actie zien" | schetsen `6a`–`6c` |
| 7 | Surfen op je eigen Pokémon | "dit lijkt me vrijwel onmogelijk" | schets `7_surf.png` (bestaande overworlds) |
| 8 | Evolutie op de plek zelf | "heb ik geen voorstelling van, eerst tonen" | schets `8_evolutie.gif` |
| 9 | Dialoogvak; portretten | "portretten wordt ook gemini werk, nieuw dialoogvak moet je ook eerst laten zien" | `9_dialoogvak_oud_A_B_C.png` (linksboven het huidige, uit de game) |

## Bevindingen uit de emulator (nr. 1)
- Een achtergrond past: 256x112, 3 paletten, 382–436 van de 640 tegels. Vijf uit de opening komen in aanmerking; de hoogvlakte is nieuw. `achter.py` maakt `tiles.png`, `map.bin` en `palette.pal`.
- **Botsing gevonden:** aanvalsanimaties kleuren alleen BG-paletten 1–3 mee, de achtergrond gebruikt 2–4; bij Rain Dance bleven er lichte vakjes staan. Oplossing (getest, niet doorgevoerd): masker `0xe` → `0x1e` in `GetBattlePalettesMask` (`src/battle_anim_mons.c`) en `0xE` → `0x1E` in `src/battle_anim_normal.c`.
- De grond moet boven y = ±54 beginnen, anders zweeft de tegenstander.
- Avond en nacht = alleen andere paletten; in de proef in het geheugen getint, nog niet ingebouwd.
- Achtergrond stil laten: bewegende lagen zijn nodig voor de aanvallen.

## Nog oud (`nog_oud.png` = beelden uit de game)
Gezien in de emulator: dialoogvak, ja/nee-vak, starterkeuze, wandklok, ei uitkomen. Op grond van de code en de graphics (geen eigen stijl erin): plaatsnaambordje, evolutie, PokéNav, zoekscherm van de Pokédex, Hall of Fame, aftiteling, mail, bessenscherm, ruilscherm.
