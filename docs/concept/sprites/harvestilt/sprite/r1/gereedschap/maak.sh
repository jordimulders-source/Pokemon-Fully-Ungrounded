#!/bin/sh
# Volledige r1-pijplijn, uit te voeren vanuit sprite/r1/
set -e
python3 gereedschap/pitch.py            # pitch meten (5,12 px)
python3 gereedschap/natief.py           # natief raster 200x200 (figuur 188x157)
python3 gereedschap/torentje.py         # torentje weg op het natieve raster
python3 gereedschap/reduceer.py 2 1 1   # exacte 2x met regels -> red2_11.npy (94x74)
python3 gereedschap/smal.py 64 56 5 4 0.75 0.6 0.8   # naar 64x56, gezicht beschermd, poten als onderdeel verschoven
python3 gereedschap/afwerk.py           # palet, buitenlijn/selout, ruis
python3 gereedschap/oog.py              # ogen + mond per pixel naar het model
python3 gereedschap/eind.py             # pootrandjes, sprite.png, afwijkingstelling
python3 gereedschap/vel.py              # vel.png
