---
paths:
  - "docs/concept/muziek/**"
  - "docs/concept/cries/**"
  - "docs/concept/MUZIEK.md"
  - "docs/lessen/MUZIEK*.md"
  - "docs/lessen/CRIES.md"
  - "sound/**"
  - "tools/grounded/fu_*.py"
---
# Vaste regels: Muziek, samples en cries

Letterlijk uit Jordi's afspraken; geef ze mee aan agents die aan dit onderwerp werken. Stand: `docs/stand/`.

- **We bouwen voor de GBA (Jordi, 22 dec: "als er geluid wegvalt heeft het dus geen zin om het toe te voegen, we bouwen voor de gba, ontzettend belangrijke regel"):** een nummer met wegvallende noten is niet af; schrap ze in de partij tot er 0 wegvallen (`a.strict = True` in `Arr`, `docs/lessen/MUZIEK.md`).
- **Cries altijd in de chat (Jordi, 19 dec: "zet ze hier in de chat, en doe in de instructies vermelden dat dit voortaan altijd moet"):** elke ronde cries als wav-bestanden in het chatbericht sturen (SendUserFile), naast de luisterpagina.

## Jukebox-app
- https://claude.ai/artifact/AgqL5MQEMgDukyBzPMx35p: alle 182 nummers uit de game beluisteren (Jordi, 27 dec). Nieuw of gewijzigd nummer in de ROM: ook daar bijwerken met `tools/grounded/jukebox_app.py` (`PRESENTATIE.md`).
