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
