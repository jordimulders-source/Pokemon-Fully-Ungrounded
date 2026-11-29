"""Route H (kijkhoek van bovenaf): maakt de Gemini-prompts per gesprek uit de fiches. Regels en blokken: HOEK_REGELS.md.
python3 docs/concept/sprites/icoon_pijplijn/hoek_prompt.py            -> prompts/GESPREK_<n>.md voor alle gesprekken
python3 docs/concept/sprites/icoon_pijplijn/hoek_prompt.py 3          -> alleen gesprek 3
Leest hoek_fiches.json (per soort: blok, kruin, rug, staart, blok_tekst, deel, attributen, gezicht, houding, draai, model)
en WACHTRIJ.md (gesprek, front). Maakt per soort <soortmap>/icoon/gemini/front_8x.png (wit, 8x)."""
import os, re, sys, json
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(H) + '/'

STIJL = ("Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), "
         "on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. "
         "Plain white background, no ground, no shadow, no effects, no text.")
HOUDING = {  # standaardzin per blok (test H, H2, H3)
    'liggend': "It stands; it does not lie down or curl up.",
    'rechtop': "It stands upright; it does not lie down or curl up.",
    'viervoeter': "It stands on four legs; it does not lie down.",
    'slang': "It rises up from its coils; it does not lie flat.",
    'voorwerp': "It floats in the air; it does not tilt over or roll.",
    'zwevend': "It floats in the air; it does not curl up into a ball.",
}

def zo_dat(f):
    """Het 'so that'-deel: blok_tekst wint; anders het bouwblok met de velden van de fiche."""
    if f.get('blok_tekst'):
        return f['blok_tekst']
    b = f['blok']; kruin = (', ' + f['kruin']) if f.get('kruin') else ''
    rug = (', ' + f['rug']) if f.get('rug') else ''
    top = 'we look down on the top of its head' + kruin
    if b in ('liggend', 'zwevend'):
        st = (f['staart'] + '; ') if f.get('staart') else ''
        return (f"{top}; we see its whole back from neck to tail{rug}; its belly is only a thin strip along the bottom; "
                f"its head sits at the front end of its body, hardly higher than its back, with no neck showing; "
                f"{st}its legs look shorter in perspective")
    if b == 'rechtop':
        return (f"{top}; we see the top of its shoulders and part of its back on the far side{rug}; its head sits directly on its body, "
                f"with no neck showing; its body looks shorter" + ("" if f.get('geen_voeten') else "; its legs are hidden under its belly, so only its feet show"))
    if b == 'viervoeter':
        return (f"{top}; we see the top of its back from its shoulders to its tail{rug}; its belly is only a thin strip along the bottom; "
                f"its head sits at the front end of its body, a little higher than its back, with its neck hidden behind its head; "
                f"its legs look shorter in perspective, with its feet close under its body")
    if b == 'slang':
        return (f"we look down on the top of its head{kruin}; we see the top of its coils and part of its back on the far side{rug}; "
                f"its head sits just above its coils, with only a short neck showing")
    raise SystemExit(f"{f['soort']}: blok '{b}' heeft blok_tekst nodig")

def prompt(f):
    if f['blok'] == 'rond':   # Cuyby-recept (route G+ rond), geen kijkhoekstap
        return ("This is a Pokémon battle sprite of my creature. Draw the same creature again as a small party-icon figure, slightly turned "
                "toward the left the way round Pokémon like Jigglypuff and Marill are shown: the outline stays exactly as round as in my image, "
                "only the face turns a little to the left. Nothing sticks out at the sides and it does not become taller, wider or more square. "
                f"Keep exactly the same design and colors, including {f['attributen']}, and {f['gezicht']}, which stay{'' if f.get('mv') else 's'} visible. "
                "The eyes must be clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.\n\n" + STIJL)
    deel = (f" One pose change: {f['deel']}. Nothing else about the pose changes." if f.get('deel') else " Nothing about the pose changes.")
    kijk = ("Turned to a three-quarter view facing left (in my image it faces the viewer)." if f.get('draai')
            else "Three-quarter view facing right, as in my image." if f.get('rechts') else "Three-quarter view facing left, as in my image.")
    attr = f"including {f['attributen']}, and " if f.get('attributen') else "including "
    hd = f.get('houding') or HOUDING.get(f['blok'], HOUDING['liggend'])
    oog = "The eye stays clearly visible" if f.get('een_oog') else "The eyes stay clearly visible"
    oogzin = f.get('ogen', f"{oog}, with the same eye style as in my image.")   # eigen oogzin (dichte ogen, geen ogen: "")
    return (f"This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: {zo_dat(f)}.{deel} "
            f"{kijk} Keep exactly the same design and colors, {attr}{f['gezicht']}, which stay{'' if f.get('mv') else 's'} visible. {hd} "
            f"{oogzin} Do not add anything new and do not redesign it.\n\n" + STIJL)

def front8(pad):
    im = Image.open(SP + pad); a = np.array(im.convert('RGB'))
    if im.mode == 'P': a[np.array(im) == im.info.get('transparency', 0)] = 255
    elif im.mode == 'RGBA': a[np.array(im)[..., 3] == 0] = 255
    d = SP + (pad.split('/af/')[0] if '/af/' in pad else os.path.dirname(pad)) + '/icoon/gemini/'
    os.makedirs(d, exist_ok=True); uit = d + 'front_8x.png'
    if not os.path.exists(uit): Image.fromarray(a[:64, :64]).resize((512, 512), 0).save(uit)
    return uit[len(SP):]

rijen = [r.split('|') for r in open(H + '/WACHTRIJ.md') if r.startswith('| ') and '`' in r]
W = {r[4].strip(): (r[1].strip(), r[5].strip().strip('`'), r[11].strip()) for r in rijen}
F = json.load(open(H + '/hoek_fiches.json'))
want = sys.argv[1] if len(sys.argv) > 1 else None
os.makedirs(H + '/prompts', exist_ok=True)
per = {}
for f in F:
    g, pad, status = W.get(f['soort'], ('?', f.get('front', ''), '?'))
    if status == 'af': continue
    per.setdefault(g, []).append((f, pad))
for g, lijst in sorted(per.items(), key=lambda x: int(x[0]) if x[0].isdigit() else 999):
    if want and g != want: continue
    L = [f"# Gesprek {g}: kijkhoekprompts (route H) — gegenereerd door `icoon_pijplijn/hoek_prompt.py`",
         "Per soort: nieuw Gemini-gesprek, één bijlage (`front_8x.png`), 2 pogingen. Claude keurt op de checklist (HOEK_REGELS.md §4); "
         "lukt het niet, dan hooguit één tweede prompt, daarna de beste poging nemen.", ""]
    for f, pad in lijst:
        L.append(f"## {f['soort']} ({f['blok']})")
        if f.get('model'):
            L += [f"Model al vastgelegd: `{f['model']}`. Geen prompt nodig.", ""]; continue
        L += [f"Bijlage: `{front8(pad)}` · resultaten: `h_a.png`, `h_b.png` in dezelfde map." + (f" Let op: {f['notitie']}" if f.get('notitie') else ''),
              "```", prompt(f), "```", ""]
    open(H + f'/prompts/GESPREK_{g}.md', 'w').write('\n'.join(L))
    print('gesprek', g, len(lijst), 'soorten')
