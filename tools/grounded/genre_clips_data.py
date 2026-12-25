"""Noten en ritmes voor genre_clips.py. delen = lijst van melodiedelen; elk deel = lagen (instrument, noten, volume, mel|duo|bij, octaaf)."""
M = 'mel'; DU = 'duo'; B = 'bij'
G = {}
# --- Suriname ---
_a = 'C5:2 A4:2 C5:2 F5:4 C5:2 D5:2 C5:2 | A4:4 r:4 r:8 | C5:2 A4:2 C5:2 F5:4 G5:2 F5:2 D5:2 | Bb4:4 r:4 r:8 | D5:2 Bb4:2 D5:2 G5:4 F5:2 E5:2 D5:2 | C5:4 r:4 r:8 | E5:2 E5:2 r:2 G5:4 E5:2 D5:2 E5:2 | F5:6 r:10'
_b = 'r:16 | r:4 F4:2 A4:2 C5:2 A4:2 F4:4 | r:16 | r:4 F4:2 Bb4:2 D5:2 Bb4:2 F4:4 | r:16 | r:4 E4:2 G4:2 C5:2 G4:2 E4:4 | r:16 | r:6 F4:2 A4:2 C5:2 F5:4'
G['08_kaseko'] = dict(S=16, Q=4, bpm=152, ch='F F F Bb Bb C C F', intro=2, bas=('bass', 28, [(0, 0, 3), (4, 7, 2), (6, 7, 2), (8, 0, 3), (12, 3, 2), (14, 7, 2)], 1.0),
  dr=dict(kick='X.....x.X.....x.', caixa='X-xX-xX-x-X-xXx-', cow='X..X..X...X.X...', hat='x.-.x.-.x.-.x.-.', tumba='....X.......X.xx'), comp=[('piano', 60, '..x...x...x...x.', 1.5, .30)],
  delen=[[('trumpet', _a, .6, DU, 0), ('tromb', _b, .7, B, 0)], [('tromb', _a, .7, DU, -12), ('trumpet', _b, .55, B, 12)]], db=0)
_c = 'G4:2 A4:2 C5:4 A4:2 G4:2 r:4 | r:16 | G4:2 A4:2 C5:2 D5:4 C5:2 r:4 | r:16 | E5:4 D5:2 C5:4 A4:2 r:4 | r:16 | G4:2 A4:2 G4:2 E4:2 D4:4 r:4 | r:16'
_d = 'r:16 | E5:2 E5:2 D5:2 C5:4 A4:2 G4:4 | r:16 | E5:2 E5:2 D5:2 C5:4 D5:2 C5:4 | r:16 | E5:2 E5:2 D5:2 C5:4 A4:2 G4:4 | r:16 | C5:2 C5:2 A4:2 G4:4 A4:2 C5:4'
G['09_kawina'] = dict(S=16, Q=4, bpm=132, ch='C C C C C C C C', intro=2, bas=('bass', 28, [(0, 0, 2), (6, 7, 2), (12, 7, 3)], .45),
  dr=dict(claves='X.xX.xX.X.xX.xX.', cong='..X...XX..X...XX', slap='....X..-....X..-', tumba='X.....x.X..x....', boH='x-x--x-xx-x--x-x', boL='...X......X..X..', shk='xx-xxx-xxx-xxx-x'),
  delen=[[('tromb', _c, .7, M, 0), ('acc', _d, .55, DU, 0)], [('tromb', _c, .7, M, 0), ('trumpet', _d, .5, DU, 0), ('acc', _d, .4, B, 0)]], db=-1)
# --- Brazilie ---
_a = 'B4:2 D5:2 G5:4 F#5:2 G5:2 D5:4 | A4:2 D5:2 F#5:4 E5:2 F#5:2 D5:4 | G4:2 B4:2 E5:4 D5:2 E5:2 B4:4 | C5:6 D5:2 E5:8 | B4:2 D5:2 G5:4 A5:2 G5:2 D5:4 | F#5:4 E5:2 D5:4 C5:2 A4:4 | G4:2 C5:2 E5:4 D5:2 C5:2 E5:4 | D5:6 C5:2 A4:4 F#4:4'
G['10_sertanejo'] = dict(S=16, Q=4, bpm=104, ch='G D Em C G D C D', intro=1, slot='G', bas=('bass', 28, [(0, 0, 4), (6, 0, 2), (8, 7, 4), (14, 7, 2)], .95),
  dr=dict(kick='X.....x.X.....x.', aro='....X.......X...', hat='x.-.x.-.x.-.x.-.', shk='-.x.-.x.-.x.-.x.'), comp=[('nylon', 55, 'x.x..xx.x.x..xx.', 2, .33)],
  delen=[[('acc', _a, .6, DU, 0)], [('solo', _a, .8, DU, 0), ('acc', 'r:16 | r:8 A5:2 F#5:2 D5:4 | r:16 | r:8 G5:2 E5:2 C5:4', .4, B, 0)]], db=1)
_a = 'A4:1 D5:1 F#5:1 D5:1 G#5:1 F#5:1 D5:2 | F#5:1 E5:1 D5:1 C5:1 D5:2 A4:2 | B4:1 D5:1 G5:1 D5:1 A5:1 G5:1 D5:2 | F#5:1 E5:1 D5:1 E5:1 D5:4 | A4:1 D5:1 F#5:1 D5:1 G#5:1 F#5:1 D5:2 | E5:1 C5:1 G4:1 C5:1 E5:2 G5:2 | F#5:1 E5:1 D5:1 C5:1 B4:1 A4:1 G4:1 E4:1 | F#4:1 A4:1 C5:1 A4:1 D5:4'
G['11_forro'] = dict(S=8, Q=4, bpm=112, ch='D D G D D C G D', intro=2, bas=('bass', 28, [(0, 0, 2), (3, 7, 1), (4, 0, 2), (6, 7, 2)], .9),
  dr=dict(bombo='X..X....', aro='......X-', tri='x-Xxx-Xx', shk='-x-x-x-x'), comp=[('nylon', 57, '..x..xx.', .8, .28)],
  delen=[[('acc', _a, .6, M, 0)], [('acc', _a, .6, DU, 0)]], db=1)
_a = 'E5:1 D#5:1 E5:1 C5:1 A4:1 C5:1 E5:1 A5:1 | G#5:1 A5:1 B5:1 G#5:1 E5:2 D5:2 | C5:1 B4:1 C5:1 E5:1 A5:1 E5:1 C5:1 A4:1 | C#5:1 E5:1 G5:1 E5:1 C#5:2 A4:2 | D5:1 C#5:1 D5:1 F5:1 A5:1 F5:1 D5:1 A4:1 | C5:1 B4:1 C5:1 E5:1 A5:2 E5:2 | D5:1 C5:1 B4:1 D5:1 G#4:1 B4:1 E5:1 G#4:1 | A4:1 C5:1 E5:1 C5:1 A4:4'
G['12_choro'] = dict(S=8, Q=4, bpm=88, ch='Am E7 Am A7 Dm Am E7 Am', intro=1, bas=('nylon', 40, [[(0, 0, 2), (2, 7, 1), (3, 3, 1), (4, 0, 2), (6, 3, 1), (7, 7, 1)], [(0, 0, 3), (4, 7, 2), (6, 3, 1), (7, 0, 1)]], .9),
  dr=dict(tambourine='X-xx--xX', shk='-x--x-x-'), comp=[('nylon', 60, 'x.xx.x.x', .7, .28)], delen=[[('charango', _a, .8, M, 0)], [('charango', _a, .8, M, 0), ('solo', _a, .5, B, -12)]], db=1)
_a = 'A4:4 C5:2 D5:4 A4:2 G4:4 | A4:6 r:10 | D5:4 E5:2 F5:4 D5:2 C5:4 | A4:6 r:10 | F5:4 E5:2 D5:4 C5:2 Bb4:4 | C5:4 D5:2 E5:6 r:4 | D5:2 C5:2 A4:2 G4:4 F4:2 E4:4 | D4:8 r:8'
_b = 'r:16 | r:8 D4:2 F4:2 A4:2 D5:2 | r:16 | r:8 A4:2 F4:2 D4:4 | r:16 | r:12 C5:2 G4:2 | r:16 | r:8 D4:2 A4:2 D5:4'
G['13_maracatu'] = dict(S=16, Q=4, bpm=100, ch='Dm Dm Dm Dm Bb C Dm Dm', intro=2, bas=('tuba', 31, [(0, 0, 2), (3, 0, 2), (10, 7, 2), (12, 0, 3)], .8),
  dr=dict(surdo='X..X..X...X.X...', tumba='x..X..X..x..X.x.', taiko='X.........X.....', caixa='x-xX-xx-x-xX-xx-', ago='X...X.....X...X.', agoL='..x...x.x...x...'),
  delen=[[('tromb', _a, .7, M, -0), ('trumpet', _b, .5, B, 0)], [('trumpet', _a, .55, DU, 0), ('tromb', _a, .55, B, -12)]], db=-1)
# --- Dominicaanse Republiek ---
_a = 'E5:2 C5:2 A4:2 E5:2 r:2 E5:2 F5:2 E5:2 | D5:2 B4:2 G4:2 D5:2 r:2 D5:2 E5:2 D5:2 | C5:2 A4:2 F4:2 C5:2 r:2 C5:2 D5:2 C5:2 | B4:2 G#4:2 E4:2 B4:2 D5:1 C5:1 B4:1 A4:1 G#4:4 | E5:2 A5:2 E5:2 C5:2 r:2 A5:2 G5:2 E5:2 | D5:2 G5:2 D5:2 B4:2 r:2 G5:2 F5:2 D5:2 | C5:2 F5:2 C5:2 A4:2 F5:1 E5:1 D5:1 C5:1 A4:4 | G#4:2 B4:2 D5:2 E5:2 G#5:2 E5:2 D5:2 B4:2'
G['14_bachata'] = dict(S=16, Q=4, bpm=132, ch='Am G F E Am G F E7', intro=2, slot='Am', bas=('bass', 28, [(0, 0, 6), (8, 7, 3), (12, 7, 3)], 1.0),
  dr=dict(boH='X-x-X-x-X-x-..x-', boL='............X...', gui='X-xxX-xxX-xxX-xx', kick='............x...'), comp=[('nylon', 55, 'x...x.x.x...X.x.', 1.6, .34)],
  delen=[[('steel', _a, .7, M, 0)], [('steel', _a, .7, DU, 0)]], db=1.5)
# --- Argentinie ---
_a = 'D5:2 G5:3 F#5:1 | E5:2 D5:4 | C5:2 F#5:3 E5:1 | D5:2 A4:4 | F#4:1 A4:1 C5:1 D5:1 E5:1 F#5:1 | E5:2 D5:2 C5:2 | B4:2 D5:3 G5:1 | B4:6 | D5:2 G5:3 A5:1 | B5:2 G5:4 | G5:2 E5:3 C5:1 | E5:2 G5:4 | F#5:1 E5:1 D5:1 C5:1 A4:1 F#4:1 | E5:2 D5:2 C5:2 | B4:2 A4:2 F#4:2 | G4:6'
G['15_chamame'] = dict(S=6, Q=2, bpm=176, ch='G G D D D D G G G G C C D D D7 G', intro=4, bas=('nylon', 40, [[(0, 0, 2), (2, 7, 2), (4, 7, 2)], [(0, 0, 3), (3, 7, 3)]], .95),
  dr=dict(aro='..x.x.', shk='x--x--'), arp=[('nylon', 55, '012121', 1, .30)], delen=[[('acc', _a, .6, DU, 0)], [('acc', _a, .6, DU, 0), ('solo', _a, .4, B, 0)]], db=1)
_a = 'B4:1 E5:1 G5:2 F#5:2 | E5:1 D5:1 B4:4 | A4:1 D5:1 F#5:2 E5:2 | D5:1 B4:1 A4:4 | G4:1 C5:1 E5:2 D5:2 | C5:1 E5:1 G5:4 | F#5:1 D#5:1 B4:2 A4:2 | G4:1 F#4:1 E4:4'
G['16_chacarera'] = dict(S=6, Q=2, bpm=168, ch='Em Em D D C C B7 Em', intro=4, bas=('nylon', 40, [[(0, 0, 3), (3, 7, 3)], [(0, 0, 2), (2, 7, 2), (4, 0, 2)]], .9),
  dr=dict(bombo=['..X.X.', '..X.x.'], aro=['x-.x..', 'xx.x.-']), comp=[('nylon', 55, 'x-XxX-', .8, .30)], delen=[[('solo', _a, .8, M, 0)] , [('strings', _a, .6, M, 0)], [('strings', _a, .6, DU, 0), ('solo', _a, .5, B, 0)]], db=1)
_a = 'G5:3 F#5:1 G5:2 Eb5:4 D5:2 C5:4 | Bb4:3 A4:1 Bb4:2 D5:4 G5:2 F5:4 | Eb5:3 D5:1 Eb5:2 C5:4 Ab4:2 C5:4 | B4:2 D5:2 F5:2 G5:6 r:4 | Ab5:3 G5:1 Ab5:2 F5:4 Eb5:2 C5:4 | G5:3 F#5:1 G5:2 Eb5:4 C5:2 G4:4 | F5:2 D5:2 B4:2 G4:2 B4:2 D5:2 F5:2 B5:2 | C5:2 r:4 C5:2 r:4 C5:2 r:2'
_b = 'C4:2 D4:2 Eb4:2 G4:4 Eb4:2 C4:4 | G4:2 F4:2 D4:2 Bb3:4 D4:2 G4:4 | C5:2 Bb4:2 Ab4:2 Eb4:4 C4:2 Eb4:4 | D4:2 G4:2 B4:2 D5:6 r:4 | C5:2 Bb4:2 Ab4:2 F4:4 Ab4:2 C5:4 | Eb5:2 D5:2 C5:2 G4:4 Eb4:2 C4:4 | B3:2 D4:2 F4:2 G4:4 F4:2 D4:4 | C4:2 r:4 C4:2 r:4 C4:2 r:2'
G['17_tangonuevo'] = dict(S=16, Q=4, bpm=138, ch='Cm Gm Ab G7 Fm Cm G7 Cm', intro=2, bas=('bass', 28, [(0, 0, 4), (6, 0, 4), (12, 7, 3)], 1.1),
  dr=dict(timp='X.....x.....x...', gui='..x...x-..x...xx', aro='x.....x.....x...', osnare='............-.-x'), comp=[('piano', 48, 'X.....X.....X...', 2, .42), ('strings', 60, 'X.....x.....x...', 2, .22)],
  delen=[[('acc', _a, .6, M, 0)], [('strings', _a, .6, M, 0), ('acc', _b, .5, B, 0)], [('acc', _a, .6, M, 0), ('strings', _a, .5, B, 0), ('piano', _b, .6, B, 0)]], db=1)
# --- Western ---
_a = 'B4:4 E5:2 B4:2 G5:8 | F#5:2 E5:2 D5:4 A4:8 | G4:4 C5:2 D5:2 E5:8 | D5:2 C5:2 B4:12 | B4:4 E5:2 F#5:2 G5:8 | A5:4 F#5:4 D5:8 | C5:4 E5:2 G5:2 F#5:4 D#5:4 | E5:16'
_b = 'r:12 E3:1 G3:1 A3:2 | r:16 | r:12 E3:1 G3:1 A3:2 | r:12 B3:1 A3:1 G3:2 | r:12 E3:1 G3:1 A3:2 | r:16 | r:16 | E3:2 G3:2 A3:2 B3:2 E4:8'
G['18_western_film'] = dict(S=16, Q=4, bpm=112, ch='Em D C Em Em D C Em', intro=2, bas=('twang', 28, [(0, 0, 3), (4, 0, 1), (6, 0, 1), (8, 7, 3), (12, 0, 1), (14, 0, 1)], .8),
  dr=dict(taiko='X.......x.......', osnare='x.--x.--x.--x.--', tambourine='....x.......x...'), comp=[('nylon', 52, 'X.xxX.xxX.xxX.xx', .8, .26)],
  delen=[[('whistle', _a, .5, M, 12), ('twang', _b, .8, B, 0), ('bell', 'E4:16 | r:16 | r:16 | r:16', .4, B, 0)], [('trumpet', _a, .6, M, 0), ('strings', _a, .4, B, 0), ('twang', _b, .8, B, 0), ('bell', 'E4:16 | r:16 | r:16 | r:16', .4, B, 0)]], db=2, galm=1.8)
G['18_western_film']['ch'] = 'Em D C Em Em D B Em'
G['18_western_film']['delen'][0][0] = ('whistle', _a.replace('C5:4 E5:2 G5:2 F#5:4 D#5:4', 'B4:4 D#5:2 E5:2 F#5:4 D#5:4'), .5, M, 12)
G['18_western_film']['delen'][1][0] = ('trumpet', _a.replace('C5:4 E5:2 G5:2 F#5:4 D#5:4', 'B4:4 D#5:2 E5:2 F#5:4 D#5:4'), .6, M, 0)
G['18_western_film']['delen'][1][1] = ('strings', _a.replace('C5:4 E5:2 G5:2 F#5:4 D#5:4', 'B4:4 D#5:2 E5:2 F#5:4 D#5:4'), .4, B, 0)
_a = 'A3:2 C4:2 D4:2 E4:6 r:4 | r:16 | G4:2 E4:2 D4:2 C4:6 r:4 | r:16 | A3:2 C4:2 D4:2 F4:6 r:4 | r:8 E4:2 D4:2 C4:4 | D4:2 C4:2 A3:2 G3:6 r:4 | A3:8 r:8'
_b = 'E4:16 | E4:8 G4:8 | G4:16 | E4:16 | F4:16 | E4:16 | D4:8 E4:8 | E4:16'
G['19_western_eenzaam'] = dict(S=16, Q=4, bpm=76, ch='Am Am C C Dm Am G Am', intro=1, bas=('bass', 28, [(0, 0, 10), (11, 7, 2), (14, 0, 2)], .8),
  dr=dict(kick=['X...............', '..........x.....'], aro=['........-.......', '........x..-....'], shk='....-.......-...'), arp=[('nylon', 48, '0...2...1..2....', 5, .3)],
  delen=[[('steel', _a, .8, M, 12)], [('steel', _a, .8, M, 12), ('strings', _b, .3, B, 0)]], db=2, galm=2)
# --- Colombia ---
_a = 'G4:1 C5:1 E5:1 G5:1 E5:2 C5:2 D5:1 E5:1 D5:1 C5:1 G4:4 | F5:2 E5:2 D5:2 B4:2 G4:4 r:4 | G4:1 B4:1 D5:1 F5:1 D5:2 B4:2 E5:1 F5:1 E5:1 D5:1 B4:4 | E5:2 D5:2 C5:2 G4:2 E4:4 r:4 | A4:1 C5:1 F5:1 A5:1 F5:2 C5:2 G5:1 A5:1 G5:1 F5:1 C5:4 | E5:2 G5:2 E5:2 C5:2 G4:4 r:4 | B4:1 D5:1 F5:1 G5:1 F5:1 D5:1 B4:1 D5:1 F5:2 E5:2 D5:2 B4:2 | C5:4 E5:2 G5:2 C5:8'
G['20_vallenato'] = dict(S=16, Q=4, bpm=100, ch='C G7 G7 C F C G7 C', intro=1, bas=('bass', 28, [(0, 0, 3), (6, 7, 2), (8, 0, 3), (12, 3, 2), (14, 7, 2)], 1.0),
  dr=dict(guiL='X...X...X...X...', gui='..xx..xx..xx..xx', cong='x..X..x...X.x.xx', slap='....X.......X...', boH='..-..x-...-..-x.'), comp=[('nylon', 55, '..x...x...x...x.', 1.5, .3)],
  delen=[[('acc', _a, .6, M, 0)], [('acc', _a, .6, DU, 0)]], db=1.5)
_a = 'F5:1 C5:1 A4:1 C5:1 F5:1 C5:1 A5:2 G5:1 F5:1 C5:2 D5:2 C5:2 | D5:1 Bb4:1 F4:1 Bb4:1 D5:1 Bb4:1 F5:2 E5:1 D5:1 Bb4:2 C5:2 D5:2 | E5:1 C5:1 G4:1 C5:1 E5:1 C5:1 G5:2 F5:1 E5:1 C5:2 D5:2 E5:2 | D5:1 Bb4:1 F4:1 Bb4:1 D5:1 F5:1 D5:2 C5:1 Bb4:1 G4:2 E4:2 G4:2'
_b = 'A4:1 F4:1 C4:1 F4:1 A4:2 r:2 A4:1 F4:1 C4:1 F4:1 A4:2 r:2 | F4:1 D4:1 Bb3:1 D4:1 F4:2 r:2 F4:1 D4:1 Bb3:1 D4:1 F4:2 r:2 | G4:1 E4:1 C4:1 E4:1 G4:2 r:2 G4:1 E4:1 C4:1 E4:1 G4:2 r:2 | F4:1 D4:1 Bb3:1 D4:1 F4:2 r:2 E4:1 G4:1 E4:1 C4:1 E4:2 r:2'
G['21_champeta'] = dict(S=16, Q=4, bpm=112, ch='F Bb C Bb F Bb C Bb', intro=2, slot='F', bas=('bass', 28, [(0, 0, 2), (3, 0, 2), (6, 7, 2), (10, 7, 1), (12, 0, 2), (14, 3, 2)], 1.1),
  dr=dict(kick='X..X..X.X..X..X.', snare='......x.....x...', hat='x-x-x-x-x-x-x-x-', cong='..x..xX...x..xX.', shk='x.-xx.-xx.-xx.-x', cow='X...x...X...x...'),
  delen=[[('steel', _a, .7, M, 0)], [('steel', _a, .7, M, 0), ('steel', _b, .55, B, 12)]], db=1)
_a = 'E5:2 G5:1 E5:2 D5:1 B4:2 D5:1 B4:3 | G4:2 B4:1 D5:2 E5:1 B4:6 | D5:2 F#5:1 D5:2 B4:1 A4:2 B4:1 A4:3 | G4:2 A4:1 B4:2 D5:1 E4:6'
_m = 'E4:1 B4:1 G4:1 E4:1 B4:1 G4:1 E4:1 B4:1 G4:1 E4:1 B4:1 G4:1 | E4:1 B4:1 G4:1 E4:1 B4:1 G4:1 E4:1 B4:1 G4:1 E4:1 B4:1 G4:1 | D4:1 A4:1 F#4:1 D4:1 A4:1 F#4:1 D4:1 A4:1 F#4:1 D4:1 A4:1 F#4:1 | E4:1 B4:1 G4:1 E4:1 B4:1 G4:1 E4:1 B4:1 G4:1 E4:1 B4:1 G4:1'
G['22_currulao'] = dict(S=12, Q=2, bpm=186, ch='Em Em D Em Em Em D Em', intro=2, bas=('marimba', 40, [(0, 0, 2), (3, 7, 2), (5, 0, 1), (6, 0, 2), (9, 7, 2)], .7),
  dr=dict(bombo='X..x..X..x.X', aro='..x..x..x..x', cong='x.Xx.Xx.Xx.X', tumba='X.....X..X..', shk='xx-xx-xx-xx-'), delen=[[('marimba', _a, .8, M, 12), ('marimba', _m, .4, B, 0)], [('marimba', _a, .8, DU, 12), ('marimba', _m, .4, B, 0), ('tromb', _a, .35, B, -12)]], db=0)
# --- Rest ---
_a = 'E5:1 A5:1 E5:1 C5:1 A4:1 C5:1 | E5:1 F5:1 E5:1 D5:1 C5:1 A4:1 | F5:1 A5:1 F5:1 D5:1 A4:1 D5:1 | F5:1 G5:1 F5:1 E5:1 D5:1 A4:1 | G#5:1 B5:1 G#5:1 E5:1 B4:1 E5:1 | G#5:1 A5:1 G#5:1 F5:1 E5:1 D5:1 | C5:1 E5:1 A5:1 E5:1 C5:1 B4:1 | A4:2 E5:2 A5:2'
G['23_joropo'] = dict(S=6, Q=2, bpm=204, ch='Am Am Dm Dm E E7 Am Am', intro=4, bas=('bass', 28, [[(0, 0, 2), (4, 7, 2)], [(2, 0, 2), (4, 7, 2)]], .9), dr=dict(shk='Xx-Xx-', aro='..x.x.'),
  comp=[('charango', 64, ['x-Xx-X', '-xX-xX'], .7, .26)], delen=[[('harp', _a, .8, M, 0)], [('harp', _a, .8, M, 0), ('harp', _a, .5, B, -12)], [('harp', _a, .8, DU, 0), ('harp', _a, .5, B, -12)]], db=1)
_a = 'r:2 E4:1 A4:2 C5:1 B4:3 A4:3 | r:2 A4:1 G4:2 E4:1 D4:6 | r:2 D4:1 F4:2 A4:1 C5:3 A4:3 | r:2 B4:1 G#4:2 E4:1 E4:6'
_b = 'r:9 C5:1 D5:1 E5:1 | D5:3 B4:3 r:6 | r:9 A4:1 B4:1 C5:1 | B4:6 r:6'
G['24_lando'] = dict(S=12, Q=3, bpm=74, ch='Am G Dm E Am G Dm E7', intro=2, slot='Am', bas=('bass', 28, [(0, 0, 3), (5, 0, 1), (6, 7, 3), (10, 0, 2)], .9),
  dr=dict(cajB='X....x.X....', cajS='..x.x...x.xx', claves='....-.....-.', shk='x.-x.-x.-x.-'), comp=[('nylon', 55, '...x..x...x.', 2, .3)],
  delen=[[('solo', _a, .8, M, 0)], [('solo', _a, .8, DU, 0), ('charango', _b, .45, B, 0)]], db=1.5, galm=1.5)
_a = 'B4:2 A4:2 G#4:2 B4:2 E4:4 G#4:2 B4:2 | F4:2 G#4:2 F4:2 E4:2 F4:8 | B4:2 A4:2 G#4:2 B4:2 D5:2 C5:2 B4:2 A4:2 | G#4:2 A4:2 G#4:2 F4:2 E4:8 | A4:2 B4:2 C5:2 D5:2 E5:4 D5:2 C5:2 | B4:2 A4:2 G#4:2 F4:2 E4:8 | F4:1 F4:1 A4:1 A4:1 C5:1 C5:1 F5:1 F5:1 E5:1 E5:1 C5:1 C5:1 A4:1 A4:1 F4:1 F4:1 | E4:8 E5:8'
G['25_surfrock'] = dict(S=16, Q=4, bpm=164, ch='E F E E Am E F E', intro=2, bas=('bass', 28, [(0, 0, 2), (2, 0, 2), (4, 0, 2), (6, 0, 2), (8, 7, 2), (10, 7, 2), (12, 0, 2), (14, 0, 2)], 1.0),
  dr=dict(kick='X.....x.X.......', snare='....X.......X.X.', hat='x.x.x.x.x.x.x.x.', tumba='..............xx'), comp=[('twang', 52, 'x..x..x.x..x..x.', 1, .22)],
  delen=[[('surf', _a, .8, M, 0)], [('surf', _a, .8, M, 12), ('organ', _a, .3, B, 0)]], db=1.5, galm=2)

# === Ronde 3 (25 dec): opnieuw na het oordeel van Jordi ===


def trem(s):
    """'A4:4 C5:4' -> elke noot in zestienden herhaald (dubbel aangeslagen surfgitaar)."""
    return ' '.join(' '.join([w.split(':')[0] + ':1'] * int(w.split(':')[1])) if w != '|' else '|' for w in s.split())


_a = 'C#5:1 E5:1 A5:2 r:1 A5:1 G#5:1 A5:1 F#5:2 E5:2 C#5:2 E5:2 | B4:1 E5:1 G#5:2 r:1 G#5:1 F#5:1 G#5:1 E5:2 B4:2 D5:2 B4:2 | A4:1 C#5:1 F#5:2 r:1 F#5:1 E5:1 F#5:1 C#5:2 A4:2 C#5:2 F#5:2 | D5:1 F#5:1 A5:2 r:1 A5:1 B5:1 A5:1 F#5:2 E5:2 D5:2 E5:2 | C#5:1 E5:1 A5:2 r:1 A5:1 G#5:1 A5:1 F#5:2 E5:2 C#5:2 E5:2 | B4:1 E5:1 G#5:2 r:1 G#5:1 F#5:1 G#5:1 E5:2 B4:2 D5:2 B4:2 | F#5:2 F#5:1 E5:1 D5:2 F#5:2 A5:2 F#5:2 E5:2 D5:2 | E5:2 E5:1 F#5:1 G#5:2 B5:4 r:2 E5:1 G#5:1 B5:2'
G['26_sertanejo2'] = dict(S=16, Q=4, bpm=98, ch='A E F#m D A E D E', intro=1, slot='A', bas=('bass', 28, [(0, 0, 3), (3, 0, 3), (6, 7, 2), (8, 0, 3), (11, 0, 3), (14, 7, 2)], 1.1),
  dr=dict(kick='X..x..X.X..x..X.', snare='....X.......X..x', hat='x.X.x.X.x.X.x.X.', tambourine='..x...x...x...x.', cong='...x..xx...x..xx'), comp=[('nylon', 57, 'x.X.x.X.x.X.x.X.', .9, .30)],
  delen=[[('accv', _a, .7, DU, 0), ('acc', _a, .35, B, 0)], [('accv', _a, .7, DU, 0), ('acc', _a, .4, B, 12), ('trumpet', 'A4:2 r:4 A4:2 r:8 | G#4:2 r:4 G#4:2 r:8 | A4:2 r:4 A4:2 r:8 | A4:2 r:4 A4:2 r:8', .3, B, 0)]], db=3)
_a = 'r:2 E5:1 A5:1 C6:2 B5:1 A5:1 E5:2 A5:1 E5:1 C5:2 E5:2 | r:2 C5:1 F5:1 A5:2 G5:1 F5:1 C5:2 F5:1 C5:1 A4:2 C5:2 | r:2 G5:1 G5:1 E5:2 G5:1 E5:1 C5:2 E5:1 C5:1 G4:2 C5:2 | r:2 D5:1 G5:1 B5:2 A5:1 G5:1 D5:2 G5:1 D5:1 B4:2 D5:2 | A5:1 A5:1 A5:2 G5:1 A5:1 C6:2 A5:2 E5:2 C5:2 E5:2 | A5:1 A5:1 A5:2 G5:1 F5:1 A5:2 F5:2 C5:2 A4:2 C5:2 | G#5:1 B5:1 D6:2 B5:1 G#5:1 E5:2 G#5:1 B5:1 G#5:1 E5:1 D5:2 B4:2 | E5:1 F5:1 E5:1 D5:1 B4:2 G#4:2 B4:1 D5:1 E5:2 G#5:4'
G['27_bachata2'] = dict(S=16, Q=4, bpm=126, ch='Am F C G Am F E7 E7', intro=2, slot='Am', bas=('bass', 28, [(0, 0, 5), (6, 7, 2), (8, 7, 4), (12, 0, 4)], 1.1),
  dr=dict(boH='X-x-X-x-X-x-X-..', boL='..............X.', cong='............X...', gui='X-xxX-xxX-xxX-xx', kick='............x...'), comp=[('nylon', 57, 'X.x.X.xxX.x.X.xx', .9, .26)],
  delen=[[('req', _a, .8, M, 0)], [('req', _a, .8, DU, 0)]], db=3)
_a = 'G4:2 B4:2 E5:2 | G5:4 F#5:2 | F#5:3 E5:1 D#5:2 | B4:6 | A4:2 B4:2 D#5:2 | F#5:4 A5:2 | G5:3 F#5:1 E5:2 | B4:6 | E5:2 G#5:2 B5:2 | D6:4 B5:2 | C6:3 B5:1 A5:2 | E5:6 | G5:3 F#5:1 E5:2 | D#5:2 F#5:2 B4:2 | E5:6 | E5:2 r:4'
G['28_chamame2'] = dict(S=6, Q=2, bpm=148, ch='Em Em B7 B7 B7 B7 Em Em E7 E7 Am Am Em B7 Em Em', intro=2, bas=('nylon', 40, [[(0, 0, 2), (2, 7, 2), (4, 7, 2)], [(0, 0, 3), (3, 7, 3)]], .9),
  dr=dict(shk='-.-.-.'), arp=[('nylon', 55, '012321', 1.5, .42)], delen=[[('solo', _a, .8, M, 0)], [('accv', _a, .6, DU, 0), ('solo', _a, .3, B, 0)]], db=1.5, galm=1.4)
_w = G['18_western_film']; _m1 = _w['delen'][0][0][1]
_b = 'r:12 E3:1 G3:1 A3:2 | r:16 | r:12 E3:1 G3:1 A3:2 | r:12 B3:1 A3:1 G3:2 | r:12 E3:1 G3:1 A3:2 | r:16 | r:16 | E3:2 G3:2 A3:2 B3:2 E4:8'
_bl = ('bell', 'E4:16 | r:16 | r:16 | r:16', .4, B, 0)
G['29_western_film2'] = dict(_w, bas=('bass', 28, [(0, 0, 6), (8, 7, 6)], .8), delen=[[('whistle', _m1, .5, M, 12), ('solo', _b, .7, B, 0), _bl], [('ver', _m1, .45, M, 0), ('strings', _m1, .45, B, 0), ('strings', 'E4:16 | F#4:16 | E4:16 | E4:16', .3, B, 0), ('solo', _b, .7, B, 0), _bl]], db=1, galm=2.6)
_e = G['19_western_eenzaam']; _m2 = _e['delen'][0][0][1]
G['30_western_eenzaam2'] = dict(_e, bas=('bass', 28, [(0, 0, 14)], .7), delen=[[('nylon', _m2, .9, M, 0)], [('nylon', _m2, .9, M, 0), ('strings', 'E4:16 | E4:8 G4:8 | G4:16 | E4:16 | F4:16 | E4:16 | D4:8 E4:8 | E4:16', .35, B, -12)]], db=2, galm=2.6)
_v = G['20_vallenato']; _m3 = _v['delen'][0][0][1]
G['31_vallenato2'] = dict(_v, delen=[[('accv', _m3, .7, M, 0)], [('accv', _m3, .7, DU, 0)]])
_a = trem('E4:4 A4:4 C5:4 B4:4 | A4:4 E4:4 A4:8 | D4:4 G4:4 B4:4 A4:4 | G4:4 D4:4 G4:8 | C5:4 A4:4 F4:4 A4:4 | C5:4 E5:4 F5:8 | E5:4 D5:4 C5:4 B4:4 | G#4:4 B4:4 E5:8')
_b = 'A5:6 G5:2 E5:8 | C5:2 D5:2 E5:4 A4:8 | G5:6 E5:2 D5:8 | B4:2 C5:2 D5:4 G4:8 | F5:6 E5:2 C5:8 | A4:2 C5:2 F5:4 A5:8 | G#5:6 F5:2 E5:8 | B4:2 D5:2 E5:4 G#5:8'
G['32_surfrock2'] = dict(S=16, Q=4, bpm=168, ch='Am Am G G F F E E7', intro=2, slot='Am', bas=('bass', 28, [(0, 0, 2), (2, 0, 2), (4, 0, 2), (6, 7, 2), (8, 0, 2), (10, 0, 2), (12, 7, 2), (14, 0, 2)], 1.0),
  dr=dict(kick='X.......X..x....', snare='....X.X.....X...', hat='x.x.x.x.x.x.x.x.', tumba=['x..x..x.x..x..x.', 'x..x..x.x.x.xxxx'], crash=['X...............'] + ['................'] * 7), comp=[('surf', 52, 'X.....x.X.....x.', 1.6, .20)],
  delen=[[('surf', _a, .8, M, 0)], [('surf', _b, .9, M, 0), ('surf', _a, .35, B, 0)]], db=2, galm=2.8)
_a = 'D5:1 A4:1 F4:1 A4:1 D5:1 A4:1 F5:2 E5:1 D5:1 A4:2 C#5:2 D5:2 | D5:1 A4:1 F4:1 A4:1 D5:1 F5:1 A5:2 G5:1 F5:1 E5:2 D5:2 A4:2 | D5:1 Bb4:1 F4:1 Bb4:1 D5:1 Bb4:1 F5:2 E5:1 D5:1 Bb4:2 C5:2 D5:2 | C#5:1 A4:1 E4:1 A4:1 C#5:1 E5:1 G5:2 F5:1 E5:1 C#5:2 Bb4:2 A4:2'
_b = 'D3:2 r:4 D3:2 r:2 F3:2 E3:2 D3:2 | D3:2 r:4 D3:2 r:2 A3:2 G#3:2 G3:2 | Bb3:2 r:4 Bb3:2 r:2 F3:2 G3:2 Bb3:2 | A3:2 r:4 A3:2 r:2 E3:2 G3:2 C#3:2'
G['33_champeta_evil'] = dict(S=16, Q=4, bpm=106, ch='Dm Dm Bb A7 Dm Dm Bb A7', intro=2, slot='Dm', bas=('sbas', 28, [(0, 0, 2), (3, 0, 2), (6, 0, 2), (10, 7, 1), (12, 0, 3)], 1.1),
  dr=dict(kick='X..X..X.X..X..X.', snare='......X.....X...', hat='x-x-x-x-x-x-x-x-', cong='..x..xX...x..xX.', tumba='X.......X.x.....', cow='X...x...X...x...'),
  delen=[[('req', _a, .7, M, 0)], [('req', _a, .7, M, 0), ('tromb', _b, .7, B, 0)], [('req', _a, .7, DU, 0), ('tromb', _b, .7, B, 0), ('organ', 'D5:16 | F5:16 | D5:16 | C#5:16', .22, B, 0)]], db=1)
_a = 'r:4 D5:2 D5:1 B4:3 D5:2 E5:4 | D5:3 B4:3 G4:4 r:6 | r:4 C5:2 C5:1 A4:3 C5:2 D5:4 | C5:3 A4:3 F#4:4 r:6 | r:4 D5:2 E5:1 G5:3 E5:2 D5:4 | B4:3 D5:3 E5:4 r:6 | r:4 C5:2 B4:1 A4:3 G4:2 E4:4 | F#4:3 A4:3 D5:4 r:6'
_b = 'r:16 | r:10 D5:1 E5:1 G5:2 E5:2 | r:16 | r:10 A4:1 C5:1 D5:2 C5:2'
G['34_sambarock'] = dict(S=16, Q=4, bpm=118, ch='G Em7 Am7 D7 G Em7 Am7 D7', intro=4, slot='G', bas=('bass', 28, [(0, 0, 3), (3, 7, 1), (4, 7, 3), (7, 0, 1), (8, 0, 3), (11, 7, 1), (12, 7, 3), (15, 0, 1)], .9),
  dr=dict(surdo='-...X...-...X..x', shk='X-xXX-xXX-xXX-xX', tamb='x.x.xx.x.x.xx.x.', ago='X..X......X.....', agoL='.....X..X....X..', cuica=['..........x.....', '....x.........x.'], tambourine='-xX--xX--xX--xX-'),
  comp=[('solo', 55, 'X.xX.xX.X.xX.xXx', .7, .55), ('steel', 60, 'X.-X.-X.X.-X.-X-', .5, .18)], delen=[[('tromb', _a, .55, M, 0)], [('tromb', _a, .55, DU, 0), ('solo', _b, .6, B, 0)]], db=-2)


# === Ronde 4 (25 dec): bachata en sertanejo opnieuw, "herken ik totaal niet" (Jordi) ===
def req(*bars):
    """Requinto: acht achtsten per maat, laag-midden-hoog-laag-midden-hoog-laag-hoog (Bachata Breakdown)."""
    return ' | '.join(b if ':' in b else '{0}:2 {1}:2 {2}:2 {0}:2 {1}:2 {2}:2 {0}:2 {3}:2'.format(*b.split()) for b in bars)


_arp = req('A4 C5 E5 A5', 'C5 E5 A5 E5', 'A4 D5 F5 A5', 'D5 F5 A5 F5', 'G#4 D5 E5 G#5', 'B4 E5 G#5 E5', 'A4 C5 E5 A5', 'E5:1 F5:1 E5:1 D5:1 C5:2 B4:2 A4:4 r:2 E5:2')
_zang = 'E5:4 r:2 E5:2 E5:2 F5:2 E5:4 | C5:2 D5:2 E5:8 r:4 | F5:4 r:2 F5:2 F5:2 G5:2 F5:4 | D5:2 E5:2 F5:8 r:4 | G#5:4 r:2 G#5:2 G#5:2 A5:2 B5:4 | G#5:2 F5:2 E5:8 r:4 | A5:4 G5:2 E5:4 D5:2 C5:4 | A4:8 r:8'
_mam = 'A5:2 A5:1 A5:1 r:2 G5:2 A5:2 E5:2 C5:2 E5:2 | A5:2 A5:1 A5:1 r:2 G5:2 E5:1 D5:1 C5:2 A4:4 | A5:2 A5:1 A5:1 r:2 G5:2 A5:2 F5:2 D5:2 F5:2 | A5:2 A5:1 A5:1 r:2 G5:2 F5:1 E5:1 D5:2 A4:4 | G#5:2 G#5:1 G#5:1 r:2 F5:2 G#5:2 E5:2 D5:2 E5:2 | B5:2 B5:1 B5:1 r:2 A5:2 G#5:1 F5:1 E5:2 B4:4 | C6:2 B5:2 A5:2 G5:2 E5:2 D5:2 C5:2 B4:2 | A4:2 r:2 A5:4 r:8'
_d, _m, _q = 10, 8, 8                                   # maten: intro 2 + derecho 8 | majao 8 | mambo 8
G['35_bachata3'] = dict(S=16, Q=4, bpm=128, ch='Am Am Dm Dm E7 E7 Am Am', intro=2, slot='Am', bas=('bass', 28, [(0, 0, 7), (8, 7, 4), (12, 0, 4)], 1.1),
  dr=dict(gui=['X.x.X.x.X.x.X.x.'] * _d + ['X...X...X...X...'] * _m + ['X.....X.X.....X.'] * _q, boH=['X.x.x.x.X.x.....'] * _d + ['X...x...X.......'] * _m + ['X.x.xxx.X.x.x.xx'] * _q,
          boL=['............X.x.'] * _d + ['............X...'] * _m + ['............X...'] * _q),
  comp=[('nylon', 55, 'X.x.x.x.X.x.X.x.', 1.6, .24)],
  delen=[[('req', _arp, .8, M, 0)], [('req', _zang, .9, DU, 0), ('req', _arp, .35, B, 0)], [('req', _mam, .8, DU, 0)]], db=3)
_h = 'B4:2 D5:2 D5:1 D5:2 E5:1 D5:2 B4:2 A4:2 B4:2 | A4:2 D5:2 D5:1 D5:2 E5:1 D5:4 r:2 F#5:2 | G5:2 G5:2 G5:1 F#5:2 E5:1 G5:2 E5:2 D5:2 B4:2 | E5:2 E5:2 E5:1 D5:2 C5:1 E5:4 r:2 D5:2'
_v = 'r:4 B4:2 B4:2 A4:2 B4:2 D5:4 | A4:4 r:12 | r:4 G4:2 G4:2 F#4:2 G4:2 B4:4 | C5:4 r:12'
_f = 'r:16 | r:4 D5:1 E5:1 F#5:1 A5:1 F#5:1 E5:1 D5:2 A4:4 | r:16 | r:4 E5:1 G5:1 C6:1 G5:1 E5:1 G5:1 E5:2 C5:4'
G['36_sertanejo3'] = dict(S=16, Q=4, bpm=96, ch='G D Em C G D Em C', intro=1, slot='G', bas=('bass', 28, [(0, 0, 3), (4, 0, 3), (8, 0, 3), (11, 0, 1), (12, 0, 3)], 1.2),
  dr=dict(kick=['X...X...X...X...'] * 9 + ['X.......X.......'] * 8 + ['X...X...X...X...'] * 8, clap=['....X..X....X..X'] * 9 + ['....x.......x...'] * 8 + ['....X..X....X..X'] * 8,
          hat='x.X.x.X.x.X.x.X.', shk='x-xxx-xxx-xxx-xx'),
  comp=[('nylon', 55, '..X...X...X...X.', 1.2, .4)],
  delen=[[('accv', _h, .8, DU, 0), ('acc', _h, .5, B, 0), ('accv', _h, .3, B, 12)], [('solo', _v, .8, M, 0), ('accv', _f, .55, B, 0)], [('accv', _h, .8, DU, 0), ('acc', _h, .5, B, 0), ('accv', _h, .35, B, 12)]], db=3)
