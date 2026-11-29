# Test H: kijkhoek van bovenaf (Princadee), log

Opdracht (Jordi, 29 nov): alleen onderzoeken of Gemini Princadee in de juiste kijkhoek voor een party-icoon kan zetten; nog geen icoon bouwen. Vergelijkingspunt: Pidgeotto (front + icoon). Achtergrond: §0 nr. 28 in `docs/lessen/ICOON_WERKWIJZE.md`.
Bijlage bij elke prompt (tenzij anders vermeld): `front_8x.png`. Resultaten: `h_r<ronde><letter>.png`. Referentievel: `h_ref_pidgeotto.png` (front 8×, icoon 16×, raster per 8 resp. 4 px).

## Stap 1: wat de hoek van bovenaf zichtbaar maakt (Pidgeotto front → icoon)
Gemeten op `graphics/pokemon/pidgeotto/anim_front_gba.png` en `icon_gba.png` (het icoon kijkt naar links, de front naar rechts).
- **Verhouding:** front 44 × 47 px (h/b 1,07, staand); icoon 21 × 19 px (h/b 0,90, breder dan hoog).
- **Kop:** in de front staat de kop bovenop een rechtopstaand lijf, met de kruin ruim boven de schouders. In het icoon zit de kop vóór aan het lijf, ongeveer op de hoogte van de rug; geen nek te zien. Kop ±40 % van de breedte (front ±32 %).
- **Lijfas:** in de front verticaal. In het icoon liggend/diagonaal: kop voor en laag, achterkant met staartwaaier achter en hoog (de staart is het hoogste punt, rechtsboven).
- **Rug en vleugel:** in de front domineert de gele borst/buik. In het icoon zie je vooral de rug, met de gevouwen vleugel als groot vlak over het midden; de buik is alleen een smalle rand onderaan.
- **Poten:** in de front lange poten met tenen (±10 px). In het icoon korte stompjes direct onder de buik, geen dijen/scheenbenen.
- **Kuif:** ligt in het icoon naar achteren over de bovenkant van de kop (we kijken op de kruin), niet rechtop.

## Checklist (elk Gemini-resultaat, naast Pidgeotto)
| # | Punt | Haalt het als |
|---|---|---|
| H1 | Rug zichtbaar | De rug (bruin) is het grootste zichtbare vlak; de buik is hooguit een strook onderaan |
| H2 | Kop vóór, niet bovenop | De kop zit vóór aan het lijf, kruin (zonder kuif) hooguit iets boven de rug; geen zichtbare nek |
| H3 | Liggende lijfas | Het figuur is minstens zo breed als hoog (zonder kuifpunt); de achterkant/staart staat hoger dan in de front |
| H4 | Poten verkort | Alleen korte stompjes/voeten onder de buik; geen lange onderbenen zoals in de front |
| H5 | Kruin zichtbaar | De kuif ligt naar achteren over de kop; we kijken op de bovenkant van de kop |
| H0 | Herkenbaar Princadee | Kuif (gesloten, vlammend, paarse punt), gezicht en kleuren zoals de front; niets nieuws, geen balletje/chibi |

## Ronde 1
Opbouw: 1a = alleen camerawoorden; 1b = 1a met de camerawoorden vervangen door een beschrijving van wat zichtbaar is; 1c = 1b plus de vleugel dicht (zoals test P). Geen woord "icon" of "chibi" (route G: dan ontwerpt hij opnieuw); geen andere soort genoemd, geen tweede bijlage.

### h_r1a (camerawoorden)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, in the same pose, but from a different camera position: a high-angle camera that looks down on it from above at about 45 degrees. Only the camera moves; the creature itself does not change. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the closed flaming crest. It has two wings: the near wing is folded against its side and the far wing is raised behind its head, exactly as in my image. It stands; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r1b (beschrijven wat zichtbaar is, in plaats van de hoek)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, in the same pose, but seen from above, so that: we look down on the top of its head, with the crest lying back over it; we see its whole back from neck to tail; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; the tail end of its body is higher in the picture than its head; its legs look short and its feet are partly hidden under its belly. Only the viewpoint changes; the creature itself does not change. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the closed flaming crest. It has two wings: the near wing is folded against its side and the far wing is raised behind its head, exactly as in my image. It stands; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r1c (1b + vleugel dicht)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head, with the crest lying back over it; we see its whole back from neck to tail; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; the tail end of its body is higher in the picture than its head; its legs look short and its feet are partly hidden under its belly. One pose change: it has two wings, and the far wing, which is raised in my image, is now folded down, so both wings lie closed along its back. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the closed flaming crest. It stands; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### Uitkomst ronde 1
Jordi: "Alvast aantekening voor A en B. De pose mag in dit geval afwijken, dat gebeurt bij pidgeotto ook. Gezien een opgetilde vleugel het hele postuur anders maakt, maar onderzoek nu de angles en wat bruikbaar is en wat niet".
Hoogte/breedte (figuur, zonder witrand): Pidgeotto-icoon 0,90; h_r1a 1,05; h_r1b 0,76; h_r1c 0,88.

| | H1 rug | H2 kop vóór | H3 liggend, staart hoog | H4 poten | H5 kruin | H0 herkenbaar |
|---|---|---|---|---|---|---|
| r1a camerawoorden | nee (gele buik groot) | half (kop iets lager, wel nek) | nee (1,05; staart laag) | nee (lange poten) | nee | ja, maar het is de front in een vliegpose; de hoek is amper anders |
| r1b beschrijving | ja | ja | half (0,76 breed, maar staart wijst omlaag) | ja (stompjes) | ja (kuif ligt achterover) | half: verre vleugel werd een rode pluk achter de kop; witte keel als streep langs de buik |
| r1c beschrijving + vleugel dicht | ja | ja | ja (0,88; staart hoog rechtsboven, zoals Pidgeotto) | ja (één stompje) | ja (kuif ligt over kop en rug, paarse punt midden op de rug) | grotendeels: witte wang ontbreekt, kuif erg lang over de rug |

Conclusie ronde 1:
- Camerawoorden ("high-angle camera ... 45 degrees") doen vrijwel niets: Gemini tekent de front opnieuw (zoals test V).
- Beschrijven wat zichtbaar is werkt wel (r1b), maar met de opgeheven vleugel wordt het een zijaanzicht: de vleugel past niet in een bovenaanzicht en Gemini verbouwt hem tot een pluk.
- Beschrijving + vleugel dicht (r1c) geeft de opbouw van het Pidgeotto-icoon: kop linksonder, rug als grootste vlak, staart rechtsboven, 0,88. Bijna alle punten; open: witte wang weg, kuif misschien te ver over de rug (hoek ligt eerder dichter bij recht van boven dan 45°).

## Ronde 2 (verder op r1c)
2a = r1c letterlijk opnieuw (is het herhaalbaar? GEMINI.md: een nieuw gesprek garandeert geen nieuw beeld, en ook niet hetzelfde); 2b = r1c + de witte wang/keel benoemd; 2c = r1c + "about 45 degrees, not straight down" (iets minder van boven, meer gezicht).

### h_r2a (r1c opnieuw, ongewijzigd)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head, with the crest lying back over it; we see its whole back from neck to tail; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; the tail end of its body is higher in the picture than its head; its legs look short and its feet are partly hidden under its belly. One pose change: it has two wings, and the far wing, which is raised in my image, is now folded down, so both wings lie closed along its back. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the closed flaming crest. It stands; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r2b (r1c + witte wang)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head, with the crest lying back over it; we see its whole back from neck to tail; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; the tail end of its body is higher in the picture than its head; its legs look short and its feet are partly hidden under its belly. One pose change: it has two wings, and the far wing, which is raised in my image, is now folded down, so both wings lie closed along its back. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the closed flaming crest and the white patch on its cheek and throat, which stays visible. It stands; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### h_r2c (r1c + 45 graden, niet recht van boven)
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above at about 45 degrees (not straight down, so its face stays visible from the side), so that: we look down on the top of its head, with the crest lying back over it; we see its whole back from neck to tail; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; the tail end of its body is higher in the picture than its head; its legs look short and its feet are partly hidden under its belly. One pose change: it has two wings, and the far wing, which is raised in my image, is now folded down, so both wings lie closed along its back. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including the closed flaming crest. It stands; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```

### Uitkomst ronde 2
Hoogte/breedte: h_r2a 1,00; h_r2b 0,83; h_r2c 0,80 (Pidgeotto-icoon 0,90). Vel: `h_vel_r2.png` (Pidgeotto front/icoon, Princadee front, r2b, r2c).

| | H1 rug | H2 kop vóór | H3 liggend, staart hoog | H4 poten | H5 kruin | H0 herkenbaar |
|---|---|---|---|---|---|---|
| r2a (r1c opnieuw) | ja | ja | nee: steil duikend, kijkt naar **rechts** | ja | ja | nee: gezicht klein in de hoek, kuif lijkt een losse veer op de rug |
| r2b (+ witte wang) | ja | ja | ja (0,83; staart rechtsboven het hoogst) | ja (twee stompjes) | ja (kuif ligt over de kruin, paarse punt omhoog) | ja: kuif, witte wang, oog, gele buik, rode staart, vleugelpunt in vuurkleuren |
| r2c (+ 45°) | ja | ja | ja (0,80; staart iets lager dan r2b) | ja | ja | ja; iets meer zijaanzicht en meer buik dan r2b |

Conclusie ronde 2:
- **Niet herhaalbaar:** dezelfde prompt als r1c gaf een totaal ander beeld (r2a, gespiegeld en duikend). Eén resultaat per prompt zegt dus weinig; reken op een paar pogingen.
- **De witte wang noemen (r2b) zette ook het gezicht goed:** de kop draait naar de kijker, de hele opbouw volgt het Pidgeotto-icoon (kop links, rug, vleugelpunt, staart rechtsboven). r2b haalt alle punten.
- **"45 degrees, not straight down" (r2c)** werkt ook, maar maakt het iets meer een zijaanzicht; r2b zit dichter bij het Pidgeotto-icoon.
- Stopregel gehaald (alle punten + herkenbaar): r2b en r2c naast Pidgeotto aan Jordi voorgelegd.

## Uitkomst
Jordi: "voor het blote oog is het ook B." · "deze test met de hoek voor r2b met vlag en wimpel is geslaagd". Model voor het icoon: `h_r2b.png`.

## Sjabloon (beste prompt, = h_r2b)
Bijlage: alleen de eigen front (8×), nieuw gesprek per poging; 2–3 pogingen en de beste kiezen (h_r2a liet zien dat dezelfde prompt ook mis kan gaan). `<...>` per soort invullen.
```
This is a Pokémon battle sprite of my creature. Draw the same creature again, seen from above, so that: we look down on the top of its head<, with the crest lying back over it>; we see its whole back from neck to tail; its belly is only a thin strip along the bottom; its head sits at the front end of its body, hardly higher than its back, with no neck showing; the tail end of its body is higher in the picture than its head; its legs look short and its feet are partly hidden under its belly. One pose change: <the part that sticks out, e.g. "it has two wings, and the far wing, which is raised in my image, is now folded down, so both wings lie closed along its back">. Nothing else about the pose changes. Three-quarter view facing left, as in my image. Keep exactly the same design and colors, including <main feature> and <one face feature>, which stays visible. It stands; it does not lie down or curl up. The eyes stay clearly visible, with the same eye style as in my image. Do not add anything new and do not redesign it.

Same art style as my image: Gen 3 pixel art with a dark outline and shading (light from the upper left), on a 64 by 64 pixel grid, shown enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no effects, no text.
```
Werkte: beschrijving van wat zichtbaar is; uitstekend deel dicht; een gezichtskenmerk noemen (keert het gezicht naar de kijker). Werkte niet: alleen camerawoorden (r1a = front opnieuw); de opgeheven vleugel houden (r1b = zijaanzicht, vleugel werd een pluk). Neutraal: "about 45 degrees, not straight down" (r2c, iets meer zijaanzicht). Geen "icon"/"chibi" in de prompt (route G) en geen andere soort noemen.

## Sjabloon v2 (test H2, 29 nov: Sunperor en Curiqui)
Algemene versie per bouw: `icoon_pijplijn/RAPPORT_TEST_H2.md` → "Sjabloon v2". Het sjabloon hierboven (h_r2b) is daarin het blok "liggend".
