import os
import json,re,math,pickle,base64,io,collections
from PIL import Image
import sets
W=sets.W;REPO=os.path.abspath(os.path.dirname(__file__)+'/../../..')+'/'
R=json.load(open(W+'result.json'));K=R['order'];S=R['sets'];N=len(K)
w=[[0]*N for _ in K];d=[[0]*N for _ in K];out=collections.Counter();turns=[];lim=0;tpm=[0]*N;perf=0
for i,j,g,o,t,h0,h1 in R['res']:
    turns.append(t);tpm[i]+=t;tpm[j]+=t
    if o==1:w[i][j]+=1
    elif o==2:w[j][i]+=1
    else:
        d[i][j]+=1;d[j][i]+=1
        if o!=3: lim+=1
    out[o]+=1
print('uitslagen',out,'limiet',lim)
T=[sum(w[i][j]+w[j][i]+d[i][j] for j in range(N)) for i in range(N)];W_=[sum(x) for x in w];D_=[sum(x) for x in d];L_=[T[i]-W_[i]-D_[i] for i in range(N)]
assert set(T)=={10*(N-1)},set(T)
P=[(W_[i]+D_[i]/2)/T[i] for i in range(N)]
# Elo: Bradley-Terry (volgorde-onafhankelijk)
r=[1.0]*N
for _ in range(2000):
    n=[(W_[i]+D_[i]/2+.5)/(sum(10/(r[i]+r[j]) for j in range(N) if j!=i)+1/(r[i]+1)) for i in range(N)]
    g=math.exp(sum(map(math.log,n))/N);n=[x/g for x in n];m=max(abs(math.log(a/b)) for a,b in zip(n,r));r=n
    if m<1e-9:break
elo=[round(1500+400*math.log10(x)) for x in r]
ordr=sorted(range(N),key=lambda i:(-r[i]));rank={i:n+1 for n,i in enumerate(ordr)}
TI=[('S',.75),('A',.625),('B',.5),('C',.375),('D',.25),('F',-1)]
tier=[next(t for t,x in TI if p>=x) for p in P]
def names(path,pre):
    s=open(REPO+path).read();o={}
    for m in re.finditer(r'\[%s_(\w+)\] =\s*\{(.*?)\n    \}'%pre,s,re.S):
        q=re.search(r'\.name = [^"\n]*"(.*?)"',m[2]); 
        if q:o.setdefault(m[1],q[1])
    return o
IN=names('src/data/items.h','ITEM');AN=names('src/data/abilities.h','ABILITY')
nice=lambda x:re.sub(r' (And|Of|To|The) ',lambda m:m[0].lower(),x.replace('_',' ').title())
KOL=24;at=Image.new('RGBA',(KOL*64,math.ceil(N/KOL)*64),(0,0,0,0))
PIC=dict(re.findall(r'(gMonFrontPic_\w+)\[\]\s*=\s*INC\w+\("([^"]+)"',open(REPO+'src/data/graphics/pokemon.h').read()))
def bestaand(pic): # sprite van een bestaande soort: Gen 3-stijl als die er is, palet uit het .pal-bestand (index 0 = doorzichtig)
    p=REPO+re.sub(r'\.4bpp.*','.png',PIC[pic]);q=p if p.endswith('_gba.png') else p[:-4]+'_gba.png';g=os.path.exists(q);p=q if g else p
    dr=os.path.dirname(p);im=Image.open(p);px=im.load();o=Image.new('RGBA',(64,64),(0,0,0,0));u=o.load()
    pal=next((x for x in(dr+'/normal%s.pal'%('_gba' if g else ''),dr+'/normal.pal') if os.path.exists(x)),None)
    c=[tuple(map(int,l.split())) for l in open(pal).read().splitlines()[3:19]] if pal else [tuple(im.getpalette()[3*a:3*a+3]) for a in range(16)]
    for y in range(min(64,im.size[1])):
        for x in range(min(64,im.size[0])):
            if px[x,y]%16: u[x,y]=c[px[x,y]%16]+(255,)
    return o
for i,k in enumerate(K):
    if not sets.D[k]['sprite']: im=bestaand(sets.D[k]['pic']);at.paste(im,((i%KOL)*64,(i//KOL)*64));continue
    im=Image.open(REPO+'docs/concept/sprites/'+sets.D[k]['sprite'])
    if im.mode=='P':
        tr=im.info.get('transparency');px=im.load();idx=tr if isinstance(tr,int) else 0
        a=im.convert('RGBA');q=a.load()
        for y in range(im.size[1]):
            for x in range(im.size[0]):
                if px[x,y]==idx or (isinstance(tr,bytes) and px[x,y]<len(tr) and tr[px[x,y]]==0): q[x,y]=(0,0,0,0)
        im=a
    else: im=im.convert('RGBA')
    at.paste(im.crop((0,0,64,64)),((i%KOL)*64,(i//KOL)*64))
if len({c for _,c in at.getcolors(1<<20)})>256: at=at.quantize(256,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE)
b=io.BytesIO();at.save(b,'PNG',optimize=True);at.save(W+'atlas.png');print('atlas',len(b.getvalue()))
STN=['HP','Atk','Def','Spe','SpA','SpD']
AANT=collections.Counter(sets.D[k]['name'] for k in K)
def naam(k):
    o=sets.D[k];v=o.get('vorm')
    return o['name']+(' (%s)'%nice(v) if v and (AANT[o['name']]>1 or v in('ALOLA','GALAR','HISUI','PALDEA')) else '')
M=[]
for i,k in enumerate(K):
    it,ab,sp,ms=S[k];na,ev=sets.SPR[sp];o=sets.D[k]
    won=[j for j in range(N) if j!=i and w[i][j]>w[j][i]];lost=[j for j in range(N) if j!=i and w[i][j]<w[j][i]]
    bw=min(won,key=lambda j:(rank[j]),default=None); bl=min(lost,key=lambda j:(w[j][i]-w[i][j],rank[j]),default=None); wl=max(lost,key=lambda j:rank[j],default=None)
    M.append(dict(n=naam(k),nw=int(bool(o['sprite'])),t=[nice(x) for x in o['types']],r=rank[i],e=elo[i],p=round(P[i]*100,1),w=W_[i],l=L_[i],d=D_[i],tr=tier[i],b=sum(o['stats']),ev=int(bool(o['evos'])),tm=round(tpm[i]/T[i],1),
      bw=bw,bl=bl,wl=wl,sw=len(won),sl=len(lost),it=IN.get(it,nice(it)),ab=AN.get(ab,nice(ab)),na=nice(na),evs=' / '.join('%d %s'%(v,s) for v,s in zip(ev,STN) if v),
      ms=[[sets.MV[m]['name'],nice(sets.MV[m]['type'])] for m in ms if m!='NONE'],W=''.join('%x'%x for x in w[i]),D=''.join('%x'%x for x in d[i])))
meta=dict(N=N,kol=KOL,nw=sum(m['nw'] for m in M),g=len(R['res']),lim=lim,dr=out[3]+lim,at=round(sum(turns)/len(turns),1),mx=max(turns),long=sum(t>=30 for t in turns))
print(meta)
json.dump(dict(M=M,meta=meta),open(W+'page.json','w'),ensure_ascii=False,separators=(',',':'))
for i in ordr[:12]+ordr[-6:]: x=M[i];print(x['r'],x['n'],x['e'],x['p'],x['w'],x['l'],x['d'],x['tr'],x['it'],x['ab'],x['na'],x['evs'],[a[0] for a in x['ms']])
print(collections.Counter(tier),collections.Counter(m['it'] for m in M))
h=open(os.path.dirname(os.path.abspath(__file__))+'/tpl.html').read().replace('PROEF','{:,}'.format(sum(v[1] for v in pickle.load(open(W+'opt_stand.pkl','rb'))[3].values())).replace(',','.')).replace('/*DATA*/',json.dumps(dict(M=M,meta=meta),ensure_ascii=False,separators=(',',':')).replace('</','<\\/')).replace('ATLAS','data:image/png;base64,'+base64.b64encode(b.getvalue()).decode())
open(W+'toernooi.html','w').write(h);print(len(h))
