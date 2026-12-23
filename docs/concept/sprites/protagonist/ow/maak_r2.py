"""Overworlds ronde 2: strengere maat voor wie te lang werd (Jordi: alien, sombrero, rugzak, hawaii). Uit de map protagonist: python3 ow/maak_r2.py"""
import re, numpy as np
from PIL import Image, ImageDraw
# beeld 2 = een officieel personage met al bijna dezelfde hoed/haarvorm en een lijf van 8 rijen
VB={'Man met de sombrero':'bug_catcher','Man met het vissershoedje':'bug_catcher_frlg','Vrouw met de rugzak':'mom','Alien':'boy_3','Vrouw met de vlechten':'lass','Vrouw met de baret':'rocket_f'}
for n in VB.values():
    i=Image.open(f'../../../../graphics/object_events/pics/people/{n}.png'); a=np.array(i)[:32,:48]; q=np.array((i.getpalette()+[0]*48)[:48]).reshape(-1,3); q[0]=255; r=q[a].astype('uint8'); W=Image.new('RGB',(1344,864),'white'); d=ImageDraw.Draw(W)
    for k in range(3): x=48+k*432; W.paste(Image.fromarray(r[:,k*16:k*16+16]).resize((384,768),0),(x,48)); d.rectangle((x-4,44,x+387,819),outline=(200,200,200),width=3)
    W.save(f'ow/voorbeeld_{n}.png')
s=open('ow/PROMPTS.md').read(); R='# Overworldprompts ronde 2 (23 dec)\nBeeld 2 is per personage een officiele sprite die er al op lijkt (`voorbeeld_*.png`), want de bouw komt uit beeld 2 en de maat in woorden werd in ronde 1 bij vier van de negen genegeerd. Lijf overal 8 rijen; ronde 1 had lijven van 10 tot 12. Nog niet getest.\n'
for t,wat,h,ogen in (('Man met de sombrero','hat and head',12,1),('Man met het vissershoedje','hat and head',11,1),('Vrouw met de rugzak','hair and head',12,1),('Alien','head',11,0),('Vrouw met de vlechten','hair and head',12,1),('Vrouw met de baret','hat and head',12,1)):
    b=re.search(r'## '+t+r'\n(.*?)```\n(.*?)\n```',s,re.S); p=b[2]; n=h+8
    a=p.index('The empty space above'); e=p.index('Standing still.')
    p=p[:a]+f'Standing still.\n\nSIZE, the most important rule: the figure is exactly {n} pixels tall, like the person in image 2. {wat.capitalize()} together: the top {h} pixel rows. Everything below the chin (body, legs and shoes together): only 8 pixel rows, short and compact. The body is much shorter than the head. The {wat.split()[0]} takes the same place as the hat and hair in image 2; it does not go on top of it. Nothing is wider than the box.'+p[e+15:]
    p=p.replace('\n\nREPLACE:','\n\nFEET: exactly the outline of the feet and lower legs in image 2. In the front and back view the shoes are not wider than the legs directly above them: no single pixel sticking out on the outer side of a shoe.\n\nPERSPECTIVE AND SHADING: seen slightly from above, like image 2. Every material keeps the light and dark shades of image 2, in the colors of image 1: hat or hair, skin, clothes and shoes each have at least 2 shades. The dark line under the hat or hair stays.\n\nREPLACE:',1)
    if ogen: p=re.sub(r'Each eye is the same few dark pixels as in image 2\.','Each eye is only a vertical dark line, 1 pixel wide and 2 pixels high, at the same place as in image 2: no white, no eyebrows, no eyelashes.',p)
    p=p.replace('a taller or bigger figure than in image 2, longer legs,','a figure taller than in image 2, a long body, long legs,')
    if t=='Alien':
        p=p.replace('Head together:','The whole head:').replace('on a thin cream neck','resting directly on the shoulders').replace('Every pixel is a clear square as large as in image 2.','Every pixel is a clear square as large as in image 2: each box is a grid of only 16 by 32 squares, never half squares. The head is a circle of 12 wide and 11 high in these squares.')
    if t=='Vrouw met de baret': p=p.replace('high dark brown boots.','dark brown boots. Skirt, tights and boots together are only 4 pixel rows: the legs stay as short as in image 2.')
    kop=re.sub(r'r3/bijlage_ow_\w+','ow/voorbeeld_'+VB[t],b[1]); R+=f'\n## {t}\n{kop}```\n{p}\n```\n'
open('ow/PROMPTS_R2.md','w').write(R)
