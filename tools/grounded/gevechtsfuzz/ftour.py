"""Fuzzrunner: seeds -> uitslagen. gebruik: ftour.py N startseed mode(hex, of 'mix')  |  ftour.py log seed mode"""
import struct,subprocess,sys,os,re,json,time
from multiprocessing.pool import ThreadPool
from collections import Counter
W=os.environ['TOERNOOI']+'/'
JOBSZ=72
def ruw(jobs,sec):
    b=b''
    if 1:
        for s,m in jobs: b+=struct.pack('<H',m)+bytes(54)+struct.pack('<IBB5H',s&0xffffffff,0,0,0,0,0,0,0)
    try: p=subprocess.run(['qemu-arm','-B','0x100000000',W+'draaier',W+'rom.gba',W+'rom.staat']+open(W+'rom.adres').read().split(),input=b,capture_output=True,timeout=sec)
    except subprocess.TimeoutExpired: return 'TIJD',b''
    if p.returncode or len(p.stdout)!=JOBSZ*len(jobs): return 'STUK%d'%p.returncode,p.stderr
    return [struct.unpack('<BB5H',p.stdout[JOBSZ*k+60:JOBSZ*k+72]) for k in range(len(jobs))],p.stderr
def run(jobs):
    r,_=ruw(jobs,12+len(jobs)*.25)
    if not isinstance(r,str): return r
    if len(jobs)==1: return [(99,0,0,0,0,0,r)]
    h=len(jobs)//2; return run(jobs[:h])+run(jobs[h:])
if __name__=='__main__':
    SYM=[]
    for l in subprocess.run(['arm-none-eabi-nm','-n',W+'rom.elf'],capture_output=True,text=True).stdout.splitlines():
        p=l.split()
        if len(p)==3 and p[1] in 'tTrRdD' and not p[2].startswith('$'): SYM.append((int(p[0],16)&~1,p[2]))
    import bisect
    G=open(W+'rom.gba','rb').read()
    def lit(a):
        o=(a&0x1ffffff); return G[o:G.index(b'\0',o)].decode('latin1')
    K=[a for a,_ in SYM]
    def sym(a):
        i=bisect.bisect(K,a&~1)-1; return '%s+0x%x'%(SYM[i][1],(a&~1)-K[i]) if i>=0 else hex(a)
    n,start,mode=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    MIX=[3,2,0xB,0xF,0xA,0xE,0x1B,1,0,9,0xD,0x13]
    jobs=[(k*0x9E3779B1&0xffffffff,MIX[k%len(MIX)] if mode=='mix' else int(mode,16)) for k in range(start,start+n)]
    t=time.time(); parts=[jobs[i:i+100] for i in range(0,n,100)]
    with ThreadPool(4) as p: res=[x for r in p.imap(run,parts) for x in r]
    c=Counter(); ex={}; beurt=0
    for (s,m),r in zip(jobs,res):
        o,tn,a,b,mx,tt,fl=r; beurt+=tn
        if o==99: k=('VASTLOPER',fl)
        elif o in(90,91): k=({90:'FATAL',91:'ASSERT'}[o],lit(a|b<<16)+':%d'%mx)
        elif o==92: k=({90:'FATAL',91:'ASSERT',92:'LUS'}[o],sym(a|b<<16))
        elif fl==89: k=('LEK',lit(a|b<<16))
        elif fl: k=('REGEL%d'%fl,mx if fl not in(89,86,88) else a if fl==89 else 0)
        else: k=('ok',o)
        c[k]+=1; ex.setdefault(k,[]).append(('%x'%s,'%x'%m,r))
    print(len(res),'gevechten',beurt,'beurten',round(time.time()-t),'s')
    for k,v in c.most_common(60): print(v,k,ex[k][:2] if k[0]!='ok' else '')
