"""Ep. 015 single thumbnail: the open vault in a data centre (Z-Image t3, our own render) on the right,
dark left side, 'BINANCE HACK / $6.3 BILLION / WHERE DID IT GO?' in Anton. No logos."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import os

W, H = 1280, 720
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
YEL, WH, RED = (255, 214, 0), (255, 255, 255), (235, 30, 35)

bg = Image.open(os.path.join(ROOT, 'assets/thumb_bg_ep015.png')).convert('RGB').resize((W, H), Image.LANCZOS)
bg = ImageEnhance.Contrast(bg).enhance(1.15)
bg = ImageEnhance.Brightness(bg).enhance(1.15)
c = bg.convert('RGBA')
# shift composition: darken left 55%
m = Image.new('L', (W, H), 0)
d = ImageDraw.Draw(m)
for x in range(W):
    v = int(235 * max(0.0, min(1.0, (760 - x) / 520)))
    d.line((x, 0, x, H), fill=v)
dark = Image.new('RGBA', (W, H), (0, 0, 0, 255)); dark.putalpha(m)
c.alpha_composite(dark)


def text(lines, x=46, y=40, maxw=700, stroke=9):
    dd = ImageDraw.Draw(c)
    for s, col, size in lines:
        f = ImageFont.truetype(ANTON, size)
        while dd.textlength(s, font=f) > maxw:
            size -= 4; f = ImageFont.truetype(ANTON, size)
        sh = Image.new('RGBA', c.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x + 7, y + 9), s, font=f, fill=(0, 0, 0, 180), stroke_width=stroke, stroke_fill=(0, 0, 0, 180))
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
        dd.text((x, y), s, font=f, fill=col, stroke_width=stroke, stroke_fill=(0, 0, 0))
        asc, _ = f.getmetrics(); y += asc + 2 - int(size * 0.08)
    return y

y = text([('BINANCE HACK', WH, 120)])
y = text([('$6.3 BILLION', RED, 150)], y=y + 4)
text([('WHERE DID IT GO?', YEL, 96)], y=y + 10)
os.makedirs(os.path.join(HERE, 'ep015'), exist_ok=True)
c.convert('RGB').save(os.path.join(HERE, 'ep015', 'ep015_thumbnail_FINAL.jpg'), quality=92)
c.convert('RGB').resize((360, 202), Image.LANCZOS).save('/tmp/ep015_thumb_small.jpg')
