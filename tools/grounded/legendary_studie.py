#!/usr/bin/env python3
"""Studie (18 dec): legendary-thema's uit de game per spoor uitpluizen (bereik, noten per maat, wie de bovenstem heeft).
Originelen: raw.githubusercontent.com/pret/pokeemerald/master/sound/songs/midi/<naam>.mid in de map O hieronder zetten
(in deze repo zijn ze gelijk). Gebruik: python3 tools/grounded/legendary_studie.py"""
import mido, re, os, collections, sys
O='sound/songs/midi/'
SONGS=[('Legendary Beasts (Crystal, in Emerald)','mus_c_vs_legend_beast','dummy'),('Kyogre/Groudon/Rayquaza','mus_vs_kyogre_groudon','vs_kyogre_groudon'),
       ('Deoxys (FRLG)','mus_rg_vs_deoxys','rg_vs_deoxys'),('Regi','mus_vs_regi','vs_regi'),('ONS Realm Trio v3','mus_fu_vs_trio','fu')]
def voices(vg):
    out=[]
    for line in open('sound/voicegroups/%s.inc'%vg):
        line=line.strip()
        if line.startswith('voice_') and not line.startswith('voice_group'):
            smp=re.search(r'DirectSoundWaveData_(\w+)|voicegroup_(\w+)',line)
            out.append((smp.group(1) or smp.group(2)) if smp else line.split()[0].replace('voice_',''))
    return out
def nm(n): return ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'][n%12]+str(n//12-1)
def load(path):
    m=mido.MidiFile(path); parts=collections.defaultdict(list); prog={}
    for t in m.tracks:
        tick=0; on={}
        for msg in t:
            tick+=msg.time
            if msg.type=='program_change': prog[msg.channel]=msg.program
            if msg.type=='note_on' and msg.velocity>0: on[(msg.channel,msg.note)]=tick
            elif msg.type in('note_off','note_on') and (getattr(msg,'channel',-1),getattr(msg,'note',-1)) in on:
                s=on.pop((msg.channel,msg.note)); parts[msg.channel].append((s,tick,msg.note))
    return m.ticks_per_beat,parts,prog
def bars_of(song):
    tpb,parts,prog=load(song); st=tpb//4
    return tpb,parts,prog,st
for title,name,vg in SONGS:
    path=(O if os.path.exists(O+name+'.mid') else 'sound/songs/midi/')+name+'.mid'
    tpb,parts,prog,st=bars_of(path); V=voices(vg); bar=tpb*4
    info={}
    for ch,ns in sorted(parts.items()):
        p=prog.get(ch,0); inst=V[p] if p<len(V) else str(p)
        drum=('drum' in inst) or ('noise' in inst)
        info[ch]=dict(inst='%d:%s'%(p,inst[:30]),drum=drum,ns=sorted(ns))
    P={c:i for c,i in info.items() if not i['drum']}
    end=max(e for i in info.values() for _,e,_ in i['ns']); G=end//st+1
    grid={c:[None]*G for c in P}
    for c,i in P.items():
        for s,e,n in i['ns']:
            for g in range(s//st,max(s//st+1,e//st)):
                if g<G: grid[c][g]=max(n,grid[c][g] or 0)
    topseq=[]; act=[]
    for g in range(G):
        cur=[(grid[c][g],c) for c in P if grid[c][g]]
        act.append(len(cur)); topseq.append(max(cur)[1] if cur else None)
    nb=G*st//bar
    per_bar=[collections.Counter(topseq[b*16:(b+1)*16]).most_common(1)[0][0] for b in range(nb)]
    print('\n### %s  (%s, %d maten, gem. %.1f toonhoogte-sporen tegelijk)'%(title,name,nb,sum(act)/len(act)))
    print('  bovenstem per maat (kanaal):', ''.join('%x'%c if c is not None else '.' for c in per_bar))
    for c,i in info.items():
        ns=i['ns']; lo=min(n for _,_,n in ns); hi=max(n for _,_,n in ns)
        dur=sum(e-s for s,e,_ in ns)/len(ns)/st
        topshare=sum(1 for x in topseq if x==c)/max(1,sum(1 for x in topseq if x is not None))
        # samenval met bovenstem: noten die starten op een tik waar de bovenstem (ander kanaal) ook start
        print('  kan %x %-34s %-9s %4d nt  gem %.1f/16e  boven %3d%%'%(c,i['inst'],'drum' if i['drum'] else nm(lo)+'-'+nm(hi),len(ns),dur,100*topshare))
