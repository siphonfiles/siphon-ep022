"""Scene templates for ep. 015 (the Binance hack of 29 October 2026, "where did the $6.3 billion go?").
Thomas is voice only. The episode's symbol is the fan-out: one point of light that splits into thousands of wallets.
Everything drawn here is ILLUSTRATIVE unless a source tag says where the number comes from.

title_ep        the episode title
intrusion_path  June -> September (the interview) -> 20 October (the AI tool) -> 29 October (the token)
xrp_ticker      233.46M XRP leaving in four minutes (20:05 -> 20:09 UTC)
four_hours      20:05 first outflow -> alarms -> 23:56 last transfer -> 00:10 delegation cleared
spare_key       the wallet's own signers vs the attacker's delegated contract; withdrawals OFF, delegation still ON
stable_split    $6.3B: more than half stablecoins
freeze_board    Tether / Circle / swapped before the freeze
frozen_meter    $2.85B of $6.34B frozen or intercepted
fanout          one wallet -> ~7,700 addresses, a transaction every three seconds
route_chain     ETH -> USDT -> BTC (THORChain) -> coinjoin
coinjoin        many inputs, one transaction, outputs nobody can match
scale_board     27,000+ wallets / 16+ blockchains / ~55 services / ~90,000 transactions
sells_bars      December ETH sales (8, 9, 15 Dec)
btc_pile        18,270 BTC in 19 addresses, unmoved, watched
year_bars       crypto stolen: 2025 vs 2026, Binance's share, North Korea's share
recovery_line   31 Oct 98% -> 1 Nov withdrawals -> 12 Nov covered -> 26 Nov last restriction lifted
where_now       where the money is, as of December 2026
laptop_finale   a laptop light that goes out; one sentence stays
"""
import math
import cairo
import random

from engine import (W, H, AMBER, INK, GREY, DIM, RED, BG, MONO, HEAD,
                    clamp, ease_out, ease_in_out, prog, fade_io, rgba, text, rrect)
from scenes_ep013 import _label, _src

TAG = "ILLUSTRATIVE"
ICE = (0x8C / 255, 0xC8 / 255, 0xF0 / 255)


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


def _arrow(ctx, x0, y0, x1, y1, col, a, q=1.0, lw=4, dash=None):
    x1 = x0 + (x1 - x0) * q
    y1 = y0 + (y1 - y0) * q
    rgba(ctx, col, a)
    ctx.set_line_width(lw)
    if dash:
        ctx.set_dash(dash)
    ctx.move_to(x0, y0)
    ctx.line_to(x1, y1)
    ctx.stroke()
    ctx.set_dash([])
    if q > 0.95:
        ang = math.atan2(y1 - y0, x1 - x0)
        ctx.move_to(x1, y1)
        ctx.line_to(x1 - 22 * math.cos(ang - 0.4), y1 - 22 * math.sin(ang - 0.4))
        ctx.line_to(x1 - 22 * math.cos(ang + 0.4), y1 - 22 * math.sin(ang + 0.4))
        ctx.close_path()
        ctx.fill()


def _dot(ctx, x, y, r, col, a):
    rgba(ctx, col, a)
    ctx.new_path()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.fill()


# ---------------------------------------------------------------- title
def title_ep(ctx, t, d):
    a = fade_io(t, d, 0.3, 0.4)
    q = ease_out(prog(t, 0.1, 0.8))
    _label(ctx, "SIPHON FILES", W / 2, 330, a * q, AMBER, 28, "center")
    rgba(ctx, AMBER, a * q)
    ctx.rectangle(W / 2 - 300 * q, 370, 600 * q, 2)
    ctx.fill()
    text(ctx, "WHERE DID THE", W / 2, 520, INK, a * q, align="center", face=HEAD, size=92, bold=True)
    text(ctx, "$6.3 BILLION GO?", W / 2, 645, INK, a * ease_out(prog(t, 0.4, 0.8)), align="center", face=HEAD,
         size=124, bold=True)
    _label(ctx, "BINANCE · 29 OCTOBER 2026 · 20:05 UTC", W / 2, 745, a * ease_out(prog(t, 0.8, 0.6)), GREY, 24,
           "center")


# ---------------------------------------------------------------- 1 · the job interview
def intrusion_path(ctx, t, d, upto=4, v=0, source=None):
    a = fade_io(t, d)
    _label(ctx, "HOW THEY GOT IN · PER BINANCE'S INCIDENT REPORT", 220, 200, a, GREY, 22)
    steps = [("JUNE", "Poisoned installer", "Engineer A · caught, laptop replaced"),
             ("SEPTEMBER", "A job interview", "Engineer B · runs the 'test' at work"),
             ("20 OCTOBER", "An internal AI tool", "Takes over engineers A and C"),
             ("29 OCTOBER", "A deployment token", "Launches its own program")]
    y0 = 300
    rgba(ctx, DIM, a)
    ctx.rectangle(300, y0 + 20, 4, 150 * (upto - 1) + 2)
    ctx.fill()
    for i, (when, what, sub) in enumerate(steps[:upto]):
        y = y0 + i * 150
        q = ease_out(prog(t, 0.2 + i * 0.4, 0.5))
        last = i == upto - 1
        col = RED if (last and upto == 4) else (AMBER if last else INK)
        _dot(ctx, 302, y + 22, 13 if last else 9, col, a * q)
        _label(ctx, when, 350, y + 32, a * q, col, 24)
        text(ctx, what, 700, y + 38, col if last else INK, a * q, face=HEAD, size=46, bold=last)
        _label(ctx, sub, 700, y + 86, a * q * 0.9, GREY, 20)
    _src(ctx, source, a)


# ---------------------------------------------------------------- 2 · four hours
def xrp_ticker(ctx, t, d, source=None):
    a = fade_io(t, d)
    u = ease_in_out(clamp((t - 0.3) / max(d - 1.0, 0.6)))
    v = 233.46 * u
    sec = int(240 * u)
    _label(ctx, "OUTFLOW · FIVE BINANCE HOT WALLETS", 260, 260, a, GREY, 26)
    text(ctx, f"{v:,.2f}M XRP", 260, 470, INK, a, face=MONO, size=150)
    _label(ctx, f"20:{5 + sec // 60:02d}:{sec % 60:02d} UTC", 260, 560, a, AMBER, 34)
    rgba(ctx, DIM, a)
    ctx.rectangle(260, 610, 1400, 22)
    ctx.fill()
    rgba(ctx, RED, a)
    ctx.rectangle(260, 610, 1400 * u, 22)
    ctx.fill()
    _label(ctx, "29 OCTOBER 2026", 1660, 260, a, GREY, 22, "right")
    _src(ctx, source, a)


def four_hours(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "29–30 OCTOBER 2026 · UTC", 220, 220, a, GREY, 24)
    marks = [(0.0, "20:05", "First outflow", RED), (0.06, "", "Alarms · withdrawals stopped", GREY),
             (0.955, "23:56", "Last stolen transfer", RED), (1.0, "00:10", "Spare key destroyed", AMBER)]
    x0, x1, y = 260, 1660, 520
    u = ease_in_out(prog(t, 0.3, max(d - 1.2, 1.0)))
    rgba(ctx, DIM, a)
    ctx.rectangle(x0, y - 3, x1 - x0, 6)
    ctx.fill()
    rgba(ctx, RED, a * 0.85)
    ctx.rectangle(x0, y - 3, (x1 - x0) * u, 6)
    ctx.fill()
    for i, (k, hh, lab, col) in enumerate(marks):
        if u + 1e-3 < k:
            continue
        x = x0 + (x1 - x0) * k
        _dot(ctx, x, y, 12, col, a)
        up = i % 2 == 0
        if hh:
            text(ctx, hh, x, y - 60 if up else y + 90, col, a, align="center", face=MONO, size=40)
        _label(ctx, lab, x, (y - 120) if up else (y + 140), a, col if col != GREY else INK, 20,
               "center" if 0 < k < 1 else ("left" if k == 0 else "right"))
    hrs = (245 / 60) * u
    text(ctx, f"{int(hrs)} h {int((hrs % 1) * 60):02d} min", W / 2, 840, INK, a * clamp(u * 2), align="center",
         face=MONO, size=56)
    _src(ctx, source, a)


def spare_key(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    # the wallet
    _box(ctx, 760, 360, 400, 300, INK, a, 0.05)
    text(ctx, "HOT WALLET", 960, 470, INK, a, align="center", face=MONO, size=40)
    _label(ctx, "BINANCE", 960, 520, a, GREY, 20, "center")
    # its own signers (MPC)
    for i in range(5):
        x = 240 + i * 80
        _dot(ctx, x, 300, 18, GREY, a * 0.9)
    _label(ctx, "SEVERAL SIGNERS NEEDED", 400, 250, a, GREY, 18, "center")
    _arrow(ctx, 580, 320, 750, 420, GREY, a * 0.7, 1.0, 3)
    # the attacker's delegated program
    q = ease_out(prog(t, 0.6, 0.6))
    _box(ctx, 1360, 380, 380, 180, RED, a * q, 0.10)
    text(ctx, "THEIR PROGRAM", 1550, 465, RED, a * q, align="center", face=MONO, size=34)
    _label(ctx, "DELEGATED · ON-CHAIN", 1550, 515, a * q, RED, 18, "center")
    _arrow(ctx, 1352, 470, 1170, 500, RED, a * q, q, 5)
    # withdrawals switched off, delegation still on
    p = ease_out(prog(t, 1.6, 0.5))
    _box(ctx, 240, 740, 620, 120, GREY, a * p, 0.04, 2)
    text(ctx, "WITHDRAWALS: OFF", 270, 818, GREY, a * p, face=MONO, size=40)
    p2 = ease_out(prog(t, 2.2, 0.5))
    _box(ctx, 1060, 740, 680, 120, RED, a * p2, 0.12, 2)
    text(ctx, "SPARE KEY: STILL ON", 1090, 818, RED, a * p2 * (0.75 + 0.25 * math.sin(t * 6)), face=MONO, size=40)
    _src(ctx, source, a)


# ---------------------------------------------------------------- 3 · the race
def stable_split(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "WHAT WAS TAKEN · ABOUT $6.4B BY ELLIPTIC'S COUNT", 220, 240, a, GREY, 22)
    u = ease_in_out(prog(t, 0.3, 1.2))
    x0, w, y, h = 220, 1480, 380, 150
    sw = w * 0.54 * u
    rgba(ctx, AMBER, a * 0.9)
    ctx.rectangle(x0, y, sw, h)
    ctx.fill()
    rgba(ctx, GREY, a * 0.45)
    ctx.rectangle(x0 + sw, y, (w - sw) * u, h)
    ctx.fill()
    p = ease_out(prog(t, 1.2, 0.5))
    text(ctx, "STABLECOINS · 54%", x0 + 20, y + 95, BG, a * p, face=MONO, size=40)
    _label(ctx, "ETH · BTC · XRP · SOL · OTHERS", x0 + w * 0.54 + 24, y + 90, a * p, INK, 20)
    q = ease_out(prog(t, 1.8, 0.6))
    text(ctx, "$3.46B in digital dollars.", x0, 720, INK, a * q, face=HEAD, size=64, bold=True)
    text(ctx, "Their issuers can freeze them.", x0, 810, AMBER, a * ease_out(prog(t, 2.4, 0.6)), face=HEAD, size=52)
    _src(ctx, source, a)


def freeze_board(ctx, t, d, source=None):
    a = fade_io(t, d)
    rows = [("TETHER · USDT", "$1.567B+", "FROZEN · 37 MIN AFTER ARRIVAL", ICE),
            ("CIRCLE · USDC", "$823M", "ALL OF IT · BEFORE IT MOVED", ICE),
            ("SWAPPED BEFORE THE FREEZE", "~$786M", "INTO COINS NOBODY CAN FREEZE", RED)]
    _label(ctx, "THE FIRST HOURS · USD", 220, 210, a, GREY, 22)
    for i, (who, amt, sub, col) in enumerate(rows):
        y = 280 + i * 210
        q = ease_out(prog(t, 0.25 + i * 0.6, 0.5))
        _box(ctx, 220, y, 1480, 170, col, a * q, 0.07, 2)
        _label(ctx, who, 260, y + 60, a * q, col, 24)
        _label(ctx, sub, 260, y + 120, a * q, GREY, 18)
        text(ctx, amt, 1660, y + 112, col, a * q, align="right", face=MONO, size=78)
    _src(ctx, source, a)


def frozen_meter(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "FROZEN OR INTERCEPTED · PER BINANCE", W / 2, 250, a, GREY, 24, "center")
    u = ease_in_out(prog(t, 0.3, 1.4))
    x0, w, y, h = 260, 1400, 420, 120
    rgba(ctx, DIM, a)
    ctx.rectangle(x0, y, w, h)
    ctx.fill()
    fw = w * (2.85 / 6.34) * u
    rgba(ctx, ICE, a * 0.85)
    ctx.rectangle(x0, y, fw, h)
    ctx.fill()
    text(ctx, f"${2.85 * u:,.2f}B", x0 + 20, y + 82, BG, a * clamp(u * 3), face=MONO, size=54)
    _label(ctx, "OF $6.34B", x0 + w, y + h + 50, a, GREY, 22, "right")
    p = ease_out(prog(t, 1.6, 0.6))
    text(ctx, "Almost half.", W / 2, 780, INK, a * p, align="center", face=HEAD, size=80, bold=True)
    _src(ctx, source, a)


# ---------------------------------------------------------------- 4 · the laundry
def fanout(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    rnd = random.Random(7)
    n = 420
    u = ease_in_out(clamp(t / max(d - 0.5, 0.8)))
    ox, oy = 260, H / 2
    _dot(ctx, ox, oy, 16, RED, a)
    for k in range(n):
        th = rnd.uniform(-1.15, 1.15)
        r = rnd.uniform(260, 1450)
        s = k / n
        if s > u:
            continue
        q = clamp((u - s) * 8)
        x = ox + r * math.cos(th) * q
        y = oy + r * math.sin(th) * 0.55 * q
        _dot(ctx, x, y, 3.2, AMBER, a * (0.35 + 0.5 * (1 - s)))
    cnt = int(7700 * u)
    text(ctx, f"{cnt:,}", 1700, 240, INK, a, align="right", face=MONO, size=88)
    _label(ctx, "NEW ADDRESSES ON TRON", 1700, 290, a, GREY, 20, "right")
    _label(ctx, "PEAK · ONE TRANSACTION EVERY ~3 SECONDS", 1700, 900, a * clamp(u * 2), AMBER, 20, "right")
    _src(ctx, source, a)


def route_chain(ctx, t, d, v=0, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    steps = [("ETHER", "SOLD", GREY), ("DOLLARS", "USDT", INK), ("BITCOIN", "VIA THORCHAIN", AMBER),
             ("COINJOIN", "WASABI", RED)]
    _label(ctx, "EVERY BATCH · THE SAME ROAD" if v == 0 else "ETHER → BITCOIN → MIXER", 220, 260, a, GREY, 22)
    for i, (big, small, col) in enumerate(steps):
        x = 220 + i * 400
        q = ease_out(prog(t, 0.2 + i * 0.55, 0.5))
        _box(ctx, x, 420, 300, 200, col, a * q, 0.08)
        text(ctx, big, x + 150, 525, col, a * q, align="center", face=HEAD, size=46, bold=True)
        _label(ctx, small, x + 150, 580, a * q, GREY, 18, "center")
        if i < 3:
            p = ease_out(prog(t, 0.5 + i * 0.55, 0.4))
            _arrow(ctx, x + 308, 520, x + 392, 520, col, a * p, p, 4)
    _src(ctx, source, a)


def coinjoin(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    rnd = random.Random(3)
    cols = [RED, AMBER, INK, GREY, (0.55, 0.75, 0.95), (0.6, 0.85, 0.6)]
    u = ease_in_out(prog(t, 0.3, max(d - 1.0, 1.0)))
    _box(ctx, 800, 300, 320, 480, INK, a, 0.04, 2)
    text(ctx, "ONE", 960, 520, INK, a, align="center", face=HEAD, size=48, bold=True)
    text(ctx, "TRANSACTION", 960, 580, INK, a, align="center", face=HEAD, size=36, bold=True)
    for i in range(12):
        y = 230 + i * 52
        c = cols[i % len(cols)]
        k = clamp(u * 2 - i * 0.03)
        x = 240 + (780 - 240) * k
        _dot(ctx, x, y, 14, c, a * (1 - 0.6 * clamp(k * 2 - 1)))
    order = list(range(12))
    rnd.shuffle(order)
    for j in range(12):
        y = 230 + j * 52
        k = clamp((u * 2 - 1) * 1.6 - j * 0.02)
        if k <= 0:
            continue
        x = 1140 + (1680 - 1140) * k
        _dot(ctx, x, y, 14, GREY, a * k)
    _label(ctx, "IN · WHO PUT WHAT", 400, 200, a, GREY, 18, "center")
    _label(ctx, "OUT · ALL THE SAME", 1500, 200, a * clamp(u * 2 - 1), GREY, 18, "center")
    _src(ctx, source, a)


def scale_board(ctx, t, d, source=None):
    a = fade_io(t, d)
    rows = [("27,000+", "WALLETS"), ("16+", "BLOCKCHAINS"), ("~55", "SERVICES"), ("~90,000", "TRANSACTIONS")]
    _label(ctx, "ELLIPTIC'S COUNT · AS OF 14 DECEMBER 2026", W / 2, 230, a, GREY, 22, "center")
    for i, (num, lab) in enumerate(rows):
        x = 330 + (i % 2) * 760
        y = 340 + (i // 2) * 300
        q = ease_out(prog(t, 0.2 + i * 0.4, 0.5))
        text(ctx, num, x, y + 110, AMBER if i == 0 else INK, a * q, face=MONO, size=110)
        _label(ctx, lab, x, y + 170, a * q, GREY, 24)
    _src(ctx, source, a)


def sells_bars(ctx, t, d, source=None):
    a = fade_io(t, d)
    rows = [("8 DEC", 17321, "$24.8M"), ("9 DEC", 12626, "$18.5M"), ("15 DEC", 26487, "$38.1M")]
    _label(ctx, "ETH SOLD IN 24 HOURS · ONE WALLET · PER LOOKONCHAIN", 220, 220, a, GREY, 22)
    for i, (day, n, usd) in enumerate(rows):
        y = 320 + i * 190
        q = ease_out(prog(t, 0.25 + i * 0.55, 0.7))
        _label(ctx, day, 220, y + 70, a, GREY, 26)
        rgba(ctx, RED if i == 2 else AMBER, a * 0.9)
        ctx.rectangle(420, y + 10, 1000 * (n / 26487) * q, 90)
        ctx.fill()
        text(ctx, f"{int(n * q):,} ETH", 440, y + 75, BG, a * clamp(q * 3), face=MONO, size=42)
        _label(ctx, usd, 1700, y + 70, a * q, INK, 28, "right")
    _src(ctx, source, a)


def btc_pile(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "TAKEN ON THE FIRST NIGHT", W / 2, 210, a, GREY, 22, "center")
    text(ctx, "18,270 BTC", W / 2, 360, AMBER, a, align="center", face=MONO, size=120)
    for i in range(19):
        x = 260 + i * 78
        q = ease_out(prog(t, 0.4 + i * 0.05, 0.4))
        _box(ctx, x - 26, 520, 52, 52, AMBER, a * q, 0.12, 2, 8)
        # the "eyes" watching
        rgba(ctx, GREY, a * q * 0.5)
        ctx.set_line_width(1.5)
        ctx.move_to(x, 500)
        ctx.line_to(x, 450)
        ctx.stroke()
    _label(ctx, "19 ADDRESSES · ALL PUBLIC · ALL WATCHED", W / 2, 640, a, GREY, 20, "center")
    p = ease_out(prog(t, 1.6, 0.6))
    text(ctx, "UNMOVED.", W / 2, 820, INK, a * p, align="center", face=HEAD, size=100, bold=True)
    _src(ctx, source, a)


def year_bars(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "CRYPTO STOLEN · PER CHAINALYSIS", 220, 220, a, GREY, 22)
    q1 = ease_out(prog(t, 0.2, 0.7))
    text(ctx, "2025", 220, 380, GREY, a, face=MONO, size=40)
    rgba(ctx, GREY, a * 0.7)
    ctx.rectangle(400, 330, 1200 * (4.34 / 10.2) * q1, 70)
    ctx.fill()
    _label(ctx, "$4.34B", 420 + 1200 * (4.34 / 10.2) * q1, 380, a * q1, INK, 26)
    q2 = ease_out(prog(t, 0.8, 0.9))
    text(ctx, "2026", 220, 540, INK, a, face=MONO, size=40)
    rgba(ctx, AMBER, a * 0.5)
    ctx.rectangle(400, 490, 1200 * q2, 70)
    ctx.fill()
    rgba(ctx, RED, a * 0.9)
    ctx.rectangle(400, 490, 1200 * 0.65 * q2, 70)
    ctx.fill()
    _label(ctx, "$10B+", 1620, 540, a * q2, INK, 26, "right" if False else "left")
    p = ease_out(prog(t, 1.7, 0.5))
    _label(ctx, "THIS ONE NIGHT · ~65%", 420, 620, a * p, RED, 22)
    p2 = ease_out(prog(t, 2.4, 0.5))
    text(ctx, "North Korea: about $8 billion of it.", 220, 800, INK, a * p2, face=HEAD, size=56, bold=True)
    _label(ctx, "SUSPECTED · 41 INCIDENTS", 220, 860, a * p2, GREY, 20)
    _src(ctx, source, a)


def recovery_line(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "BINANCE'S CUSTOMERS", 220, 220, a, GREY, 22)
    st = [("31 OCT", "98% of the coins put back"), ("1 NOV", "Withdrawals start again"),
          ("12 NOV", "Customer assets covered"), ("26 NOV", "Last restriction lifted")]
    for i, (dt, what) in enumerate(st):
        y = 290 + i * 160
        q = ease_out(prog(t, 0.2 + i * 0.45, 0.5))
        _box(ctx, 220, y, 1480, 120, AMBER if i == 3 else INK, a * q, 0.05, 2)
        text(ctx, dt, 260, y + 78, AMBER, a * q, face=MONO, size=40)
        text(ctx, what, 620, y + 78, INK, a * q, face=HEAD, size=46)
    _src(ctx, source, a)


def where_now(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "WHERE THE MONEY IS · DECEMBER 2026", 220, 190, a, GREY, 22)
    rows = [("FROZEN OR INTERCEPTED", "$2.85B", ICE),
            ("BITCOIN TAKEN ON THE NIGHT", "18,270 BTC · UNMOVED", AMBER),
            ("THROUGH COINJOINS SO FAR", "14,330+ BTC", RED),
            ("ETHER STILL HELD · ONE WALLET · 15 DEC", "158,872 ETH", INK),
            ("CONFIRMED CASHED OUT", "NONE YET", GREY)]
    for i, (lab, val, col) in enumerate(rows):
        y = 260 + i * 140
        q = ease_out(prog(t, 0.2 + i * 0.4, 0.5))
        _label(ctx, lab, 220, y + 60, a * q, GREY, 22)
        text(ctx, val, 1700, y + 66, col, a * q, align="right", face=MONO, size=52)
        rgba(ctx, DIM, a * q)
        ctx.rectangle(220, y + 100, 1480, 2)
        ctx.fill()
    _src(ctx, source, a)


def laptop_finale(ctx, t, d, line="It began with a job interview.", source=None):
    a = fade_io(t, d, 0.3, 0.8)
    u = ease_in_out(clamp(t / max(d, 0.5)))
    g = 1 - u                      # the screen light dies away
    cx, top, sw, sh = W / 2, 250, 640, 400
    # soft glow of the screen on the dark
    gr = cairo.RadialGradient(cx, top + sh / 2, 40, cx, top + sh / 2, 560)
    gr.add_color_stop_rgba(0, AMBER[0], AMBER[1], AMBER[2], 0.16 * a * g)
    gr.add_color_stop_rgba(1, AMBER[0], AMBER[1], AMBER[2], 0)
    ctx.set_source(gr)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    # lid: bezel + screen
    rgba(ctx, (0.10, 0.11, 0.13), a)
    rrect(ctx, cx - sw / 2 - 18, top - 18, sw + 36, sh + 36, 18)
    ctx.fill()
    rgba(ctx, (0.05, 0.06, 0.07), a)
    ctx.rectangle(cx - sw / 2, top, sw, sh)
    ctx.fill()
    # terminal lines on the screen, typed one by one, fading with the light
    lines = ["$ git clone interview-task", "$ cd interview-task", "$ ./setup.sh", "installing dependencies...", "done."]
    for k, ln in enumerate(lines):
        pk = prog(t, 0.2 + k * 0.35, 0.3)
        if pk <= 0:
            continue
        n = int(len(ln) * pk)
        text(ctx, ln[:n], cx - sw / 2 + 36, top + 60 + k * 48, AMBER if k == 2 else GREY, a * (0.35 + 0.65 * g), face=MONO, size=26)
    if int(t * 2) % 2 == 0:
        rgba(ctx, AMBER, a * g)
        ctx.rectangle(cx - sw / 2 + 36, top + 60 + 5 * 48 - 22, 14, 26)
        ctx.fill()
    # base / keyboard deck
    rgba(ctx, (0.14, 0.15, 0.17), a)
    ctx.move_to(cx - sw / 2 - 70, top + sh + 40)
    ctx.line_to(cx + sw / 2 + 70, top + sh + 40)
    ctx.line_to(cx + sw / 2 + 20, top + sh + 22)
    ctx.line_to(cx - sw / 2 - 20, top + sh + 22)
    ctx.close_path()
    ctx.fill()
    rgba(ctx, INK, a * 0.25)
    ctx.set_line_width(2)
    ctx.move_to(cx - sw / 2 - 70, top + sh + 40)
    ctx.line_to(cx + sw / 2 + 70, top + sh + 40)
    ctx.stroke()
    p = ease_out(prog(t, 0.8, 0.8))
    text(ctx, line, W / 2, 850, INK, a * p, align="center", face=HEAD, size=70, bold=True)
    _src(ctx, source, a)
