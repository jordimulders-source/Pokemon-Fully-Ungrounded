"""Overworlds ronde 2: strengere maat voor wie te lang werd (Jordi: alien, sombrero, rugzak, hawaii). Uit de map protagonist: python3 ow/maak_r2.py"""
import re
s=open('ow/PROMPTS.md').read(); R='# Overworldprompts ronde 2 (23 dec)\nZelfde bijlagen als ronde 1. Lengte in rijen vastgelegd: Brendan hoofd 13 + lijf 8, May 12 + 8; ronde 1 had lijven van 10 tot 12. Nog niet getest.\n'
for t,wat,h,ogen in (('Man met de sombrero','hat and head',13,1),('Man met het vissershoedje','hat and head',13,1),('Vrouw met de rugzak','hair and head',12,1),('Alien','head',12,0)):
    b=re.search(r'## '+t+r'\n(.*?)```\n(.*?)\n```',s,re.S); p=b[2]; n=h+8
    a=p.index('The empty space above'); e=p.index('Standing still.')
    p=p[:a]+f'Standing still.\n\nSIZE, the most important rule: the figure is exactly {n} pixels tall, like the person in image 2. {wat.capitalize()} together: the top {h} pixel rows. Everything below the chin (body, legs and shoes together): only 8 pixel rows, short and compact. The body is much shorter than the head. The {wat.split()[0]} takes the same place as the hat and hair in image 2; it does not go on top of it. Nothing is wider than the box.'+p[e+15:]
    if ogen: p=re.sub(r'Each eye is the same few dark pixels as in image 2\.','Each eye is only a vertical dark line, 1 pixel wide and 2 pixels high, at the same place as in image 2: no white, no eyebrows, no eyelashes.',p)
    p=p.replace('a taller or bigger figure than in image 2, longer legs,','a figure taller than in image 2, a long body, long legs,')
    if t=='Alien':
        p=p.replace('Head together:','The whole head:').replace('on a thin cream neck','resting directly on the shoulders').replace('Every pixel is a clear square as large as in image 2.','Every pixel is a clear square as large as in image 2: each box is a grid of only 16 by 32 squares, never half squares. The head is a circle of 12 by 12 of these squares.')
    R+=f'\n## {t}\n{b[1]}```\n{p}\n```\n'
open('ow/PROMPTS_R2.md','w').write(R)
