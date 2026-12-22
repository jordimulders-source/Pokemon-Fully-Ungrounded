import os
import subprocess,re,json
W=os.environ['TOERNOOI']+'/'  # werkmap
def vals(names):
    src='#include "global.h"\n#include "constants/species.h"\n#include "constants/items.h"\n#include "constants/moves.h"\n#include "constants/pokemon.h"\n#include "constants/abilities.h"\nconst int a[]={%s};\n'%','.join(names)
    r=subprocess.run('arm-none-eabi-cpp -iquote include -DMODERN=1 -DTESTING=0 -DBATTLE_SIM=1 -DEMERALD -std=gnu17 - | arm-none-eabi-gcc -x c -S -o - -mthumb -mabi=apcs-gnu -mcpu=arm7tdmi -std=gnu17 -w -',shell=True,cwd=W+'tour',input=src,capture_output=True,text=True)
    if r.stderr: print(r.stderr[:1500])
    out=[]
    for l in r.stdout[r.stdout.index('\na:'):].split('\n'):
        l=l.strip()
        m=re.match(r'\.(?:word|4byte)\s+(-?\d+)',l)
        if m: out.append(int(m[1]))
        m=re.match(r'\.(?:space|zero)\s+(\d+)',l)
        if m: out+= [0]*(int(m[1])//4)
    assert len(out)==len(names),(len(out),len(names)); return dict(zip(names,out))
