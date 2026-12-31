#!/usr/bin/env python3
"""Ronde 6: schetsen van gevechtsachtergronden per plek. Elk groepsbestand (bos.py, hoogte.py, droog.py, water.py, ...) heeft een lijst
SCENES = [functie, ...]; elke functie geeft een Scene zoals in tools/grounded/gevechtsachtergronden.py.
Gebruik: python3 bouw.py <groep> [scene ...]     groep 'rom' = wat al in de game zit
Per scene: beeld/<scene>_{dag,avond,nacht}.png (240x112), data/<scene>.json (voor de galerij) en vel_<groep>.png (alles naast elkaar, 3x)."""
import os, sys, json, base64, importlib
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.join(HIER, '../../../../tools/grounded')]
import numpy as np, gevechtsachtergronden as g
from PIL import Image, ImageDraw, ImageFont
TIJD = ('dag', 'avond', 'nacht')


def main():
    groep, kies = sys.argv[1], sys.argv[2:]
    # Salterra staat vast in data/: versie 1 = oude wolken, versie 2 = in de ROM
    lijst = [f for f in g.SCENES if not f.__name__.startswith('salterra')] if groep == 'rom' else importlib.import_module(groep).SCENES
    uit = HIER + '/beeld'; os.makedirs(uit, exist_ok=True); os.makedirs(HIER + '/data', exist_ok=True)
    g.OUT = os.environ.get('TMPDIR', '/tmp') + f'/fu_bg_{groep}'; os.makedirs(g.OUT, exist_ok=True)       # tegels van een schets niet in de repo
    for f in lijst:
        if kies and f.__name__ not in kies: continue
        s = f(); assert s.naam == f.__name__, (s.naam, f.__name__); assert len(s.helling) <= 15
        img = np.asarray(g.inpakken(s)[0]); kl = np.array(s.kleur); assert len(kl) < 256
        for t, nm in enumerate(TIJD):
            i_ = g.op_tijd(img, t); b = kl[:, t].astype(np.uint8)[i_]; m = i_ == 0; b[m] = s.verloop(t).astype(np.uint8)[np.nonzero(m)[0]]
            Image.fromarray(b[:, :240]).save(f'{uit}/{s.naam}_{nm}.png')
        json.dump(dict(img=base64.b64encode(img.astype(np.uint8).tobytes()).decode(), kleur=[kl[:, t].tolist() for t in range(3)],
                       verloop=[s.verloop(t).astype(int).tolist() for t in range(3)], zacht=s.zacht, kring=s.kringen, banden=s.banden, deeltjes=s.deeltjes,
                       bundel=s.bundel if s.vlag & 2 else None,
                       films=[dict(vak=f['vak'], tempo=f['tempo'], volgorde=f['volgorde'], wacht=f['wacht'], fase=f['fase'],
                                   beelden={t: [base64.b64encode(b.astype(np.uint8).tobytes()).decode() for b in l] for t, l in f['uit'].items()}) for f in s.films]), open(f'{HIER}/data/{s.naam}.json', 'w'), separators=(',', ':'))
    namen = [f.__name__ for f in lijst if os.path.exists(f'{uit}/{f.__name__}_dag.png')]
    v = Image.new('RGB', (3 * 728 + 8, len(namen) * 368), (24, 24, 32)); d = ImageDraw.Draw(v); ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 18)
    for i, n in enumerate(namen):
        d.text((8, i * 368 + 4), n, (240, 240, 240), ft)
        for t, nm in enumerate(TIJD): v.paste(Image.open(f'{uit}/{n}_{nm}.png').resize((720, 336), 0), (8 + t * 728, i * 368 + 28))
    v.save(f'{HIER}/vel_{groep}.png')


if __name__ == '__main__':
    main()
