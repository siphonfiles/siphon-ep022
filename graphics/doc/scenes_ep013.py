"""Scene templates for ep. 013 (Bernie Madoff, "Where did the $65 billion go?"). Thomas is voice only.

The episode's symbol is the account statement: printed, believed, and in the end only ink.

statement_sheet   one account statement on paper (ILLUSTRATIVE): trades listed, the balance climbs; v changes it
statement_stack   statements pile up while a counter reaches 4,800 and the total $64.8 BILLION
photo_card        the real photo (Wikimedia Commons, public domain), slow push-in, credit line always on screen
title_ep          the episode title on a statement letterhead
two_sides         the firm's two sides: TRADING (open) vs PRIVATE CLIENTS (closed door)
feeder_tree       people -> feeder funds -> one box
ponzi_loop        new money in, paid straight out to old clients; the hole grows under the statement
hundred_dollars   $100 handed over, statement says $110, the $10 comes from the next person
smooth_line       a jagged market line vs a ruler-straight line of returns (illustrative)
sec_tally         6 complaints · 3 examinations · 2 investigations, ticked one by one
three_versions    three versions of one complaint (2000, 2001, 2005); two SET ASIDE, the last one opens a case
gap_bars          $17.1B told to the SEC vs $64.8B on the statements
run_meter         withdrawal requests (~$7B) against an account that is nearly empty
sentence_card     150 YEARS counting up, the maximum
paper_vs_cash     the $64.8B bar splits: real cash deposited vs fake profit
two_numbers       a scale: last statement balance vs cash in minus cash out; the court picks one
winners_losers    the line that split victims in two
recovery_bars     the recoveries stacking up: Picower, JPMorgan, the trustee, the DOJ fund
claims_split      ~16,000 claims; about two thirds turned down
payout_rounds     accounts up to $1.824M paid in full; larger ones ~73% + an advance up to $500,000
world_dots        40,930 victims in 127 countries
ink_finale        the statement fades to ink and a single line
"""
import math
import os

import cairo

from engine import (text_width, wrap, W, H, AMBER, INK, GREY, DIM, RED, BG, MONO, HEAD, SERIF,
                    clamp, ease_out, ease_in_out, prog, fade_io, rgba, text, source_tag, rrect)

PAPER = (0xE9 / 255, 0xE2 / 255, 0xD0 / 255)
PAPER_INK = (0.12, 0.11, 0.10)
TAG = "ILLUSTRATIVE"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMGS = {}


def _label(ctx, s, x, y, a, col=GREY, size=26, align="left", maxw=None):
    if maxw:
        while size > 12 and text_width(ctx, s, MONO, size, False) + 6 * len(s) > maxw:
            size -= 1
    text(ctx, s, x, y, col, a, align=align, face=MONO, size=size, bold=False, tracking=6)


def _src(ctx, source, a):
    if source:
        source_tag(ctx, source, a)


def _back(x, k=1.70158):
    x = clamp(x)
    return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2


def _money(v, dec=1):
    return f"${v:,.{dec}f}B"


def _paper(ctx, x, y, w, h, a, rot=0.0, shade=1.0):
    ctx.save()
    ctx.translate(x + w / 2, y + h / 2)
    ctx.rotate(rot)
    rgba(ctx, (0, 0, 0), 0.35 * a)
    ctx.rectangle(-w / 2 + 10, -h / 2 + 14, w, h)
    ctx.fill()
    rgba(ctx, tuple(c * shade for c in PAPER), a)
    ctx.rectangle(-w / 2, -h / 2, w, h)
    ctx.fill()
    ctx.restore()


def _tag(ctx, a, x=W - 150, y=120):
    _label(ctx, TAG, x, y, a * 0.8, GREY, 18, "right")


# ---------------------------------------------------------------- statements
STMT_ROWS = [("12/01", "BOUGHT", "S&P 100 STOCKS"), ("12/03", "SOLD", "CALL OPTIONS"),
             ("12/08", "BOUGHT", "U.S. TREASURY BILLS"), ("12/15", "SOLD", "S&P 100 STOCKS"),
             ("12/22", "BOUGHT", "PUT OPTIONS"), ("12/29", "SOLD", "TREASURY BILLS")]


def statement_sheet(ctx, t, d, start=1_000_000, end=1_012_400, v=0, fake=False, source=None, note=None):
    """One account statement. v: 0 centred, 1 tilted left with a magnifier line, 2 close-up of the balance."""
    a = fade_io(t, d)
    if v == 2:
        _paper(ctx, 260, 160, 1400, 760, a, -0.01)
        _label(ctx, "ACCOUNT STATEMENT · BALANCE", 340, 260, a, PAPER_INK, 26)
        q = ease_out(prog(t, 0.3, 1.6))
        val = start + (end - start) * q
        text(ctx, f"${val:,.0f}", 340, 560, PAPER_INK, a, face=MONO, size=150)
        rgba(ctx, PAPER_INK, a * 0.3)
        ctx.rectangle(340, 600, 1240, 2)
        ctx.fill()
        if fake:
            p = _back(prog(t, d * 0.55, 0.35))
            if p > 0:
                ctx.save()
                ctx.translate(1180, 760)
                ctx.rotate(-0.12)
                rgba(ctx, RED, a * clamp(p) * 0.9)
                ctx.set_line_width(7)
                rrect(ctx, -260, -60, 520, 120, 10)
                ctx.stroke()
                text(ctx, "NO TRADES", 0, 28, RED, a * clamp(p), align="center", face=MONO, size=64)
                ctx.restore()
        _tag(ctx, a)
        _src(ctx, source, a)
        return
    rot = (0.0, -0.035)[v]
    x0 = (W / 2 - 430, 300)[v]
    ctx.save()
    ctx.translate(x0 + 430, 540)
    ctx.rotate(rot)
    ctx.translate(-(x0 + 430), -540)
    _paper(ctx, x0, 90, 860, 900, a)
    text(ctx, "ACCOUNT STATEMENT", x0 + 60, 190, PAPER_INK, a, face=HEAD, size=48)
    _label(ctx, "PERIOD ENDING 11/30 · PRIVATE CLIENT", x0 + 60, 238, a, (0.35, 0.33, 0.30), 18)
    rgba(ctx, PAPER_INK, a * 0.5)
    ctx.rectangle(x0 + 60, 262, 740, 2)
    ctx.fill()
    for i, (dt, side, what) in enumerate(STMT_ROWS):
        q = ease_out(prog(t, 0.3 + i * 0.22, 0.3))
        y = 330 + i * 70
        _label(ctx, dt, x0 + 60, y, a * q, PAPER_INK, 22)
        _label(ctx, side, x0 + 180, y, a * q, PAPER_INK, 22)
        _label(ctx, what, x0 + 330, y, a * q, PAPER_INK, 22)
        rgba(ctx, PAPER_INK, a * q * 0.15)
        ctx.rectangle(x0 + 60, y + 18, 740, 1)
        ctx.fill()
    q = ease_out(prog(t, 1.8, 1.4))
    val = start + (end - start) * q
    _label(ctx, "CLOSING BALANCE", x0 + 60, 840, a, (0.35, 0.33, 0.30), 20)
    text(ctx, f"${val:,.0f}", x0 + 800, 900, PAPER_INK, a, align="right", face=MONO, size=64)
    ctx.restore()
    if v == 1 and note:
        p = ease_out(prog(t, 1.0, 0.6))
        text(ctx, note, 1260, 520, INK, a * p, face=SERIF, size=54, italic=True)
    _tag(ctx, a)
    _src(ctx, source, a)


def statement_stack(ctx, t, d, n=4800, total=64.8, source=None):
    a = fade_io(t, d)
    q = ease_out(prog(t, 0.2, min(2.6, d - 1.0)))
    k = int(36 * q)
    for i in range(k):
        x = 330 + (i % 6) * 10 + math.sin(i * 1.7) * 30
        y = 780 - i * 14
        _paper(ctx, x, y, 420, 110, a, math.sin(i * 2.3) * 0.05, 0.85 + 0.15 * (i % 2))
    _label(ctx, "STATEMENTS · 1 DECEMBER 2008", 1000, 330, a, GREY, 24)
    text(ctx, f"{int(n * q):,}", 1000, 470, INK, a, face=MONO, size=120)
    _label(ctx, "ACCOUNTS, APPROXIMATELY", 1000, 520, a, GREY, 22)
    p = ease_out(prog(t, 1.2, 1.6))
    text(ctx, f"${total * p:,.1f} BILLION", 1000, 700, AMBER, a * clamp(p * 3), face=MONO, size=96)
    _label(ctx, "ADDED TOGETHER", 1000, 750, a * clamp(p * 3), GREY, 22)
    _src(ctx, source, a)


def _img(path):
    if path not in _IMGS:
        _IMGS[path] = cairo.ImageSurface.create_from_png(path) if path.endswith(".png") else None
        if _IMGS[path] is None:
            from PIL import Image
            im = Image.open(path).convert("RGB")
            import io
            buf = io.BytesIO()
            im.save(buf, "PNG")
            buf.seek(0)
            _IMGS[path] = cairo.ImageSurface.create_from_png(buf)
    return _IMGS[path]


def photo_card(ctx, t, d, path="assets/commons/madoff_mugshot_2009.jpg", kicker=None, line=None, v=0,
               credit="PHOTO: U.S. DEPARTMENT OF JUSTICE · PUBLIC DOMAIN · VIA WIKIMEDIA COMMONS", source=None):
    """The real photo, never cut: framed like an evidence print, slow push-in. v moves it left / right."""
    a = fade_io(t, d)
    img = _img(os.path.join(ROOT, path))
    iw, ih = img.get_width(), img.get_height()
    u = clamp(t / max(d, 0.01))
    h = 760 * (1.0 + 0.05 * ease_in_out(u))
    w = h * iw / ih
    cx = (W * 0.32, W * 0.68, W / 2)[v]
    cy = H / 2 - 10
    ctx.save()
    rgba(ctx, (0, 0, 0), 0.45 * a)
    ctx.rectangle(cx - w / 2 + 14, cy - h / 2 + 18, w, h)
    ctx.fill()
    rgba(ctx, PAPER, a)
    ctx.rectangle(cx - w / 2 - 16, cy - h / 2 - 16, w + 32, h + 32)
    ctx.fill()
    ctx.translate(cx - w / 2, cy - h / 2)
    ctx.scale(w / iw, h / ih)
    ctx.set_source_surface(img, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint_with_alpha(a)
    ctx.restore()
    tx = (W * 0.62, 140, 0)[v]
    if v < 2 and (kicker or line):
        p = ease_out(prog(t, 0.4, 0.7))
        if kicker:
            _label(ctx, kicker, tx, 420, a * p, AMBER, 28)
        if line:
            for i, ln in enumerate(wrap(ctx, line, 640, HEAD, 70)):
                text(ctx, ln, tx, 520 + i * 84, INK, a * p, face=HEAD, size=70)
    _label(ctx, credit, W / 2, H - 40, a * 0.85, GREY, 15, "center")
    _src(ctx, source, a)


def title_ep(ctx, t, d):
    a = fade_io(t, d, 0.3, 0.4)
    q = ease_out(prog(t, 0.1, 0.8))
    _label(ctx, "SIPHON FILES", W / 2, 330, a * q, AMBER, 28, "center")
    rgba(ctx, AMBER, a * q)
    ctx.rectangle(W / 2 - 300 * q, 370, 600 * q, 2)
    ctx.fill()
    text(ctx, "WHERE DID THE", W / 2, 520, INK, a * q, align="center", face=HEAD, size=96)
    text(ctx, "$65 BILLION GO?", W / 2, 640, INK, a * ease_out(prog(t, 0.4, 0.8)), align="center", face=HEAD,
         size=120)
    _label(ctx, "BERNARD L. MADOFF · 1938–2021", W / 2, 740, a * ease_out(prog(t, 0.8, 0.6)), GREY, 24, "center")


def chapter(ctx, t, d, n, title, v=0, total=5):
    """Chapter card styled as a statement section header (title shrinks to fit the frame)."""
    from engine import text_width
    a = fade_io(t, d, 0.25, 0.3)
    q = ease_out(prog(t, 0.05, 0.5))
    _label(ctx, f"SECTION {n} OF {total}", 300, 430, a * q, GREY, 24)
    rgba(ctx, AMBER, a)
    ctx.rectangle(300, 460, 1320 * q, 3)
    ctx.fill()
    size = 120
    while size > 60 and text_width(ctx, title, face=HEAD, size=size) > W - 420:
        size -= 4
    text(ctx, title, 300, 600, INK, a * ease_out(prog(t, 0.2, 0.5)), face=HEAD, size=size)
    for i in range(total):
        rgba(ctx, AMBER if i < n else DIM, a)
        ctx.rectangle(300 + i * 70, 680, 54, 8)
        ctx.fill()


# ---------------------------------------------------------------- the machine
def two_sides(ctx, t, d, source=None):
    a = fade_io(t, d)
    for i, (k, title, sub) in enumerate((("SIDE ONE", "TRADING", "real · in the open"),
                                         ("SIDE TWO", "PRIVATE CLIENTS", "the secret"))):
        q = ease_out(prog(t, 0.2 + i * 1.0, 0.5))
        x = 220 + i * 780
        rgba(ctx, DIM, a * q)
        ctx.rectangle(x, 230, 700, 620)
        ctx.fill()
        _label(ctx, k, x + 50, 310, a * q, GREY, 22)
        text(ctx, title, x + 50, 430, INK if i == 0 else AMBER, a * q, face=HEAD, size=72)
        text(ctx, sub, x + 50, 500, GREY, a * q, face=SERIF, size=40, italic=True)
        if i == 0:
            for j in range(8):
                h = 40 + 60 * abs(math.sin(j * 1.3 + t * 2))
                rgba(ctx, INK, a * q * 0.5)
                ctx.rectangle(x + 60 + j * 70, 800 - h, 40, h)
                ctx.fill()
        else:
            p = ease_in_out(prog(t, 1.8, 1.0))
            rgba(ctx, (0.05, 0.05, 0.06), a * q)
            ctx.rectangle(x + 220, 580, 260 * (1 - 0.0), 240)
            ctx.fill()
            rgba(ctx, AMBER, a * q * 0.8)
            ctx.set_line_width(3)
            ctx.rectangle(x + 220, 580, 260, 240)
            ctx.stroke()
            rgba(ctx, AMBER, a * q * (0.25 + 0.5 * (1 - p)))
            ctx.rectangle(x + 220 + 130 - 130 * (1 - p), 590, 260 * (1 - p) * 0.95 + 1, 220)
            ctx.fill()
    _src(ctx, source, a)


def feeder_tree(ctx, t, d, source=None):
    a = fade_io(t, d)
    cx, cy = W / 2, 820
    q2 = ease_out(prog(t, 1.6, 0.6))
    rgba(ctx, AMBER, a * q2)
    rrect(ctx, cx - 220, cy - 60, 440, 120, 10)
    ctx.fill()
    text(ctx, "MADOFF", cx, cy + 22, BG, a * q2, align="center", face=HEAD, size=60)
    feeds = [W / 2 - 560, W / 2, W / 2 + 560]
    for i, fx in enumerate(feeds):
        q = ease_out(prog(t, 0.8 + i * 0.2, 0.5))
        rgba(ctx, DIM, a * q)
        rrect(ctx, fx - 190, 470, 380, 100, 10)
        ctx.fill()
        _label(ctx, "FEEDER FUND", fx, 532, a * q, INK, 24, "center")
        qq = ease_in_out(prog(t, 1.8 + i * 0.15, 0.8))
        rgba(ctx, AMBER, a * qq * 0.8)
        ctx.set_line_width(3)
        ctx.move_to(fx, 570)
        ctx.line_to(fx + (cx - fx) * qq, 570 + (cy - 60 - 570) * qq)
        ctx.stroke()
        for j in range(5):
            px = fx - 160 + j * 80
            qp = ease_out(prog(t, 0.2 + i * 0.15 + j * 0.05, 0.4))
            rgba(ctx, INK, a * qp * 0.8)
            ctx.new_path()
            ctx.arc(px, 270, 16, 0, 2 * math.pi)
            ctx.fill()
            ctx.rectangle(px - 18, 294, 36, 52)
            ctx.fill()
            rgba(ctx, GREY, a * qp * 0.5)
            ctx.set_line_width(2)
            ctx.move_to(px, 350)
            ctx.line_to(fx, 470)
            ctx.stroke()
    _label(ctx, "MANY NEVER MET HIM", 120, 120, a, GREY, 22)
    _src(ctx, source, a)


def ponzi_loop(ctx, t, d, source=None):
    a = fade_io(t, d)
    lx, rx, y = 380, W - 380, 520
    for x, lab, col in ((lx, "NEW CLIENTS", INK), (rx, "OLD CLIENTS", INK)):
        rgba(ctx, DIM, a)
        rrect(ctx, x - 210, y - 90, 420, 180, 12)
        ctx.fill()
        _label(ctx, lab, x, y + 10, a, col, 26, "center")
    rgba(ctx, AMBER, a * 0.4)
    rrect(ctx, W / 2 - 160, y - 70, 320, 140, 12)
    ctx.fill()
    text(ctx, "THE ACCOUNT", W / 2, y + 14, BG, a, align="center", face=MONO, size=30)
    for k in range(7):
        ph = ((t * 0.55 + k / 7) % 1.0)
        x = lx + 210 + (rx - 210 - lx - 210) * ph
        yy = y - 160 + math.sin(ph * math.pi) * -40
        rgba(ctx, AMBER, a * math.sin(ph * math.pi))
        ctx.new_path()
        ctx.arc(x, yy, 14, 0, 2 * math.pi)
        ctx.fill()
        _label(ctx, "$", x, yy + 8, a * math.sin(ph * math.pi), BG, 18, "center")
    q = ease_out(prog(t, 1.2, d - 1.6))
    _label(ctx, "NO TRADES IN BETWEEN", W / 2, y + 160, a * clamp(q * 3), RED, 24, "center")
    rgba(ctx, RED, a * 0.6)
    ctx.rectangle(W / 2 - 160, y + 230, 320, 18 + 120 * q)
    ctx.fill()
    _label(ctx, "THE HOLE", W / 2, y + 290 + 120 * q, a * clamp(q * 3), RED, 22, "center")
    _src(ctx, source, a)


def hundred_dollars(ctx, t, d, source=None):
    a = fade_io(t, d)
    q1 = ease_out(prog(t, 0.2, 0.6))
    q2 = ease_out(prog(t, 1.4, 0.8))
    rgba(ctx, AMBER, a * q1)
    rrect(ctx, 240, 400, 360, 180, 12)
    ctx.fill()
    text(ctx, "$100", 420, 520, BG, a * q1, align="center", face=MONO, size=96)
    _label(ctx, "YOU HAND OVER", 420, 360, a * q1, GREY, 22, "center")
    _paper(ctx, 1080, 300, 600, 380, a * q2, 0.02)
    _label(ctx, "YOUR STATEMENT · ONE YEAR LATER", 1110, 380, a * q2, PAPER_INK, 18)
    text(ctx, f"${100 + 10 * ease_out(prog(t, 1.8, 1.0)):.0f}", 1380, 560, PAPER_INK, a * q2, align="center",
         face=MONO, size=150)
    p = ease_out(prog(t, 1.0, 0.6))
    rgba(ctx, GREY, a * p)
    ctx.set_line_width(3)
    ctx.move_to(620, 490)
    ctx.line_to(620 + 420 * p, 490)
    ctx.stroke()
    _tag(ctx, a)
    _src(ctx, source, a)


def smooth_line(ctx, t, d, source=None):
    a = fade_io(t, d)
    x0, x1, yb = 220, W - 220, 780
    q = ease_in_out(prog(t, 0.3, 2.2))
    ctx.set_line_width(4)
    rgba(ctx, GREY, a * 0.8)
    n = 120
    for i in range(int(n * q)):
        x = x0 + (x1 - x0) * i / n
        y = 560 + 120 * math.sin(i * 0.31) * math.cos(i * 0.07) + 60 * math.sin(i * 1.3)
        (ctx.move_to if i == 0 else ctx.line_to)(x, y)
    ctx.stroke()
    rgba(ctx, AMBER, a)
    ctx.set_line_width(6)
    ctx.move_to(x0, 700)
    ctx.line_to(x0 + (x1 - x0) * q, 700 - 300 * q)
    ctx.stroke()
    _label(ctx, "THE MARKET", x0, 250, a, GREY, 24)
    _label(ctx, "HIS STATEMENTS", x0, 290, a, AMBER, 24)
    rgba(ctx, DIM, a)
    ctx.rectangle(x0, yb, x1 - x0, 2)
    ctx.fill()
    _tag(ctx, a)
    _src(ctx, source, a)


# ---------------------------------------------------------------- the warnings
def sec_tally(ctx, t, d, source=None):
    a = fade_io(t, d)
    rows = [(6, "SUBSTANTIVE COMPLAINTS"), (3, "EXAMINATIONS"), (2, "INVESTIGATIONS")]
    _label(ctx, "THE SEC · JUNE 1992 – DECEMBER 2008", 260, 220, a, GREY, 24)
    for i, (n, lab) in enumerate(rows):
        y = 380 + i * 200
        q = ease_out(prog(t, 0.3 + i * 0.7, 0.4))
        text(ctx, str(n), 260, y + 50, AMBER, a * q, face=MONO, size=140)
        _label(ctx, lab, 470, y + 20, a * q, INK, 32)
        for k in range(n):
            qk = _back(prog(t, 0.5 + i * 0.7 + k * 0.08, 0.25))
            rgba(ctx, INK, a * clamp(qk) * 0.7)
            ctx.rectangle(470 + k * 70, y + 50, 50 * clamp(qk), 12)
            ctx.fill()
    _src(ctx, source, a)


def three_versions(ctx, t, d, source=None):
    a = fade_io(t, d)
    for i, (yr, st) in enumerate((("2000", "SET ASIDE"), ("2001", "SET ASIDE"), ("2005", "INVESTIGATION"))):
        q = ease_out(prog(t, 0.2 + i * 0.6, 0.4))
        x = 260 + i * 500
        _paper(ctx, x, 260 - 20 * q, 400, 520, a * q, (-0.04, 0.02, -0.01)[i])
        _label(ctx, "COMPLAINT · VERSION " + str(i + 1), x + 30, 340, a * q, PAPER_INK, 18)
        text(ctx, yr, x + 30, 440, PAPER_INK, a * q, face=HEAD, size=80)
        for k in range(6):
            rgba(ctx, PAPER_INK, a * q * 0.25)
            ctx.rectangle(x + 30, 500 + k * 36, 340 - 40 * (k % 3), 8)
            ctx.fill()
        p = _back(prog(t, 0.6 + i * 0.6, 0.3))
        if p > 0:
            col = RED if i < 2 else AMBER
            ctx.save()
            ctx.translate(x + 200, 720)
            ctx.rotate(-0.1)
            rgba(ctx, col, a * clamp(p))
            ctx.set_line_width(5)
            w = 360 if i == 2 else 300
            rrect(ctx, -w / 2, -40, w, 80, 8)
            ctx.stroke()
            text(ctx, st, 0, 16, col, a * clamp(p), align="center", face=MONO, size=34 if i == 2 else 40)
            ctx.restore()
    _label(ctx, "HARRY MARKOPOLOS · ONE COMPLAINT, THREE VERSIONS", W / 2, 900, a, GREY, 22, "center")
    _src(ctx, source, a)


def gap_bars(ctx, t, d, source=None):
    a = fade_io(t, d)
    rows = [("TOLD TO THE SEC · JANUARY 2008", 17.1, INK), ("ON THE STATEMENTS · DECEMBER 2008", 64.8, RED)]
    for i, (lab, v, col) in enumerate(rows):
        y = 360 + i * 260
        q = ease_out(prog(t, 0.3 + i * 1.0, 1.0))
        _label(ctx, lab, 220, y, a, GREY, 24)
        rgba(ctx, col, a * 0.85)
        ctx.rectangle(220, y + 30, 1300 * v / 64.8 * q, 90)
        ctx.fill()
        text(ctx, f"${v * q:,.1f}B", 220 + 1300 * v / 64.8 * q + 30, y + 100, col, a * clamp(q * 2), face=MONO,
             size=60)
    p = ease_out(prog(t, 2.4, 0.5))
    text(ctx, "ALMOST 4×", W - 220, 300, AMBER, a * p, align="right", face=HEAD, size=80)
    _src(ctx, source, a)


# ---------------------------------------------------------------- the run
def run_meter(ctx, t, d, source=None):
    a = fade_io(t, d)
    q = ease_out(prog(t, 0.3, 2.0))
    _label(ctx, "REQUESTS TO WITHDRAW · LATE 2008", 260, 250, a, GREY, 24)
    rgba(ctx, RED, a * 0.85)
    ctx.rectangle(260, 290, 1400 * q, 100)
    ctx.fill()
    text(ctx, f"~${7 * q:.1f} BILLION", 280, 370, BG, a * clamp(q * 4), face=MONO, size=56)
    _label(ctx, "WHAT WAS IN THE ACCOUNT", 260, 560, a, GREY, 24)
    rgba(ctx, DIM, a)
    ctx.rectangle(260, 600, 1400, 100)
    ctx.fill()
    flick = 0.6 + 0.4 * math.sin(t * 9)
    rgba(ctx, AMBER, a * flick)
    ctx.rectangle(260, 600, 1400 * 0.04 * (1 - 0.5 * q), 100)
    ctx.fill()
    p = ease_out(prog(t, 1.8, 0.5))
    text(ctx, "NOTHING LIKE IT", 260, 820, INK, a * p, face=HEAD, size=80)
    _src(ctx, source, a)


def sentence_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    q = ease_out(prog(t, 0.2, 1.4))
    _label(ctx, "29 JUNE 2009 · SENTENCE", W / 2, 330, a, GREY, 26, "center")
    text(ctx, f"{int(150 * q)}", W / 2, 640, INK, a, align="center", face=MONO, size=300)
    text(ctx, "YEARS", W / 2, 760, AMBER, a, align="center", face=HEAD, size=90)
    p = ease_out(prog(t, 1.8, 0.4))
    _label(ctx, "THE MAXIMUM", W / 2, 850, a * p, RED, 26, "center")
    _src(ctx, source, a)


# ---------------------------------------------------------------- where it went
def paper_vs_cash(ctx, t, d, source=None):
    a = fade_io(t, d)
    x0, w, y = 220, 1480, 470
    q = ease_out(prog(t, 0.2, 0.8))
    rgba(ctx, RED, a * 0.75)
    ctx.rectangle(x0, y, w * q, 150)
    ctx.fill()
    text(ctx, "$64.8B ON PAPER", x0, y - 40, INK, a, face=MONO, size=50)
    p = ease_in_out(prog(t, 1.2, 1.0))
    real = w * 20 / 64.8
    rgba(ctx, AMBER, a)
    ctx.rectangle(x0, y, real * p, 150)
    ctx.fill()
    p2 = ease_out(prog(t, 1.8, 0.6))
    rgba(ctx, AMBER, a * p2)
    ctx.rectangle(x0, y + 170, 3, 50)
    ctx.fill()
    _label(ctx, "REAL CASH DEPOSITED", x0 + 20, y + 205, a * p2, AMBER, 26)
    text(ctx, "~$17–20B", x0 + 20, y + 280, AMBER, a * p2, face=MONO, size=56)
    p3 = ease_out(prog(t, 2.3, 0.6))
    rgba(ctx, RED, a * p3)
    ctx.rectangle(x0 + w - 3, y + 170, 3, 50)
    ctx.fill()
    _label(ctx, "FAKE PROFIT", x0 + w - 20, y + 205, a * p3, RED, 26, "right")
    text(ctx, "NEVER EXISTED", x0 + w - 20, y + 280, RED, a * p3, align="right", face=MONO, size=56)
    _src(ctx, source, a)


def two_numbers(ctx, t, d, pick_at=None, source=None, v=0):
    a = fade_io(t, d)
    tilt = 0.0
    if pick_at is not None:
        tilt = 0.12 * ease_in_out(prog(t, pick_at, 0.8))
    cx, cy = W / 2, 330
    rgba(ctx, GREY, a)
    ctx.rectangle(cx - 6, cy, 12, 520)
    ctx.fill()
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(tilt)
    rgba(ctx, INK, a)
    ctx.rectangle(-560, -6, 1120, 12)
    ctx.fill()
    for s, lab, sub, col in ((-1, "LAST STATEMENT", "the balance printed", RED),
                             (1, "CASH IN − CASH OUT", "what was really paid", AMBER)):
        x = s * 520
        ctx.save()
        ctx.translate(x, 0)
        ctx.rotate(-tilt)
        rgba(ctx, GREY, a)
        ctx.set_line_width(2)
        ctx.move_to(0, 0)
        ctx.line_to(-150, 220)
        ctx.move_to(0, 0)
        ctx.line_to(150, 220)
        ctx.stroke()
        rgba(ctx, DIM, a)
        rrect(ctx, -220, 220, 440, 170, 12)
        ctx.fill()
        text(ctx, lab, 0, 290, col, a, align="center", face=MONO, size=30)
        text(ctx, sub, 0, 350, GREY, a, align="center", face=SERIF, size=34, italic=True)
        ctx.restore()
    ctx.restore()
    if pick_at is not None:
        p = ease_out(prog(t, pick_at + 0.7, 0.4))
        _label(ctx, "THE TRUSTEE'S CHOICE · UPHELD IN 2011", W / 2, 960, a * p, AMBER, 24, "center")
    _src(ctx, source, a)


def winners_losers(ctx, t, d, source=None):
    a = fade_io(t, d)
    p = ease_in_out(prog(t, 0.3, 1.0))
    rgba(ctx, INK, a * 0.6)
    ctx.rectangle(W / 2 - 2, 200, 4, 700 * p)
    ctx.fill()
    for i, (lab, sub, col) in enumerate((("NET LOSERS", "put in more than they got back", AMBER),
                                         ("NET WINNERS", "took out more than they put in", RED))):
        q = ease_out(prog(t, 0.8 + i * 0.6, 0.5))
        x = W / 4 if i == 0 else 3 * W / 4
        text(ctx, lab, x, 470, col, a * q, align="center", face=HEAD, size=88)
        text(ctx, sub, x, 560, GREY, a * q, align="center", face=SERIF, size=40, italic=True)
        for k in range(12):
            px = x - 250 + (k % 6) * 100
            py = 680 + (k // 6) * 110
            rgba(ctx, col, a * q * 0.7)
            ctx.new_path()
            ctx.arc(px, py, 14, 0, 2 * math.pi)
            ctx.fill()
            ctx.rectangle(px - 16, py + 20, 32, 46)
            ctx.fill()
    _src(ctx, source, a)


def recovery_bars(ctx, t, d, rows, total=None, title="RECOVERED", source=None, v=0):
    """rows: [(label, billions, colour_key)] grow one after another, max scale 20B."""
    a = fade_io(t, d)
    _label(ctx, title, 220, 200, a, GREY, 24)
    for i, (lab, v, c) in enumerate(rows):
        col = {"a": AMBER, "i": INK, "g": GREY}[c]
        y = 270 + i * 140
        q = ease_out(prog(t, 0.2 + i * 0.5, 0.8))
        _label(ctx, lab, 220, y + 20, a * q, INK, 24, maxw=600)
        rgba(ctx, col, a * 0.85)
        ctx.rectangle(840, y - 20, 860 * v / 20 * q, 64)
        ctx.fill()
        s = f"${v * q:,.1f}B" if v >= 1 else f"${v * 1000 * q:,.0f}M"
        text(ctx, s, 840 + 860 * v / 20 * q + 24, y + 30, col, a * clamp(q * 2), face=MONO, size=42)
    if total:
        p = ease_out(prog(t, 0.4 + len(rows) * 0.5, 0.5))
        rgba(ctx, AMBER, a * p)
        ctx.rectangle(220, 270 + len(rows) * 140 - 30, 1480, 3)
        ctx.fill()
        text(ctx, total, 220, 270 + len(rows) * 140 + 60, AMBER, a * p, face=HEAD, size=72)
    _src(ctx, source, a)


def claims_split(ctx, t, d, source=None):
    a = fade_io(t, d)
    n, cols = 150, 25
    for i in range(n):
        q = ease_out(prog(t, 0.2 + i * 0.008, 0.3))
        x = 330 + (i % cols) * 52
        y = 300 + (i // cols) * 70
        denied = i >= n // 3
        p = ease_in_out(prog(t, 1.8, 0.8))
        col = RED if denied and p > 0.5 else INK
        rgba(ctx, col, a * q * (0.85 if not denied else 0.85 - 0.45 * p))
        ctx.rectangle(x, y, 36, 46)
        ctx.fill()
    text(ctx, "~16,000 CLAIMS", 330, 230, INK, a, face=MONO, size=52)
    p = ease_out(prog(t, 2.2, 0.5))
    _label(ctx, "ABOUT TWO THIRDS TURNED DOWN · NOT DIRECT CLIENTS", 330, 800, a * p, RED, 24)
    _src(ctx, source, a)


def payout_rounds(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "TRUSTEE PAYOUTS · AS OF FEBRUARY 2026", 220, 200, a, GREY, 24)
    q = ease_out(prog(t, 0.3, 1.0))
    text(ctx, "CLAIMS UP TO ~$1.8M", 220, 330, INK, a, face=HEAD, size=60)
    rgba(ctx, AMBER, a)
    ctx.rectangle(220, 370, 1100 * q, 60)
    ctx.fill()
    text(ctx, "100%", 220 + 1100 * q + 24, 420, AMBER, a * clamp(q * 2), face=MONO, size=48)
    _label(ctx, "1,547 OF 2,291 ACCOUNTS PAID IN FULL", 220, 480, a * q, GREY, 22)
    q2 = ease_out(prog(t, 1.6, 1.0))
    text(ctx, "LARGER CLAIMS", 220, 640, INK, a * clamp(q2 * 3), face=HEAD, size=60)
    rgba(ctx, INK, a * 0.8)
    ctx.rectangle(220, 680, 1100 * 0.7285 * q2, 60)
    ctx.fill()
    text(ctx, "~73%", 220 + 1100 * 0.7285 * q2 + 24, 730, INK, a * clamp(q2 * 2), face=MONO, size=48)
    _label(ctx, "+ AN ADVANCE OF UP TO $500,000", 220, 790, a * q2, GREY, 22)
    _src(ctx, source, a)


def world_dots(ctx, t, d, source=None):
    a = fade_io(t, d)
    import random as _r
    rnd = _r.Random(127)
    for i in range(127):
        x = rnd.uniform(200, W - 200)
        y = rnd.uniform(240, 760)
        q = ease_out(prog(t, 0.3 + i * 0.012, 0.3))
        rgba(ctx, AMBER, a * q * 0.8)
        ctx.new_path()
        ctx.arc(x, y, 7, 0, 2 * math.pi)
        ctx.fill()
    q = ease_out(prog(t, 0.3, 1.6))
    text(ctx, f"{int(40930 * q):,} VICTIMS", W / 2, 880, INK, a, align="center", face=MONO, size=70)
    _label(ctx, "IN 127 COUNTRIES · MADOFF VICTIM FUND", W / 2, 940, a, GREY, 24, "center")
    _src(ctx, source, a)


def ink_finale(ctx, t, d, line="Only ever ink.", source=None):
    """A statement; the figures bleed into ink and the sheet goes dark, leaving one line."""
    a = fade_io(t, d, 0.4, 0.6)
    p = ease_in_out(prog(t, 0.5, max(0.5, d - 1.6)))
    x0, y0, w, h = W / 2 - 380, 120, 760, 760
    _paper(ctx, x0, y0, w, h, a * (1 - 0.55 * p))
    text(ctx, "ACCOUNT STATEMENT", x0 + 60, y0 + 100, PAPER_INK, a * (1 - p), face=HEAD, size=46)
    import random as _r
    rnd = _r.Random(7)
    for i in range(9):
        y = y0 + 180 + i * 58
        wl = 520 - 80 * (i % 3)
        rgba(ctx, PAPER_INK, a * (1 - p) * 0.6)
        ctx.rectangle(x0 + 60, y, wl, 9)
        ctx.fill()
        for k in range(9):       # each figure bleeds downward into a soft blot
            bx = x0 + 80 + rnd.uniform(0, wl - 40)
            r = 6 + 46 * p * rnd.uniform(0.6, 1.3)
            g = cairo.RadialGradient(bx, y + 30 * p, 0, bx, y + 30 * p, r)
            g.add_color_stop_rgba(0, 0.06, 0.06, 0.08, a * 0.75 * p)
            g.add_color_stop_rgba(1, 0.06, 0.06, 0.08, 0)
            ctx.set_source(g)
            ctx.arc(bx, y + 30 * p, r, 0, 2 * math.pi)
            ctx.fill()
    q = ease_out(prog(t, d * 0.45, 0.8))
    text(ctx, line, W / 2, 990, INK, a * q, align="center", face=SERIF, size=64, italic=True)
    _src(ctx, source, a)


def ruling_card(ctx, t, d, source=None):
    """16 August 2011: the appeals court upholds the cash-in-minus-cash-out method."""
    a = fade_io(t, d)
    _paper(ctx, W / 2 - 520, 180, 1040, 640, a, -0.012)
    _label(ctx, "U.S. COURT OF APPEALS · SECOND CIRCUIT", W / 2, 280, a, PAPER_INK, 22, "center")
    _label(ctx, "16 AUGUST 2011", W / 2, 330, a, (0.35, 0.33, 0.30), 20, "center")
    rgba(ctx, PAPER_INK, a * 0.4)
    ctx.rectangle(W / 2 - 420, 360, 840, 2)
    ctx.fill()
    text(ctx, "Net investment method:", W / 2, 470, PAPER_INK, a, align="center", face=HEAD, size=58)
    text(ctx, "cash in, minus cash out.", W / 2, 550, PAPER_INK, a, align="center", face=HEAD, size=58)
    q = _back(prog(t, 1.2, 0.35))
    if q > 0:
        ctx.save()
        ctx.translate(W / 2 + 220, 700)
        ctx.rotate(-0.1)
        sc = 1.6 - 0.6 * clamp(q)
        ctx.scale(sc, sc)
        rgba(ctx, RED, a * clamp(q * 2))
        ctx.set_line_width(7)
        rrect(ctx, -200, -50, 400, 100, 8)
        ctx.stroke()
        text(ctx, "UPHELD", 0, 22, RED, a * clamp(q * 2), align="center", face=MONO, size=60)
        ctx.restore()
    _src(ctx, source, a)


def dpa_card(ctx, t, d, source=None):
    """JPMorgan, 7 January 2014: deferred prosecution agreement."""
    a = fade_io(t, d)
    _paper(ctx, W / 2 - 520, 150, 1040, 700, a, 0.015)
    _label(ctx, "DEFERRED PROSECUTION AGREEMENT · 7 JANUARY 2014", W / 2, 250, a, PAPER_INK, 20, "center")
    rows = [("THE BANK", "JPMorgan Chase"), ("ADMITTED", "Anti-money laundering failures"),
            ("FORFEIT", "$1.7 billion")]
    for i, (k, v) in enumerate(rows):
        q = ease_out(prog(t, 0.3 + i * 0.5, 0.4))
        y = 380 + i * 130
        _label(ctx, k, W / 2 - 440, y, a * q, (0.35, 0.33, 0.30), 20)
        text(ctx, v, W / 2 - 440, y + 60, PAPER_INK, a * q, face=HEAD, size=54)
        rgba(ctx, PAPER_INK, a * q * 0.2)
        ctx.rectangle(W / 2 - 440, y + 85, 880, 1)
        ctx.fill()
    _src(ctx, source, a)
