# Opdracht voor een iconengesprek (plakken in een nieuw gesprek)

Vervang `N` door het gespreksnummer uit `WACHTRIJ.md`.

> Iconen, gesprek N uit `docs/concept/sprites/icoon_pijplijn/WACHTRIJ.md`. Doe eerst `git fetch` en merge `origin/main` en de nieuwste branch met iconenwerk (`git for-each-ref --sort=-committerdate --count=5 refs/remotes/origin/claude`). Lees daarna alleen `docs/lessen/ICOON_WERKWIJZE.md` en voer voor de soorten van gesprek N het recept uit §2 uit dat in de wachtrij staat, volgens §4. Geen nieuw recept bedenken (dat gaat via de ijking in §3, in een apart gesprek), niets tekenen. Laat mij alleen af-versies zien, op één vel. Een correctie van mij komt eerst in §0.

## Stap 1: kijkhoekmodellen (route H)
De prompts per soort staan klaar in `icoon_pijplijn/prompts/GESPREK_N.md` (gemaakt door `hoek_prompt.py` uit `hoek_fiches.json`; regels `HOEK_REGELS.md`). Zet ze volledig in de chat; Jordi draait elke prompt 2 keer; Claude keurt (HOEK_REGELS §4), hooguit één tweede prompt, en legt per soort het model vast (`model` in de fiche). Daarna het icoonrecept op dat model.

## Wat het gesprek oplevert
- Per soort `icoon/NOTITIES.md`, `icoon/r<n>/`, bij akkoord `icoon/af/`.
- `WACHTRIJ.md` bijgewerkt (`python3 docs/concept/sprites/icoon_pijplijn/wachtrij.py`), changelog-sectie, push na elke soort.
