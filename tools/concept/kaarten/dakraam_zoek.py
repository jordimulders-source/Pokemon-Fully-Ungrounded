"""Zoeker en meter voor de zalen van Het Dakraam (gym 7); het rekenwerk staat in dakraam_zoek.cpp.
python3 dakraam_zoek.py meet                      meet de drie zalen uit dakraam.py
python3 dakraam_zoek.py zoek <rijen> <dub> <luiken west> <luiken oost> <startkolom> <doelkolom of -1> <Lmin> <Lmax> <seconden> <seed>
   (dub 0 = één luik open in de hele zaal, dan telt alleen west + oost; dub 1 = links en rechts elk één luik open)

Vakken in een raster van 3 kolommen en R terrassen (rij 0 = zuid = laag). Een luik schijnt op één kruispunt (c,r): de hoek tussen vier vakken.
hor[c,r]  tussen vak (c,r) en (c+1,r): 'w' dicht, 'o' altijd open, ('blad',k) open bij luik k, ('haag',k) open zolang k dicht is
ver[c,r]  tussen (c,r) en (c,r+1): 'w', 'o' trap, ('rank',k), ('lift',k,t) blad dat optilt bij luik k; t = luik van het touw naast het blad
          t==k: je staat op het blad, trekt en gaat omhoog. t!=k: je staat boven op het grote blad, trekt en zakt mee omlaag.
Eis: uit elke bereikbare stand is het einde haalbaar, zonder bel. Bij dub hangt in het licht van een helft alleen een touw van die helft (anders hangt een cel van twee luiken af).

Maten: L = keer trekken; M = standen (waar je kunt komen x luiken); wild = verwacht aantal keer trekken van wie blind kiest; denk = idem van wie onthoudt wat hij al zag en steeds iets nieuws probeert;
tegen = zetten op de oplossing waarna je lager uitkomt; dubbel = luiken die je vaker dan eens nodig hebt; keuzes/fout = touwen binnen bereik op de oplossing en hoeveel daarvan niet dichterbij brengen;
lokstap = zetten waarbij er ook een fout touw is dat niet gewoon terugzet. Pad: luik@kolom,rij, ~ = mee op een blad, [keuzes/fout]."""
import copy,os,re,subprocess,sys,tempfile
HIER=os.path.dirname(os.path.abspath(__file__)); BIN=os.path.join(tempfile.gettempdir(),'dakraam_zoek'); S=dict(w=0,o=1,blad=2,haag=3,rank=4,lift=5)
def bouw(): subprocess.run(['g++','-O2','-w','-o',BIN,HIER+'/dakraam_zoek.cpp'],check=True)
def meet(q):
    e=lambda v:(S[v],0,0) if isinstance(v,str) else (S[v[0]],v[1],v[2] if len(v)>2 else 0); R=q['R']; u=[R,q['n'],q.get('dub',0)]+[v for l in q['luik'] for v in l]+[int(g=='bed') for g in q['gat']]
    for y in range(R):
        for c in (0,1): u+=e(q['hor'][c,y])
    for y in range(R-1):
        for c in range(3): u+=e(q['ver'][c,y])
    for y in range(R):
        for c in range(3): t=q['touw'].get((c,y),[]); u+=[len(t),*t]
    return subprocess.run([BIN,'meet'],input=' '.join(map(str,u+[q['start'][0],3*(R-1)+q['doel'][0]])),text=True,capture_output=True).stdout
def snoei(q,tol=.93):
    """haalt touwen weg zolang de zaal even lastig blijft"""
    val=lambda s:(int(re.search(r'L (\d+)',s)[1]),float(re.search(r'denk ([\d.]+)',s)[1])) if ' L ' in s else None; b=val(meet(q))
    while 1:
        K=[]
        for k,t in q['touw'].items():
            for i in t:
                e=q['ver'].get(k,'w')
                if e[0]=='lift' and e[2]==i: continue
                p=copy.deepcopy(q); p['touw'][k].remove(i); v=val(meet(p))
                if v and v[0]>=b[0] and v[1]>=b[1]*tol: K.append((v[1],len(K),p))
        if not K: return q
        q=max(K)[2]
if __name__=='__main__':
    bouw()
    if sys.argv[1]=='meet':
        import dakraam
        for z in dakraam.ZALEN: print(meet(z),end='')
    else:
        for l in subprocess.run([BIN,*sys.argv[1:]],text=True,capture_output=True).stdout.split('\n'):
            if '{' in l: q=snoei(eval(l[l.index('{'):])); print(q); print(meet(q))
