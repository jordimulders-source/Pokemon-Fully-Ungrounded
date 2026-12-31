# Levend Sielo: weerlijst

**Akkoord en gebouwd (Jordi, 31 dec: "Bouw het zo")**, met keuze A voor gevechten. Bron: `tools/grounded/vindplaatsen/trek.txt`. Beeld: `weer_kaarten.png`.

**Weer dat wisselt.** Eerst had elke kaart vast weer: Poncho Pass (Hoge pas), Dientes Blancos (Sneeuwtoppen), Hielo Viejo (Gletsjer) en Inti Trail 3 (Inkapad) altijd sneeuw, Buenas Tazas (Koffiedorp) en Shady Woods (Nevelwoud) altijd mist, Blackout Bog (Onweersmoeras) altijd onweer. Overal elders was het altijd droog. Nu wisselt het per dag op de plekken hieronder; de rest blijft droog.

## 1. Waar welk weer
Per plek en per dag, uit de klok; niets in de save. De kruinen van Canopia (Kruinwoud) hebben hetzelfde weer als het bos eronder. De kaarten hierboven houden hun vaste weer.

| Weer | Plekken | Hoe vaak |
|---|---|---|
| **Regen** | Orilla Walk (Meerroute), Alto Bay (Hoog meer), Malbeca (Wijnvallei), Chocolago (Meren) | 1 op de 4 dagen |
| **Regen** | Yerba Road (Watervalroute), Garganta Falls (Waterval), Corriente Walk (Rivierroute), Canopia (Kruinwoud), Igapó Forest (Verdronken woud), Astrazonas (Diepe jungle), Liana Drop 4 (Jungle-afdaling) | 1 op de 3 dagen, in de zomer 1 op de 2 |
| **Onweer** | dezelfde jungleplekken | in de zomer is de helft van de regendagen onweer |
| **Mist** | Painted Mountains (Kleurenberg), Inti Trail 1 (Inkapad), Mesa Perdida (Tafelberg) | 1 op de 4 dagen |
| **Zandstorm** | Dulce Dunes (Woestijnroute), Luna Seca (Kratervallei), Pincho Road (Cactuswoestijn) | 1 op de 4 dagen |
| **Sneeuw** | Nevado Pass (Bergroute) | in de winter 2 op de 3 dagen |
| **Sneeuw** | Altiplano Trail (Hoogvlakte) | in de winter 1 op de 3 dagen |

## 2. Wie er dan is
"Gewoner" = 1,5 keer de gewone kans op de plek waar hij al zit. "Zeldzamer" = een derde van de gewone kans. "Extra" = komt er alleen met dit weer bij, met de genoemde kans.

| Weer | Gewoner | Extra | Zeldzamer |
|---|---|---|---|
| **Regen** | Lotad, Surskit, Tympole, Psyduck, Shroomish, Paras, Capybarrel | Quagsire 5% (Orilla Walk, Malbeca), Goomy 3% (Chocolago, Garganta Falls), Croagunk 4% (Garganta Falls, Corriente Walk) | Scatterbug, Taillow, Doduo |
| **Onweer** | Picapau, Joltik, Tynamo | Picapau 5% (Blackout Bog), Emolga 3% (Garganta Falls, Astrazonas) | Pikipek, Aipom |
| **Mist** | Shuppet, Duskull, Misdreavus, Dreepy, Phantump, Zorua | Misdreavus 3% (Shady Woods, Buenas Tazas), Phantump 3% (Mesa Perdida) | Swablu |
| **Zandstorm** | Hippopotas, Sandile, Gible, Silicobra, Sigilyph, Grainglass | Dustly 4% (Dulce Dunes, Luna Seca), Grainglass 2% (Dulce Dunes, Pincho Road) | Capsakid, Durant |
| **Sneeuw** | Delibird, Smoochum, Cryogonal | Snover 5% (Nevado Pass, Altiplano Trail), Sneasel 3% (Nevado Pass) | Caterpie, Ledyba, Kricketot |
| **Elk slecht weer** | – | Castform 3%, Absol 1% (de onheilsbode) | – |

## 3. Regels
- **Niemand heeft het weer nodig:** alles in deze lijst is ook zonder dat weer ergens te vinden, en niemand verdwijnt erdoor. Voor shiny's, EV's en abilities hoef je dus nooit op regen te wachten.
- **Swablu (regional) en Altaria (regional)** blijven erbuiten: die zitten vast (Jordi). De gewone Swablu mag wel zeldzamer worden.
- **Pokédex:** zegt "best in rain" of "also in snow", en toont de plekken van vandaag.

## 4. Gevolg voor gevechten
Weer op de kaart geldt ook in het gevecht. Regen maakt Water sterker en Fire zwakker, mist geeft Misty Terrain, zandstorm doet elke beurt schade; sneeuw doet geen schade. Zo werkt het nu al op de kaarten met vast weer, en weer van de kaart is niet met een move te vervangen. Dat geldt ook voor trainers op die route, dus een route kan per dag iets makkelijker of moeilijker zijn.

**Gekozen: A.** Alles telt mee, behalve de schade van zandstorm op de kaart (`IsSandstormFromMap`); een zandstorm van een move, ability of trainer doet wel schade. Onweer geeft ook Electric Terrain, zoals het al deed.
