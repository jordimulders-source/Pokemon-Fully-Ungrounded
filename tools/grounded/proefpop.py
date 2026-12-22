#!/usr/bin/env python3
"""Vervangt Wobbuffet als vaste proefpop in test/battle/ door een andere soort (soortnaam en berichten).

python3 tools/grounded/proefpop.py              na een upstream-merge: nieuwe Wobbuffet-tests omzetten
python3 tools/grounded/proefpop.py BLOBBLE      andere soort (vervangt dan alleen wat nog Wobbuffet is)

Waarom niet Wobbuffet: hier Psychic/Normal, dus immuun voor Ghost, STAB op Normal, en Shadow Tag houdt wissels tegen."""
import os, sys

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def main(new):
    n = 0
    for root, _, names in os.walk(os.path.join(REPO, 'test', 'battle')):
        for f in names:
            if f.endswith(('.c', '.h', '.party')):
                p = os.path.join(root, f)
                old = open(p, encoding='utf-8').read()
                t = old.replace('SPECIES_WOBBUFFET', 'SPECIES_' + new).replace('Wobbuffet', new.capitalize())
                if t != old:
                    n += 1
                    open(p, 'w', encoding='utf-8').write(t)
    print('omgezet:', n, 'bestanden naar', new)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'MOONKEY')
