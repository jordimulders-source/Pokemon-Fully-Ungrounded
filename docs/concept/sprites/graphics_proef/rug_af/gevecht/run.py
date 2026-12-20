# python3.11 run.py <uitmap> <naam1> <SPECIES1> ...  : test-ROM met per soort een script (rug = soort, tegen Palpaca), screenshot in gevecht
import os, sys, time, subprocess
os.environ['TZ'] = 'Etc/GMT-1'; time.tzset()
REPO = '/home/user/Pokemon-Fully-Ungrounded'
sys.path.insert(0, REPO + '/tools/grounded/maptools')
out = sys.argv[1]; paren = list(zip(sys.argv[2::2], sys.argv[3::2]))
scr = ['setflag FLAG_SYS_POKEMON_GET; givemon %s, 5; setwildbattle SPECIES_PALPACA, 5; dowildbattle' % sp for _, sp in paren]
r = subprocess.run(['python3.11', REPO + '/tools/grounded/maptools/testrom.py', out] + scr, capture_output=True, text=True)
if r.returncode: print(r.stdout[-1500:], r.stderr[-1500:]); sys.exit(1)
from emu import Emu, load, debug_script
for k, (naam, sp) in enumerate(paren, 1):
    e = Emu(out + '/test.gba'); load(e, out + '/intro.bin')
    debug_script(e, k); e.press('A', after=30); e.run(900)
    e.img.to_pil().convert('RGB').save('%s/%s.png' % (out, naam))
    print(naam, 'ok')
