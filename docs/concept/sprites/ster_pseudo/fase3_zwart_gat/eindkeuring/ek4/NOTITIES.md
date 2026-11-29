# ek4: eindkeuring Dragonfly Cave op ek3 (Jordi over ek3: "ne edit is hem! eindkeuring?")

Vorm van ek3 bevroren. Alleen tinten, schaduw en belijning (DC-gids r. 80–170 en 340–470: outline base in de eigen donkerste tint,
zwart alleen als outline shadow aan de schaduwkant, binnenlijnen 1 px, outline highlights binnen de lijn, geen licht op de buitenrand),
gelijk aan hoe Dundragoon/Skinguin/Zapacha/Princadee het doen. Tinten gemeten op het model (`lum.py`: lokale fit per zone, mediaan
modelhelderheid per spritepixel).

Bestanden: `ek4.png` (+ `_8x`), `ek4_dij.png` (+ `_8x`, losse variant), `vel.png` (ek4 | ek4_dij | ek3 op 8×; voorste dij 12×
ek3 | ek4 | ek4_dij | model; 1×/2× licht en donker; maatstaf Dundragoon en Princadee op 4×). Opnieuw bouwen: `python3 ek4.py; python3 check.py; python3 vel.py`.
Hulp: `analyse.py` (licht op buitenrand, zwart aan de lichtkant, kleine tintclusters), `lum.py` (modelhelderheid per pixel), `crop.py` (uitsnede 20× met raster).

## ek4: 15 pixels anders dan ek3, alpha-diff 0 (`check.json`)
| zone | px | wat |
|---|---|---|
| staart (vlak bij de spies) | 5 | (49,53) (50,52) licht 4 op de buitenrand → 3 (outline highlight); hooglicht 1 px naar binnen (49,54) (50,53) 2 → 4; (54,48) dubbele zwarte hoek in de onderrand → 2 (lijn 1 px) |
| achterste dij | 5 | (50–52,34) lichte strook 3 tussen oranje en dij → 2 (model 23–26, donkere plooi); (55,41) (55,42) dubbele zwarte onderlijn → 2 (model 24/32) |
| achterste voet | 2 | (58,45) (59,46) licht 4 onderaan in de schaduw → 3 (model 45) |
| voorste dij | 1 | (51,22) los lichtvlekje 4 → 3 (model 57) |
| kop | 1 | (24,22) 2 → 1: de losse zwarte pixel (23,23) wordt weer één plooilijn met de kaaklijn (25,22)–(26,21/22), zoals de plooi in het model (min. helderheid 0) |
| bol-rand | 1 | (41,20) los lichtvlekje 4 in het zwart → 1 (model 33) |
[y,x]-coördinaten. Ogen, oranje strepen (0), spiraal/kern/blauw-wit (0), scherven (0), kopvorm: ongewijzigd. Palet gelijk, 11 kleuren, 13 losse stukken.

Gecontroleerd en goed gelaten: scherven (selout 2 boven/links, zwart onder/rechts, facetten binnen; geen licht op de rand),
kopbelijning (selout 2/3 aan de lichtkant, zwarte boog linksonder), dijen/voeten zwart aan de onderkant, staartspies en dunne
scherfpunten met licht op de rand (te smal voor lijn + vulling, zoals in ek1), zwarte bolrand (de bol is zelf zwart).
Ter info (niet aangeraakt, bevroren): oranje strepen raken op een paar plekken de buitenrand (nek, bol links), zonder lijn erbuiten.

## ek4_dij: variant, 8 pixels anders dan ek4 (alleen y50–55, x21–25; alpha +4)
Voorste dij-omtrek als boog uit het model (dekking per pixel, lokale fit S 11,8): links x22, x22, x21 ×4, dan (54,22) → onderkant
(55,23–25) 3 breed → terug omhoog (54,26–27) → kniekuil (55,26–27) leeg (model 2/39 %) → scheen. Was: vlakke onderrand (54,22–27).
- alpha erbij: (50,21) selout 2 (model 70 %); (55,23) (55,24) (55,25) zwart, onderkant schaduwzijde (model 26 %: laagste punt van de bolle onderkant).
- binnen geworden: (54,23–25) zwart → 2 (model 25–30); (50,22) 2 → 4: hooglichtstreep (48,23–24)–(49,23)–(50,22) loopt nu door zoals in het model (109).
Jordi kiest: ek4 of ek4_dij.
