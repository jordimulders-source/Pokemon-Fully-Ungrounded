"""Bouwstenen voor eigen kreten (synthese, geen opnames; zie docs/concept/KRETEN.md).
Alles werkt op 44.100 Hz in floats; naar_gba.maak() zet het daarna om naar het kreetformaat.
Een kreet = som van lagen; elke laag = oscillator of ruis * envelope, eventueel door een filter."""
import numpy as np

SR = 44100


def t(dur):
    return np.arange(int(dur * SR)) / SR


def lijn(punten, dur):
    """Verloop door (tijd_fractie, waarde)-punten, bijv. toonhoogte of volume."""
    x = np.linspace(0, 1, int(dur * SR))
    p = np.array(punten, float)
    return np.interp(x, p[:, 0], p[:, 1])


def fase(freq):
    return 2 * np.pi * np.cumsum(freq) / SR


def osc(freq, vorm='square', duty=0.5):
    ph = (np.cumsum(freq) / SR) % 1.0
    if vorm == 'sine':
        return np.sin(2 * np.pi * ph)
    if vorm == 'square':
        return np.where(ph < duty, 1.0, -1.0)
    if vorm == 'saw':
        return 2 * ph - 1
    if vorm == 'tri':
        return 4 * np.abs(ph - 0.5) - 1
    raise ValueError(vorm)


def vibrato(freq, rate=6.0, diepte=0.03):
    n = len(freq)
    return freq * (1 + diepte * np.sin(2 * np.pi * rate * np.arange(n) / SR))


def fm(freq, ratio=2.0, index=2.0):
    """Klokachtig/metalig: draaggolf gemoduleerd door ratio*freq."""
    mod = np.sin(fase(freq * ratio)) * index
    return np.sin(fase(freq) + mod)


def ruis_gb(n, freq=4000.0, kort=False, seed=1):
    """Game Boy-achtige LFSR-ruis (kort=True: 7-bit, tonaal/metalig). freq mag een array zijn."""
    reg = 0x7FFF
    out = np.empty(n)
    f = np.broadcast_to(np.asarray(freq, float), (n,))
    acc = 0.0
    bit = 1.0
    for i in range(n):
        acc += f[i] / SR
        while acc >= 1.0:
            acc -= 1.0
            b = (reg ^ (reg >> 1)) & 1
            reg = (reg >> 1) | (b << 14)
            if kort:
                reg = (reg & ~0x40) | (b << 6)
            bit = 1.0 if reg & 1 else -1.0
        out[i] = bit
    return out


def ruis(n, seed=1):
    return np.random.default_rng(seed).uniform(-1, 1, n)


def bandpass(x, f, q=5.0):
    """Biquad-bandfilter (formant/resonantie); f mag een array zijn (glijdend)."""
    n = len(x)
    f = np.broadcast_to(np.asarray(f, float), (n,))
    y = np.zeros(n)
    x1 = x2 = y1 = y2 = 0.0
    for i in range(n):
        w = 2 * np.pi * min(f[i], SR * 0.45) / SR
        al = np.sin(w) / (2 * q)
        a0 = 1 + al
        b0, b2 = al / a0, -al / a0
        a1, a2 = -2 * np.cos(w) / a0, (1 - al) / a0
        yi = b0 * x[i] + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, x[i], y1, yi
        y[i] = yi
    return y


def lowpass(x, f):
    """Eenpolig laagdoorlaat (dempt scherpte); f mag een array zijn."""
    n = len(x)
    f = np.broadcast_to(np.asarray(f, float), (n,))
    a = 1 - np.exp(-2 * np.pi * f / SR)
    y = np.empty(n)
    s = 0.0
    for i in range(n):
        s += a[i] * (x[i] - s)
        y[i] = s
    return y


def formanten(bron, f1, f2, f3=None, q=6.0):
    """Klinkerachtige kleur ('aa', 'ie', 'oe') door 2-3 resonanties op een bron."""
    y = bandpass(bron, f1, q) + 0.7 * bandpass(bron, f2, q)
    if f3 is not None:
        y += 0.4 * bandpass(bron, f3, q)
    return y


def adsr(dur, a=0.01, d=0.05, s=0.7, r=0.1):
    n = int(dur * SR)
    env = np.full(n, s)
    na, nd, nr = min(int(a * SR), n), int(d * SR), min(int(r * SR), n)
    env[:na] = np.linspace(0, 1, na)
    env[na:na + nd] = np.linspace(1, s, len(env[na:na + nd]))
    env[n - nr:] *= np.linspace(1, 0, nr)
    return env


def plak(*delen, stil=0.0):
    """Lettergrepen achter elkaar, met optionele stilte ertussen."""
    gap = np.zeros(int(stil * SR))
    out = []
    for i, d in enumerate(delen):
        if i:
            out.append(gap)
        out.append(d)
    return np.concatenate(out)


def mix(*lagen):
    n = max(len(l) for l in lagen)
    y = np.zeros(n)
    for l in lagen:
        y[:len(l)] += l
    return y


def bitcrush(x, stappen=32):
    return np.round(x * stappen) / stappen


def norm(x):
    return x / (np.abs(x).max() + 1e-9)


# ---------- Ronde 4 (18 dec): bouwstenen voor vollere kreten ----------
def comb(x, D, g):
    """y[n] = x[n] + g*y[n-D], per blok van D samples (snel)."""
    y = x.copy()
    for s in range(D, len(y), D):
        e = min(s + D, len(y))
        y[s:e] += g * y[s - D:e - D]
    return y


def allpass(x, D, g):
    y = np.zeros_like(x)
    xb = np.concatenate([np.zeros(D), x])
    for s in range(0, len(x), D):
        e = min(s + D, len(x))
        yprev = np.concatenate([np.zeros(D), y])[s:e]
        y[s:e] = -g * x[s:e] + xb[s:e] + g * yprev
    return y


def galm(x, mix=0.25, lang=1.0, staart=0.6):
    """Eenvoudige Schroeder-galm (4 combs + 2 allpass); staart in seconden erbij."""
    x = np.concatenate([x, np.zeros(int(staart * SR))])
    combs = [1557, 1617, 1491, 1422]
    w = sum(comb(x, d, 0.80 * lang) for d in combs) / 4
    for d in (225, 556):
        w = allpass(w, d, 0.5)
    w = lowpass(w, 4500)
    return x * (1 - mix) + w * mix * 2.2


def supersaw(f, n=7, cents=18, seed=1):
    """n licht ontstemde zaagtanden: vol, breed."""
    rng = np.random.default_rng(seed)
    y = np.zeros(len(f))
    for i in range(n):
        c = (i - (n - 1) / 2) / ((n - 1) / 2) * cents
        ph0 = rng.uniform(0, 1)
        ph = (np.cumsum(f * 2 ** (c / 1200)) / SR + ph0) % 1.0
        y += 2 * ph - 1
    return y / n


def glans(f, dur, sterkte=1.0, seed=3):
    """Glimmende laag: niet-harmonische klokboventonen die fonkelen (eigen trillingssnelheid per toon)."""
    rng = np.random.default_rng(seed)
    n = len(f)
    tt = np.arange(n) / SR
    y = np.zeros(n)
    for ratio in (2.76, 3.0, 4.07, 5.40, 6.27, 8.93):
        for _ in range(2):
            fr = f * ratio * (1 + rng.uniform(-0.006, 0.006))
            fr = np.minimum(fr, 6200)
            twinkle = 0.5 + 0.5 * np.sin(2 * np.pi * rng.uniform(5, 13) * tt + rng.uniform(0, 6.3))
            y += np.sin(fase(fr)) * twinkle ** 2 * rng.uniform(0.3, 1.0) / ratio
    return y * sterkte


# ---------- Ronde 5 (18 dec): wat de legendary-kreten meer doen (spectrogrammen, KRETEN.md) ----------
def freqshift(x, shift):
    """Verschuif alle frequenties met een vast aantal Hz (niet een verhouding): boventonen worden
    niet-harmonisch en schuiven als schuine strepen (Solgaleo). shift mag een array zijn."""
    n = len(x)
    X = np.fft.fft(x)
    h = np.zeros(n)
    h[0] = 1
    h[1:(n + 1) // 2] = 2
    if n % 2 == 0:
        h[n // 2] = 1
    a = np.fft.ifft(X * h)
    sh = np.broadcast_to(np.asarray(shift, float), (n,))
    return np.real(a * np.exp(1j * 2 * np.pi * np.cumsum(sh) / SR))


def ruisbed(n, banden, env, seed=1, q=1.5):
    """Breedbandige ruislaag die door (glijdende) banden gekleurd wordt: de 'lucht' onder Yveltal/Lunala/Eternatus."""
    r = ruis(n, seed)
    y = sum(bandpass(r, b, q) for b in banden)
    return y * env


def korrels(n, dicht=120, lo=900, hi=5500, lengte=0.025, seed=1):
    """Dichte korrels van korte toontjes (granulaire textuur, Eternatus/Lunala)."""
    rng = np.random.default_rng(seed)
    y = np.zeros(n)
    d = int(lengte * SR)
    w = np.hanning(d)
    for _ in range(int(dicht * n / SR)):
        i = rng.integers(0, max(1, n - d))
        f = rng.uniform(lo, hi)
        y[i:i + d] += np.sin(2 * np.pi * f * np.arange(d) / SR + rng.uniform(0, 6.3)) * w * rng.uniform(0.2, 1)
    return y


# ---------- Ronde 6 (18 dec): Lunala-aanpak, dicht tonenpakket ----------
def ensemble(f, n=24, cents=22, harm_root=None, inzwiep=0.2, seed=1, vorm='saw', t_start=0.0):
    """n stemmen, elk licht ontstemd, die elk vanaf een lagere toon in hun eigen tempo naar binnen zwiepen
    (de gebogen strepen aan het begin van Lunala). f = verloop (Hz) van het pakket."""
    rng = np.random.default_rng(seed)
    N = len(f)
    tt = np.arange(N) / SR
    y = np.zeros(N)
    for i in range(n):
        c = rng.uniform(-cents, cents)
        t0 = rng.uniform(0.05, inzwiep) if inzwiep else 1e-3
        start = rng.uniform(0.3, 0.7)
        tr = np.maximum(tt - t_start, 0)  # zwiep pas vanaf t_start (bijv. de inzet van een lettergreep)
        glij = np.where(tr < t0, start + (1 - start) * (tr / t0) ** rng.uniform(0.5, 1.5), 1.0)
        fi = f * 2 ** (c / 1200) * glij
        ph = (np.cumsum(fi) / SR + rng.uniform(0, 1)) % 1.0
        y += (2 * ph - 1) if vorm == 'saw' else np.where(ph < 0.5, 1.0, -1.0)
    return y / np.sqrt(n)


def banden_boost(x, banden, q=2.5, sterkte=1.0):
    """Heldere banden erbij (zoals Lunala rond 2-3 kHz en 4-5 kHz); banden = lijst van Hz of arrays."""
    return x + sterkte * sum(bandpass(x, b, q) for b in banden)
