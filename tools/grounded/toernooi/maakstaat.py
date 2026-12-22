"""Start de toernooi-ROM in mGBA tot gTourReady en bewaart geheugen + registers: rom.staat en rom.adres (python3.11)."""
import struct,os,subprocess,mgba.core,mgba.log
mgba.log.silence();R=os.environ['TOERNOOI']+'/rom'
SYM={p[2]:int(p[0],16) for p in (l.split() for l in subprocess.run(['arm-none-eabi-nm',R+'.elf'],capture_output=True,text=True).stdout.splitlines()) if len(p)==3}
c=mgba.core.load_path(R+'.gba');c.reset()
for _ in range(600):
    c.run_frame()
    if c.memory.u8[SYM['gTourReady']]==1: break
else: raise SystemExit('boot mislukt')
while not(0x8000000<=c.cpu.pc<0xA000000): c.step()
r=[c.cpu.gprs[i]&0xffffffff for i in range(16)];p=c.cpu.cpsr;p=(p.packed if hasattr(p,'packed') else int(p))&0xffffffff
r[15]=(r[15]-(2 if p&0x20 else 4))|(p>>5&1)
f=open(R+'.staat','wb');f.write(struct.pack('<17I',*r,p))
for b,n in((0x2000000,0x40000),(0x3000000,0x8000),(0x4000000,0x400),(0x5000000,0x400),(0x6000000,0x18000),(0x7000000,0x400)): f.write(b''.join(struct.pack('<I',c.memory.u32[b+i]) for i in range(0,n,4)))
open(R+'.adres','w').write(' '.join('%x'%SYM[x] for x in('gTourJobs','gTourNum','gTourDone','gTourHook')))
