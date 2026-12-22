"""Toernooirunner: draait lijsten van (setA, setB, seed) in de toernooi-ROM met qemu-arm (draaier.c, ±800 gevechten/s op 4 kernen)."""
import struct,subprocess,time,os
from multiprocessing.pool import ThreadPool
W=os.environ["TOERNOOI"].rstrip('/')+'/'
ROM=W+os.environ.get('TROM','rom')
JOB=struct.Struct('<HH4HBBBB6B6B')
def packset(s): # species,item,moves,level,nature,abil,shiny,evs,ivs  (volgorde HP Atk Def Spe SpA SpD)
    return JOB.pack(s[0],s[1],*s[2],100,s[3],s[4],0,*s[5],*s[6])
def ruw(jobs,sec):
    b=b''.join(struct.pack('<I',len(jobs[i:i+100]))+b''.join(packset(a)+packset(z)+struct.pack('<IBB5H',s&0xffffffff,0,0,0,0,0,0,0) for a,z,s in jobs[i:i+100]) for i in range(0,len(jobs),100))
    try: p=subprocess.run(['qemu-arm','-B','0x100000000',W+'draaier',ROM+'.gba',ROM+'.staat']+open(ROM+'.adres').read().split(),input=b,capture_output=True,timeout=sec)
    except subprocess.TimeoutExpired: return None
    if p.returncode or len(p.stdout)!=72*len(jobs): return None
    return [struct.unpack('<BB4H',p.stdout[72*k+60:72*k+70]) for k in range(len(jobs))]
def run(jobs):
    """-> [(uitslag 1/2/3, beurten, hpA, hpB, maxA, maxB)]; uitslag 99 = vastloper (deel wordt gehalveerd tot het ene gevecht over is)"""
    r=ruw(jobs,15+len(jobs)*.06)
    if r is not None: return r
    if len(jobs)==1: print('VAST',jobs[0],flush=True);return [(99,0,0,0,1,1)]
    h=len(jobs)//2;return run(jobs[:h])+run(jobs[h:])
def runmany(jobs,procs=None,chunk=1000,progress=False):
    parts=[jobs[i:i+chunk] for i in range(0,len(jobs),chunk)];out=[];t=time.time()
    with ThreadPool(procs or os.cpu_count()) as p:
        for k,r in enumerate(p.imap(run,parts)):
            out+=r
            if progress and k%20==0: print(k*chunk,len(jobs),round(time.time()-t),flush=True)
    return out
