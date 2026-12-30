"""Scene templates for ep. 014 (FTX, "Where did the $8 billion actually go?"). Thomas is voice only.

The episode's symbol is the back door: customers see a balance on screen while the money leaves through a door
they never see. Everything drawn here is ILLUSTRATIVE unless a source tag says where the number comes from.

title_ep          the episode title on an exchange-style header
withdraw_meter    $6B of net withdrawals counting up over 72 hours, then WITHDRAWALS PAUSED
hole_card         $8.7B SHORT: a balance that drops through the floor
allow_negative    one account's balance falls below zero and keeps going; a code flag lights up
credit_lines      a normal big trader's line (millions) against Alameda's (~$65B)
deposit_route     customer -> "FTX" on screen, but the money goes to bank accounts controlled by Alameda
screen_vs_money   the app shows $1,000 / BTC bought; the dollars leave through a side door
spend_list        where it went, item by item (v picks the slice of the list)
loans_card        related-party loans: $1B, $2.3B, $543M, $55M
seven_sheets      seven versions of one balance sheet; one is picked
nov_timeline      2 Nov -> 6 Nov -> 8 Nov -> 9 Nov -> 11 Nov 2022
sentence_card     25 YEARS + $11B forfeiture
payout_rounds     five distribution rounds stacking to ~$10.9B
paper_vs_btc      105% / 120% of the claim in dollars vs what one bitcoin is worth now
court_path        Second Circuit (June 2026) -> Supreme Court conference (8 Jan 2027)
people_status     where the others are now
door_finale       the door of light narrows to a line; one sentence stays
"""
import math
import os

from engine import (text_width, wrap, W, H, AMBER, INK, GREY, DIM, RED, BG, MONO, HEAD, SERIF,
                    clamp, ease_out, ease_in_out, prog, fade_io, rgba, text, source_tag, rrect)
from scenes_ep013 import _label, _src, _back

TAG = "ILLUSTRATIVE"
GREEN = (0x4C / 255, 0xC9 / 255, 0x7B / 255)


def _tag(ctx, a, x=W - 150, y=120):
    _label(ctx, TAG, x, y, a * 0.8, GREY, 16, "right")


def _box(ctx, x, y, w, h, col, a, fill=0.10, lw=2.5):
    rgba(ctx, col, a * fill)
    rrect(ctx, x, y, w, h, 14)
    ctx.fill()
    rgba(ctx, col, a)
    ctx.set_line_width(lw)
    rrect(ctx, x, y, w, h, 14)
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


def _money(v):
    if v >= 1e9:
        return f"${v / 1e9:,.1f}B"
    if v >= 1e6:
        return f"${v / 1e6:,.0f}M"
    return f"${v:,.0f}"


# ---------------------------------------------------------------- title
def title_ep(ctx, t, d):
    a = fade_io(t, d, 0.3, 0.4)
    q = ease_out(prog(t, 0.1, 0.8))
    _label(ctx, "SIPHON FILES", W / 2, 330, a * q, AMBER, 28, "center")
    rgba(ctx, AMBER, a * q)
    ctx.rectangle(W / 2 - 300 * q, 370, 600 * q, 2)
    ctx.fill()
    text(ctx, "WHERE DID FTX'S", W / 2, 520, INK, a * q, align="center", face=HEAD, size=92, bold=True)
    text(ctx, "$8 BILLION GO?", W / 2, 645, INK, a * ease_out(prog(t, 0.4, 0.8)), align="center", face=HEAD,
         size=124, bold=True)
    _label(ctx, "FTX · ALAMEDA RESEARCH · 2019–2022", W / 2, 745, a * ease_out(prog(t, 0.8, 0.6)), GREY, 24,
           "center")


# ---------------------------------------------------------------- cold open
def withdraw_meter(ctx, t, d, source=None):
    a = fade_io(t, d)
    u = clamp(t / max(d - 0.6, 0.5))
    v = 6.0 * ease_in_out(u)
    hrs = int(72 * ease_in_out(u))
    _label(ctx, "NET WITHDRAWALS · FTX.COM", 260, 260, a, GREY, 26)
    text(ctx, f"${v:,.2f}B", 260, 470, INK, a, face=MONO, size=170)
    _label(ctx, f"HOUR {hrs:02d} OF 72", 260, 560, a, AMBER, 30)
    rgba(ctx, DIM, a)
    ctx.rectangle(260, 610, 1400, 26)
    ctx.fill()
    rgba(ctx, AMBER, a)
    ctx.rectangle(260, 610, 1400 * ease_in_out(u), 26)
    ctx.fill()
    p = ease_out(prog(t, d - 1.1, 0.4))
    if p > 0:
        _box(ctx, 260, 700, 760, 110, RED, a * p, 0.18)
        text(ctx, "WITHDRAWALS PAUSED", 290, 778, RED, a * p, face=MONO, size=48)
    _label(ctx, "8 NOVEMBER 2022", 1660, 260, a, GREY, 22, "right")
    _src(ctx, source, a)


def hole_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    q = ease_in_out(prog(t, 0.3, 1.6))
    _label(ctx, "OWED TO CUSTOMERS · FTX.COM · 11 NOVEMBER 2022", W / 2, 230, a, GREY, 24, "center")
    rgba(ctx, INK, a * 0.25)
    ctx.rectangle(360, 520, 1200, 3)
    ctx.fill()
    # the hole opens in the floor line
    hw = 520 * q
    rgba(ctx, BG, a)
    ctx.rectangle(W / 2 - hw / 2, 516, hw, 10)
    ctx.fill()
    for i in range(14):
        k = i / 13
        rgba(ctx, RED, a * 0.08 * (1 - k))
        ctx.rectangle(W / 2 - hw / 2 * (1 - 0.5 * k), 526 + i * 18, hw * (1 - 0.5 * k), 18)
        ctx.fill()
    text(ctx, "$8.7 BILLION", W / 2, 440, INK, a, align="center", face=MONO, size=120)
    p = ease_out(prog(t, 1.6, 0.5))
    text(ctx, "SHORT", W / 2, 820, RED, a * p, align="center", face=HEAD, size=110, bold=True)
    _src(ctx, source, a)


# ---------------------------------------------------------------- the back door
def allow_negative(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    _box(ctx, 220, 230, 760, 560, AMBER, a, 0.05)
    _label(ctx, "ACCOUNT · ALAMEDA RESEARCH", 260, 290, a, GREY, 22)
    u = ease_in_out(prog(t, 0.6, max(d - 1.2, 1.0)))
    bal = 40e6 - 240e6 * u
    col = INK if bal >= 0 else RED
    s = ("-" if bal < 0 else "") + _money(abs(bal))
    text(ctx, s, 260, 450, col, a, face=MONO, size=110)
    _label(ctx, "BALANCE", 260, 500, a, GREY, 20)
    _label(ctx, "WITHDRAWALS", 260, 640, a, GREY, 20)
    ok = bal < 0
    text(ctx, "STILL ALLOWED" if ok else "ALLOWED", 260, 710, AMBER if ok else INK, a, face=MONO, size=54)
    # the code flag
    p = ease_out(prog(t, 0.3, 0.6))
    _box(ctx, 1060, 360, 640, 260, GREY, a * p, 0.04, 2)
    text(ctx, "allow_negative", 1100, 470, GREY, a * p, face=MONO, size=48)
    on = ease_out(prog(t, 1.0, 0.4))
    text(ctx, "= True", 1100, 560, AMBER, a * on, face=MONO, size=60)
    _label(ctx, "PER GARY WANG'S TESTIMONY · 2023", 1100, 680, a * p, GREY, 18)
    _src(ctx, source, a)


def credit_lines(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "CREDIT LINES ON FTX", 220, 220, a, GREY, 26)
    q1 = ease_out(prog(t, 0.3, 0.6))
    text(ctx, "A LARGE TRADER", 220, 360, INK, a * q1, face=HEAD, size=50)
    rgba(ctx, INK, a * 0.85)
    ctx.rectangle(220, 390, 6 * q1, 54)
    ctx.fill()
    text(ctx, "MILLIONS", 250, 434, INK, a * q1, face=MONO, size=40)
    q2 = ease_in_out(prog(t, 1.2, max(d - 2.0, 1.2)))
    text(ctx, "ALAMEDA RESEARCH", 220, 600, AMBER, a * clamp(q2 * 4 + 0.01), face=HEAD, size=50, bold=True)
    rgba(ctx, AMBER, a * 0.9)
    ctx.rectangle(220, 630, 1420 * q2, 90)
    ctx.fill()
    v = 65.0 * q2
    text(ctx, f"~${v:,.0f} BILLION", 240, 700, BG, a * clamp(q2 * 3), face=MONO, size=52)
    _src(ctx, source, a)


def deposit_route(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    q0 = ease_out(prog(t, 0.2, 0.5))
    _box(ctx, 160, 420, 300, 160, INK, a * q0, 0.06)
    text(ctx, "CUSTOMER", 310, 515, INK, a * q0, align="center", face=MONO, size=36)
    q1 = ease_out(prog(t, 0.6, 0.5))
    _box(ctx, 820, 220, 320, 160, GREY, a * q1, 0.03, 2)
    text(ctx, "FTX", 980, 320, GREY, a * q1, align="center", face=HEAD, size=60, bold=True)
    _label(ctx, "WHAT THEY THOUGHT", 980, 200, a * q1, GREY, 18, "center")
    _arrow(ctx, 460, 470, 812, 310, GREY, a * q1 * 0.6, q1, 3, [10, 10])
    q2 = ease_out(prog(t, 1.4, 0.9))
    _box(ctx, 1300, 560, 460, 200, AMBER, a * q2, 0.10)
    text(ctx, "BANK ACCOUNTS", 1530, 640, AMBER, a * q2, align="center", face=MONO, size=38)
    text(ctx, "CONTROLLED BY ALAMEDA", 1530, 700, AMBER, a * q2, align="center", face=MONO, size=26)
    _arrow(ctx, 460, 530, 1290, 660, AMBER, a * q2, q2, 6)
    _label(ctx, "WHERE THE CASH WENT", 1530, 800, a * q2, AMBER, 18, "center")
    _src(ctx, source, a)


def screen_vs_money(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    # phone
    ctx.save()
    rgba(ctx, (0.06, 0.08, 0.09), a)
    rrect(ctx, 300, 170, 420, 760, 46)
    ctx.fill()
    rgba(ctx, GREY, a * 0.5)
    ctx.set_line_width(3)
    rrect(ctx, 300, 170, 420, 760, 46)
    ctx.stroke()
    ctx.restore()
    _label(ctx, "YOUR ACCOUNT", 510, 280, a, GREY, 18, "center")
    text(ctx, "$1,000", 510, 400, INK, a, align="center", face=MONO, size=72)
    q = ease_out(prog(t, 0.8, 0.5))
    text(ctx, "BITCOIN · BOUGHT", 510, 500, GREEN, a * q, align="center", face=MONO, size=28)
    rgba(ctx, GREEN, a * q)
    ctx.new_path()
    ctx.arc(510, 640, 70, 0, 2 * math.pi)
    ctx.set_line_width(4)
    ctx.stroke()
    text(ctx, "B", 510, 668, GREEN, a * q, align="center", face=HEAD, size=80, bold=True)
    # the dollars leave through the side door
    u = ease_in_out(prog(t, 1.4, max(d - 2.0, 1.0)))
    rgba(ctx, AMBER, a * 0.9)
    ctx.rectangle(1500, 300, 12, 520)
    ctx.fill()
    for i in range(6):
        k = clamp(u * 1.4 - i * 0.08)
        x = 760 + (1480 - 760) * ease_in_out(k)
        rgba(ctx, AMBER, a * (1 - 0.6 * k) * clamp(k * 6))
        rrect(ctx, x, 420 + i * 60, 90, 40, 6)
        ctx.fill()
    _label(ctx, "THE MONEY ITSELF", 1180, 360, a * clamp(u * 3), AMBER, 20, "center")
    _src(ctx, source, a)


# ---------------------------------------------------------------- where it went
SPEND = [
    ("BUYING BINANCE OUT OF FTX · 2021", 2.1e9, "S6"),
    ("FTX VENTURES FUND · 2022", 2.0e9, "S6"),
    ("ANTHROPIC STAKE", 500e6, "S13"),
    ("ROBINHOOD SHARES", 546e6, "S14"),
    ("LOANS TO THE PEOPLE AT THE TOP", 4.1e9, "S2"),
    ("BAHAMAS PROPERTY", 243e6, "S3"),
    ("POLITICAL DONATIONS", 100e6, "S3"),
]


def spend_list(ctx, t, d, upto=7, start=0, v=0, source=None):
    """Rows appear one by one; earlier rows are shown dimmed. Bars on a log-ish scale (honest labels)."""
    a = fade_io(t, d)
    _label(ctx, "WHERE IT WENT · PER TESTIMONY AND THE ESTATE'S FILINGS", 220, 170, a, GREY, 22)
    rows = SPEND[:upto]
    for i, (lab, v_, _) in enumerate(rows):
        y = 250 + i * 98
        new = i >= start
        q = ease_out(prog(t, 0.2 + (i - start) * 0.45, 0.6)) if new else 1.0
        col = AMBER if new else GREY
        _label(ctx, lab, 220, y + 30, a * q * (1 if new else 0.6), INK if new else GREY, 22, maxw=640)
        wbar = 120 + 640 * math.log10(v_ / 5e7) / math.log10(5e9 / 5e7)
        rgba(ctx, col, a * (0.85 if new else 0.35))
        ctx.rectangle(900, y, wbar * q, 44)
        ctx.fill()
        text(ctx, ("UP TO " if v_ == 4.1e9 else "") + _money(v_) + ("+" if v_ == 100e6 else ""), 900 + wbar * q + 20,
             y + 36, col, a * clamp(q * 2) * (1 if new else 0.6), face=MONO, size=32)
    _label(ctx, "BAR LENGTHS ON A LOG SCALE", 220, 985, a * 0.7, GREY, 14)
    _src(ctx, source, a)


def loans_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "LOANS FROM ALAMEDA · PER THE FIRST-DAY BANKRUPTCY FILING", 220, 200, a, GREY, 22)
    rows = [("SAM BANKMAN-FRIED", 1.0e9), ("PAPER BIRD INC · HIS COMPANY", 2.3e9), ("NISHAD SINGH", 543e6),
            ("RYAN SALAME", 55e6)]
    for i, (lab, v_) in enumerate(rows):
        y = 300 + i * 150
        q = ease_out(prog(t, 0.3 + i * 0.5, 0.7))
        _label(ctx, lab, 220, y + 34, a * q, INK, 26)
        w = 900 * v_ / 2.3e9
        rgba(ctx, AMBER, a * 0.85)
        ctx.rectangle(820, y, max(w * q, 4), 56)
        ctx.fill()
        text(ctx, _money(v_), 820 + w * q + 24, y + 44, AMBER, a * clamp(q * 2), face=MONO, size=40)
    _src(ctx, source, a)


# ---------------------------------------------------------------- the hole
def seven_sheets(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    pick = 4
    for i in range(7):
        q = ease_out(prog(t, 0.2 + i * 0.18, 0.4))
        x = 230 + i * 215
        y = 330
        sel = ease_out(prog(t, 2.0, 0.6)) if i == pick else 0
        ctx.save()
        ctx.translate(x + 85, y + 220 - 80 * sel)
        ctx.rotate((i - 3) * 0.035 * (1 - sel))
        rgba(ctx, (0.9, 0.91, 0.9), a * q * (1 - 0.55 * ease_out(prog(t, 2.0, 0.6)) * (i != pick)))
        ctx.rectangle(-85, -220, 170, 440)
        ctx.fill()
        for r in range(9):
            rgba(ctx, (0.25, 0.28, 0.3), a * q * 0.5)
            ctx.rectangle(-60, -170 + r * 40, 120 - (r * 37 % 50), 8)
            ctx.fill()
        ctx.restore()
        _label(ctx, f"V{i + 1}", x + 85, 820, a * q, AMBER if i == pick else GREY, 20, "center")
    p = ease_out(prog(t, 2.3, 0.5))
    _label(ctx, "ONE BALANCE SHEET · SEVEN VERSIONS · JUNE 2022", W / 2, 920, a * p, AMBER, 22, "center")
    _src(ctx, source, a)


def nov_timeline(ctx, t, d, upto=5, v=0, source=None):
    a = fade_io(t, d)
    ev = [("2 NOV", "Alameda's balance sheet published"), ("6 NOV", "Binance: selling its tokens"),
          ("8 NOV", "Withdrawals paused"), ("9 NOV", "Binance walks away"), ("11 NOV", "Bankruptcy")]
    _label(ctx, "NOVEMBER 2022", 220, 260, a, GREY, 26)
    rgba(ctx, GREY, a * 0.4)
    ctx.rectangle(220, 520, 1480, 3)
    ctx.fill()
    for i, (dt, what) in enumerate(ev[:upto]):
        x = 260 + i * 350
        q = ease_out(prog(t, 0.2 + i * 0.4, 0.5))
        col = RED if i == len(ev) - 1 else AMBER
        rgba(ctx, col, a * q)
        ctx.new_path()
        ctx.arc(x, 521, 16, 0, 2 * math.pi)
        ctx.fill()
        text(ctx, dt, x, 470, col, a * q, align="center", face=MONO, size=40)
        for j, ln in enumerate(wrap(ctx, what, 300, HEAD, 30)):
            text(ctx, ln, x, 600 + j * 40, INK, a * q, align="center", face=HEAD, size=30)
    _src(ctx, source, a)


def sentence_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    q = ease_out(prog(t, 0.2, 1.2))
    _label(ctx, "28 MARCH 2024 · SENTENCED", W / 2, 260, a, GREY, 26, "center")
    text(ctx, f"{int(round(25 * q))} YEARS", W / 2, 500, INK, a, align="center", face=MONO, size=170)
    p = ease_out(prog(t, 1.4, 0.6))
    text(ctx, "+ $11 BILLION FORFEITURE", W / 2, 640, AMBER, a * p, align="center", face=MONO, size=56)
    _label(ctx, "CONVICTED ON ALL SEVEN COUNTS · 2 NOVEMBER 2023", W / 2, 740, a * p, GREY, 22, "center")
    _src(ctx, source, a)


# ---------------------------------------------------------------- the return
ROUNDS = [("FEB 2025", 1.2), ("MAY 2025", 5.0), ("SEP 2025", 1.6), ("MAR 2026", 2.2), ("JUL 2026", 0.9)]


def payout_rounds(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "FTX RECOVERY TRUST · DISTRIBUTIONS", 220, 200, a, GREY, 24)
    acc = 0.0
    x = 220
    scale = 1440 / 11.0
    for i, (lab, v_) in enumerate(ROUNDS):
        q = ease_out(prog(t, 0.3 + i * 0.45, 0.6))
        w = v_ * scale * q
        rgba(ctx, AMBER if i % 2 == 0 else INK, a * 0.85)
        ctx.rectangle(x, 420, w, 110)
        ctx.fill()
        _label(ctx, lab, x + 6, 400, a * q, GREY, 18)
        if v_ >= 1.2:
            text(ctx, f"${v_:.1f}B", x + 10, 590, AMBER if i % 2 == 0 else INK, a * q, face=MONO, size=34)
        else:
            text(ctx, f"${v_:.1f}B", x + 10, 640, INK, a * q, face=MONO, size=28)
        x += v_ * scale
        acc += v_ * q
    p = ease_out(prog(t, 2.6, 0.6))
    text(ctx, f"≈ ${acc:,.1f} BILLION SO FAR".replace("≈", "ABOUT"), 220, 790, INK, a * p, face=HEAD, size=72,
         bold=True)
    _label(ctx, "AS OF END OF DECEMBER 2026", 220, 850, a * p, GREY, 20)
    _src(ctx, source, a)


def paper_vs_btc(ctx, t, d, now=50000, source=None):
    a = fade_io(t, d)
    _label(ctx, "ONE BITCOIN HELD ON FTX", 220, 200, a, GREY, 26)
    scale = 1300 / now
    rows = [("CLAIM VALUE · 11 NOV 2022", 16871, GREY), ("PAID · 105%", 17715, INK), ("PAID · SMALL ACCOUNT · 120%", 20245, INK),
            ("ONE BITCOIN · END OF DEC 2026", now, AMBER)]
    for i, (lab, v_, col) in enumerate(rows):
        y = 290 + i * 160
        q = ease_out(prog(t, 0.3 + i * 0.55, 0.7))
        _label(ctx, lab, 220, y, a * q, col, 22)
        rgba(ctx, col, a * 0.85)
        ctx.rectangle(220, y + 20, v_ * scale * q, 64)
        ctx.fill()
        pre = "~" if i == 3 else ""
        text(ctx, f"{pre}${v_ * q:,.0f}", 220 + v_ * scale * q + 24, y + 70, col, a * clamp(q * 2), face=MONO, size=40)
    _src(ctx, source, a)


def court_path(ctx, t, d, source=None):
    a = fade_io(t, d)
    st = [("NOV 2023", "Convicted · 7 counts", 1.0), ("MAR 2024", "25 years", 1.0),
          ("JUN 2026", "Appeal rejected", 1.0), ("8 JAN 2027", "Supreme Court conference", 0.5)]
    for i, (dt, what, done) in enumerate(st):
        y = 250 + i * 170
        q = ease_out(prog(t, 0.2 + i * 0.45, 0.5))
        col = AMBER if done == 1.0 else INK
        _box(ctx, 220, y, 1480, 120, col, a * q, 0.06 if done == 1.0 else 0.02, 2)
        text(ctx, dt, 260, y + 78, col, a * q, face=MONO, size=40)
        text(ctx, what, 720, y + 78, INK, a * q, face=HEAD, size=46)
        if done < 1.0:
            _label(ctx, "PENDING", 1660, y + 72, a * q * (0.6 + 0.4 * math.sin(t * 4)), AMBER, 22, "right")
    _src(ctx, source, a)


def people_status(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "WHERE THEY ARE NOW", 220, 200, a, GREY, 24)
    rows = [("GARY WANG", "Cooperated · no prison"), ("NISHAD SINGH", "Cooperated · no prison"),
            ("CAROLINE ELLISON", "Free since January 2026"), ("RYAN SALAME", "7.5 years"),
            ("SAM BANKMAN-FRIED", "25 years · appeal pending")]
    for i, (who, st) in enumerate(rows):
        y = 300 + i * 120
        q = ease_out(prog(t, 0.2 + i * 0.35, 0.5))
        text(ctx, who, 220, y + 40, INK, a * q, face=MONO, size=40)
        text(ctx, st, 900, y + 40, AMBER if i == 4 else GREY, a * q, face=HEAD, size=40)
        rgba(ctx, DIM, a * q)
        ctx.rectangle(220, y + 70, 1480, 2)
        ctx.fill()
    _src(ctx, source, a)


def door_finale(ctx, t, d, line="It came back smaller.", source=None):
    a = fade_io(t, d, 0.3, 0.8)
    u = ease_in_out(clamp(t / max(d, 0.5)))
    w = 260 * (1 - u) + 6
    g_a = a * (0.25 + 0.5 * (1 - u))
    rgba(ctx, AMBER, g_a)
    ctx.rectangle(W / 2 - w / 2, 180, w, 600)
    ctx.fill()
    rgba(ctx, INK, a * 0.6)
    ctx.rectangle(W / 2 - w / 2 - 6, 176, w + 12, 4)
    ctx.fill()
    p = ease_out(prog(t, 0.8, 0.8))
    text(ctx, line, W / 2, 900, INK, a * p, align="center", face=HEAD, size=70, bold=True)
    _src(ctx, source, a)
