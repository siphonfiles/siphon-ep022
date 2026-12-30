"""Scene templates for ep. 016 (the Sparkasse Gelsenkirchen-Buer vault break-in, Christmas 2025, one year later).
Thomas is voice only. The episode's symbol is the wall of safe deposit boxes and the alarm nobody followed.
Everything drawn here is ILLUSTRATIVE unless a source tag says where the number comes from.

title_ep        the episode title
weekend         Wed 24 Dec -> Mon 29 Dec, the bank closed; markers appear as the story reaches them
alarm_log       Sat 06:00 alarm -> 06:15 police + 20 firefighters -> roll shutter locked -> "FALSE ALARM"
floor_plan      car park -> emergency exit -> corridor -> archive -> drilled wall -> vault (stage by stage)
drill_hole      a ~40 cm core cut through the vault wall, with a dimension line
box_counter     3,250 boxes; the grid opens; first 10:45, last recorded 14:44
box_clock       a clock face sweeping 10:45 -> 14:44 while the counter runs
left_behind     what stayed in the vault (watches, silver bars, cash bundles) vs what went (cash, gold)
estimates       the loss estimate: 10-90 million euros early, more than 150 million now (police)
evidence_board  ~300 officers at the peak, ~300 usable traces, ~50,000 items catalogued
audi_card       the getaway car: black Audi RS 6, sport rims, red seat belts, fake plates
insurance_gap   10,300 euros per box vs claims of ~49,000 and ~400,000
report_check    the VdS report (via Der Spiegel): what the vault did not have
court_board     33 cases pending at Essen, 70-100 more announced, paused for a court expert
shutter_finale  an alarm light, a roll shutter coming down, one sentence stays
"""
import math
import cairo
import random

from engine import (W, H, AMBER, INK, GREY, DIM, RED, BG, MONO, HEAD,
                    clamp, ease_out, ease_in_out, prog, fade_io, rgba, text, rrect)
from scenes_ep013 import _label, _src

TAG = "ILLUSTRATIVE"
STEEL = (0x9F / 255, 0xB4 / 255, 0xC6 / 255)


def _tag(ctx, a, x=W - 150, y=120):
    _label(ctx, TAG, x, y, a * 0.8, GREY, 16, "right")


def _box(ctx, x, y, w, h, col, a, fill=0.10, lw=2.5, r=14):
    rgba(ctx, col, a * fill)
    rrect(ctx, x, y, w, h, r)
    ctx.fill()
    rgba(ctx, col, a)
    ctx.set_line_width(lw)
    rrect(ctx, x, y, w, h, r)
    ctx.stroke()


def _dot(ctx, x, y, r, col, a):
    rgba(ctx, col, a)
    ctx.new_path()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.fill()


def _line(ctx, x0, y0, x1, y1, col, a, lw=3, dash=None):
    rgba(ctx, col, a)
    ctx.set_line_width(lw)
    if dash:
        ctx.set_dash(dash)
    ctx.move_to(x0, y0)
    ctx.line_to(x1, y1)
    ctx.stroke()
    ctx.set_dash([])


def _cross(ctx, x, y, s, col, a, lw=6):
    _line(ctx, x - s, y - s, x + s, y + s, col, a, lw)
    _line(ctx, x - s, y + s, x + s, y - s, col, a, lw)


# ---------------------------------------------------------------- title
def title_ep(ctx, t, d):
    a = fade_io(t, d, 0.3, 0.4)
    q = ease_out(prog(t, 0.1, 0.8))
    _label(ctx, "SIPHON FILES", W / 2, 330, a * q, AMBER, 28, "center")
    rgba(ctx, AMBER, a * q)
    ctx.rectangle(W / 2 - 300 * q, 370, 600 * q, 2)
    ctx.fill()
    text(ctx, "GERMANY'S CHRISTMAS", W / 2, 520, INK, a * q, align="center", face=HEAD, size=92, bold=True)
    text(ctx, "BANK HEIST", W / 2, 645, INK, a * ease_out(prog(t, 0.4, 0.8)), align="center", face=HEAD,
         size=124, bold=True)
    _label(ctx, "SPARKASSE GELSENKIRCHEN-BUER · ONE YEAR LATER", W / 2, 745, a * ease_out(prog(t, 0.8, 0.6)), GREY,
           24, "center")


# ---------------------------------------------------------------- the quiet days
def weekend(ctx, t, d, upto=6, source=None):
    a = fade_io(t, d)
    days = [("WED", "24", "CHRISTMAS EVE"), ("THU", "25", ""), ("FRI", "26", ""),
            ("SAT", "27", "ALARM · BOXES OPENED"), ("SUN", "28", "BAGS IN THE STAIRWELL"), ("MON", "29", "DISCOVERED")]
    _label(ctx, "DECEMBER 2025 · THE BRANCH IS CLOSED", 220, 230, a, GREY, 22)
    cw, x0, y0 = 230, 230, 330
    for i, (dn, num, note) in enumerate(days[:upto]):
        q = ease_out(prog(t, 0.15 + i * 0.22, 0.45))
        x = x0 + i * (cw + 14)
        hot = i >= 3
        col = RED if i in (3, 5) else (AMBER if i == 4 else GREY)
        _box(ctx, x, y0, cw, 300, col if hot else GREY, a * q, fill=0.08 if hot else 0.04, lw=2)
        _label(ctx, dn, x + 24, y0 + 50, a * q, col if hot else GREY, 22)
        text(ctx, num, x + 24, y0 + 170, INK if hot else GREY, a * q, face=MONO, size=96)
        if note:
            _label(ctx, note, x + 24, y0 + 250, a * q, col if hot else GREY, 15, maxw=cw - 40)
        if not hot:
            _label(ctx, "CLOSED", x + 24, y0 + 280, a * q * 0.7, GREY, 15)
    _src(ctx, source, a)


def alarm_log(ctx, t, d, source=None):
    a = fade_io(t, d)
    rows = [("06:00", "Fire alarm from the bank", RED), ("06:15", "Police + 20 firefighters arrive", INK),
            ("THEN", "No smoke · no smell · no damage", GREY), ("—", "Vault behind a locked roll shutter", GREY)]
    _label(ctx, "SATURDAY 27 DECEMBER 2025 · THE FIRST ALARM", 260, 230, a, GREY, 22)
    for i, (tm, what, col) in enumerate(rows):
        q = ease_out(prog(t, 0.2 + i * 0.45, 0.45))
        y = 330 + i * 110
        _label(ctx, tm, 260, y + 36, a * q, col if col is not GREY else AMBER, 30)
        text(ctx, what, 520, y + 40, col, a * q, face=HEAD, size=46, bold=i == 0)
    q = ease_out(prog(t, 2.2, 0.35))
    if q > 0:
        ctx.save()
        ctx.translate(1450, 740)
        ctx.rotate(-0.12)
        s = 0.9 + 0.1 * (1 - q)
        ctx.scale(s, s)
        _box(ctx, -250, -70, 500, 140, RED, a * q, fill=0.06, lw=6, r=10)
        text(ctx, "FALSE ALARM", 0, 22, RED, a * q, align="center", face=HEAD, size=64, bold=True)
        ctx.restore()
    _src(ctx, source, a)


# ---------------------------------------------------------------- the way in
def floor_plan(ctx, t, d, upto=5, v=0, source=None):
    """A schematic, not the real building: car park -> exit -> corridor -> archive -> wall -> vault."""
    a = fade_io(t, d)
    _tag(ctx, a)
    _label(ctx, "THE ROUTE · AS DESCRIBED BY INVESTIGATORS", 200, 200, a, GREY, 22)
    rooms = [("CAR PARK", 180, 330, 360, 420, GREY), ("CORRIDOR", 640, 520, 420, 120, GREY),
             ("ARCHIVE", 1160, 420, 260, 320, AMBER), ("VAULT", 1500, 330, 280, 500, RED)]
    for i, (name, x, y, w, h, col) in enumerate(rooms):
        q = ease_out(prog(t, 0.1 + i * 0.25, 0.4))
        _box(ctx, x, y, w, h, col, a * q * (1.0 if i < upto else 0.35), fill=0.05, lw=2, r=6)
        _label(ctx, name, x + 20, y + 40, a * q, col, 20)
    pts = [(360, 640), (540, 580), (850, 580), (1160, 580), (1290, 580), (1500, 580), (1640, 580)]
    steps = min(len(pts) - 1, upto + 1)
    u = ease_in_out(clamp((t - 0.6) / max(d - 1.4, 0.8)))
    seg = u * steps
    rgba(ctx, AMBER, a)
    ctx.set_line_width(5)
    ctx.set_dash([14, 10])
    ctx.move_to(*pts[0])
    for k in range(1, steps + 1):
        f = clamp(seg - (k - 1))
        if f <= 0:
            break
        x0, y0 = pts[k - 1]
        x1, y1 = pts[k]
        ctx.line_to(x0 + (x1 - x0) * f, y0 + (y1 - y0) * f)
    ctx.stroke()
    ctx.set_dash([])
    marks = [(540, 640, "EMERGENCY EXIT", 1), (1290, 740, "SILICONE IN THE LOCK", 3), (1500, 470, "DRILLED WALL", 4)]
    for x, y, lab, need in marks:
        if upto >= need:
            q = ease_out(prog(t, 0.8 + need * 0.3, 0.4))
            _dot(ctx, x, y, 10, AMBER if need < 4 else RED, a * q)
            _label(ctx, lab, x, y + (40 if y > 600 else -24), a * q, INK, 16, "center")
    _src(ctx, source, a)


def drill_hole(ctx, t, d, source=None):
    a = fade_io(t, d)
    cx, cy, r = W / 2 - 120, H / 2 + 20, 230
    rgba(ctx, DIM, a)
    ctx.rectangle(cx - 520, cy - 380, 1040, 760)
    ctx.fill()
    rnd = random.Random(16)
    for _ in range(260):
        x = cx + rnd.uniform(-510, 510)
        y = cy + rnd.uniform(-370, 370)
        _dot(ctx, x, y, rnd.uniform(1, 3), GREY, a * 0.15)
    u = ease_in_out(clamp((t - 0.3) / 2.4))
    rgba(ctx, AMBER, a)
    ctx.set_line_width(8)
    ctx.new_path()
    ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * u)
    ctx.stroke()
    if u >= 1:
        q = ease_out(prog(t, 2.8, 0.5))
        rgba(ctx, (0, 0, 0), a * q * 0.85)
        ctx.new_path()
        ctx.arc(cx, cy, r - 4, 0, 2 * math.pi)
        ctx.fill()
    ang = -math.pi / 2 + 2 * math.pi * u
    for k in range(14):
        sp = 40 + 120 * ((k * 0.37 + t * 1.7) % 1.0)
        th = ang + (k - 7) * 0.08
        _dot(ctx, cx + (r + sp) * math.cos(th), cy + (r + sp) * math.sin(th), 2.5, AMBER, a * (1 - u) * 0.6)
    yb = cy + r + 70
    _line(ctx, cx - r, yb, cx + r, yb, INK, a * 0.8, 2)
    _line(ctx, cx - r, yb - 14, cx - r, yb + 14, INK, a * 0.8, 2)
    _line(ctx, cx + r, yb - 14, cx + r, yb + 14, INK, a * 0.8, 2)
    _label(ctx, "≈ 40 CM", cx, yb + 40, a, INK, 24, "center")
    text(ctx, "THROUGH", cx + 560, cy - 40, GREY, a, face=HEAD, size=40)
    text(ctx, "CONCRETE", cx + 560, cy + 20, INK, a, face=HEAD, size=56, bold=True)
    _src(ctx, source, a)


# ---------------------------------------------------------------- inside the vault
def box_counter(ctx, t, d, source=None):
    a = fade_io(t, d)
    cols, rows = 50, 65
    total = 3250
    gw, gh = 760, 760
    x0, y0 = 220, (H - gh) / 2
    cw, ch = gw / cols, gh / rows
    u = ease_in_out(clamp((t - 0.3) / max(d - 1.0, 0.8)))
    n_open = int(3200 * u)
    order = random.Random(3).sample(range(total), total)
    opened = set(order[:n_open])
    for k in range(total):
        x = x0 + (k % cols) * cw
        y = y0 + (k // cols) * ch
        rgba(ctx, RED if k in opened else STEEL, a * (0.85 if k in opened else 0.35))
        ctx.rectangle(x + 0.5, y + 0.5, cw - 1.2, ch - 1.2)
        ctx.fill()
    text(ctx, f"{n_open:,}", 1180, H / 2 + 10, RED, a, face=MONO, size=170)
    _label(ctx, "BOXES BROKEN OPEN", 1190, H / 2 + 70, a, INK, 26)
    _label(ctx, "OF 3,250 IN THE VAULT", 1190, H / 2 + 112, a, GREY, 22)
    _src(ctx, source, a)


def box_clock(ctx, t, d, source=None):
    a = fade_io(t, d)
    cx, cy, R = 620, H / 2 + 20, 280
    rgba(ctx, INK, a * 0.85)
    ctx.set_line_width(4)
    ctx.new_path()
    ctx.arc(cx, cy, R, 0, 2 * math.pi)
    ctx.stroke()
    for k in range(12):
        th = k / 12 * 2 * math.pi
        _line(ctx, cx + (R - 30) * math.sin(th), cy - (R - 30) * math.cos(th),
              cx + (R - 8) * math.sin(th), cy - (R - 8) * math.cos(th), GREY, a, 4)
    m0, m1 = 10 * 60 + 45, 14 * 60 + 44
    u = ease_in_out(clamp((t - 0.4) / max(d - 1.2, 0.8)))
    m = m0 + (m1 - m0) * u
    a0 = (m0 % 720) / 720 * 2 * math.pi - math.pi / 2
    a1 = (m % 720) / 720 * 2 * math.pi - math.pi / 2
    rgba(ctx, RED, a * 0.25)
    ctx.move_to(cx, cy)
    ctx.arc(cx, cy, R - 40, a0, a1)
    ctx.close_path()
    ctx.fill()
    hh = (m % 720) / 720 * 2 * math.pi
    mm = (m % 60) / 60 * 2 * math.pi
    _line(ctx, cx, cy, cx + 150 * math.sin(hh), cy - 150 * math.cos(hh), INK, a, 10)
    _line(ctx, cx, cy, cx + 230 * math.sin(mm), cy - 230 * math.cos(mm), AMBER, a, 6)
    _dot(ctx, cx, cy, 12, INK, a)
    hhh, mmm = int(m) // 60, int(m) % 60
    text(ctx, f"{hhh:02d}:{mmm:02d}", 1080, H / 2 - 20, INK, a, face=MONO, size=150)
    _label(ctx, "FIRST BOX 10:45 · LAST RECORDED 14:44", 1090, H / 2 + 50, a, GREY, 24)
    _label(ctx, "PER THE BANK'S SYSTEM · SATURDAY 27 DECEMBER", 1090, H / 2 + 92, a, GREY, 20)
    _src(ctx, source, a)


def left_behind(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "WHAT STAYED · WHAT WENT", W / 2, 220, a, GREY, 22, "center")
    left = [("Rolex watches", "serial numbers can be traced"), ("Silver bars", "too heavy"), ("Cash bundles", "some left on the floor")]
    went = [("Cash", "hard to follow"), ("Gold", "can be melted"), ("Jewellery", "")]
    _label(ctx, "LEFT IN THE VAULT", 300, 330, a, STEEL, 24)
    _label(ctx, "TAKEN", 1150, 330, a, RED, 24)
    for i, (what, why) in enumerate(left):
        q = ease_out(prog(t, 0.3 + i * 0.35, 0.4))
        y = 420 + i * 140
        text(ctx, what, 300, y, INK, a * q, face=HEAD, size=50, bold=True)
        _label(ctx, why, 300, y + 44, a * q, GREY, 20)
    for i, (what, why) in enumerate(went):
        q = ease_out(prog(t, 1.4 + i * 0.35, 0.4))
        y = 420 + i * 140
        text(ctx, what, 1150, y, RED, a * q, face=HEAD, size=50, bold=True)
        if why:
            _label(ctx, why, 1150, y + 44, a * q, GREY, 20)
    _line(ctx, W / 2 + 40, 360, W / 2 + 40, 820, DIM, a, 3)
    _src(ctx, source, a)


# ---------------------------------------------------------------- the hunt
def estimates(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE LOSS · POLICE ESTIMATES · MILLIONS OF EUROS", 220, 230, a, GREY, 22)
    x0, x1 = 300, 1400
    sc = (x1 - x0) / 170
    y = 520
    _line(ctx, x0, y + 120, x1, y + 120, GREY, a * 0.6, 2)
    for v in (0, 50, 100, 150):
        _line(ctx, x0 + v * sc, y + 110, x0 + v * sc, y + 130, GREY, a * 0.6, 2)
        _label(ctx, str(v), x0 + v * sc, y + 165, a, GREY, 20, "center")
    q = ease_out(prog(t, 0.3, 0.7))
    rgba(ctx, STEEL, a * 0.6)
    ctx.rectangle(x0 + 10 * sc, y - 80, 80 * sc * q, 70)
    ctx.fill()
    _label(ctx, "JAN 2026 · 10 TO 90", x0 + 10 * sc, y - 100, a * q, STEEL, 22)
    q2 = ease_out(prog(t, 1.4, 0.9))
    rgba(ctx, RED, a * 0.85)
    ctx.rectangle(x0, y + 10, 150 * sc * q2, 70)
    ctx.fill()
    _label(ctx, "DEC 2026 · MORE THAN 150", x0 + 150 * sc * q2 + 20, y + 55, a * q2, RED, 24)
    _src(ctx, source, a)


def evidence_board(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE INVESTIGATION · ONE YEAR IN", W / 2, 240, a, GREY, 22, "center")
    cells = [("~300", "OFFICERS AT THE PEAK"), ("~300", "USABLE TRACES"), ("~50,000", "ITEMS CATALOGUED"), ("0", "ARRESTS")]
    for i, (n, lab) in enumerate(cells):
        q = ease_out(prog(t, 0.2 + i * 0.35, 0.45))
        x = 220 + (i % 2) * 760
        y = 330 + (i // 2) * 300
        col = RED if i == 3 else AMBER
        _box(ctx, x, y, 700, 240, col, a * q, fill=0.05, lw=2)
        text(ctx, n, x + 40, y + 150, col, a * q, face=MONO, size=110)
        _label(ctx, lab, x + 40, y + 205, a * q, INK, 22)
    _src(ctx, source, a)


def audi_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    cx, cy = W / 2 - 160, H / 2 + 80
    q = ease_out(prog(t, 0.1, 0.8))
    rgba(ctx, INK, a * 0.85 * q)
    ctx.set_line_width(5)
    ctx.move_to(cx - 480, cy + 60)
    ctx.line_to(cx - 470, cy - 30)
    ctx.line_to(cx - 260, cy - 60)
    ctx.line_to(cx - 120, cy - 150)
    ctx.line_to(cx + 300, cy - 150)
    ctx.line_to(cx + 440, cy - 50)
    ctx.line_to(cx + 500, cy - 30)
    ctx.line_to(cx + 500, cy + 60)
    ctx.close_path()
    ctx.stroke()
    for wx in (cx - 280, cx + 300):
        _dot(ctx, wx, cy + 60, 78, BG, a)
        rgba(ctx, INK, a * q)
        ctx.new_path()
        ctx.arc(wx, cy + 60, 78, 0, 2 * math.pi)
        ctx.stroke()
        for k in range(5):
            th = k / 5 * 2 * math.pi + t * 0.6
            _line(ctx, wx, cy + 60, wx + 60 * math.cos(th), cy + 60 + 60 * math.sin(th), AMBER, a * q, 4)
    _line(ctx, cx - 60, cy - 140, cx + 40, cy - 20, RED, a * q, 7)
    callouts = [(cx + 300, cy - 40, 1450, 330, "SPORT RIMS"), (cx, cy - 80, 1450, 430, "RED SEAT BELTS"),
                (cx + 500, cy + 20, 1450, 530, "FAKE PLATES")]
    for i, (px, py, lx, ly, lab) in enumerate(callouts):
        qq = ease_out(prog(t, 0.9 + i * 0.4, 0.4))
        _dot(ctx, px, py, 9, AMBER, a * qq)
        _line(ctx, px, py, lx - 20, ly - 10, AMBER, a * qq * 0.7, 2)
        _label(ctx, lab, lx, ly, a * qq, INK, 26)
    _label(ctx, "BLACK AUDI RS 6 · BUILT TO ORDER", 220, 220, a, GREY, 22)
    _src(ctx, source, a)


# ---------------------------------------------------------------- who pays
def insurance_gap(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "PER BOX · EUROS", 220, 230, a, GREY, 22)
    rows = [("STANDARD INSURANCE", 10300, AMBER), ("ONE CLAIM IN COURT", 49000, INK), ("ANOTHER CLAIM", 400000, RED)]
    x0, maxw = 620, 860
    for i, (lab, v, col) in enumerate(rows):
        q = ease_out(prog(t, 0.3 + i * 0.5, 0.7))
        y = 330 + i * 170
        _label(ctx, lab, 220, y + 52, a * q, GREY, 20)
        w = maxw * v / 400000 * q
        rgba(ctx, col, a * 0.85)
        ctx.rectangle(x0, y, max(w, 6), 80)
        ctx.fill()
        text(ctx, f"€{int(v * q):,}", x0 + max(w, 6) + 24, y + 58, col, a * q, face=MONO, size=44)
    _src(ctx, source, a)


def report_check(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE VdS REPORT · 83 PAGES · AS REPORTED BY DER SPIEGEL", 220, 210, a, GREY, 22)
    rows = ["Separate electronic intrusion alarm in the vault", "Monitoring of the vault's outer walls",
            "Vibration sensors on walls, ceiling, floor, door", "Surveillance updated since January 1998"]
    for i, r in enumerate(rows):
        q = ease_out(prog(t, 0.3 + i * 0.45, 0.4))
        y = 320 + i * 140
        _box(ctx, 220, y, 64, 64, GREY, a * q, fill=0.0, lw=3, r=6)
        if q > 0.6:
            _cross(ctx, 252, y + 32, 20, RED, a * clamp((q - 0.6) / 0.4))
        text(ctx, r, 330, y + 46, INK, a * q, face=HEAD, size=40)
    _label(ctx, "THE BANK REJECTS THE CRITICISM AND SAYS IT HAS NOT SEEN THE REPORT", 220, 900,
           a * ease_out(prog(t, 2.2, 0.5)), AMBER, 20)
    _src(ctx, source, a)


def court_board(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "REGIONAL COURT ESSEN · CLAIMS AGAINST THE BANK", 220, 230, a, GREY, 22)
    q = ease_out(prog(t, 0.2, 0.6))
    for k in range(33):
        x = 240 + (k % 11) * 70
        y = 330 + (k // 11) * 110
        _box(ctx, x, y, 50, 80, INK, a * clamp(q * 33 - k), fill=0.15, lw=2, r=4)
    q2 = ease_out(prog(t, 1.2, 0.6))
    for k in range(100):
        x = 1060 + (k % 14) * 46
        y = 330 + (k // 14) * 62
        rgba(ctx, GREY, a * 0.45 * clamp(q2 * 100 - k))
        ctx.rectangle(x, y, 32, 48)
        ctx.stroke()
    _label(ctx, "33 PENDING", 240, 720, a * q, INK, 26)
    _label(ctx, "UP TO 100 MORE ANNOUNCED", 1060, 880, a * q2, GREY, 22)
    text(ctx, "PAUSED FOR A COURT EXPERT", 240, 860, AMBER, a * ease_out(prog(t, 2.0, 0.5)), face=HEAD, size=44,
         bold=True)
    _src(ctx, source, a)


# ---------------------------------------------------------------- ending
def shutter_finale(ctx, t, d, line="An alarm that rang. A shutter nobody opened.", source=None):
    a = fade_io(t, d, 0.3, 0.8)
    cx, top, sw, sh = W / 2, 200, 760, 520
    blink = 0.5 + 0.5 * math.sin(t * 5.0)
    g = cairo.RadialGradient(cx, 140, 10, cx, 140, 380)
    g.add_color_stop_rgba(0, RED[0], RED[1], RED[2], 0.30 * a * blink)
    g.add_color_stop_rgba(1, RED[0], RED[1], RED[2], 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    _dot(ctx, cx, 140, 18, RED, a * (0.4 + 0.6 * blink))
    rgba(ctx, (0.13, 0.14, 0.16), a)
    ctx.rectangle(cx - sw / 2 - 20, top, sw + 40, sh + 20)
    ctx.fill()
    u = ease_in_out(clamp((t - 0.6) / 2.6))
    hh = sh * u
    rgba(ctx, (0.05, 0.05, 0.06), a)
    ctx.rectangle(cx - sw / 2, top + 10, sw, sh)
    ctx.fill()
    for k in range(int(hh / 26) + 1):
        y = top + 10 + k * 26
        if y > top + 10 + hh:
            break
        rgba(ctx, STEEL, a * 0.55)
        ctx.rectangle(cx - sw / 2, y, sw, 22)
        ctx.fill()
    if u < 1:
        g2 = cairo.LinearGradient(0, top + 10 + hh, 0, top + 10 + sh)
        g2.add_color_stop_rgba(0, AMBER[0], AMBER[1], AMBER[2], 0.12 * a)
        g2.add_color_stop_rgba(1, AMBER[0], AMBER[1], AMBER[2], 0.0)
        ctx.set_source(g2)
        ctx.rectangle(cx - sw / 2, top + 10 + hh, sw, sh - hh)
        ctx.fill()
    p = ease_out(prog(t, 1.0, 0.8))
    text(ctx, line, W / 2, 860, INK, a * p, align="center", face=HEAD, size=58, bold=True)
    _src(ctx, source, a)
