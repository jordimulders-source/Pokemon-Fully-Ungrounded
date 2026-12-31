#!/usr/bin/env python3
"""Bepaalt welke Hoenn- en Kanto-personages (Brock, Flannery, Red...) uit de game-ROM mogen en schrijft
src/data/personages_weg.h (een #define per plaatje dat eruit valt).

Alleen de personages in FOTO en OW hieronder kunnen eruit vallen, en alleen zolang niets ze gebruikt. Zet je er een
in trainers.party, een kaart, een script of C-code, dan komt hij bij de volgende `make` vanzelf terug.
In de battle sim en in `make check` blijven ze altijd (de Ungrounded-teams en de tests gebruiken ze).
De Makefile draait dit script vanzelf; het schrijft alleen bij een wijziging. Handmatig: personages_keep.py [-v]
"""
import os, re, sys

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = 'src/data/personages_weg.h'
FOTO = '''MAY RED LEAF RS_BRENDAN RS_MAY WALLY POKEDUDE OLD_MAN ELITE_FOUR_SIDNEY ELITE_FOUR_PHOEBE ELITE_FOUR_GLACIA
ELITE_FOUR_DRAKE LEADER_ROXANNE LEADER_BRAWLY LEADER_WATTSON LEADER_FLANNERY LEADER_NORMAN LEADER_WINONA
LEADER_TATE_AND_LIZA LEADER_JUAN CHAMPION_WALLACE SALON_MAIDEN_ANABEL DOME_ACE_TUCKER PALACE_MAVEN_SPENSER
ARENA_TYCOON_GRETA FACTORY_HEAD_NOLAND PIKE_QUEEN_LUCY PYRAMID_KING_BRANDON RIVAL_EARLY_FRLG RIVAL_LATE_FRLG
CHAMPION_RIVAL_FRLG ELITE_FOUR_LORELEI_FRLG ELITE_FOUR_BRUNO_FRLG ELITE_FOUR_AGATHA_FRLG ELITE_FOUR_LANCE_FRLG
LEADER_BROCK_FRLG LEADER_MISTY_FRLG LEADER_LT_SURGE_FRLG LEADER_ERIKA_FRLG LEADER_KOGA_FRLG LEADER_BLAINE_FRLG
LEADER_SABRINA_FRLG PROFESSOR_OAK_FRLG'''.split()
OW = '''PROF_BIRCH ANABEL TUCKER GRETA SPENSER NOLAND LUCY BRANDON SIDNEY PHOEBE GLACIA DRAKE ROXANNE BRAWLY WATTSON
FLANNERY NORMAN WINONA LIZA TATE WALLACE JUAN SCOTT ZINNIA WALLY RED LEAF PROF_OAK BLUE LANCE AGATHA LORELEI BRUNO
BROCK MISTY LT_SURGE ERIKA KOGA SABRINA BLAINE'''.split()
# Code die een personage noemt maar in Sielo nooit draait (link met FRLG/RS, vangles, debugvolger) of alleen tabellen.
NIET_TELLEN = {
    OUT, 'src/data/graphics/trainers.h', 'src/data/pokemon/trainer_class_lookups.h', 'src/data/trainers_frlg.h',
    'src/data/trainers_frlg.party', 'include/constants/trainers.h', 'include/constants/event_objects.h',
    'src/battle_controller_opponent.c', 'src/battle_controller_recorded_opponent.c', 'src/battle_controller_wally.c',
    'src/battle_controller_oak_old_man.c', 'src/reshow_battle_screen.c', 'src/trainer.c', 'src/field_player_avatar.c',
    'src/debug.c',
}
NIET_TELLEN_MAP = ('src/data/battle_sim/', 'src/data/object_events/')
VANGLES = {'StartWallyTutorialBattle': 'WALLY', 'StartOldManTutorialBattle': 'OLD_MAN'}


def gebruikt():
    foto, ow = set(), set()
    for top in ('data', 'src', 'include'):
        for root, _, files in os.walk(os.path.join(REPO, top)):
            for f in files:
                if not f.endswith(('.json', '.inc', '.s', '.pory', '.c', '.h', '.party')):
                    continue
                p = os.path.join(root, f)
                rel = os.path.relpath(p, REPO)
                if rel in NIET_TELLEN or rel.startswith(NIET_TELLEN_MAP):
                    continue
                s = open(p, encoding='utf-8', errors='ignore').read()
                if f.endswith('.party'):
                    foto |= {re.sub(r'\W+', '_', n.strip()).upper() for n in re.findall(r'^Pic:(.*)$', s, re.M)}
                if f.endswith(('.c', '.h')):
                    s = re.sub(r'//[^\n]*', '', s)
                foto |= set(re.findall(r'\bTRAINER_PIC_(\w+)', s))
                ow |= set(re.findall(r'\bOBJ_EVENT_GFX_(\w+)', s))
                if top == 'data' and rel != 'data/specials.inc':
                    foto |= {n for k, n in VANGLES.items() if k in s}
    return foto, ow


def main():
    foto, ow = gebruikt()
    weg = [f'FOTO_WEG_{n}' for n in FOTO if n not in foto] + [f'OW_WEG_{n}' for n in OW if n not in ow]
    text = '\n'.join(['// Gegenereerd door tools/grounded/personages_keep.py: niet met de hand bewerken.',
                      '// Hoenn- en Kanto-personages die nergens voorkomen en dus niet in de game-ROM gaan.',
                      '#ifndef GUARD_PERSONAGES_WEG_H', '#define GUARD_PERSONAGES_WEG_H', '',
                      '#if !BATTLE_SIM && !TESTING'] + [f'#define {n}' for n in weg] +
                     ['#endif', '', '#endif // GUARD_PERSONAGES_WEG_H', ''])
    out = os.path.join(REPO, OUT)
    if not os.path.exists(out) or open(out).read() != text:
        open(out, 'w').write(text)
        print(f'personages_keep.py: {len(weg)} plaatjes van ongebruikte personages uit de ROM -> {OUT}')
    if '-v' in sys.argv:
        print('blijft (in gebruik):', [n for n in FOTO if n in foto], [n for n in OW if n in ow])


if __name__ == '__main__':
    main()
