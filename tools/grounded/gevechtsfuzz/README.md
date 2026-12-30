# Gevechtsfuzz

Laat de AI tegen zichzelf vechten met willekeurige soorten, moves, items en abilities (ook combinaties die in de game niet kunnen) en meldt crashes, asserts, eindeloze gevechten, geheugenfouten en geschonden regels. ±70 gevechten/s op 4 kernen; één seed is altijd hetzelfde gevecht (zolang de ROM gelijk blijft). Draait net als het toernooi onder `qemu-arm` (`tools/grounded/toernooi/README.md`).

```bash
apt-get install -y qemu-user
export TOERNOOI=/pad/naar/werkmap                 # buiten de repo
git worktree add --detach $TOERNOOI/tour && (cd $TOERNOOI/tour && git apply tools/grounded/gevechtsfuzz/rom.patch)   # NIET committen
bash tools/grounded/gevechtsfuzz/bouw.sh
F=tools/grounded/gevechtsfuzz
python3 $F/ftour.py 50000 1 mix                    # aantal, eerste seed, mode (±13 min)
python3 $F/flog.py <seed> <mode> 60                # tekstlogboek: laatste 60 regels vóór de melding
python3 $F/laatste.py <seed>,<mode>                # teams en laatste regels
python3 $F/tr.py <seed> <mode>                     # roepstapel bij assert, fatal of lus
python3 $F/crash.py <seed> <mode>                  # registers en roepstapel bij een segfault
git worktree remove --force $TOERNOOI/tour         # na afloop
```

**Mode** (hex, optellen): 1 dubbelgevecht, 2 willekeurige ability, 4 domme AI, 8 alle moves, 10 nacht, 80 logboek.

**Uitslag 1/2/3** = gewonnen/verloren/gelijk, **9** = na 60 beurten gestopt (goed). Al het andere is een vondst:

| Code | Betekenis |
|---|---|
| `STUK` / `FATAL` / `ASSERT` | segfault / fatalf / assertf |
| `LUS` | een beurt duurt langer dan 30.000 frames |
| `LEK` | geheugen niet vrijgegeven na het gevecht |
| 85, 99 | heap kapot |
| 86, 88 | status of HP in het veld en in de party verschillen |
| 87 | twee keer dezelfde Pokémon op het veld |
| 93, 94 | HP boven het maximum, statverandering buiten −6..+6 |
| 95–98 | regel van Lower Realm, Upper Realm, Perpetual Motion, Caffeine Kick geschonden |

Bekend en geen fout: 95 bij Pain Split; 97 bij Implosion en Haze (wissen alle stats), Heart Swap, Twin Tails en Skunk Spray.

Past `rom.patch` niet meer: `git apply --reject` en de paar afgewezen stukken met de hand; het hart zit in `src/battle_sim.c` (`FuzzCheck`, `FuzzTurnEnd`).
