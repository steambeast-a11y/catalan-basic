#!/usr/bin/env python3
"""Write the ChatGPT image-prompt pack (folder + zip) for a unit's culture banner.

Reads UNIT['imageScene'] (the scene, 3 to 6 sentences) and UNIT['culture']['imageAlt'] from tools/units/unitNN.py.
Usage: python3 tools/make_image_pack.py 3      (or: all)
"""
import importlib.util, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'docs/image-prompts'
STYLE = """Style guide for every image in the course (v2: adult, painterly, understated)

Look
  A contemporary editorial / travel-magazine illustration in gouache or watercolour with fine ink linework and a little paper grain.
  Slightly artistic and painterly, with visible brush texture, soft edges and natural light. Realistic proportions and realistic faces.
  Quietly warm, calm and observed. Not cartoon, not anime, not Pixar, not flat vector, not clip-art, not children's-book.

Faces and expressions (the most important rule)
  Natural, adult, understated. Eyes normal size, with a calm direction of gaze. Small closed-mouth or slight smiles, or a neutral attentive look.
  No exaggerated grins, no wide-open laughing mouths, no huge sparkling eyes, no heavy blush circles, no big eyebrows. Hands natural.

Website theme colours (use as the dominant palette, slightly muted)
  Light: background #fffdf8, text #1d1b1a, lines #d9d2c8, accent red #9a1c1c, gold #8a6a00
  Dark:  background #151413, text #f3efe9, accent coral #ff8a80, gold #e6c15a
  Images must read well on both the light and the dark page: avoid pure white edges and large flat black areas.

Recurring characters (keep consistent from picture to picture)
  Alba   - newcomer, late 20s, shoulder-length dark wavy hair, dark red jacket, dark bag over one shoulder, programmer
  Marta  - early 30s, wavy brown hair in a loose bun, mustard-yellow shirt, small gold hoop earrings, wristwatch, project manager
  Jordi  - early 30s, short dark curly hair, short beard, dark open overshirt over a cream t-shirt, designer
Setting: a small design studio in Poblenou, Barcelona; bars, markets and squares around the city.

Formats used on the site
  Culture banner  3:1   1800 x 600   site/public/images/unit-NN-culture.webp
  Homepage card   shows the middle two thirds of the banner (2:1)
"""

CHARACTERS = """- Alba: the newcomer, late 20s, shoulder-length dark wavy hair, dark red jacket, a dark bag over one shoulder. Realistic adult face, calm and friendly.
- Marta: early 30s, wavy brown hair in a loose bun, mustard-yellow shirt, small gold hoop earrings, a wristwatch. Realistic adult face, composed and warm.
- Jordi: early 30s, short dark curly hair, short beard, dark open overshirt over a cream t-shirt. Realistic adult face, relaxed and good-humoured."""

PROMPT = """Create a wide panoramic illustration for the "Culture" section of an adult Catalan language course website. Unit {n} is "{title}".

SCENE
{scene}

CHARACTERS (only include those the scene names; keep their clothes and hair consistent)
{characters}

STYLE (important: this is for adult learners, so keep it grown-up)
A contemporary editorial or travel-magazine illustration painted in gouache or watercolour with fine ink linework and a little paper grain. Slightly artistic and painterly: visible brush texture, soft edges, natural light and shadow. Realistic proportions and realistic faces, quietly warm and observed.
Faces and expressions must be natural and understated:
- normal-sized eyes with a calm gaze (no huge, sparkling or round cartoon eyes);
- small, closed-mouth or slight smiles, or a neutral attentive look (no wide grins, no open laughing mouths, no teeth-baring smiles);
- no heavy blush circles, no exaggerated eyebrows, no exaggerated emotion of any kind.
Do NOT make it cartoon, anime, Pixar, 3D, flat vector, clip-art or children's-book style.
Palette: slightly muted, built on the website colours:
- warm off-white tones (#fffdf8, #d9d2c8)
- deep Catalan red as the main accent (#9a1c1c)
- muted gold / mustard (#8a6a00 / #e6c15a)
- dark warm charcoal (#1d1b1a) for lines and shadows
- soft sky blue where sky or windows show
Gentle natural light, not neon. Real places may be suggested but keep them generic and recognisable by feel, not by exact detail.
(If you attach an earlier banner, use it only for the characters' clothes, hair and the composition. Ignore its cartoon rendering and repaint everything in the style described here.)

COMPOSITION AND FORMAT
- Wide 3:1 banner (target 2172 x 724 px or 1800 x 600 px). If you can only make 3:2, compose so the top 17% and bottom 17% can be cropped off without losing anything important.
- Put the main characters and the main action in the centre third. Keep the left and right thirds simpler, because the banner is cropped differently on phones and on the homepage card (which shows the middle two thirds).
- IMPORTANT: no title, caption, heading, banner label or words like "Unit" or "Culture" anywhere in the picture (the website adds its own headings). No text at all except any tiny hand-lettered signs the scene names. No logos. No watermark. No borders or frames. No legible personal data.
- Natural hands. Do not show any real person's likeness.
"""

TWEAKS = """If the first result is still too cartoony, reply with one of these (in ChatGPT, keep the same conversation):

1. "Repaint this in a more painterly, editorial style: gouache texture, fine ink lines, realistic adult faces. Reduce the eye size, close the mouths into subtle smiles, remove all exaggerated expressions."
2. "The faces are still too stylised. Make them look like quiet observational illustration: natural proportions, small eyes, calm neutral or slightly smiling expressions, as in a contemporary magazine illustration."
3. "Keep the composition and colours exactly, but change the rendering to look hand-painted in watercolour and ink on textured paper."

If the people look too stiff, ask: "Give them relaxed natural body language, but keep the faces understated."
Aim for: a calm, slightly artistic look, closer to a travel-magazine illustration than to an animated film.
"""

FIXES = {
    1: """Fix for the Unit 1 image: the man must hold out his hand, not shake hands.
Send this in the same ChatGPT conversation, attaching the image it just made:

"Keep everything exactly the same (style, colours, faces, studio, the two women kissing on the cheek, the cork board). Change only the man on the right. He must stand a little apart and hold his right arm out with his open hand extended, palm sideways, as an offer to shake hands. His hand is alone in the air and does NOT touch or hold anyone's hand. Remove the handshake between him and the woman in the red jacket: her hands should be with the other woman (one resting on her arm, the other on her bag strap), not reaching toward him. Do not change anything else."

If it still draws a handshake, add: "There is a visible gap of about 30 cm between his open hand and the nearest woman. Nobody is touching his hand."
""",
}

SCENES = {
    2: ("The same bright design studio in Poblenou, Barcelona, on a sunny morning, a day after Alba's first day. In the centre, Alba sits at a desk filling in a paper form with a pen, concentrating. Marta leans over beside her and points to a line on the form to help. Jordi stands a little behind them holding a coffee in a red mug, looking on. On the desk: the form, a laptop, a pen pot. The form shows only neat unreadable lines and boxes, no legible text. On a cork board behind: a small senyera postcard, a few sketches, and three small desk name tags reading Alba, Marta and Jordi in simple hand lettering. Large industrial windows with plane trees, exposed brick, plants, an espresso machine.",),
    1: ("A bright design studio in Poblenou, Barcelona, on a sunny morning, Alba's first day. In the middle, Alba (the newcomer) is greeted by Marta with the traditional two kisses on the cheek, a light, polite touch of cheeks. Alba's hands are free of Jordi: one rests lightly on Marta's arm. Jordi stands a step apart on the right, relaxed, with his right arm extended and his hand held open, palm sideways, waiting to be shaken. His hand is in the air and is NOT touching anyone's hand: nobody is shaking hands yet. He looks at Alba with a friendly, patient expression. Large industrial windows show plane trees and a glimpse of the Torre Glòries tower. Exposed brick, a long shared desk with laptops and sketches, a coffee machine, plants. A small senyera (red and yellow stripes) postcard and a tiny hand-lettered note reading Hola! are pinned on a cork board, both small and in the background.",),
}


PLACEMENT = """Alt text (in tools/units/unit{nn}.py or site/src/data/unit-{nn}.json, culture.imageAlt):
"{alt}"

Banner spec: 3:1, 1800 x 600 px, WebP, under about 250 KB.
Save the final file as:  site/public/images/unit-{nn}-culture.webp
The site picks it up on the next build. It is also used on the homepage card for this unit (cropped to the middle two thirds).

Convert with ffmpeg (a PNG that is about 3:1):
  ffmpeg -i input.png -vf "scale=1800:600:flags=lanczos" -c:v libwebp -quality 82 site/public/images/unit-{nn}-culture.webp
If ChatGPT gives 3:2 (1536 x 1024), crop first:
  ffmpeg -i input.png -vf "crop=1536:512,scale=1800:600:flags=lanczos" -c:v libwebp -quality 82 site/public/images/unit-{nn}-culture.webp
"""

README = """Unit {n} culture image (style v2: adult, painterly): how to use this pack
1. Open ChatGPT (image generation) and paste all of 01-chatgpt-prompt.txt.
2. If the faces are still too cartoony or the smiles too big, use the follow-ups in 04-if-still-too-cartoony.txt.
3. If the result is not 3:1, ask for "a wider 3:1 panorama" or crop it (see 02-alt-text-and-placement.txt).
4. Save as site/public/images/unit-{nn}-culture.webp and rebuild.
03-style-guide.txt keeps later images consistent.
"""


SOFTEN = [  # the v2 style wants understated expressions: calm the scene wording written for the first (cartoon) style
    ('with a happy smile', 'with a quiet smile'), ('with a big smile', 'with a calm, friendly expression'),
    ('while Jordi laughs', 'while Jordi smiles slightly'), ('while he laughs', 'with a slight smile'),
    (', laughing and talking', ', talking quietly'), (', laughing.', ', with a slight smile.'),
    ('with a curious smile', 'with a curious look'), ('and laughs.', 'with a slight smile.'), ('Jordi cheers with', 'Jordi watches, holding'),
    ('tilted up, smiling.', 'tilted up, with soft, attentive expressions.'),
]


def soften(text):
    for a, b in SOFTEN:
        text = text.replace(a, b)
    return text


def load(n):
    f = ROOT / f'tools/units/unit{n:02d}.py'
    if f.exists():
        spec = importlib.util.spec_from_file_location(f'unit{n:02d}', f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        u = m.UNIT
        u.setdefault('imageScene', SCENES.get(n, ('',))[0])
        return u
    import json  # units built before the authoring tools (Unit 1) only exist as site data; their scene is in SCENES
    u = json.loads((ROOT / f'site/src/data/unit-{n:02d}.json').read_text(encoding='utf-8'))
    u['imageScene'] = SCENES[n][0]
    return u


def pack(n):
    u = load(n); nn = f'{n:02d}'
    d = OUT / f'unit-{nn}-culture'; d.mkdir(parents=True, exist_ok=True)
    (d / '01-chatgpt-prompt.txt').write_text(PROMPT.format(n=n, title=u['title'], scene=soften(u['imageScene'].strip()), characters=CHARACTERS), encoding='utf-8')
    (d / '02-alt-text-and-placement.txt').write_text(PLACEMENT.format(nn=nn, alt=u['culture']['imageAlt']), encoding='utf-8')
    (d / '03-style-guide.txt').write_text(STYLE, encoding='utf-8')
    (d / '04-if-still-too-cartoony.txt').write_text(TWEAKS, encoding='utf-8')
    if n in FIXES: (d / '05-fix-handshake.txt').write_text(FIXES[n], encoding='utf-8')
    (d / 'README.txt').write_text(README.format(n=n, nn=nn), encoding='utf-8')
    z = OUT / f'unit-{nn}-culture-image-prompt.zip'
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as f:
        for p in sorted(d.iterdir()): f.write(p, f'unit-{nn}-culture/{p.name}')
    print('wrote', z.relative_to(ROOT))


if __name__ == '__main__':
    for a in (range(1, 13) if sys.argv[1] == 'all' else [int(sys.argv[1])]):
        pack(a)
