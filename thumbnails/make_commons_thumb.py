"""Single thumbnail with a real, freely licensed Wikimedia Commons photo (owner, 30 Dec 2026:
thumbnails for unpublished episodes must use real free-licence images). Attribution goes in the description."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import sys, json
W, H = 1280, 720
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
WH, RED, YEL = (255, 255, 255), (235, 30, 35), (255, 205, 40)
COL = {'W': WH, 'R': RED, 'Y': YEL}

def cover(img, box, focus=(0.5, 0.5)):
    """crop img to the aspect of box (w,h) around focus, then resize."""
    bw, bh = box; r = bw / bh
    w, h = img.size
    if w / h > r: cw, ch = int(h * r), h
    else: cw, ch = w, int(w / r)
    x = int(min(max(focus[0] * w - cw / 2, 0), w - cw)); y = int(min(max(focus[1] * h - ch / 2, 0), h - ch))
    return img.crop((x, y, x + cw, y + ch)).resize((bw, bh), Image.LANCZOS)

def text(c, lines, x, y, maxw, align='left'):
    dd = ImageDraw.Draw(c)
    for s, col, size in lines:
        f = ImageFont.truetype(ANTON, size)
        while dd.textlength(s, font=f) > maxw: size -= 4; f = ImageFont.truetype(ANTON, size)
        tw = dd.textlength(s, font=f); xx = x if align == 'left' else x + maxw - tw
        sh = Image.new('RGBA', c.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((xx + 7, y + 9), s, font=f, fill=(0, 0, 0, 190), stroke_width=9, stroke_fill=(0, 0, 0, 190))
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
        dd.text((xx, y), s, font=f, fill=COL[col], stroke_width=9, stroke_fill=(0, 0, 0))
        asc, _ = f.getmetrics(); y += asc + 2 - int(size * 0.08)
    return y

def side_dark(c, side, start, end, maxa=230):
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    for x in range(W):
        t = (start - x) / (start - end) if side == 'left' else (x - start) / (end - start)
        d.line((x, 0, x, H), fill=int(maxa * max(0.0, min(1.0, t))))
    dark = Image.new('RGBA', (W, H), (0, 0, 0, 255)); dark.putalpha(m); c.alpha_composite(dark)

def build(cfg, out):
    bg = Image.new('RGB', (W, H), (8, 10, 14))
    if 'bgphoto' in cfg:
        bi = Image.open(cfg['bgphoto']).convert('RGB')
        if 'bgpre' in cfg: bi = bi.crop(tuple(cfg['bgpre']))
        b = cover(bi, (W, H), cfg.get('bgfocus', (0.5, 0.5)))
        b = ImageEnhance.Brightness(b).enhance(cfg.get('bgbright', 0.7)); bg.paste(b, (0, 0))
    ph = Image.open(cfg['photo']).convert('RGB')
    if 'pre' in cfg: ph = ph.crop(tuple(cfg['pre']))
    if cfg.get('flip'): ph = ph.transpose(Image.FLIP_LEFT_RIGHT)
    pw = cfg.get('pw', W); px = cfg.get('px', 0)
    p = cover(ph, (pw, H), cfg.get('focus', (0.5, 0.5)))
    p = ImageEnhance.Contrast(p).enhance(cfg.get('contrast', 1.15)); p = ImageEnhance.Brightness(p).enhance(cfg.get('bright', 1.0))
    p = ImageEnhance.Color(p).enhance(cfg.get('sat', 1.05))
    if cfg.get('vignette'):  # darken around a centre point (studio backgrounds, flags)
        vx, vy, vr, va = cfg['vignette']; vm = Image.new('L', p.size, 0); vd = ImageDraw.Draw(vm)
        cx, cy = vx * p.width, vy * p.height
        for i in range(60, 0, -1):
            r = vr * i / 60; vd.ellipse((cx - r * 1.6, cy - r * 2, cx + r * 1.6, cy + r * 2), fill=int(255 * (1 - i / 60)))
        vm = vm.filter(ImageFilter.GaussianBlur(40)); black = Image.new('RGB', p.size, (6, 6, 10))
        p = Image.composite(p, black, vm.point(lambda v: int(255 - va * (255 - v) / 255)))
    if pw < W:  # feather the photo's inner edge into the background
        mask = Image.new('L', (pw, H), 255); d = ImageDraw.Draw(mask)
        fe = cfg.get('feather', 160)
        for i in range(fe):
            xx = i if px > 0 else pw - 1 - i
            d.line((xx, 0, xx, H), fill=int(255 * i / fe))
        bg.paste(p, (px, 0), mask)
    else:
        bg.paste(p, (0, 0))
    c = bg.convert('RGBA')
    for (bx0, by0, bx1, by1) in cfg.get('blur', []):  # hide logos / small text
        reg = c.crop((bx0, by0, bx1, by1)).filter(ImageFilter.GaussianBlur(14)); c.paste(reg, (bx0, by0))
    side_dark(c, cfg['side'], *cfg['dark'])
    y = cfg.get('y', 40)
    x = 50 if cfg['side'] == 'left' else W - 50 - cfg.get('maxw', 600)
    for grp in cfg['lines']:
        y = text(c, [tuple(grp)], x, y, cfg.get('maxw', 600), 'left' if cfg['side'] == 'left' else 'right') + cfg.get('gap', 0)
    c.convert('RGB').save(out, quality=92)

if __name__ == '__main__':
    build(json.load(open(sys.argv[1])), sys.argv[2])
