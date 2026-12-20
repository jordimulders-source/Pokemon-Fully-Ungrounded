import re,json,os,glob,shutil
from PIL import Image
import sys
D=sys.argv[1].rstrip('/')+'/'  # uitvoermap; f/ wordt leeggemaakt. Gebruik: python3 maak_data.py <map> (vanuit de repo-root)
S='docs/concept/sprites/'
shutil.rmtree(D+'f',ignore_errors=True); os.makedirs(D+'f')
rows=[]
for l in open('docs/concept/NAMEN.md'):
    c=l.split('|')
    if len(c)<6 or '---' in l: continue
    m=re.search(r'`([^`]+af/[^`]+\.png)`',c[4])
    if m: rows.append((c[1].replace('"','').strip(),m.group(1)))
manual={'llamauler':'Llamauler','cholucha':'Cholucha','steenjaguar_welp':'Chiselcub','blobfish_pudding':'Blobble','tejuice':'Pitaleap','mate_kalebas':'Sipmate','satelliet_fase1':'Sputnot','ruimtestation':'Cosmodome','dikdik':'Hornlet','kudu':'Kudoro','glitch_fase2':'Errorlog','glitch_fase3':'Malhydra','guarana_fase1':'Guaraneye','sneeuwmonster_fase1':'Sloshie','sauna_yeti':'Yetitowel','hoatzin_fase1':'Stinkling','hoatzin_fase2':'Hoatoxin','zandloper_fase1':'Grainglass','zandloper_fase2':'Brainglass','zand_djinn':'Mainglass','terreurvogel_fase1':'Pecklith','terreurvogel_fase2':'Terroraxe','glyptodon_fase1':'Glyptot','glyptodon_fase2':'Glyptitan','sunflora_evo':'Sunova (Sunflora)','solrock_evo':'Solclipse (Solrock)','bloedmaan':'Lunacrim (Lunatone)','wingsuit_colugo':'Volugo (Emolga)','fruitvampier':'Batango (Emolga)','ledian_evo':'Ledinaut (Ledian)','silicobra_uyuni':'Silicobra (regional)','mrmime_bokser':'Mr. Mime (regional)','sneeuwmonster_fase2':'Saunowman','claydol_regional':'Claydol (regional)'}
byfolder={}
for n,p in rows:
    for part in p.split('/'): byfolder.setdefault(part.replace('.png',''),n)
fn={n:os.path.basename(p)[:-4] for n,p in rows}
d=[]
# Ruggen die al goedgekeurd zijn gaan uit de werkbank (Jordi, 18 dec)
# Palpaca, Cholucha, Coathief, Moonkey, Sunperor, Hexpress weer open (Jordi 20 dec: grootte/kop niet consistent, "alle te kleine opnieuw")
GOEDGEKEURD={'Llamauler','Bandolingo','Vigiloot','Nocticue',
  'Zapacha','Gumfish',
  'Grimer (regional)','Muk (regional)'}  # Grimer/Muk (regional): rug al in de ROM (graphics/pokemon/grimer|muk/hoenn/back.png, Jordi 20 dec); eerder af: viscacha/rug/af, graphics_proef/kandidaat (v0.0.946–950)
for b in sorted(glob.glob(S+'graphics_proef/pakketten/batch_*')):
    if not glob.glob(b+'/PROMPTS.md'): continue
    t=open(b+'/PROMPTS.md').read()
    for m in re.finditer(r'^## (.+?): bijlage `(.+?)`\n(.*?)(?=^## |\Z)',t,re.S|re.M):
        old,img,body=m.groups(); k=img.replace('_front_8x.png','')
        r=re.search(r'### Rug\n```\n(.*?)```',body,re.S)
        nm=manual.get(k) or next((n for n,f in fn.items() if f==k or f==k+'_regional'),None) or byfolder.get(k)
        assert nm,(k,old)
        if nm in GOEDGEKEURD: continue
        shutil.copy(f'{b}/{img}',D+'f/'+fn[nm]+'.png')
        d.append(dict(k=fn[nm],n=nm,b=int(b[-2:]),p=r.group(1).strip() if r else ''))
have={o['n'] for o in d}; order=[n for n,p in rows]
assert len(have)==len(d)
for n,p in rows:
    if n in have or n in GOEDGEKEURD: continue
    k=fn[n]; im=Image.open(S+p)
    if im.mode=='P':
        pal=im.getpalette(); pal[0:3]=[255,255,255]; im.putpalette(pal)
    im=im.convert('RGBA'); bg=Image.new('RGBA',im.size,(255,255,255,255)); bg.alpha_composite(im)
    bg.convert('RGB').resize((im.width*8,im.height*8),Image.NEAREST).save(D+'f/'+k+'.png')
    d.append(dict(k=k,n=n,b=0,p=''))
d.sort(key=lambda o:order.index(o['n']))
json.dump(d,open(D+'data.json','w'),ensure_ascii=False)
print(len(d),[o['n'] for o in d if not o['p']])
