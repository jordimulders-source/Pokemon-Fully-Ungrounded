# Eigen soorten in de ROM (20 dec)

Alle 137 soorten uit `NAMEN.md` zitten in de ROM: 135 via de generator, Grimer en Muk (regional) zaten er al in uit Ungrounded (`SPECIES_GRIMER_HOENN`/`_MUK_HOENN`). Ook de battle sim heeft ze (zelfde bron).

## Hoe
- **Generator:** `python3 tools/grounded/fu_soorten.py`, daarna `make`. Leest `NAMEN.md` (naam, type, frontsprite), `graphics_proef/` (frame 2, rug, shiny, voetafdruk, `positie/positie.tsv`), `<spritemap>/icoon/af/icon.png` en `docs/concept/cries/*/af/<stam>.wav`. Schrijft `species_info/fu_families.h` helemaal en verder alleen tussen `FU_SOORTEN`-markers (constanten, cries, graphics, learnsets) en regels met `// FU` in `pokedex_orders.h`. Opnieuw draaien is veilig.
- **Besloten waarden:** `tools/grounded/fu_data.json` (per soort; nu alleen Palpaca). Wat daar niet in staat, is `// VOORLOPIG` in de code.
- Schakelaar: `P_FU_SOORTEN` in `include/config/species_enabled.h`.

## Indeling
- **Eigen dexnummer** (104, nr. 1026 Palpaca t/m 1129 Mamallpa, in de volgorde van NAMEN.md): New, Evolutions of existing Pokémon, de soorten met een eigen naam uit "Regional forms / convergent" (Salticonda, Dustly, Hauntflare, Gengas, Harpiary, Mr. Prime) en de legendaries. Gnometrotter heeft één nummer met drie vormen (Rock = basis, Ice, Grass).
- **Regionale vormen** (29, dexnummer en cry van de basissoort, naam van de soort): `SPECIES_<BASIS>_REGIONAL`, Oricorio `_CUMBIA/_TANGO/_SAMBA`, Lotad-lijn `_GAUCHO`, DJ Rotom `SPECIES_ROTOM_DJ`. Jynx, Hitmonlee en Hitmonchan zelf staan uit; alleen hun cry staat aan voor de regionale vorm. Smoochum staat wel aan en evolueert in de regionale Jynx (`FU_JYNX`, 22 dec).
- **Families weer aan** (Jordi's eerdere "moet terug", of nodig voor een nieuwe evolutie): Mime-lijn, Delibird, Poochyena, Sunkern, Emolga.
- Eigen animaties aan: Kunturay, Pumakay, Yakuray, Mamallpa (front + rug), Regicosmo, Hitmonchan (regional) (shoryuken).

## Nog open (VOORLOPIG of nog niet gedaan)
- Base stats (nu 60 overal, legendaries 90), abilities (nu Ball Fetch als plaatshouder), moves (Tackle/Growl), geslacht (50%, starters 87,5% man, legendaries geen), catch rate, EXP, EV's, groei, egg groups: samen bespreken, met de hele dex in beeld (`TODO.md`).
- Pokédex: categorie ("Unknown"), lengte/gewicht (1,0 m / 10 kg), tekst ("still being gathered") en dus ook de lengte/gewicht-sortering.
- Evoluties: zodra stats en methodes besproken zijn.
- Regionale vormen zijn nog niet als vorm in de Pokédex te bekijken (geen vormtabel); de Pokédex toont de basissoort.
- Kleurvarianten (6 skins), overworld-sprites (later; nu de vervangsprite).
