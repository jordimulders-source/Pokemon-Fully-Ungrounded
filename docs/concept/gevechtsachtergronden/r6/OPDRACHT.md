# Opdracht voor de tekenaars van ronde 6

**Jordi (30 dec):** "Het is vet om de achtergronden zoveel mogelijk uniek te maken"; "dan wil ik echt ontzettend veel backgrounds. Pokemon games draaien om de battles en romhacks die dat dynamisch doen worden vaak zeer goed ontvangen".

Eerdere oordelen van Jordi, letterlijk; dit is de lat:
- "Zorg ervoor dat de graphics consistent zijn, dat er geen dingen overlappen en dat de speler echt een wauw gevoel erbij krijgt, gba limieten moeten we gaan opzoeken wat er grafisch allemaal mogelijk is"
- "het lijkt soms een niet gedefinieerd genoeg", "soms te rechte lijnen in de lucht, of teveel geometrische vormen", "beetje vlekkerig, bijv de boom" (vormen uit ruis), "de silhouetten vind ik niet zo mooi"
- Over de versie die hij koos (jungle en Helado in de ROM): bergen "grootser", bomen "het mooist", waterval "het meest indrukwekkend"
- "gebaseerd ook op onze maps"; beweging: "leuk zolang het niet teveel afleidt"
- Salterra: losse witte platen in blauw water las als "ijszee"; de nieuwe versie met doorlopende ribbels "veel beter". Dus: een plek moet in een oogopslag zijn wat hij is.

## Zo werk je
1. Bekijk `docs/concept/gevechtsachtergronden/r6/kaart/<Kaart>.png` (onze eigen kaart: kleuren, planten, rotsen, water) en `beeld/jungle_dag.png`, `beeld/helado_dag.png`, `beeld/salterra_dag.png` (de lat).
2. Lees `tools/grounded/gevechtsachtergronden.py`: `Scene`, `k`, `helling`, `kring`, `banden`, `platform`, `bergkam`, `wolk` (ronde wolken), `korst`, `heel`, `grens`, en de scenes als voorbeeld. Niet wijzigen; importeer eruit.
3. Schrijf je scenes in je eigen groepsbestand, met `SCENES = [...]`; functienaam = naam van de scene. Draai `TMPDIR=<jouw submap in de scratchpad> python3 bouw.py <groep> [scene]` en bekijk elk beeld vergroot. Itereer tot het echt goed is, minstens vier rondes kijken per scene.

## Vaste regels
- 256x112, loopt horizontaal rond. Horizon op lijn 48, licht van linksboven. Platforms `FOE` en `ME` op dezelfde plek en grootte, met `platform()`, in het materiaal van de plek; hun vlak blijft rustig genoeg om een Pokémon op te lezen. Niets half achter of voor een platform.
- Onder de tekstbalkjes staan de tegenstander (rond x 176, y 20 tot 66) en de eigen Pokémon (x 64, y 50 tot 112): het mooiste onderdeel hoort daar niet precies achter te verdwijnen. Balkjes: linksboven (x 0-120, y 15-36) en rechtsonder (x 125-240, y 77-108).
- Drie kleurstanden: dag, avond, nacht; elk een eigen sfeer, 's nachts leesbaar.
- Per 8x8-tegel hoogstens 15 kleuren uit een van vier paletten. "Vervangen pixels" zo dicht mogelijk bij 0. Hoogstens 60 kleuren samen.
- Minstens een ding dat beweegt en bij de plek hoort: `kring` (water, vuur, lampen, lichtjes), `banden` (wolken, golven, hittetrilling), `deeltjes` (zand, blad, vlok, stof). Een band beweegt alles op die lijnen; wat daarboven uitsteekt breekt.
- Vormen zijn getekend: duidelijke contour, lichtkant, schaduwkant, duidelijke voet op de grond. Geen ruisvlekken, geen losse pixels, geen tegelblokjes in een andere kleur, geen platte silhouetten, geen liniaalrechte strepen.
- Grote vormen eerst: elke scene heeft een herkenbaar hoofdmotief, en geen twee scenes hebben dezelfde opbouw (dus niet telkens bergkam + vlakte).
- Geen dieren, mensen of gebouwen die niet op onze kaart staan.
- Raak alleen je eigen groepsbestand en de uitvoer ervan aan. Niet committen, geen CHANGELOG, geen build.
- Verslag: per scene een zin wat je ziet en wat er beweegt, tegels en vervangen pixels, en eerlijk wat je zelf nog zwak vindt.
