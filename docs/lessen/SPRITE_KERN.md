# Sprites: de hoofdregels (altijd eerst lezen, meegeven aan elke sprite-agent)

Ingekort op 30 dec (Jordi: "bij sprites en muziek zijn het vooral een stel hoofdregels die het belangrijkst zijn, verder wordt het toch itereren"). Alle lessen met voorbeelden en citaten: `naslag/SPRITE_KERN_volledig.md`; zoek daar gericht (`grep -n "oog\|steen\|snavel"`) als een onderdeel vastloopt.

## Hoofdregels
1. **Een model namaken heeft twee eisen, verder niets** (Jordi, 6 nov: "dit is de belangrijkste regel vanaf nu"): hij lijkt heel accuraat op het model, en hij is een Gen 3-sprite. Niets toevoegen, weglaten of herinterpreteren. Kleur mag wel afwijken van het model.
2. **Overnemen, nooit hertekenen** (Jordi, 23 nov: "de maker moet gewoon nooit opnieuw tekenen tenzij expliciet verzocht"). De sprite is de verkleining van het model zelf. Repareer alleen wat de verkleining kapotmaakt, per pixel naar het model. Meld per zone hoeveel pixels afwijken. Zet deze regel letterlijk in elke makeropdracht.
3. **"Rustiger" is verknald** (Jordi, 27 nov: "een ander woord voor hertekend naar pixelblur en dus compleet verknald"). Niets gladstrijken, middelen of detail wegpoetsen. Drukte los je op met scherpe vormen uit het model, of laat haar staan en laat Jordi kiezen.
4. **Het gezicht is het allerbelangrijkste** (Jordi, 20 nov). Geen eigen ogen of mond verzinnen: uit het model, of 1-op-1 uit een bestaande Gen 3-sprite. Elk oog houdt een pupil, ook als het maar 2–3 px is.
5. **Volume komt uit het model.** Zelf verzonnen schaduw geeft rechte banden en platte vlakken, de vaste fout. Neem de helderheid per pixel over; ronde vormen krijgen gebogen grenzen; elk groot vlak heeft licht, midden en schaduw.
6. **Goedgekeurd is bevroren**, bewezen met een pixeldiff van 0 buiten de opdracht. Wat Jordi niet noemt, is niet automatisch goed: vragen.
7. **Jordi's woorden letterlijk** in `SPEC.md` en in de opdracht. Een eigen idee heet "voorstel Claude" en komt náást zijn versie, niet eroverheen. Onduidelijk welk onderdeel of welke richting hij bedoelt: eerst aanwijzen of vragen.
8. **Meten, niet beweren.** Vergelijk met echte Gen 3-sprites (`anim_front_gba.png` + `normal_gba.pal`; de gewone bestanden zijn Gen 4/5-stijl) en met de maatstaf: `skinguin/af/`, `dundragoon/af/`, `zapacha/af/`, `princadee/af/`. Geloof een makerrapport niet zonder zelf te kijken.
9. **Alle versies tonen** (Jordi, 16 dec): elke gemaakte versie op één vel, ook de afgekeurde, op 64×64 én 8×. Daarna alleen aanpassen wat hij noemt. (Vervangt de regel van 15 nov om tussenrondes niet te sturen.)
10. **Kleine stappen, geen maximum aantal rondes** (Jordi, 6 nov: "als we zo telkens met kleine stapjes werken komen we er wel"): één onderdeel per ronde.

## Hoe een Gen 3-sprite eruitziet
- 64×64, hooguit 15 kleuren plus transparant. Driekwart naar links-voor; de kop draait iets meer naar de kijker dan het lijf.
- Licht linksboven. Per kleurgroep ongeveer drie tinten plus omlijning, stappen van ±30–40 helderheid; heeft het model er meer, volg het model.
- Buitenlijn 1 px: zwart alleen aan de schaduwkant, een donkere eigen tint aan de lichtkant. Binnenlijnen nooit zwart, alleen waar vorm over vorm valt.
- Geen losse pixels of vlekjes onder 3 px (behalve glans), geen trapjes, geen tinten evenwijdig aan de rand.
- Verre ledematen hoger, erachter en donkerder. Snavels en dunne delen minstens 2 px en niet vóór een donker vlak.

## Werkwijze
1. Ontwerp met Jordi; zijn woorden in `SPEC.md`, zijn beelden in `referenties/`. Prompts voor Gemini: `GEMINI.md`.
2. Model verkleinen, meten en overnemen: `SPRITE_WERKWIJZE.md` → "Gemini-model namaken". Zonder model eerst een bron zoeken (foto, bestaande sprite, krabbel): Claude is beter in namaken dan in zelf bedenken.
3. Eén maker, daarna kijkt Claude zelf op 8× naast het model, dan één verse keurder. Die toetst alleen de twee eisen van regel 1, plus volume, belijning en tinten.
4. Op één vel naar Jordi, en verder in kleine rondes. Af: `af/<naam>.png`, SPEC, changelog en stand.

Eerst alleen ontwerp en frontsprite; frame 2, rug, icoon, shiny en data komen later voor alle soorten samen.
