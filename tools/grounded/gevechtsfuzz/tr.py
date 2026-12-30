"""tr.py seed mode: roepstapel en laatste scriptregels bij een afgebroken gevecht (assert, fatal, lus)"""
import sys,os,re,subprocess,bisect
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
a=sys.argv; sys.argv=['flog.py','0','0']
import flog,ftour
L=[l.split() for l in subprocess.run(['arm-none-eabi-nm',ftour.W+'rom.elf'],capture_output=True,text=True).stdout.splitlines()]
s=sorted((int(l[0],16),l[2]) for l in L if len(l)==3 and l[0][:2]=='08' and l[2][0]!='$')
r,o=flog.log(int(a[1],16),int(a[2],16)); i=[k for k,x in enumerate(o) if x.startswith('*** 9')][0]
for x in o[i:i+60]:
    m=re.match(r'\*\*\* REGEL 13[12] a=(\d+) b=(\d+)',x)
    if m:
        v=int(m[1])|int(m[2])<<16; k=bisect.bisect(s,(v,'~'))-1; b=s[k][0]; print(' ',[n for q,n in s[max(0,k-3):k+1] if q==b],hex(v-b),flog.ROM[v-0x8000000:v-0x7fffff8].hex(' ') if v>>24==8 else '')
    else: print(x)
