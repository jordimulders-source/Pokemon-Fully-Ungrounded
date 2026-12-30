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

## Oordeel van Jordi over de schetsen (27 dec)
- "qua lucht zie ik amper wat je bedoelt, behalve de bewolking, die is wel tof, evolutie in het landschap vet, surfen loijkt nergens op omdat je in een pokemon zit"
- **4a wolkenschaduw:** goed. **4b lichtbundels en 4c hitte:** werken zo niet, te subtiel; alleen nog tonen als het veel duidelijker zichtbaar is.
- **Hitte (Jordi, 27 dec):** "ja maar hitte moet ook bijv niet vervelend worden". Uitwerking Claude: geen beeld dat de hele tijd golft; hooguit kort of af en toe, anders weglaten.
- **8 evolutie in het landschap:** goed als idee.
- **7 surfen op je eigen Pokémon:** geschrapt.
- **3 en 9:** Jordi, 30 dec: "laat een agent dialoogvak A en de plaatsnaam inbouwen"; in de ROM.
- Nog geen oordeel: 5, 6a-6c.

## In de ROM (27 dec, "Bouw allebei in")
Filmpjes uit de emulator: `rom/wolkenschaduw.mp4` (drie verschillende dagen), `rom/evolutie.mp4`, `rom/evolutie_waterval.mp4`.
- **Wolkenschaduw:** weer `WEATHER_SUNNY_CLOUDS`. Gebieden (keuze Claude): Hoogvlakte, Zoutvlakte, Bergroute, Hoogmeer, Meerroute, Inkapad 1 en 2, Tafelberg, Meren, Wijnvallei, Kustpad, Spoorroute. Ander gebied: `weer=W_` in `sielo_regio.py` (of `sielo_inhoud.py`). Na elke wolk 7 tot 19 seconden pauze, 's nachts niet.
  - **Elke wolk anders (Jordi, 28 dec: "kan dat niet meer random?", "wolken mogen verschillende groottes"):** zestien getekende delen; per wolk worden er toevallig een tot vier gekozen, gedraaid en aan elkaar gelegd, van klein plukje tot grote bank.
  - **Wind (Jordi, 28 dec: "realistisch met hoe het irl zou zijn"):** richting en kracht horen bij de dag, dus alle wolken drijven dezelfde kant op. Meestal komt de wind uit het oosten; hij houdt een paar dagen aan met kleine verschillen, tot een weersomslag. Binnen een dag draait hij maar ongeveer tien keer per jaar, tussen 11 en 16 uur, en dan langzaam (`GetWind`).
  - Tekening: `tools/grounded/wolkenschaduw.py`, code: `src/field_weather_effect.c`. Boomtoppen en daken (bovenste kaartlaag) krijgen geen schaduw; een spiegeling in water verdwijnt even onder de wolk.
- **Evolutie:** de gevechtsachtergrond van de plek waar je bent, Pokémon op het platform in het midden, landschap wordt donker, draaiend licht in de kleur van het type van de evolutie. Water, sneeuw en sterren blijven daarbij bewegen (Jordi, 28 dec, over de waterval: "het stopt gedurende de evolutie"). Zonder eigen scene is het de gewone Emerald-achtergrond; komt er een scene bij, dan werkt die hier vanzelf. Code: `src/fu_evolution_light.c`, `src/evolution_scene.c`; tekening: `tools/grounded/evolutielicht.py`. De evolutie bij ruilen is nog de oude.

## Nr. 1 vervallen (27 dec)
- Jordi: "kind feynman is al met de achtergronden bezig en vgm beter dan jij toch?" en "met die cirkels waar pokemon in staan, dat is cool en overzichtelijk". Dus: **de cirkels blijven** en de gevechtsachtergronden horen bij het gesprek "Fight achtergronden verbeteren" (branch `claude/kind-feynman-999rqv`, tool `gevechtsachtergronden.py`). De versie zonder cirkels hieronder is naslag en wordt niet ingebouwd.
- Dat gesprek heeft de palettenbotsing zelf ook gevonden en verder opgelost (ook Poké Ball en Glitch City). Niet dubbel repareren.

## Bevindingen uit de emulator (nr. 1, naslag)
- Een achtergrond past: 256x112, 3 paletten, 382–436 van de 640 tegels. Vijf uit de opening komen in aanmerking; de hoogvlakte is nieuw. `achter.py` maakt `tiles.png`, `map.bin` en `palette.pal`.
- **Botsing gevonden:** aanvalsanimaties kleuren alleen BG-paletten 1–3 mee, de achtergrond gebruikt 2–4; bij Rain Dance bleven er lichte vakjes staan. Oplossing (getest, niet doorgevoerd): masker `0xe` → `0x1e` in `GetBattlePalettesMask` (`src/battle_anim_mons.c`) en `0xE` → `0x1E` in `src/battle_anim_normal.c`.
- De grond moet boven y = ±54 beginnen, anders zweeft de tegenstander.
- Avond en nacht = alleen andere paletten; in de proef in het geheugen getint, nog niet ingebouwd.
- Een extra bewegende laag kan niet (nodig voor de aanvallen); beweging via paletwissels kan wel, zoals het andere gesprek doet.

## Nog oud (`nog_oud.png` = beelden uit de game)
Gezien in de emulator: dialoogvak, ja/nee-vak, starterkeuze, wandklok, ei uitkomen. Op grond van de code en de graphics (geen eigen stijl erin): plaatsnaambordje, evolutie, PokéNav, zoekscherm van de Pokédex, Hall of Fame, aftiteling, mail, bessenscherm, ruilscherm.
