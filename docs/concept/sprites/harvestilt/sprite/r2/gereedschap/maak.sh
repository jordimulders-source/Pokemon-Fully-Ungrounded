#!/bin/sh
# r2-pijplijn, uit te voeren vanuit sprite/r2/
set -e
python3 gereedschap/natief.py > /dev/null      # natief raster (pitch 5,12)
python3 gereedschap/torentje.py                 # torentje weg op het natieve raster
python3 gereedschap/reduceer.py 2 1 1           # exacte 2x met regels -> red2_11.npy (94x74)
python3 gereedschap/smal2.py 53 0.7 1.25        # gelijke schaal, oogzone x1,25, poten als onderdeel -> 64x53
python3 gereedschap/afwerk2.py                  # palet, rugkoepel, kaak, buitenlijn, ogen, knieën, ruis -> sprite.png
python3 gereedschap/vel.py                      # vel.png: r2 | r1 | model
