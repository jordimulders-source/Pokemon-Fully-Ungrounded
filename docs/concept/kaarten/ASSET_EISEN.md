# Eisenlijst voor voorwerpen in kamers

Aanleiding (Jordi, 30 dec): "Mag echt nog strenger gecheckt worden. Kan je niet een tooltje ervoor maken of gewoon een vaste eisenlijst die assets controleert, want dit is erg veel handmatig werk voor mij." Het is beide geworden. Geen beeld naar Jordi voordat alle drie de stappen klaar zijn.

Geldt sinds 30 dec ook voor gyms en dungeons (Jordi: "daar mag je in het algemeen echt even wat strenger op gaan worden"). Voorbeeld: `python3 -B tools/concept/kaarten/ontdooiers_volume.py uit.png` tekent en keurt alle voorwerpen van de Ice-gym.

## Stap 1. Automatisch, moet op 0 staan
```
cd tools/concept/kaarten
python3 -B assetkeur.py            # elk voorwerp zelf
python3 -B kamercheck.py           # hoe alles in de kamer staat
```

| Eis | Wat | Grens |
|---|---|---|
| HERKOMST | Een staand voorwerp komt uit de 3D-camera (`meubels.py`, `volume.py`) of uit de game. Niet met de hand frontaal getekend. | alleen wat Jordi zelf goedkeurde is vrij (`OK_JORDI`, met zijn woorden) |
| BAL | Poké Balls alleen via `spelbal()`: vorm uit de game. | altijd |
| LIJN | De buitenlijn is rondom dicht. | 97% |
| BINNEN | Donkere lijnen binnen het voorwerp, om elk onderdeel en op de vouw. Jordi: "je hebt nu veel lijnen uitgegumd", "Te overdreven 'zacht'". | 5% (Emerald gemiddeld 15%); alleen de zoutberg is vrij, die heeft geen onderdelen |
| VLAK | Geen groot leeg vlak in één kleur. | 45% van het voorwerp |
| TINT | Genoeg tinten. | 5 kleuren |
| KRUIMEL | Geen losse pixels. | 10% |
| VLEK | Geen vlekjes: weinig kleurvlakjes van 1 tot 4 pixels. Jordi: "veel te vlekkerig". Liever drie grote potten dan acht kleine. | 9% (Emerald midden 12%) |
| KNIP | Niets loopt open af op de rand van zijn plaatje. | 3 px |
| SPIEGEL | Natuurdingen zijn links en rechts niet gelijk. | 80% |
| KOPIE | Hetzelfde natuurding staat niet twee keer in een kamer. | altijd |
| ZWEEF | Het voorwerp staat breed genoeg en heeft een schaduw. | 45% van de breedte |
| POP, OVER | Een poppetje staat op een vrije cel; niets wordt over hem heen getekend. OVER is nooit een uitzondering. | altijd |
| RAAK, KLEED, RAND | Voorwerpen raken elkaar niet, staan niet half op een kleed en steken niet door de muur. | 1 px |
| LOOP, MUUR | Je loopt niet door een voorwerp en niet tegen lucht. | altijd |

De grenzen voor VLAK, KRUIMEL en ZWEEF zijn strenger dan wat de meubels van Emerald zelf halen (`assetkeur.py --ijk`). Een grens versoepelen om een voorwerp erdoor te krijgen mag niet: dan het voorwerp maken.

## Stap 2. Met het oog, elk voorwerp op 4x (`assetkeur.py --vel <map>`)
1. Zie ik zonder uitleg wat het is?
2. Bovenkant én voorkant te zien, en is het bovenvlak niet leeg?
3. Is het af: poten, voet, knoppen, rand?
4. Staan spullen op een tafel er helemaal op?
5. Vuur zit in een donker gat met een rand, en de bodem van dat gat is ook donker.
6. Klopt het in deze ruimte, en heeft het een functie? Kan de speler er iets mee, dan ook echt (pc, wandkaart).

## Stap 3. Blinde keurder
Een agent zonder uitleg benoemt elk ding en elke kamer. Ernstige fouten eerst repareren, daarna een nieuwe keurder. Wat Jordi goed noemde blijft staan, ook als de keurder het zwak vindt; dat wel melden.

## Wat dit niet kan
De tool meet of iets af is en klopt, niet of het mooi is. Dat oordeel blijft van Jordi.
