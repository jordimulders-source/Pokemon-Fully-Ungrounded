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
| 5 | Poison | Malos Aires (Havenstad) | oude stokerij van gelapte golfplaat met open vaten vol paars spul |
| 6 | Bug | Rio de Saudade | het hoofd van Heracross als strandhal: de poort is zijn mond, de hoorn steekt boven de stad uit |
| 7 | Grass | Switi Moksi City | wit houten huis op baksteen, met een reuzenboom door het dak |
| 8 | Cosmic | Astrazonas | sterrenwacht: nachtblauwe planeet met gouden ring en een kijker |

Beelden: `gyms_in_de_stad.png` (zoals in de game), `gyms_vel.png` (los), alle versies: `oud.png` (vóór deze ronde), `ronde1.png` t/m `ronde3.png` (klein en plat), `ronde4.png` t/m `ronde6.png` (groot; vlinder, daarna Heracross met heel lijf).

Aanpassen: `tools/concept/kaarten/gyms.py` (`gympoort` = motief, `g_*` = gebouw), daarna `spel.py` en `sielo_wereld.py` per stad.

## Ronde 2: groter en met echt volume (26 dec)
Jordi over ronde 1: "de gebouwen zien er goed uit, maar lijken wat klein, voor het detail dat erin zit en nog allemaal niet even goed 3d", "het mogen echte blikvangers zijn".
- **Alle acht opnieuw** als ruimtelijke vorm (`tools/concept/kaarten/ruimtelijk.py`: licht, slagschaduw en contour komen uit de vorm), nu 11 tot 13 cellen breed. Motief ongewijzigd.
- **Vlinder eruit** ("een vlinder zo bouwen in een pokemon game lijkt onnodig", "misschien een andere pokemon?"): Heracross, recht van voren ("frontaal"). Met heel lijf was het "uncanny dat zijn lichaam zo groot is tov zijn hoofd"; "het gebouw kan ook gewoon zijn hoofd worden". Hoorn, vork, voelsprieten en ogen vergeleken met de plaatjes van Jordi.
- **Verhuisd** ("zet ze anders op een andere plek he"): Rio de Saudade (eigen plein in het midden) en Switi Moksi City (linksonder aan de weg, tegen de bomen).
- **Minder soorten huizen, in de stijl van de gym** (Jordi: de gym gaat voor bij de tegellimiet, "liefste minder verschillende huizen dan", "of de huizen meenemen in de stijl van een gym"): `wijkhuis()` in `gyms.py`. Malos Aires: golfplaathuizen in twee kleuren plus flats, in plaats van zes soorten. Rio de Saudade: strandhuisjes met een schilddak in twee kleuren. Switi Moksi City: houten huizen plus hutten, in plaats van acht soorten.
- **Controle:** geen gebouw raakt de rand van zijn tekening (dus niets afgekapt), alle acht de deuren in de emulator bereikt.
