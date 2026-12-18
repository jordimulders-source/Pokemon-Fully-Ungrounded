"""Werkvoorraad iconen: lijnen, route, houding, status en indeling in gesprekken.
python3 docs/concept/sprites/icoon_pijplijn/wachtrij.py  -> WACHTRIJ.md (in deze map)
Soorten komen uit docs/concept/NAMEN.md (de enige naamlijst, volgorde = overzichtsvel). Status: af = er staat <soort>/icoon/af/.
Nieuwe soort? In NAMEN.md zetten, zo nodig in LIJNEN hieronder, en opnieuw draaien."""
import os,re,numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); SP=os.path.dirname(H)
IT=[]   # (pad, naam, type) uit NAMEN.md
for r in open(os.path.dirname(SP)+'/NAMEN.md',encoding='utf-8'):
    if r.startswith('| ') and not r.startswith('| Naam'):
        c=[x.strip() for x in r.strip().strip('|').split('|')]; IT.append((c[3].strip('`'),c[0],c[1].lower()))
naam=lambda s:s.strip('\'"').replace('"','')
# lijnen: (titel, eerste en laatste nummer) — aaneengesloten op het overzichtsvel; wat er niet in staat is een eigen groep
# lijnen: (titel, namen) — wat er niet in staat is een eigen groep
LIJNEN=[('Lamoïden','Palpaca Llamauler Cholucha'),('Olinguito-lijn','Bandolingo Coathief Vigiloot'),('Nachtaap-lijn','Nocticue Moonkey Curiqui'),
 ('Cavia-lijn','Cuyby Cuychu'),('Langpootmug-lijn','Tillegs Harvestilt'),('Koningstiran-lijn','Kiskiddo Princadee Sunperor'),('Kolibrie-lijn','Hummlet Soulibri'),
 ('Picapau-lijn','Picapau Picaraio'),('Poedelmot-lijn','Pupoodle Purrpillar Lanymph'),('Sneeuwbolslak-lijn','Globsnail Clionice Cryomet'),
 ('Steenjaguar-lijn','Chiselcub Mosaguar'),('Blobfish-lijn','Gumfish Blobble'),('Spooktrein-lijn','Scrapstack Wagogogon Hexpress'),
 ('Pitahaya-draak-lijn','Pitaling Pitaleap Pitarex'),('Vuurwerk-lijn','Axolaunch Pyrowyrm'),('Mate-lijn','Sipmate Rowmate'),('Vlieg-lijn','Flytron Buzzquito'),
 ('Vuurduivel-lijn','Impyre Blasphlamous'),('Gnome-lijn','Gnomini|Gnomad|Gnometrotter (Rock)|Gnometrotter (Ice)|Gnometrotter (Grass)'),
 ('Satelliet-lijn','Sputnot Orbiwatch Cosmodome'),('Ster-pseudo','Stellet Supernyx Singulord'),('Capibara-lijn','Capybarrel Capykart'),
 ('Impala-lijn','Hornlet Impalar Kudoro'),('Glitch-lijn','Missingraph. Errorlog Malhydra'),('Guaraná-lijn','Guaraneye Guarangle'),
 ('Sneeuwmonster-lijn','Sloshie Saunowman Yetitowel'),('Hoatzin-lijn','Stinkling Hoatoxin'),('Zandloper-lijn','Grainglass Brainglass Mainglass'),
 ('Terreurvogel-lijn','Pecklith Terroraxe'),('Glyptodon-lijn','Glyptot Glyptitan'),('Solrock/Lunatone-evoluties','Solclipse (Solrock)|Lunacrim (Lunatone)'),
 ('Emolga-evoluties','Volugo (Emolga)|Batango (Emolga)'),('Silicobra-lijn','Silicobra (regional)|Salticonda'),
 ('Abra-lijn','Abra (regional)|Kadabra (regional)|Alakazam (regional)'),('Dustly-lijn','Dustly Hauntflare Gengas'),
 ('Rufflet-lijn','Rufflet (regional)|Harpiary'),('Oddish-lijn','Oddish (regional)|Gloom (regional)|Vileplume (regional)'),
 ('Baltoy-lijn','Baltoy (regional)|Claydol (regional)'),('Swablu-lijn','Swablu (regional)|Altaria (regional)'),
 ('Oricorio-dansen','Oricorio (cumbia)|Oricorio (tango)|Oricorio (samba)'),('Staryu-lijn','Staryu (regional)|Starmie (regional)'),
 ('Lotad-lijn','Lotad (gaucho)|Lombre (gaucho)|Ludicolo (gaucho)'),('Mime-lijn','Mr. Mime (regional)|Mr. Prime'),
 ('Poliwag-lijn','Poliwag (regional)|Poliwhirl (regional)|Poliwrath (regional)'),('Grimer-lijn','Grimer (regional)|Muk (regional)'),
 ('Hitmonlee/Hitmonchan','Hitmonlee (regional)|Hitmonchan (regional)'),('Regi\'s','Regiaqua Regicosmo'),('Pacha-kwartet','Kunturay Pumakay Yakuray Mamallpa')]
ROUTE1={91,99,110,111,115,118,121,122,89}           # bestaand icoon omkleuren (Jordi bevestigd, ROUTES.md)
VOORWERP={49,58,59,60,68,84,102,103,125,126,127}      # mag recht blijven (ROUTES.md)
ROND={9,10}                                          # Cuyby-les: alleen het gezicht draait
DRAAI={21,29,38,44,45,63,64,65,69,70,82,83,87,100,101,106,117,119,120,128}   # front kijkt recht: Gemini draait naar driekwart (ROUTES.md route 3)
# alle overige: front staat al in driekwart/opzij -> houding 'zelfde'
PROEF=[]                                             # nieuw recept? eerst de ijking (ICOON_WERKWIJZE §3), los van de wachtrij
def af(p):
    b=SP+'/'+(p.split('/af/')[0] if '/af/' in p else p.split('/')[0])
    st=os.path.splitext(os.path.basename(p))[0]
    # twee soorten in één map: eigen map icoon_<naam> (hoatzin: icoon_stinkling) of submap icoon/<naam> (steenmozaiek: chiselcub + mosaguar)
    for e in (st, st.split('_')[-1]):
        if os.path.isdir(b+'/icoon_'+e): return os.path.isdir(b+'/icoon_'+e+'/af')
    return os.path.isdir(b+'/icoon/af') or os.path.isdir(b+'/icoon/'+st+'/af')
def maat(p):
    a=np.array(Image.open(SP+'/'+p).convert('RGBA'))[:64,:,3]>0; ys,xs=np.nonzero(a); fh=ys.max()-ys.min()+1; fw=xs.max()-xs.min()+1
    vul=a.sum()/(fh*fw)   # massief (>= 0,55) of slank (uitstekende oren/poten/staart); Jordi: "het ligt heel erg aan de pokemon vorm"
    return fh,int(round(np.interp(fh,[25,35,45,54,61,64],[15,18,21,22,24,25]))),vul
import json
FICHE={f['soort']:f for f in json.load(open(H+'/hoek_fiches.json'))}   # route H: blok per soort (HOEK_REGELS.md)
def route(n,nm):
    # bron per soort (ICOON_WERKWIJZE §2): 1 = origineel icoon omkleuren, front, rond, kijkhoek
    if nm in ROUTE1: return '1'
    f=FICHE.get(nm)
    if not f: return 'kijkhoek (geen fiche)'
    if f.get('blok')=='rond': return 'rond'
    if f.get('blok')=='voorwerp': return 'front'   # HOEK_REGELS §5: voorwerpen hebben geen bovenaanzicht nodig
    return 'kijkhoek: '+f.get('blok','?')+(' (model vast)' if f.get('model') else '')
# De nummers in LIJNEN, ROUTE1, VOORWERP, ROND en DRAAI zijn die van het overzichtsvel op 28 nov (ROUTES.md).
# Daarna kwamen er soorten bij; die nummers worden hier via de naam vertaald, zodat een nieuwe soort niets verschuift.
NA_28NOV={'Tillegs','Harvestilt','Stellet','Supernyx','Singulord'}
OUD=[naam(nm) for p,nm,t in IT if naam(nm) not in NA_28NOV]
nm_=lambda s:{OUD[i] for i in s}
ROUTE1,VOORWERP,ROND,DRAAI=nm_(ROUTE1),nm_(VOORWERP),nm_(ROND),nm_(DRAAI)
groep={n:t for t,s in LIJNEN for n in (s.split('|') if '|' in s else s.split())}
rows=[]
for n,(p,nm,typ) in enumerate(IT):
    fh,d,vul=maat(p)
    rows.append(dict(n=n,pad=p,naam=naam(nm),groep=groep.get(naam(nm),naam(nm)),fh=fh,doel=d,
      vorm=('massief' if vul>=0.55 else 'slank')+f' ({vul:.2f})',route=route(n,naam(nm)),houding='voorwerp' if naam(nm) in VOORWERP else 'rond' if naam(nm) in ROND else 'draai' if naam(nm) in DRAAI else 'zelfde',status='af' if af(p) else 'open'))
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
