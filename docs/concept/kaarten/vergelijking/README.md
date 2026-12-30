# Sielo naast andere Pokémon-games: plan (27 dec)
**Opdracht (Jordi, letterlijk):** "Ga eens met een stel agents kijken naar maplocaties en hoe de maps eruit zien, vooral routes en dungeons tov andere pokemon games, mag best afwijken, maar op een leuek uitdagende manier. Niet op een Ai gegenereerde manier. En het moet niet allemaal hetzelfde zijn, er moet juist veel variatie in zitten je moet continu beloond worden voor exploreren en dat moet zelf dus ook leuk zijn"

**Alles hier is een voorstel van Claude; Jordi heeft er nog niets van gekozen en de game is niet veranderd.** Beeld in één oogopslag: `vergelijking.png` (Hoenn, Sielo nu en de schetsen op dezelfde schaal).

| Verslag | Over |
|---|---|
| `ROUTES.md` | vorm en spel van elke route, zes schetsen (`schets_*.png`), een bouwbeschrijving voor de rest |
| `DUNGEONS_VERGELIJKING.md` | alle dungeons, drie herontwerpen (`dungeon_*.png`) |
| `EXPLORATIE.md` | wat er te vinden is, invulling per gebied |
| `LIGGING.md` | hoe de wereld in elkaar zit, lengte per verbinding |

## Wat er mis is
| Gemeten | Sielo | Hoenn (Ungrounded-versie) |
|---|---|---|
| Maat van een route | bijna altijd ±75×62 | 20×20 tot 140×20 en 40×140 |
| Verplicht gras op de kortste weg | 0 op alle 26 nagerekende routes | meestal 5 tot 24 passen (Route 120: 0) |
| Loopcellen per vondst | 668 | 108 |
| Vondsten die je vanaf het pad ziet | 16% | 47% |
| Verborgen items | 0 | 45 op 17 landroutes |
| Richels | alleen Canopia (Kruinwoud) | op de meeste landroutes |
| Trainers in alle dungeons samen | 2 | per grot 0 tot 6 per verdieping |

De oorzaak zit in de bouwer (`bouwer.py`): een klif loopt altijd over de hele breedte, er staat altijd een dikke boomrand om de kaart, gras ligt expres naast het pad en items expres zo ver mogelijk weg. Hoenn hakt een vorm uit een dichte massa; Sielo is een open veld met losse bomen.

## Wat het moet worden
1. **Elke route een eigen maat en vorm.** Nevado Pass is een klim met haarspelden en glijbanen terug, Poncho Pass (Hoge pas) een smalle graat boven de mist, de woestijn heeft geen pad. En er zitten bewust korte, gewone routes tussen.
2. **Dungeons worden plekken.** De puzzels blijven grotendeels, maar er komen wanden, kamers en iemand of iets dat er wacht. Shroomville (Zwammenrijk) raakt zijn verplichte puzzel kwijt.
3. **Eén vraag per vondst: waarom ligt dit hier?** Geen vast recept. De "vier afspraken voor elke optionele plek" in `WERELDPLAN.md` vervallen als Jordi het eens is: twee van de vier verslagen wijzen ze aan als recept waardoor alles op elkaar gaat lijken.
4. **Het grootste moment ligt er al:** vanuit de jungle omhoog klimmen en onder in La Caltura uitkomen. Nu merkt niemand het.

## Waar de verslagen elkaar tegenspreken, en wat ik kies
| Punt | Keuze |
|---|---|
| Tango Coast (Kustpad): 110×26 (ligging) of 124×42 met twee banen (routes) | routes: klifpad boven, strand eronder |
| Rocoto Road (Laguneroute): 40 stappen (routes) of samen 85 met Locro Lagoon (Rode lagune; ligging) | allebei waar: korte bocht die overloopt in het meer |
| Hormiga Fields (Krimpwereld): lang en kronkelend (ligging) of klein (routes) | klein; het grapje moet niet lang duren |
| Pincho Road (Cactuswoestijn): samenvoegen met Cumbia Canyon (Kloven; ligging) of klein houden (routes) | vraag aan Jordi; hij stond in zijn eigen schets van 9 dec |
| Terrazul (Kloofdorp) en Malbeca (Wijnvallei) samenvoegen (ligging) | vervallen: de tien dorpen zijn dezelfde dag gebouwd |
| "Zeven gebieden zonder Pokémon Center" (ligging) | achterhaald: Terrazul, Malbeca en Chocolago (Meren) hebben er nu een |
| Midnight Line (Spooktunnel) open na gym 1 met lv 44-48 (dungeons) | geen fout: in de beta staat bijna alles bewust open (`proto6/README.md`). Pas dichtdoen met het verhaal, de tunnel is dan een goede terugweg |

## Volgorde
1. **Bouwer uitbreiden:** vorm uit een massa, gras over het pad, trainers met eigen plek, kijkrichting en zicht, richels in vier richtingen, verborgen items, bessen, controle op vastzitten.
2. **Proef: Nevado Pass** (schets) plus **Rusty Rails (Spoortunnel)** (puzzel blijft gelijk, dus je ziet zuiver wat wanden en kamers doen). Jordi loopt ze. **Gebouwd op 30 dec** (Jordi: "ja bouw Nevado Pass en de Spoortunnel maar als proef"); eis van Jordi vooraf: het moet als één geheel aanvoelen, niet als tunnels. Beeld: `nevado_ingame.png` en `../dungeons/spoortunnel.png`.
3. Poncho Pass en Dulce Dunes (Woestijnroute): drie totaal andere vormen vlak na elkaar.
4. Alle korte routes in één keer, daarna Midnight Line en Shroomville, dan de rest.
5. Vondsten per gebied meteen meenemen bij de herbouw. **Good Rod en Super Rod liggen nu nergens**, terwijl `VINDPLAATSEN.md` erop rekent.
6. Na elke ronde `levelcurve.py`: het voorstel telt bijna 150 trainers op routes tegen 61 nu.

## Vragen voor Jordi
1. ~~Goed om met Nevado Pass en Rusty Rails als proef te beginnen?~~ Ja, gebouwd (30 dec).
2. Wanneer gaat de klim vanuit de jungle naar La Caltura open? Advies: na gym 6.
3. Blijft Pincho Road, klein en met cactussen als muren?
4. Mogen de "vier afspraken" weg?
(Kleinere vragen staan onderaan `EXPLORATIE.md`.)

## Nog niet bewezen
Tegels en paletten van de schetsen (het spannendst: Shroomville met vijf lichtkleuren, Painted Mountains (Kleurenberg)), en niets is in de emulator gelopen. Wat wel is nagerekend: alles is bereikbaar en je zit nergens vast. Uitspraken over andere games dan Hoenn komen uit kennis, niet uit een meting.

## Gereedschap
- `tools/grounded/maptools/kaartmeting.py <repo> <uit>`: beeld en cijfers van elke kaart. Echte Hoenn-kaarten: haal commit `7258e4306` op in een losse map (vóór "Hoenn eruit").
- `tools/concept/kaarten/schetsen/`: `schetsen.py` (routes), `spoor.py`, `spook.py`, `zwam.py` (dungeons, tekenen in de map waar je staat), `mijd.py` (verplicht gras en trainerzicht), `vergelijkvel.py`.
