"""Ep. 014 thumbnail options. Sam Bankman-Fried (Cointelegraph, CC BY 3.0, Wikimedia Commons) as an
uncut photo panel on the right, blended into a dark left side; 2-4 huge words."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
import os

W, H = 1280, 720
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
YEL, WH, RED = (255, 214, 0), (255, 255, 255), (235, 30, 35)


def base(bg=(14, 12, 10)):
    c = Image.new('RGBA', (W, H), bg + (255,))
    ph = Image.open(os.path.join(ROOT, 'assets/commons/sbf_cointelegraph_2021.png')).convert('RGB')
    # crop to head and shoulders, scale to full height
    ph = ph.crop((140, 60, 1400, 1554))
    s = H / ph.height
    ph = ph.resize((round(ph.width * s), H), Image.LANCZOS)
    ph = ImageEnhance.Contrast(ph).enhance(1.12)
    ph = ImageEnhance.Brightness(ph).enhance(1.05)
    # cool-grey background -> darker, warmer for drama (applied to whole photo, gently)
    ph = ImageEnhance.Color(ph).enhance(0.95)
    x0 = W - ph.width + 30
    # horizontal fade on the photo's left edge
    m = Image.new('L', ph.size, 255)
    px = m.load()
    fade = 260
    for x in range(fade):
        v = int(255 * (x / fade) ** 1.6)
        for y in range(ph.height):
            px[x, y] = v
    c.paste(ph, (x0, 0), m)
    # subtle dark vignette on the photo background (top corners)
    vg = Image.new('L', (W, H), 0)
    ImageDraw.Draw(vg).ellipse((x0 - 80, -120, W + 260, H + 300), fill=255)
    vg = vg.filter(ImageFilter.GaussianBlur(90))
    dark = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    dark.putalpha(ImageOps.invert(vg).point(lambda v: int(v * 0.55)))
    c.alpha_composite(dark)
    return c


def text(c, lines, x=48, y=60, maxw=640, stroke=9):
    d = ImageDraw.Draw(c)
    for s, col, size in lines:
        f = ImageFont.truetype(ANTON, size)
        while d.textlength(s, font=f) > maxw:
            size -= 4
            f = ImageFont.truetype(ANTON, size)
        sh = Image.new('RGBA', c.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x + 7, y + 9), s, font=f, fill=(0, 0, 0, 180), stroke_width=stroke, stroke_fill=(0, 0, 0, 180))
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
        d.text((x, y), s, font=f, fill=col, stroke_width=stroke, stroke_fill=(0, 0, 0))
        asc, _ = f.getmetrics()
        y += asc + 2 - int(size * 0.08)
    return y


def strike(c, x0, y0, x1, y1, w=16):
    d = ImageDraw.Draw(c)
    d.line((x0, y0, x1, y1), fill=(0, 0, 0), width=w + 10)
    d.line((x0, y0, x1, y1), fill=RED, width=w)


def opt_a():
    c = base()
    text(c, [('$8 BILLION', YEL, 150)], y=70)
    text(c, [('WHERE DID', WH, 140), ('IT GO?', WH, 150)], y=250)
    return c


def opt_b():
    c = base()
    text(c, [('PAID BACK', WH, 130), ('105%.', YEL, 170)], y=50)
    text(c, [('LOST HALF.', RED, 140)], y=420)
    return c


def opt_c():
    c = base()
    text(c, [('$8 BILLION', YEL, 150), ('MISSING.', WH, 170)], y=110)
    return c


if __name__ == '__main__':
    out = os.path.join(HERE, 'ep014')
    os.makedirs(out, exist_ok=True)
    ims = []
    for n, fn in [('A', opt_a), ('B', opt_b), ('C', opt_c)]:
        im = fn().convert('RGB')
        im.save(os.path.join(out, f'ep014_thumb_{n}.jpg'), quality=92)
        ims.append(im)
    sw, sh = 640, 360
    sheet = Image.new('RGB', (sw * 3 + 20, sh), (40, 40, 40))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((sw, sh)), (i * (sw + 10), 0))
    # phone-size strip (feed size ~ 360 px wide)
    sheet.save(os.path.join(out, 'ep014_thumb_options.jpg'), quality=88)
