# Ruimtebegroting (26 dec, bijgewerkt 30 dec)

**Stand 30 dec: gebruikt 19,0 MB, vrij 13,0 MB**, na de opruiming (oude tilesets, oude Pokémon-muziek, afgevallen versies; 2,9 MB). Nog te doen volgens de schatting van 30 dec, zonder muziek: 5,2 tot 5,6 MB (kaarten 2,3; ±30 Pokémon 0,5 tot 0,9; overgangen, intro's, dialogen en trainers 1,0; gymfinales en achtergronden 0,9; altijd leeg 0,5). **Er blijft dus ±7 MB over voor muziek.** De tabel hieronder is de verdeling van 26 dec.

**31 dec: vrij 12,5 MB** (na nieuwe kaarten en sprites). De ongebruikte Hoenn- en Kanto-personages zijn eruit (0,17 MB; Jordi: "personages eruit idd"). Nog mogelijk als het echt krap wordt: Pokémon-iconen comprimeren (±0,4 MB, kan de pc-boxen trager maken).

**Jordi:** "houd er rekening mee qua budget met wat er nog ook moet komen, qua schatting, plus dat we qua muziek ook echt nog heel veel vets en origineels gaan maken"; "qua pokemon zullen er maar max 40 nog bij komen nieuwe"; "40 is geen harde grens hoor, maar dat is wat ik denk".

ROM 32 MB. **Gebruikt 20,44 MB, vrij 11,56 MB** (met Canopia (Kruinwoud) erin). Opnieuw meten: `make -j8`, dan `python3 tools/grounded/ruimte.py`.

## Verdeling van wat vrij is
| Pot | MB | Waar het voor is | Hoe geschat |
|---|---|---|---|
| **Muziek (vast)** | **4,0** | ±60 nieuwe nummers met veel eigen instrumenten | 60 × ±10 KB = 0,6 MB aan noten; 3,4 MB aan samples, meer dan alle samples van nu samen (2,4 MB) |
| Kaarten: nieuw | 1,1 | ±20 grote kaarten (jungle en optionele plekken) | gemeten: ±53 KB per grote kaart |
| Kaarten: bestaande verbeteren | 1,8 | de beta-kaarten naar het niveau van Canopia, plus binnenruimtes | nu 2,5 MB voor 77 kaarten; naar ±53 KB per kaart, plus ruimte voor interieurs |
| Pokémon | 1,2 | 40 nieuwe, met speling tot ±60 | gemeten: ±17 KB per stuk (cry 13,7; graphics 2,7; data ±1); 40 = 0,7 MB. Extra voor overworlds en eigen move-animaties |
| Gevechtsintro's en films | 1,2 | ±6 grote (League, el presidente, grote momenten) | 180–220 KB per film-intro; een intro van vormen en paletten kost veel minder |
| Trainers, verhaal, achtergronden, menu's | 0,9 | sprites, dialogen, scripts, gevechtsachtergronden | schatting, niet gemeten |
| **Niet ingedeeld** | **1,36** | tegenvallers; hiervan blijft 0,5 MB altijd leeg (doel van Jordi: minstens 512 KB vrij bij de 1.0) | |
| **Totaal** | **11,56** | | |

## Tussenstand vóór de opruiming (30 dec, gemeten: 22,12 MB gebruikt, 9,88 MB vrij)
Vraag van Jordi: past alles nog met de gymfinales, "mogelijk nog 30 pokemon erbij, extra maps, veel muziek [...] transitie schermen, dialogen en nieuwe trainers"?

| Nog te komen | MB | Basis |
|---|---|---|
| Muziek (vaste pot) | 4,0 | hierboven |
| Kaarten | ±2,3 | pot van 2,9, er is sinds 26 dec ±0,6 van gebruikt |
| 30 Pokémon | 0,5-0,9 | ±17 KB per stuk, plus overworlds en move-animaties |
| Intro's, overgangen, trainers, dialogen | ±1,0 | schatting |
| Zeven gymfinales en achtergronden reeks 3 | ±0,9 | 105 KB per finale, 5-7 KB per achtergrond |
| Altijd leeg | 0,5 | doel bij de 1.0 |
| **Samen** | **9,2-9,6** | past, met weinig speling |

**Muziek beslist het:** de twee nummers van Bleb Florp kosten samen ±575 KB (noten 24, eigen klanken 550). Bij 4 MB passen er ±7 van zulke klanksets, of ±60 nummers van gemiddeld ±65 KB die klanken delen.

## Regels
- De muziekpot is vast: kaarten, intro's en Pokémon mogen er niet uit eten. Andersom mag muziek wel uit "niet ingedeeld".
- Loopt een pot leeg, dan eerst melden en schuiven, niet stil doorgaan.
- Per nieuw nummer geldt niet het aantal noten maar het aantal nieuwe samples als kosten: noten 2–14 KB, een sample 25–115 KB. Samples die meer nummers delen zijn het beste koopje.

## Correctie
Claude zei eerder dat een kaart 5–15 KB kost. **Dat klopt niet voor deze kaarten:** het getal komt uit Ungrounded, waar kaarten dezelfde tegels deelden. Een grote kaart met eigen tegels kost ±53 KB (tegels ±20, metatiles 16, indeling 14, rest 3).

## Waar het nu in zit
Cries 4,6 MB · samples 2,4 · tegels van kaarten 2,0 · muzieknoten 1,4 · frontsprites 0,75 · iconen 0,73 · kaartindeling 0,59 · overworlds 0,51 · ruggen 0,43 · de rest is code, tekst, animaties en overige graphics.
