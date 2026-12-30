"""Scene templates for ep. 021 (Satoshi's $50 billion: why nobody can touch it). Thomas is voice only.
The episode's symbol: a column of gold blocks in the chain that never changes while everything around it moves.
Nobody is named as Satoshi. Everyone else named: "named by / denied" or "died before the theory" only.

title_ep          the episode title
alert_card        5 Dec: the alert, the label, the correction (S1)
label_flip        the tracker's label: SATOSHI NAKAMOTO -> removed -> AN EARLY MINER (S1)
block_rewards     a new block every ~10 minutes, +50 coins each; almost one miner (S4)
patoshi_chart     early blocks as dots, one dominant stripe; ~1.1 million coins (S4)
finney_tx         block 170: 10 coins, Satoshi -> Hal Finney, January 2009 (S5)
last_words        Dec 2010 last forum post -> Apr 2011 last email -> 15+ years of silence (S2, S3)
three_options     the person is gone / the keys are gone / both still out there (narration)
names_board       people named over the years and their answers (S11, S12)
wright_ruling     High Court, London, 2024: not Satoshi; lied; forged; 2024 sentence suspended (S10)
simple_test       move one early coin / sign one message with an early key -> times done: 0
lawsuit_card      New York, Index 153119/2026: 39,069 addresses, ~3.7 million coins (S7)
case_steps        filed -> paused (June) -> 44 addresses dropped (July) -> unresolved (S7)
exposed_key       old address type: the public key in the open; > 34% of all bitcoin exposed (S13)
freeze_plan       CZ's idea: upgrade -> 6-12 months -> freeze? (S8)
split_debate      freeze breaks the promise / leaving it to a quantum thief is worse
draft_board       BIP-360, BIP-361: DRAFT; 3 Dec statement; first drafts by end of January (S9)
rewards_moving    since 3 Dec: 130+ early rewards moved, mostly one early miner (S1)
back_posts        20 Dec post, 21 Dec "speculation", 2027 "test case" (S6)
fork_card         if they move / if they don't
status_board      status as of 30 December 2026
gold_finale       the gold column stays; IN PLAIN SIGHT / NOBODY CAN TOUCH IT
"""
import math

from engine import (W, H, AMBER, INK, GREY, DIM, RED, BG, MONO, HEAD, SERIF,
                    clamp, ease_out, ease_in_out, prog, fade_io, rgba, text, rrect, wrap)
from scenes_ep013 import _label, _src
from scenes_ep017 import _box, _dot, _line, _stamp

GREEN = (0x6F / 255, 0xD0 / 255, 0x8C / 255)
ICE = (0x8C / 255, 0xC8 / 255, 0xF0 / 255)


def _src_at(ctx, source, a):
    if source:
        _src(ctx, source, a)


def _arrow(ctx, x1, y1, x2, y2, col, a, lw=3):
    _line(ctx, x1, y1, x2, y2, col, a, lw)
    ang = math.atan2(y2 - y1, x2 - x1)
    rgba(ctx, col, a)
    ctx.move_to(x2, y2)
    ctx.line_to(x2 - 18 * math.cos(ang - 0.45), y2 - 18 * math.sin(ang - 0.45))
    ctx.line_to(x2 - 18 * math.cos(ang + 0.45), y2 - 18 * math.sin(ang + 0.45))
    ctx.close_path()
    ctx.fill()


def _paced(need):
    """Speed the animation up when the shot is shorter than it needs (keeps ~0.7 s to read the end state)."""
    def deco(fn):
        def g(ctx, t, d, *a, **k):
            avail = max(0.8, d - 0.7)
            if need > avail:
                t = t * need / avail if t <= avail else need + (t - avail)
                d = need + (d - avail)
            return fn(ctx, t, d, *a, **k)
        g.__name__ = fn.__name__
        g.__doc__ = fn.__doc__
        return g
    return deco


def _block(ctx, x, y, s, col, a, fill=0.12, lw=2.0):
    _box(ctx, x, y, s, s, col, a, fill=fill, lw=lw, r=6)


def _strike(ctx, x, y, w, col, a, q):
    rgba(ctx, col, a)
    ctx.rectangle(x, y, w * q, 6)
    ctx.fill()


# ---------------------------------------------------------------- title
def title_ep(ctx, t, d):
    a = fade_io(t, d, 0.3, 0.4)
    q = ease_out(prog(t, 0.1, 0.8))
    _label(ctx, "SIPHON FILES · WHERE DID THE MONEY GO?", W / 2, 320, a * q, AMBER, 26, "center")
    rgba(ctx, AMBER, a * q)
    ctx.rectangle(W / 2 - 320 * q, 360, 640 * q, 2)
    ctx.fill()
    text(ctx, "SATOSHI'S $50 BILLION", W / 2, 520, INK, a * q, align="center", face=HEAD, size=118, bold=True)
    text(ctx, "WHY NOBODY CAN TOUCH IT", W / 2, 630, AMBER, a * ease_out(prog(t, 0.4, 0.8)), align="center",
         face=HEAD, size=60)
    _label(ctx, "THE COINS · THE COURT · THE CODE", W / 2, 730, a * ease_out(prog(t, 0.8, 0.6)),
           GREY, 24, "center")


# ---------------------------------------------------------------- cold open
@_paced(1.7)
def alert_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "5 DECEMBER 2026", 240, 200, a, AMBER, 22)
    rows = [("MORNING", "\u201cSATOSHI'S COINS ARE MOVING\u201d", RED),
            ("50 BTC", "MINED DECEMBER 2009 · FIRST MOVE IN ~17 YEARS", INK),
            ("HOURS LATER", "THE LABEL IS GONE", AMBER)]
    for i, (k, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.2 + 0.6 * i, 0.4))
        y = 340 + i * 190
        _label(ctx, k, 240, y - 20, a * q, GREY, 22)
        text(ctx, s, 240, y + 60, col, a * q, face=HEAD, size=58, bold=True)
    _src_at(ctx, source, a)


@_paced(2.8)
def label_flip(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "A TRACKING FIRM'S LABEL ON ONE WALLET", W / 2, 300, a, GREY, 24, "center")
    q1 = ease_out(prog(t, 0.2, 0.5))
    _box(ctx, W / 2 - 520, 380, 1040, 150, INK, a * q1, fill=0.06, lw=2.5, r=10)
    text(ctx, "SATOSHI NAKAMOTO", W / 2, 485, INK, a * q1, align="center", face=MONO, size=70)
    k = ease_in_out(prog(t, 1.4, 0.6))
    _strike(ctx, W / 2 - 470, 452, 940, RED, a, k)
    q2 = ease_out(prog(t, 2.2, 0.6))
    _box(ctx, W / 2 - 520, 610, 1040, 150, AMBER, a * q2, fill=0.10, lw=2.5, r=10)
    text(ctx, "AN EARLY MINER", W / 2, 715, AMBER, a * q2, align="center", face=MONO, size=70)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- 1 · the coins
@_paced(4.2)
def block_rewards(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "2009 · ONE NEW BLOCK EVERY ~10 MINUTES", 240, 220, a, AMBER, 22)
    s, g = 120, 34
    n = 9
    for i in range(n):
        q = ease_out(prog(t, 0.2 + 0.35 * i, 0.3))
        x = 240 + i * (s + g)
        col = AMBER if i % 4 != 3 else GREY
        _block(ctx, x, 420, s, col, a * q)
        text(ctx, "+50", x + s / 2, 400, col, a * q, align="center", face=MONO, size=30)
        if i:
            _line(ctx, x - g + 4, 420 + s / 2, x - 4, 420 + s / 2, GREY, a * q * 0.6, 2)
    q = ease_out(prog(t, 0.6 + 0.35 * n, 0.5))
    text(ctx, "ALMOST NOBODY ELSE WAS MINING", 240, 720, INK, a * q, face=HEAD, size=56, bold=True)
    _src_at(ctx, source, a)


@_paced(2.8)
def patoshi_chart(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE \u201cPATOSHI\u201d PATTERN · SERGIO DEMIAN LERNER, 2013", 240, 200, a, AMBER, 22)
    x0, y0, w, h = 240, 300, 960, 520
    _line(ctx, x0, y0 + h, x0 + w, y0 + h, GREY, a * 0.6, 2)
    _label(ctx, "EARLY BLOCKS \u2192", x0, y0 + h + 50, a, GREY, 20)
    k = ease_out(prog(t, 0.2, 1.8))
    for i in range(260):
        u = i / 260.0
        if u > k:
            break
        dominant = (i * 37) % 10 < 7
        yy = (y0 + 80 + ((i * 53) % 90)) if dominant else (y0 + 230 + ((i * 97) % 260))
        _dot(ctx, x0 + u * w, yy, 4.5 if dominant else 3.5, AMBER if dominant else GREY,
             a * (0.9 if dominant else 0.5))
    q = ease_out(prog(t, 2.2, 0.6))
    text(ctx, "ONE DOMINANT MINER", x0 + w + 60, y0 + 150, AMBER, a * q, face=HEAD, size=44, bold=True)
    text(ctx, "\u2248 1.1 MILLION BTC", x0 + w + 60, y0 + 240, INK, a * q, face=MONO, size=46)
    _src_at(ctx, source, a)


@_paced(2.8)
def finney_tx(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "JANUARY 2009 · BLOCK 170", 240, 220, a, AMBER, 22)
    q1 = ease_out(prog(t, 0.2, 0.5))
    _box(ctx, 240, 380, 520, 220, INK, a * q1, fill=0.05)
    text(ctx, "SATOSHI", 500, 505, INK, a * q1, align="center", face=HEAD, size=60, bold=True)
    k = ease_in_out(prog(t, 0.8, 1.0))
    _arrow(ctx, 790, 490, 790 + 340 * k, 490, AMBER, a * (0.3 + 0.7 * k), 4)
    text(ctx, "10 BTC", 960, 450, AMBER, a * ease_out(prog(t, 1.0, 0.5)), align="center", face=MONO, size=44)
    q2 = ease_out(prog(t, 1.6, 0.5))
    _box(ctx, 1160, 380, 520, 220, AMBER, a * q2, fill=0.08)
    text(ctx, "HAL FINNEY", 1420, 505, AMBER, a * q2, align="center", face=HEAD, size=60, bold=True)
    q3 = ease_out(prog(t, 2.3, 0.5))
    _label(ctx, "THE FIRST PERSON-TO-PERSON PAYMENT", W / 2, 720, a * q3, GREY, 26, "center")
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- 2 · the man who left
@_paced(2.4)
def last_words(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE LAST TIME ANYONE HEARD FROM SATOSHI", 240, 220, a, AMBER, 22)
    xs = [360, 860, 1500]
    rows = [("12 DEC 2010", "LAST FORUM POST", INK), ("APRIL 2011", "LAST KNOWN EMAIL", INK),
            ("SINCE THEN", "15+ YEARS OF SILENCE", RED)]
    k = ease_in_out(prog(t, 0.2, 2.2))
    _line(ctx, 300, 520, 300 + 1320 * k, 520, GREY, a * 0.7, 3)
    for i, (dte, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.4 + 0.8 * i, 0.4))
        _dot(ctx, xs[i], 520, 12, col if i < 2 else RED, a * q)
        text(ctx, dte, xs[i], 460, col, a * q, align="center", face=MONO, size=34)
        _label(ctx, s, xs[i], 590, a * q, GREY, 22, "center")
    _src_at(ctx, source, a)


@_paced(3.1)
def three_options(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THREE POSSIBILITIES", W / 2, 260, a, AMBER, 24, "center")
    opts = ["THE PERSON\nIS GONE", "THE KEYS\nARE GONE", "BOTH STILL\nOUT THERE"]
    for i, s in enumerate(opts):
        q = ease_out(prog(t, 0.3 + 0.7 * i, 0.5))
        x = 300 + i * 460
        _box(ctx, x, 380, 400, 300, AMBER if i == 2 else INK, a * q, fill=0.06)
        for j, ln in enumerate(s.split("\n")):
            text(ctx, ln, x + 200, 500 + j * 70, AMBER if i == 2 else INK, a * q, align="center",
                 face=HEAD, size=48, bold=True)
    q = ease_out(prog(t, 2.6, 0.5))
    text(ctx, "NOBODY KNOWS WHICH", W / 2, 820, GREY, a * q, align="center", face=HEAD, size=44)


# ---------------------------------------------------------------- 3 · the names
@_paced(2.4)
def names_board(ctx, t, d, upto=7, v=0, source=None):
    a = fade_io(t, d)
    _label(ctx, "PEOPLE NAMED OVER THE YEARS · NONE PROVEN", 240, 170, a, AMBER, 22)
    rows = [("DORIAN NAKAMOTO", "NEWSWEEK, 2014", "DENIED", GREY),
            ("NICK SZABO", "NYT, 2015", "DENIED", GREY),
            ("PETER TODD", "HBO, 2024", "DENIED", GREY),
            ("ADAM BACK", "NYT, 2026", "DENIED", GREY),
            ("DAVID SCHWARTZ", "VIRAL POST, 2026", "DENIED", GREY),
            ("HAL FINNEY", "DIED 2014", "NO KEYS SHOWN", DIM),
            ("LEN SASSAMAN", "DIED 2011", "NO KEYS SHOWN", DIM)]
    for i, (n, who, ans, _c) in enumerate(rows[:upto]):
        q = ease_out(prog(t, 0.15 + 0.3 * i, 0.4))
        y = 270 + i * 105
        hi = (v == 1 and i >= 5) or (v == 0 and i < 5)
        text(ctx, n, 240, y + 40, INK if hi else GREY, a * q, face=HEAD, size=44, bold=True)
        _label(ctx, who, 900, y + 25, a * q, GREY, 22)
        text(ctx, ans, 1680, y + 40, AMBER if hi else GREY, a * q, align="right", face=MONO, size=32)
    _src_at(ctx, source, a)


@_paced(1.9)
def wright_ruling(ctx, t, d, v=0, source=None):
    a = fade_io(t, d)
    _label(ctx, "HIGH COURT · LONDON · 2024", 240, 210, a, AMBER, 22)
    if v == 0:
        rows = [("CRAIG WRIGHT", "IS NOT SATOSHI", RED), ("THE BITCOIN PAPER", "NOT WRITTEN BY HIM", RED)]
    else:
        rows = [("THE JUDGE:", "\u201cLIED EXTENSIVELY AND REPEATEDLY\u201d", INK),
                ("AND", "FORGED DOCUMENTS \u201cON A GRAND SCALE\u201d", RED),
                ("DEC 2024", "12 MONTHS, SUSPENDED FOR 2 YEARS", AMBER)]
    for i, (k, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.3 + 0.7 * i, 0.5))
        y = 360 + i * 190
        _label(ctx, k, 240, y - 20, a * q, GREY, 22)
        text(ctx, s, 240, y + 60, col, a * q, face=HEAD, size=58 if v == 0 else 50, bold=True)
    _src_at(ctx, source, a)


@_paced(2.5)
def simple_test(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE SIMPLE TEST", W / 2, 260, a, AMBER, 24, "center")
    opts = ["MOVE ONE COIN\nFROM THE EARLY BLOCKS", "SIGN ONE MESSAGE\nWITH AN EARLY KEY"]
    for i, s in enumerate(opts):
        q = ease_out(prog(t, 0.3 + 0.7 * i, 0.5))
        x = 300 + i * 680
        _box(ctx, x, 360, 640, 260, INK, a * q, fill=0.05)
        for j, ln in enumerate(s.split("\n")):
            text(ctx, ln, x + 320, 470 + j * 64, INK, a * q, align="center", face=HEAD, size=42, bold=True)
    q = ease_out(prog(t, 2.0, 0.5))
    _label(ctx, "TIMES DONE", W / 2, 720, a * q, GREY, 24, "center")
    text(ctx, "0", W / 2, 870, RED, a * q, align="center", face=MONO, size=130)


# ---------------------------------------------------------------- 4 · the court
@_paced(1.6)
def lawsuit_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "NEW YORK COUNTY SUPREME COURT · INDEX 153119/2026", 240, 210, a, AMBER, 22)
    rows = [("PLAINTIFF", "\u201cNOAH DOE\u201d + TWO WYOMING COMPANIES", INK),
            ("ASKED FOR", "39,069 OLD ADDRESSES", AMBER),
            ("INSIDE", "\u2248 3.7 MILLION BTC · INCL. COINS LINKED TO SATOSHI", RED)]
    for i, (k, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.2 + 0.6 * i, 0.4))
        y = 350 + i * 190
        _label(ctx, k, 240, y - 20, a * q, GREY, 22)
        text(ctx, s, 240, y + 60, col, a * q, face=HEAD, size=54, bold=True)
    _src_at(ctx, source, a)


@_paced(2.0)
def case_steps(ctx, t, d, upto=4, v=0, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE \u201cLOST BITCOIN\u201d CASE", 240, 220, a, AMBER, 22)
    steps = [("2026", "FILED", INK), ("5 JUNE", "PAUSED BY THE JUDGE", AMBER),
             ("JULY", "44 ADDRESSES DROPPED", AMBER), ("NOW", "UNRESOLVED · 0 COINS MOVED", RED)]
    for i, (k, s, col) in enumerate(steps[:upto]):
        q = ease_out(prog(t, 0.2 + 0.45 * i, 0.4))
        y = 330 + i * 150
        hi = i == upto - 1
        _dot(ctx, 270, y + 30, 12 if hi else 8, col, a * q)
        if i:
            _line(ctx, 270, y - 110, 270, y + 18, GREY, a * q * 0.5, 2)
        text(ctx, k, 320, y + 45, GREY, a * q, face=MONO, size=36)
        text(ctx, s, 620, y + 45, col if hi else INK, a * q, face=HEAD, size=48, bold=hi)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- 5 · the code
@_paced(1.8)
def exposed_key(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE OLDEST KIND OF ADDRESS", 240, 220, a, AMBER, 22)
    q1 = ease_out(prog(t, 0.2, 0.5))
    _box(ctx, 240, 320, 1440, 170, INK, a * q1, fill=0.05)
    _label(ctx, "PUBLIC KEY · VISIBLE TO EVERYONE", 280, 370, a * q1, GREY, 20)
    hexs = "04 678a fdb0 fe55 4827 1967 f1a6 7130 b710 5cd6 a828 e039 ..."
    text(ctx, hexs, 280, 450, AMBER, a * q1, face=MONO, size=34)
    q2 = ease_out(prog(t, 1.2, 0.6))
    text(ctx, "> 34%", 240, 700, RED, a * q2, face=MONO, size=120)
    text(ctx, "OF ALL BITCOIN HAD ITS PUBLIC KEY EXPOSED", 700, 660, INK, a * q2, face=HEAD, size=40, bold=True)
    _label(ctx, "MARCH 2026 · ANALYSES CITED BY COINPAPRIKA", 700, 720, a * q2, GREY, 20)
    _src_at(ctx, source, a)


@_paced(4.5)
def freeze_plan(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "AN IDEA FROM BINANCE'S FOUNDER · JUNE 2026", 240, 220, a, AMBER, 22)
    steps = [("1", "UPGRADE BITCOIN", INK), ("2", "6\u201312 MONTHS TO MOVE", INK), ("3", "FREEZE WHAT DIDN'T?", ICE)]
    for i, (n, s, col) in enumerate(steps):
        q = ease_out(prog(t, 0.3 + 1.2 * i, 0.5))
        x = 200 + i * 520
        _box(ctx, x, 380, 480, 260, col, a * q, fill=0.07)
        text(ctx, n, x + 36, 460, GREY, a * q, face=MONO, size=48)
        text(ctx, s, x + 36, 580, col, a * q, face=HEAD, size=32, bold=True)
        if i:
            _arrow(ctx, x - 36, 510, x - 6, 510, GREY, a * q, 3)
    q = ease_out(prog(t, 4.0, 0.5))
    _label(ctx, "HE SAID IT WAS NOT HIS DECISION", W / 2, 760, a * q, GREY, 24, "center")
    _src_at(ctx, source, a)


@_paced(3.1)
def split_debate(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE BITCOIN WORLD, SPLIT", W / 2, 240, a, AMBER, 24, "center")
    q1 = ease_out(prog(t, 0.2, 0.5))
    _box(ctx, 200, 340, 700, 380, ICE, a * q1, fill=0.06)
    text(ctx, "FREEZING ANY COINS", 550, 470, ICE, a * q1, align="center", face=HEAD, size=42, bold=True)
    text(ctx, "BREAKS THE PROMISE", 550, 540, INK, a * q1, align="center", face=HEAD, size=42, bold=True)
    q2 = ease_out(prog(t, 1.4, 0.5))
    _box(ctx, 1020, 340, 700, 380, RED, a * q2, fill=0.06)
    text(ctx, "LEAVING $50 BILLION", 1370, 470, RED, a * q2, align="center", face=HEAD, size=42, bold=True)
    text(ctx, "TO A QUANTUM THIEF", 1370, 540, INK, a * q2, align="center", face=HEAD, size=42, bold=True)
    q3 = ease_out(prog(t, 2.6, 0.5))
    text(ctx, "VS", W / 2, 550, GREY, a * q3, align="center", face=MONO, size=44)


@_paced(1.9)
def draft_board(ctx, t, d, v=0, source=None):
    a = fade_io(t, d)
    if v == 0:
        _label(ctx, "PROPOSALS IN THE BITCOIN REPOSITORY", 240, 220, a, AMBER, 22)
        rows = [("BIP-360", "A NEW ADDRESS TYPE", "DRAFT"), ("BIP-361", "SUNSET THE OLD SIGNATURES", "DRAFT"),
                ("ADOPTED", "NOTHING", "0")]
    else:
        _label(ctx, "3 DECEMBER 2026 · NINE BITCOIN DEVELOPERS", 240, 220, a, AMBER, 22)
        rows = [("PRIORITY", "POST-QUANTUM SIGNATURES", "TOP"), ("FIRST DRAFTS", "BY THE END OF JANUARY", "2027"),
                ("DECIDES", "THE PEOPLE WHO RUN BITCOIN", "NOT SATOSHI")]
    for i, (k, s, tag) in enumerate(rows):
        q = ease_out(prog(t, 0.3 + 0.6 * i, 0.4))
        y = 340 + i * 180
        _label(ctx, k, 240, y - 10, a * q, GREY, 22)
        text(ctx, s, 240, y + 60, INK, a * q, face=HEAD, size=50, bold=True)
        _stamp(ctx, tag, 1600, y + 40, AMBER if i < 2 else RED, a, q, size=40)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- 6 · the last move
@_paced(3.5)
def rewards_moving(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "SINCE 3 DECEMBER · EARLY 50-COIN REWARDS ON THE MOVE", 240, 200, a, AMBER, 22)
    cols, s, g = 13, 56, 16
    k = ease_out(prog(t, 0.2, 2.6))
    n = int(130 * k)
    for i in range(140):
        r, c = divmod(i, cols)
        x, y = 240 + c * (s + g), 290 + r * (s + g) * 0.62
        moved = i < n
        _box(ctx, x, y, s, s * 0.5, AMBER if moved else GREY, a * (0.9 if moved else 0.3),
             fill=0.25 if moved else 0.03, lw=1.5, r=4)
    text(ctx, f"{max(n, 0)}+", 1320, 540, AMBER, a, face=MONO, size=110)
    q = ease_out(prog(t, 3.0, 0.5))
    _label(ctx, "MOSTLY ONE EARLY MINER,", 1320, 620, a * q, GREY, 20)
    _label(ctx, "THE TRACKERS SAID", 1320, 655, a * q, GREY, 20)
    _src_at(ctx, source, a)


@_paced(2.6)
def back_posts(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "ADAM BACK, ON X", 240, 210, a, AMBER, 22)
    rows = [("20 DECEMBER", "\u201ci think he'll move them\u201d", INK),
            ("ON DEATH OR LOST KEYS", "\u201cpure speculation\u201d", GREY),
            ("21 DECEMBER", "HIS OWN PREDICTION: SPECULATION TOO", AMBER)]
    for i, (k, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.3 + 0.9 * i, 0.4))
        y = 350 + i * 190
        _label(ctx, k, 240, y - 20, a * q, GREY, 22)
        text(ctx, s, 240, y + 60, col, a * q, face=SERIF if i < 2 else HEAD, size=56, bold=i == 2)
    _src_at(ctx, source, a)


@_paced(2.7)
def fork_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    q0 = ease_out(prog(t, 0.1, 0.5))
    _box(ctx, W / 2 - 160, 260, 320, 120, AMBER, a * q0, fill=0.10)
    text(ctx, "2027?", W / 2, 345, AMBER, a * q0, align="center", face=MONO, size=56)
    k = ease_in_out(prog(t, 0.6, 0.8))
    _arrow(ctx, W / 2 - 60, 390, W / 2 - 60 - 420 * k, 520, GREY, a, 3)
    _arrow(ctx, W / 2 + 60, 390, W / 2 + 60 + 420 * k, 520, GREY, a, 3)
    q1 = ease_out(prog(t, 1.4, 0.5))
    text(ctx, "THEY MOVE", 480, 620, INK, a * q1, align="center", face=HEAD, size=52, bold=True)
    _label(ctx, "SOMEONE STILL HOLDS THE KEYS", 480, 690, a * q1, GREY, 22, "center")
    q2 = ease_out(prog(t, 2.2, 0.5))
    text(ctx, "THEY DON'T", 1440, 620, RED, a * q2, align="center", face=HEAD, size=52, bold=True)
    _label(ctx, "FREEZE THEM, OR LEAVE THEM", 1440, 690, a * q2, GREY, 22, "center")


# ---------------------------------------------------------------- ending
@_paced(1.5)
def status_board(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "STATUS · AS OF 30 DECEMBER 2026", 240, 180, a, AMBER, 22)
    rows = [("\u2248 1.1M", "bitcoin linked to Satoshi by a pattern", AMBER), ("2010", "untouched since, the trackers say", INK),
            ("1", "man who claimed them, ruled a fraud", RED), ("0", "coins moved by the New York lawsuit", INK),
            ("0", "freeze rules adopted", ICE)]
    for i, (n, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.15 + 0.22 * i, 0.4))
        y = 300 + i * 150
        text(ctx, n, 600, y + 40, col, a * q, align="right", face=HEAD, size=80, bold=True)
        text(ctx, s, 660, y + 30, INK, a * q, face=HEAD, size=36)
    _src_at(ctx, source, a)


def gold_finale(ctx, t, d, source=None):
    a = fade_io(t, d)
    s, g = 70, 16
    for c in range(9):
        for r in range(4):
            x = W / 2 - 4.5 * (s + g) + c * (s + g)
            y = 230 + r * (s + g)
            if c == 4:
                rgba(ctx, AMBER, a * (0.75 + 0.15 * math.sin(t * 1.2)))
                ctx.rectangle(x, y, s, s)
                ctx.fill()
            else:
                drift = 0.25 + 0.2 * math.sin(t * 0.9 + c + r)
                _block(ctx, x, y, s, GREY, a * drift, fill=0.02, lw=1.5)
    q = ease_out(prog(t, 1.0, 0.6))
    text(ctx, "IN PLAIN SIGHT", W / 2, 720, INK, a * q, align="center", face=HEAD, size=72, bold=True)
    text(ctx, "NOBODY CAN TOUCH IT", W / 2, 820, AMBER, a * q, align="center", face=HEAD, size=72, bold=True)
    _src_at(ctx, source, a)
