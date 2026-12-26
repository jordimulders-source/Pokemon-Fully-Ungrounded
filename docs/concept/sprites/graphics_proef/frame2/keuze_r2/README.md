# Frame 2, tweede keuring (26 dec)
Jordi, na de video met alle Pokémon, letterlijk: "goede test ook om te zien dat ik heel veel frame 2's niet goed vind, of er beweegt te weinig, of het is net als het icoon een lijn die weggeknipt wordt en er super onnatuurlijk uit ziet, of er komen opeens vlakken wit tussen aan de binnenkant, of ze zijn niet consistent zoals bij mr prime, van regicosmo zie ik ook niet degene waar de planeten een rondje om hem heen maken".

- **Keuringspagina:** https://claude.ai/artifact/FikNtq3L18PyvGoEs7oYWN (alle 137, vier redenen + notitie, knop "Kopieer mijn oordeel"). Jordi kiest welke over moeten; pas daarna herstellen, alleen wat hij noemt.
- **Regicosmo:** de baan van de manen zit in de ROM (`Anim_FuRegicosmo`). De video toont alleen de twee losse frames en laat alle bewegingen uit de code weg. Bij de volgende video de eigen animaties (`ANIM_FU_*`) meenemen.
- **Meting:** 80 frame 2's komen uit een script, 57 via Gemini (`frame2/af/`). "% verandert" = pixels die nog verschillen als je frame 2 zo goed mogelijk over frame 1 schuift. Laagste: Cuyby 1, Picaraio 2, Gnomad 2, Sunperor 3, Wagogogon 3, Gnomini 3. Het getal zegt niets over de andere drie klachten.

## Houdingen: Jordi bepaalt ze zelf
Jordi (26 dec): "het gros [is] slecht [...], waarschijnlijk door het script. Ik zal waarschijnlijk handmatig per pokemon moeten gaan bepalen hoe hun frame 2 eruit moet zien". Op het voorstel dat Claude de houdingen bedenkt: "nee want dat hebben we eerder gedaan en deed iedereen opeens 1 poot bewegen en de mond".
- Claude bedenkt geen houdingen en stelt ze niet voor; Jordi's beschrijving gaat letterlijk in de prompt, zonder extra beweging (geen poot of mond erbij als hij die niet noemt).

## Werkblad met houdingen (zijbalk)
https://claude.ai/artifact/Y8DJ2uEUh4KDHkPHGLi5Eo (bron `houdingen.html` + `atlas.png`): Jordi typt per Pokémon wat hij in frame 2 wil zien; het bewaart vanzelf in de database van de pagina.
- **Uitlezen:** `db_list` van de claude-artifacts-server, slug `fc0d14c2-7244-43f3-9b27-4dbe442aeaa8`, collectie `houdingen`, limit 200; velden `naam` en `tekst`. Leeg = nog niets bedacht. Neem de teksten letterlijk over in de prompts en zet ze ook in de repo. Niet zelf in deze database schrijven.
