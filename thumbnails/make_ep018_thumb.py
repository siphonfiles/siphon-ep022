"""Ep. 018 single thumbnail: a cash machine slot pushing out a stack of notes (our own Z-Image t5) on the right,
dark left side with 'NO CARD. / NO PIN. / $20M GONE.' in Anton (one red accent). Research 30 Dec 2026: the clicked
thumbnails on ATM jackpotting show the machine spitting cash and a short, huge text."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import os

W, H = 1280, 720
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
WH, RED = (255, 255, 255), (235, 30, 35)

src = Image.open(os.path.join(ROOT, 'illustrations/ep018/img/t5_cash_slot_notes.jpg')).convert('RGB')
k = H / src.height * 1.05
img = src.resize((int(src.width * k), int(src.height * k)), Image.LANCZOS)
bg = Image.new('RGB', (W, H), (8, 10, 14))
ox, oy = W - img.width + 260, (H - img.height) // 2
bg.paste(img, (ox, oy))
bg = ImageEnhance.Contrast(bg).enhance(1.25)
bg = ImageEnhance.Brightness(bg).enhance(1.2)
c = bg.convert('RGBA')
glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse((760, 300, 1240, 600), fill=(120, 220, 160, 40))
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

y = text([('NO CARD.', WH, 160)], y=20)
y = text([('NO PIN.', WH, 160)], y=y - 6)
text([('$20M GONE.', RED, 150)], y=y + 10)
os.makedirs(os.path.join(HERE, 'ep018'), exist_ok=True)
c.convert('RGB').save(os.path.join(HERE, 'ep018', 'ep018_thumbnail_FINAL.jpg'), quality=92)
c.convert('RGB').resize((360, 202), Image.LANCZOS).save('/tmp/ep018_thumb_small.jpg')
