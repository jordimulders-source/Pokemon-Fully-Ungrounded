# Kleinere rug uit hetzelfde Gemini-beeld (Jordi 20 dec: "kleiner opnieuw omzetten ... zonder hertekenen").
# Grover raster: gereedschap/natief.py met een vaste, grotere pitch op gemini/<stam>.png, daarna dezelfde omzetting als bouw.py.
# python3 klein.py <stam> <doel>...   doel = oppervlak rug / oppervlak front (gen 1-3: mediaan 1,34, p90 1,85, max 2,49 Togepi).
# Kleinere ruggen horizontaal gecentreerd (midden=True). Uit: klein/<stam>_<doel>.png (+ klein/8x/). Kiest Jordi er een: cp klein/<stam>_<doel>.png <stam>.png en klein/8x/<stam>_<doel>.png 8x/<stam>.png, stam in KLEIN in bouw.py.
import os, sys, re, subprocess, numpy as np
from PIL import Image
from bouw import bouw, NAMEN, SP
H = os.path.dirname(os.path.abspath(__file__))
def opp(pad, top=0):
    a = np.array(Image.open(pad))[top:top + 64]; return (a != 0).sum()
def natief(s, p):
    uit = 'klein/nat/%s_p%.2f.png' % (s, p)
    subprocess.run(['python3', '../gereedschap/natief.py', 'gemini/%s.png' % s, uit, '%.2f' % p, '%.2f' % (p + 0.01)], check=True, capture_output=True)
    return uit
s = sys.argv[1]; doelen = [float(d) for d in sys.argv[2:]]
os.makedirs('klein/nat', exist_ok=True)
fo = opp(SP + re.findall(r'`([^`]+af/' + s + r'\.png)`', NAMEN)[0])
for d in doelen:
    p = 16.25 * (opp('%s.png' % s) / fo / d) ** .5
    for _ in range(4):  # bijstellen tot het oppervlak klopt
        nat = natief(s, p); out = bouw(s, nat, 'klein/%s_%.2f.png' % (s, d), 'klein/8x/%s_%.2f.png' % (s, d), midden=True)
        r = (out != 0).sum() / fo
        if abs(r - d) < .06: break
        p *= (r / d) ** .5
    os.replace(nat, 'klein/nat/%s_%.2f.png' % (s, d))
    print(s, 'doel %.2f -> %.2f (pitch %.2f)' % (d, r, p))
