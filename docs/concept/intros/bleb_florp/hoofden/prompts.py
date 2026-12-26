"""Schrijft de vier hoofdprompts (PROMPT_<florp>.txt). python3 prompts.py"""
import os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
T = """The attached image is a finished pixel art character for a Game Boy Advance game, seen from the side. Draw a completely NEW picture: a large close-up of ONLY ITS HEAD, now turned so it faces the viewer STRAIGHT ON. It fills the screen for a moment just before a battle starts. It must clearly be the same character, drawn by the same artist. Use the attachment only for the shape, the colors and the drawing style, NOT for the viewing direction.

MOOD: a strange, silent creature in a homemade mask, or maybe an alien. It stares directly at you with total seriousness. It is funny because it is so solemn.

1. DIRECTION, very important: the face points exactly at the viewer, like a passport photo. The middle of the face is exactly in the middle of the head. The outline of the left half of the head is the mirror image of the right half. The head is not turned to the left or to the right and it is not tilted.
2. HEAD: {hoofd} {hoek}
3. EYES: exactly two {oog}, exactly the same size and shape, both fully visible. One is to the left of the middle and one is to the right of the middle, both equally far from the middle. They are NOT at the same height. {scheef} The height difference is about one eighth of the height of the head. No pupils, no eyelids, no eyebrows.
4. NOSE, very important: the same long, thin, {neus} nose as in the attachment, but now it points FORWARD, out of the picture, toward the viewer, and only a little bit downward. You look at it almost from the tip, so in the picture it looks short. It starts exactly in the middle of the face, between and just below the eyes, and comes straight toward you. The round tip is the part closest to the viewer: it is drawn as a clear round shape, a little wider than the rest of the nose, just below the point where the nose starts. The short visible top of the nose connects the tip to the face. The whole nose stays inside the outline of the head, exactly on the vertical middle line. A small shadow on the face directly under the nose shows that it sticks out.
5. NOTHING ELSE: no mouth, no ears, no hair, no neck, no body, no hands. No rings or other pattern on the head. The complete underside of the head is visible.

COLORS: {kleur} At most 15 flat colors in total.

GRAPHICS: real Game Boy Advance pixel art on a 128×128 pixel grid, enlarged so every pixel is a clear square of the same size, half as large as the pixels in the attachment. The head is about 110 pixels tall, in the center of the picture, with a small margin on every side. Use the extra pixels for smooth shapes and clear shading, not for new details. Light from the upper left. Thin outline, black on the shadow side. No gradients, no anti-aliasing. Plain light green background, no ground, no shadow on the background, no text.

AVOID: a head turned to the side, a three-quarter view, a side view, a nose pointing to the left or to the right, a nose sticking out past the edge of the head, a nose hanging straight down, eyes at the same height, eyes of different sizes, a mouth, a smile, a human face, a clown, a robot, a body, a pattern on the head, extra details, mixed pixel sizes, modern HD pixel art.
"""
LAAG_L = "The eye on the LEFT side of the picture is clearly LOWER, the eye on the RIGHT side of the picture is clearly HIGHER."
LAAG_R = "The eye on the RIGHT side of the picture is clearly LOWER, the eye on the LEFT side of the picture is clearly HIGHER."
F = {
 'slunk': dict(
  hoofd="one perfectly round SPHERE, like a big ball mask made by hand. Plain pink, with a light pink highlight at the upper left and darker pink shading at the lower right, so you see the volume.",
  hoek="It is a full, even circle in the picture.",
  oog="round, solid dark blue holes", scheef=LAAG_L,
  neus="solid blue",
  kleur="only pink for the head and blue for the nose and eyes, in the same shades as in the attachment, plus black for the outline."),
 'floyl': dict(
  hoofd="one large CUBE, like a box mask made by hand. Plain dark grey, almost black, with slightly lighter grey edges.",
  hoek="The front side faces the viewer as a large square, and both eyes and the nose are on it. The camera is slightly above the head, so the top side is visible as a narrow, lighter band. The left side and the right side are not visible.",
  oog="round, solid white holes", scheef=LAAG_L,
  neus="solid white",
  kleur="only dark greys for the head and white with light grey shading for the nose and eyes, as in the attachment, plus black for the outline."),
 'ooump': dict(
  hoofd="one tall upright CYLINDER, like a tin can mask made by hand, a little taller than wide. Plain yellow, with a light yellow highlight along the left and darker golden shading along the right, so you see that it is round.",
  hoek="The camera is slightly above the head, so the round top is visible as a narrow, lighter ellipse. The underside is gently curved.",
  oog="round, solid dark red holes", scheef=LAAG_R,
  neus="solid red",
  kleur="only yellow for the head and red for the nose and eyes, in the same shades as in the attachment, plus black for the outline."),
 'klunp': dict(
  hoofd="one large PYRAMID with a sharp point at the top and a wide base, like a mask made by hand. Plain white, with light grey shading.",
  hoek="The front side faces the viewer as one large, even triangle: the point is exactly above the middle of the base, and the left and right edges are equally long. Both eyes and the nose are on this front side. No second side is visible. Light grey shading along the right edge and the base gives it weight.",
  oog="round, solid black holes", scheef=LAAG_R,
  neus="solid black",
  kleur="only white and light greys for the head and black with dark grey for the nose and eyes, as in the attachment, plus black for the outline."),
}
for n, d in F.items(): open(D + f'PROMPT_{n}.txt', 'w').write(T.format(**d))
