#!/bin/bash
# batch C: route2.py + naloop (zie batch_c_naloop.py). Gebruik: batch_c_bouw.sh <icoonmap> <naam>
cd /home/user/Pokemon-Fully-Ungrounded/docs/concept/sprites
python3 -W ignore icoon_proefrit/route2.py $1/config.json $2 | head -1
python3 -W ignore icoon_proefrit/batch_c_naloop.py $1/config.json $2
