# Singles-toernooi

Laat soorten met geoptimaliseerde sets tegen elkaar vechten in de echte gevechtsmotor. Uitslagen: `docs/battle_sim/TOERNOOI.md`.

**Snelheid:** ±800 gevechten/s op 4 kernen. De ROM draait niet in een GBA-emulator maar als gewoon ARM-programma onder `qemu-arm` (JIT, ±8x sneller dan mGBA). `rom.patch` haalt beeld, tekst, geluid en vblank weg, vervangt BIOS-functies en DMA door gewone code (`src/tour_bios.c`) en zet de tijd vast op overdag. `maakstaat.py` start de ROM een keer in mGBA en bewaart het geheugen; `draaier.c` laadt dat, springt erin en wisselt per 100 gevechten opdrachten en uitslagen uit via stdin/stdout. Zelfde seed = zelfde uitslag.

```bash
apt-get install -y qemu-user
export TOERNOOI=/pad/naar/werkmap        # buiten de repo
git worktree add --detach $TOERNOOI/tour && cd $TOERNOOI/tour
git apply tools/grounded/toernooi/rom.patch   # NIET committen
make battlesim -j4
cp pokeemerald-sim.gba $TOERNOOI/rom.gba; cp pokeemerald-sim.elf $TOERNOOI/rom.elf
T=$TOERNOOI/tour/tools/grounded/toernooi
arm-none-eabi-gcc -O2 -marm -march=armv5te -mtune=arm926ej-s -nostdlib -static -ffreestanding -Wl,-Ttext=0x40000000 -Wl,-e,_start -w $T/draaier.c -o $TOERNOOI/draaier
python3.11 $T/maakstaat.py  # rom.staat + rom.adres
python3 $T/const.py; python3 $T/data.py alle; python3 $T/moves.py   # vanuit tour/; zonder "alle" alleen de nieuwe soorten
python3 $T/opt.py           # sets zoeken -> sets.json (hervatbaar na elke ronde)
python3 $T/final.py         # iedereen tegen iedereen, 5 rondes van 2 -> result.json (hervatbaar)
python3 $T/page.py          # toernooi.html
```
Uitslag 99 = foutscherm of vastloper (hoort 0 te zijn); `run()` halveert het deel tot dat ene gevecht over is en print de opdracht. Oorzaak zoeken: `qemu-arm -d in_asm -D log` met die ene opdracht en de adressen opzoeken met `nm`. Signature moves staan in `SIGN` (`sets.py`) en zitten verplicht in de set; nieuwe soort met signature move = daar toevoegen. Daarna `git worktree remove --force $TOERNOOI/tour`.
