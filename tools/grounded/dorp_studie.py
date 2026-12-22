#!/usr/bin/env python3
import mido,sys,collections
"""Vergelijk de opbouw van (dorps)nummers: tempo, lus, en per spoor bereik, noten per maat, stappen/sprongen en hoeveel
maten en ritmes uniek zijn. Gebruik: python3.11 tools/grounded/dorp_studie.py k|v <song zonder mus_> ...  (v = ook alle noten)"""
N='C C# D Eb E F F# G Ab A Bb B'.split()
nm=lambda n:N[n%12]+str(n//12-1)
for s in sys.argv[2:]:
    m=mido.MidiFile(f'sound/songs/midi/mus_{s}.mid');tpb=m.ticks_per_beat
    bpm=None;loop=[0,0];ts='4/4';tr=[]
    for t in m.tracks:
        T=0;on={};no=[];pr=[]
        for e in t:
            T+=e.time
            if e.type=='set_tempo' and bpm is None:bpm=mido.tempo2bpm(e.tempo)
            if e.type=='time_signature':ts=f'{e.numerator}/{e.denominator}'
            if e.type in('marker','text','cue_marker'):
                x=e.text.strip()
                if x=='[':loop[0]=T
                if x==']':loop[1]=T
            if e.type=='program_change':pr.append(e.program)
            if e.type=='note_on' and e.velocity:on[e.note]=(T,e.velocity)
            elif e.type in('note_off','note_on') and e.note in on:
                a,v=on.pop(e.note);no.append((a,T,e.note,v))
        if no:tr.append((pr,sorted(no)))
    n,d=map(int,ts.split('/'));bar=tpb*4*n//d;end=loop[1] or max(x[1] for p,l in tr for x in l)
    print(f'\n== {s} {bpm:.0f}bpm {ts} lus {loop[0]/bar:.1f}-{end/bar:.1f} maten = {(end-loop[0])/tpb*60/bpm:.0f}s')
    for i,(pr,no) in enumerate(tr):
        nb=end/bar;act=len({x[0]//bar for x in no})
        st=[abs(b[2]-a[2]) for a,b in zip(no,no[1:]) if b[0]!=a[0]]
        cell=collections.Counter()
        for b in range(int(nb)):
            k=tuple((x[0]%bar,x[2]) for x in no if x[0]//bar==b)
            if k:cell[k]+=1
        rh=len({tuple(x[0] for x in k) for k in cell})
        print(f' {i:2} pr{pr} {nm(min(x[2] for x in no))}-{nm(max(x[2] for x in no))} maten {act}/{nb:.0f} n/maat {len(no)/act:.1f} stap<=2:{100*sum(q<=2 for q in st)//max(1,len(st))}% sprong>5:{100*sum(q>5 for q in st)//max(1,len(st))}% unieke maten {len(cell)} ritmes {rh} vel {sum(x[3] for x in no)//len(no)}')
        if sys.argv[1]=='v':
            for b in range(0,int(nb)):
                k=[x for x in no if x[0]//bar==b]
                if k and len(k)<14:print('     m%d '%b+' '.join(f'{nm(x[2])}@{(x[0]%bar)/tpb*2:g}:{(x[1]-x[0])/tpb*2:.1f}' for x in k))
