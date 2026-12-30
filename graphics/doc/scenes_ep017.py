"""Scene templates for ep. 017 (the Bank of Maharashtra cyber heist, 14-17 December 2026).
Thomas is voice only. The episode's symbol: one text message, and a door with two keys.
Everything drawn here is ILLUSTRATIVE unless a source tag says where the number comes from.

title_ep         the episode title
sms_alert        a phone: the 4,50,000-rupee debit alert (17 Dec)
headline_numbers 92.54 crore ~ $10M · 1,113 transfers · 57 banks · 4 days
two_keys         maker + checker + one-time password; v=1: one identity holds both keys (police allege)
four_days        Mon 14 -> Thu 17 transfers, Fri 18 police, Sat 19 exchange filing
transfer_fan     a counter to 1,113 while lines fan out to 57 bank ticks
accounts_hit     roads fund ~86.14 crore, BCCI 3.92 crore; v=1: REFUNDED BY THE BANK
user_card        the unexplained user ID "TMPOS" (reported); role MAKER + CHECKER
filing_card      the 19 Dec exchange filing + the share fall
money_split      92.54 crore: cash ~51 (cheques ~45, ATMs ~6), frozen ~21, the rest still traced
state_chips      cash withdrawn in 13 states (five named)
mule_chain       owner -> commission -> middleman -> account used to move money
frozen_accounts  71,390 accounts flagged: 35,045 frozen or under lien, 36,345 on hold
warning_line     9 Oct advisory · 4 Nov "Crafty Falcon" · 19 Nov meeting · 4 Dec RBI · 14 Dec attack
ip_card          an address is where a connection comes from, not who is behind it
cosmos_compare   Cosmos Bank 2018 vs Bank of Maharashtra 2026
arrests_board    27 Dec couple · 28 Dec two from Barmer · 4 arrested · the intruders: nobody named
status_board     status as of 30 December 2026
sms_finale       the phone again, one sentence stays
"""
import math
import cairo

from engine import (W, H, AMBER, INK, GREY, DIM, RED, BG, MONO, HEAD, SERIF,
                    clamp, ease_out, ease_in_out, prog, fade_io, rgba, text, rrect)
from scenes_ep013 import _label, _src

TAG = "ILLUSTRATIVE"
TEAL = (0x4F / 255, 0xB8 / 255, 0xB0 / 255)
ICE = (0xA8 / 255, 0xD8 / 255, 0xEE / 255)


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


def _stamp(ctx, s, x, y, col, a, q, size=60, rot=-0.10):
    if q <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    k = 0.9 + 0.1 * (1 - q)
    ctx.scale(k, k)
    w = len(s) * size * 0.62 + 80
    _box(ctx, -w / 2, -size * 1.05, w, size * 1.6, col, a * q, fill=0.06, lw=6, r=10)
    text(ctx, s, 0, size * 0.32, col, a * q, align="center", face=HEAD, size=size, bold=True)
    ctx.restore()


def _phone(ctx, x, y, w, h, a, glow=0.0):
    if glow > 0:
        g = cairo.RadialGradient(x + w / 2, y + h / 2, 40, x + w / 2, y + h / 2, w * 1.3)
        g.add_color_stop_rgba(0, AMBER[0], AMBER[1], AMBER[2], 0.10 * glow * a)
        g.add_color_stop_rgba(1, AMBER[0], AMBER[1], AMBER[2], 0)
        ctx.set_source(g)
        ctx.rectangle(0, 0, W, H)
        ctx.fill()
    rgba(ctx, (0.06, 0.07, 0.09), a)
    rrect(ctx, x, y, w, h, 46)
    ctx.fill()
    rgba(ctx, GREY, a * 0.6)
    ctx.set_line_width(3)
    rrect(ctx, x, y, w, h, 46)
    ctx.stroke()
    rgba(ctx, (0.10, 0.12, 0.15), a)
    rrect(ctx, x + 18, y + 18, w - 36, h - 36, 32)
    ctx.fill()


def _sms(ctx, x, y, w, a, q, lines, head="BANK ALERT", when="17 DEC · 11:42"):
    if q <= 0:
        return
    dy = 30 * (1 - q)
    _box(ctx, x, y + dy, w, 60 + 52 * len(lines), INK, a * q, fill=0.10, lw=1.5, r=22)
    _label(ctx, head, x + 26, y + 40 + dy, a * q, AMBER, 17)
    _label(ctx, when, x + w - 26, y + 40 + dy, a * q, GREY, 15, "right")
    for i, s in enumerate(lines):
        text(ctx, s, x + 26, y + 92 + i * 50 + dy, INK, a * q, face=HEAD, size=30, bold=i == 0)


# ---------------------------------------------------------------- title
def title_ep(ctx, t, d):
    a = fade_io(t, d, 0.3, 0.4)
    q = ease_out(prog(t, 0.1, 0.8))
    _label(ctx, "SIPHON FILES", W / 2, 320, a * q, AMBER, 28, "center")
    rgba(ctx, AMBER, a * q)
    ctx.rectangle(W / 2 - 300 * q, 360, 600 * q, 2)
    ctx.fill()
    text(ctx, "THE BANK OF MAHARASHTRA", W / 2, 510, INK, a * q, align="center", face=HEAD, size=86, bold=True)
    text(ctx, "CYBER HEIST", W / 2, 640, INK, a * ease_out(prog(t, 0.4, 0.8)), align="center", face=HEAD,
         size=128, bold=True)
    _label(ctx, "PUNE · 14-17 DECEMBER 2026 · WHERE DID THE MONEY GO?", W / 2, 740,
           a * ease_out(prog(t, 0.8, 0.6)), GREY, 24, "center")


# ---------------------------------------------------------------- cold open
def sms_alert(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    pw, ph = 520, 900
    x, y = W / 2 - pw / 2, H / 2 - ph / 2 + 20
    q = ease_out(prog(t, 0.6, 0.5))
    pulse = 0.5 + 0.5 * math.sin(t * 4.0) if q > 0.9 else q
    _phone(ctx, x, y, pw, ph, a, glow=pulse)
    text(ctx, "11:42", W / 2, y + 170, INK, a * 0.8, align="center", face=HEAD, size=96, bold=False)
    _label(ctx, "THURSDAY 17 DECEMBER", W / 2, y + 220, a * 0.7, GREY, 16, "center")
    _sms(ctx, x + 40, y + 300, pw - 80, a, q, ["Rs 4,50,000 debited", "from your account.", "Not you? Call us."])
    _src(ctx, source, a)


def headline_numbers(ctx, t, d, source=None):
    a = fade_io(t, d)
    items = [("₹92.54 CRORE", "ABOUT $10 MILLION", RED), ("1,113", "TRANSFERS", INK),
             ("57", "BANKS ON THE OTHER END", INK), ("4", "DAYS", AMBER)]
    for i, (big, small, col) in enumerate(items):
        q = ease_out(prog(t, 0.15 + i * 0.5, 0.45))
        x = 220 + (i % 2) * 800
        y = 360 + (i // 2) * 330
        text(ctx, big, x, y + 30 * (1 - q), col, a * q, face=MONO, size=104 if i else 96, bold=True)
        _label(ctx, small, x + 4, y + 70, a * q, GREY, 22)
    _src(ctx, source, a)


# ---------------------------------------------------------------- act 1: two keys
def two_keys(ctx, t, d, v=0, source=None):
    a = fade_io(t, d)
    _label(ctx, "MAHA PAY · BULK PAYMENTS FOR COMPANIES" if v == 0 else "WHAT POLICE ALLEGE CHANGED", 220, 220, a,
           GREY, 22)
    cols = [("MAKER", "prepares the payment", 300), ("CHECKER", "approves it", 820), ("ONE-TIME PASSWORD", "on the customer's phone", 1340)]
    for i, (name, what, x) in enumerate(cols):
        q = ease_out(prog(t, 0.15 + i * 0.45, 0.45))
        col = AMBER if v == 0 else (RED if i < 2 else RED)
        _box(ctx, x, 340, 420, 300, col, a * q, fill=0.06, lw=2.5)
        text(ctx, name, x + 30, 420, INK, a * q, face=HEAD, size=44 if i < 2 else 34, bold=True)
        _label(ctx, what.upper(), x + 30, 470, a * q, GREY, 17)
        # key glyph
        kx, ky = x + 70, 560
        rgba(ctx, col, a * q)
        ctx.set_line_width(6)
        ctx.new_path()
        ctx.arc(kx, ky, 26, 0, 2 * math.pi)
        ctx.stroke()
        _line(ctx, kx + 26, ky, kx + 170, ky, col, a * q, 6)
        _line(ctx, kx + 140, ky, kx + 140, ky + 26, col, a * q, 6)
        _line(ctx, kx + 115, ky, kx + 115, ky + 20, col, a * q, 6)
    if v == 0:
        q = ease_out(prog(t, 1.8, 0.5))
        text(ctx, "Two different people. Plus a code.", W / 2, 820, INK, a * q, align="center", face=HEAD, size=54)
    else:
        q = ease_out(prog(t, 1.6, 0.6))
        rgba(ctx, RED, a * q * 0.9)
        ctx.set_line_width(5)
        ctx.set_dash([16, 10])
        rrect(ctx, 280, 320, 980, 340, 18)
        ctx.stroke()
        ctx.set_dash([])
        _label(ctx, "ONE IDENTITY", 770, 720, a * q, RED, 26, "center")
        q2 = ease_out(prog(t, 2.2, 0.4))
        _line(ctx, 1340, 340, 1760, 640, RED, a * q2, 7)
        _line(ctx, 1340, 640, 1760, 340, RED, a * q2, 7)
        _label(ctx, "STEP TAMPERED WITH", 1550, 720, a * q2, RED, 22, "center")
        _label(ctx, "POLICE ALLEGE · METHOD STILL UNDER INVESTIGATION", W / 2, 860, a * q2, GREY, 18, "center")
    _src(ctx, source, a)


# ---------------------------------------------------------------- act 2: four days
def four_days(ctx, t, d, upto=6, v=0, source=None):
    a = fade_io(t, d)
    days = [("MON", "14", "TRANSFERS", RED), ("TUE", "15", "TRANSFERS", RED), ("WED", "16", "TRANSFERS", RED),
            ("THU", "17", "SMS ALERT", AMBER), ("FRI", "18", "POLICE", INK), ("SAT", "19", "EXCHANGE FILING", INK)]
    _label(ctx, "DECEMBER 2026", 220, 230, a, GREY, 22)
    cw, x0, y0 = 232, 220, 320
    for i, (dn, num, note, col) in enumerate(days[:upto]):
        q = ease_out(prog(t, 0.15 + i * 0.25, 0.45))
        x = x0 + i * (cw + 14)
        _box(ctx, x, y0, cw, 300, col, a * q, fill=0.07, lw=2)
        _label(ctx, dn, x + 24, y0 + 50, a * q, col, 22)
        text(ctx, num, x + 24, y0 + 170, INK, a * q, face=MONO, size=96)
        _label(ctx, note, x + 24, y0 + 255, a * q, col, 15, maxw=cw - 40)
    q = ease_out(prog(t, 0.2, 1.4))
    if upto >= 4:
        rgba(ctx, RED, a * 0.9)
        ctx.rectangle(x0, y0 + 330, (cw * 3.5 + 14 * 3) * q, 8)
        ctx.fill()
        _label(ctx, "MONEY LEAVING", x0, y0 + 380, a * q, RED, 18)
    _src(ctx, source, a)


def transfer_fan(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    sx, sy = 420, H / 2 + 30
    n = 57
    top, bot, xr = 190, 890, 1640
    u = ease_in_out(clamp((t - 0.3) / max(d - 1.0, 0.8)))
    shown = int(u * n)
    for k in range(n):
        y = top + (bot - top) * k / (n - 1)
        on = k < shown
        rgba(ctx, RED if on else GREY, a * (0.55 if on else 0.12))
        ctx.set_line_width(1.6)
        ctx.move_to(sx, sy)
        ctx.curve_to(900, sy, 1200, y, xr, y)
        ctx.stroke()
        rgba(ctx, INK, a * (0.8 if on else 0.2))
        ctx.rectangle(xr + 10, y - 3, 34, 6)
        ctx.fill()
    _dot(ctx, sx, sy, 20, AMBER, a)
    _label(ctx, "BANK OF MAHARASHTRA", sx, sy - 50, a, AMBER, 18, "center")
    cnt = int(1113 * u)
    text(ctx, f"{cnt:,}", 200, 300, INK, a, face=MONO, size=110, bold=True)
    _label(ctx, "TRANSFERS", 206, 350, a, GREY, 20)
    _label(ctx, f"{shown} / 57 BANKS", xr + 50, 160, a, GREY, 18, "right")
    _src(ctx, source, a)


def accounts_hit(ctx, t, d, v=0, source=None):
    a = fade_io(t, d)
    _label(ctx, "ACCOUNTS DRAINED · RUPEES" if v == 0 else "AFTER THE ATTACK", 220, 230, a, GREY, 22)
    rows = [("STATE RURAL ROADS FUND", 86.14, "₹86.14 CRORE"), ("BCCI · INDIA'S CRICKET BOARD", 3.92, "₹3.92 CRORE")]
    for i, (name, val, lab) in enumerate(rows):
        q = ease_out(prog(t, 0.2 + i * 0.6, 0.8))
        y = 380 + i * 230
        text(ctx, name, 220, y, INK, a * q, face=HEAD, size=40)
        w = max(14, 1300 * val / 86.14 * q)
        rgba(ctx, RED if v == 0 else TEAL, a * 0.85)
        ctx.rectangle(220, y + 30, w, 64)
        ctx.fill()
        _label(ctx, lab, 220 + w + 24, y + 76, a * q, RED if v == 0 else TEAL, 24)
    if v == 1:
        _stamp(ctx, "REFUNDED BY THE BANK", W / 2 + 120, 860, TEAL, a, ease_out(prog(t, 1.4, 0.35)), size=54)
    _src(ctx, source, a)


def user_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    q = ease_out(prog(t, 0.2, 0.6))
    x, y, w, h = W / 2 - 520, 300, 1040, 420
    _box(ctx, x, y + 40 * (1 - q), w, h, INK, a * q, fill=0.05, lw=2)
    _label(ctx, "USER ID", x + 50, y + 100, a * q, GREY, 20)
    text(ctx, "TMPOS", x + 50, y + 230, INK, a * q, face=MONO, size=150, bold=True)
    q2 = ease_out(prog(t, 1.2, 0.5))
    _label(ctx, "ROLE", x + 50, y + 320, a * q2, GREY, 20)
    text(ctx, "MAKER + CHECKER", x + 50, y + 380, RED, a * q2, face=HEAD, size=54, bold=True)
    _label(ctx, "FOUND BY INVESTIGATORS · REPORTED IN THE INDIAN PRESS", W / 2, 820, a * q2, GREY, 18, "center")
    _src(ctx, source, a)


# ---------------------------------------------------------------- act 3: the alert
def filing_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    q = ease_out(prog(t, 0.2, 0.6))
    _label(ctx, "STOCK EXCHANGE FILING · 19 DECEMBER 2026", 260, 250, a * q, GREY, 22)
    rgba(ctx, AMBER, a * q)
    ctx.rectangle(260, 300, 6, 230)
    ctx.fill()
    text(ctx, "“Impact ... not expected", 300, 380, INK, a * q, face=SERIF, size=64, bold=False, italic=True)
    text(ctx, "to be material.”", 300, 470, INK, a * q, face=SERIF, size=64, bold=False, italic=True)
    q2 = ease_out(prog(t, 1.4, 0.6))
    text(ctx, "−6%", 260, 760, RED, a * q2, face=MONO, size=140, bold=True)
    _label(ctx, "SHARE PRICE · NEXT TRADING DAY · ABOUT", 270, 820, a * q2, GREY, 20)
    # little falling line
    rgba(ctx, RED, a * q2)
    ctx.set_line_width(5)
    xs = [900, 1050, 1150, 1260, 1400, 1520, 1660]
    ys = [640, 650, 645, 700, 760, 745, 800]
    ctx.move_to(xs[0], ys[0])
    for k in range(1, len(xs)):
        f = clamp(q2 * len(xs) - k)
        ctx.line_to(xs[k - 1] + (xs[k] - xs[k - 1]) * f, ys[k - 1] + (ys[k] - ys[k - 1]) * f)
        if f < 1:
            break
    ctx.stroke()
    _src(ctx, source, a)


# ---------------------------------------------------------------- act 4: where it went
def money_split(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "₹92.54 CRORE · WHERE IT IS NOW · APPROXIMATE", 220, 230, a, GREY, 22)
    total = 92.54
    parts = [("CASH · CHEQUES & SLIPS", 45.0, RED), ("CASH · ATMs", 6.0, (0.75, 0.30, 0.28)),
             ("FROZEN", 21.0, ICE), ("STILL BEING TRACED", total - 72.0, GREY)]
    x0, y0, wt, hb = 220, 380, 1480, 120
    x = x0
    for i, (lab, val, col) in enumerate(parts):
        q = ease_out(prog(t, 0.2 + i * 0.5, 0.5))
        w = wt * val / total
        rgba(ctx, col, a * (0.85 if col is not GREY else 0.35))
        ctx.rectangle(x, y0, w * q, hb)
        ctx.fill()
        _label(ctx, lab, x + 6, y0 + hb + 50 + (i % 2) * 44, a * q, col, 17)
        _label(ctx, f"~{val:.0f}" if i < 3 else f"~{int(val)}", x + 6, y0 - 20, a * q, INK, 20)
        x += w
    q = ease_out(prog(t, 2.4, 0.5))
    text(ctx, "More than half, out in cash.", W / 2, 820, INK, a * q, align="center", face=HEAD, size=54)
    _src(ctx, source, a)


def state_chips(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "CASH WITHDRAWN · ABOUT ₹51 CRORE · 13 STATES", 220, 230, a, GREY, 22)
    names = ["MAHARASHTRA", "KERALA", "KARNATAKA", "DELHI", "GUJARAT", "+ 8 MORE"]
    for i, s in enumerate(names):
        q = ease_out(prog(t, 0.2 + i * 0.3, 0.4))
        x = 220 + (i % 3) * 520
        y = 340 + (i // 3) * 220
        col = GREY if i == 5 else AMBER
        _box(ctx, x, y, 460, 150, col, a * q, fill=0.07, lw=2)
        text(ctx, s, x + 34, y + 95, INK if i < 5 else GREY, a * q, face=HEAD, size=46 if i < 5 else 40, bold=True)
    _src(ctx, source, a)


def mule_chain(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    _label(ctx, "A MULE ACCOUNT · HOW POLICE DESCRIBE IT", 220, 230, a, GREY, 22)
    nodes = [("ACCOUNT OWNER", "real name, real bank", 220), ("COMMISSION", "paid to rent it", 700), ("MIDDLEMAN", "collects accounts", 1180)]
    for i, (n, s, x) in enumerate(nodes):
        q = ease_out(prog(t, 0.2 + i * 0.5, 0.45))
        _box(ctx, x, 380, 400, 220, AMBER if i != 1 else INK, a * q, fill=0.06, lw=2)
        text(ctx, n, x + 30, 470, INK, a * q, face=HEAD, size=36, bold=True)
        _label(ctx, s.upper(), x + 30, 530, a * q, GREY, 16)
        if i:
            _line(ctx, x - 70, 490, x - 10, 490, AMBER, a * q, 4)
            _line(ctx, x - 26, 476, x - 10, 490, AMBER, a * q, 4)
            _line(ctx, x - 26, 504, x - 10, 490, AMBER, a * q, 4)
    q = ease_out(prog(t, 1.8, 0.5))
    text(ctx, "Someone else moves the money through it.", W / 2, 800, RED, a * q, align="center", face=HEAD, size=50)
    _src(ctx, source, a)


def frozen_accounts(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "ACCOUNTS FLAGGED BY INVESTIGATORS", 220, 230, a, GREY, 22)
    u = ease_out(prog(t, 0.2, 1.6))
    text(ctx, f"{int(71390 * u):,}", 220, 420, INK, a, face=MONO, size=150, bold=True)
    rows = [("FROZEN OR UNDER LIEN", 35045, ICE), ("ON HOLD", 36345, AMBER)]
    for i, (lab, val, col) in enumerate(rows):
        q = ease_out(prog(t, 1.2 + i * 0.5, 0.6))
        y = 560 + i * 150
        rgba(ctx, col, a * 0.8)
        ctx.rectangle(220, y, 1400 * val / 71390 * 2 * q * 0.5, 54)
        ctx.fill()
        _label(ctx, f"{val:,} · {lab}", 220, y + 100, a * q, col, 22)
    _src(ctx, source, a)


# ---------------------------------------------------------------- act 5: the warning
def warning_line(ctx, t, d, upto=5, v=0, source=None):
    a = fade_io(t, d)
    ev = [("9 OCT", "CERT-IN ADVISORY", "payment API credentials stolen", GREY),
          ("4 NOV", "CERT-IN ADVISORY", "a group it calls \"Crafty Falcon\"", GREY),
          ("19 NOV", "SECURITY MEETING", "suspicious IP list given to banks", AMBER),
          ("4 DEC", "RBI GOVERNOR", "warns of cyber threats", GREY),
          ("14 DEC", "THE ATTACK BEGINS", "Bank of Maharashtra", RED)]
    _label(ctx, "BEFORE THE ATTACK · 2026", 200, 230, a, GREY, 22)
    x0, x1, y = 260, 1680, 520
    q0 = ease_out(prog(t, 0.1, 0.8))
    rgba(ctx, GREY, a * 0.5)
    ctx.rectangle(x0, y - 2, (x1 - x0) * q0, 4)
    ctx.fill()
    for i, (dt, what, sub, col) in enumerate(ev[:upto]):
        q = ease_out(prog(t, 0.3 + i * 0.35, 0.4))
        x = x0 + (x1 - x0) * i / (len(ev) - 1)
        _dot(ctx, x, y, 14, col if col is not GREY else INK, a * q)
        up = i % 2 == 0
        _label(ctx, dt, x, y - 60 if up else y + 70, a * q, col if col is not GREY else INK, 26, "center")
        _label(ctx, what, x, y - 110 if up else y + 120, a * q, INK, 16, "center")
        _label(ctx, sub.upper(), x, y - 150 if up else y + 160, a * q, GREY, 15, "center", maxw=340)
    _src(ctx, source, a)


def ip_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    rows = [("1xx.xx.xx.xx", "HONG KONG"), ("2xx.xxx.xx.xx", "CHINA"), ("1xx.xxx.xxx.xx", "HONG KONG")]
    _label(ctx, "SOME ADDRESSES USED IN THE ATTACK · AS REPORTED", 260, 240, a, GREY, 22)
    for i, (ip, place) in enumerate(rows):
        q = ease_out(prog(t, 0.2 + i * 0.3, 0.4))
        y = 340 + i * 110
        text(ctx, ip, 260, y + 50, INK, a * q, face=MONO, size=56)
        _label(ctx, place, 1100, y + 40, a * q, AMBER, 24)
    q = ease_out(prog(t, 1.6, 0.5))
    text(ctx, "An address is not an identity.", W / 2, 820, RED, a * q, align="center", face=HEAD, size=58, bold=True)
    _label(ctx, "MASKED · NOBODY PUBLICLY IDENTIFIED AS THE ATTACKER", W / 2, 880, a * q, GREY, 17, "center")
    _src(ctx, source, a)


def cosmos_compare(ctx, t, d, source=None):
    a = fade_io(t, d)
    cols = [("AUGUST 2018", "COSMOS BANK · PUNE", "₹94.42 CRORE", "2 DAYS", "THE ATM SWITCH + SWIFT", GREY),
            ("DECEMBER 2026", "BANK OF MAHARASHTRA · PUNE", "₹92.54 CRORE", "4 DAYS", "THE PAYMENTS PORTAL", RED)]
    for i, (when, who, amt, dur, door, col) in enumerate(cols):
        q = ease_out(prog(t, 0.2 + i * 0.6, 0.5))
        x = 200 + i * 800
        _box(ctx, x, 260, 720, 560, col, a * q, fill=0.05, lw=2)
        _label(ctx, when, x + 40, 330, a * q, col if col is RED else INK, 22)
        _label(ctx, who, x + 40, 380, a * q, GREY, 17)
        text(ctx, amt, x + 40, 520, INK, a * q, face=MONO, size=78, bold=True)
        _label(ctx, dur, x + 40, 600, a * q, AMBER, 24)
        _label(ctx, "THE DOOR", x + 40, 690, a * q, GREY, 16)
        text(ctx, door, x + 40, 750, INK, a * q, face=HEAD, size=36, bold=True)
    _src(ctx, source, a)


# ---------------------------------------------------------------- act 6: the hunt
def arrests_board(ctx, t, d, upto=4, v=0, source=None):
    a = fade_io(t, d)
    rows = [("27 DEC", "A couple arrested in Pune", "alleged to have used ~₹1.30 crore", AMBER),
            ("28 DEC", "Two men from Barmer, Rajasthan", "accused of cash withdrawals", AMBER),
            ("TOTAL", "4 arrested", "all on the cash side", INK),
            ("INSIDE THE BANK", "Nobody named", "the intruders: unknown", RED)]
    _label(ctx, "THE HUNT · AS OF 30 DECEMBER 2026", 260, 220, a, GREY, 22)
    for i, (k, what, sub, col) in enumerate(rows[:upto]):
        q = ease_out(prog(t, 0.2 + i * 0.5, 0.45))
        y = 300 + i * 150
        _label(ctx, k, 260, y + 50, a * q, col, 24)
        text(ctx, what, 680, y + 50, INK if col is not RED else RED, a * q, face=HEAD, size=48, bold=True)
        _label(ctx, sub.upper(), 682, y + 96, a * q, GREY, 16)
    _src(ctx, source, a)


def status_board(ctx, t, d, source=None):
    a = fade_io(t, d)
    rows = [("OUT OF THE BANK", "₹92.54 crore · 1,113 transfers"), ("CUSTOMERS", "refunded by the bank"),
            ("CASH WITHDRAWN", "~₹51 crore · 13 states"), ("FROZEN", "~₹21 crore"), ("ARRESTS", "4 · cash side only"),
            ("THE INTRUDERS", "not named")]
    q0 = ease_out(prog(t, 0.1, 0.5))
    _box(ctx, 360, 170, 1200, 760, AMBER, a * q0, fill=0.04, lw=2)
    _label(ctx, "STATUS AS OF 30 DECEMBER 2026", W / 2, 245, a * q0, AMBER, 22, "center")
    for i, (k, v) in enumerate(rows):
        q = ease_out(prog(t, 0.3 + i * 0.25, 0.4))
        y = 340 + i * 95
        _label(ctx, k, 420, y, a * q, GREY, 20)
        text(ctx, v, 1500, y + 4, RED if i == 5 else INK, a * q, align="right", face=HEAD, size=38, bold=True)
    _src(ctx, source, a)


def sms_finale(ctx, t, d, line="One text message. One company that didn't ignore it.", source=None):
    a = fade_io(t, d, 0.3, 0.8)
    pw, ph = 380, 660
    x, y = W / 2 - pw / 2, 110
    q = ease_out(prog(t, 0.4, 0.6))
    _phone(ctx, x, y, pw, ph, a, glow=0.5 + 0.5 * math.sin(t * 3.0))
    _sms(ctx, x + 30, y + 220, pw - 60, a, q, ["Rs 4,50,000", "debited."], when="17 DEC")
    p = ease_out(prog(t, 1.2, 0.8))
    text(ctx, line, W / 2, 900, INK, a * p, align="center", face=HEAD, size=52, bold=True)
    _src(ctx, source, a)
