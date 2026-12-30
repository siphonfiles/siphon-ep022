"""Episode 017 (documentary): "The Bank of Maharashtra cyber heist: where did the money go?" Thomas is the narrating voice only.
Illustrations are generated stills (no real people); the attack, the freezes and the laundering are drawn in code.
Built from ep016.py. Usage:
  python3 ep017.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E] [--list]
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
import scenes_ep017 as G  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep017", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
MAX_SHOT = 5.0

OUTSIDE = {"t4_bank_building_night", "t6_village_road", "t6b_cricket_ground_night", "k5_police_station_exterior", "k8_cricket_pavilion_morning", "d7_highway_india_night", "d8b_atm_night", "h5_desert_town_dusk", "f1_bank_dawn"}
FOG = {}
_D = os.path.join(ROOT, "illustrations", "ep017")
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
        L(k, P(M.chapter, n=n, title=title, v=n, total=6))

    A, R_, I_, G_ = S.AMBER, S.RED, S.INK, S.GREY

    # ---------------- COLD OPEN ----------------
    T.append((0.0, st["t1"], blank, {}))
    L("t1", IL("t1_phone_sms_dark", "in", kicker="PUNE · 17 DECEMBER 2026", source="[S3]"), IL("t2_office_pune_dusk", "in"))
    L("t2", P(G.sms_alert, source="[S3]"), ST("Nobody at the company had sent it.", I_, v=0))
    L("t3", IL("k3_email_letter", "in", statement="They wrote to the bank."), IL("t3_thread_red", "in", statement="The end of a very long thread."))
    L("t4", IL("t4_bank_building_night", "in", kicker="BANK OF MAHARASHTRA · STATE-OWNED", source="[S1] [S12]"),
        P(G.transfer_fan, source="[S1]"))
    L("t5", P(G.headline_numbers, source="[S1]"), IL("t5_transfer_lines", "in"))
    L("t6", IL("t6_village_road", "in", kicker="A STATE FUND FOR RURAL ROADS", source="[S1]"),
        IL("t6b_cricket_ground_night", "in", kicker="INDIA'S CRICKET BOARD", source="[S2]"))
    L("t6b", ST("Nobody clicked a bad link.", G_, v=1), ST("So where did the money go?", A, v=2))
    L("c0", P(G.title_ep))

    # ---------------- 1 · A DOOR WITH TWO KEYS ----------------
    C("c1", 1, "A DOOR WITH TWO KEYS")
    L("a0", IL("f1_bank_dawn", "in", kicker="FOUNDED 1935 · HEAD OFFICE: PUNE", source="[S12]"), ST("Owned by the Indian state.", G_, v=3))
    L("a1", IL("a1_bulk_payment_files", "in", statement="One list. Thousands of payments."), IL("a2_server_corridor", "in"))
    L("a2", ST("Maha Pay.", A, v=4))
    L("a3", IL("a3_door_two_keyholes", "in", statement="A door with two keys."), IL("a8_padlock_chain", "in"))
    L("a4", IL("a4_first_key", "in", kicker="KEY ONE · THE MAKER", source="[S1]"))
    L("a5", IL("a5_second_key", "in", kicker="KEY TWO · THE CHECKER", source="[S1]"))
    L("a6", IL("a6_two_keys_apart", "in", statement="One person can never do both."))
    L("a7", P(G.two_keys, v=0, source="[S1]"), IL("a7_phone_code", "in", statement="Plus a code, on the customer's phone."))
    L("a8", ST("Two people and a code.", I_, v=5))

    # ---------------- 2 · FOUR DAYS ----------------
    C("c2", 2, "FOUR DAYS")
    L("b1", IL("b1_calendar_monday", "in", kicker="MONDAY 14 DECEMBER 2026", source="[S1] [S3]"), P(G.four_days, upto=1, v=1, source="[S1]"))
    L("b2", IL("b2_server_room_red", "in", statement="Inside the bank's own systems, police say."))
    L("b3", IL("b3_empty_customer_desk", "in", statement="Not a customer's phone. Not a laptop."), ST("Into the bank.", R_, v=6))
    L("b4", IL("b7_rubber_stamp", "in", kicker="WHO MAY APPROVE WHAT · CHANGED", source="[S3]"), ST("According to the preliminary investigation.", G_, v=7))
    L("b5", IL("b4_master_key_ring", "in", statement="Both keys. One identity, police allege."))
    L("b6", P(G.user_card, source="[S3]"), IL("b6_unknown_badge", "in"))
    L("b7", P(G.two_keys, v=1, source="[S1] [S3]"), IL("b5_one_hand_two_keys", "in", statement="The real holders never confirmed."),
        ST("The code step, tampered with.", R_, v=8))
    L("b8", IL("b8_conveyor_envelopes", "in", statement="Every check said yes."), ST("For four days.", A, v=9))
    L("b9", P(G.four_days, upto=3, v=2, source="[S1] [S3]"))
    L("b9b", P(N.count_up, v=0, value=1113, prefix="", suffix="", caption="UNAUTHORISED TRANSFERS", source="[S1]"),
        ST("Hundreds and hundreds of smaller ones.", G_, v=10))
    L("b10", IL("b10_road_fund_ledger", "in", kicker="ROADS IN VILLAGES · STATE FUND", source="[S1] [S3]"),
        P(G.accounts_hit, v=0, source="[S1] [S2] [S3]"))
    L("b11", IL("b11_cricket_bat_ball", "in", kicker="BCCI · ₹3.92 CRORE", source="[S2]"), ST("The body that runs cricket in India.", G_, v=11))
    L("b12", ST("How did they first get in? Still not known.", I_, v=12))
    L("b13", IL("b13_night_office_clock", "in", statement="Four days. Nobody at the bank noticed."))

    # ---------------- 3 · THE TEXT MESSAGE ----------------
    C("c3", 3, "THE TEXT MESSAGE")
    L("k1", ST("Not the bank's monitoring. A customer.", A, v=13))
    L("k2", IL("k1_alert_phone_hand", "in", kicker="TEXT ALERTS SWITCHED ON", source="[S3]"), P(G.four_days, upto=4, v=3, source="[S3]"))
    L("k3", ST("\u201cWe never made this payment.\u201d", I_, v=14))
    L("k4", IL("d1_bank_counters_row", "in", statement="The bank's software team opened Maha Pay."))
    L("k5", IL("k5_police_station_exterior", "in", kicker="18 DEC · POLICE · 19 DEC · EXCHANGES", source="[S1]"), P(G.four_days, upto=6, v=4, source="[S1]"))
    L("k6", P(G.filing_card, source="[S1] [S9]"), ST("It didn't say how much.", G_, v=52))
    L("k7", IL("k6_stock_screen_room", "in", kicker="SHARES · ABOUT −6%", source="[S9]"))
    L("k8", IL("k8_cricket_pavilion_morning", "in", kicker="BCCI STATEMENT · 20 DECEMBER", source="[S2]"), ST("The board had lost nothing.", G_, v=15))
    L("k8b", P(E.quote_v, v=0, quote="The bank's systems, not our controls.", who="BCCI · PARAPHRASED", source="[S2]"),
        ST("Two people needed to sign.", A, v=16))
    L("k9", P(G.accounts_hit, v=1, source="[S2] [S3]"), ST("Put back by the bank.", I_, v=17))
    L("k10", ST("The missing money is the bank's now.", R_, v=18))
    L("k11", ST("And it was already moving.", A, v=19))

    # ---------------- 4 · WHERE IT WENT ----------------
    C("c4", 4, "WHERE IT WENT")
    L("d1", ST("Fifty-seven banks.", A, v=20), ST("Not one account.", G_, v=48))
    L("d2", IL("d2_rented_passbook", "in", kicker="MULE ACCOUNTS", source="[S7]"))
    L("d3", P(G.mule_chain, source="[S7]"), IL("d3_handover_envelope", "in"))
    L("d4", P(G.frozen_accounts, source="[S3]"), IL("d4_frozen_cards", "in"))
    L("d4b", ST("Six detained first.", I_, v=21), ST("More than ₹10 crore in their accounts, police say.", G_, v=49))
    L("d5", ST("A lot of it didn't stay digital.", A, v=22))
    L("d6", P(G.money_split, source="[S3] [S4]"), ST("More than half, in cash.", R_, v=54))
    L("d6b", IL("d12_cash_bag_shadow", "in", statement="Once cash leaves a branch, the trail goes cold."))
    L("d7", P(G.state_chips, source="[S4]"), IL("d7_highway_india_night", "in"))
    L("d8", IL("d8_cheque_book", "in", kicker="~₹45 CRORE · CHEQUES AND WITHDRAWAL SLIPS", source="[S4]"),
        IL("d8b_atm_night", "in", kicker="~₹6 CRORE · CASH MACHINES · DAILY LIMITS", source="[S4]"))
    L("d9", ST("Ordinary branches. Ordinary forms.", G_, v=23))
    L("d10", IL("d10_crypto_hardware", "in", kicker="SOME OF IT INTO CRYPTO · INVESTIGATORS SAY", source="[S8]"), ST("Wallets. Exchange accounts.", G_, v=24))
    L("d11", P(N.count_up, v=1, value=21, prefix="₹", suffix=" CRORE", caption="FROZEN · AS OF 29 DECEMBER · ABOUT", source="[S3]"))
    L("d12", ST("A quarter stopped. More than half, cash.", I_, v=25), ST("Somewhere, someone is holding it.", R_, v=26))

    # ---------------- 5 · THE WARNING ----------------
    C("c5", 5, "THE WARNING")
    L("e1", ST("The part that made headlines in India.", A, v=27))
    L("e1b", P(G.warning_line, upto=4, v=1, source="[S5] [S6] [S10]"), ST("Ten days before the first transfer.", G_, v=28))
    L("e2", IL("e2_meeting_room", "in", kicker="19 NOVEMBER 2026 · CHAIRED BY THE DEPUTY NSA", source="[S5]"),
        ST("Almost a month before the attack.", G_, v=29))
    L("e3", ST("The central bank. The cyber agency. The banks.", I_, v=30))
    L("e4", IL("e4_list_paper", "in", statement="A list of suspicious addresses."), ST("Watch for these.", A, v=31))
    L("e5", P(G.ip_card, source="[S5]"), IL("e5_network_cables", "in", kicker="ACCORDING TO THE INDIAN EXPRESS", source="[S5]"))
    L("e6", ST("An address isn't a person.", R_, v=32), ST("Nobody publicly identified as the attacker.", G_, v=33))
    L("e7", IL("e7_falcon_shadow", "in", kicker="CERT-IN · 4 NOVEMBER · \u201cCRAFTY FALCON\u201d", source="[S6]"), P(G.warning_line, upto=5, v=2, source="[S6]"))
    L("e8", ST("No official link to this case.", G_, v=34))
    L("e9", ST("What did the bank do with the list? The sources don't say.", I_, v=35))
    L("e10", IL("e13_two_doors", "in", statement="Pune has seen this before."))
    L("e11", ST("August 2018. Cosmos Bank, Pune.", G_, v=53), P(G.cosmos_compare, source="[S11] [S1]"))
    L("e12", IL("e11_old_atm_switch", "in", kicker="2018 · THE SYSTEM THAT TALKS TO CASH MACHINES", source="[S11]"),
        ST("Cloned cards. More than twenty countries.", G_, v=36))
    L("e13", ST("Almost the same amount. A different door.", A, v=37))

    # ---------------- 6 · THE HUNT ----------------
    C("c6", 6, "THE HUNT")
    L("h1", IL("h1_investigation_room", "out", kicker="200 PEOPLE ON THE CASE", source="[S1]"))
    L("h2", P(G.arrests_board, upto=1, v=1, source="[S7]"), IL("h2_handcuffs_table", "in", statement="The first arrests."))
    L("h2b", ST("More than sixteen people questioned.", G_, v=38))
    L("h3", P(E.big_number_v, v=1, value=1.30, prefix="₹", suffix=" CR", decimals=2, caption="ALLEGEDLY USED BY THE COUPLE", source="[S7]"))
    L("h4", ST("A commission, dressed up as an investment.", I_, v=39), ST("Accounts found through middlemen.", G_, v=50))
    L("h5", IL("h5_desert_town_dusk", "in", kicker="BARMER · RAJASTHAN", source="[S8]"), P(G.arrests_board, upto=2, v=2, source="[S8]"))
    L("h6", P(G.arrests_board, upto=3, v=3, source="[S7] [S8]"))
    L("h7", ST("None accused of breaking into the bank.", I_, v=40))
    L("h8", IL("h8_open_server_rack", "in", statement="The ones who rewrote the keys: not named."), P(G.arrests_board, upto=4, v=4, source="[S1] [S3]"))
    L("h9", ST("The investigation is open.", A, v=41))

    # ---------------- ENDING ----------------
    L("c7a", P(G.status_board, source="[S1] [S2] [S3] [S4] [S7] [S8]"))
    L("f1", ST("Four days.", G_, v=51), ST("₹92.54 crore out.", R_, v=42))
    L("f2", ST("Customers refunded. Half gone in cash.", I_, v=43), ST("About a quarter frozen.", G.ICE, v=44))
    L("f3", ST("Four arrests. The door: still a mystery.", G_, v=45))
    L("f3b", ST("The people who broke in? No names.", R_, v=46))
    L("f4", ST("Rent out your account, and now you know what it's for.", A, v=47))
    L("f5", IL("f5_phone_last", "in", statement="One text message."), P(G.sms_finale, source="[S3]"))
    end_at = st["f6"]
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
