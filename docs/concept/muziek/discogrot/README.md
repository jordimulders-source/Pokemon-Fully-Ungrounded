# Muziek voor de Discogrot (gestart 27 dec)

**Jordi, letterlijk (27 dec):** "laten we een lied gaan maken voor de disco grot"; over de stijl: "Italo, space disco en pure jaren 80 disco, van die 10 min lange hits achtige nummers stijl, die 3 opties gaan we proberen".
Klassieke disco met Braziliaanse percussie was een voorstel van Claude; Jordi koos daar niet voor.

## Uitgangspunten (van Claude, uit de kaart)
- **112 bpm**: de lampen lopen op een tel van 32 frames. Of licht en beat echt gelijk lopen is nog niet getest.
- **De groove valt meteen in**, omdat de kaartmuziek na een wild gevecht waarschijnlijk opnieuw begint (nog niet nagekeken).
- De kaart heeft nu nog `MUS_GAME_CORNER`.

## Ronde 2: zelfde stijlen, geen solist (27 dec, wacht op Jordi)
**Jordi over ronde 1:** "je doet weer hetzelfde als altijd, weer een instrument de hele melodie laten bepalen". Klopt met de noten: in Italo en space speelde de synthtokkel 256 noten zonder pauze, daarna zong één synth;
in de 80s-clip zongen de strijkers twaalf maten door. Nu is de bas een riff en heeft elke andere partij een kort eigen figuur met pauzes.

| Clip | Wie doet wat | Tijden |
|---|---|---|
| `italo2.mp3` (36 s) | lopende octaafbas, synthakkoorden als riff, klokjes in de gaten, trage strijkers ertegenin | 0:17 middenstuk: koor vraagt, tokkel antwoordt; 0:26 alles samen |
| `space2.mp3` (36 s) | figuren van verschillende lengte schuiven langs elkaar (tokkel om de 6 zestienden, marimba om de 10); vibrafoon roept, synth antwoordt | 0:17 stilte; 0:21 terug |
| `tachtig2.mp3` (45 s) | groove; strijkers, rhodes en blazers zeggen om de beurt iets | 0:17 break met alleen bas, drums, conga's en korte antwoorden; 0:26 blazers terug; 0:34 trage strijkers tegen de blazers in |

Controle: `solist_check.py` (nieuw; het opnamescript weigert afgekeurde clips). De drempels zijn afgesteld op ronde 1, die hij nu alle drie afkeurt.

## Ronde 1: drie stijlen (27 dec, afgekeurd)
Elk 36 s, zestien maten, opgenomen uit de game. Niet in de ROM. Noten en indeling zijn van Claude.

| Clip | Drager | Opbouw |
|---|---|---|
| `italo.mp3` | synthbas in octaven + melodie op synth (a klein) | 0:00 bas, kick, tokkelfiguur; 0:09 strijkers en klokjes; 0:17 melodie |
| `space.mp3` | draaiende bas + figuur van vijf noten dat langs de tel schuift, met echo (e, dorisch) | 0:00 bas en figuur; 0:09 conga's, strijkers, vibrafoon; 0:17 ritme valt weg; 0:21 alles terug met lange synthmelodie |
| `tachtig.mp3` | band: basgitaar, ritmegitaar, strijkers, blazers (F-G-Am) | 0:00 bas, gitaar, drums; 0:09 strijkers en rhodes; 0:17 blazers antwoorden; 0:26 laatste ronde, nu met andere slotmaat |

Gemeten: 0 weggevallen noten, 0 overlopen, 4,4 / 5,7 / 4,9 hoorbare partijen (Emerald 5,5).

Schrijven: `tools/grounded/fu_disco.py`; opnemen: `MOTIEF=disco python3.11 tools/grounded/motief_opnemen.py <werkmap>` (±40 s; één vaste versterking per clip, zodat de opbouw hoorbaar blijft).
