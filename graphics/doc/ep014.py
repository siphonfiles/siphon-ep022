"""Episode 014 (documentary): "Where did FTX's $8 billion actually go?" Thomas is the narrating voice only.
Illustrations are generated stills (no real people except the Commons photo of Madoff, credited on screen);
statements, money flows and recoveries are drawn in code. Built from ep012.py.
(ep012 header kept below for reference)
Episode 012 (documentary): "The Man Who Never Existed" - a composite romance-then-investment scam, 2019-2026.
Thomas only as the narrating voice, never on screen. The family speaks over photoreal stills (generated, fictional people, faces visible),
the scammer's chat and the fake app are drawn in code (ILLUSTRATIVE), the FBI/FTC facts are cards with sources.
No subtitles in the picture; the captions are separate SRT files.

Usage:
  python3 ep012.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E] [--list]
Guards: check_unique, check_no_flash, check_max_scene (<= 5 s, except the end card).
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine  # noqa: E402
import scenes as S  # noqa: E402
import scenes_ep005 as E  # noqa: E402
import scenes_ep006 as X  # noqa: E402
import scenes_ep009 as N  # noqa: E402
import scenes_ep012 as R  # noqa: E402
import scenes_ep013 as M  # noqa: E402
import scenes_ep014 as F  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep014", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
MAX_SHOT = 5.0

OUTSIDE = {"a1_bahamas_compound", "a2_two_buildings", "a7_bank_building_night", "a10_queue_people_back", "b11_marina_yachts",
           "b12_capitol_night", "d11_courthouse_steps", "d12b_airport_tarmac_night", "f5_supreme_court", "f7_open_road"}
FOG = {}
_D = os.path.join(ROOT, "illustrations", "ep014")
LIGHTS = {}
if os.path.exists(os.path.join(_D, "lights.json")):
    LIGHTS = {k: tuple(v) for k, v in json.load(open(os.path.join(_D, "lights.json"))).items()}
REJECTED = set()
if os.path.exists(os.path.join(_D, "rejected.json")):
    REJECTED = set(json.load(open(os.path.join(_D, "rejected.json"))))
SUBS = {}           # a rejected picture -> the one used in its place
if os.path.exists(os.path.join(_D, "subs.json")):
    SUBS = json.load(open(os.path.join(_D, "subs.json")))


def _have(name):
    if name in REJECTED:
        return False
    return all(os.path.exists(os.path.join(_IMG, f)) for f in (f"{name}.jpg", f"{name}_depth.png"))


def il_params(name, move="in", **p):
    q = dict(name=name, move=move, warm=False)
    if name in OUTSIDE:
        q["motes"] = False
    if name in LIGHTS:
        x, y, r, mode = LIGHTS[name]
        q["flick"] = dict(lights=[dict(x=x, y=y, r=r, thr=0.55, amb=0.5)], mode=mode,
                          depth=0.3 if mode == "flicker" else 0.45, seed=sum(map(ord, name)) % 97)
    if name in FOG:
        q["fog"] = FOG[name]
    q.update(p)
    return q


def blank(ctx, t, d, **p):
    """Nothing but the theme backdrop."""


def with_badge(fn, year):
    def g(ctx, t, d, **p):
        fn(ctx, t, d, **p)
        R.badge(ctx, t, d, year)
    g.base = getattr(fn, "base", fn)
    g.__name__ = getattr(fn, "__name__", "scene")
    return g


# ---------------- the cut ----------------
def build(tl):
    beats = tl["beats"]
    total = tl["total"]
    st = {b["id"]: b["start"] for b in beats}
    order = [b["id"] for b in beats]
    T = []
    cnt = {"stmt": 0}
    SHORT = []

    def span(k):
        i = order.index(k)
        return st[k], (st[order[i + 1]] if i + 1 < len(order) else total)

    def P(fn, **p):
        return (fn, p)

    def IL(name, move="in", fallback=None, **p):
        name = SUBS.get(name, name)
        if _have(name):
            return (S.illus, il_params(name, move, **p))
        return (S.statement, dict(line=fallback or p.get("statement") or p.get("kicker") or name, color=S.GREY))

    def ST(line, color=None, v=0):
        return (E.statement_v, dict(v=v, line=line, color=color or S.INK))

    def L(k, *shots):
        """Use as many of the given shots as the beat needs (each <= 5 s, the first ones first)."""
        if k not in st:
            return
        a, b = span(k)
        n = max(1, math.ceil((b - a) / 4.98 - 1e-6))
        if n > len(shots):
            SHORT.append(f"{k}:{b - a:.1f}s/{len(shots)}")
            n = len(shots)
        edges = [a + (b - a) * i / n for i in range(n + 1)]
        for (fn, p), x0, x1 in zip(shots[:n], edges, edges[1:]):
            T.append((x0, x1, fn, p))

    def C(k, n, title):
        L(k, P(M.chapter, n=n, title=title, v=n))

    SBF = "assets/commons/sbf_cointelegraph_2021.png"
    CREDIT = "PHOTO: COINTELEGRAPH · CC BY 3.0 · VIA WIKIMEDIA COMMONS"

    def PH(v, kicker=None, line=None, source=None, fallback="Sam Bankman-Fried."):
        if os.path.exists(os.path.join(ROOT, SBF)):
            return P(M.photo_card, path=SBF, credit=CREDIT, v=v, kicker=kicker, line=line, source=source)
        return ST(line or fallback, S.INK, v=40 + v)

    # ---------------- COLD OPEN ----------------
    T.append((0.0, st["t1"], blank, {}))
    L("t1", IL("t1_office_night_screens", "in", kicker="8 NOVEMBER 2022"), IL("t1b_phone_message_dark", "in"),
        IL("t2_queue_of_notifications", "in"))
    L("t2", P(F.withdraw_meter, source="[S8]"), ST("Roughly six billion dollars.", S.AMBER, v=0))
    L("t3", IL("t3_closed_door_glass", "in", statement="Withdrawals stopped."), IL("t3b_empty_app_screen", "in"),
        ST("Three days later: bankrupt.", S.RED, v=1))
    L("t4", P(F.hole_card, source="[S3]"), IL("t4_hole_in_floor", "in"))
    L("t5", IL("t5_cheque_envelopes_table", "in", kicker="TODAY"), ST("Paid back more than 100%.", S.AMBER, v=2))
    L("t5b", ST("Many say they lost most of it.", S.RED, v=3), ST("How can both be true?", S.GREY, v=4))
    L("t6", IL("t6_two_doors_corridor", "in", statement="Where did it go? Where did it come back from?"),
        ST("Two questions.", S.AMBER, v=5))
    L("c0", P(F.title_ep))

    # ---------------- 1 · THE BACK DOOR ----------------
    C("c1", 1, "THE BACK DOOR")
    L("a1", PH(0, kicker="SAM BANKMAN-FRIED · 2021", line="FTX. And Alameda Research.", source="[S4]"),
        IL("a1_bahamas_compound", "in", kicker="BASED IN THE BAHAMAS"))
    L("a2", IL("a2_two_buildings", "in", statement="Kept apart. In public."), ST("A customer like any other.", v=6))
    L("a3", IL("a3_server_room", "in", kicker="GARY WANG · CO-FOUNDER · TESTIMONY", source="[S5]"),
        IL("a4_code_negative", "in"), ST("A special setting. 2019.", S.AMBER, v=7))
    L("a4", P(F.allow_negative, source="[S5]"), ST("Below zero. Still withdrawing.", S.RED, v=8))
    L("a5", P(F.credit_lines, source="[S5]"), IL("a5_vault_door_open", "in", statement="About $65 billion."),
        ST("Raised step by step.", v=9))
    L("a6", IL("a6_coins_on_counter", "in", statement="Customers' money."), ST("Behind the credit line: customers.", v=10))
    L("a7", P(F.deposit_route, source="[S3]"), IL("a7_bank_building_night", "in"))
    L("a7b", IL("a7b_wire_transfer_room", "in", kicker="NORTH DIMENSION", source="[S3]"),
        P(N.count_up, v=0, value=1.0, prefix="$", suffix="B+", caption="CUSTOMER DEPOSITS · BY END OF 2021", source="[S3]"),
        ST("A name that sounded nothing like crypto.", S.GREY, v=11))
    L("a8", IL("a8_hand_phone_buy", "in"), P(F.screen_vs_money))
    L("a9", ST("The money is already somewhere else.", S.AMBER, v=12), IL("a9_money_conveyor", "in"))
    L("a10", IL("a10_queue_people_back", "in", statement="Nobody sees the hole."), ST("Until everyone asks at once.", S.RED, v=13))

    # ---------------- 2 · WHERE IT WENT ----------------
    C("c2", 2, "WHERE IT WENT")
    L("b1", IL("b1_courtroom_empty", "in", kicker="THE TRIAL · OCTOBER 2023", source="[S6] [S7]"), IL("b3_witness_chair", "in"))
    L("b2", IL("b2_handshake_papers", "in", kicker="2021 · BUYING OUT BINANCE", source="[S6]"),
        P(N.count_up, v=1, value=2.1, prefix="$", suffix="B", caption="THE PRICE · ABOUT", source="[S6]"))
    L("b3", P(E.explainer_v, v=0, name="CAROLINE ELLISON", lines=[(0.3, "Ran Alameda Research"), (1.2, "Testified for the government")],
              source="[S6]"), ST("Money borrowed from FTX helped pay.", S.AMBER, v=14))
    L("b4", IL("b4_venture_board", "in", kicker="JANUARY 2022 · FTX VENTURES", source="[S6]"),
        P(N.count_up, v=2, value=2, prefix="$", suffix="B", caption="A NEW VENTURE FUND", source="[S6]"))
    L("b5", ST("That money came from Alameda too.", v=15))
    L("b6", IL("b6_ai_lab_servers", "in", kicker="ANTHROPIC · AI START-UP", source="[S13]"),
        P(N.count_up, v=3, value=500, prefix="$", suffix="M", caption="ONE BET", source="[S13]"))
    L("b7", IL("b7_trading_app_phone", "in", kicker="ROBINHOOD SHARES", source="[S14]"),
        P(N.count_up, v=4, value=546, prefix="$", suffix="M", caption="BORROWED FROM ALAMEDA", source="[S14]"))
    L("b8", P(F.spend_list, v=0, upto=4, start=0, source="[S6] [S13] [S14]"), ST("Then, the people at the top.", S.AMBER, v=16))
    L("b9", P(F.loans_card, source="[S2]"), IL("b9_signed_loan_paper", "in"))
    L("b10", IL("b10_keys_on_tray", "in", statement="$2.3 billion to his company."), ST("$543 million to Nishad Singh.", v=17),
        ST("Engineering chief.", S.GREY, v=18))
    L("b11", IL("b11_marina_yachts", "in", kicker="THE BAHAMAS · $243M+ IN PROPERTY", source="[S3]"),
        IL("b8_penthouse_view", "in", statement="One penthouse: $30 million."), ST("Property for the people at the top.", v=19))
    L("b12", IL("b12_capitol_night", "in", kicker="$100M+ IN POLITICAL DONATIONS", source="[S3]"),
        ST("Loans in name only.", S.RED, v=20))
    L("b13", IL("b13_stadium_empty", "in", statement="Endorsements. A stadium."),
        P(F.spend_list, v=1, upto=7, start=4, source="[S2] [S3] [S7]"))

    # ---------------- 3 · THE HOLE ----------------
    C("c3", 3, "THE HOLE")
    L("d1", IL("d1_red_charts_wall", "in", kicker="SPRING 2022 · THE CRASH"), ST("The market fell.", v=21))
    L("d2", IL("d2_lender_letters", "in", statement="Lenders wanted it back."), ST("All at once.", S.RED, v=22))
    L("d2b", ST("Genesis called in its loans.", v=23))
    L("d3", P(E.quote_v, v=0, quote="He was the one who directed us to take customer money to repay our loans.", who="CAROLINE ELLISON · TESTIMONY · 2023",
              source="[S6]"), IL("d3_whiteboard_night", "in"))
    L("d4", P(E.big_number_v, v=0, value=9.9, prefix="$", suffix="B", decimals=1, caption="OWED TO FTX CUSTOMERS · JUNE 2022",
              source="[S6]"), ST("Owed by Alameda.", S.RED, v=24))
    L("d5", P(F.seven_sheets, source="[S6]"), IL("d5_seven_folders", "in", statement="Harder to see."))
    L("d6", IL("d6_ledger_gap", "in", kicker="AUGUST 2022", source="[S3]"),
        P(N.count_up, v=5, value=8, prefix="$", suffix="B+", caption="CUSTOMER CASH · MISSING", source="[S3]"))
    L("d6b", IL("d6b_locked_account_box", "in", kicker="THE 'KOREAN FRIEND' ACCOUNT", source="[S3]"),
        P(E.big_number_v, v=1, value=8.9, prefix="$", suffix="B", decimals=1, caption="A SHAM ACCOUNT · PER THE INVESTIGATORS",
          source="[S3]"), ST("Part of the hole, renamed.", S.RED, v=25))
    L("d7", ST("They kept going. Three more months.", S.AMBER, v=26))
    L("d8", IL("d8_newsroom_night", "in", kicker="2 NOVEMBER 2022", source="[S9]"), P(F.nov_timeline, upto=1, v=1, source="[S9]"))
    L("d9", IL("d9_coins_dropping", "in", kicker="6 NOVEMBER · BINANCE SELLS", source="[S9]"), ST("Customers ran for the door.", S.RED, v=27))
    L("d9b", P(F.nov_timeline, upto=4, v=4, source="[S9] [S19]"), ST("A rescue. For one day.", S.GREY, v=28))
    L("d10", IL("d10_door_closing", "in", statement="Then the door closed."))
    L("d11", P(F.nov_timeline, upto=5, v=5, source="[S2]"), IL("d11_courthouse_steps", "in", kicker="11 NOVEMBER 2022 · CHAPTER 11"))
    L("d12", IL("d12_paper_mess_office", "in", kicker="JOHN J. RAY III · NEW CEO", source="[S2]"),
        P(E.quote_v, v=1, quote="Never in my career have I seen such a complete failure of corporate controls.", who="JOHN J. RAY III · NOV 2022",
          source="[S2]"), ST("He had run the Enron clean-up.", S.GREY, v=29))
    L("d12b", IL("d12b_airport_tarmac_night", "in", kicker="DECEMBER 2022 · ARRESTED IN THE BAHAMAS", source="[S1]"),
        PH(1, kicker="EXTRADITED TO NEW YORK", line="Charged.", source="[S1]"))
    L("d13", ST("Guilty. All seven counts.", S.RED, v=30))
    L("d14", P(F.sentence_card, source="[S1]"), IL("d14_prison_corridor", "in"))

    # ---------------- 4 · THE RETURN ----------------
    C("c4", 4, "THE RETURN")
    L("e1", ST("So how did customers get more than 100% back?", S.INK, v=31), ST("If $8 billion was gone?", S.AMBER, v=32))
    L("e2", IL("e2_auction_items", "in", statement="Spent on things. Things can be sold."), ST("Most of it wasn't burned.", v=33))
    L("e3", IL("e3_lawyer_boxes", "in", kicker="THE ESTATE · JOHN J. RAY III", source="[S10]"),
        ST("Every stake. Every token. Every property.", v=34))
    L("e4", P(M.recovery_bars, v=0, rows=[("ANTHROPIC · BOUGHT 2021", 0.5, "g"), ("ANTHROPIC · SOLD BY THE ESTATE 2024", 1.3, "a")],
              title="ONE BET", source="[S13]"), IL("e4_sale_contract", "in"))
    L("e4b", ST("Worth many times that today.", S.GREY, v=35), ST("A bankruptcy pays debts. It doesn't hold bets.", S.AMBER, v=36))
    L("e5", IL("e5_seized_crates", "in", kicker="ROBINHOOD SHARES · SEIZED BY THE DOJ", source="[S14]"))
    L("e6", P(M.recovery_bars, v=1, rows=[("OWED TO CREDITORS", 11.2, "i"), ("EXPECTED TO HAND OUT · LOW", 14.5, "a"),
                                          ("EXPECTED TO HAND OUT · HIGH", 16.3, "a")], title="THE ESTATE'S PLAN · MAY 2024",
              source="[S10]"), ST("More than it owed.", S.AMBER, v=37))
    L("e6b", IL("e7_money_returning", "in", statement="Sold investments. And lawsuits."), ST("Alameda's bets paid the bill.", v=38))
    L("e7", P(F.payout_rounds, source="[S12]"), IL("e8_bank_transfer_arrive", "in"))
    L("e8", ST("Close to $11 billion. Five rounds.", S.AMBER, v=39), ST("As of the end of 2026.", S.GREY, v=60))
    L("e9", P(E.explainer_v, v=1, name="ON PAPER", lines=[(0.3, "FTX.com customers: 105%"), (1.2, "Small accounts: 120%")],
              source="[S12]"), ST("More than a hundred per cent.", v=44))
    L("e10", IL("e10_scale_dollars_coin", "in", statement="Paid in dollars. Not in crypto."), ST("There's a catch.", S.RED, v=45))
    L("e11", IL("e11_calendar_bottom", "in", kicker="PRICED ON 11 NOVEMBER 2022", source="[S11]"),
        ST("Near the bottom of the market.", S.GREY, v=46))
    L("e12", P(E.big_number_v, v=2, value=16871, prefix="$", suffix="", decimals=0, caption="ONE BITCOIN · AS COUNTED BY THE COURT",
               source="[S11]"))
    L("e13", P(F.paper_vs_btc, source="[S11] [S12] [S17]"), IL("e14_coin_rising_light", "in"))
    L("e14", ST("One bitcoin today: around $50,000.", S.AMBER, v=47), ST("More than twice as much.", v=48))
    L("e15", ST("Over 100% on paper.", S.INK, v=49), ST("Less than half, in bitcoin.", S.RED, v=50))

    # ---------------- 5 · THE LAST DOOR ----------------
    C("c5", 5, "THE LAST DOOR")
    L("f1", IL("f1_letter_prison", "in", kicker="BANKMAN-FRIED'S ARGUMENT", source="[S15]"),
        ST("Short of cash. Not broke.", S.AMBER, v=51))
    L("f2", ST("The repayments prove it, his lawyers say.", v=52))
    L("f3", IL("f3_appeals_court", "in", kicker="U.S. COURT OF APPEALS · SECOND CIRCUIT", source="[S15]"),
        P(E.explainer_v, v=2, name="THE APPEALS COURT", lines=[(0.3, "Defrauded when the money was taken"), (1.3, "Repaying later doesn't change that")],
          source="[S15]"), ST("Paying it back later doesn't undo it.", S.AMBER, v=53))
    L("f4", P(F.court_path, source="[S1] [S15]"), IL("f5_supreme_court", "in"))
    L("f4b", ST("He asked for a pardon.", v=54), ST("No plans for one, says the White House.", S.GREY, v=61))
    L("f5", P(N.count_up, v=6, value=8, prefix="", suffix=" JAN 2027", caption="SUPREME COURT · PRIVATE CONFERENCE", source="[S15]"),
        ST("Behind closed doors.", v=55))
    L("f6", P(F.people_status, source="[S16]"), IL("f7_open_road", "in"))
    L("f6b", ST("Ryan Salame ran the Bahamas business.", v=56), ST("Did not cooperate. 7.5 years.", S.RED, v=62))
    L("f7", ST("Caroline Ellison: about fourteen months.", v=57), ST("Free since January 2026.", S.GREY, v=63))
    L("f8", ST("More payments are still to come.", S.AMBER, v=58))
    L("c6", P(E.status_board, title="STATUS AS OF 29 DECEMBER 2026",
              rows=[("PAID TO CREDITORS", "~$10.9B · 5 rounds"), ("FTX.COM CUSTOMERS", "105% of claims · in dollars"),
                    ("SUPREME COURT", "Conference 8 Jan 2027")], source="[S12] [S15]"))
    L("f9", ST("So where did the $8 billion go?", S.AMBER, v=59))
    L("f10", P(F.spend_list, v=2, upto=7, start=0, source="[S2] [S3] [S6]"), IL("f10_empty_desk_final", "in"))
    L("f11", ST("Much of it was found. And sold.", v=64), P(F.door_finale, line="It came back smaller.", source="[S12] [S17]"))
    end_at = st["f12"]
    T.append((end_at, total, S.end_card, {}))

    if SHORT:
        raise SystemExit("beats need more shots: " + " ".join(SHORT))
    T.sort(key=lambda x: x[0])
    T[:] = _fill_gaps(T, total)
    check_unique(T)
    check_no_flash(T, total)
    check_max_scene(T, total)
    return T, total


def _fill_gaps(T, total):
    out = []
    for i, (a, b, fn, p) in enumerate(T):
        if i + 1 < len(T):
            na = T[i + 1][0]
            if b < na - 0.02 and na - b < 1.5:
                b = na
            elif b > na:
                b = na
        out.append((a, b, fn, p))
    return [x for x in out if x[1] - x[0] > 0.02]


def check_unique(T):
    T0 = [(a, b, getattr(fn, "base", fn), p) for a, b, fn, p in T]
    free = (S.statement, E.statement_v, blank, S.illus)
    designs = [(fn.__name__, p.get("v"), p.get("mode")) for a, b, fn, p in T0 if fn not in free]
    dd = sorted({d for d in designs if designs.count(d) > 1}, key=str)
    names = [p["name"] for a, b, fn, p in T0 if fn is S.illus]
    dn = sorted({n for n in names if names.count(n) > 1})
    lines = [p["line"] for a, b, fn, p in T0 if fn is E.statement_v]
    dl = sorted({n for n in lines if lines.count(n) > 1 and n.strip()})
    if dd or dn or dl:
        raise SystemExit(f"REPEAT: designs {dd} pictures {dn} lines {dl}")


def check_no_flash(T, total):
    bad = [(round(a, 2), round(b, 2), getattr(fn, "__name__", "?")) for a, b, fn, p in T
           if b - a < 1.0 and fn is not blank]
    if bad:
        raise SystemExit(f"FLASH: scenes shorter than 1 s at {bad}")
    for (a1, b1, f1, _), (a2, b2, f2, _) in zip(T, T[1:]):
        if a2 < b1 - 0.05:
            raise SystemExit(f"OVERLAP: {getattr(f1, '__name__', '?')} {a1:.2f}-{b1:.2f} / {a2:.2f}")
        if a2 - b1 > 0.05:
            raise SystemExit(f"GAP: {b1:.2f}-{a2:.2f}")


def check_max_scene(T, total):
    bad = [(round(a, 2), round(b, 2), getattr(fn, "__name__", "?")) for a, b, fn, p in T
           if b - a > MAX_SHOT + 1e-3 and fn is not S.end_card]
    if bad:
        raise SystemExit(f"TOO LONG (> {MAX_SHOT} s): {bad}")
    if T[0][0] > 0.05 or T[-1][1] < total - 0.05:
        raise SystemExit("timeline does not cover the whole episode")


def main():
    args = sys.argv[1:]
    tl = json.load(open(args[0]))
    T, total = build(tl)
    if "--list" in args:
        for a, b, fn, p in T:
            print(f"{a:7.2f} {b:7.2f} {b - a:4.1f}  {getattr(fn, '__name__', '?'):16s} "
                  f"{p.get('name') or p.get('line') or p.get('title') or p.get('kind') or ''}")
        print(len(T), "shots ·", f"{total:.1f}s")
        return
    if "--still" in args:
        i = args.index("--still")
        for k in range(i + 1, len(args), 2):
            if args[k].startswith("--"):
                break
            engine.still(T, float(args[k]), args[k + 1])
            print("still", args[k], args[k + 1])
        return
    frames = None
    if "--from" in args:
        a = float(args[args.index("--from") + 1])
        b = float(args[args.index("--to") + 1])
        frames = range(int(a * engine.FPS), int(min(b, total) * engine.FPS))
    audio = None if args[1] == "none" else args[1]
    engine.render(T, total, args[2], audio=audio, frames=frames)
    print("wrote", args[2])


if __name__ == "__main__":
    main()
