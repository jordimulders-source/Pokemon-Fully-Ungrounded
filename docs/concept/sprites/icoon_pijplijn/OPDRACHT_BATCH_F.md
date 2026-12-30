# Opdracht batch F (plakken in een nieuw gesprek als de uitvoer er nog niet staat)

> **VERVALLEN als werkwijze (16 dec).** Alleen naslag. De enige methodiek voor iconen is `docs/lessen/ICOON_WERKWIJZE.md`; spreekt dit bestand die tegen, dan geldt ICOON_WERKWIJZE.

Controleer eerst of `icoon_pijplijn/route_f.py`, `maak_icoon.py` en `batch_F_vel.png` al bestaan (op de nieuwste `claude/*`-branch met iconenwerk). Zo ja: alleen het vel aan Jordi laten zien. Zo nee:

```
Iconen, batch F uit docs/concept/sprites/icoon_pijplijn/PLAN.md. Doe eerst git fetch en merge origin/claude/jolly-pascal-qcslsh. Jordi vindt iconenwerk niet leuk; doel: zoveel mogelijk iconen klaar zonder dat hij iets doet behalve aan het eind één vel bekijken.

Lees: docs/lessen/ICOON_WERKWIJZE.md (§0 helemaal, vooral nr. 1, 26, 37, 38; §1 A/B en C0–C8; §2 route F), ROUTES_TESTEN.md kopje "Cryomet: front-icoon afgewerkt", cryomet/icoon/um2/afwerk.py (+ config_basis.json, fixes.json) en icoon_pijplijn/onderzoek_um1.py.

1. route_f.py <config.json>: dezelfde stappen als afwerk.py (basis via onderzoek_um1, frontmonsters, ruis alleen weg waar de front niet donker is, losse stippen weg, randpixels op rondheid met hele rand 15, gelogde pixelfixes uit fixes.json, optionele binnenomlijning langs de vorm (nooit ring om ogen of rechte lijnen, §0 nr. 37), frame2.py, icoon_check.py), maar alles wat soortspecifiek is (paden, zonekleuren, bolcirkel, oogindex) uit de config. kleurcfg.pal + pal_reden verplicht. Controle: met een Cryomet-config komt het goedgekeurde cryomet/icoon/af/icon.png (vrijwel) pixel voor pixel terug.
2. maak_icoon.py "<soort>": leest de route uit WACHTRIJ.md / hoek_fiches.json en draait exact het bewezen recept (route F → route_f.py; route H/G+ met vastgelegd model → o_naar_icoon.py met het recept van Princadee (princadee/icoon/h_ijk2/config_basis_h_ijk.json) en Cholucha; zonder model → stop: eerst een Gemini-model). Config per soort in <soort>/icoon/config_maak.json, uitvoer in <soort>/icoon/mk1/.
3. Batch: alle route F-soorten uit WACHTRIJ.md (19 voorwerpen; bij Sputnot ook het vastgelegde Gemini-model proberen). Palet met de hand op de hoofdkleur, alleen gelogde pixelfixes, niets tekenen. Keuren: zelf, dan één verse keurder-agent met §0/§1 en echte in-game iconen van vergelijkbare soorten (A, B, cijfer op 10); hooguit twee reparatierondes. 6 of hoger = kandidaat op het vel; lager in een aparte rij "niet gelukt" met reden. Vel: icoon_pijplijn/batch_F_vel.png (per soort front | icoon 8× met naam en cijfer; alle kandidaten op 1× tussen echte iconen op groen 110,190,160).

Laat Jordi alleen het vel zien. Na zijn akkoord: per soort icoon/af/, wachtrij.py, changelog na de laatste versie, commit en push naar je eigen branch.
```
