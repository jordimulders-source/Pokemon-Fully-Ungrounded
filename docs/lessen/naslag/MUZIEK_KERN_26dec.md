# Een nummer maken: de kern (altijd eerst lezen)

Samenvatting van alle muzieklessen (26 dec, na Battle! Klunp). Naslag bij twijfel: `MUZIEK.md` (alle lessen met Jordi's woorden), `MUZIEK_MELODIE.md`
(melodie verdelen), `tools/grounded/MUZIEK.md` (techniek), `docs/concept/MUZIEK.md` (status en oordelen per nummer). Spreekt iets elkaar tegen, dan geldt deze pagina.

**Eerst ook `docs/concept/muziek/GO_NOGO.md`** (wat Jordi goed en fout vindt, op een rij) en de meettabel in `THEMA_ONDERZOEK.md` (hoe Emerald een route, stad en gevecht opbouwt).

## 0. Vóór de eerste noot (Jordi, 27 dec: "je doet weer hetzelfde als altijd, weer een instrument de hele melodie laten bepalen")
Ging mis bij Discogrot ronde 1: `MUZIEK_MELODIE.md` niet gelezen, en gemiddelde metingen ("genoeg lijnen") als goedkeuring gebruikt. Daarom, ook voor korte clips en ook bij een genre:
1. Lees **eerst** `MUZIEK_MELODIE.md` en `docs/concept/muziek/LAGEN_STUDIE.md`.
2. Schrijf **eerst twee of drie partijen die elk los te zingen zijn, plus een bas met een eigen riff**; pas daarna instrumenten kiezen. Nooit "groove, en vanaf maat 9 de melodie op één geluid".
3. Minstens twee delen zonder leidende melodie. Wat gezongen wordt gaat van de een naar de ander, met pauzes die een ander vult.
4. Een doorlopend tokkelfiguur is óók één instrument dat alles doet: verdeel het over partijen, met gaten.
5. **`python3.11 tools/grounded/solist_check.py <bpm> <midi>` moet "door" zeggen**; anders niet naar Jordi. Door de controle is nog niet goed: hij vangt alleen deze ene fout.

## 1. De volgorde die werkt
Klunp was zo in een dag af: vijf rondes korte clips, daarna drie opgenomen versies van het hele nummer. Battle! Trainer kostte vijftien rondes.

1. **Eerst praten.** Waar is het nummer voor, wat draagt het, wat moet je erbij voelen? Niet uit jezelf componeren (Jordi, 23 dec). Vraagt hij theorie, leg uit en geef een advies; klopt iets niet, zeg het.
2. **Kijken wat er al is.** `git fetch origin main`, de status in `docs/concept/MUZIEK.md`, en de opbouw van eerdere nummers. Kies iets anders als drager dan de vorige keer: riff, beat, bas, akkoorden, vraag en antwoord, melodie.
3. **Korte clips naast elkaar** (10 tot 40 s, drie tot vijf stuks), elk een echt ander idee en elk een klein geheel. Jordi kiest een basis. Zoekt hij een moment of een klank: een reeks met steeds één verschil.
4. **De basis bevriezen.** Wat hij goed noemt verandert niet meer; bewijs het met een notenvergelijking.
5. **De clip op zijn plek laten horen:** onder een echt gevecht of op een kaart (`klunp_gevecht.py` is het voorbeeld). Dan pas blijkt of het past.
6. **De opbouw in één zin van Jordi**, letterlijk noteren en nabouwen. Heeft hij er geen, stel er een voor.
7. **Het hele nummer**, daarna per ronde alleen wat hij noemt.
8. **Af:** in de ROM, jukebox, koppelen, documenteren (zie 6).

Klopt de opzet niet ("teveel hetzelfde nummer", "geen geheel"): opnieuw beginnen in plaats van oplappen. Is alleen een onderdeel fout: precies dat onderdeel.

## 2. Wat een nummer goed maakt
- **Iets draagt het nummer, maar niet één instrument.** Eén geluid dat met weinig eronder veel noten achter elkaar speelt is de vaste fout. Verdubbelen of van instrument wisselen lost dat niet op.
- **Rijk = verschillende lijnen tegelijk**, elk met een eigen ritme en hoogte. De bas heeft een eigen partij. Kaal los je op door een lijn toe te voegen, niet door de melodie te verzwakken; een te druk deuntje juist door minder noten.
- **Eén motor, veranderende lagen.** Herhaling mag en kan juist hypnotiseren, zolang drums en lagen eromheen veranderen. Elk deel iets compleet anders is "een troep".
- **Een opbouw wordt ingelost.** Na een roffel of loopje landt de volle band op de eerste tel. Na een opbouw nooit leger worden, behalve als het stilvallen zelf het idee is.
- **Een climax is meer dan harder of hoger:** een nieuwe laag, een hoorbare bas, drums die meedoen. Een tweede climax is nooit een kopie van de eerste.
- **Overgangen in stappen.** Laat iets terugkomen terwijl het andere nog speelt: Klunps figuurtje komt met 1, 2, 3, 5 en dan 7 van de 7 noten terug. Dat kan alleen als beide delen erop geschreven zijn: zelfde toonladder, zinnen die samen uitkomen, vrije hoogte.
- **Tonen klinken door tot de volgende**, ook in een funky bas. Gaten zitten in het ritme, niet in te korte noten. Te kort = "afgekapt", "robotisch", "doom".
- **Zuiver eerst.** Lange noten en zware tellen op akkoordtonen; kwarttonen en wrijving zijn kruiden en komen in het voorbijgaan.

Per soort: een **gevecht** heeft een echte intro en een motor die niet stopt; een **gewone trainer** is licht en compact, geen boss; een **legendary** heeft een boog (melodie die groeit, climax rond de minuut, rust, terugkeer); een **dorp** heeft één motief en een stiller midden; een **genre** begint bij het gemeten ritme van echte nummers.

## 3. Hetzelfde team, een ander nummer
Zelfde klank, toonsoort en intro, maar een andere drager, andere tel en andere opbouw. Een nieuwe riff in dezelfde aankleding blijft hetzelfde nummer (Klunp ronde 1). Gedeelde intro = gedeelde code, en de MIDI's vergelijken (`klunp_intro_check.py`).

## 4. Wat Jordi zegt en waar je dan kijkt
| Hij zegt | Kijk naar |
|---|---|
| "chiptune", "1 toon", "budget" | te weinig verschillende lijnen; eigen partij voor bas en tweede stem |
| "doom" | te korte noten, steeds terugspringen naar een lage noot, vervorming, elke aanslag gelijk |
| "afgekapt", "lichte stilte" | nootlengte, release, en welke partijen op dat moment tegelijk stoppen |
| "klinkt als synth of piano" | noten boven de hoogste opname, opgerekte samples, gebroken akkoorden, herhaalde bends |
| "blikkerig" of "dof" | te veel hoog of te weinig midden in de drums |
| "teveel hetzelfde" | drager, tel en opbouw, of twee delen die noot voor noot gelijk zijn |
| "random", "geen geheel" | plek vastzetten, een motor laten doorlopen; niet nog een laag erbij |
| "te weinig climax" | is de bas te horen, speelt er meer mee dan ervoor, klopt de aanloop |
| "irritant hoog", "vals" | hoogste toon per deel, vibrato, botsing met bas of begeleiding |

Zijn oor klopt bijna altijd; de oorzaak meet je. Antwoord op zijn vraag met de meting ("zijn beide climaxen gelijk?" → ja, noot voor noot).

## 5. Controle vóór het naar Jordi gaat
- [ ] **0 weggevallen noten** (`a.strict = True`). Past een laag niet, schrap dan een bijpartij; kort de hoofdlijn niet in. Zonder eigen meting: ongeveer tien klanken tegelijk is vol.
- [ ] Wat goedgekeurd was, is noot voor noot gelijk.
- [ ] `solist_check.py` zegt "door" (zie 0).
- [ ] `dominant_check.py`: hoorbare partijen, verschillende lijnen, hoe vaak de bas te horen is.
- [ ] Opgenomen uit de game (`bleb_opnemen.py`, stereo); per deel sterkte en bas gemeten, geen ongewilde stilte, climax het sterkst.
- [ ] Zelf nagelopen op de tabel hierboven: valt hij op een bekende klacht, dan niet sturen.
- [ ] Alle versies met hetzelfde vaste volume, als mp3 in de chat, met de tijden van de delen.

Metingen vinden fouten; of het goed is bepaalt Jordi.

## 6. In de game zetten
1. Nummer in `songs.h`, `song_table.inc` en `midi.cfg`; controle `songtable_check.py`. Het volgende vrije nummer staat in het anker van `bleb_opnemen.py`, `motief_opnemen.py`, `trainer_intro_proef.py` en `klunp_gevecht.py`: die schuiven mee.
2. Jukebox (`tools/grounded/jukebox.py`) en de koppeling in `GetBattleBGM` of op de kaart. Daarna ook de jukebox-app verversen (`tools/grounded/jukebox_app.py`, zie `PRESENTATIE.md`).
3. In de emulator nakijken welk nummer echt speelt. Losse proef-MIDI's weghalen: zonder regel in `midi.cfg` breken ze `make`.
4. `make -j8`, daarna `make battlesim -j8`.
5. In de README van het nummer: opdracht en oordelen van Jordi **letterlijk**, tijden per deel, welke versie af is. Schrijf erbij wie een idee had: "prima" op een voorstel is geen eigen wens.

## 7. Niet doen
Noten of riffs van bestaande bands gebruiken (werkwijze wel); bladmuziek of opnames van anderen in de repo; een goedgekeurd nummer nog wijzigen; losse partijen sturen (losse delen mag); agents los van elkaar partijen laten schrijven; een ongevraagd nieuw nummer.
