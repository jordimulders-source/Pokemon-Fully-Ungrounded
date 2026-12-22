#!/usr/bin/env python3
"""Welk instrument draagt de melodie? Per 16e de hoogste klinkende (niet-slagwerk)noot; aandeel per instrument en per
4 maten. Gebruik: python3 tools/grounded/melodie_check.py vs_regi fu_vs_mamallpa_sikuri_b   (songnaam zonder mus_).
Maatstaf uit Emerald (18 dec): de melodie wisselt elke 4-8 maten van instrument (Kyogre/Groudon: trompet, strijkers,
fluit, buisklok; Regi: PSG + hoorn/strijkers; wild: trompet 35%, strijkers 25%); fluit hooguit ±10%."""
import mido, sys, collections, re
def vg_names(song):
    cfg=open('sound/songs/midi/midi.cfg').read()
    m=re.search(r'^mus_%s\.mid:.*?-G_?(\S+)'%song,cfg,re.M); g=m.group(1)
    L=open('sound/voicegroups/%s.inc'%g).read().split('\n')
    L=[l for l in L if l.strip().startswith('voice_') and not l.strip().startswith('voice_group')]
    def nm(p):
        l=L[p]; 
        for k in ('DirectSoundWaveData_','voicegroup_'):
            if k in l: return l.split(k)[1].split(',')[0].replace('sc88pro_','').replace('_keysplit','')
        return l.split()[0].replace('voice_','')
    return nm
def ana(song):
    nm=vg_names(song); m=mido.MidiFile('sound/songs/midi/mus_%s.mid'%song); tpb=m.ticks_per_beat
    notes=[]
    for i,t in enumerate(m.tracks):
        tick=0; prog=0; on={}
        for msg in t:
            tick+=msg.time
            if msg.type=='program_change': prog=msg.program
            if msg.type=='note_on' and msg.velocity>0: on[msg.note]=(tick,prog)
            elif msg.type in('note_off','note_on') and msg.note in on:
                s,pg=on.pop(msg.note); notes.append((s,tick,msg.note,i,pg))
    end=max(n[1] for n in notes); bar=tpb*4
    share=collections.Counter(); persec=[]
    for b0 in range(0,end,bar*4):
        c=collections.Counter()
        for t in range(b0,min(end,b0+bar*4),tpb//4):
            s=[n for n in notes if n[0]<=t<n[1] and n[4]!=127 and n[4]!=0 and n[4]!=126 and n[3]!=0
               and 'noise' not in nm(n[4])]   # ruis (PSG-shaker/wind) is geen melodie
            if s:
                top=max(s,key=lambda n:n[2]); c[nm(top[4])]+=1; share[nm(top[4])]+=1
        persec.append(c.most_common(1)[0][0] if c else '-')
    tot=sum(share.values())
    print(song); print('   bovenste stem:', ', '.join('%s %d%%'%(k,100*v//tot) for k,v in share.most_common(6)))
    print('   per 4 maten:', ' | '.join(persec))
if __name__ == "__main__":
    for s in sys.argv[1:]: ana(s)
