"""Overworlds, scènebeelden en modellen voor de Gemini-balie. Vanuit de repo-root:
  python3 docs/concept/sprites/extra_sprites/maak.py <uitvoermap>
Uitvoer: <map>/<id>.png (bijlage: front en rug op 8x) en <map>/taken.json; en in de repo PROMPTS.md en LIJST.md hiernaast.
Uploaden: upload_asset + db_write op de Gemini-balie (tools/grounded/gemini_app/README.md). Taak-id's nooit hernoemen."""
import re,os,sys,json
from PIL import Image,ImageDraw
HIER='docs/concept/sprites/extra_sprites/'; S='docs/concept/sprites/'; UIT=sys.argv[1]; os.makedirs(UIT,exist_ok=True)
NAAM={}
for l in open('docs/concept/NAMEN.md'):
    m=re.match(r'\| (.+?) \| (.+?) \| (.+?) \| `(.+?)` \|',l)
    if m: NAAM[re.sub(r' \((?!regional|cumbia|tango|samba|gaucho|Rock|Ice|Grass)[^)]*\)','',m[1].replace('"',''))]=S+m[4]
assert len(NAAM)==137
AF={'Huacasa':'af sinds 22 dec (`huacasa/overworld/af/`), alleen nog de ROM in','Zapacha':'af sinds 19 nov (`zapacha/overworld/gemini_route/af/`), alleen nog de ROM in'}

B,V='besloten','voorstel'
# naam | stand | waarvoor (Nederlands) | bouw | kenmerken | AVOID
EERST=[
('Scrapstack',B,'Staat nu als plaatshouder (de Substitute-pop) tussen het schroot in Rusty Rails.','a low heap of brown and grey scrap metal, NOT a walking animal: no arms and no legs','one short wide brown pipe sticking up on the left with one round eye inside its opening, one large wooden spoked wheel on the right','a cannon, a vehicle, extra wheels, extra eyes, a face on the back'),
('Picapau',B,'Copa Cabaña draait op de stroom van Picapau; hij hoort daar dus rond te lopen.','a round small bird standing upright on two short dark grey legs, wings folded','yellow body, a crest with two pointed tips with black ends, a round red cheek, a grey beak, a brown wing with round pale spots, a long stiff rust-brown tail pointing down','Pikachu, a parrot, a cockatiel, arms, an open beak'),
('Mamallpa',B,'Legendary. Staat in de wereld vóór het gevecht dat jouw verhaal afsluit.','a mountain-shaped figure like a wide mantle that reaches the ground, NO legs visible','earthy layers of red-brown, ochre-yellow and green, a snow-white cap like a hood on top, a calm grey-brown stone face inside the hood, one ridge-like arm','a human woman in a dress, legs, a smile, a mountain without a face'),
('Kunturay',B,'Legendary van het Realm Trio, staat in de wereld als je hem vindt.','a huge condor standing on the ground on two legs with both wings half spread','golden-yellow body and wings with red and dark feather tips, a white collar, a bald dark red head, a golden tail fan','an eagle, a phoenix, Ho-Oh, flames'),
('Pumakay',B,'Legendary van het Realm Trio, staat in de wereld als je hem vindt.','a lean FOUR-LEGGED puma standing on all fours, body low, NOT upright','green fur with purple spots, a cream stone-like Inca headdress over the head, a golden-yellow mantle over the shoulders and back, two long green vines as tails','a plain puma, a lion, one single tail, leaves as a collar, an open mouth'),
('Yakuray',B,'Legendary van het Realm Trio, staat in de wereld als je hem vindt.','a huge snake coiled in a thick pile, with TWO heads on a forked neck, no legs','dark blue-grey scales, a pale belly, yellow eyes, small dark blue wings where the neck splits, the end of the body fading into pale icy-blue mist','one head, three heads, big wings, legs, a cobra hood'),
('Regiaqua',B,'Legendary. Staat in de wereld als je hem vindt.','a floating funnel-shaped whirlpool, wide at the top and narrow at the bottom, NO legs, with two large separate fists floating beside it','teal swirling water bands, small glowing cyan dots on the front only','arms connecting the fists, legs, a face, dots on the back'),
('Regicosmo',B,'Legendary. Staat in de wereld als je hem vindt.','one large round planet floating above the ground with six small rocks and moons floating around it, NO arms, NO legs','an orange-red planet with a darker band and small glowing cyan dots on the front only; one small ringed planet, one ice-blue ball, grey and brown rocks','a face, eyes, arms, legs, a ring around the big planet'),
]
ERBIJ=[
('Palpaca',V,'La Caltura: de drie starters staan echt naast de wetenschapper als je kiest.','a small FOUR-LEGGED alpaca standing on all fours with a long upright neck, NOT upright on two legs','white wool, small red pompoms on the ear tips, a colorful bead collar, red booties on the front feet, a short fluffy tail','a sheep, Mareep, Wooloo, a llama with a saddle'),
('Bandolingo',V,'La Caltura: de drie starters staan echt naast de wetenschapper als je kiest.','a slim FOUR-LEGGED mammal on all fours with a long tail curling up high','brown fur, a dark eye mask, a pointed snout, light claws','a monkey, a raccoon with a ringed tail, Zigzagoon, standing on two legs'),
('Nocticue',V,'La Caltura: de drie starters staan echt naast de wetenschapper als je kiest.','a small monkey walking upright on two short legs, big round head','purple fur, a cream face and belly, big magenta eyes, a long tail ending in a curl','Aipom, a hand on the tail, a grin, big teeth'),
('Coathief',V,'Loopt mee met La Banda, die zijn hoofd als logo heeft.','a long-snouted FOUR-LEGGED coati on all fours, tail held straight up','brown fur on the back, black legs, dark head with a long snout, a tall tail with black and white rings','a raccoon, Zigzagoon, Linoone, a short snout, standing on two legs'),
('Cuyby',V,'Huisdier in en rond de huizen van La Caltura en op Altiplano Trail.','a perfectly round ball that shuffles over the ground, NO neck, only four tiny pink feet under the fringe','a black patch on one side of the head, orange-brown on the other side and over the back, cream lower half with a fringe, two small round ears','a hamster with a separate head and body, a tail, long ears, an open mouth'),
('Kiskiddo',V,'De gewone vogel van het begin: op hekken en palen langs Altiplano Trail.','a small bird standing on two thin legs, wings folded','brown wings and back, a yellow belly, a rust-brown tail, a black crown and black eye mask with a white stripe above it','a crest, Pidgey, Spearow, a chick, open wings'),
('Silicobra (regional)',V,'Salterra: ligt op de zoutvlakte; ook de ace van Salvador.','a small snake with a raised head and hood and a short coiled body on the ground, no legs','cream cracked salt crust, a large rounded hood, a teal band below the head, sleepy half-closed eyes with teal below them, a tail ending in a round shell','a brown or sand-colored snake, a cobra with spread hood, round open eyes'),
('Sloshie',V,'Helado Heights: staat tussen de sneeuwpoppen van de kinderen.','a small snowman-like creature of two stacked snowballs, NO legs, it slides over the ground','pale blue-white snow, a small tip on top of the head, two dark dot eyes, dark buttons','a carrot nose, a hat, a scarf, arms made of sticks'),
('Saunowman',V,'Helado Heights: zit bij de warme bron; ook in het team van Nieves.','a broad, round snowman walking upright on two short legs','pale blue-white snow, a wooden bucket worn on the head, a snowy beard, glowing orange coals as buttons','a carrot nose, a scarf, a top hat, Abomasnow'),
('Impyre',V,'San Picante en Geyser Grotto: kattenkwaad bij het vuur.','a small imp walking upright on two short furry goat legs','black skin, brown furry legs, red-orange flames as hair, two small dark red horns, pointed ears, a thin tail ending in a flame','wings, a pitchfork, big horns, Chimchar'),
('Gnomini',V,'Gnometopia: de bewoners van de Fairy wereld (nu staat er een Clefairy).','a tiny gnome walking on two very short legs','a big lavender pointed hat pulled down over the eyes with a bent tip, a round pink nose, a pink body, a blue lower half','visible eyes, a mouth, a beard, a red hat, a human child'),
('Gnomad',V,'Gnometopia, en naast de trainer Kabouter.','a stout gnome walking on two short legs','a big lavender hat pulled down over the eyes with a long drooping tip, a round pink nose, a big cream mustache, a brown belt, blue trousers','visible eyes, a mouth, a long beard, a red hat, a human'),
('Missingraph.',V,'Placeholder Town: kapotte plekken in de stad die blijken te leven.','a floating scrambled mass of pixels, NO legs, NO head, NO clear shape','grey and black pixels broken into horizontal streaks, a few cyan, magenta and yellow pixels','a face, eyes, an animal shape, a ghost, smooth outlines'),
('Flytron',V,'Riel Road: zoemt rond de lampen en het spoor.','a robotic fly hovering a few pixels above the ground, six thin cable legs hanging down','dark grey head with two short antennae and glowing purple LED eyes, grey banded body, two pale blue glassy wings, orange claws','a real housefly, a mouth, feathery wings, a bee'),
('Lotad (gaucho)',V,'Malbeca: tussen de gaucho\'s in de wijngaard.','a small low creature on short feet, almost hidden under its hat','a big brown wide-brimmed hat, a flat yellow-tan bill, a ragged straw-colored poncho, rust-red feet','a lily pad, a tall pointed sombrero, arms, a human'),
('Ludicolo (gaucho)',V,'Malbeca: bij het vuur van de gaucho\'s.','a bulky barrel-shaped creature walking upright on two short legs','a huge brown wide-brimmed hat with an olive band, a flat yellow bill, a long ragged rust-red poncho, olive-green arms','a pineapple, a tall sombrero, maracas, a human'),
('Hornlet',V,'Malbeca: graast tussen de wijnranken.','a tiny slender FOUR-LEGGED antelope standing on thin legs','brown fur, a cream belly, very big dark eyes, two short dark horns, large ears','Deerling, a fawn with spots, antlers, a long neck'),
('Capybarrel',V,'Chocolago en Igapó Forest: ligt langs het water.','a plump FOUR-LEGGED animal on short legs with a wooden barrel lying around its body','light brown fur, orange-brown planks with two dark grey bands, a big blunt dark snout, two small round ears, a tiny tail','a barrel standing upright on its back, Bidoof, a long tail, a smile'),
('Sipmate',V,'Orilla Walk: zit bij mensen die mate drinken; past bij het gebouw in zijn vorm.','a round gourd walking on two tiny feet with two small stubby arms','brown gourd body, two horn-like points on top, a metal rim with green herbs, a metal straw, an open laughing mouth, green eyes','a cup with a handle, a coconut, a pumpkin, a human'),
('Bibuilder',V,'Bij elke bouwplaats en brug in aanbouw.','a stocky beaver walking upright on two short legs','brown fur, a cream belly, a dark muzzle with buck teeth, a dome of darker fur like a hard hat, a round orange tail with white stripes, a big carpenter\'s pencil on its shoulder','a separate helmet, clothing, a log, a flat tail, Bidoof'),
('Pupoodle',V,'Switi Moksi City: huisdier dat met zijn baas wandelt.','a small caterpillar lying low on the ground, a fat ribbed body, NOT standing on legs','cream-white fluff, a round poodle-like head, two short stubby ribbed feelers, one dark eye on each side','a real dog, a poodle with legs, rabbit ears, Caterpie, spikes'),
('Bootoo',V,'Garganta Falls: zit doodstil op een paal, tot je dichtbij komt.','an upright slender bird standing on short dark claws, long tail hanging down','cream-white body mottled with grey bars like bark, a round white head with huge round black eyes, a wide mouth with a blue-purple inside','an owl with ear tufts, Hoothoot, a dark hood, spread wings'),
('Guarangle',V,'Canopia: staat tussen de struiken en kijkt je na.','a small vine-like tree standing on spread roots, NO legs','a green twisted stem, curling vines, three clusters of red fruits, each fruit split open with a white eye with a black dot','grapes, one single eye, a mouth, a palm tree, a face on the stem'),
('Swablu (regional)',V,'Cloud Concourse: vaste bewoner van het donderwolkgebied (Jordi, 30 dec).','a small round bird sitting on a little storm cloud, floating a few pixels above the ground, NO legs','dark blue-grey body, light grey storm-cloud wings, two thin antennas ending in small yellow lightning bolts','white cotton wings, legs, a crest, Mareep'),
('Altaria (regional)',V,'Cloud Concourse: vaste bewoner van het donderwolkgebied (Jordi, 30 dec); ook de ace van Amara.','a big storm cloud floating above the ground with a small bird-like dragon head and neck rising from it, NO legs','dark blue cloud with light blue lightning lines, spreading to both sides like wings, a purple head and neck, thin purple lightning branches on the head','white cotton wings, legs, a long tail'),
('Oricorio (cumbia)',V,'Cueva Club: danst mee; nu dansen daar alleen de vier oude vormen.','a small bird standing upright on two thin pink legs','light blue bird, a pink beak, a small multicolored flower ornament on the head, a wide blue and white ruffled skirt','pom-poms, a fan, plain wings instead of the skirt'),
('Oricorio (tango)',V,'Cueva Club: danst mee; nu dansen daar alleen de vier oude vormen.','a slim bird standing upright on two thin pink legs, wings held out a little','dark navy-blue bird, a pink beak, a small round bun of feathers at the back of the head, a ragged dark red fringe skirt','a crow, a rose in the beak, a feather crest'),
('Oricorio (samba)',V,'Cueva Club: danst mee; nu dansen daar alleen de vier oude vormen.','a small bird standing upright on two thin pink legs, wings held out a little','green bird, a tall headdress of yellow and green feathers, yellow and blue wing tips, a yellow collar and a yellow feather fringe','a parrot without headdress, red or pink feathers'),
('DJ Rotom',V,'Cueva Club: draait achter de dansvloer; ook bruikbaar als jukebox in een huis of café.','a boxy sound system hovering a few pixels above the ground, NO arms, NO legs','an orange middle part with a pointed top, a face and a green equalizer mouth, a small black speaker on one side and a large black speaker on the other, a pale green glow and a small green bolt on top; the back is plain orange panels','a round ghost body, a face on the back, arms, a human DJ'),
('Skinguin',V,'Dientes Blancos: staat boven aan de helling.','a penguin-like bird leaning forward on two long ski-shaped feet','red body, white belly, a head shaped like a red ski cap with a white tuft, white eyebrows, a yellow beak, long yellow feet','a separate hat, a sack, Delibird, normal penguin feet, spread wings'),
('Grimer (regional)',V,'Malos Aires: in de smerige straten en bij de afvoer. De overworld uit Ungrounded is paars en lijkt niet op dit ontwerp.','a mud creature sliding over the ground on a puddle-like base, NO legs','brown mud, a swirled cone-shaped tip on the head, two short mud arms, round white eyes, a wide open mouth','purple or green color, a smooth round head, legs, drips flying off'),
('Abra (regional)',V,'Malos Aires: hangt rond in de stegen.','a hunched opossum-like creature sitting slumped, shuffling on its feet, long limp arms','grey fur, dark grey shoulder pads, two pointed ears with a notch in one, closed eyes, a long bare tail','yellow or brown fur, open eyes, a mouth, a fluffy tail, a rat'),
('Staryu (regional)',V,'Buenas Tazas: ligt op de toonbank tussen de koekjes.','a five-pointed star standing upright on two of its points, NO legs','golden baked cookie with dark chocolate chips, a round red jewel in the center on the front only','a face, eyes, icing, sprinkles, a gingerbread man, a starfish texture'),
('Sputnot',V,'The Stargazer en Luna Seca: zweeft langs de sterrenkijkers.','a round satellite floating above the ground, NO arms, NO legs','a shiny lavender-white ball with one large teal eye on the front, four long purple rod antennas pointing backwards','a second eye, a mouth, a face on the back, solar panels'),
('Orbiwatch',V,'Outer Sielo: patrouilleert door de ruimte.','a cylinder-shaped satellite floating above the ground, NO arms, NO legs','lavender-white body with one large teal eye on the front, two dark blue solar panels at the sides, two purple antennas on top','a ball or an egg, a mouth, a face on the back, a robot with legs'),
('Baltoy (regional)',V,'Silent Ruins: staat stil tussen de echte beelden; hij is de levende versie van onze standbeelden.','a small carved stone column hovering just above the ground, tapered at the bottom, NO legs','tan stone, a flat carved top, a red band around the two eyes on the front, two thin stone arms','a spinning top with a pointed head, legs, a face on the back'),
('Mosaguar',V,'Inti Trail: hoog in de bergen, ver van de mensen (nu staat er een Absol).','a prowling FOUR-LEGGED big cat on all fours','flat mosaic pieces of lavender-blue, brown, cream and black stone, small pointed ears, a thick tail curling up with a black tip','smooth fur, round spots, stripes, a mane, standing on two legs'),
('Sunperor',V,'Machu Pikachu: bewaakt de weg naar de League.','a large bird standing upright on two yellow legs, a staff held in one wing','dark brown bird, a golden-yellow belly, a huge half-round crown of red-orange feathers with a purple rim behind the head, a golden staff','a peacock tail, a turkey, a parrot, a small crown, a human king'),
('Harpiary',V,'Canopia: zit in de hoogste boom.','a large bird of prey standing upright on thick legs, wings folded','dark blue-grey wings, a black chest band, a white belly, a light grey head with a double crest of dark spiky feathers, a grey hooked beak','brown feathers, Braviary, an owl, spread wings'),
('Rowmate',V,'Mercanoa: ligt tussen de boten van de markt.','a long gourd lying on its side like a boat, with a small leafy creature sitting in it, floating on its belly, NO legs','a brown gourd with a snout-like front end and a round dark-green spot, a metal rim with green herbs near the snout, a small green leafy creature in the rear with a thin paddle','a wooden canoe, a human rower, wide paddles, water around it'),
('Krickestro',V,'Rio de Saudade: dirigeert de Bug-stoet (op de wagens staan nu bestaande soorten).','a tall thin insect standing upright on two thin black legs','red body, long black tailcoat-like wings with red lining, a white bow, a curled mustache, two long red ribbon-like antennae, a thin black baton in one hand','a human conductor, a violin, short antennae'),
('Lanymph',V,'Rio de Saudade: op een praalwagen van de Bug-gym; zit ook in het team van Joaninha.','a fluffy moth hovering a few pixels above the ground, wings spread','cream-white furry body, two large feathery dark brown feelers sticking out to the sides, two pairs of white wings with light brown veins, big dark eyes','one pair of wings, colored wings, a mouth, a rabbit'),
('Ledinaut',V,'Rio de Saudade: op een praalwagen van de Bug-gym; de ace van Joaninha.','a slim beetle hero hovering a few pixels above the ground, legs hanging down','red armor with black spots, a pointed red helmet head with yellow-tipped black antennae, four arms with white round gloves, red wing covers, yellow boots','a human, a cape, a round ladybug, only two arms'),
('Oddish (regional)',V,'Azul Strait, onder water: staat tussen het wier.','a small round creature walking on short brown root-like feet, NO arms','teal-green body, a crown of long amber-brown kelp leaves, red eyes, a small open mouth','fresh green leaves, blue skin, flowers, arms'),
('Pitaling',V,'Switi Moksi City: in de moestuin van Ray.','a small creature walking upright on two short legs with small arms','green cactus-stem body, a large pink dragon-fruit head covered in scales with green tips, orange eyes, one small fang','a tail, a smooth round head, leaves as hair, a human child'),
]
def ow(n,bouw,ken,avoid,groot):
    f,_=halen(n); bb=f.getbbox(); h=bb[3]-bb[1]
    hoog=round(h*.8) if groot else max(15,min(26,round(h*.43))); vak=64 if groot else 32
    return f'''The image shows the battle sprites (front and back) of my own Pokémon. The back sprite is a close-up that is cut off at the bottom: take the proportions from the front sprite and use the back sprite only to see what the rear side looks like.

Draw its overworld sprite in the style of Pokémon HeartGold/SoulSilver walking Pokémon: three views of the SAME creature, each in its own {vak}×{vak} pixel square, side by side on one baseline:
1. facing down toward the viewer: straight front view, symmetrical where the design allows it;
2. facing up away from the viewer: straight back view, we see only its back;
3. facing left: a true side view.

Body plan (keep it): {bouw}.
Design (keep it): {ken}. Copy the colors from the image.

AVOID: {avoid}, any effects or loose parts that are not in the image.

{"It is a legendary Pokémon and much larger than a normal walking sprite" if groot else "Chibi proportions like HGSS walking sprites: head a bit larger, body compact"}; each view is about {hoog} pixels tall. Black outline, flat colors with one shade, at most 15 colors. Show it enlarged so every pixel is a clear square. Plain white background, no ground, no shadow, no text.'''

GR='Pixel art in the style of a Game Boy Advance Pokémon game. At most 15 flat colors, taken from the attached image. Every pixel is a clear square on one grid. No gradients, no anti-aliasing. Plain white background, no ground, no shadow, no text.'
STEEN='carved from one block of weathered light grey-beige stone, one stone color with 4 shades and dark carved lines, no painted colors'
FR='Seen straight from the front, exactly symmetrical where the design allows it, camera at eye level and slightly above, not three-quarter'
# id | Pokémon | stand | groep | titel | waarvoor | tekening | maat | AVOID
X=[
('sc-picapau-roffelt','Picapau',B,'Scènes','roffelt op een dode boom','Copa Cabaña: zo wekt hij de stroom voor het dorp op.','TWO animation frames side by side, side view facing right: the bird clings upright to a dry, bare, split tree trunk, its stiff tail pressed against the bark. Frame 1: the head is pulled far back. Frame 2: the beak hits the wood and two tiny yellow sparks jump off. Trunk, feet and tail are identical in both frames','each frame 32×48 pixels, the bird about 24 pixels tall','Pikachu, a parrot, large lightning, leaves on the tree'),
('sc-hexpress-trein','Hexpress',V,'Scènes','als trein van opzij','Midnight Line: de rijdende spooktrein (Jordi, 30 dec: "lijkt me ook nog wel tof").','the creature seen exactly from the side, driving to the left, large enough for a person to climb into: its rusty wagon body with the grinning ghost face at the front, the wooden wheels wrapped in green ghost fire in one straight row on the bottom line, and the green ghost clouds streaming backwards to the right','about 128 pixels wide and 72 pixels tall','a clean steam locomotive, a tall chimney, rails, a three-quarter view, the ghost missing'),
('sc-wagogogon-wagon','Wagogogon',V,'Scènes','als wagon van opzij','Midnight Line: de wagons achter Hexpress.','the creature seen exactly from the side as one wagon of a ghost train: the rusty brown wooden wagon box with dark metal bolts and glowing green cracks, straight and level, and the laughing green ghost rising out of it. Left and right side of the wagon end in a straight vertical edge, so several wagons fit behind each other','about 80 pixels wide and 64 pixels tall','a locomotive, a chimney, rails, a tilted wagon, slime past the left or right edge'),
('sc-altaria-vliegt','Altaria (regional)',V,'Scènes','drijft door de lucht','Cloud Concourse: in de verte op de kaart en in de gevechtsachtergrond.','THREE animation frames side by side, side view facing left, floating through the sky: the storm-cloud wings are high, level and low. Head, neck and size are identical in all frames','each frame 64×48 pixels','white cotton wings, legs, a different creature per frame, rain, a sky'),
('sc-swablu-vliegt','Swablu (regional)',V,'Scènes','fladdert door de lucht','Cloud Concourse: groepjes die langs vliegen, op de kaart en in de gevechtsachtergrond.','THREE animation frames side by side, side view facing left, flying: the storm-cloud wings are high, level and low. Body, head, antennas and size are identical in all frames','each frame 32×32 pixels, the bird about 18 pixels tall','white cotton wings, legs, a different creature per frame, a sky'),
('sc-singulord-verte','Singulord',V,'Scènes','rond het zwarte gat','Outer Sielo en de Cosmic-gym: een groot beeld in de achtergrond.','the dragon curled in a wide circle around a large black hole, seen from far away: its long tail and the fan of sharp dark shards follow the ring of light, the head looks over the edge. The black hole has the same orange ring and pale blue spiral as its belly','about 128 pixels wide and 96 pixels tall','stars, a planet, feathered wings, a second dragon, a smiling mouth'),
('sc-regiaqua-kolk','Regiaqua',V,'Scènes','slapend als draaikolk','Azul Strait: vanaf het water lijkt het een gewone draaikolk, tot de stippen oplichten.','TWO frames side by side of the creature sunk into the sea, seen from high above like a map in Pokémon Emerald: only the round, flat, swirling top of the funnel is visible at the water line. Frame 1: a plain dark whirlpool. Frame 2: identical, but the small cyan dots glow in the center and two teal fists are just visible under the water','each frame 64×64 pixels','a side view, a face, arms, splashing waves, a beach'),
('sc-skinguin-skiet','Skinguin',V,'Scènes','skiet de helling af','Dientes Blancos: komt voorbij terwijl jij omhoog loopt.','TWO animation frames side by side, side view facing left, skiing down on its long yellow feet: body bent low, wings pressed back. Frame 2: 1 pixel lower with the knees deeper. The feet stay parallel to the ground','each frame 32×32 pixels, about 22 pixels tall','ski poles, a separate hat, a sack, snow clouds, a slope'),
('sc-bibuilder-bouwt','Bibuilder',V,'Scènes','aan het werk','Bouwplaatsen: tekent een plank af met zijn potlood.','TWO animation frames side by side, side view facing left: it bends over a wooden plank on two trestles and draws a line on it with the big pencil. Frame 1: the pencil at the left end of the line. Frame 2: the pencil at the right end','each frame 48×32 pixels, about 26 pixels tall','a separate helmet, clothing, a hammer, a human, a flat tail'),
('sc-batango-hangt','Batango',V,'Scènes','hangt te slapen','Igapó Forest en Canopia: hangt overdag in de bomen.','TWO frames side by side, hanging upside down by its feet, straight front view. Frame 1: asleep, wrapped in its wings, eyes closed. Frame 2: awake, eyes open, wings one pixel wider','each frame 32×32 pixels, about 26 pixels tall','a branch, spread wings, standing upright, Zubat, Noibat'),
('sc-bootoo-tak','Bootoo',V,'Scènes','doet een tak na','Garganta Falls: je ziet een dode stronk, tot hij zijn ogen opent.','TWO frames side by side, straight front view, stretched tall and thin on top of a broken wooden stump, so that bird and stump look like one piece of dead wood. Frame 1: eyes and beak shut. Frame 2: identical, but the huge round black eyes are open','each frame 32×48 pixels','an owl, ear tufts, spread wings, leaves, a different pose in frame 2'),
('sc-cuychu-hooiberg','Cuychu',V,'Scènes','als hooiberg op het veld','Altiplano Trail en Terrazul: één van de hooibergen op de akker is er geen.','TWO frames side by side, straight front view, lying flat on the ground. Frame 1: it looks like an ordinary round haystack, no face visible. Frame 2: identical, but the hair has parted and one eye in its dark patch and the pink nose are visible','each frame 32×32 pixels, about 26 pixels wide','ears, a tail, a pitchfork, a smile, a different size in frame 2'),
('sc-capybarrel-bad','Capybarrel',V,'Scènes','drijft in het water','Chocolago: dobbert in het meer op zijn ton.','TWO animation frames side by side, side view facing left, floating in calm water: only the head, the back and the upper half of the barrel are above the water line, eyes half closed. Frame 2: 1 pixel lower, with a slightly wider ripple. Cut off straight at the water line','each frame 32×32 pixels','legs, a full pool, an upright barrel, a smile, splashes'),
('sc-flamigo-vliegt','Flamigo',V,'Scènes','vliegt op','Locro Lagoon: twintig Flamigo staan al in de lagune; ren je erdoor, dan vliegen ze weg.','THREE animation frames side by side, side view facing left, flying: neck stretched forward, long legs stretched back, wings high, level and low. Body, neck and size are identical in all frames','each frame 32×32 pixels','standing, a bent neck, a different bird per frame, a sky, water'),
('sc-smeargle-schildert','Smeargle',V,'Scènes','schildert op de rotswand','Painted Mountains: hij staat daar al, maar schildert nog niet.','TWO animation frames side by side, seen from behind while it paints on a wall in front of it: it stands on two legs and holds its tail like a brush. Frame 1: the tail tip high on the left. Frame 2: the tail tip low on the right','each frame 32×32 pixels, about 22 pixels tall','the wall itself, a real paintbrush, a palette, its face toward the viewer'),
('sc-slakoth-hangt','Slakoth',V,'Scènes','hangt aan een liaan','Canopia: hij ligt nu op de grond, maar hoort in de kruinen.','TWO frames side by side, hanging under a horizontal vine by its claws, belly up, side view facing left. Frame 1: eyes closed. Frame 2: identical, but the eyes are half open and one arm hangs loose','each frame 48×32 pixels','a tree trunk, standing, leaves in front of the body, a wide smile'),
('sc-durant-blad','Durant',V,'Scènes','draagt een blad','Hormiga Fields: een rij mieren laat zien hoe klein je bent; later ook voor de Mierenheuvels.','TWO walking frames side by side, side view facing left, carrying one large bright green leaf upright above its back in its jaws. Frame 2: only the legs change. The leaf is taller than the ant itself','each frame 32×32 pixels','a red ant, wings, several leaves, a leaf covering the head'),
('sc-keccles-emoties','Keccles',V,'Scènes','gezichten voor gesprekken','Reist de hele game mee, maar heeft op de kaart maar één gezicht.','FOUR standing overworld poses side by side, straight front view, same size and same place: 1. calm; 2. thinking, one hand at the chin, eyes looking up; 3. startled, eyes wide, arms up; 4. laughing, eyes shut, mouth open','each pose in a 32×32 pixel square, about 22 pixels tall','clothes, a hat, a different body per pose, the zigzag belly stripe missing, symbols around the head'),
('sc-keccles-onzichtbaar','Keccles',V,'Scènes','wordt onzichtbaar','Cutscenes: hij verdwijnt of duikt ineens naast je op.','FOUR frames side by side, straight front view, same pose and place: 1. fully visible; 2. every other pixel of the green body is gone; 3. only the outline, the eyes and the zigzag belly stripe are left; 4. only the red-purple zigzag belly stripe floats in the air, at the same height as in frame 1','each frame in a 32×32 pixel square, about 22 pixels tall','smoke, sparkles, a moving body, transparent or blended colors'),
('md-pitarex-voor','Pitarex',V,'Modellen','recht van voren','Gebouw in zijn vorm: viel af omdat er geen vooraanzicht was; hij is ook de ace van Ray.',FR+'. The whole creature stands on its hind legs, mouth closed enough to see where a door would fit between the feet, tail visible on one side','about 96 pixels tall','a building, doors, windows, a three-quarter view, Tyranitar'),
('md-blasphlamous-voor','Blasphlamous',V,'Modellen','recht van voren','Gebouw of poort in zijn vorm: viel af omdat er geen vooraanzicht was; de ace van Ignacio in San Picante.',FR+'. It sits cross-legged as in the image, both big curled horns equally large, both hands resting on the knees with a small flame above each hand','about 96 pixels tall','a building, doors, a throne, wings, a three-quarter view, a human body'),
('md-garchomp-beeld','Garchomp',V,'Modellen','standbeeld','Dragon-gym, Las Ruincas: tweede beeld na Dragonite in steen (keuze van de soort is nog een voorstel).',FR+'. A monumental statue '+STEEN+'. It sits upright, wings spread evenly, arms, legs, tail, head and wings clearly separate shapes, because the statue is taken apart in a puzzle','about 112 pixels wide and 104 pixels tall','a pedestal, colors, cracks everywhere, a three-quarter view, a running pose'),
('md-hydreigon-beeld','Hydreigon',V,'Modellen','standbeeld','Dragon-gym, Las Ruincas: derde beeld na Dragonite in steen (keuze van de soort is nog een voorstel).',FR+'. A monumental statue '+STEEN+'. The middle head looks at us, the two smaller heads on the arms are mirrored left and right, the six wings are spread evenly, all parts are clearly separate shapes, because the statue is taken apart in a puzzle','about 112 pixels wide and 104 pixels tall','a pedestal, colors, four heads, a three-quarter view'),
('md-mosaguar-beeld','Mosaguar',V,'Modellen','oud standbeeld','Inti Trail en Silent Ruins: "Oudere volken maakten standbeelden van deze dieren" (Jordi, 21 dec).',FR+'. An ancient statue '+STEEN+'. It sits like a guardian with the front paws together, mouth closed, the mosaic pieces shown as carved lines','about 48 pixels wide and 64 pixels tall','a pedestal, colors, a lion with a mane, a sphinx, a three-quarter view'),
('md-kunturay-relief','Kunturay',V,'Modellen','reliëf in steen','Las Ruincas en Silent Ruins: drie platen van het Realm Trio, een hint voordat je ze ontmoet.','a square stone wall panel in the style of old Andean stone carving: '+STEEN+'. The creature is carved in low relief, wings spread, head in profile to the left, built from simple stepped shapes, inside a plain stone border','exactly 64×64 pixels','text, real symbols of existing peoples, the sun with a face, colors, a loose figure without a panel'),
('md-pumakay-relief','Pumakay',V,'Modellen','reliëf in steen','Las Ruincas en Silent Ruins: drie platen van het Realm Trio, een hint voordat je ze ontmoet.','a square stone wall panel in the style of old Andean stone carving: '+STEEN+'. The creature is carved in low relief, walking to the left in profile, with its headdress, its mantle and two vine tails, built from simple stepped shapes, inside a plain stone border','exactly 64×64 pixels','text, real symbols of existing peoples, one tail, colors, a loose figure without a panel'),
('md-yakuray-relief','Yakuray',V,'Modellen','reliëf in steen','Las Ruincas en Silent Ruins: drie platen van het Realm Trio, een hint voordat je ze ontmoet.','a square stone wall panel in the style of old Andean stone carving: '+STEEN+'. The creature is carved in low relief, its body in a coil, the two heads looking left and right, built from simple stepped shapes, inside a plain stone border','exactly 64×64 pixels','text, real symbols of existing peoples, one head, colors, a loose figure without a panel'),
('md-mamallpa-beeldje','Mamallpa',V,'Modellen','beeldje voor in huis','Interieur: staat bij mensen thuis, want de oude geesten worden nog geëerd.',FR+'. A small hand-painted clay figurine of the creature, simplified to a smooth mountain shape with the layered earth colors, the white cap and the calm face, standing on a small woven cloth','exactly 16 pixels wide and 24 pixels tall','a human woman, candles, a cross, a shelf, legs'),
('md-cosmodome-station','Cosmodome',V,'Modellen','als ruimtestation','Outer Sielo: een station om in te lopen; ingang en binnenkant komen later.','the creature as a huge space station, seen from slightly above like a building in Pokémon Emerald: the long white modules lie horizontally, the solar panels stick out evenly, and one round module at the bottom center points straight at the viewer, so a door fits there. The large teal eyes stay','about 160 pixels wide and 112 pixels tall','a door, astronauts, stars, a planet, a three-quarter view, a rocket'),
('md-pecklith-fossiel','Pecklith',V,'Modellen','fossiel in de rots','Vindplaats en fossiel-item; naam en plek zijn nog open.','a flat slab of light brown rock with the fossil skeleton of this bird in it, lying on its side: a large skull with the heavy hooked beak, neck, ribs and leg bones in cream','about 48 pixels wide and 40 pixels tall','feathers, a living animal, eyes, a dinosaur with teeth, wings with fingers'),
('md-glyptot-fossiel','Glyptot',V,'Modellen','fossiel in de rots','Vindplaats en fossiel-item; naam en plek zijn nog open.','a flat slab of grey rock with the fossil of this animal in it, seen from the side: the round domed shell with its plate pattern, a small skull and the ringed tail in cream','about 48 pixels wide and 40 pixels tall','a living animal, eyes, a turtle, an ammonite'),
('md-knuffel-cuyby','Cuyby',V,'Modellen','knuffel','Interieur: kinderkamers en de markt van La Caltura.',FR+'. A soft plush toy of the creature: the same round shape and patches, button eyes, one small stitched seam, sitting on the floor','exactly 16×16 pixels','a living animal, long ears, a tail, a label, a shelf'),
('md-knuffel-palpaca','Palpaca',V,'Modellen','knuffel','Interieur: kinderkamers en de markt van La Caltura.',FR+'. A soft plush toy of the creature: simplified, button eyes, one small stitched seam, the red pompoms and the collar, sitting on the floor','exactly 16 pixels wide and 24 pixels tall','a living animal, a sheep, a label, a shelf'),
('md-knuffel-gumfish','Gumfish',V,'Modellen','knuffel','Interieur: kinderkamers en de markt van La Caltura.',FR+'. A soft plush toy of the creature: simplified, the same red candy color, button eyes, one small stitched seam, lying on the floor','exactly 16×16 pixels','a living fish, water, a plate, a label'),
('md-arcanine-finale','Arcanine',B,'Modellen','vuurspuwende kop','Fire-gym, gymfinale van Ignacio: alleen de kop, hangend aan de zijkanten van het scherm; de andere kant is de spiegeling (Jordi, 30 dec: "ik wilde ze eigenlijk alleen de koppen en dan hangend aan de zijkanten van het scherm")', 'TWO frames side by side of one carved wall ornament: only the HEAD of the creature with its mane, cut off cleanly at the neck, like a carved fountain spout that hangs on a wall. Carved from one block of warm golden-tan stone, one stone color with 4 shades and dark carved lines, no painted colors. Pure side view facing right. Broad heavy muzzle, round ears, the big swept-up tuft on the forehead and the thick mane as a few large carved locks, the dark markings around the eye as deep carved grooves. Frame 1: mouth closed, eyes dark. Frame 2: identical, but the mouth is wide open with visible fangs, and the eyes and the inside of the mouth glow orange', 'each frame about 48 pixels wide and 48 pixels tall', 'a body, legs, paws, a tail, a pedestal, flames outside the mouth, a lion, a fox with a narrow snout, a front view'),
('md-hydreigon-finale','Hydreigon',B,'Modellen','beeld dat ontwaakt','Dragon-gym, gymfinale van Amara: het beeld slaapt het hele gevecht en komt bij haar laatste Pokémon tot leven (soort: Jordi, 30 dec). Reserve: de gymchat tekent eerst zelf.','TWO frames side by side of one statue '+STEEN+'. '+FR+'. Frame 1: dormant, all three heads bowed, mouths and eyes closed, the six wings folded close. Frame 2: awake, the same statue in the same place, the three heads raised, all three mouths open and glowing purple, the six wings spread','each frame about 88 pixels wide and 64 pixels tall','a pedestal, beams or smoke outside the mouths, four heads, a three-quarter view'),
]
OUD=dict(Arcanine='arcanine/anim_front.png',Flamigo='flamigo/front.png',Smeargle='smeargle/anim_front.png',Slakoth='slakoth/anim_front.png',Durant='durant/anim_front.png',Garchomp='garchomp/anim_front.png',Hydreigon='hydreigon/anim_front.png')
def open_(p):
    i=Image.open(p); i=i.crop((0,0,64,64))
    if p.startswith('graphics/pokemon/'):                                  # de kleuren in de png kunnen oud zijn; normal.pal is wat de game toont
        i.putpalette([int(v) for r in open(os.path.dirname(p)+'/normal.pal').read().split('\n')[3:19] for v in r.split()])
    if i.mode=='P':
        k=i.getpixel((0,0)); a=i.point(lambda v:0 if v==k else 255,'L') if k==0 else None
        r=i.convert('RGBA')
        if a: r.putalpha(a.convert('L'))
        return r
    return i.convert('RGBA')
def halen(n):
    if n=='Keccles': return open_('graphics/trainers/front_pics/kecleon.png'),open_('graphics/pokemon/kecleon/back.png')
    if n in OUD: p='graphics/pokemon/'+OUD[n]; return open_(p),open_(os.path.dirname(p)+'/back.png')
    if n=='Grimer (regional)': return open_(NAAM[n]),open_('graphics/pokemon/grimer/hoenn/back.png')
    p=NAAM[n]; return open_(p),open_(S+'graphics_proef/rug_af/'+os.path.basename(p))
def bijlage(n,uit):
    W=Image.new('RGB',(1088,560),'white'); d=ImageDraw.Draw(W)
    for k,(i,t) in enumerate(zip(halen(n),('front','back'))):
        i=i.resize((512,512),0); W.paste(i,(16+k*544,40),i); d.text((24+k*544,12),t,fill='black')
    W.save(uit,optimize=True)
def slug(n): return re.sub('-+','-',re.sub('[^a-z0-9]','-',n.lower())).strip('-')
T=[]
for groep,L in(('Overworld eerst',EERST),('Overworld erbij',ERBIJ)):
    for n,st,w,b,k,a in L:
        T.append(dict(id='ow-'+slug(n),soort=n,naam=n+', overworld',groep=groep,stand=st,waarom=w,prompt=ow(n,b,k,a,groep=='Overworld eerst' and n not in('Scrapstack','Picapau'))))
for id,n,st,g,t,w,wat,maat,av in X:
    wie=f'the Pokémon Kecleon as a travelling companion called Keccles' if n=='Keccles' else f'the Pokémon {n}' if n in OUD else 'my own Pokémon'
    T.append(dict(id=id,soort=n,naam=f'{n}, {t}',groep=g,stand=st,waarom=w,prompt=f'''The image shows the battle sprites (front and back) of {wie}. Use it only to see what the creature looks like: the design, the body parts, the markings and the colors. The back sprite is a close-up that is cut off at the bottom: take the proportions from the front sprite and use the back sprite only to see what the rear side looks like.

Draw something NEW with this same creature:

{wat[0].upper()+wat[1:]}.

SIZE: {maat}. Show it enlarged.

KEEP the design of the creature exactly: the same number of limbs, the same markings and accessories, nothing added and nothing left out, except what the text above asks for.

AVOID: {av}.

GRAPHICS: {GR if 'one stone color' not in wat else GR.replace(", taken from the attached image","")}'''))
# Bug-gym (Jordi, 31 dec: "De bug gym prompts moeten met bijlagen, we gaan toch pokemon erin doen?"): de wagens zijn Bug-Pokémon van papier-maché, met hun sprites als bijlage. id | titel | waarvoor | prompt | bijlagen
BUG='a cheerful carnival workshop hall built around BUG POKÉMON: happy, playful and sunny, but clearly about bugs, not about fairies'
VERMIJD='fairy tale mood, pastel pink, unicorns, hearts, sparkles, flowers everywhere, invented insects, realistic insects, spiders, webs, people, text, menus'
SC='Pixel art in the style of a Game Boy Advance Pokémon game (Ruby/Sapphire/Emerald). Every pixel is a clear square on one grid. Flat colors in clean, large shapes with a dark outline on objects. No gradients, no anti-aliasing, no dithering, no noise.'
def wagen(naam,vorm,houd,weg): return f"""The image shows the Pokémon {naam}: A is its battle sprite, B is the same Pokémon seen from the side, walking to the left.

Design ONE carnival parade float: a wooden wagon with a big papier-mâché {naam} built around it. It must be recognizable as {naam} at first sight, with the colors of A.

THE FLOAT: {vorm}
In the middle is a flat, EMPTY wooden deck, 32 pixels wide, where a small Pokémon can stand later. Nothing hangs above the deck.
Under it round wooden wheels with four spokes and one strip of colored bunting along the lower edge.

KEEP from {naam}: {houd}.

VIEW: exactly from the side, driving to the left, like B. All wheels stand on one straight horizontal line. No three-quarter view, no perspective.

SIZE: 80 pixels wide and 48 pixels tall. Few details, big shapes, 2 or 3 shades per color: if a detail does not fit in these pixels, leave it out. Show it enlarged, every pixel a big clear square.

AVOID: {weg}, a living Pokémon, a second float, anyone on the deck, flowers, hearts, sparkles, pastel pink, people, text.

GRAPHICS: {SC} At most 15 colors. Plain white background, no ground, no shadow."""
W_J='Bug-gym, gymfinale van Joaninha: een wagen van de stoet in de vorm van een Bug-Pokémon die al in de gym staat (Jordi, 31 dec: "stoet is goed ontwerp, maar mag wat meer insectachtig, wel op een vrolijke manier"). Op het lege dek zetten we een echte overworldsprite. Welke Pokémon het zijn, is een voorstel.'
DRIE='Image 1 shows three Bug Pokémon: Ledyba, Caterpie and Yanma. Image 2 is a finished battle background from the same game: use it ONLY for the drawing style, the camera and the place of the two platforms, not for its theme or its things.'
BUGT=[
('md-bug-wagens','Bug-gym, praalwagen 1: Ledyba',W_J,wagen('Ledyba','the head of Ledyba is the front of the wagon, on the left. The round red body is the wagon. The spotted wing covers stand open and upright at the back, on the right, like a stage wall.','the red wing covers with black spots, the round red head with big white eyes, two thick black feelers, the cream face, the white round hands (three on this side)','a realistic ladybug, wings above the deck'),['ledyba']),
('md-bug-wagen-caterpie','Bug-gym, praalwagen 2: Caterpie',W_J,wagen('Caterpie','the big round head of Caterpie is the front of the wagon, on the left. The green body follows in three low round segments, each on its own pair of wheels; the deck lies on the middle segment. The tail curls up at the end, on the right.','the green body with light yellow rings, the big round head with one large dark eye, the red forked horn on its head, the cream belly and tail tip','a realistic caterpillar, a snake'),['caterpie']),
('md-bug-wagen-yanma','Bug-gym, praalwagen 3: Yanma',W_J,wagen('Yanma','the head of Yanma is the front of the wagon, on the left. The slim red body is the wagon and ends in a long straight tail on the right. The wings stand upright behind the deck, two on this side.','the red body, the big green eye that fills most of the head, the red spikes on the head, the clear light blue wings with an orange patch, the dark legs folded along the side','a blue dragonfly, a realistic dragonfly, wings above the deck'),['yanma']),
('md-bug-zaal','Bug-gym, de hal in rust','Bug-gym: gevechtsachtergrond en voorbeeld voor de hele gym, meer Bug en minder Fairy (Jordi, 31 dec: "iets te lieflijk, lijkt meer fairy dan bug. De hele gym ook sowieso").',f"""{DRIE}

Design an empty battle background for a Pokémon game: {BUG}. Parade floats are being built here.

SCENE: a large wooden workshop with a high roof. The beams and windows remind you of a beehive and of insect wings. Along the back wall stand two big half-finished papier-mâché statues of the Pokémon of image 1: Ledyba on the left, with one wing cover still bare wood, and Caterpie next to it. The big clear wings of Yanma hang from the roof beam, waiting to be put on. Paint pots, rolls of cloth and wooden wheels in tidy groups. A wide closed double door in the back wall, a little right of the center. Warm daylight from the windows on the left.

THE STATUES must be recognizable as those Pokémon, with their colors and shapes, but they are clearly made of paper and wood and stand still on wooden stands.

COLORS: leaf green, honey yellow, warm wood brown and beetle red, with small turquoise accents. The back wall is calmer and darker than the things in front.

LAYOUT: horizontal picture, 240 by 112 pixels. Camera slightly above eye level, one clear vanishing point, a wooden floor whose boards follow the perspective. Keep an empty flat oval battle platform on the right, center at x 176, y 64, about 116 pixels wide and 26 tall, and the upper edge of a second platform at the bottom left, just like image 2. The nicest things are in the middle at the top (x 116 to 144), along the top edge and at the far right.

AVOID: {VERMIJD}, living Pokémon, other Pokémon, clutter, a flat wall seen like wallpaper, tilted camera, the things of image 2.

GRAPHICS: {SC} At most 50 colors. Fill the whole picture, no border. Show it enlarged.""",['drie','stijl']),
('md-bug-stoet','Bug-gym, de stoet in de avond','Bug-gym, gymfinale van Joaninha: zo ziet het eruit als de deuren open zijn en de stoet langsrijdt (Jordi, 31 dec: "Let erop dat de stoet realistisch qua perspectief doorrolt en dat de achtergrond nog wel netjes is"). Doe deze als laatste: zijn de drie wagens goed, dan kunnen die er als bijlage bij.',f"""{DRIE}

Design a battle background for a Pokémon game: {BUG}. The big doors in the back wall are wide open, it is evening, and a carnival parade drives past outside.

SCENE: we look from inside the wooden workshop through one wide opening. Outside runs a street, exactly parallel to the picture, with a clear curb in front and a row of small houses with lit windows behind it. Three parade floats drive over the street to the left, behind each other. Each float is a wooden wagon with a big papier-mâché Pokémon of image 1 built around it: first Ledyba, then Caterpie, then Yanma, recognizable by their colors and shapes. We see them exactly from the side: all wheels stand on the same line on the street, the floats are the same scale as the houses, and each throws a shadow on the street. Strings of round lanterns above the street, some confetti in the air.

COLORS: deep evening blue outside with warm yellow lantern light; the floats have the colors of the Pokémon. The inside is a calm dark wooden frame around it.

LAYOUT: horizontal picture, 240 by 112 pixels. Camera slightly above eye level, one clear vanishing point, inside floor and street share the same horizon. The street with the floats lies between y 12 and y 50 over the full width of the opening. Keep an empty flat oval battle platform on the right, center at x 176, y 64, about 116 pixels wide and 26 tall, and the upper edge of a second platform at the bottom left, just like image 2.

AVOID: {VERMIJD}, living Pokémon, other Pokémon, floats that turn or come toward us, floats that float above the street, clutter, the things of image 2.

GRAPHICS: {SC} At most 50 colors. Fill the whole picture, no border. Show it enlarged.""",['drie','stijl']),
]
def vrij(im): im=im.convert('RGBA'); g=im.getpixel((0,0)); im.putdata([(0,0,0,0) if p==g else p for p in im.get_flattened_data()]); return im.crop(im.getbbox())
def bug_bijlagen(uit):
    P='graphics/pokemon/'; F={s:vrij(Image.open(P+s+'/anim_front.png').convert('RGB').crop((0,0,64,64))) for s in('ledyba','caterpie','yanma')}; from PIL import ImageFont; f=ImageFont.load_default(size=48)
    for s,a in F.items():
        b=vrij(Image.open(P+s+'/overworld.png').convert('RGB').crop((128,0,160,32))); v=Image.new('RGB',(1200,640),'white'); d=ImageDraw.Draw(v)
        for x,t,i in((40,'A',a),(680,'B',b)): q=i.resize((i.width*(8 if t=='A' else 14),i.height*(8 if t=='A' else 14)),0); d.text((x,20),t,fill='black',font=f); v.paste(q,(x+20,600-q.height),q)
        v.save(f'{uit}/bug_{s}.png')
    v=Image.new('RGB',(1640,600),'white'); d=ImageDraw.Draw(v); x=20
    for s,a in F.items(): q=a.resize((a.width*8,a.height*8),0); d.text((x,10),s.capitalize(),fill='black',font=f); v.paste(q,(x,580-q.height),q); x+=q.width+60
    v.crop((0,0,x,600)).save(uit+'/bug_drie.png'); g=Image.open('docs/concept/gevechtsachtergronden/r6/beeld/gym_ground_2_dag.png').convert('RGB'); k=1200//g.width; g.resize((g.width*k,g.height*k),0).save(uit+'/bug_stijl.png')
bug_bijlagen(UIT)
LOS=[(id,'Modellen',n,V,w,pr) for id,n,w,pr,_ in BUGT]
for id,g,naam,st,w,pr in LOS: T.append(dict(id=id,soort='',naam=naam,groep=g,stand=st,waarom=w,prompt=pr))
assert len({t['id'] for t in T})==len(T)
for t in T:
    if t['soort']: bijlage(t['soort'],f'{UIT}/{t["id"]}.png')
json.dump(T,open(UIT+'/taken.json','w'),ensure_ascii=False,indent=1)
open(HIER+'PROMPTS.md','w').write('# Prompts in de Gemini-balie: overworlds, scènes, modellen\n\nGemaakt door `maak.py`; niet met de hand wijzigen. Bijlage per taak: front en rug van de soort op 8x (Bug-gym: eigen bijlagen, zie `bug_bijlagen`). Wat Jordi in de balie aanpast, wint.\n'+''.join(f'\n## {t["naam"]} (`{t["id"]}`)\n```\n{t["prompt"]}\n```\n' for t in T))
W=set(t['soort'] for t in T if t['id'].startswith('ow-')); rest=[n for n in NAAM if n not in W and n not in AF]
assert W<=set(NAAM) and len(W)+len(rest)+len(AF)==137
def tab(g): return '| Beeld | Waarvoor | Stand |\n|---|---|---|\n'+''.join(f'| {t["naam"]} | {t["waarom"]} | {t["stand"]} |\n' for t in T if t['groep']==g)
open(HIER+'LIJST.md','w').write(f'''# Welke Pokémon hebben nog sprites nodig? (30 dec)

**Jordi:** "Ga nadenken welke pokemon nog een overworld sprite nodig hebben van onze originele ontwerpen en welke pokemon, origineel of niet, nog extra sprites nodig hebben, voor een gebruik in de game, bijv in achtergronden, cutscenes, overworld, als model voor gebouwen, interieur etc, voeg alles in de werkbank toe".

Alle {len(T)} taken staan in de Gemini-balie. Gemaakt door `maak.py` (dit bestand en `PROMPTS.md` niet met de hand wijzigen). **besloten** = Jordi koos de soort voor de wereld of hij staat al op een kaart; **voorstel** = plek en gebruik bedacht door Claude, wacht op Jordi. Ook bij "besloten" zijn houding en uitwerking van Claude.

**Uitkomst**
- Van de 137 eigen Pokémon staat er nog geen met een eigen overworld op een kaart. Twee zijn wel af: {'; '.join(f'{k}: {v}' for k,v in AF.items())}.
- {len(W)} hebben er een nodig of verdienen er een: {len(EERST)} eerst, {len(ERBIJ)} erbij.
- {len(rest)} hebben er nu geen nodig: ze hebben geen eigen plek of rol op de kaart. Volgers staan uit, dus een overworld is alleen nodig voor wie echt in de wereld staat.
- Bestaande soorten hebben al een gewone overworld; daarvoor staan alleen extra houdingen op de lijst.

## Overworld eerst ({len(EERST)})
{tab('Overworld eerst')}
## Overworld erbij ({len(ERBIJ)})
{tab('Overworld erbij')}
## Scènes: achtergronden, cutscenes, houdingen op de kaart ({sum(t['groep']=='Scènes' for t in T)})
{tab('Scènes')}
## Modellen: gebouwen, beelden, interieur ({sum(t['groep']=='Modellen' for t in T)})
{tab('Modellen')}
## Nu geen overworld nodig ({len(rest)})
{', '.join(rest)}.

Muk (regional) heeft nog de paarse overworld uit Ungrounded, die niet op ons bruine ontwerp lijkt; pas vervangen als hij een plek op de kaart krijgt.

## Al geregeld, dus niet op de lijst
- Gulpin en Swalot voor de Poison-gym (`kaarten/gyms/zalen/veelvraat/`), Dragonite in steen (`kaarten/gyms/zalen/standbeelden/`), Baltoy en Claydol als standbeeld en de acht gebouwen van `kaarten/pokegebouwen/`.
''')
print(len(T),{g:sum(t['groep']==g for t in T) for g in dict.fromkeys(t['groep'] for t in T)},len(rest),'rest')
