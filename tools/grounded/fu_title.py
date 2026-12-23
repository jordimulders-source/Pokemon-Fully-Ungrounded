#!/usr/bin/env python3
"""Titelthema van Sielo: mus_title (Emerald) noot voor noot, met een lichte Zuid-Amerikaanse tint (Jordi, 23 dec: "gewoon de instrumenten
iets meer in het zuid amerikaanse thema", "alleen een lichte tint ervan vervangen, het moet echt duidelijk de pokemon theme blijven").
Alleen drie begeleidende klanken wisselen: piano -> charango, harp -> nylongitaar, fluit -> quena. Melodie, koper, strijkers, bas en
slagwerk blijven het origineel. Maakt sound/songs/midi/mus_fu_title.mid en sound/voicegroups/fu_title.inc.
Gebruik: python3 tools/grounded/fu_title.py"""
import os
import mido
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
# (spoor, oude klank) -> (nieuwe klank, regel in de voicegroup, volume t.o.v. het origineel; gemeten op gelijke luidheid)
SWAP = {(1, 1): (25, 'voice_keysplit voicegroup_fu_charango_keysplit, keysplit_fu_s70', 3.0),
        (2, 46): (24, 'voice_keysplit voicegroup_fu_nylon_keysplit, keysplit_fu_s58', 1.0),
        (2, 73): (74, 'voice_keysplit voicegroup_fu_schoon_quena_keysplit, keysplit_fu_s75', 0.75)}


def louder(t, i):
    """Versterking boven 1: het spoorvolume (CC7) omhoog zolang de nieuwe klank speelt, daarna terug naar wat het was."""
    gains = {g[0]: g[2] for (j, _), g in SWAP.items() if j == i}
    gain, vol, k = 1.0, 100, 0
    while k < len(t):
        x = t[k]
        if x.type == 'control_change' and x.control == 7:
            vol = x.value
            t[k] = x.copy(value=min(127, round(vol * gain)))
        elif x.type == 'program_change':
            gain = gains.get(x.program, 1.0)
            t.insert(k + 1, mido.Message('control_change', channel=x.channel, control=7, value=min(127, round(vol * gain))))
            k += 1
        k += 1


def main():
    m = mido.MidiFile(f'{REPO}/sound/songs/midi/mus_title.mid')
    for i, t in enumerate(m.tracks):
        gain = 1.0
        for k, x in enumerate(t):
            if x.type == 'program_change':
                new = SWAP.get((i, x.program))
                gain = new[2] if new else 1.0
                if new:
                    t[k] = x.copy(program=new[0])
            elif x.type == 'note_on' and x.velocity and gain < 1.0:
                t[k] = x.copy(velocity=max(1, min(127, round(x.velocity * gain))))
        if any(j == i and g[2] > 1 for (j, _), g in SWAP.items()):
            louder(t, i)
    m.save(f'{REPO}/sound/songs/midi/mus_fu_title.mid')
    v = open(f'{REPO}/sound/voicegroups/title.inc').read().rstrip('\n').split('\n')
    v[0] = '@ Gemaakt door tools/grounded/fu_title.py: de voicegroup van mus_title met drie Zuid-Amerikaanse klanken.\nvoice_group fu_title'
    for new, line, _ in SWAP.values():
        v[new + 1] = f'\t{line}  @ {new}'
    open(f'{REPO}/sound/voicegroups/fu_title.inc', 'w').write('\n'.join(v) + '\n')


if __name__ == '__main__':
    main()
