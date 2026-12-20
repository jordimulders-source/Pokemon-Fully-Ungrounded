# Rugprompt opnieuw met een vaste kopgrootte t.o.v. de front (Jordi 20 dec: "het gaat dan ook om grootte van het hoofd"; maatstaf echte Gen 3-ruggen).
# python3 nieuwe_zoom.py batch_NN "Kop van de sectie" factor groter|kleiner "-" "reden"
# Geen Gen 3-sprite als voorbeeld noemen: Gemini krijgt alleen de front (Jordi 20 dec: "de enige bron die we aanleveren is de front sprite, dus daar kan gemini niks mee").
import sys, re
b, kop, f, richting, ref, reden = sys.argv[1:7]
p = b + '/PROMPTS.md'; s = open(p).read()
i = s.index('## ' + kop); j = s.index('### Rug\n```', i); k = s.index('```', j + 12) + 3
old = s[j:k]; new = old
new = re.sub(r'The camera is CLOSE:.*?\n', "The camera is close and the creature is big, but the WHOLE width of the creature fits inside the image: every part on the left and on the right side is completely visible, with a small white margin between its outermost points and the left and right edges of the image. Nothing is cut off at the left, right or top. Only the bottom is cut off: the bottom edge of the image cuts through the lower body.\n", new, count=1)
if richting == 'groter':
    size = f"SIZE (the most important part, it went wrong before): draw the creature BIGGER in the image than in my image. Compared with the size of the whole image, its head is about {f} times as wide and {f} times as tall as the head in my image. To make room, the bottom edge of the image cuts off more of the lower body; the left, right and top still fit inside the image."
    avoid = 'a creature that is as small as in my image or smaller; '
else:
    size = f"SIZE (the most important part, it went wrong before): do NOT zoom in too far. Compared with the size of the whole image, its head is about {f} times as wide and {f} times as tall as the head in my image, not bigger. There is a little white space above the head."
    avoid = 'a huge head that fills most of the image; '
anker = next(a for a in ('\n\nBody plan', '\n\nPERSPECTIVE', '\n\nKeep my creature') if a in new)
new = new.replace(anker, '\n\n' + size + anker, 1)
new = new.replace('AVOID: ', 'AVOID: ' + avoid, 1)
if 'anything cut off by the left' not in new: new = new.replace('AVOID: ', 'AVOID: anything cut off by the left, right or top edge of the image; ', 1)
assert new.count('SIZE (') == 1
s = s[:j] + new + '\n\nNieuwe prompt (' + reden + ').\n\n' + old.replace('### Rug', '### Rug (oud: grootte)', 1) + s[k:]
open(p, 'w').write(s); print('ok', kop)
