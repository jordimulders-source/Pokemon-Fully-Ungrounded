# Singles-toernooi

Laat soorten met geoptimaliseerde sets tegen elkaar vechten in de echte gevechtsmotor (±95 gevechten/s op 4 processen). Uitslag 22 dec: `docs/battle_sim/TOERNOOI.md`.

```bash
export TOERNOOI=/pad/naar/werkmap        # buiten de repo
git worktree add --detach $TOERNOOI/tour && cd $TOERNOOI/tour
git apply tools/grounded/toernooi/rom.patch   # geen beeld, tekst, geluid of vblank; NIET committen
make battlesim -j4
cp pokeemerald-sim.gba $TOERNOOI/rom_run.gba; cp pokeemerald-sim.elf $TOERNOOI/rom_run.elf
T=$TOERNOOI/tour/tools/grounded/toernooi
python3 $T/const.py; python3 $T/data.py; python3 $T/moves.py   # vanuit tour/: constanten, soorten, moves
cd $TOERNOOI                # de rest vanuit de werkmap
python3.11 $T/opt.py        # sets zoeken -> sets.json (±45 min; vroeg stoppen mag, schrijft na elke ronde)
python3.11 $T/final.py      # 93.160 gevechten -> result.json (±15 min)
python3 $T/page.py          # toernooi.html
```
De scripts lezen en schrijven in de werkmap. Uitslag 99 = vastgelopen (hoort 0 te zijn). Daarna `git worktree remove --force $TOERNOOI/tour`.
