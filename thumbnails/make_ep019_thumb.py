"""Ep. 019 single thumbnail: the empty arena stage with one microphone under a spotlight (our own Z-Image a1),
dark left side with '$4 BILLION. / THEN SHE / VANISHED.' (one red accent). No face: the subject is the empty stage.
Research: top OneCoin thumbnails show her on stage; we show the stage she left."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import os

W, H = 1280, 720
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
WH, RED = (255, 255, 255), (235, 30, 35)

src = Image.open(os.path.join(ROOT, 'illustrations/ep019/img/a1_stage_spotlight.jpg')).convert('RGB')
k = H / src.height * 1.05
img = src.resize((int(src.width * k), int(src.height * k)), Image.LANCZOS)
bg = Image.new('RGB', (W, H), (8, 10, 14))
ox, oy = W - img.width + 330, (H - img.height) // 2
bg.paste(img, (ox, oy))
bg = ImageEnhance.Contrast(bg).enhance(1.25)
bg = ImageEnhance.Brightness(bg).enhance(1.2)
c = bg.convert('RGBA')
glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse((780, 220, 1260, 640), fill=(200, 170, 255, 40))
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

y = text([('$4 BILLION.', RED, 150)], y=20)
y = text([('THEN SHE', WH, 150)], y=y + 4)
text([('VANISHED.', WH, 150)], y=y - 6)
os.makedirs(os.path.join(HERE, 'ep019'), exist_ok=True)
c.convert('RGB').save(os.path.join(HERE, 'ep019', 'ep019_thumbnail_FINAL.jpg'), quality=92)
c.convert('RGB').resize((360, 202), Image.LANCZOS).save('/tmp/ep019_thumb_small.jpg')
