"""Scene templates for ep. 020 (1MDB: where did the $4.5 billion go?). Thomas is voice only.
The episode's symbol: three doors the money left through, and a bill the public pays until 2039.
No real faces. Jho Low is charged, never tried, denies wrongdoing; Najib is convicted (appeal pending).

title_ep        the episode title
yacht_card      Equanimity: ~ $250m (2014) -> seized off Bali (2018) -> sold for $126m (2019) (S5)
fund_promise    borrow -> invest -> build (power plants, property, jobs); if it fails, the public pays (S1, S10)
three_doors     the three waves: Good Star 2009-11 · "Aabar-BVI" 2012 · Malaysian Official 1 2013 (S1)
good_star_flow  1MDB -> "joint venture" (what the banks were told) -> Good Star, Switzerland -> owner: Jho Low (S1)
name_compare    the real Aabar (Abu Dhabi) vs the copy (British Virgin Islands): same name, different owners (S1)
bond_split      2012 bonds: more than 40% of the money raised went through the fake name (S1)
official_one    $681m -> "Malaysian Official 1" (S1)
shopping_list   what the DOJ says the money bought (S3, S4, S5)
yacht_half      $250m paid vs $126m sold: half (S5)
bank_numbers    $6.5bn raised · ~ $600m fees · > $1.6bn bribes (S2, S6)
sentences       Ng 10 years · Leissner 2 years · Goldman > $2.9bn · Najib 15 years (appeal) · Jho Low never tried
verdict_card    26 Dec 2025: guilty on all 25 charges · 15 years · RM 11.4bn fine (S8)
debt_ledger     RM 51.4bn bill · RM 42.5bn paid · RM 31.3bn recovered · RM 20.1bn left for the public (S10)
payments_2039   the debt runs from 2017 to 2039 (S10)
judgment_card   19 Oct 2026: a new hearing for the $3.78bn judgment against Jho Low and his father (S11)
status_board    status as of 30 December 2026
doors_finale    three doors close; one line of light stays: PAID BY THE PUBLIC UNTIL 2039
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


def _arrow(ctx, x1, y1, x2, y2, col, a, lw=3):
    _line(ctx, x1, y1, x2, y2, col, a, lw)
    ang = math.atan2(y2 - y1, x2 - x1)
    rgba(ctx, col, a)
    ctx.move_to(x2, y2)
    ctx.line_to(x2 - 18 * math.cos(ang - 0.45), y2 - 18 * math.sin(ang - 0.45))
    ctx.line_to(x2 - 18 * math.cos(ang + 0.45), y2 - 18 * math.sin(ang + 0.45))
    ctx.close_path()
    ctx.fill()


def _door(ctx, x, y, w, h, col, a, light=0.0, open_=0.0):
    _box(ctx, x, y, w, h, col, a, fill=0.05, lw=2.5, r=4)
    if open_ > 0:
        rgba(ctx, AMBER, a * 0.25 * open_)
        ctx.rectangle(x + 4, y + 4, (w - 8) * open_, h - 8)
        ctx.fill()
    rgba(ctx, col, a)
    ctx.arc(x + w - 26, y + h * 0.55, 6, 0, 2 * math.pi)
    ctx.fill()
    if light > 0:
        rgba(ctx, AMBER, a * light)
        ctx.rectangle(x + 4, y + h + 6, w - 8, 5)
        ctx.fill()


# ---------------------------------------------------------------- title
def title_ep(ctx, t, d):
    a = fade_io(t, d, 0.3, 0.4)
    q = ease_out(prog(t, 0.1, 0.8))
    _label(ctx, "SIPHON FILES · WHERE DID THE MONEY GO?", W / 2, 320, a * q, AMBER, 26, "center")
    rgba(ctx, AMBER, a * q)
    ctx.rectangle(W / 2 - 320 * q, 360, 640 * q, 2)
    ctx.fill()
    text(ctx, "1MDB", W / 2, 520, INK, a * q, align="center", face=HEAD, size=150, bold=True)
    text(ctx, "WHERE DID THE $4.5 BILLION GO?", W / 2, 630, INK, a * ease_out(prog(t, 0.4, 0.8)), align="center",
         face=HEAD, size=60)
    _label(ctx, "A STATE FUND · THREE DOORS · A BILL UNTIL 2039", W / 2, 730, a * ease_out(prog(t, 0.8, 0.6)),
           GREY, 24, "center")


# ---------------------------------------------------------------- cold open
def yacht_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE SUPERYACHT · 90 METRES", 240, 200, a, AMBER, 22)
    rows = [("2014", "BOUGHT", "\u2248 $250 MILLION", INK), ("2018", "SEIZED", "OFF BALI", RED),
            ("2019", "SOLD", "$126 MILLION", AMBER)]
    for i, (yr, k, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.2 + 0.45 * i, 0.4))
        y = 340 + i * 190
        text(ctx, yr, 240, y + 40, GREY, a * q, face=MONO, size=48)
        _label(ctx, k, 470, y - 20, a * q, GREY, 20)
        text(ctx, s, 470, y + 70, col, a * q, face=HEAD, size=72, bold=True)
        if i < 2:
            _line(ctx, 300, y + 80, 300, y + 160, GREY, a * q * 0.4, 2)
    _src_at(ctx, source, a)


def fund_promise(ctx, t, d, source=None):
    a = fade_io(t, d)
    steps = ["BORROW", "INVEST", "BUILD"]
    sub = ["bonds to investors", "a state fund", "plants · property · jobs"]
    for i, s in enumerate(steps):
        q = ease_out(prog(t, 0.15 + 0.35 * i, 0.4))
        x = 260 + i * 520
        _box(ctx, x, 380, 400, 200, AMBER if i == 2 else GREY, a * q, fill=0.06, lw=2, r=12)
        text(ctx, s, x + 200, 485, INK, a * q, align="center", face=HEAD, size=58, bold=True)
        _label(ctx, sub[i], x + 200, 545, a * q, GREY, 17, "center")
        if i < 2:
            _arrow(ctx, x + 410, 480, x + 510, 480, AMBER, a * q, 3)
    q = ease_out(prog(t, 1.4, 0.5))
    text(ctx, "If it fails, the public is left with the debts.", W / 2, 760, RED, a * q, align="center", face=SERIF,
         size=46, bold=True)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- the three doors
DOORS = [("2009-2011", "GOOD STAR", "> $1 BILLION", "a Swiss account"),
         ("2012", "\u201cAABAR\u201d (BVI)", "\u2248 $1.37 BILLION", "a copied name"),
         ("2013", "MALAYSIAN OFFICIAL 1", "$681 MILLION", "a personal account")]


def three_doors(ctx, t, d, upto=3, v=0, source=None):
    a = fade_io(t, d)
    _label(ctx, "ACCORDING TO THE US CIVIL FORFEITURE COMPLAINTS", W / 2, 170, a, GREY, 18, "center")
    for i, (yr, name, amt, how) in enumerate(DOORS):
        vis = i < upto
        on = vis and (i == upto - 1 or v == 1)
        q = ease_out(prog(t, 0.15 + 0.3 * max(0, i - (upto - 1)), 0.5)) if vis else 0
        x = 250 + i * 520
        al = a * (0.25 + 0.75 * q) if vis else a * 0.25
        _door(ctx, x + 60, 250, 280, 420, INK if on else GREY, al, light=0.6 * q if on else 0,
              open_=0.5 * q if vis else 0)
        _label(ctx, yr, x + 200, 730, a * q, GREY, 20, "center")
        text(ctx, name, x + 200, 790, INK, a * q, align="center", face=HEAD, size=34, bold=True)
        text(ctx, amt, x + 200, 870, RED if on else AMBER, a * q, align="center", face=HEAD, size=48, bold=True)
        _label(ctx, how, x + 200, 920, a * q, GREY, 16, "center")
    _src_at(ctx, source, a)


def good_star_flow(ctx, t, d, source=None):
    a = fade_io(t, d)
    q1 = ease_out(prog(t, 0.1, 0.4))
    _box(ctx, 160, 420, 330, 170, AMBER, a * q1, fill=0.07, lw=2, r=12)
    text(ctx, "1MDB", 325, 525, INK, a * q1, align="center", face=HEAD, size=60, bold=True)
    q2 = ease_out(prog(t, 0.5, 0.4))
    _box(ctx, 640, 260, 560, 150, GREY, a * q2, fill=0.04, lw=1.5, r=12)
    text(ctx, "\u201cTHE JOINT VENTURE\u201d", 920, 345, GREY, a * q2, align="center", face=HEAD, size=36, bold=True)
    _label(ctx, "WHAT THE BANKS WERE TOLD", 920, 245, a * q2, GREY, 15, "center")
    _arrow(ctx, 500, 470, 630, 360, GREY, a * q2 * 0.6, 2)
    q3 = ease_out(prog(t, 1.0, 0.4))
    _box(ctx, 640, 600, 560, 170, RED, a * q3, fill=0.07, lw=2, r=12)
    text(ctx, "GOOD STAR LIMITED", 920, 690, INK, a * q3, align="center", face=HEAD, size=40, bold=True)
    _label(ctx, "SWISS BANK ACCOUNT", 920, 735, a * q3, GREY, 16, "center")
    _arrow(ctx, 500, 540, 630, 660, RED, a * q3, 4)
    q4 = ease_out(prog(t, 1.6, 0.4))
    _box(ctx, 1360, 600, 420, 170, AMBER, a * q4, fill=0.07, lw=2, r=12)
    _label(ctx, "OWNED BY", 1570, 650, a * q4, GREY, 16, "center")
    text(ctx, "JHO LOW", 1570, 715, AMBER, a * q4, align="center", face=HEAD, size=52, bold=True)
    _label(ctx, "ALLEGED · HE DENIES WRONGDOING", 1570, 805, a * q4, GREY, 14, "center")
    _arrow(ctx, 1210, 685, 1350, 685, AMBER, a * q4, 4)
    _stamp(ctx, "NOT TRUE", 1390, 335, RED, a, ease_out(prog(t, 2.1, 0.4)), size=40, rot=-0.08)
    _src_at(ctx, source, a)


def name_compare(ctx, t, d, source=None):
    a = fade_io(t, d)
    cols = [("THE REAL ONE", "Aabar Investments PJS", "ABU DHABI · PART OF A STATE INVESTOR", INK),
            ("THE COPY", "Aabar Investments PJS Limited", "BRITISH VIRGIN ISLANDS · NO REAL LINK", RED)]
    for i, (k, name, where, col) in enumerate(cols):
        q = ease_out(prog(t, 0.2 + 0.7 * i, 0.5))
        x = 200 + i * 790
        _box(ctx, x, 300, 730, 420, col, a * q, fill=0.05, lw=2, r=14)
        _label(ctx, k, x + 40, 360, a * q, col if i else AMBER, 20)
        for j, ln in enumerate(wrap(ctx, name, 640, face=SERIF, size=54, bold=True)):
            text(ctx, ln, x + 40, 470 + j * 70, INK, a * q, face=SERIF, size=54, bold=True)
        _label(ctx, where, x + 40, 670, a * q, GREY, 16)
    q = ease_out(prog(t, 1.8, 0.5))
    text(ctx, "Same name. Different owners.", W / 2, 860, AMBER, a * q, align="center", face=HEAD, size=56,
         bold=True)
    _src_at(ctx, source, a)


def bond_split(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "2012 · TWO BOND SALES · THE MONEY RAISED", 220, 300, a, GREY, 20)
    q = ease_out(prog(t, 0.2, 0.7))
    x0, y0, w, h = 220, 340, 1480, 150
    rgba(ctx, GREY, a * 0.25)
    rrect(ctx, x0, y0, w * q, h, 10)
    ctx.fill()
    q2 = ease_out(prog(t, 0.9, 0.7))
    rgba(ctx, RED, a * 0.8)
    rrect(ctx, x0, y0, w * 0.41 * q2, h, 10)
    ctx.fill()
    text(ctx, "> 40%", x0 + 30, y0 + 105, INK, a * q2, face=HEAD, size=80, bold=True)
    _label(ctx, "\u2248 $1.37 BILLION · THROUGH THE COPIED NAME", x0, y0 + h + 60, a * q2, RED, 24)
    _label(ctx, "THE REST · BOOKED BY THE FUND", x0 + w, y0 + h + 110, a * q2 * 0.8, GREY, 20, "right")
    _src_at(ctx, source, a)


def official_one(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "2013 · A THIRD BOND SALE", W / 2, 260, a, GREY, 22, "center")
    q = ease_out(prog(t, 0.2, 0.9))
    text(ctx, f"${int(681 * q)} MILLION", W / 2, 470, RED, a, align="center", face=HEAD, size=150, bold=True)
    q2 = ease_out(prog(t, 1.0, 0.5))
    _arrow(ctx, W / 2, 530, W / 2, 640, AMBER, a * q2, 4)
    _box(ctx, W / 2 - 520, 660, 1040, 170, AMBER, a * q2, fill=0.06, lw=2, r=12)
    _label(ctx, "PERSONAL BANK ACCOUNT OF", W / 2, 715, a * q2, GREY, 18, "center")
    text(ctx, "\u201cMALAYSIAN OFFICIAL 1\u201d", W / 2, 790, INK, a * q2, align="center", face=SERIF, size=58,
         bold=True)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- the shopping list
ITEMS = [("A MANSION", "BEVERLY HILLS"), ("A PENTHOUSE", "NEW YORK"), ("A HOUSE", "LONDON"),
         ("A HOTEL STAKE", "BEVERLY HILLS"), ("PAINTINGS", "VAN GOGH · MONET · PICASSO · BASQUIAT"),
         ("DIAMONDS", "JEWELLERY WORTH MILLIONS"), ("A FILM", "THE WOLF OF WALL STREET"),
         ("A SUPERYACHT", "EQUANIMITY")]


def shopping_list(ctx, t, d, upto=8, v=0, source=None):
    a = fade_io(t, d)
    _label(ctx, "WHAT THE MONEY BOUGHT · ACCORDING TO THE US JUSTICE DEPARTMENT", 220, 160, a, AMBER, 20)
    for i, (k, s) in enumerate(ITEMS):
        vis = i < upto
        q = ease_out(prog(t, 0.1 + 0.18 * max(0, i - (upto - 3)), 0.4)) if vis else 0
        col_i, row = i % 2, i // 2
        x, y = 220 + col_i * 760, 250 + row * 190
        on = vis and i >= upto - 1 if v == 0 else vis
        al = a * (q if vis else 0.15)
        text(ctx, f"{i + 1:02d}", x, y + 50, AMBER if on else GREY, al, face=MONO, size=40)
        text(ctx, k, x + 100, y + 40, INK, al, face=HEAD, size=44, bold=True)
        _label(ctx, s, x + 102, y + 85, al, GREY, 16)
        _line(ctx, x, y + 120, x + 680, y + 120, GREY, al * 0.25, 1)
    _src_at(ctx, source, a)


def yacht_half(ctx, t, d, source=None):
    a = fade_io(t, d)
    x0, w = 220, 1150
    for i, (k, val, col, frac) in enumerate([("PAID, 2014 (REPORTED)", "\u2248 $250M", INK, 1.0),
                                             ("SOLD, 2019", "$126M", AMBER, 126 / 250)]):
        q = ease_out(prog(t, 0.2 + 0.7 * i, 0.7))
        y = 360 + i * 260
        _label(ctx, k, x0, y - 25, a * q, GREY, 20)
        rgba(ctx, col, a * 0.75)
        rrect(ctx, x0, y, w * frac * q, 120, 10)
        ctx.fill()
        text(ctx, val, x0 + w * frac * q + 30, y + 85, col, a * q, face=HEAD, size=70, bold=True)
    _stamp(ctx, "HALF", 1500, 860, RED, a, ease_out(prog(t, 1.7, 0.4)), size=56, rot=-0.06)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- the bankers
def bank_numbers(ctx, t, d, source=None):
    a = fade_io(t, d)
    rows = [("$6.5B", "IN BONDS ARRANGED FOR THE FUND", INK), ("\u2248 $600M", "IN FEES FOR THE BANK", AMBER),
            ("> $1.6B", "IN BRIBES TO OFFICIALS, PROSECUTORS SAID", RED)]
    for i, (n, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.2 + 0.4 * i, 0.4))
        y = 330 + i * 200
        text(ctx, n, 700, y + 50, col, a * q, align="right", face=HEAD, size=100, bold=True)
        _label(ctx, s, 760, y + 30, a * q, INK, 24)
    _src_at(ctx, source, a)


SENT = [("ROGER NG", "FORMER BANKER · CONVICTED BY A JURY", "10 YEARS", RED),
        ("TIM LEISSNER", "FORMER BANKER · PLEADED GUILTY · COOPERATED", "2 YEARS", AMBER),
        ("THE BANK", "MALAYSIAN UNIT PLEADED GUILTY", "> $2.9B", RED),
        ("NAJIB RAZAK", "FORMER PRIME MINISTER · CONVICTED · APPEALING", "15 YEARS", RED),
        ("JHO LOW", "CHARGED IN THE US AND MALAYSIA · DENIES IT", "NEVER TRIED", GREY)]


def sentences(ctx, t, d, upto=5, v=0, source=None):
    a = fade_io(t, d)
    _label(ctx, "WHERE THE CASES STAND", 220, 190, a, AMBER, 22)
    for i, (n, r, s, col) in enumerate(SENT):
        vis = i < upto
        q = ease_out(prog(t, 0.1 + 0.18 * max(0, i - (upto - 2)), 0.4)) if vis else 0
        y = 280 + i * 140
        al = a * (q if vis else 0.15)
        text(ctx, n, 220, y + 36, INK, al, face=HEAD, size=44, bold=True)
        _label(ctx, r, 222, y + 76, al, GREY, 15)
        text(ctx, s, W - 220, y + 44, col, al, align="right", face=HEAD, size=56, bold=True)
        _line(ctx, 220, y + 110, W - 220, y + 110, GREY, al * 0.25, 1)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- who pays
def verdict_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "HIGH COURT · 26 DECEMBER 2025", W / 2, 230, a, GREY, 22, "center")
    q = ease_out(prog(t, 0.2, 0.5))
    text(ctx, "GUILTY", W / 2, 400, RED, a * q, align="center", face=HEAD, size=150, bold=True)
    q2 = ease_out(prog(t, 0.7, 0.5))
    text(ctx, "4 counts of abuse of power · 21 of money laundering", W / 2, 490, INK, a * q2, align="center",
         face=SERIF, size=40)
    for i, (n, s) in enumerate([("15 YEARS", "IN PRISON"), ("RM 11.4 BILLION", "FINE · \u2248 $2.8 BILLION")]):
        q3 = ease_out(prog(t, 1.1 + 0.35 * i, 0.4))
        x = W / 2 - 400 + i * 800
        text(ctx, n, x, 680, AMBER, a * q3, align="center", face=HEAD, size=64, bold=True)
        _label(ctx, s, x, 730, a * q3, GREY, 18, "center")
    _label(ctx, "APPEAL PENDING", W / 2, 860, a * ease_out(prog(t, 1.8, 0.4)), INK, 22, "center")
    _src_at(ctx, source, a)


def debt_ledger(ctx, t, d, v=0, source=None):
    a = fade_io(t, d)
    _label(ctx, "MALAYSIA'S FINANCE MINISTRY · OCTOBER 2026 · BILLIONS OF RINGGIT", 220, 190, a, AMBER, 20)
    rows = [("51.4", "THE TOTAL BILL FOR 1MDB'S DEBTS", INK), ("42.5", "ALREADY PAID BY THE GOVERNMENT", INK),
            ("31.3", "RECOVERED SO FAR", GREEN), ("20.1", "LEFT FOR THE PUBLIC, IF NOTHING MORE COMES BACK", RED)]
    n = 2 if v == 0 else 4
    for i, (num, s, col) in enumerate(rows[:n]):
        q = ease_out(prog(t, 0.15 + 0.35 * max(0, i - (n - 2)), 0.4))
        y = 300 + i * 160
        text(ctx, "RM " + num, 680, y + 50, col, a * q, align="right", face=HEAD, size=90, bold=True)
        _label(ctx, s, 740, y + 30, a * q, INK, 24)
        rgba(ctx, col, a * q * 0.5)
        ctx.rectangle(740, y + 55, 900 * float(num) / 51.4 * q, 10)
        ctx.fill()
    _src_at(ctx, source, a)


def payments_2039(ctx, t, d, source=None):
    a = fade_io(t, d)
    x0, x1, y = 220, W - 220, 520
    q = ease_out(prog(t, 0.2, 1.2))
    _line(ctx, x0, y, x1, y, GREY, a * 0.4, 3)
    span = 2039 - 2017
    now = (2026.9 - 2017) / span
    rgba(ctx, AMBER, a)
    ctx.rectangle(x0, y - 4, (x1 - x0) * now * min(1, q * 1.5), 8)
    ctx.fill()
    for yr in (2017, 2020, 2026, 2030, 2035, 2039):
        u = (yr - 2017) / span
        x = x0 + (x1 - x0) * u
        k = ease_out(prog(t, 0.2 + 1.2 * u * 0.8, 0.3))
        _line(ctx, x, y - 18, x, y + 18, INK, a * k, 2)
        text(ctx, str(yr), x, y + 70, RED if yr == 2039 else INK, a * k, align="center", face=MONO, size=34,
             bold=yr == 2039)
    _label(ctx, "PAYMENTS ON 1MDB'S DEBTS · PRINCIPAL AND INTEREST", x0, y - 230, a, GREY, 20)
    text(ctx, "Today", x0 + (x1 - x0) * now, y - 110, AMBER, a * ease_out(prog(t, 1.0, 0.4)), align="center",
         face=SERIF, size=40, bold=True)
    _src_at(ctx, source, a)


def judgment_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "COURT OF APPEAL · 19 OCTOBER 2026", 240, 230, a, GREY, 22)
    q = ease_out(prog(t, 0.2, 0.6))
    text(ctx, "$3.78 BILLION", 240, 400, AMBER, a * q, face=HEAD, size=130, bold=True)
    rows = [("CLAIMED FROM", "Jho Low and his father"), ("WHAT CHANGED", "a fresh hearing, a chance to go further"),
            ("IN COURT", "neither of them, nor a lawyer")]
    for i, (k, s) in enumerate(rows):
        q2 = ease_out(prog(t, 0.7 + 0.3 * i, 0.4))
        _label(ctx, k, 240, 530 + i * 100, a * q2, GREY, 18)
        text(ctx, s, 640, 542 + i * 100, INK, a * q2, face=HEAD, size=42, bold=True)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- ending
def status_board(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "STATUS · AS OF 30 DECEMBER 2026", 240, 180, a, AMBER, 22)
    rows = [("$4.5B+", "taken from 1MDB, the US says", INK), ("3", "doors: Good Star · the copied name · one account", AMBER),
            ("\u2248 $1.4B", "returned by the US so far", GREEN), ("RM 20.1B", "still left for the public", RED),
            ("0", "days on trial for Jho Low", RED)]
    for i, (n, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.15 + 0.22 * i, 0.4))
        y = 300 + i * 150
        text(ctx, n, 600, y + 40, col, a * q, align="right", face=HEAD, size=80, bold=True)
        text(ctx, s, 660, y + 30, INK, a * q, face=HEAD, size=36)
    _src_at(ctx, source, a)


def doors_finale(ctx, t, d, source=None):
    a = fade_io(t, d)
    for i in range(3):
        k = ease_in_out(prog(t, 0.2 + 0.3 * i, 0.6))
        x = W / 2 - 520 + i * 360
        _door(ctx, x, 260, 300, 440, GREY, a, light=0.5 * (1 - k) + (0.8 * k if i == 2 else 0), open_=0.6 * (1 - k))
    q = ease_out(prog(t, 1.4, 0.6))
    text(ctx, "PAID BY THE PUBLIC", W / 2, 840, INK, a * q, align="center", face=HEAD, size=70, bold=True)
    text(ctx, "UNTIL 2039", W / 2, 930, RED, a * q, align="center", face=HEAD, size=70, bold=True)
    _src_at(ctx, source, a)
