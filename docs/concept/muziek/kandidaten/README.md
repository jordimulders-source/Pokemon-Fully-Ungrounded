# Mogelijke nummers, ronde 1 (30 dec, wacht op Jordi)

Jordi: "ga alvast wat mogelijke nummers componeren. Begrijp dat je eerst goed research moet doen naar genres en hoe themes moeten klinken en dat je het niet kan half assen".
Regels: `../GO_NOGO.md`. Onderzoek: `../THEMA_ONDERZOEK.md`. Bron: `tools/grounded/fu_kandidaten.py` (noten), `midi/`.

Acht hele lussen, opgenomen uit de game-engine. **Niet in de ROM.** Plekken, stijlen en noten zijn voorstellen van Claude. Elk nummer wordt door iets anders gedragen.
Mamallpa's thema zit er bewust niet in: de plekken daarvoor kiest Jordi. Alle melodieën zijn nieuw geschreven; ze zijn niet tegen bestaande nummers nagezocht.

| Bestand | Plek | Stijl | Wat het draagt | Tijden |
|---|---|---|---|---|
| `wild.mp3` (0:45) | wild gevecht | chicha, 188 bpm | basriff; gitaar vraagt, orgel antwoordt | 0:03 riff · 0:08 thema · 0:18 koper · 0:28 stil, orgel en trommels · 0:33 thema terug |
| `caltura.mp3` (1:18) | La Caltura | morenada, 94 bpm | de zware stap van tuba en trommel | 0:05 hoorn, charango maakt de zin af · 0:26 koper · 0:46 klein, op straat · 0:56 iedereen |
| `route.mp3` (1:06) | eerste route | taquirari, 112 bpm | een melodie die wordt doorgegeven | 0:04 gitaar en charango · 0:21 accordeon · 0:39 even stil · 0:47 alles |
| `woestijn.mp3` (1:05) | woestijnroute | western, 100 bpm | bas en ruimte | 0:05 twee gitaren · 0:24 koor en hoorn · 0:43 gitaren in elkaar |
| `jungle.mp3` (1:03) | jungle | kawina, 126 bpm | de trommels | 0:04 bas erbij · 0:11 trombone roept, hoorn en koor antwoorden · 0:27 marimba en kalimba · 0:46 samen |
| `gym.mp3` (0:51) | gym leader | maracatu, 116 bpm (voelt als 232) | orgelriff tegen koper | 0:04 riff · 0:21 refrein · 0:37 alleen trommels en koper · 0:41 riff terug |
| `helado.mp3` (0:52) | Helado Heights | wals, 138 bpm in 3/4 | klokjes die de zin doorgeven | 0:03 klokjes · 0:13 gitaar · 0:23 sneeuw, koor · 0:34 alles samen, 0:39 voller |
| `presidente.mp3` (1:01) | el presidente | tango nuevo, 146 bpm | een thema dat zichzelf achtervolgt | 0:07 accordeon · 0:13 strijkers erbij · 0:20 feller · 0:33 stil · 0:46 achtervolging |

## Gecontroleerd
- Geen weggevallen noten; `solist_check.py` zegt bij alle acht "door". Die vangt alleen de fout "één instrument doet alles", niet of een nummer mooi is.
- `wrijving.py`: geen lange valse botsingen tussen partijen, op één zachte in de jungle na (maat 17, koor tegen bas).
- Energie van de gevechten: 6 tot 9 inzetten per seconde (wild gevecht in Emerald 6,8); de rustige middenstukken van gym en tango zakken expres naar 3.
- Rijkdom: 4,0 tot 5,5 hoorbare partijen (Emerald 5,5). Woestijn (4,0) en jungle (4,2) zijn dus het kaalst.

## Weet dit vooraf
- **Jungle:** Jordi's goedgekeurde kawina-percussie is bijna gelijk, niet helemaal: de bongo mist vijf keer de eerste tel (anders vielen er noten weg) en de shaker heeft een andere klank.
- **Gym leader:** `../../../stand/MUZIEK.md` houdt open of het goedgekeurde Battle! Trainer voor trainers of gym leaders is. Dit is een alternatief, geen vervanging.
- **La Caltura:** het OST-plan noemt ook een caporal in de geest van Los Kjarkas. Die is nog niet gemaakt.
- Eerdere versies zijn tijdens het schrijven overschreven; er zijn geen andere opnames dan deze acht.

## Oordeel Jordi
Nog geen.
