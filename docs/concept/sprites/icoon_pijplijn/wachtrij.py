"""Werkvoorraad iconen: lijnen, route, houding, status en indeling in gesprekken.
python3 docs/concept/sprites/icoon_pijplijn/wachtrij.py  -> WACHTRIJ.md (in deze map)
Soorten komen uit showcase/maak_vel.py (SECTIES, volgorde = nummers van ROUTES.md). Status: af = er staat <soort>/icoon/af/.
Nieuwe soort? In maak_vel.py zetten, zo nodig in LIJNEN hieronder, en opnieuw draaien."""
import os,re,numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); SP=os.path.dirname(H)
IT=re.findall(r"\(\s*[\"']([^\"']+\.png)[\"']\s*,\s*(.*?)\s*,\s*[\"']([a-z/]+)[\"']\s*\)",open(SP+'/showcase/maak_vel.py').read())
naam=lambda s:s.strip('\'"').replace('"','')
# lijnen: (titel, eerste en laatste nummer) — aaneengesloten op het overzichtsvel; wat er niet in staat is een eigen groep
LIJNEN=[('Lamoïden',0,2),('Olinguito-lijn',3,5),('Nachtaap-lijn',6,8),('Cavia-lijn',9,10),('Koningstiran-lijn',11,13),
 ('Kolibrie-lijn',15,16),('Picapau-lijn',17,18),('Poedelmot-lijn',19,21),('Sneeuwbolslak-lijn',23,25),('Steenjaguar-lijn',26,27),
 ('Blobfish-lijn',28,29),('Spooktrein-lijn',30,32),('Pitahaya-draak-lijn',33,35),('Vuurwerk-lijn',36,37),('Mate-lijn',38,39),
 ('Vlieg-lijn',40,41),('Vuurduivel-lijn',42,43),('Gnome-lijn',44,48),('Satelliet-lijn',49,51),('Capibara-lijn',52,53),
 ('Impala-lijn',55,57),('Glitch-lijn',58,60),('Guaraná-lijn',61,62),('Sneeuwmonster-lijn',63,65),('Hoatzin-lijn',66,67),
 ('Zandloper-lijn',68,70),('Terreurvogel-lijn',71,72),('Glyptodon-lijn',73,74),('Solrock/Lunatone-evoluties',84,85),
 ('Emolga-evoluties',86,87),('Silicobra-lijn',89,90),('Abra-lijn',91,93),('Dustly-lijn',94,96),('Rufflet-lijn',97,98),
 ('Oddish-lijn',99,101),('Baltoy-lijn',102,103),('Swablu-lijn',104,105),('Oricorio-dansen',106,108),('Staryu-lijn',110,111),
 ('Lotad-lijn',112,114),('Mime-lijn',115,116),('Poliwag-lijn',118,120),('Grimer-lijn',121,122),('Hitmonlee/Hitmonchan',123,124),
 ('Regi\'s',126,127),('Pacha-kwartet',128,131)]
ROUTE1={91,99,110,111,115,118,121,122,89}           # bestaand icoon omkleuren (Jordi bevestigd, ROUTES.md)
VOORWERP={49,58,59,60,68,84,102,103,125,126,127}      # mag recht blijven (ROUTES.md)
ROND={9,10}                                          # Cuyby-les: alleen het gezicht draait
DRAAI={21,29,38,44,45,63,64,65,69,70,82,83,87,100,101,106,117,119,120,128}   # front kijkt recht: Gemini draait naar driekwart (ROUTES.md route 3)
# alle overige: front staat al in driekwart/opzij -> houding 'zelfde'
PROEF=[]                                             # nieuw recept? eerst de ijking (ICOON_WERKWIJZE §3), los van de wachtrij
def af(p):
    d=SP+'/'+(p.split('/af/')[0] if '/af/' in p else p.split('/')[0])+'/icoon/af'
    return os.path.isdir(d)
def maat(p):
    a=np.array(Image.open(SP+'/'+p).convert('RGBA'))[:64,:,3]>0; ys,xs=np.nonzero(a); fh=ys.max()-ys.min()+1; fw=xs.max()-xs.min()+1
    vul=a.sum()/(fh*fw)   # massief (>= 0,55) of slank (uitstekende oren/poten/staart); Jordi: "het ligt heel erg aan de pokemon vorm"
    return fh,int(round(np.interp(fh,[25,35,45,54,61,64],[15,18,21,22,24,25]))),vul
import json
FICHE={f['soort']:f for f in json.load(open(H+'/hoek_fiches.json'))}   # route H: blok per soort (HOEK_REGELS.md)
def route(n,nm):
    if n in ROUTE1: return '1'
    f=FICHE.get(nm)
    if not f: return 'H (geen fiche)'
    if f.get('blok')=='rond': return 'G+ rond (Cuyby)'
    return 'H: '+f.get('blok','?')+(' (model vast)' if f.get('model') else '')
groep={}
for t,a,b in LIJNEN:
    for n in range(a,b+1): groep[n]=t
rows=[]
for n,(p,nm,typ) in enumerate(IT):
    fh,d,vul=maat(p)
    rows.append(dict(n=n,pad=p,naam=naam(nm),groep=groep.get(n,naam(nm)),fh=fh,doel=d,
      vorm=('massief' if vul>=0.55 else 'slank')+f' ({vul:.2f})',route=route(n,naam(nm)),houding='voorwerp' if n in VOORWERP else 'rond' if n in ROND else 'draai' if n in DRAAI else 'zelfde',status='af' if af(p) else 'open'))
# gesprekken: proef eerst; daarna hele lijnen in volgorde, max 6 open soorten per gesprek
EERST=['Palpaca','Llamauler','Baltoy (regional)','Scrapstack','Cryomet']   # gesprek 1 (Jordi, 29 nov: "maak een prompt voor gesprek 1 met een paar voorwerpen erin")
gespr=[[r for r in rows if r['naam'] in EERST and r['status']=='open']]; cur=[]
for t in dict.fromkeys(r['groep'] for r in rows):
    open_=[r for r in rows if r['groep']==t and r['status']=='open' and r['n'] not in PROEF and r['naam'] not in EERST]
    if not open_: continue
    if len(cur)+len(open_)>6 and cur: gespr.append(cur); cur=[]
    cur+=open_
if cur: gespr.append(cur)
for i,g in enumerate(gespr):
    for r in g: r['gesprek']=i+1
L=['# Wachtrij iconen (gegenereerd door `wachtrij.py`; opnieuw draaien na elk afgerond gesprek)','',
 f"{len(rows)} soorten; af: {sum(r['status']=='af' for r in rows)}; open: {sum(r['status']=='open' for r in rows)} in {len(gespr)} gesprekken. "
 "Werkwijze: `docs/lessen/ICOON_WERKWIJZE.md`; opdracht per gesprek: `SESSIE.md`.",'',
 '| Gesprek | Nr | Lijn | Soort | Front | Front h | Icoon h | Vorm | Route | Houding | Status |','|---|---|---|---|---|---|---|---|---|---|---|']
for r in sorted(rows,key=lambda r:(r.get('gesprek',0),r['n'])):
    L.append(f"| {r.get('gesprek','–')} | {r['n']} | {r['groep']} | {r['naam']} | `{r['pad']}` | {r['fh']} | {r['doel']} | {r['vorm']} | {r['route']} | {r['houding']} | {r['status']} |")
open(H+'/WACHTRIJ.md','w').write('\n'.join(L)+'\n'); print(L[2])
