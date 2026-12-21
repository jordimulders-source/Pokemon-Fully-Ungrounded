#!/usr/bin/env python3
"""Controle ruggen: werkbank → gemini/ → nat/ → rug_af/<stam>.png → graphics/pokemon/<stam>/back.png.

Gebruik (vanuit de repo-root), elke keer vóór je zegt dat de ruggen klaar zijn:
  1. db_list op de werkbank (collectie 'rug', as_file=true, limit 300)  → DB-bestand
  2. list_assets op de werkbank (limit 5000; resultaat wordt een bestand)  → assets-bestand
  3. python3 docs/concept/sprites/graphics_proef/gereedschap/rug_werkbank/controle.py <DB-bestand> <assets-bestand>

Stap A: het LAATSTE resultaat van elke soort in de werkbank moet byte-gelijk zijn aan rug_af/gemini/<stam>.png
         (niet alleen de nieuwste notities lezen: op 21 dec was Regiaqua al 'af' met een nieuw beeld dat nooit omgezet was).
Stap B: bouw(nat/<stam>.png) moet gelijk zijn aan rug_af/<stam>.png (behalve HAND-soorten: met de hand aangepast).
         nat/ wordt niet tegen natief.py vergeleken: oudere nat-bestanden zijn van vóór de randfix van 21 dec
         (sommige bewust niet opnieuw gebouwd, zie rug_af/README.md); een nieuw beeld altijd met de huidige natief.py omzetten.
Stap C: rug_af/<stam>.png moet gelijk zijn aan graphics/pokemon/<stam>/back.png (wat in de ROM gaat); bij een ander
         palet dan de front (Errorlog, Malhydra, Scrapstack) zet fu_soorten.py de kleuren om, dan telt alleen de vorm.
Bewuste uitzonderingen staan in UITZONDERING; een nieuwe uitzondering hier toevoegen mét reden.
"""
import json, hashlib, os, sys, subprocess, tempfile
import numpy as np
from PIL import Image

R = 'docs/concept/sprites/graphics_proef/rug_af'
UITZONDERING = {  # stap A: gemini/ wijkt bewust af van het laatste werkbankresultaat
    'wagogogon': 'Jordi 21 dec: het oude beeld is goed, het nieuwste (slijmplas) niet',
    'volugo': 'Jordi 20 dec: handcollage van Claude (kop uit gemini/volugo_kop.png) gekozen',
    'huacasa': 'beeld uit de chat, geen werkbankresultaat',
}

def lees_jsonl(p):
    for l in open(p):
        l = l[l.find('{'):]
        try: yield json.loads(l)
        except Exception: pass

def rgb(p):
    im = Image.open(p)
    a = np.array(im.convert('RGBA'))
    if im.mode == 'P':
        a[np.array(im) == 0] = 0  # index 0 = transparant
    return a

def main(dbf, assetsf):
    sha = {a['opaque_id']: a.get('sha256') for a in json.load(open(assetsf))['assets']}
    cwd = os.getcwd(); os.chdir(R)
    try: exec(open('bouw.py').read().split('if __name__')[0], g := {})
    finally: os.chdir(cwd)
    fout = 0
    tmp = tempfile.mkdtemp()
    for d in sorted(lees_jsonl(dbf), key=lambda d: d['id']):
        s = d['id']; res = d['data'].get('results', [])
        gem = f'{R}/gemini/{s}.png'
        # A
        if s not in UITZONDERING:
            h = hashlib.sha256(open(gem, 'rb').read()).hexdigest() if os.path.exists(gem) else None
            if d['data'].get('status') != 'af': print(f'A {s}: status {d["data"].get("status")}'); fout += 1
            elif not res or sha.get(res[-1]['id']) != h:
                print(f'A {s}: gemini/ is NIET het laatste werkbankresultaat ({res[-1]["id"] if res else "-"})'); fout += 1
        # B
        if s not in g['HAND'] and s not in ('volugo',) and os.path.exists(gem):
            cwd = os.getcwd(); os.chdir(R)
            try:
                import contextlib, io
                with contextlib.redirect_stdout(io.StringIO()):
                    g['bouw'](s, uit=f'{tmp}/{s}_rug.png', acht=f'{tmp}/{s}_8x.png')
            finally: os.chdir(cwd)
            if not np.array_equal(rgb(f'{tmp}/{s}_rug.png'), rgb(f'{R}/{s}.png')):
                print(f'B {s}: rug_af/{s}.png wijkt af van bouw(nat)'); fout += 1
        # C
        b = f'graphics/pokemon/{s}/back.png'
        if not os.path.exists(b): print(f'C {s}: geen {b}'); fout += 1
        elif Image.open(f'{R}/{s}.png').getpalette()[:48] != Image.open(f'graphics/pokemon/{s}/anim_front.png').getpalette()[:48]:
            if not np.array_equal(np.array(Image.open(b)) > 0, np.array(Image.open(f'{R}/{s}.png')) > 0):
                print(f'C {s}: vorm ROM-rug wijkt af van rug_af/ → draai tools/grounded/fu_soorten.py'); fout += 1
        elif not np.array_equal(rgb(b)[..., :3] * (rgb(b)[..., 3:] > 0), rgb(f'{R}/{s}.png')[..., :3] * (rgb(f'{R}/{s}.png')[..., 3:] > 0)):
            print(f'C {s}: ROM-rug (graphics) wijkt af van rug_af/ → draai tools/grounded/fu_soorten.py'); fout += 1
    print('fouten:', fout)

if __name__ == '__main__':
    main(*sys.argv[1:3])
