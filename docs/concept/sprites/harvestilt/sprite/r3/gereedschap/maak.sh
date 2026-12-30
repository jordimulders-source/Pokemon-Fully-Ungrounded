#!/bin/sh
# r3, uit te voeren vanuit sprite/r3/. natief2.npy, natief_pal.npy en red2_11.npy komen uit r2 (zelfde model, zelfde stappen).
set -e
python3 gereedschap/smal2.py 51 0.7 1.0   # uniforme schaal, geen oogzone-vervorming -> kaal_lab.npy (64x51)
python3 gereedschap/r3.py                 # lijf+gezicht uit het model, glimlachboog, lijn, poten, knieën, voeten, ogen
python3 gereedschap/vel.py                # vel.png met omtrekcheck
