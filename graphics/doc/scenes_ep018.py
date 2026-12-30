"""Scene templates for ep. 018 (ATM jackpotting). Thomas is voice only.
The episode's symbol: a machine that counts out money for whoever is giving the orders.
Everything drawn here is ILLUSTRATIVE unless a source tag says where the number comes from.
No technical how-to: diagrams show only "who gives the order", never steps, files or tools.

title_ep         the episode title
cam_timeline     Glendale, March 2026: arrive, key, screen black, leave, +1 hour, cash (from the bank camera, S2)
atm_cutaway      the machine: computer + counter + safe; v=0 parts, v=1 the bank is asked, v=2 someone else gives the orders
xfs_card         one shared standard: different makers, same commands (S1)
jackpot_screen   Black Hat 2010: a screen that says JACKPOT (S5)
spread_line      2009 pulled · 2010 stage · 2013 Mexico · 2018 first US cases · 2025 700+ · 2026 FBI alert
fbi_numbers      1,900 since 2020 · 700+ in 2025 · >$20M in 2025 (S1)
share_ring       700 of 1,900 in a single year
incident_map     abstract US: Glendale, Greenfield, Harris County, Norwich, Nebraska (no scale, ILLUSTRATIVE)
who_pays         your account: untouched · the machine: emptied · the bank / owner pays (S10)
case_counter     charged: 54 (Dec 2025) -> 87 (Jan 2026) -> 93 (Feb 2026) (S3, S4)
losses_card      > $6M lost · ≥ $1.74M attempted · > $100k per attempt (S3)
charges_list     the charges + maximum sentences + CHARGED, NOT CONVICTED (S3)
defence_list     the FBI's advice, ticked off one by one (S1)
status_board     status as of 30 December 2026
selfie_finale    the phone with the selfie, and the camera that recorded it all
"""
import math
import cairo

from engine import (W, H, AMBER, INK, GREY, DIM, RED, BG, MONO, HEAD, SERIF,
                    clamp, ease_out, ease_in_out, prog, fade_io, rgba, text, rrect)
from scenes_ep013 import _label, _src
from scenes_ep017 import _tag, _box, _dot, _line, _stamp, _phone

SODIUM = (0xF0 / 255, 0x9A / 255, 0x3E / 255)
GREEN = (0x6F / 255, 0xD0 / 255, 0x8C / 255)


def _src_at(ctx, source, a):
    if source:
        _src(ctx, source, a)


# ---------------------------------------------------------------- title
def title_ep(ctx, t, d):
    a = fade_io(t, d, 0.3, 0.4)
    q = ease_out(prog(t, 0.1, 0.8))
    _label(ctx, "SIPHON FILES", W / 2, 330, a * q, AMBER, 28, "center")
    rgba(ctx, AMBER, a * q)
    ctx.rectangle(W / 2 - 300 * q, 370, 600 * q, 2)
    ctx.fill()
    text(ctx, "ATM JACKPOTTING", W / 2, 540, INK, a * q, align="center", face=HEAD, size=132, bold=True)
    text(ctx, "THE NEW WAY TO ROB A BANK", W / 2, 640, INK, a * ease_out(prog(t, 0.4, 0.8)), align="center",
         face=HEAD, size=58, bold=False)
    _label(ctx, "1,900 ATTACKS IN THE US SINCE 2020 · ACCORDING TO THE FBI", W / 2, 740,
           a * ease_out(prog(t, 0.8, 0.6)), GREY, 24, "center")


# ---------------------------------------------------------------- cold open
CAM = [("ARRIVE", "two men pull up"), ("A KEY", "the front opens"), ("SCREEN BLACK", "then it restarts"),
       ("THEY LEAVE", ""), ("+ ABOUT 1 HOUR", "they come back"), ("CASH", "stack after stack")]


def cam_timeline(ctx, t, d, upto=6, v=0, source=None):
    a = fade_io(t, d)
    _label(ctx, "GLENDALE, WISCONSIN · MARCH 2026 · BANK CAMERA", 160, 170, a, GREY, 20)
    if t % 1.2 < 0.7:
        _dot(ctx, W - 210, 162, 9, RED, a)
    _label(ctx, "REC", W - 160, 170, a, RED, 20)
    n = len(CAM)
    x0, x1, y = 200, W - 200, H / 2 + 20
    _line(ctx, x0, y, x1, y, GREY, a * 0.35, 2)
    for i, (h, s) in enumerate(CAM):
        x = x0 + (x1 - x0) * i / (n - 1)
        q = ease_out(prog(t, 0.2 + 0.25 * i, 0.4)) if i < upto else 0
        on = i == upto - 1
        col = RED if (i == 5 and q > 0) else (AMBER if on else INK)
        _dot(ctx, x, y, 13 if on else 9, col, a * max(q, 0.25 if i < upto else 0.12))
        if q > 0:
            text(ctx, h, x, y - 50, col, a * q, align="center", face=HEAD, size=30, bold=True)
            if s:
                _label(ctx, s.upper(), x, y + 60, a * q, GREY, 16, "center")
    if v == 1 and upto >= 6:
        q = ease_out(prog(t, 1.8, 0.5))
        text(ctx, "≈ $110,000", W / 2, y + 220, RED, a * q, align="center", face=HEAD, size=96, bold=True)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- act 1: the machine
def _atm_body(ctx, x, y, w, h, a):
    rgba(ctx, (0.08, 0.10, 0.13), a)
    rrect(ctx, x, y, w, h, 18)
    ctx.fill()
    rgba(ctx, GREY, a * 0.5)
    ctx.set_line_width(2.5)
    rrect(ctx, x, y, w, h, 18)
    ctx.stroke()


def atm_cutaway(ctx, t, d, v=0, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    x, y, w, h = 300, 150, 560, 800
    _atm_body(ctx, x, y, w, h, a)
    parts = [("THE COMPUTER", "screen, card reader, keypad", y + 40, 220, AMBER),
             ("THE COUNTER", "counts out the notes", y + 300, 150, INK),
             ("THE SAFE", "the notes themselves", y + 490, 270, SODIUM)]
    for i, (n, s, py, ph, col) in enumerate(parts):
        q = ease_out(prog(t, 0.2 + 0.35 * i, 0.5))
        _box(ctx, x + 40, py, w - 80, ph, col, a * q, fill=0.08, lw=2, r=10)
        text(ctx, n, x + 70, py + 60, col, a * q, face=HEAD, size=34, bold=True)
        _label(ctx, s.upper(), x + 70, py + 100, a * q, GREY, 16)
    bx = 1320
    if v >= 1:
        q = ease_out(prog(t, 1.2, 0.6))
        _box(ctx, bx, 220, 380, 150, GREY if v == 2 else GREEN, a * q, fill=0.08, lw=2, r=12)
        text(ctx, "YOUR BANK", bx + 190, 290, INK, a * q * (0.45 if v == 2 else 1), align="center", face=HEAD,
             size=34, bold=True)
        _label(ctx, "\u201cIS THIS PERSON ALLOWED?\u201d", bx + 190, 335, a * q * (0.45 if v == 2 else 1),
               GREY, 15, "center")
        _line(ctx, x + w, y + 150, bx, 295, GREY if v == 2 else GREEN, a * q * (0.3 if v == 2 else 0.9), 3,
              dash=[10, 8] if v == 2 else None)
        if v == 2:
            _stamp(ctx, "NEVER ASKED", bx + 190, 300, RED, a, ease_out(prog(t, 2.0, 0.4)), size=40)
    if v == 2:
        q = ease_out(prog(t, 0.8, 0.6))
        _box(ctx, bx, 560, 380, 150, RED, a * q, fill=0.10, lw=2.5, r=12)
        text(ctx, "SOMEONE ELSE", bx + 190, 630, RED, a * q, align="center", face=HEAD, size=34, bold=True)
        _label(ctx, "GIVING THE ORDERS", bx + 190, 675, a * q, GREY, 15, "center")
        _line(ctx, bx, 635, x + w, y + 375, RED, a * q, 3.5)
    _src_at(ctx, source, a)


def xfs_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "ONE SHARED STANDARD · XFS", W / 2, 230, a, AMBER, 24, "center")
    for i in range(3):
        q = ease_out(prog(t, 0.2 + 0.2 * i, 0.5))
        x = 360 + i * 430
        _box(ctx, x, 360, 340, 230, INK, a * q, fill=0.06, lw=2, r=14)
        text(ctx, f"MAKER {'ABC'[i]}", x + 170, 470, INK, a * q, align="center", face=HEAD, size=36, bold=True)
        _label(ctx, "CASH MACHINE", x + 170, 520, a * q, GREY, 15, "center")
        _line(ctx, x + 170, 590, W / 2, 760, AMBER, a * q * 0.8, 2.5)
    q = ease_out(prog(t, 1.0, 0.5))
    _box(ctx, W / 2 - 330, 760, 660, 110, AMBER, a * q, fill=0.10, lw=2.5, r=14)
    text(ctx, "\u201cCOUNT OUT THE NOTES\u201d", W / 2, 830, AMBER, a * q, align="center", face=MONO, size=34)
    _label(ctx, "SAME COMMANDS, DIFFERENT MAKERS", W / 2, 940, a * q, GREY, 18, "center")
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- act 2: the stage
def jackpot_screen(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    x, y, w, h = W / 2 - 480, 200, 960, 560
    _atm_body(ctx, x - 40, y - 40, w + 80, h + 300, a)
    q = ease_out(prog(t, 0.5, 0.4))
    fl = 0.8 + 0.2 * math.sin(t * 9)
    g = cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgba(0, 0.95, 0.78, 0.25, a * q * 0.9 * fl)
    g.add_color_stop_rgba(1, 0.75, 0.50, 0.10, a * q * 0.9 * fl)
    ctx.set_source(g)
    rrect(ctx, x, y, w, h, 10)
    ctx.fill()
    text(ctx, "JACKPOT", W / 2, y + h / 2 + 50, (0.12, 0.08, 0.02), a * q, align="center", face=HEAD, size=170,
         bold=True)
    for k in range(5):
        u = ((t * 0.9 + k * 0.21) % 1.0)
        nx = W / 2 - 220 + k * 110
        ny = y + h + 140 + u * 260
        rgba(ctx, (0.75, 0.80, 0.70), a * q * (1 - u) * 0.8)
        ctx.save()
        ctx.translate(nx, ny)
        ctx.rotate(0.3 * math.sin(u * 6 + k))
        ctx.rectangle(-60, -26, 120, 52)
        ctx.fill()
        ctx.restore()
    _label(ctx, "BLACK HAT · LAS VEGAS · JULY 2010", W / 2, 120, a, GREY, 20, "center")
    _src_at(ctx, source, a)


SPREAD = [("2009", "TALK PULLED"), ("2010", "ON STAGE"), ("2013", "MEXICO"), ("2018", "FIRST US CASES"),
          ("2025", "700+ ATTACKS"), ("2026", "FBI ALERT")]


def spread_line(ctx, t, d, upto=6, v=0, source=None):
    a = fade_io(t, d)
    n = len(SPREAD)
    x0, x1, y = 180, W - 180, H / 2
    _line(ctx, x0, y, x1, y, GREY, a * 0.3, 2)
    for i, (yr, s) in enumerate(SPREAD):
        x = x0 + (x1 - x0) * i / (n - 1)
        vis = i < upto
        q = ease_out(prog(t, 0.15 + 0.2 * i, 0.4)) if vis else 0
        on = i == upto - 1
        col = RED if (i >= 3 and vis) else (AMBER if on else INK)
        _dot(ctx, x, y, 12 if on else 8, col, a * (q if vis else 0.15))
        if vis:
            text(ctx, yr, x, y - 45, col, a * q, align="center", face=HEAD, size=46, bold=True)
            _label(ctx, s, x, y + 60, a * q, GREY if not on else INK, 17, "center")
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- act 4: the numbers
def fbi_numbers(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "FBI · FLASH ALERT · 19 FEBRUARY 2026", W / 2, 230, a, AMBER, 22, "center")
    rows = [("1,900", "ATTACKS REPORTED SINCE 2020", INK), ("700+", "IN 2025 ALONE", RED),
            ("$20M+", "LOST IN 2025", RED)]
    for i, (n, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.3 + 0.45 * i, 0.5))
        x = 330 + i * 630
        text(ctx, n, x, 560, col, a * q, align="center", face=HEAD, size=140, bold=True)
        _label(ctx, s, x, 640, a * q, GREY, 19, "center")
    _src_at(ctx, source, a)


def share_ring(ctx, t, d, source=None):
    a = fade_io(t, d)
    cx, cy, r = W / 2 - 300, H / 2 + 20, 250
    q = ease_in_out(prog(t, 0.3, 1.4))
    ctx.set_line_width(46)
    rgba(ctx, DIM, a)
    ctx.new_path()
    ctx.arc(cx, cy, r, 0, 2 * math.pi)
    ctx.stroke()
    rgba(ctx, RED, a)
    ctx.new_path()
    ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (700 / 1900) * q)
    ctx.stroke()
    text(ctx, "1 IN 3", cx, cy + 30, INK, a, align="center", face=HEAD, size=90, bold=True)
    tx = W / 2 + 60
    text(ctx, "More than a third", tx, cy - 40, INK, a * ease_out(prog(t, 1.0, 0.5)), face=HEAD, size=60, bold=True)
    text(ctx, "of all the attacks since 2020", tx, cy + 30, GREY, a * ease_out(prog(t, 1.2, 0.5)), face=HEAD, size=40)
    text(ctx, "happened in one year: 2025.", tx, cy + 90, RED, a * ease_out(prog(t, 1.4, 0.5)), face=HEAD, size=40,
         bold=True)
    _src_at(ctx, source, a)


PINS = [("GLENDALE, WI", 0.585, 0.27, "MARCH 2026 · ≈ $110K", "l"), ("GREENFIELD, WI", 0.595, 0.37, "≈ $230K", "r"),
        ("NEBRASKA", 0.44, 0.42, "THE FEDERAL CASE", "l"), ("HARRIS COUNTY, TX", 0.48, 0.80, "> $236K", "r"),
        ("NORWICH, CT", 0.86, 0.30, "31 DEC 2025", "r")]


def incident_map(ctx, t, d, upto=5, v=0, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    x0, y0, w, h = 260, 150, 1400, 800
    rgba(ctx, INK, a * 0.04)
    for gx in range(0, 15):
        for gy in range(0, 9):
            if (gx * 7 + gy * 3) % 5:
                ctx.rectangle(x0 + gx * w / 15 + 6, y0 + gy * h / 9 + 6, w / 15 - 12, h / 9 - 12)
    ctx.fill()
    _label(ctx, "UNITED STATES · NOT TO SCALE", x0, y0 - 20, a, GREY, 16)
    for i, (n, px, py, s, side) in enumerate(PINS[:upto]):
        q = ease_out(prog(t, 0.2 + 0.3 * i, 0.4))
        x, y = x0 + w * px, y0 + h * py
        pulse = 1 + 0.25 * math.sin(t * 3 + i)
        _dot(ctx, x, y, 11 * pulse, RED, a * q)
        right = side == "r"
        _label(ctx, n, x + (24 if right else -24), y - 6, a * q, INK, 18, "left" if right else "right")
        _label(ctx, s, x + (24 if right else -24), y + 22, a * q, GREY, 14, "left" if right else "right")
    _src_at(ctx, source, a)


def who_pays(ctx, t, d, source=None):
    a = fade_io(t, d)
    q1 = ease_out(prog(t, 0.2, 0.5))
    q2 = ease_out(prog(t, 0.9, 0.5))
    _box(ctx, 220, 300, 680, 420, GREEN, a * q1, fill=0.07, lw=2.5, r=18)
    text(ctx, "YOUR ACCOUNT", 560, 420, INK, a * q1, align="center", face=HEAD, size=50, bold=True)
    text(ctx, "untouched", 560, 520, GREEN, a * q1, align="center", face=HEAD, size=64, bold=True)
    _box(ctx, 1020, 300, 680, 420, RED, a * q2, fill=0.08, lw=2.5, r=18)
    text(ctx, "THE MACHINE", 1360, 420, INK, a * q2, align="center", face=HEAD, size=50, bold=True)
    text(ctx, "emptied", 1360, 520, RED, a * q2, align="center", face=HEAD, size=64, bold=True)
    q3 = ease_out(prog(t, 1.7, 0.5))
    _label(ctx, "WHO PAYS: THE BANK, OR THE SMALL BUSINESS THAT OWNS THE MACHINE", W / 2, 820, a * q3, AMBER, 22,
           "center")
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- act 5: the crews
def case_counter(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "ONE FEDERAL CASE · DISTRICT OF NEBRASKA · PEOPLE CHARGED", W / 2, 230, a, GREY, 20, "center")
    steps = [(54, "DEC 2025"), (87, "JAN 2026"), (93, "FEB 2026")]
    for i, (n, m) in enumerate(steps):
        q = ease_out(prog(t, 0.3 + 0.55 * i, 0.5))
        x = 420 + i * 540
        col = RED if i == 2 else INK
        text(ctx, str(n), x, 580, col, a * q, align="center", face=HEAD, size=170 if i == 2 else 120, bold=True)
        _label(ctx, m, x, 660, a * q, GREY, 20, "center")
        if i < 2:
            _line(ctx, x + 130, 520, x + 410, 520, GREY, a * ease_out(prog(t, 0.6 + 0.55 * i, 0.4)) * 0.5, 2,
                  dash=[8, 8])
    _label(ctx, "CHARGED · NOT CONVICTED", W / 2, 820, a * ease_out(prog(t, 2.0, 0.4)), AMBER, 22, "center")
    _src_at(ctx, source, a)


def losses_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    rows = [("> $6 MILLION", "LOST BY THE BANKS · AS ALLEGED", RED),
            ("≥ $1.74 MILLION", "MORE ATTEMPTED, NOT TAKEN", INK),
            ("> $100,000", "PER ATTEMPT · ACCORDING TO THE DOJ", AMBER)]
    for i, (n, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.2 + 0.5 * i, 0.5))
        y = 360 + i * 210
        text(ctx, n, 260, y, col, a * q, face=HEAD, size=96, bold=True)
        _label(ctx, s, 270, y + 50, a * q, GREY, 18)
    _src_at(ctx, source, a)


def charges_list(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE CHARGES", 260, 240, a, AMBER, 22)
    rows = ["Conspiracy to commit bank fraud", "Bank burglary", "Damage to computers"]
    for i, s in enumerate(rows):
        q = ease_out(prog(t, 0.2 + 0.3 * i, 0.4))
        text(ctx, s, 260, 360 + i * 110, INK, a * q, face=HEAD, size=58, bold=True)
    q = ease_out(prog(t, 1.3, 0.5))
    text(ctx, "Maximum: 20 to 335 years", 260, 760, GREY, a * q, face=HEAD, size=44)
    _stamp(ctx, "CHARGED, NOT CONVICTED", 1380, 880, RED, a, ease_out(prog(t, 1.8, 0.4)), size=40, rot=-0.06)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- act 6: the defence
DEF = ["Locks you can't buy online", "An alarm on the service door", "Sensors for vibration and heat",
       "Cameras that keep their footage", "Encrypt the computer inside", "Check it at every start",
       "Shut down before it pays out", "Train staff · share with other banks"]


def defence_list(ctx, t, d, upto=8, v=0, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE FBI'S ADVICE TO BANKS", 240, 170, a, AMBER, 22)
    for i, s in enumerate(DEF):
        col_x = 240 if i < 4 else 1010
        y = 280 + (i % 4) * 150
        vis = i < upto
        q = ease_out(prog(t, 0.1 + 0.18 * max(0, i - (upto - 3)), 0.4)) if vis else 0
        on = vis and i >= upto - 2
        _box(ctx, col_x, y, 50, 50, AMBER if vis else GREY, a * (q if vis else 0.25), fill=0.05, lw=2, r=8)
        if vis:
            rgba(ctx, AMBER, a * q)
            ctx.set_line_width(5)
            ctx.move_to(col_x + 11, y + 26)
            ctx.line_to(col_x + 22, y + 38)
            ctx.line_to(col_x + 40, y + 13)
            ctx.stroke()
        text(ctx, s, col_x + 80, y + 38, INK if on else GREY, a * (q if vis else 0.25), face=HEAD, size=36,
             bold=on)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- ending
def status_board(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "STATUS · AS OF 30 DECEMBER 2026", 240, 180, a, AMBER, 22)
    rows = [("1,900", "attacks in the US since 2020 (FBI)", INK), ("$20M+", "lost in 2025 alone", RED),
            ("93", "charged in one federal case · none convicted", INK),
            ("0", "customer accounts emptied", GREEN), ("?", "Glendale: nobody charged, in the reports we found", GREY)]
    for i, (n, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.15 + 0.22 * i, 0.4))
        y = 300 + i * 150
        text(ctx, n, 420, y + 40, col, a * q, align="right", face=HEAD, size=84, bold=True)
        text(ctx, s, 480, y + 30, INK, a * q, face=HEAD, size=36)
    _src_at(ctx, source, a)


def selfie_finale(ctx, t, d, line="A selfie, in front of a camera that recorded every second.", source=None):
    a = fade_io(t, d)
    pw, ph = 440, 800
    x, y = W / 2 - 520, H / 2 - ph / 2 + 20
    _phone(ctx, x, y, pw, ph, a, glow=0.4)
    q = ease_out(prog(t, 0.3, 0.6))
    for k in range(7):
        ang = -0.6 + k * 0.2
        ctx.save()
        ctx.translate(x + pw / 2, y + ph * 0.62)
        ctx.rotate(ang)
        rgba(ctx, (0.62, 0.70, 0.58), a * q * 0.85)
        ctx.rectangle(-26, -230, 52, 200)
        ctx.fill()
        ctx.restore()
    if t % 1.2 < 0.7:
        _dot(ctx, W / 2 + 160, 300, 12, RED, a)
    _label(ctx, "REC", W / 2 + 190, 308, a, RED, 22)
    from engine import wrap
    for i, ln in enumerate(wrap(ctx, line, 640, face=HEAD, size=44, bold=True)):
        text(ctx, ln, W / 2 + 160, 460 + i * 62, INK, a * ease_out(prog(t, 0.8, 0.6)), face=HEAD, size=44, bold=True)
    _src_at(ctx, source, a)
