#!/bin/sh
# r4, uit te voeren vanuit sprite/r4/. natief2/natief_pal/afbeelding.npy en r3_idx.npy zijn kopieën uit r3.
set -e
python3 gereedschap/masker.py        # lijfomtrek uit het model (zonder poten/torentje), gladde curve -> lijf_sprite.npy
python3 gereedschap/klassen.py       # modeltint per spritepixel (meest voorkomend, geen menging) -> klassen.npy
for v in A B C; do python3 gereedschap/r4.py $v; done
python3 gereedschap/vel.py; python3 gereedschap/kopvel.py A B C
