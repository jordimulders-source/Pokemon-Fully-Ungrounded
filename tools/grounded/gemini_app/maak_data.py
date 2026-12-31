"""Zet de bestanden voor de Gemini-app klaar. Vanuit de repo-root:
  python3 tools/grounded/gemini_app/maak_data.py <uitvoermap> <houdingen-bestand>
<houdingen-bestand> = db_list (as_file) van het werkblad 'Frame 2 houdingen', of HOUDINGEN.md.
Uitvoer: index.html, data.json, poke.png (front + frame 2), trainers.png, b/*.png. Uitleg: README.md hiernaast."""
import sys,re,json,os,shutil
from PIL import Image
UIT,HOUD=sys.argv[1:3]; S='docs/concept/sprites/'; K=S+'graphics_proef/frame2/keuze_r2/'
os.makedirs(UIT+'/b',exist_ok=True)
shutil.copy('tools/grounded/gemini_app/index.html',UIT); shutil.copy(K+'atlas.png',UIT+'/poke.png')
D=json.loads(re.search(r'const D=(\[\[.*?\]\]);',open(K+'houdingen.html').read(),re.S)[1])
naam=dict((d[0],d[1]) for d in D)

wens={}
t=open(HOUD).read()
for r in t.splitlines():
    if r.startswith('{') and '"data"' in r: j=json.loads(r); wens[j['id']]=j['data']['tekst'].strip()
if not wens:
    om={n:k for k,n in naam.items()}
    for m in re.finditer(r'(?m)^- (.+?): (.*(?:\n(?!- ).+)*)',t):
        if m[1] in om: wens[om[m[1]]]=m[2].strip()
over=[d[0] for d in D if d[2]]
assert set(over)==set(wens),set(over)^set(wens)

# Jordi's tekst gaat hier over de huidige frame 2: die gaat als tweede bijlage mee
HUIDIG=set('''cuychu princadee sunperor hummlet chiselcub gumfish scrapstack wagogogon pitarex blasphlamous huacasa impalar
missingraph errorlog malhydra bibuilder krickestro sunova harpiary abra_regional gengas mr_prime'''.split())
assert HUIDIG<=set(over),HUIDIG-set(over)
T=[]
for k in over:
    b=k in HUIDIG
    T.append(dict(id='f2-'+re.sub('[^a-z0-9]','-',k),naam=naam[k],groep='Frame 2',sj='f2b' if b else 'f2',wens=wens[k],bij=[f'p:{k}:0']+([f'p:{k}:1'] if b else [])))

def blok(best,kop):
    x=open(best).read(); x=x[x.index(kop):]; return re.search(r'```\n(.*?)\n```',x,re.S)[1]
def kopie(p):
    n=os.path.basename(p); shutil.copy(p,UIT+'/b/'+n); return 'f:'+n
P=S+'protagonist/ow/'
T.append(dict(id='tr-kabouter-front',naam='Kabouter, front',groep='Trainers',sj='eigen',prompt=blok(S+'trainers_sielo/kabouter/PROMPTS.md','# Ronde 4'),bij=[kopie(S+'trainers_sielo/kabouter/bijlage_front_r4.png')]))
for i,n,kop,a,b in [('vlechten','Vrouw met de vlechten, overworld','## Vrouw met de vlechten','bijlage_v3.png','voorbeeld_lass.png'),('baret','Vrouw met de baret, overworld','## Vrouw met de baret','bijlage_v4.png','voorbeeld_rocket_f.png')]:
    T.append(dict(id='tr-'+i+'-overworld',naam=n,groep='Trainers',sj='eigen',prompt=blok(P+'PROMPTS_R2.md',kop),bij=[kopie(P+a),kopie(P+b)]))
MAL=[('voorbeeld_bug_catcher.png','Bug Catcher'),('voorbeeld_bug_catcher_frlg.png','Bug Catcher (Kanto)'),('voorbeeld_mom.png','Mom'),('voorbeeld_boy_3.png','Boy 3'),('voorbeeld_lass.png','Lass'),('voorbeeld_rocket_f.png','Rocket Grunt ♀')]
for p,_ in MAL: kopie(P+p)

# Alle trainerfoto's uit de game, met de namen van het genummerde vel
bron=open(S+'trainers_sielo/overzicht/maak_vel.py').read(); ns={}
bron=re.sub(r'(?m)^assert .*$','',bron[:bron.index('\nF="')])   # het vel kent de eigen Sielo-trainers niet; die komen hier vooraan
exec(bron,ns)
L=[k for t,l in ns['G'] for k in l if k not in ns['ERUIT'] and k in ns['PIC']]
L=[k for k in ns['PIC'] if k not in L]+L
A=Image.new('RGBA',(16*64,-(-len(L)//16)*64))
for i,k in enumerate(L): A.paste(ns['foto'](*ns['PIC'][k]),(i%16*64,i//16*64))
A.save(UIT+'/trainers.png',optimize=True)
def tn(k):
    n=ns['naam'](k); return n+' (Kanto)' if k.endswith('_FRLG') and 'Kanto' not in n else n
json.dump(dict(poke=[d[:2] for d in D],trainers=[[k,tn(k)] for k in L],mal=[['f:'+p,n] for p,n in MAL],taken=T),open(UIT+'/data.json','w'),ensure_ascii=False,indent=0)
print(len(T),'taken',len(L),'trainers')
