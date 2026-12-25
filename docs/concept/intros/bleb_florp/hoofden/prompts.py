"""Schrijft de vier hoofdprompts (PROMPT_<florp>.txt). python3 prompts.py"""
import os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
T = """The attached image is a finished pixel art character for a Game Boy Advance game. Draw a completely NEW picture: a large close-up of ONLY ITS HEAD, looking straight at the viewer. It fills the screen for a moment just before a battle starts. It must clearly be the same character, drawn by the same artist.

MOOD: a strange, silent creature in a homemade mask, or maybe an alien. It stares at you with total seriousness. It is funny because it is so solemn.

1. HEAD: {hoofd}
2. ANGLE: {hoek}
3. EYES, very important: exactly two {oog}, both fully visible. They are NOT side by side. {scheef} The height difference is about one eighth of the height of the head, so you see it immediately. The head itself stands upright and is not tilted; only the eyes are uneven. No pupils, no eyelids, no eyebrows.
4. NOSE: {neus} It starts in the middle of the face, below both eyes, and sticks out sideways to the LEFT of the picture, far past the edge of the head. The part outside the head is about one third as long as the head is wide. It does not cover the eyes.
5. NOTHING ELSE: no mouth, no ears, no hair, no neck, no body, no hands. No rings or other pattern on the head. The complete underside of the head is visible.

COLORS: {kleur} At most 15 flat colors in total.

GRAPHICS: real Game Boy Advance pixel art on a 128×128 pixel grid, enlarged so every pixel is a clear square of the same size. The head is about 100 pixels tall. Head and nose fit completely inside the picture, with a small margin on every side. Use the extra pixels for smooth shapes and clear shading, not for new details. Light from the upper left. Thin outline, black on the shadow side. No gradients, no anti-aliasing. Plain light green background, no ground, no shadow, no text.

AVOID: eyes at the same height, a tilted head, a three-quarter portrait, a mouth, a smile, a human face, a clown, a robot, a body, a pattern on the head, a nose pointing down, a nose pointing to the right, extra details, mixed pixel sizes, modern HD pixel art.
"""
LAAG_L = "The eye on the LEFT side of the picture is clearly LOWER, the eye on the RIGHT side of the picture is clearly HIGHER."
LAAG_R = "The eye on the RIGHT side of the picture is clearly LOWER, the eye on the LEFT side of the picture is clearly HIGHER."
F = {
 'slunk': dict(
  hoofd="one perfectly round SPHERE, like a big ball mask made by hand. Plain pink, with a light pink highlight at the upper left and darker pink shading at the lower right, so you see the volume.",
  hoek="exactly from the front.",
  oog="round, solid dark blue holes", scheef=LAAG_L,
  neus="very long, thin and solid blue, with the tip curling slightly upward.",
  kleur="only pink for the head and blue for the nose and eyes, in the same shades as in the attachment, plus black for the outline."),
 'floyl': dict(
  hoofd="one large CUBE, like a box mask made by hand. Plain dark grey, almost black, with slightly lighter grey edges.",
  hoek="the front side faces the viewer as a large, nearly square plane, and both eyes and the nose are on it. The camera is slightly above the head, so the top side is visible as a narrow, lighter band. No left side, no right side.",
  oog="round, solid white holes", scheef=LAAG_L,
  neus="very long, thin and solid white, straight, slowly getting thinner toward the tip.",
  kleur="only dark greys for the head and white with light grey shading for the nose and eyes, as in the attachment, plus black for the outline."),
 'ooump': dict(
  hoofd="one tall upright CYLINDER, like a tin can mask made by hand, a little taller than wide. Plain yellow, with a light yellow highlight along the left and darker golden shading along the right, so you see that it is round.",
  hoek="from the front, with the camera slightly above the head, so the round top is visible as a narrow, lighter ellipse. The underside is gently curved.",
  oog="round, solid dark red holes", scheef=LAAG_R,
  neus="very long, thin and solid red, with only the last bit of the tip drooping slightly.",
  kleur="only yellow for the head and red for the nose and eyes, in the same shades as in the attachment, plus black for the outline."),
 'klunp': dict(
  hoofd="one large PYRAMID with a sharp point at the top and a wide base, like a mask made by hand. Plain white, with light grey shading.",
  hoek="the large front side faces the viewer as a wide triangle, and both eyes and the nose are on it. The head is turned just a little, so a second side is visible on the right as a narrow light grey plane. The two sides meet in one clear edge from the point to the base, and the bottom edge is a very shallow V.",
  oog="round, solid black holes", scheef=LAAG_R,
  neus="very long, thin and solid black, with only the last bit of the tip drooping slightly.",
  kleur="only white and light greys for the head and black with dark grey for the nose and eyes, as in the attachment, plus black for the outline."),
}
for n, d in F.items(): open(D + f'PROMPT_{n}.txt', 'w').write(T.format(**d))
