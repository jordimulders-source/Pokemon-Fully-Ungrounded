"""Eén commando per soort: draait precies het bewezen icoonrecept uit de wachtrij (ICOON_WERKWIJZE §0 nr. 38, §2).

Gebruik (vanuit de repo-root):
  python3 docs/concept/sprites/icoon_pijplijn/maak_icoon.py "<soort>"            # bv. "Sputnot", "Baltoy (regional)"
  python3 docs/concept/sprites/icoon_pijplijn/maak_icoon.py "<soort>" --route H  # alleen om een vastgelegd model naast
                                                                                  # route F te proberen (uitvoer mk1_model/)
Wat het doet:
 1. zoekt de soort op in icoon_pijplijn/WACHTRIJ.md (front, route) en hoek_fiches.json (veld "model");
 2. route F  -> route_f.py (recept Cryomet um2: front verkleinen + alle afwerkstappen);
    route H/G+ met een vastgelegd model -> o_naar_icoon.py met het recept van Princadee (princadee/icoon/h_ijk2/
    config_basis_h_ijk.json) en Cholucha: palet met de hand, donker_marge 90, verdikken, hele rand 15, frame2.py;
    zonder model -> STOP: eerst een Gemini-kijkhoekmodel (route H, stap 1; HOEK_REGELS.md);
 3. config per soort: <soortmap>/icoon/config_maak.json (<soortmap> = de map van de front vóór /af/, of de map zonder
    "_af"). Ontbreekt die, dan maakt het script hem met standaardwaarden en stopt: vul alleen kleurcfg.pal (0-5, op de
    hoofdkleur) en kleurcfg.pal_reden (één regel) in. Daarna kan de config per soort worden verfijnd (kop-lens "kop"/"m",
    "ogen" in frontcoördinaten, kleurcfg.vast); pixelfixes in <soortmap>/icoon/fixes.json ([x, y, index, "reden"]).
 4. uitvoer: <soortmap>/icoon/mk1/ (icon.png, icon_anim.gif, rapport.txt met icoon_check.py).
Niets tekenen (§0 nr. 1); niets in icoon/af/ zetten (dat doet de coördinator na Jordi's akkoord)."""
import sys as _s
if __name__ == '__main__' and '--toch' not in _s.argv: _s.exit('VERVALLEN (16 dec): gebruik de methodiek in docs/lessen/ICOON_WERKWIJZE.md (§2, §4, §8).')
import os, sys, json, re, subprocess, numpy as np
from PIL import Image
H_ = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(H_ + '/../../../..') + '/'
SP = 'docs/concept/sprites/'


def wachtrij(soort):
    for l in open(H_ + '/WACHTRIJ.md'):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) >= 11 and c[3] == soort:
            return {'front': c[4].strip('`'), 'route': c[8], 'houding': c[9], 'status': c[10]}
    sys.exit(f'STOP: "{soort}" staat niet in WACHTRIJ.md (kolom Soort, exact).')


def soortmap(front):
    d = os.path.dirname(front)
    if d.endswith('/af'): return d[:-3]
    if d.endswith('_af'): return d[:-3]
    return d


def standaard_f(soort, front, uit):
    a = np.array(Image.open(R + SP + front).convert('RGBA'))[:64, :, 3] > 0; ys, xs = np.nonzero(a)
    cx, cy, r = int((xs.min() + xs.max()) / 2), int((ys.min() + ys.max()) / 2), int((ys.max() - ys.min()) / 4)
    return {"soort": soort, "front": SP + front, "model": None, "uit": uit,
            "kop": [cx, cy, r], "m": 1.0, "R_x": 2.0, "ogen": [], "dekking": 0.4, "donker_deel": 0.28,
            "kleurcfg": {"pal": None, "pal_reden": "", "donker_marge": 90, "vast": {}},
            "afwerk": {"ruis_drempel": 0.5, "ruis_zones": None, "stip_vreemd": [], "omtrek_dekking": [0.2, 0.6],
                       "omtrek_rondes": 4, "oog_index": None, "fixes": "fixes.json", "binnen": None}}


def standaard_h(soort, front, model, uit):
    return {"soort": soort, "front": SP + front, "model": SP + model, "uit": uit,
            "kleurcfg": {"pal": None, "pal_reden": "", "donker_marge": 90, "vast": {}},
            "omlijn_uniform": True, "verdik": {"min": 3, "marge": 1.15, "uitsluit": []}, "ogen": []}


def auto_vast(front, pal, grijs_chroma=15):
    """Stap 1 van het Cryomet-recept ("frontkleur naar de dichtstbijzijnde paletindex"; um2 config_basis "vast"), met de
    kleurtoon voorop (§0 nr. 17: niet muffled, de hoofdkleur blijft): elke frontkleur gaat naar de paletkleur met de
    dichtstbijzijnde kleurtoon (grijs blijft grijs), daarbinnen op lichtheid; alleen de omlijningskleur wordt 15; een
    kleur die ver onder de donkerste tint van zijn kleurtoon ligt wordt 14. Eén keer in de config gezet, per kleur aan te passen."""
    sys.path.insert(0, H_); import kleur
    a = np.array(Image.open(R + SP + front).convert('RGBA'))[:64]; px = np.unique(a[..., :3][a[..., 3] > 0], axis=0)
    P = kleur.lpal(pal); PL = kleur.lab(P); out = {}
    pc = np.hypot(PL[:, 1], PL[:, 2]); ph = np.degrees(np.arctan2(PL[:, 2], PL[:, 1]))
    grijs = [i for i in (1, 2, 3, 14) if pc[i] < 12]; kleurig = [i for i in range(1, 14) if pc[i] >= 12]
    for c, l in zip(px, kleur.lab(px)):
        k = ','.join(str(int(v)) for v in c); C = np.hypot(l[1], l[2]); h = np.degrees(np.arctan2(l[2], l[1]))
        if c.astype(int).mean() < 45: out[k] = 15; continue      # alleen de omlijningskleur wordt 15 (Cryomet: 30,30,74)
        if C < grijs_chroma:
            out[k] = min(grijs, key=lambda i: abs(PL[i, 0] - l[0])); continue
        dh = lambda i: min(abs(ph[i] - h), 360 - abs(ph[i] - h))
        i = min(kleurig, key=lambda i: (dh(i) / 25) ** 2 + ((PL[i, 0] - l[0]) / 30) ** 2)
        fam = [j for j in kleurig if dh(j) <= dh(i) + 15]
        if l[0] < min(PL[j, 0] for j in fam) - 25: i = 14
        out[k] = int(i)
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args: sys.exit(__doc__)
    soort = args[0]; forceer = sys.argv[sys.argv.index('--route') + 1] if '--route' in sys.argv else None
    if forceer: args = [a for a in args if a != forceer]
    w = wachtrij(soort)
    fiche = next((f for f in json.load(open(H_ + '/hoek_fiches.json')) if f.get('soort') == soort), {})
    route = forceer or ('F' if w['route'].startswith('F') else 'H' if (w['route'].startswith('H') or w['route'].startswith('G+')) else w['route'])
    map_ = SP + soortmap(w['front']) + '/icoon'; os.makedirs(R + map_, exist_ok=True)
    if route == 'F':
        cp = R + map_ + '/config_maak.json'; uit = map_ + '/mk1'
        if not os.path.exists(cp): json.dump(standaard_f(soort, w['front'], uit), open(cp, 'w'), indent=1, ensure_ascii=False)
        script = H_ + '/route_f.py'
    elif route == 'H':
        if not fiche.get('model'):
            sys.exit(f'STOP: {soort} heeft route {w["route"]} maar geen vastgelegd model in hoek_fiches.json. '
                     'Eerst een Gemini-kijkhoekmodel (route H stap 1, HOEK_REGELS.md); niet zelf een andere route kiezen (§0 nr. 38).')
        naam = 'config_maak.json' if not forceer else 'config_maak_model.json'
        cp = R + map_ + '/' + naam; uit = map_ + ('/mk1' if not forceer else '/mk1_model')
        if not os.path.exists(cp): json.dump(standaard_h(soort, w['front'], fiche['model'], uit), open(cp, 'w'), indent=1, ensure_ascii=False)
        script = H_ + '/o_naar_icoon.py'
    else:
        sys.exit(f'STOP: route "{w["route"]}" voor {soort} heeft (nog) geen bewezen recept in maak_icoon.py.')
    kc = json.load(open(cp)).get('kleurcfg', {})
    if not isinstance(kc.get('pal'), int) or not str(kc.get('pal_reden', '')).strip():
        sys.exit(f'STOP: vul in {os.path.relpath(cp, R)} kleurcfg.pal (0-5, met de hand op de hoofdkleur) en '
                 'kleurcfg.pal_reden (één regel) in, en draai opnieuw.')
    if route == 'F' and not kc.get('vast'):
        c = json.load(open(cp)); c['kleurcfg']['vast'] = auto_vast(w['front'], kc['pal'], kc.get('grijs_chroma', 15))
        c['kleurcfg']['vast_bron'] = 'auto_vast (maak_icoon.py): dichtstbijzijnde paletkleur per frontkleur; per kleur aan te passen'
        json.dump(c, open(cp, 'w'), indent=1, ensure_ascii=False)
    print(f'{soort}: route {route} ({w["route"]}) -> {os.path.relpath(script, R)} {os.path.relpath(cp, R)}')
    r = subprocess.run(['python3', script, cp], cwd=R)
    sys.exit(r.returncode)


if __name__ == '__main__':
    main()
