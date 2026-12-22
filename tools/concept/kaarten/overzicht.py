"""Eén beeld van de hele wereld: elke kaart op schaal (3 px per tegel) ongeveer op zijn plek van regiokaart v5, met de verbindingen.
python3 overzicht.py <map met de uitvoer van spel.py> <uitvoer.png>"""
import sys,os,json; R=os.path.normpath(os.path.dirname(os.path.abspath(__file__))+'/../../..')+'/'; sys.path.insert(0,R+'tools/grounded/maptools')
from PIL import Image,ImageDraw,ImageFont; from sielo_regio import R as REG
w,uit=sys.argv[1:3]; P=3; F=2.75
POS=dict(startstad=(785,415),hoogvlakte=(690,470),zoutvlakte=(560,470),rode_lagune=(530,350),laguneroute=(560,415),bergroute=(860,475),sneeuwbergen=(925,480),lagunegrot=(610,350),ijsgrot=(890,540),spoortunnel=(640,440),
 woestijnroute=(470,300),woestijndorp=(390,250),kratervallei=(420,190),kratergrot=(420,130),hogepas=(640,140),discogrot=(700,90),cactuswoestijn=(420,415),sneeuwtoppen=(250,415),kloven=(420,585),wijnvallei=(310,530),meren=(195,585),gletsjer=(85,585),gletsjergrot=(150,680),kustpad=(250,700),havenstad=(390,700),
 watervalroute=(530,700),waterval=(645,700),krimpwereld=(700,755),strandroute=(780,800),strandstad=(870,755),glitchcity=(1035,755),schroothoop=(645,585),spoorroute=(600,530),spooktunnel=(740,640),meerroute=(860,370),hoogmeer=(865,305),ruinestad=(1035,280),kleurenberg=(1010,415),wolken=(1060,360),
 inkapad=(1110,250),verlaten_ruines=(1130,190),league=(1190,250),psychictempel=(1090,140),haven=(1205,140),galapagos=(1150,30),nevelwoud=(1315,250),feewereld=(1290,340),onweersmoeras=(1430,195),smeltkroes=(1510,365),tafelberg=(1370,415),rivierroute=(1430,520),verdronkenwoud=(1205,585),diepejungle=(1035,645),jungleafdaling=(930,610))
K={}
for f in os.listdir(w):
    if f.endswith('.json'): K.update({k:(v,f[:-5]) for k,v in json.load(open(w+'/'+f)).items()})
KLEIN={}
for k in POS:
    v,g=K[k]; q=[f'{w}/{k}.png',f'{w}/{g}/{k}.png',f'{w}/{g}/kaart.png']; q=next((z for z in q if os.path.exists(z)),None)
    if k=='discogrot': q=R+'docs/concept/kaarten/disco/discogrot_v5d.png'
    i=Image.open(q).convert('RGB'); i=i.resize((i.width//2,i.height//2)) if k=='discogrot' else i; KLEIN[k]=i.resize((round(i.width/16*P),round(i.height/16*P)),Image.LANCZOS)
C={k:[POS[k][0]*F,POS[k][1]*F] for k in KLEIN}; M=26
for _ in range(4000):                                         # uit elkaar schuiven tot niets overlapt
    b=0
    for a in C:
        for c in C:
            if a<c:
                dx,dy=C[c][0]-C[a][0],C[c][1]-C[a][1]; ox=(KLEIN[a].width+KLEIN[c].width)/2+M-abs(dx); oy=(KLEIN[a].height+KLEIN[c].height)/2+M+14-abs(dy)
                if ox>0 and oy>0:
                    b=1; i=0 if ox<oy else 1; s=(1 if (dx,dy)[i]>=0 else -1)*min(ox,oy)/4+.2; C[a][i]-=s; C[c][i]+=s
    if not b: break
x0=min(C[k][0]-KLEIN[k].width/2 for k in C)-30; y0=min(C[k][1]-KLEIN[k].height/2 for k in C)-50; X=int(max(C[k][0]+KLEIN[k].width/2 for k in C)-x0+30); Y=int(max(C[k][1]+KLEIN[k].height/2 for k in C)-y0+30)
v=Image.new('RGB',(X,Y),(38,58,92)); d=ImageDraw.Draw(v); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
def punt(k,u):
    cel=K[k][0]['uit'].get(u); i=KLEIN[k]; V=K[k][0]; ox,oy=C[k][0]-x0-i.width/2,C[k][1]-y0-i.height/2
    if not cel: return C[k][0]-x0,C[k][1]-y0
    a,b=cel[0]; return ox+min(max((a+.5)*P,0),i.width),oy+min(max((b+.5)*P,0),i.height)
L=[]
for k,q in REG.items():
    for u,z in q['v'].items():
        a,b=z.split('.'); 
        if (a,b,k,u) not in L: L.append((k,u,a,b))
from sielo_inhoud import INHOUD,KAART
omg={v[1]:k for k,v in KAART.items()}
for k,q in INHOUD.items():
    for u,(a,b) in q.get('uit',{}).items():
        if a in omg and (omg[a],b,k,u) not in L and k in KLEIN and omg[a] in KLEIN: L.append((k,u,omg[a],b))
for k in KLEIN: v.paste(KLEIN[k],(round(C[k][0]-x0-KLEIN[k].width/2),round(C[k][1]-y0-KLEIN[k].height/2)))
for k,u,a,b in L:
    p,q=punt(k,u),punt(a,b); d.line([p,q],fill=(20,24,40),width=9); d.line([p,q],fill=(255,214,90),width=5)
    for x,y in (p,q): d.ellipse([x-6,y-6,x+6,y+6],fill=(255,240,190),outline=(20,24,40),width=2)
for k in KLEIN:
    x,y=C[k][0]-x0-KLEIN[k].width/2,C[k][1]-y0-KLEIN[k].height/2-19; n=REG[k]['scherm'] if k in REG and k not in ('discogrot','kratergrot') else k.replace('_',' ').upper(); d.text((x,y),n,font=f,fill='white',stroke_width=2,stroke_fill=(20,24,40))
v.save(uit); print(v.size,len(KLEIN),'kaarten',len(L),'verbindingen')
