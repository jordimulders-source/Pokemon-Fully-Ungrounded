# Muziek voor de Discogrot (gestart 27 dec)

**Jordi, letterlijk (27 dec):** "laten we een lied gaan maken voor de disco grot"; over de stijl: "Italo, space disco en pure jaren 80 disco, van die 10 min lange hits achtige nummers stijl, die 3 opties gaan we proberen".
Klassieke disco met Braziliaanse percussie was een voorstel van Claude; Jordi koos daar niet voor.

## Uitgangspunten (van Claude, uit de kaart)
- **112 bpm**: de lampen lopen op een tel van 32 frames. Of licht en beat echt gelijk lopen is nog niet getest.
- **De groove valt meteen in**, omdat de kaartmuziek na een wild gevecht waarschijnlijk opnieuw begint (nog niet nagekeken).
- De kaart heeft nu nog `MUS_GAME_CORNER`.

## Ronde 1: drie stijlen (27 dec, wacht op Jordi)
Elk 36 s, zestien maten, opgenomen uit de game. Niet in de ROM. Noten en indeling zijn van Claude.

| Clip | Drager | Opbouw |
|---|---|---|
| `italo.mp3` | synthbas in octaven + melodie op synth (a klein) | 0:00 bas, kick, tokkelfiguur; 0:09 strijkers en klokjes; 0:17 melodie |
| `space.mp3` | draaiende bas + figuur van vijf noten dat langs de tel schuift, met echo (e, dorisch) | 0:00 bas en figuur; 0:09 conga's, strijkers, vibrafoon; 0:17 ritme valt weg; 0:21 alles terug met lange synthmelodie |
| `tachtig.mp3` | band: basgitaar, ritmegitaar, strijkers, blazers (F-G-Am) | 0:00 bas, gitaar, drums; 0:09 strijkers en rhodes; 0:17 blazers antwoorden; 0:26 laatste ronde, nu met andere slotmaat |

Gemeten: 0 weggevallen noten, 0 overlopen, 4,4 / 5,7 / 4,9 hoorbare partijen (Emerald 5,5).

Schrijven: `tools/grounded/fu_disco.py`; opnemen: `MOTIEF=disco python3.11 tools/grounded/motief_opnemen.py <werkmap>` (±40 s; één vaste versterking per clip, zodat de opbouw hoorbaar blijft).
