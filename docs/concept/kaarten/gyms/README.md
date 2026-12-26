# De acht gymgebouwen (26 dec)

Opdracht van Jordi: "zorg dat we in elke stad met een gym ook echt een gym krijgen, maak het gebouw uniek, gebaseerd op het type en de locatie, maar zorg wel dat er een gym motief in blijft zitten [...] gym leaders komen later".

- **In de ROM**, alle acht. De deuren zitten nog op slot (briefje per gym); binnenkant na de keuze van de puzzels (`docs/concept/GYMS.md`).
- **Motief (overal gelijk):** poort met rond schild, gouden rand en typeteken, geweven band, dubbele houten deur met Poké Ball, twee zuilen met een Poké Ball erop.

| Gym | Type | Stad | Gebouw |
|---|---|---|---|
| 1 | Ground | Salterra | ronde aardheuvel in drie ringen met zoutkorst, bovenin een kuil met ladder |
| 2 | Ice | Helado Heights | berghut met steil sneeuwdak, ingesloten door ijskristallen |
| 3 | Fire | San Picante | lemen hal met drie brandende ovens als torens |
| 4 | Dragon | Las Ruincas | stenen hal, dak van drakenschubben met gouden kam, drakenkoppen als trapleuning |
| 5 | Poison | Havenstad | oude stokerij van gelapte golfplaat met open vaten vol paars spul |
| 6 | Bug | Rio de Saudade | strandhal met glas en een blauwe vlinder als dak |
| 7 | Grass | Switi Moksi City | wit houten huis op baksteen, met een reuzenboom door het dak |
| 8 | Cosmic | Astrazonas | sterrenwacht: nachtblauwe planeet met gouden ring en een kijker |

Beelden: `gyms_in_de_stad.png` (zoals in de game), `gyms_vel.png` (los), alle versies: `oud.png` (vóór deze ronde), `ronde1.png`, `ronde2.png`, `ronde3.png`.

Aanpassen: `tools/concept/kaarten/gyms.py` (`gympoort` = motief, `g_*` = gebouw), daarna `spel.py` en `sielo_wereld.py` per stad.
