# Kaartprototypes ronde 1 (22 dec)

Opdracht (Jordi): "Ga maar vast wat prototypes van mappen bouwen, in eerste instantie om te kijken wat we willen met locaties en of we tilesets hebben en of we misschien tilesets moeten gaan maken. Het belangrijkste is consistentie. Het is niet erg om bijv een pokemon center een ander design te geven, maar het moet netjes zijn en alle gebouwen moeten overduidelijk uit dezelfde game komen qua artstijl."

Dit zijn **beelden, nog geen kaarten in de ROM**. Wachten op Jordi. Opnieuw maken: `python3 tools/concept/kaarten/maps.py [naam]` en `vel.py` (gebouwenvel).

## Aanpak
- **Eén gebouwenfamilie:** elk gebouw komt uit Emerald (zelfde omlijning, ramen, deuren, daken). Per streek veranderen alleen dak- en muurkleur (`kit.py`, overzicht `gebouwen.png`).
- **Sielo-Center en -Mart (voorstel Claude):** het Emerald-Center met het pannendak van de Emerald-huizen, overal hetzelfde.
- **Bergen = kliffen van bovenaf**, geen horizon of lucht (Jordi, 22 dec).
- Zelf getekend: zoutkorst, rails, Inca-muur, sneeuwlaag op daken, kabel. Van Ekat: wagon en cactussen (credits bij gebruik). De rest is Emerald, plus onze sneeuwset.

## Kaarten en budget
Grens per kaart: 13 paletten en 1024 tegels (primary + secondary). Tellingen zijn een schatting uit het script. "3 lagen" = vakjes die nog platgeslagen moeten worden (de GBA kan er 2 per metatile).
| Kaart | Maat | Paletten | Tegels | 3 lagen | Past? |
|---|---|---|---|---|---|
| Startstad | 58×48 | 19 | 325 | 32 | nee: minder dak-/muurkleuren of palet-indeling met de hand |
| Hoogvlakte (route) | 60×38 | 4 | 164 | 4 | ja |
| Zoutvlakte (gym 1) + schroothoop | 56×42 | 11 | 500 | 91 | ja, zoutrand vereenvoudigen |
| Sneeuwbergen (gym 2) | 46×40 | 12 | 353 | 85 | krap |
| Woestijndorp (gym 3) | 50×40 | 9 | 281 | 4 | ja |
| Ruïnestad (gym 4) | 58×48 | 12 | 276 | 18 | krap |

## Tilesets: wat hebben we, wat moet er nog
- **Gedekt:** gebouwen voor deze zes plekken, kliffen, wegen, bomen, hoog gras, water, sneeuw, woestijn, kabelbaan (Emerald). Jungle en moeras liggen er al (`fortree_jungle`, `mangrove_mire`, Emerald-stijl).
- **Nieuw en hier als eerste versie:** zoutkorst, zouthopen (omgekleurde rots), Inca-muur, rails.
- **Nog maken:** locomotief en schroot, Inca-poort en -terrassen, natte zoutspiegel, landmark per grote stad.
- **Voorstel, alleen gebouwen (nog geen kaart):** Havenstad, Strandstad, Smeltkroes (`gebouwen.png`).
- **Niet meer gebruiken:** cholets, het losse station en de bergketen uit `tilesets/eigen/` (ronde 1–2).
