"""Tekent beelden precies zoals Bleb_Draw in src/data/bleb_intro.h (gehele getallen, XOR-vulling) en vergelijkt ze met de schets."""
import subprocess, numpy as np
from PIL import Image
SIN = np.round(np.sin(np.arange(2560) * np.pi / 1024) * 16384).astype(int)
def teken(z, kr, los=False):
    cl, cr = [255] * 160, [0] * 160; bits = np.zeros((160, 241), int)
    for j in range(z['n']):
        f = (int(z['hoek']) + ((j + 1) * int(z['twist']) >> 4)) & 2047; s, c = SIN[f], SIN[f + 512]; R = int(z['r'][j])
        cx, cy = 1912 + (int(z['A']) * c >> 14), 1272 + int(z['cy']) + (int(z['A']) * s >> 14)
        l, r = [255] * 160, [0] * 160
        if z['k'] == 0:
            cx, cy = cx + 4 & ~7, cy + 4 & ~7
            for y in range(160):
                h = R * R - (y * 16 - cy) ** 2
                if h > 0:
                    w = np.sqrt(h); l[y] = int(np.clip(np.ceil((cx - w) / 16), 0, 240)); r[y] = int(np.clip(np.floor((cx + w) / 16) + 1, 0, 240))
        else:
            rc, rs = R * c >> 8, R * s >> 8
            P = [(cx + (int(x) * rc - int(y) * rs >> 16), cy + (int(x) * rs + int(y) * rc >> 16)) for x, y in kr[z['k'] - 1]]
            for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]):
                kant = r if y1 > y0 else l
                if y1 < y0: x0, y0, x1, y1 = x1, y1, x0, y0
                a, b = max((y0 + 15) >> 4, 0), min((y1 + 15) >> 4, 160)
                if a >= b: continue
                st = (x1 - x0) * 65536 // (y1 - y0); x = (x0 << 12) + ((a * 16 - y0) * st >> 4)
                for y in range(a, b): kant[y] = min(max((x + 65535) >> 16, 0), 240); x += st
        for y in range(160):
            if los:
                if l[y] < 255: bits[y, l[y]] ^= 1; bits[y, r[y]] ^= 1
                continue
            cl[y] = min(cl[y], l[y]); cr[y] = max(cr[y], r[y])
            if cl[y] < cr[y]: bits[y, cl[y]] ^= 1; bits[y, cr[y]] ^= 1
    basis = (int(z['binnen']) + int(z['n'])) & 1
    im = np.cumsum(bits, 1)[:, :240] + basis & 1
    if z['vlag'] & 1: im[(np.arange(240) < np.array(cl)[:, None]) | (np.arange(240) >= np.array(cr)[:, None])] = 2
    return im ^ 1 if z['vlag'] & 2 else im
def controle(uit, t1, t2, kr):
    from bleb_intro import FPS
    D = 'docs/concept/intros/bleb_florp/schets/'
    for t, film, kl in ((t1, 'schets_1_r4_slunk.mp4', [(248,152,176),(64,112,184),(112,168,112)]), (t2, 'schets_2_r4_klunp.mp4', [(248,248,248),(24,24,24),(112,168,112)])):
        v = np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',D+film,'-t','7.1','-vf','crop=720:480,scale=240:160:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout, 'u1').reshape(-1, 160, 240, 3)
        F = np.linspace(4, len(t) - 6, 20).astype(int); vel = Image.new('RGB', (10 * 242, 4 * 162)); m = []
        for i, q in enumerate(F):
            g = np.array(kl, 'u1')[teken(t[q], kr)]; s = v[min(round(q / FPS * 60), len(v) - 1)]
            m.append((np.abs(g.astype(int) - s).max(-1) > 90).mean() * 100)
            for w, b in enumerate((g, s)): vel.paste(Image.fromarray(b), (i % 10 * 242, (i // 10 * 2 + w) * 162))
        vel.save(f'{uit}/controle_{film[7]}.png'); print(film, '% andere pixels', np.round(m, 1))
