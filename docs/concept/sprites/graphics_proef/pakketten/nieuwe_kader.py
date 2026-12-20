# Rugprompt opnieuw met de hele breedte in beeld (Jordi 20 dec: links/rechts afkappen mag niet, onder maakt niet uit).
# python3 nieuwe_kader.py batch_NN "Kop van de sectie" "reden"   -> vervangt de Viewpoint-alinea, voegt een AVOID-punt toe, oude prompt blijft als "### Rug (oud ...)".
import sys, re
b, kop, reden = sys.argv[1:4]
p = b + '/PROMPTS.md'; s = open(p).read()
i = s.index('## ' + kop); j = s.index('### Rug\n```', i); k = s.index('```', j + 12) + 3
old = s[j:k]
assert 'fills the whole image from the left edge to the right edge' in old, 'oude kaderzin niet gevonden'
new = re.sub(r'The camera is CLOSE:.*?\n', "The camera is close and the creature is big, but the WHOLE width of the creature fits inside the image: every part on the left and on the right side is completely visible, with a small white margin between its outermost points and the left and right edges of the image. Nothing is cut off at the left, right or top. Only the bottom is cut off: the bottom edge of the image cuts through the lower body (framed like Dragonite's back sprite in Ruby/Sapphire/Emerald).\n", old, count=1)
new = new.replace('AVOID: ', 'AVOID: anything cut off by the left, right or top edge of the image; ', 1).replace('a small creature with empty space around it', 'a small creature with lots of empty space around it', 1)
s = s[:j] + new + '\n\nNieuwe prompt (' + reden + ').\n\n' + old.replace('### Rug', '### Rug (oud: links/rechts afgekapt)', 1) + s[k:]
open(p, 'w').write(s); print('ok', kop)
