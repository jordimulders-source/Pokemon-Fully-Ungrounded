"""3-weg samenvoegen waarbij beide kanten vooral verwijderen.
Voor elke basisregel: weg als een van beide kanten hem weghaalt. Invoegingen/vervangingen van beide kanten
worden ingevoegd; overlappende niet-verwijder-wijzigingen worden als conflict gemeld."""
import difflib, subprocess, sys
def show(rev, path):
    r = subprocess.run(['git','show',f'{rev}:{path}'],capture_output=True,text=True)
    return r.stdout.split('\n') if r.returncode==0 else None
def edits(base, other):
    sm = difflib.SequenceMatcher(None, base, other, autojunk=False)
    keep = [True]*len(base); ins = {}  # ins[i] = lines inserted before base index i
    repl = []  # base ranges replaced with non-empty content
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal': continue
        for k in range(i1,i2): keep[k]=False
        if j2>j1:
            ins.setdefault(i1,[]).extend(other[j1:j2])
            repl.append((i1,i2))
    return keep, ins, repl
def merge(path, base_rev, ours_rev, theirs_rev):
    b=show(base_rev,path); o=show(ours_rev,path); t=show(theirs_rev,path)
    ko,io,ro=edits(b,o); kt,it,rt=edits(b,t)
    conflicts=[]
    for a in ro:
        for c in rt:
            if a[0]<=c[1] and c[0]<=a[1] and (io.get(a[0])!=it.get(c[0])):
                conflicts.append((a,c))
    out=[]
    for i in range(len(b)+1):
        x=io.get(i,[]); y=it.get(i,[])
        if x==y: out+=x
        else: out+=x+[l for l in y if l not in x]
        if i<len(b) and ko[i] and kt[i]: out.append(b[i])
    return out, conflicts
if __name__=='__main__':
    base, ours, theirs = sys.argv[1:4]
    for p in sys.argv[4:]:
        out,c=merge(p,base,ours,theirs)
        open(p,'w').write('\n'.join(out))
        print(p, 'CONFLICT-OVERLAP' if c else 'ok', c[:3] if c else '')
