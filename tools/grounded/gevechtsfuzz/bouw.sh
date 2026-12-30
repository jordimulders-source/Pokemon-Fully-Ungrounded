#!/bin/bash
# Bouwt de fuzz-ROM in $TOERNOOI/tour en maakt de beginstaat; bij een fout staat de uitvoer op het scherm.
set -e
F=$(cd "$(dirname "$0")" && pwd)
cd "$TOERNOOI/tour"
make battlesim -j4 > ../bouw.log 2>&1 || { grep -a "error\|undefined" ../bouw.log | head; exit 1; }
cp pokeemerald-sim.gba ../rom.gba; cp pokeemerald-sim.elf ../rom.elf; rm -f ../namen.pkl
arm-none-eabi-gcc -O2 -marm -march=armv5te -mtune=arm926ej-s -nostdlib -static -ffreestanding -Wl,-Ttext=0x40000000 -Wl,-e,_start -w "$F/draaier.c" -o ../draaier
python3.11 tools/grounded/toernooi/maakstaat.py
