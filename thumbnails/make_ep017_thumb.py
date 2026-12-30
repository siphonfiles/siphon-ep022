"""Ep. 017 single thumbnail: the bank building at night (our own Z-Image t4, emblem blurred) on the right,
dark left side with '₹92 CRORE / GONE IN / 4 DAYS.' in Anton. Research 30 Dec 2026: the clicked thumbnails on this
case show the bank building and huge text with one red accent."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import os

W, H = 1280, 720
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
YEL, WH, RED = (255, 214, 0), (255, 255, 255), (235, 30, 35)

src = Image.open(os.path.join(ROOT, 'illustrations/ep017/img/t4_bank_building_night.jpg')).convert('RGB')
k = 0.66
img = src.resize((int(src.width * k), int(src.height * k)), Image.LANCZOS)      # whole hole visible
wall = src.crop((0, 0, 380, src.height)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3))
bg = wall.copy()
ox, oy = 250, (H - img.height) // 2
fm = Image.new('L', img.size, 255); fd = ImageDraw.Draw(fm)
for x in range(160):
    fd.line((x, 0, x, img.height), fill=int(255 * x / 160))
bg.paste(img, (ox, oy), fm)
bg = ImageEnhance.Contrast(bg).enhance(1.2)
bg = ImageEnhance.Brightness(bg).enhance(1.25)
c = bg.convert('RGBA')
# warm glow inside the hole
glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse((760, 180, 1180, 520), fill=(255, 160, 70, 40))
c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(60)))
m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
for x in range(W):
    d.line((x, 0, x, H), fill=int(200 * max(0.0, min(1.0, (640 - x) / 460))))
dark = Image.new('RGBA', (W, H), (0, 0, 0, 255)); dark.putalpha(m)
c.alpha_composite(dark)


def text(lines, x=50, y=40, maxw=560, stroke=9):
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

y = text([('₹92 CRORE', YEL, 170)], y=20)
y = text([('GONE IN', WH, 120)], y=y - 6)
text([('4 DAYS.', RED, 150)], y=y + 14)
os.makedirs(os.path.join(HERE, 'ep017'), exist_ok=True)
c.convert('RGB').save(os.path.join(HERE, 'ep017', 'ep017_thumbnail_FINAL.jpg'), quality=92)
c.convert('RGB').resize((360, 202), Image.LANCZOS).save('/tmp/ep017_thumb_small.jpg')
