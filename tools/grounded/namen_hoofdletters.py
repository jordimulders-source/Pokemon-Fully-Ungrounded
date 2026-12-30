#!/usr/bin/env python3
"""Namen gewoon met een hoofdletter (Fisherman Evaristo), nooit helemaal in caps (Jordi, 25 dec).
Uitzondering: Bleb Florp en de namen van de leden blijven juist WEL in caps.
Gebruik (repo-root): python3 tools/grounded/namen_hoofdletters.py [--proef]   (--proef: alleen tonen wat er verandert)
Vaker draaien mag; sielo_wereld.py doet het vanzelf aan het eind. Geroep (zie GEROEP) en afkortingen (AFK) blijven staan."""
import re, subprocess, sys, collections, os
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
BLEB = {'BLEB', 'FLORP', 'KLUNP', 'FLOYL', 'SLUNK', 'OOUMP'}
AFK = set('PC TV TM HM TMS HMS HP PP KO OK MC GBA ID AI DJ NPC RTC ROM VIP XP EXP EV IV EVS IVS BP HQ DNA RX UFO VS SPF MB CV FNPC LV OT ATK DEF SPATK SPDEF OW ELO SOS HKO I A L R B X Y Z SE BST FU TNT USA PSN PAR SLP BRN FRZ FRB TOX UV NY RS FRLG'.split())
# Vaste namen waar een geroep-woord in zit: altijd omzetten (ook over een regeleinde heen).
VAST = ['LIANA DROP', 'EVER GRANDE', 'POKéMON NEWS', 'POKéMON TODAY', 'POKéMON FAN CLUB', 'ENERGY GURU', 'GO-GOGGLES', 'MIMIC CIRCLE', 'WINNING RIBBON', 'VICTORY RIBBON', 'VICTORY ROAD', 'BRAVO TRAINER',
        'JOIN GROUP', 'DODRIO BERRY-PICKING', 'FURY CUTTER', 'SECRET BASE', 'SECRET BASES', 'WONDER NEWS', 'POWDER JAR', 'ONE PIECE', 'HOKAGE', 'SASUKE', 'RASENGAN', 'THETANS', 'METALLICA', 'STRUGGLE', 'EXPLOSION', 'SEAGALLOP', 'FAVOR LADY', 'AWESOME TRAINER', 'ONE ISLAND', 'CLEAR BELL', 'TWO ISLAND']
# Bestanden met menuteksten: daar alles omzetten, alleen knoppen en grappen niet.
MENU = re.compile(r'src/(strings|battle_message|landmark|item_use|pokenav_match_call_data)\.c|src/data/(script_menu\.h|text/|decoration/header)')
MENU_NIET = {'SELECT', 'START', 'ANARCHY', 'DEMOCRACY', 'JESUS', 'NOT', 'NEVER', 'KO', "DON'T", 'SAVING', 'FREAK'}
KLEIN = {'OF', 'THE', 'AND', 'DE', 'IN', 'TO', 'FOR'}   # klein midden in een naam (Rio de Saudade, Sis and Bro)
GEROEP = set("""ARE IS IT'S AM WE YOU YOUR MY ME I'M HER HIS WHAT WHAT'S WHO WHO'S NOT NO YES CAN CAN'T CANNOT DON'T DO DOING DONE GO GOING SO TO TOO AT ON FOR OR THAT THIS THERE'S HERE THEN HEAR
WAS EVER NEVER ALWAYS AGAIN BE LIKE LET'S JUST ALL AN BOTH SOME SOMETHING EVERYTHING VERY MUCH TODAY NOW HI OH AH OOH UH AHEM AHCHOO KEH HA HAH GAHAHA HYUCK BZZZZ CAW AHOY CHOMP BOOM ORA MIU
YARE FUCK FUCKING CUNT HELL HALT VAMOS BRAVO CHEERS COME EAT ENTER EXIT NIGHT LIGHT YELLING LOSE WIN WINNING WON WRONG LOVE FEAR FEARS ENJOY EXPLOSION ENERGY JOIN PICKING CUTTER BELIEVE STRUGGLE SCREAMED
AWESOME AMAZING HUGE FINE FLUKE SERIOUSLY QUESTION MYSELF OMAE WA MOU SHINDEIRU NANI SHINZOU WO SASAGEYO TATAKAE AFRICA HOKAGE RASENGAN SASUKE LOST ATE SEEN FIND STOP ONE TOP OFF TURN TRUE ENABLE FOLLOWERS
SPORTS SPOLOLOLOLOLOLOLORTS METAL WINS ROW KNOCKOUT QUICK KNEECAPS SPLASHING PERSON KUT WIENER TREE TITAN
DROP CLEAR EMPTY ERROR WARNING BREAKING UPDATE UPDATES LIVE SAVING QUIETER THING WANNA BEST GIVE TOUCH PULLING STRINGS PUPPETS METALLICA TONIGHT GROOVE SHAPE DANCE GREAT FAVOR
VICTORY NEWS WAAAH SELECT START UP DOWN RUN MENU CHARGE FLUKE HAVE ALLOWED REPORT VISIT DAZE SWALLOW THETANS CIRCLE""".split())
# In de C-code staan ook knoppen en tests in caps: daar alleen deze woorden.
TERMEN = set("""TRAINER TRAINERS TRAINER'S LEADER LEADERS CHAMPION ELITE FOUR RIVAL PROF PROFESSOR OAK BIRCH MOM DAD MR MRS MT BRENDAN MAY WALLY STEVEN WALLACE NORMAN SCOTT TERRY RED LEAF
GYM GYMS CENTER MART CITY TOWN ROUTE ISLAND CAVE HOENN KANTO FRONTIER CONTEST CONTESTS SAFARI ZONE SECRET BASE BASES BATTLE TOWER DOME PALACE ARENA PYRAMID FACTORY PIKE TENT LEAGUE HALL FAME
BERRY BERRIES BALL BALLS BAG BADGE BADGES POCKET CASE BLENDER MATCH CALL MAUVILLE RUSTBORO DEWFORD SLATEPORT LAVARIDGE FALLARBOR FORTREE LILYCOVE MOSSDEEP SOOTOPOLIS EVER GRANDE PETALBURG LITTLEROOT OLDALE VERDANTURF PACIFIDLOG
ROXANNE BRAWLY WATTSON FLANNERY WINONA TATE LIZA JUAN SIDNEY PHOEBE GLACIA DRAKE DEVON STERN CAPT BRINEY AQUA MAGMA TEAM ARCHIE MAXIE GABBY TY UNION ROOM MYSTERY GIFT CABLE CLUB COLOSSEUM RECORD CORNER WIRELESS
KUNTURAY PUMAKAY YAKURAY MAMALLPA""".split())
H = 'A-ZÁÉÍÓÚÑÜ'
KOR = rf"[{H}](?:[{H}é'’]*[{H}])?(?![A-Za-zà-ÿ0-9_])"     # een woord in caps (POKéMON, FARFETCH'D)
TUS = r"(?:[ ]|\.[ ]|-|\\[nl](?:\"\s*\n\s*\.string\s+\")?|[ ]?&[ ]|, )"
REEKS = re.compile(rf"(?<![A-Za-zà-ÿÀ-Ý0-9_{{\\]){KOR}(?:{TUS}{KOR})*|(?<=\\[nlp]){KOR}(?:{TUS}{KOR})*")
def titel(w):
    if w in BLEB or w in AFK: return w
    u = w[0] + w[1:].lower()
    for x in 'PokéNav PokéBlock PokéGossip DexNav TinyMushroom DeepSea LeafGreen FireRed DynamicPunch EverGrande BoulderBadge CascadeBadge ThunderBadge RainbowBadge SoulBadge MarshBadge VolcanoBadge EarthBadge'.split():
        if u.lower().startswith(x.lower()): u = x + u[len(x):]
    for a, b in (('DeepSeaTooth', 'DEEPSEATOOTH'), ('DeepSeaScale', 'DEEPSEASCALE')):
        if w.startswith(b): u = a + u[len(a):]
    return re.sub(r"^Mc([a-z]{3,})", lambda m: 'Mc' + m[1].capitalize(), u)
def zet(tekst, mag=None, los=(), niet=None):
    """Zet elke reeks caps-woorden om, tenzij het geroep is."""
    niet = GEROEP if niet is None else niet
    def vast(m): LOG[m[0], titelreeks(m[0])] += 1; return titelreeks(m[0])
    if tekst and mag is None and not los: tekst = VASTRE.sub(vast, tekst)
    def f(m):
        r = m[0]; W = re.findall(KOR, r); echt = [w for w in W if w not in AFK and w not in BLEB]
        if tekst[m.end():m.end() + 1] == '}' or not echt: return r                        # {PLAYER}
        i = tekst.rfind('{', 0, m.start())
        if i >= 0 and '}' not in tekst[i:m.start()]: return r                               # {COLOR BLUE}
        label = tekst[m.end():m.end() + 2] in (': ', ':\\') and tekst[m.start() - 1:m.start()] in ('"', 'n', 'p', 'l')
        if not label and any(w in niet or re.search(r'([A-Z])\1\1', w) for w in echt): return r
        if not label and len(W) > len(set(W)) and len(set(W)) == 1: return r                # BALLS BALLS BALLS
        if mag is not None and not all(w in mag or w.startswith('POKé') for w in echt if w not in KLEIN): return r
        if not label and all(w in KLEIN for w in echt): return r
        n = [0]
        def g(k):
            n[0] += 1
            return k[0].lower() if n[0] > 1 and k[0] in KLEIN else titel(k[0])
        uit = re.sub(rf"(?<![A-Za-zà-ÿÀ-Ý'’\\]){KOR}|(?<=\\[nl]){KOR}", g, r)
        if uit != r: LOG[re.sub(r'\\[nl]("\s*\n\s*\.string\s+")?', ' ', r), re.sub(r'\\[nl]("\s*\n\s*\.string\s+")?', ' ', uit)] += 1
        return uit
    return REEKS.sub(f, tekst)
LOG = collections.Counter()
VASTRE = re.compile(r'(?<![A-Za-z])(?:' + '|'.join(re.escape(v).replace(r'\ ', r'(?:[ ]|\\[nl](?:"\s*\n\s*\.string\s+")?)') for v in sorted(VAST, key=len, reverse=True)) + r')(?![A-Za-z])|(?<=\\[nlp])(?:' + '|'.join(map(re.escape, VAST)) + r')(?![A-Za-z])')
def titelreeks(s): return re.sub(rf'(?<![A-Za-z\\]){KOR}|(?<=\\[nl]){KOR}', lambda k: titel(k[0]), s)
STR = re.compile(r'((?:\b_|COMPOUND_STRING)\(\s*)((?:"(?:[^"\\]|\\.)*"\s*)+)(?=\))')
def bestand(pad):
    t = open(R + pad, encoding='utf-8').read(); o = t
    if pad.endswith('.party'):
        t = re.sub(r'^Name: (.+)$', lambda m: 'Name: ' + zet(m[1], None, 1) if m[1] not in GEROEP else 'Name: ' + titel(m[1]), t, flags=re.M)
    elif pad.endswith('region_map_sections.json'):
        t = re.sub(r'("name": ")([^"]*)"', lambda m: m[1] + zet(m[2]) + '"', t)
    elif pad.startswith('data/'):
        t = re.sub(r'(?:^[ \t]*\.string[ \t]+"(?:[^"\\\n]|\\.)*"[^\n]*\n?)+', lambda m: zet(m[0]), t, flags=re.M)
    elif pad == 'src/battle_main.c':
        t = re.sub(r'(\[TRAINER_CLASS_\w+\] = \{ _\(")([^"]*)"', lambda m: m[1] + zet(m[2]) + '"', t)
        t = STR.sub(lambda m: m[1] + zet(m[2], TERMEN), t)
    elif MENU.match(pad):
        t = STR.sub(lambda m: m[1] + zet(m[2], None, 1, MENU_NIET), t)
    else:
        t = re.sub(r'(\.trainerName = _\(")([^"]*)"', lambda m: m[1] + zet(m[2]) + '"', t)
        t = STR.sub(lambda m: m[1] + zet(m[2], TERMEN), t)
    if t != o and '--proef' not in sys.argv: open(R + pad, 'w', encoding='utf-8').write(t)
    return t != o
UIT = re.compile(r'frlg|debug\.|test_pory|easy_chat|union_room|graphics|berry_fix|mystery_event|debug_trainers', re.I)
if __name__ == '__main__':
    L = subprocess.check_output(['git', 'ls-files', 'data', 'src'], text=True, cwd=R).split()
    L = [p for p in L if re.search(r'\.(inc|s|c|h|party|pory)$|region_map_sections\.json$', p) and not UIT.search(p)]
    n = sum(bestand(p) for p in L)
    for (a, b), k in LOG.most_common() if '-v' in sys.argv else []: print(f'{k}x {a} -> {b}')
    print(f'{n} bestanden, {sum(LOG.values())} namen omgezet')
