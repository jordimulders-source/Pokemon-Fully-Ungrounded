"""laatste.py seed,mode ...: teams en de laatste 22 regels vóór de melding"""
import sys; a=sys.argv[1:]; sys.argv=['x']
import flog
for s in a:
    sd,m=s.split(',')
    r,o=flog.log(int(sd,16),int(m,16)); o=o[len(o)//1*0:]
    i=[k for k,x in enumerate(o) if x.startswith('***')]; i=i[0] if i else len(o)
    mons={}
    print('=====',s,r[0]); 
    for k in range(0,len(o)):
        if o[k].startswith('MON'): print(o[k][4:],'|',o[k+1].strip(),o[k+2].strip())
        elif k>0 and not o[k].startswith('    ') and not o[k].startswith('MON'): break
    print('\n'.join(x for x in o[max(0,i-22):i+1]+[y for y in o[i+1:] if '<-' in y][:14] if x.strip()))
