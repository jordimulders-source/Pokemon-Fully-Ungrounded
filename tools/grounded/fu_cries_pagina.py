#!/usr/bin/env python3
"""Luisterpagina voor een ronde cries: één HTML met frontsprite (uit NAMEN.md) + wav, alles ingebed.

Gebruik: python3 tools/grounded/fu_cries_pagina.py <uit.html> <titel> <intro> <groep>...
  groep = "Kop|kleur|uitleg|wavmap|Naam=tekst||Naam@bestand=tekst" (@bestand voor varianten)
De sprite wordt in NAMEN.md opgezocht op naam (kolom 1, aanhalingstekens genegeerd); van een sprite van 64x128 de bovenste helft.
"""
import sys, os, re, io, base64, html
from PIL import Image

ROOT = os.path.join(os.path.dirname(__file__), '..', '..')

def sprites():
    out = {}
    for regel in open(os.path.join(ROOT, 'docs/concept/NAMEN.md'), encoding='utf-8'):
        k = [c.strip() for c in regel.split('|')]
        if len(k) > 5 and k[4].startswith('`'):
            out[k[1].strip('"')] = os.path.join(ROOT, 'docs/concept/sprites', k[4].strip('`'))
            if k[1].startswith('"'):   # "Hitmongroove" (Hitmontop) -> ook onder Hitmongroove
                out.setdefault(k[1].split('"')[1], out[k[1].strip('"')])
    return out

def png64(pad):
    im = Image.open(pad).convert('RGBA')
    if im.height > im.width:
        im = im.crop((0, 0, im.width, im.width))
    b = io.BytesIO(); im.save(b, 'PNG')
    return base64.b64encode(b.getvalue()).decode()

def main(uit, titel, intro, *groepen):
    sp = sprites()
    delen = []
    for g in groepen:
        kop, kleur, uitleg, wavmap, items = g.split('|', 4)
        kaarten = []
        for item in items.split('||'):
            naam, tekst = item.split('=', 1)
            naam, _, bestand = naam.partition('@')            # "Ledinaut@ledinaut_a" = variant: sprite van Ledinaut, wav ledinaut_a
            bestand = bestand or naam.lower()
            wav = base64.b64encode(open(os.path.join(wavmap, bestand + '.wav'), 'rb').read()).decode()
            kaarten.append(f'<button class="c" data-a="{bestand}"><img src="data:image/png;base64,{png64(sp[naam])}" alt="{naam}">'
                           f'<b>{naam}{(' ' + bestand.split('_')[-1].upper()) if '_' in bestand else ''}</b><span>{html.escape(tekst)}</span><audio id="{bestand}" src="data:audio/wav;base64,{wav}"></audio></button>')
        delen.append(f'<section style="--t:{kleur}"><h2>{html.escape(kop)}</h2><p>{html.escape(uitleg)}</p><div class="g">{"".join(kaarten)}</div></section>')
    pagina = f'''<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(titel)}</title>
<meta name="claude:search" content="Luisterpagina met cries voor Pokémon van een fangame. Tik op een kaart met de sprite om de cry af te spelen.">
<link href="https://fonts.googleapis.com/css2?family=Sofia+Sans+Condensed:wght@800&family=Instrument+Sans:wght@400;600&display=swap" rel="stylesheet">
<style>:root{{color-scheme:light dark;--bg:light-dark(#fff,#120d0b);--ink:light-dark(#111,#f3eee9);--card:light-dark(#f4f1ee,#221a17)}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Instrument Sans",system-ui,sans-serif}}
header{{background:#ff4a1c;color:#120d0b;padding:28px 16px}}header div,section{{max-width:1000px;margin:auto}}
h1{{font:800 clamp(32px,7vw,52px)/1.05 "Sofia Sans Condensed",sans-serif;margin:0 0 8px}}
section{{padding:20px 16px}}h2{{font:800 30px/1.05 "Sofia Sans Condensed",sans-serif;margin:0;color:var(--t)}}
.g{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}}
.c{{all:unset;cursor:pointer;background:var(--card);border-radius:12px;padding:12px;display:grid;justify-items:center;text-align:center;gap:4px;border:3px solid transparent}}
.c:focus-visible{{outline:3px solid var(--t)}}.c.on{{border-color:var(--t)}}
img{{width:128px;height:128px;image-rendering:pixelated}}b{{font-size:18px}}span{{font-size:14px;opacity:.8}}
</style></head><body><header><div><h1>{html.escape(titel)}</h1>{html.escape(intro)}</div></header>
{"".join(delen)}
<script>document.querySelectorAll('.c').forEach(c=>c.addEventListener('click',()=>{{document.querySelectorAll('audio').forEach(a=>{{a.pause();a.currentTime=0}});document.querySelectorAll('.c').forEach(x=>x.classList.remove('on'));const a=document.getElementById(c.dataset.a);c.classList.add('on');a.play();a.onended=()=>c.classList.remove('on')}}))</script>
</body></html>'''
    open(uit, 'w', encoding='utf-8').write(pagina)
    print(uit, len(pagina) // 1024, 'KB')

if __name__ == '__main__':
    main(*sys.argv[1:])
