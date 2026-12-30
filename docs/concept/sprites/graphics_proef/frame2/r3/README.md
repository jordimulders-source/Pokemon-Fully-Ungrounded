# Frame 2 opnieuw, derde serie (vanaf 30 dec)
Jordi maakt de frames in de Gemini-balie met zijn eigen houdingen; Claude zet ze om. Pas in de ROM en de sim na zijn oordeel.

Per ronde een map: `in/` (Gemini), `omzet.py` (naar 64×64 in het palet van de front, met de reparaties per soort), `out/` (frame 1 + 2), `maak_gif.py` (vel met de beweging en het tempo uit de game). Nieuwe ronde: map kopiëren, `in/` vervangen, `HOUD` en `REP` nalopen. Nodig: `pip install scipy`.

## Oordeel ronde 2 (Jordi, 30 dec)
"als picaraio, bootoo en picario kloppend zijn ben ik akkoord, dat is wat ik vroeg bij alle 3" en "Hummlet moest de hoge vleugel gefixed worden"
- **Goedgekeurd, in de ROM en de sim:** Picaraio, Bootoo en Lanymph (de derde van "alle 3").
- **Hummlet opnieuw** (`f2-hummlet-r2`): vleugel blijft hoog, met de grootte en kleuren van frame 1. Oorzaak was onze prompt: die zei dat alles moest blijven als in frame 1, dus vouwde Gemini de vleugel weer dicht. Het sjabloon `f2b` in de balie neemt sindsdien de houding van de huidige frame 2 als uitgangspunt.

## Ronde 2 (30 dec)
| Soort | Jordi in de balie | Gedaan |
|---|---|---|
| Picaraio | – | alleen omgezet; gaten bij de vleugel en de staartdraad doorzichtig |
| Lanymph, Bootoo | – | alleen omgezet; wit lijf blijft dicht (`HOUD`) |
| Hummlet | "Niet wat we vroegen" | klopt: vleugel nu gelijk aan frame 1, maar alleen de snavel beweegt (6%). Vleugel moet omhoog, zie boven |

## Oordeel ronde 1 (Jordi, 30 dec)
"moonkey A is goed, alleen de ogen moeten iets langer glimmen, anders is het effect er niet. Llamauler en Bandolingo moeten gewoon opnieuw, de rest wel prima"
- **Goedgekeurd, in de ROM en de sim:** Cholucha, Cuychu, Tillegs, Princadee, Sunperor en Moonkey A (frame 2 staat 36 tikken in plaats van 15: `frame2/af/animids.txt`, veld frametabel).
- **Opnieuw via Gemini:** Llamauler en Bandolingo, taken `f2-llamauler-r2` en `f2-bandolingo-r2`. Llamauler B (script) is dus afgewezen.
- **In de ROM zetten:** `out/<soort>_anim_front.png` naar `frame2/af/`, dan `python3 tools/grounded/fu_soorten.py`.

## Ronde 1 (30 dec)
| Soort | Jordi in de balie | Gedaan |
|---|---|---|
| Cholucha, Cuychu | – | alleen omgezet |
| Tillegs | – | gaten tussen de poten doorzichtig |
| Princadee | "Oog geen sprite meer he" | oog en snavelhoek 1-op-1 uit frame 1; wit vlak naast de snavel doorzichtig |
| Sunperor | – | gat naast de staf doorzichtig; paars puntje rechts aan de waaier terug, zoals in frame 1 |
| Moonkey | – | gloed in de roden van het palet; A = zoals Gemini, B = met de pupil van frame 1 |
| Llamauler | "Weer amper beweging?" | klopt: 13% van de pixels anders. A = zoals Gemini, B = kop 3 px naar voren en 3 omlaag, lijf 1 omlaag; nieuwe Gemini-taak `f2-llamauler-r2` |
| Bandolingo | "Te weinig beweging?" | klopt: alleen de voorpoten, 22%. Nieuwe Gemini-taak `f2-bandolingo-r2` |

De prompts van de r2-taken staan in de balie (veld `prompt`) en in `PROMPTS.md`.

## Zonder Gemini (30 dec), map `script/`
Jordi: "krickestro was toch gewoon goed? alleen jij moet ff dat witte vlak fixen" en "check ff of er nog verder sprites zijn waar gemini niet nodig is".
- **Krickestro:** wit vlak tussen de voelsprieten doorzichtig; in de ROM en de sim.
- **Wachten op Jordi:** Blasphlamous (witte vlakken weg), Mr. Prime (ogen uit frame 1), Harpiary (veer uit frame 1), Sunova (hele bloem uit frame 1, 2 px omhoog), Abra (regional) (staart uit frame 1), Gumfish (6 px ingedrukt), Blobble (ingedrukt en golvend), Dundragoon (hele lijf 2 px omlaag), Scrapstack (spaken van het wiel 20 graden gedraaid).
- `wit_vlak.py <soort>` toont witte vlakken en maakt ze doorzichtig; `zonder_gemini.py` maakt de rest; `maak_gif.py` het vel.

### Oordeel (Jordi, 30 dec)
"sunova, dundragoon, abra en mr prime gaan we nog aan werken, de rest vind ik goed"; "sunova en dundragoon bewegen te weinig, abra is te statisch zonder bewegende staart en mr prime beweegt ook net te weinig"
- **Goedgekeurd, in de ROM en de sim:** Blasphlamous, Harpiary, Gumfish, Blobble, Scrapstack.
- **Ronde 2 (`script/ronde_2/`), wacht op Jordi:** Sunova zakt 6 px met de hele bloem; Dundragoon slaat zijn vleugels omlaag en gaat 4 px omhoog; Abra (regional) zwaait zijn eigen staart (zelfde pixels langs een nieuwe kromme); Mr. Prime zakt 3 px door zijn knieën.
- **Ronde 2 goedgekeurd (Jordi, 30 dec: "Alle vier in de ROM"):** Sunova, Dundragoon, Abra (regional) en Mr. Prime zitten in de ROM en de sim.
