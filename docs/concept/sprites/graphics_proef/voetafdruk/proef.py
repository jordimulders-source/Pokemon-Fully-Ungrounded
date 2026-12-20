#!/usr/bin/env python3
"""Proef voetafdrukken (20 dec): per soort een bestaande afdruk (hergebruik) naast een eigen 16x16."""
import os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)) + '/'
R = os.path.abspath(H + '../../../../..') + '/'
EIGEN = {
 'Palpaca (twee tenen met zachte kussens)': [
  '................','................','................','....##....##....','...####..####...',
  '...####..####...','...####..####...','...####..####...','....###..###....','....###..###....',
  '....##....##....','................','................','................','................','................'],
 'Bandolingo (kleine poot, vijf tenen)': [
  '................','................','................','....#.#..#.#....','...##.##.##.##..',
  '....#..#..#.#...','................','.....######.....','....########....','....########....',
  '....###..###....','.....#....#.....','................','................','................','................'],
 'Kiskiddo (vogelpoot, drie tenen voor, één achter)': [
  '................','....#.....#.....','....#.....#.....','.....#.#.#......','.....#.#.#......',
  '......###.......','.......#........','.......#........','.......#........','.......#........',
  '.......#........','.......#........','......#.........','.....#..........','................','................'],
 'Zapacha (lange achterpoot, drie tenen)': [
  '................','.....#.#.#......','.....#.#.#......','.....#.#.#......','.....#####......',
  '.....#####......','.....#####......','.....#####......','.....#####......','......####......',
  '......####......','......###.......','......###.......','.......#........','................','................'],
 'Chiselcub (jaguarpoot van steen, barst in het kussen)': [
  '................','................','...##.##.##.##..','...##.##.##.##..','................',
  '.....#######....','....#########...','....####.####...','....###.#####...','....####.####...',
  '.....###.###....','......#...#.....','................','................','................','................'],
}
HERGEBRUIK = ['tauros', 'zigzagoon', 'pidgey', 'raticate', 'skitty']

def afdruk(rij=None, pad=None):
    im = Image.new('1', (16, 16), 1)
    if pad:
        s = Image.open(pad); px = s.load()
        im.putdata([0 if px[x, y] else 1 for y in range(16) for x in range(16)])
    else:
        im.putdata([0 if c == '#' else 1 for r in rij for c in r])
    return im

def main(S=10):
    F = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    fb = ImageFont.truetype(F.replace('.ttf', '-Bold.ttf'), 18); f = ImageFont.truetype(F, 15)
    W, rh = 900, 16 * S + 70
    img = Image.new('RGB', (W, 70 + len(EIGEN) * rh), (246, 242, 233)); d = ImageDraw.Draw(img)
    d.text((20, 18), 'Voetafdrukken: bestaande hergebruikt  |  eigen 16x16  (pokédex-maat 1x rechts)', font=fb, fill=(50, 40, 35))
    for k, ((naam, rij), mon) in enumerate(zip(EIGEN.items(), HERGEBRUIK)):
        y = 70 + k * rh
        d.text((20, y), naam, font=fb, fill=(90, 60, 40))
        for j, im in enumerate([afdruk(pad=R + 'graphics/pokemon/%s/footprint.png' % mon), afdruk(rij)]):
            x = 20 + j * (16 * S + 60)
            big = im.convert('RGB').resize((16 * S, 16 * S), Image.NEAREST)
            img.paste(big, (x, y + 26)); d.rectangle((x, y + 26, x + 16 * S, y + 26 + 16 * S), outline=(180, 170, 150))
            d.text((x, y + 30 + 16 * S), 'hergebruik: %s' % mon.capitalize() if j == 0 else 'eigen', font=f, fill=(60, 60, 60))
            img.paste(im.convert('RGB').resize((32, 32), Image.NEAREST), (420 + j * 60, y + 80))
        afdruk(rij).save(H + 'eigen_%s.png' % naam.split()[0].lower())
    img.save(H + 'proef.png')

main()
