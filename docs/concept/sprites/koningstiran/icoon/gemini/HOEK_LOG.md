# Test H2: kijkhoek van bovenaf (Sunperor), log

Opdracht (Jordi, 29 nov): "Iconen, test H2: kan Gemini ook Sunperor en Curiqui in de icoonhoek zetten? Alleen de kijkhoek; het icoon bouwen pas als ik daarom vraag." Werkwijze = test H (`awki/icoon/gemini/HOEK_LOG.md`, sjabloon h_r2b), niet aangepast.
Bijlage bij elke prompt: alleen `front_8x.png` (front `koningstiran/af/sapa_inca.png` op 8×), elk in een nieuw Gemini-gesprek. Resultaten: `h_r<ronde><letter>.png`. Referentievel: `h_ref.png` (front 4×, icoon 8×, 1×-strook; `icoon_pijplijn/h2_ref.py`).
Eerdere icoonpogingen (`graphics_proef/icoon_r3–r5`): kroon overheerst, gezicht te klein.

## Stap 1: vergelijkingspunt (rechtopstaande vogels met kroon/kuif)
Empoleon (kroon), Noctowl (oorpluimen), Kingambit (grote kroon). Hoogte/breedte front → icoon: Empoleon 1,00 → 1,09; Noctowl 1,50 → 1,28; Kingambit 1,23 → 1,20; Sunperor front 1,35. Ter vergelijking Pidgeotto (liggende vogel) 1,07 → 0,95.
- **Blijven rechtop:** anders dan Pidgeotto gaan rechtopstaande vogels in het icoon niet liggen; het lijf wordt gedrongen (korter, geen nek), de kop zit direct op het lijf.
- **Kop:** groot, ±40–50 % van de hoogte inclusief kroon; we kijken iets op de kruin (Noctowl: platte bovenkant van de kop). Het gezicht met de ogen is volledig zichtbaar onder de kroon (Kingambit: ogen onder het blad; Empoleon: oog onder de drietand).
- **Kroon/kuif:** blijft, en blijft hoog boven de kop: ±35–40 % van de icoonhoogte (Empoleon ±10/25, Kingambit ±12/30). Hij bedekt het gezicht nergens.
- **Rug en vleugels:** vleugels dicht en hangend langs het lijf (Empoleon: gespreide flippers → hangend); aan de verre kant zie je een stuk rug/vleugel (Noctowl grijze verre vleugel, Empoleon cape rechts).
- **Poten:** stompjes of niet zichtbaar onder de buik.
- **Buik:** kleiner vlak dan in de front (Noctowl, Empoleon).

## Checklist (elk Gemini-resultaat, naast `h_ref.png`)
| # | Punt | Haalt het als |
|---|---|---|
| S1 | Gezicht vrij en groot | Het hele gezicht (oranjerood masker, grijze haaksnavel, ogen) is zichtbaar vóór/onder de kroon, niet afgedekt; kop + gezicht minstens zo groot als in de front t.o.v. het lijf |
| S2 | Kroon zoals de front, niet overheersend | Waaier oranje met paarse rand en gouden stippen, achter/boven de kop; hooguit ±40 % van de figuurhoogte (front ±48 %) |
| S3 | Van bovenaf | We zien de bovenkant van de kop en een stuk rug/schouder aan de verre kant; geen nek; lijf gedrongen (h/b ≤ 1,3, front 1,35) |
| S4 | Vleugels dicht | De geheven verre vleugel ligt omlaag langs het lijf; niets steekt meer zijwaarts uit |
| S5 | Poten verkort | Alleen korte stompjes/voeten onder de buik |
| S0 | Herkenbaar Sunperor | Donkerbruin lijf, gele buik, gouden poten, kroon en masker zoals de front; niets nieuws; geen balletje/chibi |

## Ronde 1
Opbouw: 1a = sjabloon h_r2b vertaald naar een rechtopstaande vogel (kop direct op het lijf, schouders/rug aan de verre kant, kroon staat achter de kop iets achterover, gezicht ervoor; verre vleugel dicht; gezichtskenmerk = masker met snavel); 1b = 1a met de kroon ver achterover over kop en schouders; 1c = 1a met de lijfzinnen van het origineel (hele rug, buik als strook, staart hoger dan de kop: de liggende vogel zoals Pidgeotto). Geen "icon"/"chibi", geen andere soort.

### h_r1a (rechtop, kroon iets achterover)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head; its big fan-shaped crown stays the same size and shape, standing up behind its head and tilted slightly backward, so its whole face is in front of the crown and clearly visible; we see the top of its shoulders and part of its back on the far side; its head sits directly on its body, with no neck showing; its body looks shorter; its legs look short and its feet are partly hidden under its belly. One pose change: the far wing, which is raised in my image, is now folded down, so it hangs closed along its side. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the fan-shaped crown with its purple edge and gold dots, and the orange-red mask across its eyes with the pale grey hooked beak, which stays visible. It stands upright; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r1b (1a + kroon ver achterover)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head; its big fan-shaped crown stays the same size and shape, tilted far back so that it lies back over the top of its head and shoulders, so its whole face is in front of the crown and clearly visible; we see the top of its shoulders and part of its back on the far side; its head sits directly on its body, with no neck showing; its body looks shorter; its legs look short and its feet are partly hidden under its belly. One pose change: the far wing, which is raised in my image, is now folded down, so it hangs closed along its side. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the fan-shaped crown with its purple edge and gold dots, and the orange-red mask across its eyes with the pale grey hooked beak, which stays visible. It stands upright; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r1c (1a + liggend lijf zoals het sjabloon)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head; its big fan-shaped crown stays the same size and shape, standing up behind its head and tilted slightly backward, so its whole face is in front of the crown and clearly visible; we see its whole back from neck to tail; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; the tail end of its body is higher in the picture than its head; its legs look short and its feet are partly hidden under its belly. One pose change: the far wing, which is raised in my image, is now folded down, so it hangs closed along its side. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the fan-shaped crown with its purple edge and gold dots, and the orange-red mask across its eyes with the pale grey hooked beak, which stays visible. It stands; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### Uitkomst ronde 1
Jordi: "Bij geen enkele is de staf nog de staart, maar ik vind het niet zo erg als dat in een icoon verloren gaat. C is wel een heel ander soort dier geworden. Wat vind je van A en B?"
Hoogte/breedte (figuur): front 1,35; h_r1a 1,65; h_r1b 1,63; h_r1c 1,37. Kop (incl. masker, zonder kroon) ±24 % van de hoogte in r1a (front ±16 %).

| | S1 gezicht | S2 kroon | S3 van boven | S4 vleugel | S5 poten | S0 |
|---|---|---|---|---|---|---|
| r1a | ja: masker, oog en snavel helemaal vrij, kop groter dan in de front | half: zoals de front, maar nog ±⅓–½ van de hoogte | nee: geen kruin te zien (kroon erop), lijf juist slanker (1,65) | ja | half: gouden poten nog lang | ja (staf niet meer de staart; Jordi: niet erg) |
| r1b | half: kroon hangt als een klep over de kop, masker wordt een strook | half: punt hangt rechts omlaag (lijkt een muts) | nee (1,63) | ja | half | half: kroonvorm nieuw |
| r1c | ja | nee: kroon staat als een kam opzij | half: rug, maar lijf als een kip | nee: verre vleugel steekt uit | ja | nee: "een heel ander soort dier" (Jordi) |

Conclusie ronde 1: r1a is de beste basis (gezicht vrij, vleugel dicht, herkenbaar). Wat nog niet lukt: de hoek van boven (S3) en de kroonmaat (S2); "kroon ver achterover" (r1b) bedekt het gezicht, het liggende lijf (r1c) maakt er een ander dier van.

## Ronde 2 (verder op r1a)
2a = r1a letterlijk opnieuw (herhaalbaar?); 2b = r1a + de kroon wordt zelf ook van boven gezien ("narrower arc"); 2c = r1a + poten onder de buik, alleen de voeten.

### h_r2a (r1a opnieuw)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head; its big fan-shaped crown stays the same size and shape, standing up behind its head and tilted slightly backward, so its whole face is in front of the crown and clearly visible; we see the top of its shoulders and part of its back on the far side; its head sits directly on its body, with no neck showing; its body looks shorter; its legs look short and its feet are partly hidden under its belly. One pose change: the far wing, which is raised in my image, is now folded down, so it hangs closed along its side. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the fan-shaped crown with its purple edge and gold dots, and the orange-red mask across its eyes with the pale grey hooked beak, which stays visible. It stands upright; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r2b (r1a + kroon als smallere boog)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head; its big fan-shaped crown stays the same size and shape, standing up behind its head and tilted slightly backward, and because we see it from above too, it looks like a narrower arc behind its head; its whole face is in front of the crown and clearly visible; we see the top of its shoulders and part of its back on the far side; its head sits directly on its body, with no neck showing; its body looks shorter; its legs look short and its feet are partly hidden under its belly. One pose change: the far wing, which is raised in my image, is now folded down, so it hangs closed along its side. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the fan-shaped crown with its purple edge and gold dots, and the orange-red mask across its eyes with the pale grey hooked beak, which stays visible. It stands upright; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r2c (r1a + alleen voeten)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head; its big fan-shaped crown stays the same size and shape, standing up behind its head and tilted slightly backward, so its whole face is in front of the crown and clearly visible; we see the top of its shoulders and part of its back on the far side; its head sits directly on its body, with no neck showing; its body looks shorter; its legs are hidden under its belly, so only its feet show. One pose change: the far wing, which is raised in my image, is now folded down, so it hangs closed along its side. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the fan-shaped crown with its purple edge and gold dots, and the orange-red mask across its eyes with the pale grey hooked beak, which stays visible. It stands upright; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### Uitkomst ronde 2
Hoogte/breedte: r1a 1,65; r2a 1,67; r2b 1,69; r2c 1,61 (front 1,35). Kroon van de top tot het laagste paars: r1a 49 %, r2a 54 %, r2b 50 %, r2c 51 %.
Nieuw t.o.v. ronde 1: in alle drie is de **kruin** te zien (bruine kop onder de kroon); het gezicht blijft vrij.

| | S1 gezicht | S2 kroon | S3 van boven | S4 vleugel | S5 poten | S0 |
|---|---|---|---|---|---|---|
| r2a (r1a opnieuw) | ja | nee (54 %, rechts hangt hij af) | half: kruin ja, lijf slank (1,67) | ja | half: één stompje | ja; staf weg |
| r2b (smallere boog) | ja | nee (50 %): boog niet smaller | half (1,69) | ja | ja | ja; staf weg |
| r2c (alleen voeten) | ja | nee (51 %) | half (1,61) | ja | ja | ja, met staf |

Conclusie ronde 2: herhaalbaar in grote lijnen (r2a ≈ r1a, maar zonder staf). "narrower arc" doet niets (verhoudingsverzoek, zoals de GEMINI.md-les). "Alleen voeten" werkt. Open: de kroon blijft ±50 % (rechterkant hangt omlaag) en het lijf blijft slank.

## Ronde 3 (verder op r2c)
3a = r2c opnieuw; 3b = r2c + de kroon als halve cirkel met beide uiteinden op ooghoogte (ligging, niet maat); 3c = r2c + lijf kort en rond, ongeveer zo breed als de kroon.

### h_r3a (r2c opnieuw)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head; its big fan-shaped crown stays the same size and shape, standing up behind its head and tilted slightly backward, so its whole face is in front of the crown and clearly visible; we see the top of its shoulders and part of its back on the far side; its head sits directly on its body, with no neck showing; its body looks shorter; its legs are hidden under its belly, so only its feet show. One pose change: the far wing, which is raised in my image, is now folded down, so it hangs closed along its side. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the fan-shaped crown with its purple edge and gold dots, and the orange-red mask across its eyes with the pale grey hooked beak, which stays visible. It stands upright; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r3b (r2c + kroonuiteinden op ooghoogte)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head; its big fan-shaped crown stays the same size and shape, standing up behind its head like a half circle, with both ends of the crown at the height of its eyes, not hanging lower, so its whole face is in front of the crown and clearly visible; we see the top of its shoulders and part of its back on the far side; its head sits directly on its body, with no neck showing; its body looks shorter; its legs are hidden under its belly, so only its feet show. One pose change: the far wing, which is raised in my image, is now folded down, so it hangs closed along its side. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the fan-shaped crown with its purple edge and gold dots, and the orange-red mask across its eyes with the pale grey hooked beak, which stays visible. It stands upright; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r3c (r2c + lijf rond, zo breed als de kroon)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head; its big fan-shaped crown stays the same size and shape, standing up behind its head and tilted slightly backward, so its whole face is in front of the crown and clearly visible; we see the top of its shoulders and part of its back on the far side; its head sits directly on its body, with no neck showing; its body looks short and round, about as wide as its crown; its legs are hidden under its belly, so only its feet show. One pose change: the far wing, which is raised in my image, is now folded down, so it hangs closed along its side. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the fan-shaped crown with its purple edge and gold dots, and the orange-red mask across its eyes with the pale grey hooked beak, which stays visible. It stands upright; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

Jordi (tijdens ronde 3): "ja, ik wil er uiteindelijk wel naartoe dat ik niet 9 keer per design gemini prompts hoef te copy pasten he, dat is puur voor de test nu". Doel voor het rapport: één sjabloon per bouw dat zonder rondes werkt (1 prompt, hooguit 2–3 pogingen).

### Uitkomst ronde 3
Hoogte/breedte: r3a 1,63; r3b 1,57; r3c 1,59. Kroon (top tot laagste paars): r3a 48 %, r3b 53 %, r3c 52 %.
- r3a ≈ r2c: **herhaalbaar** (staf, kruin, masker vrij, vleugel dicht, voetjes).
- r3b (uiteinden op ooghoogte): kroon iets symmetrischer, maar de rechterkant hangt nog; staf weg; buik bleker (nieuw, S0 half).
- r3c (lijf rond): geen verschil met r3a. Verhoudingsverzoeken doen niets (derde keer: "narrower arc", "ends at eye height", "round").

**Correctie op S2:** nagemeten op de echte iconen: de Empoleon-kroon loopt tot rij 14 van 25 (56 %), het Kingambit-blad tot ±40 %. Sunperor met ±50 % valt daartussen: S2 = ja (de 40 % in de checklist was te streng; zelf geschat, niet gemeten).
Stand na 3 rondes (beste: r2c/r3a): S1 ja, S2 ja, S4 ja, S5 ja, S0 ja; **S3 half**: de kruin is te zien, maar het lijf blijft slank (1,6; Empoleon/Kingambit/Noctowl-iconen 1,1–1,3).

## Ronde 4 (verder op r3a; pose i.p.v. verhouding)
4a = r3a + het lijf leunt iets voorover (meer rug, minder hoogte); 4b = r3a + hij zit laag op zijn poten (zoals een rustende vogel; Noctowl-icoon).

### h_r4a (r3a + iets voorover)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head; its big fan-shaped crown stays the same size and shape, standing up behind its head and tilted slightly backward, so its whole face is in front of the crown and clearly visible; we see the top of its shoulders and part of its back on the far side; its head sits directly on its body, with no neck showing; its body looks shorter; its legs are hidden under its belly, so only its feet show. One pose change: the far wing, which is raised in my image, is now folded down, so it hangs closed along its side. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the fan-shaped crown with its purple edge and gold dots, and the orange-red mask across its eyes with the pale grey hooked beak, which stays visible. It stands, leaning its body a little forward, so we see more of its back; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r4b (r3a + laag zittend)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head; its big fan-shaped crown stays the same size and shape, standing up behind its head and tilted slightly backward, so its whole face is in front of the crown and clearly visible; we see the top of its shoulders and part of its back on the far side; its head sits directly on its body, with no neck showing; its body looks shorter; its legs are hidden under its belly, so only its feet show. One pose change: the far wing, which is raised in my image, is now folded down, so it hangs closed along its side. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the fan-shaped crown with its purple edge and gold dots, and the orange-red mask across its eyes with the pale grey hooked beak, which stays visible. It sits low on its feet, like a perched bird at rest; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### Uitkomst ronde 4
Jordi: "deze hebben beide een raar perspectief". Gezien: in r4a en r4b zakt de kop onder de kroon weg (masker wordt een strook, kruin weg); de kroon staat als een hoed op het lijf. Voorover leunen of laag zitten maakt het lijf niet korter, alleen de kop kleiner.
Conclusie na 4 rondes (11 prompts): beste = r2c/r3a (herhaalbaar). Vel: `h_vel_beste.png` (front, r1a, r2c, r3a, Empoleon/Noctowl/Kingambit-icoon).
Claude stelde voor: A) r3a als model, B) ronde 5 (lijf iets weggedraaid), C) "lukt niet" omdat Gemini een rechtopstaand dier niet kantelt.
Jordi: "gemini kantelt het dier wel, alleen de kroon vindt hij lastig om te interpreteren, wat ik begrijp, want het is niet gedefinieerd hoe breed deze is, alleen bij 1c doet hij dat, omdat hij daar wat meer een kippen lichaam ervan maakt. Imo wijkt dit niet zo erg af van andere lange rechtopstaande pokemon, vergelijk het eens met decidueye?"
Vergelijking (`h_vel_decidueye.png`): Decidueye front 1,42 → icoon 1,32: blijft lang en rechtop; kap + kop bovenaan ±de helft van de hoogte, gezicht eronder vrij, vleugels als mantel langs het lijf, korte poten. r3a (1,63) heeft dezelfde opbouw. Claude's conclusie "kantelt niet" klopte niet; de vergelijkingssoorten (Empoleon/Noctowl) waren gedrongener dan nodig voor een lange rechtopstaande soort.
Claude (nagemeten): Decidueye verandert in het icoon weinig in hoek of pose; alleen verhoudingen (kap/kop groter, poten stompjes). r3a heeft geen echte hoek van bovenaf (front zonder vleugel 1,55, r3a 1,63; alleen de kruin is zichtbaar), maar bij deze bouw hoeft dat niet.
Jordi: "ja je mag 3a dan vastleggen."

## Uitkomst
**Model voor het icoon: `h_r3a.png`** (4 rondes, 11 prompts; herhaalbaar: r2c ≈ r3a). Gezicht vrij, kruin zichtbaar, vleugel dicht, alleen voeten, staf blijft. Verhoudingen (kop groter, poten korter) doet het icoonrecept.
