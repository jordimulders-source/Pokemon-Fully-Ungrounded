# Studie: hoe originele legendary-thema's de melodie verdelen (18 dec)

Aanleiding, Jordi (18 dec): "ik vind nog steeds dat 1 toon teveel de melodie bepaalt, er komt uiteindelijk wel meer in,
maar het is bij veel van de nummers die je maakt hetzelfde, bestudeer hoe andere originele legendary themes dat doen,
zoals de dogs, groudon, deoxys etc". Kanto-vogels niet ("die hebben geen origineel theme"); Rayquaza en Groudon zijn
hetzelfde nummer.

Bronnen (MIDI's uit de game zelf, `sound/songs/midi/`): Legendary Beasts (Crystal-versie die ongebruikt in Emerald zit,
3 stemmen), Battle! Super-Ancient Pokémon (Groudon/Kyogre/Rayquaza), Battle! Deoxys (FRLG), Battle! Regi.
Meten: `python3 tools/grounded/legendary_studie.py` (per spoor bereik, noten per maat, aandeel bovenstem).

## Noten per maat (de kern)
| Nummer | melodie-instrumenten | beweging (ostinato/arpeggio/bas) |
|---|---|---|
| Legendary Beasts | hoge melodie met lange tonen (A6, B6, D6, D7) | doorlopend arpeggio in achtsten (D4 A3 D4 E4 A4 E4 …) + basostinato 6,5/maat |
| Super-Ancient | 4 sporen tegelijk 2,0–2,6/maat: de melodie als blokakkoord in octaven + kwinten (C4/G4/C5/G5) | pauken-ostinato G2–C3 in achtsten 5,9/maat, bas 3,1 |
| Deoxys | hoorn 1,8/maat, strijkers 0,9 (lange tonen) | twee blokgolf-arpeggio's 15–17/maat, golf 9,8, bas 8,1 |
| Regi | hoorn + golf unisono (1,6/maat), strijkers als echo een tel later (canon) | twee blokgolf-ostinato's 8,2/maat (hoog, bóven de melodie), slapbas 10,5, pauken |
| **Ons, Realm Trio v3** | **gitaar 9/maat in de hoofdmelodie (snelle 16en-loopjes)** | ritmegitaar 6, bas 6,5 |

## Wat ze anders doen dan wij
1. **De melodie is traag** (1,5–2,5 noten per maat, lange tonen). De drukte zit in een **herhalend figuur eronder of
   erboven** (ostinato/arpeggio), niet in de melodie. Bij ons was het omgekeerd: de melodie was het drukste spoor,
   en één druk spoor bovenop een begeleiding klinkt als chiptune.
2. **De melodie is nooit één instrument:** Super-Ancient speelt haar als blok in vier sporen (octaven + kwinten),
   Regi in twee sporen unisono plus een echo in een derde.
3. **Elke laag heeft een eigen register en een eigen ritme:** bas (pedaal/ostinato), puls (pauken), beweging
   (arpeggio, vaak hoog), melodie (lang, midden/hoog). Daardoor hoor je een ensemble.
4. **Vaak staat het ostinato boven de melodie** (Regi, Beasts): de melodie hoeft niet de hoogste toon te zijn.

## Toepassing op het Realm Trio (v4)
- Intro (0–12 s) blijft zoals hij is (Jordi: "de intro tot aan 12 seconden vind ik wel vet").
- Melodie ±2–3 noten per maat, lange tonen, E-mineur-pentatonisch; gespeeld als blok: quena + gitaar (octaaf lager)
  + tweede gitaar een kwart daaronder (parallelle kwarten: Super-Ancient-blok én sikuri).
- Beweging: zampoña-hoquetus in 16en (links/rechts) als arpeggio-ostinato op de akkoorden, zoals de arpeggio's van
  Deoxys en Beasts.
- Puls: bas als ostinato (grondtoon-kwint), bombo als pauken (grondtoon en rand om en om), gedempte ritmegitaar.
