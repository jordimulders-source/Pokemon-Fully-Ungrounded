# Hoe dorpen in Hoenn hun nummer opbouwen (22 dec)
Aanleiding, Jordi over het bossa nova-dorp v1: "mooie instrumenten, maar het nummer lijkt een beetje richtingloos, vanaf 36 sec is
er ook weer een toon die teveel melodie wil spelen, waardoor het nummer een beetje de mellowheid verliest die bossa nova hoort te
hebben, vergelijk ook eens hoe dorpjes in hoenn zo'n nummer maken?". Gemeten met `tools/grounded/dorp_studie.py` op de MIDI's in de repo.

| | Verdanturf | Littleroot | Oldale | Bossa v1 | Bossa v2 |
|---|---|---|---|---|---|
| Lus | 16 maten, 46 s | 24 maten, 53 s | 16 maten, 38 s | 32 maten, 58 s | 36 maten, 70 s |
| Melodie in stapjes (≤ 2 halve tonen) | 57-87% | 58-72% | 62% | 36-44% | 61-70% |
| Melodiestemmen: noten per maat | 5-8 | 6 | 3-5 | 4 + 4 tegelijk | 3 |

- **Eén ritme draagt het hele nummer.** Verdanturf: opmaat van drie korte noten, een lange, twee stapjes, een lange. Bijna elke
  maat heeft die vorm, ook in het tweede deel; alleen de tonen veranderen. Dat geeft richting. Bossa v1 had drie losse thema's.
- **De bas wijst de weg.** Eerste maten van Verdanturf: D, C#, B, Bb, A, G#, G, E: een dalende lijn onder het thema.
- **Eén toonsoort.** Kleurtonen zitten in de bas of begeleiding, het thema blijft in de toonladder. Bossa v1 week in het middendeel
  bijna elke maat uit.
- **De melodie wisselt halverwege een zin van instrument** (piano, strijkers, fluit) en heeft een heel zachte onderstem.

**Gedaan in v2:** één motief in alle delen, bas die een octaaf afdaalt (D C# B A G F# E A), middendeel stiller dan het thema (motief laag op
gitaar, vibrafoon antwoordt alleen in de rust, geen rimclick of kick), daarna het thema terug, vier maten adem vóór de lus.
