# Opdracht voor een iconengesprek (plakken in een nieuw gesprek)

Vervang `N` door het gespreksnummer uit `WACHTRIJ.md`.

> Iconen, gesprek N uit `docs/concept/sprites/icoon_pijplijn/WACHTRIJ.md`. Doe eerst `git fetch` en merge `origin/main` en de nieuwste branch met iconenwerk (`git for-each-ref --sort=-committerdate --count=5 refs/remotes/origin/claude`). Lees daarna alleen `docs/lessen/ICOON_WERKWIJZE.md` en voer route G of route 1 uit voor de soorten van gesprek N, precies volgens §3. Geen nieuwe methode bedenken, niets tekenen, niet schrappen. Maak eerst voor alle soorten de prompts en zeg welke `front_8x.png`-bijlagen ik in Gemini moet draaien; ik zet de modellen terug als `gemini/r1.png`. Laat mij alleen af-versies zien, op één vel. Een correctie van mij komt eerst in §0.

## Wat het gesprek oplevert
- Per soort: `icoon/gemini/PROMPT.md` + `front_8x.png`, `icoon/config.json`, `icoon/g<n>/` (rapport, vel), en bij akkoord `icoon/af/` + `NOTITIES.md`.
- `WACHTRIJ.md` bijgewerkt (`python3 docs/concept/sprites/icoon_pijplijn/wachtrij.py`), changelog-sectie, push na elke soort.
- Nieuwe correcties van Jordi in §0 van `ICOON_WERKWIJZE.md`.

## Gesprek 1 (proef) is anders
Doel: bewijzen dat route G werkt, vóór er ook maar één batch komt.
- Zapacha (ijking: het resultaat moet niet onderdoen voor het goedgekeurde `viscacha/icoon/af/icon.png`; dat blijft staan), Cholucha (mislukte met schrappen), Hexpress (complex ontwerp).
- De prompts staan al klaar: `viscacha/icoon/gemini/`, `lama/fase3/icoon/gemini/`, `spooktrein_fase3/icoon/gemini/`.
- Jordi keurt de drie samen. Akkoord → gesprek 2 en verder. Niet akkoord → de oorzaak in §0 en de prompt of het script aanpassen, en dan opnieuw de proef; geen batches.
