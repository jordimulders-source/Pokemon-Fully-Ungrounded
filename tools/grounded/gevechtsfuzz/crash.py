"""crash.py seed mode: registers en roepstapel bij een segfault (STUK77)"""
import sys,os,struct,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
W=os.environ['TOERNOOI']+'/'
import ftour,bisect
s,m=int(sys.argv[1],16),int(sys.argv[2],16)
b=struct.pack('<H',m)+bytes(54)+struct.pack('<IBB5H',s,0,0,0,0,0,0,0)
p=subprocess.run(['qemu-arm','-B','0x100000000',W+'draaier',W+'rom.gba',W+'rom.staat']+open(W+'rom.adres').read().split(),input=b,capture_output=True,timeout=60)
print('exit',p.returncode,len(p.stderr))
if p.returncode==77:
    u=struct.unpack('<516I',p.stderr[-2064:])
    sy=[]
    for l in subprocess.run(['arm-none-eabi-nm','-n',W+'rom.elf'],capture_output=True,text=True).stdout.splitlines():
        q=l.split()
        if len(q)==3 and q[1] in 'tTrRdDbB' and not q[2].startswith('$'): sy.append((int(q[0],16)&~1,q[2]))
    K=[a for a,_ in sy]; ROM=open(W+'rom.gba','rb').read()
    f=lambda x:'%s+%#x'%(sy[bisect.bisect(K,x&~1)-1][1],(x&~1)-K[bisect.bisect(K,x&~1)-1]) if x>=0x2000000 else hex(x)
    print({('r%d'%i):hex(u[i]) for i in range(16)}); print('pc',f(u[15]),'lr',f(u[14]))
    for x in u[16:]:
        if x&1 and 0x8000100<x<0xA000000:
            h=struct.unpack('<HH',ROM[x-0x8000001-4:x-0x8000001])
            if h[0]>>11==0x1E and h[1]>>14==3: print('  <-',f(x))
