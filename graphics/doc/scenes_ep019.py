"""Scene templates for ep. 019 (OneCoin: where did the $4 billion go?). Thomas is voice only.
The episode's symbol: a coin that only exists as a number on a screen, and an email that wrote the ending first.
No real faces. Ruja Ignatova is charged, never tried; her death is only an unconfirmed report.

title_ep         the episode title
email_card       the 9 Aug 2014 "exit strategy" email (quote as published by the DOJ, S1/S2); v=0 open, v=1 end
one_in_hundred   100 squares: $4bn+ in, ~$40m ready to give back (S9)
ledger_compare   Bitcoin: a public record anyone can check · OneCoin: a number set by the company (S1, S2)
price_dial       a price line that only rises, with a dial that sets it (ILLUSTRATIVE, S2)
recruit_tree     people recruiting people, a tree that keeps branching (ILLUSTRATIVE)
revenue_card     Q4 2014 - Q4 2016: > $4.3bn in, ~ $3bn counted as profit (S14)
flight_timeline  12 Oct 2017 sealed charges -> 25 Oct Sofia -> Athens -> nothing since (S8)
fenero_flow      OneCoin money -> "Fenero funds" (BVI) -> "wealthy European families" (FALSE) -> onward (S4)
trails           the trails that reached a court: $400m, ~$300m, ~$300m, $110m, two flats (S3-S6, S12)
sentences        Greenwood 20 · Scott 10 · Armenta 5 · Dilkinska 4 · Ignatov time served (S3-S7)
back_to_victims  ~ $40m (US claims) + ~ EUR 10m (Germany) vs > $4bn
wanted_card      FBI Ten Most Wanted · reward up to $5m · no photo drawn (S8)
theory_card      2023: a report says she was killed in 2018 · UNCONFIRMED (S10)
status_board     status as of 30 December 2026
plan_finale      take the money · run · blame someone else — only "run" is certain
"""
import math

from engine import (W, H, AMBER, INK, GREY, DIM, RED, BG, MONO, HEAD, SERIF,
                    clamp, ease_out, ease_in_out, prog, fade_io, rgba, text, rrect, wrap)
from scenes_ep013 import _label, _src
from scenes_ep017 import _tag, _box, _dot, _line, _stamp

GREEN = (0x6F / 255, 0xD0 / 255, 0x8C / 255)


def _src_at(ctx, source, a):
    if source:
        _src(ctx, source, a)


# ---------------------------------------------------------------- title
def title_ep(ctx, t, d):
    a = fade_io(t, d, 0.3, 0.4)
    q = ease_out(prog(t, 0.1, 0.8))
    _label(ctx, "SIPHON FILES · WHERE DID THE MONEY GO?", W / 2, 320, a * q, AMBER, 26, "center")
    rgba(ctx, AMBER, a * q)
    ctx.rectangle(W / 2 - 320 * q, 360, 640 * q, 2)
    ctx.fill()
    text(ctx, "ONECOIN", W / 2, 520, INK, a * q, align="center", face=HEAD, size=150, bold=True)
    text(ctx, "WHERE DID THE $4 BILLION GO?", W / 2, 630, INK, a * ease_out(prog(t, 0.4, 0.8)), align="center",
         face=HEAD, size=60)
    _label(ctx, "THE \u201cCRYPTOQUEEN\u201d · MISSING SINCE OCTOBER 2017", W / 2, 730,
           a * ease_out(prog(t, 0.8, 0.6)), GREY, 24, "center")


# ---------------------------------------------------------------- the email
def email_card(ctx, t, d, v=0, source=None):
    a = fade_io(t, d)
    x, y, w, h = W / 2 - 620, 170, 1240, 700
    _box(ctx, x, y, w, h, GREY, a * 0.9, fill=0.05, lw=1.5, r=14)
    _label(ctx, "AS QUOTED BY THE US JUSTICE DEPARTMENT · LAYOUT ILLUSTRATIVE", x + 30, y - 22, a, GREY, 15)
    rows = [("DATE", "9 AUGUST 2014"), ("FROM", "RUJA IGNATOVA"), ("TO", "HER CO-FOUNDER"),
            ("ABOUT", "\u201cEXIT STRATEGY\u201d")]
    for i, (k, s) in enumerate(rows):
        q = ease_out(prog(t, 0.1 + 0.12 * i, 0.4))
        _label(ctx, k, x + 50, y + 70 + i * 48, a * q, GREY, 17)
        _label(ctx, s, x + 200, y + 70 + i * 48, a * q, INK if k != "ABOUT" else AMBER, 17)
    _line(ctx, x + 40, y + 260, x + w - 40, y + 260, GREY, a * 0.3, 1.5)
    q = ease_out(prog(t, 0.8 if v == 0 else 0.3, 0.6))
    text(ctx, "Option 1:", x + 50, y + 350, GREY, a * q, face=SERIF, size=40)
    quote = "\u201cTake the money and run and blame someone else for this . . . .\u201d"
    for i, ln in enumerate(wrap(ctx, quote, w - 120, face=SERIF, size=56, bold=True)):
        text(ctx, ln, x + 50, y + 440 + i * 74, INK, a * q, face=SERIF, size=56, bold=True)
    if v == 1:
        k = ease_out(prog(t, 1.2, 0.5))
        rgba(ctx, AMBER, a * k)
        ctx.rectangle(x + 50, y + 600, 380 * k, 4)
        ctx.fill()
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- cold open numbers
def one_in_hundred(ctx, t, d, source=None):
    a = fade_io(t, d)
    s, g = 52, 12
    x0 = 220
    y0 = (H - (10 * s + 9 * g)) / 2 + 20
    for i in range(100):
        r, c = divmod(i, 10)
        q = ease_out(prog(t, 0.05 + 0.008 * i, 0.3))
        col = AMBER if i == 99 else RED
        al = (0.9 if i == 99 else 0.55) * a * q
        if i == 99:
            al *= 0.6 + 0.4 * (0.5 + 0.5 * math.sin(t * 4))
        rgba(ctx, col, al)
        rrect(ctx, x0 + c * (s + g), y0 + r * (s + g), s, s, 6)
        ctx.fill()
    tx = 1020
    q1 = ease_out(prog(t, 0.6, 0.5))
    q2 = ease_out(prog(t, 1.4, 0.5))
    text(ctx, "> $4 BILLION", tx, 420, RED, a * q1, face=HEAD, size=96, bold=True)
    _label(ctx, "PUT IN BY PEOPLE AROUND THE WORLD", tx + 4, 470, a * q1, GREY, 18)
    text(ctx, "\u2248 $40 MILLION", tx, 640, AMBER, a * q2, face=HEAD, size=96, bold=True)
    _label(ctx, "READY TO GO BACK TO VICTIMS · US, APRIL 2026", tx + 4, 690, a * q2, GREY, 18)
    _label(ctx, "ONE SQUARE = 1%", x0, y0 + 10 * (s + g) + 30, a, GREY, 16)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- act 1: the coin
def ledger_compare(ctx, t, d, source=None):
    a = fade_io(t, d)
    q1 = ease_out(prog(t, 0.2, 0.5))
    q2 = ease_out(prog(t, 1.0, 0.5))
    _box(ctx, 200, 250, 700, 560, GREEN, a * q1, fill=0.05, lw=2, r=18)
    text(ctx, "A REAL CRYPTOCURRENCY", 550, 340, INK, a * q1, align="center", face=HEAD, size=40, bold=True)
    for i in range(6):
        y = 420 + i * 58
        rgba(ctx, GREEN, a * q1 * 0.5)
        rrect(ctx, 270, y, 560, 40, 6)
        ctx.fill()
        _label(ctx, f"BLOCK {812400 + i:,} · PUBLIC", 290, y + 27, a * q1, INK, 15)
    _label(ctx, "A PUBLIC RECORD ANYONE CAN CHECK", 550, 790, a * q1, GREEN, 17, "center")
    _box(ctx, 1020, 250, 700, 560, RED, a * q2, fill=0.06, lw=2, r=18)
    text(ctx, "ONECOIN", 1370, 340, INK, a * q2, align="center", face=HEAD, size=40, bold=True)
    for i in range(6):
        y = 420 + i * 58
        _box(ctx, 1090, y, 560, 40, GREY, a * q2 * 0.5, fill=0.0, lw=1.2, r=6)
    text(ctx, "?", 1370, 610, RED, a * q2, align="center", face=HEAD, size=150, bold=True)
    _label(ctx, "NO PUBLIC RECORD · NOTHING TO CHECK", 1370, 790, a * q2, RED, 17, "center")
    _src_at(ctx, source, a)


def price_dial(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    x0, y0, w, h = 200, 800, 1000, 520
    k = ease_in_out(prog(t, 0.2, max(0.5, d - 0.8)))
    rgba(ctx, GREY, a * 0.3)
    ctx.set_line_width(1.5)
    ctx.move_to(x0, y0)
    ctx.line_to(x0 + w, y0)
    ctx.stroke()
    n = 60
    rgba(ctx, AMBER, a)
    ctx.set_line_width(4)
    m = max(1, int(n * k))
    for i in range(m + 1):
        u = i / n
        y = y0 - h * u - 10 * math.sin(i * 1.3) * (1 - u)
        (ctx.move_to if i == 0 else ctx.line_to)(x0 + w * u, y)
    ctx.stroke()
    _label(ctx, "THE PRICE, ON THE SCREEN", x0, y0 + 40, a, GREY, 18)
    cx, cy, r = 1520, 520, 170
    _box(ctx, cx - r - 30, cy - r - 30, 2 * r + 60, 2 * r + 60, GREY, a * 0.6, fill=0.04, lw=1.5, r=20)
    rgba(ctx, GREY, a * 0.5)
    ctx.set_line_width(3)
    ctx.arc(cx, cy, r, math.pi * 0.8, math.pi * 2.2)
    ctx.stroke()
    ang = math.pi * 0.8 + math.pi * 1.4 * (0.15 + 0.8 * k)
    rgba(ctx, AMBER, a)
    ctx.set_line_width(6)
    ctx.move_to(cx, cy)
    ctx.line_to(cx + (r - 20) * math.cos(ang), cy + (r - 20) * math.sin(ang))
    ctx.stroke()
    _dot(ctx, cx, cy, 12, AMBER, a)
    _label(ctx, "SET BY THE COMPANY", cx, cy + r + 80, a * ease_out(prog(t, 0.8, 0.5)), RED, 20, "center")
    _src_at(ctx, source, a)


def recruit_tree(ctx, t, d, source=None):
    a = fade_io(t, d)
    _tag(ctx, a)
    levels = 5
    k = prog(t, 0.1, max(0.6, d - 0.8))
    shown = k * levels
    nodes = {(0, 0): (W / 2, 230)}
    for lv in range(1, levels):
        cnt = 3 ** lv
        for j in range(cnt):
            x = W / 2 + (j - (cnt - 1) / 2) * (1700 / max(cnt, 1)) * (0.4 + 0.15 * lv) / 1.0
            x = 110 + (j + 0.5) * (W - 220) / cnt
            y = 230 + lv * 170
            nodes[(lv, j)] = (x, y)
            px, py = nodes[(lv - 1, j // 3)]
            q = clamp(shown - lv + 1)
            if q > 0:
                _line(ctx, px, py, px + (x - px) * q, py + (y - py) * q, GREY, a * 0.35, 1.5)
    for (lv, j), (x, y) in nodes.items():
        q = clamp(shown - lv + 1)
        if q > 0:
            _dot(ctx, x, y, max(3, 16 - lv * 3), AMBER if lv == 0 else INK, a * q)
    _label(ctx, "EACH BUYER BRINGS IN THE NEXT", W / 2, 1010, a, GREY, 18, "center")
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- act 2: the money machine
def revenue_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "LATE 2014 \u2192 LATE 2016 · ACCORDING TO COURT FILINGS", W / 2, 250, a, AMBER, 22, "center")
    rows = [("> $4.3 BILLION", "TAKEN IN", INK), ("\u2248 $3 BILLION", "COUNTED AS \u201cPROFIT\u201d", RED)]
    for i, (n, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.3 + 0.6 * i, 0.5))
        x = 560 + i * 800
        text(ctx, n, x, 560, col, a * q, align="center", face=HEAD, size=104, bold=True)
        _label(ctx, s, x, 640, a * q, GREY, 22, "center")
    _label(ctx, "IN TWO YEARS", W / 2, 820, a * ease_out(prog(t, 1.6, 0.5)), INK, 26, "center")
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- act 3: thirteen days
FLIGHT = [("12 OCT 2017", "SEALED CHARGES · NEW YORK"), ("25 OCT 2017", "SOFIA \u2192 ATHENS"),
          ("SINCE THEN", "NO CONFIRMED SIGHTING")]


def flight_timeline(ctx, t, d, upto=3, v=0, source=None):
    a = fade_io(t, d)
    x0, x1, y = 260, W - 260, H / 2 + 10
    _line(ctx, x0, y, x1, y, GREY, a * 0.3, 2)
    for i, (h, s) in enumerate(FLIGHT):
        x = x0 + (x1 - x0) * i / (len(FLIGHT) - 1)
        vis = i < upto
        q = ease_out(prog(t, 0.15 + 0.35 * i, 0.4)) if vis else 0
        on = i == upto - 1
        col = RED if (i == 2 and vis) else (AMBER if on else INK)
        if i == 2 and vis:
            rgba(ctx, col, a * q)
            ctx.set_line_width(3)
            ctx.new_path()
            ctx.arc(x, y, 18, 0, 2 * math.pi)
            ctx.stroke()
        else:
            _dot(ctx, x, y, 13 if on else 9, col, a * (q if vis else 0.15))
        if vis:
            text(ctx, h, x, y - 55, col, a * q, align="center", face=HEAD, size=48, bold=True)
            _label(ctx, s, x, y + 65, a * q, GREY if not on else INK, 19, "center")
    if upto >= 2:
        q = ease_out(prog(t, 0.4, 0.6))
        x_a = x0 + (x1 - x0) * 0
        x_b = x0 + (x1 - x0) * 0.5
        _label(ctx, "13 DAYS", (x_a + x_b) / 2, y - 140, a * q, AMBER, 24, "center")
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- act 4: following the money
def fenero_flow(ctx, t, d, v=0, source=None):
    a = fade_io(t, d)
    boxes = [("ONECOIN MONEY", "\u2248 $400 MILLION", INK), ("\u201cFENERO FUNDS\u201d", "BRITISH VIRGIN ISLANDS", AMBER),
             ("ON PAPER:", "\u201cWEALTHY EUROPEAN FAMILIES\u201d", GREY), ("THEN", "IT MOVED ON", GREY)]
    for i, (h, s, col) in enumerate(boxes):
        q = ease_out(prog(t, 0.15 + 0.45 * i, 0.45))
        x = 140 + i * 430
        _box(ctx, x, 400, 370, 240, col, a * q, fill=0.05, lw=2, r=16)
        text(ctx, h, x + 185, 500, col if col != GREY else INK, a * q, align="center", face=HEAD, size=32, bold=True)
        _label(ctx, s, x + 185, 560, a * q, GREY, 15, "center")
        if i:
            px = x - 60
            _line(ctx, px, 520, px + 50 * q, 520, AMBER, a * q, 3)
    if v == 1 or t > 2.0:
        _stamp(ctx, "FALSE · THE JURY", 140 + 2 * 430 + 185, 720, RED, a, ease_out(prog(t, 2.0, 0.4)), size=34,
               rot=-0.05)
    _src_at(ctx, source, a)


TRAILS = [("\u2248 $400M", "THE FENERO FUNDS · MARK SCOTT · CONVICTED", RED),
          ("\u2248 $300M", "LAUNDERED · GILBERT ARMENTA · PLEADED GUILTY", RED),
          ("\u2248 $300M", "GREENWOOD'S CUT · ORDERED FORFEITED", AMBER),
          ("$110M", "TRANSFER ARRANGED · HEAD OF COMPLIANCE", RED),
          ("2 FLATS", "LONDON · IN RUJA'S NAME", AMBER)]


def trails(ctx, t, d, upto=5, v=0, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE TRAILS THAT REACHED A COURT", 220, 190, a, AMBER, 22)
    for i, (n, s, col) in enumerate(TRAILS):
        vis = i < upto
        q = ease_out(prog(t, 0.1 + 0.2 * max(0, i - (upto - 2)), 0.4)) if vis else 0
        y = 290 + i * 135
        on = vis and i == upto - 1
        text(ctx, n, 560, y + 40, col, a * (q if vis else 0.18), align="right", face=HEAD, size=70, bold=True)
        text(ctx, s, 620, y + 30, INK if on else GREY, a * (q if vis else 0.18), face=HEAD, size=30, bold=on)
    if v == 1:
        q = ease_out(prog(t, 0.8, 0.5))
        _box(ctx, 220, 945, 1480, 64, AMBER, a * q, fill=0.08, lw=1.5, r=10)
        _label(ctx, "TOTAL NAMED IN THESE CASES: ABOUT $1 BILLION · OF MORE THAN $4 BILLION", W / 2, 986, a * q,
               INK, 22, "center")
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- act 5: the people left behind
SENT = [("SEBASTIAN GREENWOOD", "CO-FOUNDER", "20 YEARS", RED), ("MARK SCOTT", "LAWYER · FENERO FUNDS", "10 YEARS", RED),
        ("GILBERT ARMENTA", "LAUNDERING", "5 YEARS", RED), ("HEAD OF COMPLIANCE", "LAUNDERING", "4 YEARS", RED),
        ("KONSTANTIN IGNATOV", "COOPERATED", "TIME SERVED", AMBER), ("RUJA IGNATOVA", "CHARGED · NEVER TRIED", "MISSING", GREY)]


def sentences(ctx, t, d, upto=6, v=0, source=None):
    a = fade_io(t, d)
    _label(ctx, "SENTENCED IN NEW YORK", 220, 190, a, AMBER, 22)
    for i, (n, r, s, col) in enumerate(SENT):
        vis = i < upto
        q = ease_out(prog(t, 0.1 + 0.15 * max(0, i - (upto - 3)), 0.4)) if vis else 0
        y = 280 + i * 120
        al = a * (q if vis else 0.15)
        text(ctx, n, 220, y + 34, INK, al, face=HEAD, size=40, bold=True)
        _label(ctx, r, 222, y + 70, al, GREY, 15)
        text(ctx, s, W - 220, y + 40, col, al, align="right", face=HEAD, size=52, bold=True)
        _line(ctx, 220, y + 96, W - 220, y + 96, GREY, al * 0.25, 1)
    _src_at(ctx, source, a)


def back_to_victims(ctx, t, d, source=None):
    a = fade_io(t, d)
    q = ease_out(prog(t, 0.2, 0.6))
    big_w = 1480
    x0, y = 220, 420
    rgba(ctx, RED, a * q * 0.55)
    rrect(ctx, x0, y, big_w * q, 110, 10)
    ctx.fill()
    _label(ctx, "> $4 BILLION PUT IN", x0, y - 24, a * q, INK, 22)
    q2 = ease_out(prog(t, 1.0, 0.5))
    w2 = max(8, big_w * 51 / 4000)
    rgba(ctx, AMBER, a * q2)
    rrect(ctx, x0, y + 230, w2, 110, 4)
    ctx.fill()
    text(ctx, "\u2248 $50 MILLION", x0 + 60, y + 310, AMBER, a * q2, face=HEAD, size=72, bold=True)
    _label(ctx, "\u2248 $40M · US CLAIMS (APRIL 2026)  +  \u2248 \u20ac10M · GERMANY, FROM THE LONDON FLATS",
           x0, y + 400, a * q2, GREY, 19)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- act 6: where is she
def wanted_card(ctx, t, d, v=0, source=None):
    a = fade_io(t, d)
    x, y, w, h = W / 2 - 520, 150, 1040, 780
    _box(ctx, x, y, w, h, INK, a * 0.8, fill=0.04, lw=2, r=8)
    text(ctx, "WANTED", W / 2, y + 120, RED, a, align="center", face=HEAD, size=96, bold=True)
    _label(ctx, "FBI · TEN MOST WANTED FUGITIVES · SINCE JUNE 2022", W / 2, y + 175, a, INK, 20, "center")
    _box(ctx, x + 80, y + 230, 300, 360, GREY, a * 0.6, fill=0.03, lw=1.5, r=6)
    _label(ctx, "NO PHOTO SHOWN", x + 230, y + 420, a, GREY, 16, "center")
    rows = ["RUJA IGNATOVA", "CHARGED: WIRE FRAUD, SECURITIES FRAUD,", "MONEY LAUNDERING CONSPIRACY",
            "LAST SEEN: 25 OCT 2017 · ATHENS"]
    for i, s in enumerate(rows):
        q = ease_out(prog(t, 0.2 + 0.15 * i, 0.4))
        text(ctx, s, x + 430, y + 290 + i * 62, INK if i == 0 else GREY, a * q, face=HEAD, size=36 if i == 0 else 26,
             bold=i == 0)
    q = ease_out(prog(t, 0.9 if v == 1 else 1.2, 0.5))
    text(ctx, "REWARD: UP TO $5,000,000", W / 2, y + h - 80, AMBER, a * q, align="center", face=HEAD, size=54,
         bold=True)
    if v == 1:
        _label(ctx, "ONLY THE 11TH WOMAN ON THE LIST SINCE 1950", W / 2, y + h - 30, a * q, INK, 18, "center")
    _src_at(ctx, source, a)


def theory_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "FEBRUARY 2023 · A BULGARIAN INVESTIGATIVE OUTLET", 240, 220, a, GREY, 20)
    text(ctx, "\u201cKilled in 2018\u201d", 240, 360, INK, a * ease_out(prog(t, 0.2, 0.5)), face=SERIF, size=90,
         bold=True)
    rows = [("THE DOCUMENTS", "unsigned"), ("THE SOURCE", "reportedly drunk"), ("ANY AUTHORITY", "never confirmed it")]
    for i, (k, s) in enumerate(rows):
        q = ease_out(prog(t, 0.7 + 0.3 * i, 0.4))
        _label(ctx, k, 240, 500 + i * 100, a * q, GREY, 18)
        text(ctx, s, 640, 512 + i * 100, INK, a * q, face=HEAD, size=44, bold=True)
    _stamp(ctx, "UNCONFIRMED", 1480, 820, RED, a, ease_out(prog(t, 1.8, 0.4)), size=48, rot=-0.07)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- ending
def status_board(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "STATUS · AS OF 30 DECEMBER 2026", 240, 180, a, AMBER, 22)
    rows = [("$4B+", "put into OneCoin worldwide", INK), ("\u2248 $1B", "traced in US court cases", AMBER),
            ("\u2248 $50M", "on its way back to victims", GREEN), ("5", "people around her sentenced or released", INK),
            ("9+ YRS", "Ruja Ignatova missing · charged, never tried", RED)]
    for i, (n, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.15 + 0.22 * i, 0.4))
        y = 300 + i * 150
        text(ctx, n, 520, y + 40, col, a * q, align="right", face=HEAD, size=80, bold=True)
        text(ctx, s, 580, y + 30, INK, a * q, face=HEAD, size=36)
    _src_at(ctx, source, a)


def plan_finale(ctx, t, d, v=0, source=None):
    a = fade_io(t, d)
    items = ["TAKE THE MONEY.", "RUN.", "BLAME SOMEONE ELSE."]
    for i, s in enumerate(items):
        q = ease_out(prog(t, 0.2 + 0.4 * i, 0.5))
        y = 360 + i * 170
        on = i == 1 and v == 1
        text(ctx, s, 380, y, AMBER if on else INK, a * q * (1 if (v == 0 or on) else 0.35), face=HEAD, size=96,
             bold=True)
        if v == 1:
            k = ease_out(prog(t, 1.2, 0.4))
            if on:
                rgba(ctx, AMBER, a * k)
                ctx.set_line_width(10)
                ctx.move_to(220, y - 30)
                ctx.line_to(250, y)
                ctx.line_to(300, y - 70)
                ctx.stroke()
            else:
                text(ctx, "?", 260, y, GREY, a * k, align="center", face=HEAD, size=80, bold=True)
    _src_at(ctx, source, a)
