"""Ep. 020 single thumbnail: the superyacht at night (our own Z-Image t1), dark left side with
'$4.5 BILLION / STOLEN FROM / A COUNTRY.' (one red accent). No face. Research: the 1MDB videos that get clicked
(MagnatesMedia 4.4M "The Man Who Robbed An Entire Country", reeze 266k) sell the scale: a country robbed."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import os

W, H = 1280, 720
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
WH, RED = (255, 255, 255), (235, 30, 35)

src = Image.open(os.path.join(ROOT, 'illustrations/ep020/img/t1_superyacht_night.jpg')).convert('RGB')
k = H / src.height * 1.05
img = src.resize((int(src.width * k), int(src.height * k)), Image.LANCZOS)
bg = Image.new('RGB', (W, H), (8, 10, 14))
ox, oy = W - img.width + 120, (H - img.height) // 2
bg.paste(img, (ox, oy))
bg = ImageEnhance.Contrast(bg).enhance(1.25)
bg = ImageEnhance.Brightness(bg).enhance(1.2)
c = bg.convert('RGBA')
glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse((760, 260, 1280, 600), fill=(255, 170, 90, 38))
c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(70)))
m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
for x in range(W):
    d.line((x, 0, x, H), fill=int(225 * max(0.0, min(1.0, (700 - x) / 420))))
dark = Image.new('RGBA', (W, H), (0, 0, 0, 255)); dark.putalpha(m)
c.alpha_composite(dark)


def text(lines, x=50, y=40, maxw=600, stroke=9):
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

y = text([('$4.5 BILLION', RED, 150)], y=20)
y = text([('STOLEN FROM', WH, 150)], y=y + 4)
text([('A COUNTRY.', WH, 150)], y=y - 6)
os.makedirs(os.path.join(HERE, 'ep020'), exist_ok=True)
c.convert('RGB').save(os.path.join(HERE, 'ep020', 'ep020_thumbnail_FINAL.jpg'), quality=92)
c.convert('RGB').resize((360, 202), Image.LANCZOS).save('/tmp/ep020_thumb_small.jpg')
