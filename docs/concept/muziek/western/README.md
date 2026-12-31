# Western-overworld (gestart 31 dec, planfase)

Jordi (31 dec): "ik wil een spaghetti western overworld theme maken, rustig theme, voor een route of area oid, doe onderzoek naar wat die muziek uniek maakt, hoe red dead 2 dat goed tot een game soundtrack heeft weten te verwerken en kom daarna met een pitch".
Er is nog geen noot geschreven. Alles onder "Pitch" is een voorstel van Claude.

## Waarom de vorige afviel
`woestijn` uit `../kandidaten/` (31 dec, Jordi: "vind ik niks, is totaal geen western muziek"). Nagelezen in `fu_kandidaten.py`:
- een doorlopende basgitaar droeg het nummer, met een slag op elke tel 1;
- elke maat een nieuw akkoord (Am G F C Dm Em): een popschema;
- alleen algemene klanken: nylongitaar, Fender, strijkers, koor, hoorn. Geen tremologitaar, mondharmonica, klok of mondharp;
- gepland was "veel stilte", maar bas en trommel stopten nooit.

## Onderzoek
De artikelen zelf waren vanuit de sessie niet bereikbaar; dit komt uit zoekresultaten. **[eigen kennis]** = niet met een bron bevestigd.

**Spaghetti western**
- Weinig instrumenten in plaats van een groot Hollywood-orkest; geluiden (zweep, klok, hoeven, schoten) tellen mee als instrument ([Richmond](https://blog.richmond.edu/mus122-02/?p=65)).
- Elektrische gitaar met surfklank, naast een fluitende mens, mondharmonica en volksinstrumenten ([Alessandroni](https://en.wikipedia.org/wiki/Alessandro_Alessandroni)).
- Mineur, dorisch en pentatonisch; blijft lang op een grondtoon hangen en ontwijkt de gewone spanning en oplossing ([Bordwell/Smith](https://www.davidbordwell.net/blog/2020/08/02/the-poet-of-dynamic-immobility-ennio-morricone-a-guest-post-by-jeff-smith/), [Melodigging](https://www.melodigging.com/genre/spaghetti-western), zwakke bron).
- Een halve toon wrijving maakt de mondharmonica dreigend (Bordwell/Smith).
- Korte roep, lang laten uitklinken, antwoord door een heel andere klank **[eigen kennis]**.

**Red Dead**
- Deel 1: alles in A mineur op 130 bpm, zodat losse lagen op elkaar passen ([Destructoid](https://www.destructoid.com/go-behind-the-scenes-of-red-dead-redemptions-soundtrack/)).
- Deel 2: meer lagen (bronnen noemen 11 en 15) en niet meer vast aan een toonsoort of tempo; drie soorten muziek: verhaal, vrij rondlopen, omgeving ([Wikipedia](https://en.wikipedia.org/wiki/Music_of_Red_Dead_Redemption_2)).
- Jackson over Morricone: een westernscore mag van alles zijn, "as long as it fit the spirit of the picture" ([Guitar World](https://www.guitarworld.com/artists/meet-the-read-dead-redemption-ii-guitar-slinger-woody-jackson)). Hoofdgitaar: Fender Jaguar uit 1962.
- Bij vrij rondlopen klinkt vaak weinig of niets, meer sfeer dan melodie **[eigen kennis]**.

## Pitch
| Onderdeel | Voorstel |
|---|---|
| Plek | Dulce Dunes (Woestijnroute); daar speelt nu Altiplano als plaatshouder |
| Gevoel | alleen in een groot, heet landschap; rustig, met iets dreigends ver weg |
| Drager | **afstand**: een roep dichtbij en een antwoord ver weg, met de ruimte ertussen |
| Partij 1, roep | lage tremologitaar, vier of vijf noten, daarna twee maten uitklinken |
| Partij 2, antwoord | mondharmonica, een of twee lange tonen met een halve toon wrijving |
| Partij 3, bas | akoestische gitaar, laag: drie noten per twee maten, met een gat waar de roep valt. Geen basgitaar |
| Ritme | ±66 bpm, stapvoets paard, zacht; valt af en toe helemaal weg |
| Harmonie | D dorisch; lang op D blijven, per acht maten hooguit een of twee akkoorden (C of G groot) |
| Opbouw | roep alleen; antwoord erbij; stil met alleen wind en klok; dan roep en antwoord voor het eerst tegelijk, met koor en volle bas (climax); lus terug bij de roep. ±1:45 |
| Kleur | één klok, mondharp in het ritme, en één keer per lus een fluitende mens. Fluiten is nooit de drager (`../GO_NOGO.md`) |
| Klanken | in de repo: `sc88pro_tubular_bell`, `sd90_classical_whistle`, koor, nylongitaar. Nieuw nodig: tremologitaar, mondharmonica, mondharp |

**Red Dead op de GBA:** de lagen zitten vast in de lus. Lagen aan- en uitzetten tijdens het spelen (fiets, nacht) is waarschijnlijk mogelijk via `m4aMPlayVolumeControl` per spoor, maar niet getest; pas als het nummer zelf goed is.

## Eerste stap: vier clips van alleen de drager (±15 s)
| Clip | Idee |
|---|---|
| A. Verte | tremologitaar roept, mondharmonica antwoordt, geen ritme |
| B. Stapvoets | het paard en de lage gitaar dragen; losse gitaartonen erboven |
| C. Gaucho | milonga uit de pampa op nylongitaar (3+3+2) met bombo: de western van Zuid-Amerika |
| D. Red Dead | bijna geen melodie: één lage toon, gitaargeluiden, wind en klok |

Open: plek, en welke clip de basis wordt (Jordi).
