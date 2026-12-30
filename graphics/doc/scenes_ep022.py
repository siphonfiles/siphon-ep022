"""Scene templates for ep. 022 (Chen Zhi, the Prince Group and the 127,271 bitcoin). Thomas is voice only.
The episode's symbol: a key. Who holds it, how it changed hands, who it unlocks for.
Chen Zhi: charged / accused, never tried in public; the Prince Group denies wrongdoing. China's claim: claimed.

title_ep         the episode title
prince_card      Prince Group: property, banking, hotels, aviation; dozens of businesses, 30+ countries (S1)
london_assets    £100M office tower (City), £12M mansion (Avenue Road) (S6)
spending_list    yachts, private jets, luxury watches, a Picasso via a New York auction house (S1, alleged)
pig_steps        the pig-butchering script: stranger -> friend -> "investment" -> withdraw: blocked (S1)
wash_flow        scam money -> mining -> "new" coins: no history (S1, S8: the DOJ's allegation)
hash_share       LuBian ~6% of global hashrate, China + Iran (S2)
vanish_card      28 Dec 2020: 127,426 BTC out, ~$3.5B then (S2)
weak_key         a weak random number: the key space that should be astronomical, guessed (S2, S3)
op_return        LuBian's messages on the chain: "Please return our funds, we'll pay a reward." (S3)
dormant_line     Dec 2020 -> 3.5 years still -> mid-2024 moved -> Aug 2025 Arkham -> 14 Oct 2025 DOJ (S2, S3, S1)
custody_card     127,271 BTC · in U.S. custody · 25 addresses · how: not disclosed (S1, S4, S8)
three_versions   DOJ / China (CVERC) / an unknown hacker first (S1, S5, S3)
sanctions_card   14 Oct 2025: 146 targets (US + UK); 19 London properties frozen (S4, S6)
route_map        charged in New York, arrested in Cambodia, sent to Beijing (S1, S7)
court_steps      claims filed -> 9 rejected 25 Sep 2026 -> appeal 24 Nov -> 16 Dec order -> not final (S9-S11)
value_drop       $15B (Oct 2025) -> ~$6B (late Dec 2026), same coins (S10, S12)
status_board     status as of 30 December 2026
finale_msg       the message still on the chain
"""
import math

from engine import (W, H, AMBER, INK, GREY, DIM, RED, BG, MONO, HEAD, SERIF,
                    clamp, ease_out, ease_in_out, prog, fade_io, rgba, text, rrect, wrap)
from scenes_ep013 import _label, _src
from scenes_ep017 import _box, _dot, _line, _stamp
from scenes_ep021 import _paced, _arrow, _strike


def _src_at(ctx, source, a):
    if source:
        _src(ctx, source, a)


def _key(ctx, x, y, s, col, a, teeth=(1, 3, 2, 3, 1)):
    """A simple key: ring + shaft + teeth. (x, y) = ring centre, s = ring radius."""
    rgba(ctx, col, a)
    ctx.set_line_width(max(2.0, s * 0.12))
    ctx.new_path()
    ctx.arc(x, y, s, 0, 2 * math.pi)
    ctx.stroke()
    ctx.arc(x, y, s * 0.42, 0, 2 * math.pi)
    ctx.stroke()
    L = s * 4.2
    ctx.rectangle(x + s, y - s * 0.16, L, s * 0.32)
    ctx.fill()
    for i, h in enumerate(teeth):
        ctx.rectangle(x + s + L - (i + 1) * s * 0.5, y + s * 0.16, s * 0.3, s * 0.18 * h)
        ctx.fill()


# ---------------------------------------------------------------- title
def title_ep(ctx, t, d):
    a = fade_io(t, d, 0.3, 0.4)
    q = ease_out(prog(t, 0.1, 0.8))
    _label(ctx, "SIPHON FILES · WHERE DID THE MONEY GO?", W / 2, 300, a * q, AMBER, 26, "center")
    rgba(ctx, AMBER, a * q)
    ctx.rectangle(W / 2 - 320 * q, 340, 640 * q, 2)
    ctx.fill()
    text(ctx, "THE $15 BILLION", W / 2, 500, INK, a * q, align="center", face=HEAD, size=118, bold=True)
    text(ctx, "BITCOIN SEIZURE", W / 2, 620, INK, a * q, align="center", face=HEAD, size=118, bold=True)
    text(ctx, "WHO REALLY HAS THE KEYS?", W / 2, 730, AMBER, a * ease_out(prog(t, 0.5, 0.8)), align="center",
         face=HEAD, size=56)
    _label(ctx, "THE PRINCE · THE MINE · THE KEYS · THE MONEY", W / 2, 820, a * ease_out(prog(t, 0.9, 0.6)),
           GREY, 24, "center")


# ---------------------------------------------------------------- 1 · the prince
@_paced(2.6)
def prince_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "PRINCE GROUP · FOUNDED AROUND 2015", 240, 210, a, AMBER, 22)
    items = ["PROPERTY", "BANKING", "HOTELS", "AVIATION"]
    for i, s in enumerate(items):
        q = ease_out(prog(t, 0.2 + 0.35 * i, 0.4))
        x = 240 + i * 360
        _box(ctx, x, 320, 320, 170, INK, a * q, fill=0.05, lw=2, r=10)
        text(ctx, s, x + 160, 425, INK, a * q, align="center", face=HEAD, size=44, bold=True)
    q = ease_out(prog(t, 1.8, 0.6))
    text(ctx, "DOZENS OF BUSINESSES", 240, 640, AMBER, a * q, face=HEAD, size=72, bold=True)
    text(ctx, "IN MORE THAN 30 COUNTRIES", 240, 730, INK, a * q, face=HEAD, size=52)
    _src_at(ctx, source, a)


@_paced(2.4)
def london_assets(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "LONDON", 240, 210, a, AMBER, 22)
    rows = [("\u00a3100M", "AN OFFICE TOWER IN THE CITY OF LONDON"), ("\u00a312M", "A MANSION ON AVENUE ROAD")]
    for i, (n, s) in enumerate(rows):
        q = ease_out(prog(t, 0.2 + 0.8 * i, 0.5))
        y = 380 + i * 260
        text(ctx, n, 240, y, AMBER if i == 0 else INK, a * q, face=HEAD, size=140, bold=True)
        _label(ctx, s, 245, y + 70, a * q, GREY, 26)
    _src_at(ctx, source, a)


@_paced(2.8)
def spending_list(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "WHAT PROSECUTORS SAY THE MONEY BOUGHT", 240, 200, a, AMBER, 22)
    items = ["YACHTS", "PRIVATE JETS", "LUXURY WATCHES", "A PICASSO \u00b7 VIA A NEW YORK AUCTION HOUSE"]
    for i, s in enumerate(items):
        q = ease_out(prog(t, 0.2 + 0.5 * i, 0.4))
        y = 330 + i * 140
        _dot(ctx, 262, y - 18, 9, AMBER if i == 3 else GREY, a * q)
        text(ctx, s, 300, y, INK if i < 3 else AMBER, a * q, face=HEAD, size=56 if i < 3 else 46, bold=True)
    _label(ctx, "ALLEGED · NOT PROVEN IN COURT", 240, 900, a * ease_out(prog(t, 2.4, 0.4)), GREY, 20)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- 2 · the compounds
@_paced(3.6)
def pig_steps(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE SCRIPT · \u201cPIG BUTCHERING\u201d", 240, 210, a, AMBER, 22)
    steps = [("1", "A STRANGER\nMESSAGES YOU", INK), ("2", "BECOMES\nA FRIEND", INK), ("3", "SHOWS YOU AN\nINVESTMENT", AMBER),
             ("4", "WITHDRAW?\nBLOCKED", RED)]
    for i, (n, s, col) in enumerate(steps):
        q = ease_out(prog(t, 0.2 + 0.7 * i, 0.45))
        x = 240 + i * 370
        _box(ctx, x, 330, 340, 330, col, a * q, fill=0.07, lw=2.5, r=14)
        text(ctx, n, x + 30, 410, col, a * q, face=MONO, size=48)
        for j, ln in enumerate(s.split("\n")):
            text(ctx, ln, x + 26, 520 + j * 52, INK, a * q, face=HEAD, size=32, bold=True)
        if i:
            _arrow(ctx, x - 34, 495, x - 6, 495, GREY, a * q * 0.7, 2.5)
    q = ease_out(prog(t, 3.0, 0.5))
    text(ctx, "Every deposit is real. Every profit on the screen is not.", 240, 800, GREY, a * q, face=SERIF,
         size=40, bold=False)
    _src_at(ctx, source, a)


@_paced(3.2)
def wash_flow(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "WHAT THE JUSTICE DEPARTMENT ALLEGES", 240, 210, a, AMBER, 22)
    nodes = [("SCAM MONEY", RED), ("MINING", GREY), ("\u201cNEW\u201d BITCOIN", AMBER)]
    for i, (s, col) in enumerate(nodes):
        q = ease_out(prog(t, 0.2 + 0.9 * i, 0.5))
        x = 240 + i * 520
        _box(ctx, x, 400, 420, 200, col, a * q, fill=0.08, lw=3, r=16)
        text(ctx, s, x + 210, 520, col if i != 1 else INK, a * q, align="center", face=HEAD, size=50, bold=True)
        if i:
            _arrow(ctx, x - 92, 500, x - 12, 500, INK, a * q * 0.8, 3)
    q = ease_out(prog(t, 2.6, 0.5))
    text(ctx, "NO HISTORY \u00b7 NO VICTIM \u00b7 NO TRAIL", 240 + 2 * 520 + 210, 680, INK, a * q, align="center",
         face=MONO, size=30)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- 3 · the mine
@_paced(2.6)
def hash_share(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "2020 \u00b7 SHARE OF ALL BITCOIN MINING", 240, 210, a, AMBER, 22)
    x0, y0, w, h = 240, 360, 1440, 110
    _box(ctx, x0, y0, w, h, GREY, a, fill=0.05, lw=2, r=8)
    q = ease_out(prog(t, 0.4, 1.0))
    rgba(ctx, AMBER, a * 0.85)
    ctx.rectangle(x0, y0, w * 0.06 * q, h)
    ctx.fill()
    text(ctx, f"LUBIAN \u2248 {6 * q:.0f}%", x0, y0 + 220, AMBER, a * q, face=HEAD, size=96, bold=True)
    q2 = ease_out(prog(t, 1.6, 0.5))
    text(ctx, "MACHINES IN CHINA AND IN IRAN", x0, y0 + 330, INK, a * q2, face=HEAD, size=48)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- 4 · the vanishing
@_paced(2.4)
def vanish_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "28 DECEMBER 2020", 240, 210, a, AMBER, 22)
    q = ease_out(prog(t, 0.2, 1.2))
    n = int(127426 * q)
    text(ctx, f"{n:,} BTC", 240, 470, INK, a, face=MONO, size=150)
    _strike(ctx, 240, 400, 1240 * ease_in_out(prog(t, 1.5, 0.4)), RED, a * 0.0, 1)
    q2 = ease_out(prog(t, 1.4, 0.5))
    text(ctx, "LEFT LUBIAN'S WALLETS", 240, 580, RED, a * q2, face=HEAD, size=64, bold=True)
    _label(ctx, "\u2248 $3.5 BILLION AT THE TIME \u00b7 NOBODY ANNOUNCED IT", 245, 660, a * q2, GREY, 24)
    _src_at(ctx, source, a)


@_paced(3.0)
def weak_key(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "A PRIVATE KEY SHOULD BE A RANDOM NUMBER THIS BIG", 240, 200, a, AMBER, 22)
    digits = "115792089237316195423570985008687907852837564279074904382605163141518161494337"
    q = prog(t, 0.1, 1.0)
    shown = digits[: int(len(digits) * q)]
    for r in range(2):
        text(ctx, shown[r * 39:(r + 1) * 39], 240, 320 + r * 70, INK, a * 0.85, face=MONO, size=48)
    q2 = ease_out(prog(t, 1.4, 0.5))
    _label(ctx, "LUBIAN'S KEYS CAME FROM A WEAK GENERATOR \u00b7 ANALYSTS SAY", 240, 520, a * q2, GREY, 22)
    k = 0
    for i in range(8):
        qq = ease_out(prog(t, 1.6 + 0.12 * i, 0.2))
        x = 240 + i * 175
        col = AMBER if i == 6 else GREY
        k = qq
        _box(ctx, x, 580, 150, 120, col, a * qq, fill=0.06 if i != 6 else 0.20, lw=2, r=8)
        text(ctx, f"{(i * 9973 + 42) % 100000:05d}", x + 75, 655, col, a * qq, align="center", face=MONO, size=30)
    q3 = ease_out(prog(t, 2.6, 0.4))
    text(ctx, "SMALL ENOUGH TO GUESS.", 240, 830, RED, a * q3, face=HEAD, size=64, bold=True)
    _src_at(ctx, source, a)


@_paced(3.2)
def op_return(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "WRITTEN INTO THE BLOCKCHAIN \u00b7 LUBIAN \u2192 THE THIEF'S ADDRESSES", 240, 190, a, AMBER, 22)
    for i in range(6):
        q = ease_out(prog(t, 0.1 + 0.25 * i, 0.35))
        y = 270 + i * 92
        _box(ctx, 240, y, 1440, 74, GREY, a * q * (1.0 - 0.12 * i), fill=0.05, lw=1.5, r=6)
        text(ctx, "OP_RETURN", 268, y + 49, GREY, a * q * (1.0 - 0.12 * i), face=MONO, size=24)
        text(ctx, "Please return our funds, we'll pay a reward.", 470, y + 50, INK, a * q * (1.0 - 0.12 * i),
             face=MONO, size=34)
    q = ease_out(prog(t, 2.2, 0.5))
    text(ctx, "HUNDREDS OF TIMES. NO REPLY.", 240, 900, AMBER, a * q, face=HEAD, size=56, bold=True)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- 5 · the keys
@_paced(3.8)
def dormant_line(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE SAME COINS", 240, 200, a, AMBER, 22)
    x0, x1, y = 300, 1640, 520
    q = ease_in_out(prog(t, 0.1, 2.6))
    _line(ctx, x0, y, x0 + (x1 - x0) * q, y, GREY, a * 0.8, 3)
    marks = [(0.00, "DEC 2020", "LEFT LUBIAN", RED), (0.45, "MID-2024", "FIRST MOVE", INK),
             (0.72, "AUG 2025", "ARKHAM GOES PUBLIC", INK), (1.00, "14 OCT 2025", "IN U.S. CUSTODY", AMBER)]
    for i, (p, top, bot, col) in enumerate(marks):
        qq = ease_out(prog(t, 0.1 + 2.6 * p, 0.4))
        x = x0 + (x1 - x0) * p
        _dot(ctx, x, y, 14, col, a * qq)
        text(ctx, top, x, y - 60, col, a * qq, align="center", face=MONO, size=30)
        text(ctx, bot, x, y + 90, INK, a * qq, align="center", face=HEAD, size=32, bold=True)
    q2 = ease_out(prog(t, 1.0, 0.5))
    text(ctx, "3\u00bd YEARS UNTOUCHED", (x0 + x0 + (x1 - x0) * 0.45) / 2, y - 150, GREY, a * q2, align="center",
         face=HEAD, size=34)
    _src_at(ctx, source, a)


@_paced(2.8)
def custody_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "14 OCTOBER 2025 \u00b7 THE JUSTICE DEPARTMENT", 240, 200, a, AMBER, 22)
    q = ease_out(prog(t, 0.2, 0.9))
    text(ctx, f"{int(127271 * q):,} BTC", 240, 420, INK, a, face=MONO, size=140)
    q1 = ease_out(prog(t, 0.9, 0.4))
    _stamp(ctx, "IN U.S. CUSTODY", 1480, 380, AMBER, a, q1, size=54, rot=-0.06)
    q2 = ease_out(prog(t, 1.6, 0.4))
    _label(ctx, "25 WALLET ADDRESSES LISTED IN THE INDICTMENT", 245, 600, a * q2, GREY, 24)
    q3 = ease_out(prog(t, 2.2, 0.4))
    text(ctx, "HOW IT GOT THE KEYS: NOT DISCLOSED", 240, 790, RED, a * q3, face=HEAD, size=52, bold=True)
    _src_at(ctx, source, a)


@_paced(3.0)
def three_versions(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THREE VERSIONS \u00b7 NO PROOF MADE PUBLIC FOR ANY", 240, 200, a, AMBER, 22)
    cols = [("THE JUSTICE DEPARTMENT", "Scam money, laundered\nthrough mining,\nseized lawfully.", INK),
            ("CHINA'S CVERC", "A state-level hack\nin 2020. \u201cThieves\nstealing from thieves.\u201d", RED),
            ("AN ANALYTICS FIRM", "An unknown hacker\ntook them first.\nInvestigators later.", GREY)]
    for i, (h, body, col) in enumerate(cols):
        q = ease_out(prog(t, 0.2 + 0.7 * i, 0.45))
        x = 240 + i * 490
        _box(ctx, x, 290, 450, 540, col, a * q, fill=0.06, lw=2.5, r=14)
        _key(ctx, x + 70, 370, 26, col, a * q)
        _label(ctx, h, x + 30, 470, a * q, col, 22, maxw=400)
        for j, ln in enumerate(body.split("\n")):
            text(ctx, ln, x + 30, 560 + j * 58, INK, a * q, face=HEAD, size=31, bold=False)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- 6 · the handcuffs
@_paced(2.4)
def sanctions_card(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "14 OCTOBER 2025 \u00b7 WASHINGTON + LONDON", 240, 210, a, AMBER, 22)
    q = ease_out(prog(t, 0.2, 0.8))
    text(ctx, f"{int(146 * q)}", 240, 470, INK, a, face=HEAD, size=200, bold=True)
    _label(ctx, "PEOPLE AND COMPANIES SANCTIONED", 250, 540, a * q, GREY, 26)
    q2 = ease_out(prog(t, 1.2, 0.6))
    text(ctx, "19 LONDON PROPERTIES FROZEN", 240, 720, AMBER, a * q2, face=HEAD, size=60, bold=True)
    _src_at(ctx, source, a)


@_paced(3.2)
def route_map(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "JANUARY 2026", 240, 200, a, AMBER, 22)
    pts = {"NEW YORK": (360, 470), "PHNOM PENH": (1300, 720), "BEIJING": (1420, 360)}
    for name, (x, y) in pts.items():
        col = AMBER if name == "BEIJING" else (GREY if name == "NEW YORK" else INK)
        _dot(ctx, x, y, 14, col, a)
        ly = y - 40 if name == "BEIJING" else y + 60
        text(ctx, name, x, ly, col, a, align="center", face=MONO, size=30)
    q1 = ease_out(prog(t, 0.3, 0.5))
    text(ctx, "CHARGED HERE", 360, 400, GREY, a * q1, align="center", face=HEAD, size=30)
    q2 = ease_in_out(prog(t, 1.0, 1.0))
    x0, y0 = pts["PHNOM PENH"]
    x1, y1 = pts["BEIJING"]
    if q2 > 0:
        _arrow(ctx, x0, y0 - 20, x0 + (x1 - x0) * q2, y0 - 20 + (y1 + 20 - y0) * q2, AMBER, a, 4)
    q3 = ease_out(prog(t, 2.1, 0.4))
    _line(ctx, x0 - 40, y0 - 40, 420, 500, RED, a * q3 * 0.6, 3, dash=[14, 12])
    _stamp(ctx, "NOT NEW YORK", 800, 620, RED, a, q3, size=44, rot=-0.08)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- 7 · who gets paid
@_paced(3.6)
def court_steps(ctx, t, d, source=None, upto=5):
    a = fade_io(t, d)
    _label(ctx, "BROOKLYN \u00b7 THE FORFEITURE CASE", 240, 200, a, AMBER, 22)
    steps = [("OCT 2025", "COMPLAINT FILED", INK), ("2026", "CLAIMS FROM VICTIMS", INK),
             ("25 SEP 2026", "9 CLAIMS REJECTED", RED), ("24 NOV 2026", "ONE APPEAL", GREY),
             ("16 DEC 2026", "STILL BEING FOUGHT", AMBER)]
    for i, (dt, s, col) in enumerate(steps[:upto]):
        q = ease_out(prog(t, 0.2 + 0.6 * i, 0.4))
        y = 300 + i * 125
        _dot(ctx, 262, y - 14, 10, col, a * q)
        if i:
            _line(ctx, 262, y - 125 + 4, 262, y - 28, GREY, a * q * 0.5, 2)
        text(ctx, dt, 300, y, GREY, a * q, face=MONO, size=30)
        text(ctx, s, 640, y, col, a * q, face=HEAD, size=46, bold=True)
    _src_at(ctx, source, a)


@_paced(3.0)
def value_drop(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "THE SAME 127,271 BITCOIN", 240, 200, a, AMBER, 22)
    base, top = 860, 300
    hmax = base - top
    bars = [("OCT 2025", 15.0, INK), ("LATE DEC 2026", 6.2, RED)]
    for i, (lab, v, col) in enumerate(bars):
        q = ease_out(prog(t, 0.2 + 0.9 * i, 0.8))
        x = 420 + i * 640
        h = hmax * v / 15.0 * q
        rgba(ctx, col, a * 0.75)
        ctx.rectangle(x, base - h, 300, h)
        ctx.fill()
        text(ctx, f"\u2248 ${v:.0f}B" if i else "$15B", x + 150, base - h - 30, col, a * q, align="center",
             face=HEAD, size=70, bold=True)
        text(ctx, lab, x + 150, base + 60, GREY, a, align="center", face=MONO, size=28)
    q = ease_out(prog(t, 2.2, 0.5))
    text(ctx, "NOT ONE COIN SPENT", W / 2 + 330, 520, AMBER, a * q, align="left", face=HEAD, size=44, bold=True)
    _src_at(ctx, source, a)


# ---------------------------------------------------------------- ending
def status_board(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "STATUS \u00b7 AS OF 30 DECEMBER 2026", 240, 180, a, AMBER, 22)
    rows = [("127,271", "bitcoin held by the United States", AMBER), ("NOT FINAL", "the forfeiture case", INK),
            ("CHINA", "where Chen Zhi is held and charged \u00b7 no verdict public", RED), ("0", "victims paid so far", INK),
            ("?", "how the keys changed hands", GREY)]
    for i, (n, s, col) in enumerate(rows):
        q = ease_out(prog(t, 0.15 + 0.22 * i, 0.4))
        y = 300 + i * 150
        text(ctx, n, 720, y + 40, col, a * q, align="right", face=HEAD, size=72, bold=True)
        text(ctx, s, 770, y + 30, INK, a * q, face=HEAD, size=36)
    _src_at(ctx, source, a)


def finale_msg(ctx, t, d, source=None):
    a = fade_io(t, d, 0.4, 0.6)
    msg = "Please return our funds."
    q = prog(t, 0.3, 1.6)
    s = msg[: int(len(msg) * q)]
    cur = "_" if (t * 2) % 1 < 0.5 and q < 1 else ""
    text(ctx, s + cur, W / 2, 560, INK, a, align="center", face=MONO, size=78)
    _key(ctx, W / 2 - 150, 760, 30, AMBER, a * ease_out(prog(t, 2.0, 0.6)))
    _label(ctx, "STILL ON THE BLOCKCHAIN \u00b7 DECEMBER 2020", W / 2, 880, a * ease_out(prog(t, 2.2, 0.6)), GREY, 22,
           "center")
    _src_at(ctx, source, a)
