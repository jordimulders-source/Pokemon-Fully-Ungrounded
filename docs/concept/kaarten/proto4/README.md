# Ronde 4: vier plekken van Sielo als test (22 dec)

Jordi: "Kijk op de map en probeer er een paar te maken, gaat vooral om te kijken qua test." Stijl en budget van ronde 3 (`../proto3/README.md`), plekken uit het begin van regiokaart v5. **Niet in de ROM**; wacht op Jordi's oordeel.

| Kaart | Maat | Wat er staat | Tegels / paletten / metatiles |
|---|---|---|---|
| `startstad.png` | 56×60 | Benedenstad: baksteenhuizen in rijen, plein met fontein en kramen, Center, Mart, kabelbaan omhoog (de bovenstad is niet te voet bereikbaar) | 1008 / 13 / 797 |
| `hoogvlakte.png` | 68×42 | Route van Startstad naar de Zoutvlakte: hoog gras, rode kliffen, grot, stenen toren, steenstapels | 680 / 11 / 769 |
| `rode_lagune.png` | 58×48 | Rood meer, zoutbank waar je overheen loopt, 20 Flamigo, geiserveld, grot | 566 / 13 / 694 |
| `sneeuwbergen.png` | 52×54 | Dorp met de Ice-gym (gym 2), chalets, bevroren meer, naaldbos, grot | 983 / 13 / 750 |

`emulator.png`: beelden uit de emulator. De speler is naar 17 doelen gelopen en kwam overal aan.

- **Flamigo** (Jordi: "je bent toch niet vergeten dat we een pokemon game aan het maken zijn toch? of zijn het flamigo"): eerst stonden er zelfgetekende flamingo's; nu de overworldsprite van Flamigo zelf, als objecten. Hooguit 13 tegelijk in beeld (de game kan er 16 aan, speler en NPC's meegeteld).
- **Van Claude, dus alles mag anders:** de indeling, welke gebouwen er staan, de kabelbaan, de geisers en de plek van grotten en items.
- **Bekend:** Startstad gebruikt het hele tegelbudget alleen (258 tegels samengevoegd); Startstad en Hoogvlakte naadloos verbinden vraagt een gezamenlijke tileset of een warp. Dezelfde huismodellen komen vaak terug. Geen warps, werkende NPC's, wilde Pokémon of deuranimaties.

## Werkwijze
`tools/concept/kaarten/sielo.py` (onderdelen) + `startstad.py`, `hoogvlakte.py`, `lagune.py`, `sneeuwdorp.py`. Emulator: `RONDE=proto4 python3.11 tools/concept/kaarten/rom_test.py bouw <map>`; met `MONS=rode_lagune` erbij staan de Pokémon van die kaart er als objecten (dan alleen die kaart bekijken). Daarna `make` opnieuw.
