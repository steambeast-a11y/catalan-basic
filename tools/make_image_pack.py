#!/usr/bin/env python3
"""Write the ChatGPT image-prompt pack (folder + zip) for a unit's culture banner.

Reads UNIT['imageScene'] (the scene, 3 to 6 sentences) and UNIT['culture']['imageAlt'] from tools/units/unitNN.py.
Usage: python3 tools/make_image_pack.py 3      (or: all)
"""
import importlib.util, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'docs/image-prompts'
STYLE = (ROOT / 'docs/image-prompts/unit-01-culture/03-style-guide.txt').read_text(encoding='utf-8')

CHARACTERS = """- Alba: the newcomer, late 20s, shoulder-length dark wavy hair, dark red jacket, a dark bag over one shoulder.
- Marta: early 30s, wavy brown hair in a loose bun, mustard-yellow shirt, gold hoop earrings, a wristwatch.
- Jordi: early 30s, short dark curly hair, short beard, dark open overshirt over a cream t-shirt."""

PROMPT = """Create a wide panoramic illustration for the "Culture" section of an adult Catalan language course website. Unit {n} is "{title}".

SCENE
{scene}

CHARACTERS (only include those the scene names; keep them exactly consistent with the Unit 1 and Unit 2 banners)
{characters}

STYLE
Match the existing Unit 1 and Unit 2 banners exactly: modern flat editorial illustration with soft shading and clean shapes, friendly and slightly stylised (not photorealistic, no 3D look). Warm, calm palette:
- warm off-white background tones (#fffdf8, #d9d2c8)
- deep Catalan red as the main accent (#9a1c1c)
- muted gold / mustard (#8a6a00 / #e6c15a)
- dark warm charcoal (#1d1b1a) for outlines and shadows
- soft sky blue where sky or windows show
Gentle natural light, slightly muted, not neon. Diverse, kind faces. Real places may be suggested but keep them generic and recognisable by feel, not by exact detail.
(If you can, attach the Unit 1 banner as a style and character reference.)

COMPOSITION AND FORMAT
- Wide 3:1 banner (target 2172 x 724 px or 1800 x 600 px). If you can only make 3:2, compose so the top 17% and bottom 17% can be cropped off without losing anything important.
- Put the main characters and the main action in the centre third. Keep the left and right thirds simpler, because the banner is cropped differently on phones and on the homepage card (which shows the middle two thirds).
- IMPORTANT: no title, caption, heading, banner label or words like "Unit" or "Culture" anywhere in the picture (the website adds its own headings). No text at all except any tiny hand-lettered signs the scene names. No logos. No watermark. No borders or frames. No legible personal data.
- Natural hands and faces. Do not show any real person's likeness.
"""

PLACEMENT = """Alt text (in tools/units/unit{nn}.py, culture.imageAlt):
"{alt}"

Banner spec: 3:1, 1800 x 600 px, WebP, under about 250 KB.
Save the final file as:  site/public/images/unit-{nn}-culture.webp
The site picks it up on the next build. It is also used on the homepage card for this unit (cropped to the middle two thirds).

Convert with ffmpeg (a PNG that is about 3:1):
  ffmpeg -i input.png -vf "scale=1800:600:flags=lanczos" -c:v libwebp -quality 82 site/public/images/unit-{nn}-culture.webp
If ChatGPT gives 3:2 (1536 x 1024), crop first:
  ffmpeg -i input.png -vf "crop=1536:512,scale=1800:600:flags=lanczos" -c:v libwebp -quality 82 site/public/images/unit-{nn}-culture.webp
"""

README = """Unit {n} culture image: how to use this pack
1. Open ChatGPT (image generation). Ideally attach the Unit 1 banner as a reference, then paste all of 01-chatgpt-prompt.txt.
2. If the result is not 3:1, ask for "a wider 3:1 panorama" or crop it (see 02-alt-text-and-placement.txt).
3. Save as site/public/images/unit-{nn}-culture.webp and rebuild.
Scene source: the Unit {n} culture note and one of its dialogues.
"""


def load(n):
    spec = importlib.util.spec_from_file_location(f'unit{n:02d}', ROOT / f'tools/units/unit{n:02d}.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.UNIT


def pack(n):
    u = load(n); nn = f'{n:02d}'
    d = OUT / f'unit-{nn}-culture'; d.mkdir(parents=True, exist_ok=True)
    (d / '01-chatgpt-prompt.txt').write_text(PROMPT.format(n=n, title=u['title'], scene=u['imageScene'].strip(), characters=CHARACTERS), encoding='utf-8')
    (d / '02-alt-text-and-placement.txt').write_text(PLACEMENT.format(nn=nn, alt=u['culture']['imageAlt']), encoding='utf-8')
    (d / '03-style-guide.txt').write_text(STYLE, encoding='utf-8')
    (d / 'README.txt').write_text(README.format(n=n, nn=nn), encoding='utf-8')
    z = OUT / f'unit-{nn}-culture-image-prompt.zip'
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as f:
        for p in sorted(d.iterdir()): f.write(p, f'unit-{nn}-culture/{p.name}')
    print('wrote', z.relative_to(ROOT))


if __name__ == '__main__':
    for a in (range(3, 13) if sys.argv[1] == 'all' else [int(sys.argv[1])]):
        pack(a)
