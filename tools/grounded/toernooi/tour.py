"""Toernooirunner: draait lijsten van (setA, setB, seed) in de toernooi-ROM."""
import sys,struct,re,subprocess,time,json,os
from multiprocessing import Pool
W=os.environ['TOERNOOI']+'/'  # werkmap
ROM=W+'rom_run.gba'
JOB=struct.Struct('<HH4HBBBB6B6B'*1)
def enum(path,prefix):
    pass
def symbols():
    out=subprocess.run(['arm-none-eabi-nm',ROM.replace('.gba','.elf')],capture_output=True,text=True).stdout
    return {p[2]:int(p[0],16) for p in (l.split() for l in out.splitlines()) if len(p)==3}
SYM=None
def packset(s): # species,item,moves,level,nature,abil,shiny,evs,ivs  (volgorde HP Atk Def Spe SpA SpD)
    return JOB.pack(s[0],s[1],*s[2],100,s[3],s[4],0,*s[5],*s[6])
SZ=2*28+4+2+8+2
CORE=None
def boot():
    global CORE,SYM
    import mgba.core,mgba.log,mgba.image
    mgba.log.silence()
    if SYM is None: SYM=symbols()
    c=mgba.core.load_path(ROM); 
    global IMG; IMG=mgba.image.Image(240,160); c.set_video_buffer(IMG); c.reset()
    try: c._native.video.frameskip=1000000; c._native.video.frameskipCounter=1000000
    except Exception as e: print("geen frameskip",e)
    for _ in range(600):
        c.run_frame()
        if c.memory.u8[SYM['gTourReady']]==1: break
    else: raise SystemExit('boot mislukt')
    CORE=c
def run(jobs):
    """jobs: [(setA,setB,seed)] -> [(outcome,turns,hpA,hpB,maxA,maxB)]"""
    global CORE
    res=[]; i=0
    while i<len(jobs):
        if CORE is None: boot()
        c=CORE;m=c.memory; chunk=jobs[i:i+100]
        b=b''.join(packset(a)+packset(z)+struct.pack('<IBB5H',s&0xffffffff,0,0,0,0,0,0,0) for a,z,s in chunk)
        base=SYM['gTourJobs']
        m.u32[SYM['gTourNum']]=0; m.u32[SYM['gTourDone']]=0
        w=struct.unpack('<%dI'%(len(b)//4),b)
        for k,x in enumerate(w): m.u32[base+4*k]=x
        m.u32[SYM['gTourNum']]=len(chunk)
        last=-1;same=0;vast=False
        while True:
            for _ in range(20): c.run_frame()
            d=m.u32[SYM['gTourDone']]
            if d>=len(chunk): break
            same=same+20 if d==last else 0; last=d
            if same>6000: vast=True;break
        n=len(chunk) if not vast else d
        for k in range(n):
            o,t,h0,h1,x0,x1=struct.unpack('<BB4H',bytes(m.u8[base+72*k+60+q] for q in range(10)))
            res.append((o,t,h0,h1,x0,x1))
        i+=n
        if vast:
            res.append((99,0,0,0,1,1)); 
            try: IMG.to_pil().convert('RGB').save(W+'vast_%d_%d.png'%(os.getpid(),i))
            except Exception: pass
            print('VAST',jobs[i],flush=True); i+=1; CORE=None
    return res
def runmany(jobs,procs=4,chunk=100,progress=False):
    parts=[jobs[i:i+chunk] for i in range(0,len(jobs),chunk)]
    out=[];t=time.time()
    with Pool(procs) as p:
        for k,r in enumerate(p.imap(run,parts)):
            out+=r
            if progress and k%20==0: print(k*chunk,len(jobs),round(time.time()-t),flush=True)
    return out
