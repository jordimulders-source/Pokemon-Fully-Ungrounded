"""flog.py seed mode [regels]: tekstlogboek van een gevecht"""
import sys,re,subprocess,os,pickle,struct
sys.argv,av=[sys.argv[0]],sys.argv[1:]
sys.path.insert(0,os.path.dirname(__file__)); import ftour
R=ftour.W+'tour/'; P=ftour.W+'namen.pkl'
if not os.path.exists(P):
    src='#include "global.h"\n#include "constants/items.h"\n#include "constants/species.h"\n#include "constants/moves.h"\n#include "constants/abilities.h"\n'
    r=subprocess.run('arm-none-eabi-cpp -iquote include -DMODERN=1 -DTESTING=0 -DBATTLE_SIM=1 -DEMERALD -std=gnu17 -P -',shell=True,cwd=R,input=src,capture_output=True,text=True).stdout
    N={}
    for pre,first in (('ITEM_','ITEM_NONE'),('SPECIES_','SPECIES_NONE'),('MOVE_','MOVE_NONE'),('ABILITY_','ABILITY_NONE')):
        m=re.search(r'\b%s\b'%first,r); body=r[r.rindex('{',0,m.start())+1:r.index('}',m.start())]; n=0; ids={}; d={}
        for e in body.split(','):
            e=e.strip()
            if not e: continue
            a,_,b=[x.strip() for x in e.partition('=')]
            if b: n=eval(b,{},ids)
            ids[a]=n; 
            if '_COUNT' not in a: d.setdefault(n,a[len(pre):])
            n+=1
        N[pre]=d
    pickle.dump(N,open(P,'wb'))
N=pickle.load(open(P,'rb'))
C={0:' ',0xAB:'!',0xAC:'?',0xAD:'.',0xAE:'-',0xB4:"'",0xB3:"'",0xB8:',',0xBA:'/',0xF0:':',0xB0:'..',0xFE:' / ',0xFA:' / ',0xFB:' // ',0x1B:'é'}
for i in range(10): C[0xA1+i]=str(i)
for i in range(26): C[0xBB+i]=chr(65+i); C[0xD5+i]=chr(97+i)
def dec(b):
    o='';i=0
    while i<len(b):
        c=b[i]
        if c==0xFC: i+=3 if i+1<len(b) and b[i+1] in(1,2,3,8,9) else 2; continue
        o+=C.get(c,'');i+=1
    return o
import bisect
_s=sorted((int(l.split()[0],16),l.split()[2]) for l in subprocess.run(['arm-none-eabi-nm',ftour.W+'rom.elf'],capture_output=True,text=True).stdout.splitlines() if len(l.split())==3 and l.split()[1] in 'tT' and l[:2]=='08' and '$' not in l and '.L' not in l)
def SY(x):
    i=bisect.bisect(_s,(x&~1,'~'))-1; return '%s+%#x'%(_s[i][1],x-_s[i][0])
ROM=open(ftour.W+'rom.gba','rb').read()
def log(seed,mode):
    r,e=ftour.ruw([(seed,mode|0x80)],30); out=[];i=0
    if r=='STUK77': e=e[:-2064] # daarachter staan de registers (crash.py)
    while i<len(e):
        if e[i]==0xF7:
            t,a,b,c=struct.unpack('<BHHH',e[i+1:i+8]); i+=9
            if t==2: out.append('MON %s ability=%s item=%s'%(N['SPECIES_'].get(a),N['ABILITY_'].get(b),N['ITEM_'].get(c)))
            elif t==3: out.append('    '+', '.join(N['MOVE_'].get(x,'?') for x in(a,b)))
            elif t==1: out.append('  [einde beurt: %d hp %d/%d]'%(a,b,c))
            elif t==100:
                x=a|b<<16; h=struct.unpack('<HH',ROM[x-0x8000001-4:x-0x8000001])
                if h[0]>>11==0x1E and h[1]>>14==3: out.append('      <- '+SY(x))
            elif t in(90,91,92): out.append('*** %d %s move %s'%(t,hex(a|b<<16),N['MOVE_'].get(c)))
            else: out.append('*** REGEL %d a=%d b=%d c=%d (%s)'%(t,a,b,c,N['MOVE_'].get(c)))
        else:
            j=e.find(0xFF,i)
            if j<0: break
            out.append(dec(e[i:j])); i=j+1
    return r,out
if __name__=='__main__':
    r,o=log(int(av[0],16),int(av[1],16)); n=int(av[2]) if len(av)>2 else 30
    ms=[x for x in o if x.startswith(('MON','    '))]
    if len(av)>3: print('\n'.join(ms))
    ix=[i for i,x in enumerate(o) if x.startswith('***') and 'REGEL 89' not in x]; i=ix[0] if ix else len(o)
    print('\n'.join(o[max(0,i-n):i+2])); print(r)
