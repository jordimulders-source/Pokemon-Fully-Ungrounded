# Gevechtsintro Bleb Florp (grunts)

Nog geen beeld (25 dec). De muziek ligt vast: song 619 `MUS_FU_VS_BLEB`, `tools/grounded/fu_bleb.py lang`; de intro is te horen in `docs/concept/muziek/previews/fu_vs_bleb_v15_4_slotnoot_1.05s.mp3`. Geluid niet wijzigen.

Wat Jordi zei (letterlijk):
- "je weet dat ik ervan houd om intro's met beeld en geluid te syncen, merkte bij La Banda al dat 10 sec te lang is, het mooie zou zijn als in de intro de BLEH het teken is om naar het gevechtscherm te transitioneren"
- Over de lengte van de slotnoot: "1,05 idd".

Eerst lezen: `docs/lessen/INTROS.md`, `docs/concept/sprites/dada_team/SPEC.md`, `docs/concept/VERHAAL.md`. Voorbeeld van een gesyncte intro: La Banda (`src/data/labanda_intro.h`). Het idee voor het beeld is nog open: eerst met Jordi bespreken.

## Tijden (seconden vanaf het begin van het nummer, 172 BPM, 60 beelden per seconde)
| Tijd | Beeld nr. | Wat er klinkt |
|---|---|---|
| 0,00 | 0 | bekken, kick, bas; het vallende loopje begint, een noot per 0,087 s, om en om over twee gitaren |
| 0,00-2,44 | 0-147 | kick elke 0,35 s |
| 2,79 | 167 | het loopje wordt twee keer zo traag (een noot per 0,174 s); vanaf hier accenten met de tweede gitaar |
| 2,79 / 3,31 / 3,84 / 4,36 / 4,88 / 5,41 | 167 / 199 / 230 / 262 / 293 / 324 | de zes accenten, elke 0,52 s |
| 5,58 | 335 | **slotnoot**: lage B, bas, kick en bekken samen |
| 6,63 | 398 | slotnoot stopt, stilte |
| 6,98 | 419 | **BLEH**: de overgang naar het gevechtsscherm |
| 7,41 / 7,50 / 7,59 | 445 / 450 / 455 | drie snareslagen als opmaat |
| 7,67 | 460 | de riff begint |

De muziek kan in de game iets later starten dan het beeld: meten in de emulator, niet aannemen.
