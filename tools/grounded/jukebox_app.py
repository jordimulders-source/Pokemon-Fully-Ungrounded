#!/usr/bin/env python3
"""Jukebox-app (webpagina): neemt alle nummers van de jukebox plus de overige stock-nummers op uit de echte game (stereo, HQ-mixer).
Gebruik (hoofdmap): python3.11 tools/grounded/jukebox_app.py <werkmap> [--lijst | --pagina] [MUS_X ...]
Zonder namen alles; bestaande mp3's worden overgeslagen (weggooien = opnieuw opnemen). Hervatten kan dus altijd.
--pagina: na de opnames index.html (bron: jukebox_app/), rotom.png, songs.json en bars.json klaarzetten; daarna <werkmap>/app publiceren.
Uitvoer: <werkmap>/app/m/<song>.mp3 en <werkmap>/app/songs.json. Bouwt één test-ROM (daarna `make` voor een schone ROM).
Het lusmoment komt uit de songdata in de ROM: [loop, end] in seconden; na end volgt een uitloop van 6 s."""
import json, os, re, struct, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
HIER = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HIER, '..', '..'))
sys.path.insert(0, os.path.join(HIER, 'maptools')); os.chdir(REPO)
FPS = 59.7275; RATE = 32768; TAIL = 6.0; MIN = 60.0
# Nummers die niet in de jukebox van de game staan. Afgevallen schetsen (vs_trio_a enz.) horen hier niet in.
EXTRA = [
 ('Encounters', [('MUS_ENCOUNTER_GIRL', 'Girl'), ('MUS_ENCOUNTER_MALE', 'Male Trainer'), ('MUS_ENCOUNTER_FEMALE', 'Female Trainer'), ('MUS_ENCOUNTER_COOL', 'Cool Trainer'),
  ('MUS_ENCOUNTER_INTENSE', 'Intense Trainer'), ('MUS_ENCOUNTER_SUSPICIOUS', 'Suspicious Trainer'), ('MUS_ENCOUNTER_RICH', 'Rich Trainer'), ('MUS_ENCOUNTER_SWIMMER', 'Swimmer'),
  ('MUS_ENCOUNTER_TWINS', 'Twins'), ('MUS_ENCOUNTER_HIKER', 'Hiker'), ('MUS_ENCOUNTER_INTERVIEWER', 'Interviewer'), ('MUS_RAYQUAZA_APPEARS', 'Rayquaza Appears'),
  ('MUS_AWAKEN_LEGEND', 'Legends Awaken'), ('MUS_RG_ENCOUNTER_DEOXYS', 'Deoxys Appears')]),
 ('More places', [('MUS_B_TOWER_RS', 'Battle Tower (Ruby/Sapphire)'), ('MUS_B_DOME_LOBBY', 'Battle Dome Lobby'), ('MUS_HALL_OF_FAME_ROOM', 'Hall of Fame Room'),
  ('MUS_LINK_CONTEST_P1', 'Link Contest 1'), ('MUS_LINK_CONTEST_P2', 'Link Contest 2'), ('MUS_LINK_CONTEST_P3', 'Link Contest 3'), ('MUS_LINK_CONTEST_P4', 'Link Contest 4'),
  ('MUS_CONTEST_RESULTS', 'Contest Results'), ('MUS_CONTEST_WINNER', 'Contest Winner'), ('MUS_INTRO_BATTLE', 'Opening Battle'), ('MUS_END', 'The End'),
  ('MUS_RG_SEVII_123', 'Sevii Islands 1-3'), ('MUS_RG_SEVII_CAVE', 'Sevii Cave'), ('MUS_RG_SEVII_DUNGEON', 'Sevii Dungeon'), ('MUS_RG_MYSTERY_GIFT', 'Mystery Gift'),
  ('MUS_RG_VICTORY_WILD', 'Kanto Victory! Wild')]),
 ('Jingles', [('MUS_CAUGHT', 'Pokémon Caught'), ('MUS_RG_CAUGHT_INTRO', 'Kanto Caught'), ('MUS_LEVEL_UP', 'Level Up'), ('MUS_HEAL', 'Healed'), ('MUS_EVOLUTION_INTRO', 'Evolution Begins'),
  ('MUS_EVOLVED', 'Evolved'), ('MUS_OBTAIN_ITEM', 'Item'), ('MUS_OBTAIN_TMHM', 'TM or HM'), ('MUS_OBTAIN_BERRY', 'Berry'), ('MUS_RG_OBTAIN_KEY_ITEM', 'Key Item'),
  ('MUS_OBTAIN_BADGE', 'Badge'), ('MUS_OBTAIN_SYMBOL', 'Frontier Symbol'), ('MUS_OBTAIN_B_POINTS', 'Battle Points'), ('MUS_REGISTER_MATCH_CALL', 'Match Call Registered'),
  ('MUS_MOVE_DELETED', 'Move Deleted'), ('MUS_SLOTS_JACKPOT', 'Slots Jackpot'), ('MUS_SLOTS_WIN', 'Slots Win'), ('MUS_TOO_BAD', 'Too Bad'), ('MUS_RG_DEX_RATING', 'Pokédex Rating'),
  ('MUS_RG_POKE_FLUTE', 'Poké Flute')]),
]
nums = {a: int(b) for a, b in re.findall(r'#define (MUS_\w+)\s+(\d+)', open('include/constants/songs.h').read())}


def lijst():
    uit = []; h = open('src/data/jukebox_songs.h').read()
    for cat, blok in re.findall(r'sSongs_(\w+)\[\] =\n\{\n(.*?)\n\};', h, re.S):
        uit.append((cat, re.findall(r'\{(MUS_\w+), \w+, COMPOUND_STRING\("([^"]*)"\)', blok)))
    return uit + EXTRA


def sym(n):
    return int(re.search(r'(0x[0-9a-f]+)\s+%s\n' % n, open('pokeemerald.map').read()).group(1), 16)


def spoor(rom, p):
    """Loopt een spoor af: (tik van lusbegin of None, eindtik, [(tik, tempo)])."""
    t = 0; seen = {}; tempo = []; stack = []; last = 0xBD
    W = list(range(25)) + [28, 30, 32, 36, 40, 42, 44, 48, 52, 54, 56, 60, 64, 66, 68, 72, 76, 78, 80, 84, 88, 90, 92, 96]
    ptr = lambda q: struct.unpack('<I', rom[q:q + 4])[0] - 0x8000000
    while True:
        if not stack: seen.setdefault(p, t)
        c = rom[p]
        if c < 0x80: c = last
        else:
            p += 1
            if c >= 0xBD: last = c
        if 0x80 <= c <= 0xB0: t += W[c - 0x80]
        elif c == 0xB1: return None, t, tempo
        elif c == 0xB2: return seen.get(ptr(p)), t, tempo
        elif c == 0xB3: stack.append(p + 4); p = ptr(p)
        elif c == 0xB4:
            if stack: p = stack.pop()
        elif c == 0xBB: tempo.append((t, rom[p] * 2)); p += 1
        elif c in (0xBA, 0xBC, 0xBD, 0xBE, 0xBF, 0xC0, 0xC1, 0xC2, 0xC3, 0xC4, 0xC5, 0xC8): p += 1
        elif c == 0xB9: p += 3 + (4 if rom[p] >= 6 else 0)      # MEMACC (voorwaardelijke sprong: niet genomen)
        elif c == 0xCD: p += 2
        elif c >= 0xCE:
            n = 0
            while rom[p] < 0x80 and n < (1 if c == 0xCE else 3): p += 1; n += 1
        else: raise ValueError('commando %02x' % c)


def tijden(rom, tabel, song):
    h = struct.unpack('<I', rom[tabel + 8 * nums[song]:][:4])[0] - 0x8000000
    sp = [spoor(rom, struct.unpack('<I', rom[h + 8 + 4 * i:][:4])[0] - 0x8000000) for i in range(rom[h])]
    tempo = sorted(x for s in sp for x in s[2])
    def sec(tik):
        s = 0; t = 0; bpm = 150
        for a, b in tempo + [(1 << 30, 0)]:
            a = min(a, tik); s += (a - t) * 150 / bpm / FPS; t = a
            if a == tik: break
            bpm = b
        return s
    global MAAT; MAAT = [[round(sec(t), 3), round(t / 24, 3), b] for t, b in tempo[:60]] or [[0, 0, 150]]   # [seconde, tel, tempo], voor het dansen
    lus = [s for s in sp if s[0] is not None and s[1] - s[0] > 24]
    if not lus: return None, sec(max(s[1] for s in sp))
    if len({s[1] - s[0] for s in lus}) > 1: print('LET OP', song, 'sporen lussen verschillend', {(s[0], s[1]) for s in lus})
    a, b = max(((s[0], s[1]) for s in lus), key=lambda x: x[1] - x[0])
    return sec(a), sec(b)


def balken(mp3):
    """Equalizer vooraf uitgerekend: 12 keer per seconde 8 cijfers (0-9). Web Audio in de pagina zou achtergrondspelen op de telefoon breken."""
    import numpy as np
    x = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', mp3, '-ac', '1', '-ar', '24000', '-f', 's16le', '-'], capture_output=True).stdout, np.int16) / 32768
    x = np.concatenate([x, np.zeros(2048)]); ram = np.lib.stride_tricks.sliding_window_view(x, 2048)[::2000] * np.hanning(2048)
    f = abs(np.fft.rfft(ram)) ** 2; hz = np.fft.rfftfreq(2048, 1 / 24000); gr = [40, 110, 200, 350, 600, 1000, 1800, 3500, 9000]
    e = 10 * np.log10(np.stack([f[:, (hz >= a) & (hz < b)].sum(1) for a, b in zip(gr, gr[1:])], 1) + 1e-6)
    hoog = np.maximum(np.percentile(e, 97, axis=0), e.max() - 40); c = np.clip((e - hoog + 21) / 21 * 9, 0, 9).round().astype(int)
    open(mp3[:-4] + '.txt', 'w').write(''.join(map(str, c.ravel())))


def pagina(app, data):
    import shutil
    from PIL import Image
    klaar = [d for d in data if os.path.exists('%s/m/%s.mp3' % (app, d['id'].lower()))]
    if len(klaar) < len(data): print('LET OP: nog niet opgenomen:', len(data) - len(klaar))
    rijen = lambda l: '[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in l) + '\n]\n'
    open(app + '/songs.json', 'w').write(rijen(klaar))
    open(app + '/bars.json', 'w').write(rijen(dict(id=d['id'], b=open('%s/m/%s.txt' % (app, d['id'].lower())).read()) for d in klaar))
    shutil.copy(HIER + '/jukebox_app/index.html', app)
    im = Image.open('graphics/pokemon/dj_rotom/anim_front.png'); rgba = im.convert('RGBA')
    rgba.putalpha(im.point(lambda v: 255 if v else 0).convert('L') if im.mode == 'L' else Image.frombytes('L', im.size, bytes(255 if v else 0 for v in im.tobytes())))
    rgba.save(app + '/rotom.png')


def neem_op(rom, st, song, sec, wav):
    """Twee opnames; mGBA-bursts uit de eerste vervangen door de tweede (zie recaudio.py)."""
    from emu import Emu, load
    import numpy as np, wave
    def rec(rate):
        e = Emu(rom); load(e, st); m = e.core.memory
        buf = e.core.get_audio_channels(); buf.set_rate(rate); uit = []; aan = [False]; orig = e.core.run_frame
        def rf():
            orig(); n = buf.available
            if n:
                s = buf.read(n)
                if aan[0]: uit.append(np.array(list(s), np.int16).reshape(-1, 2))
        e.core.run_frame = rf
        m.u16[0x04000082] = 0x210E; info = m.u32[0x03007FF0]; m.u8[info + 9] = m.u8[info + 9] & ~1
        e.press('START', after=30); e.press('SELECT', after=30)
        for _ in range(5): e.press('DOWN', after=6)
        e.press('A', after=30); e.press('A', after=0)
        doel = m.u32[TABEL + 8 * nums[song]]
        for _ in range(900):
            if m.u32[BGM] == doel: break
            e.core.run_frame()
        else: raise RuntimeError(song + ': nummer start niet')
        aan[0] = True; e.run(int(FPS * sec))
        return np.concatenate(uit).astype(float)
    def masker(x):
        k = np.zeros(len(x), bool); bad = np.where(abs(np.diff(x)) > 12000)[0]
        cz = np.convolve((x == 0).astype(int), np.ones(12, int), 'same'); hard = np.convolve(abs(x), np.ones(256) / 256, 'same') > 300
        for i in np.concatenate([bad, np.where((cz >= 4) & hard)[0]]): k[max(0, i - 32):i + 33] = True
        return k
    a, b = rec(RATE), rec(44100); ta = np.arange(len(a)) / RATE; tb = np.arange(len(b)) / 44100
    for c in (0, 1):
        y = np.interp(ta, tb, b[:, c]); ma, mb = masker(a[:, c]), masker(y); g = ma & ~mb; a[g, c] = y[g]
        beide = ma & mb
        if beide.any() and not beide.all(): a[beide, c] = np.interp(ta[beide], ta[~beide], a[~beide, c])
    w = wave.open(wav, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(RATE)
    w.writeframes(a.clip(-32768, 32767).astype(np.int16).tobytes()); w.close()
    return float(abs(a).max()), float(np.sqrt((a * a).mean()))


if __name__ == '__main__' and sys.argv[1] == '--een':
    rom, st, song, sec, wav, TABEL, BGM = sys.argv[2:4] + [sys.argv[4], float(sys.argv[5]), sys.argv[6], int(sys.argv[7]), int(sys.argv[8])]
    print('piek %.0f rms %.0f' % neem_op(rom, st, song, sec, wav))
elif __name__ == '__main__':
    werk = os.path.abspath(sys.argv[1]); keus = [a for a in sys.argv[2:] if a.startswith('MUS')]
    app = os.path.join(werk, 'app'); os.makedirs(app + '/m', exist_ok=True); os.makedirs(werk + '/tmp', exist_ok=True)
    rom0, st = werk + '/test.gba', werk + '/intro.bin'
    if not os.path.exists(st):
        subprocess.run([sys.executable, HIER + '/maptools/testrom.py', werk, 'delay 90; playbgm MUS_LITTLEROOT, FALSE'], check=True)
        json.dump([sym('gSongTable'), sym('gMPlayInfo_BGM')], open(werk + '/adres.json', 'w'))
    T, G = json.load(open(werk + '/adres.json')); rom = bytearray(open(rom0, 'rb').read())
    zoek = bytes([0x28, 90, 0, 0x33]) + struct.pack('<HB', nums['MUS_LITTLEROOT'], 0)      # delay 90; playbgm: per nummer gepatcht
    assert rom.count(zoek) == 1, rom.count(zoek); plek = rom.find(zoek) + 4
    data, werkjes = [], []
    for cat, ls in lijst():
        for song, naam in ls:
            a, b = tijden(rom, T - 0x8000000, song); lang = b + 2.5
            if a is not None:
                n = 1
                while a + n * (b - a) < MIN: n += 1
                b = a + n * (b - a); lang = b + TAIL
            data.append(dict(id=song, cat=cat, name=naam, loop=None if a is None else round(a, 3), end=round(b, 3), len=round(lang, 2), maat=MAAT))
            if (not keus or song in keus) and not os.path.exists('%s/m/%s.mp3' % (app, song.lower())): werkjes.append(data[-1])
    json.dump(data, open(app + '/songs.json', 'w'), ensure_ascii=False, indent=0)
    print(len(data), 'nummers, op te nemen:', len(werkjes), 'totaal s:', sum(d['len'] for d in werkjes))
    if '--lijst' in sys.argv: sys.exit()
    if '--pagina' in sys.argv: pagina(app, data); sys.exit()
    def doe(d):
        s = d['id']; r = '%s/tmp/%s.gba' % (werk, s); w = '%s/tmp/%s.wav' % (werk, s); x = bytearray(rom); x[plek:plek + 2] = struct.pack('<H', nums[s])
        q = T - 0x8000000 + 8 * nums[s] + 4; x[q:q + 4] = bytes(4)          # jingles ook op de BGM-speler, anders speelt de kamermuziek mee
        open(r, 'wb').write(x)
        p = subprocess.run([sys.executable, __file__, '--een', r, st, s, str(d['len']), w, str(T), str(G)], capture_output=True, text=True); os.remove(r)
        if p.returncode: return print('FOUT', s, p.stderr[-300:], flush=True)
        uit = '%s/m/%s.mp3' % (app, s.lower()); fade = TAIL if d['loop'] is not None else 0.5
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', w, '-af', 'afade=t=out:st=%g:d=%g' % (d['len'] - fade, fade), '-c:a', 'libmp3lame', '-b:a', '96k',
                        '-f', 'mp3', uit + '.deel'], check=True); os.rename(uit + '.deel', uit); os.remove(w)
        balken(uit)
        print(s, d['loop'], d['end'], p.stdout.strip(), flush=True)
    with ThreadPoolExecutor(4) as ex: list(ex.map(doe, sorted(werkjes, key=lambda d: d['len'])))
