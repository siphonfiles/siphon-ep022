"""Episode 020 (documentary): "Where did 1MDB's $4.5 billion go?". Thomas is the narrating voice only.
Illustrations are generated stills (no real people); the machine, the numbers and the cases are drawn in code.
Built from ep019.py. Usage:
  python3 ep019.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E] [--list]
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
import scenes_ep020 as G  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep020", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
MAX_SHOT = 5.0

OUTSIDE = {"a2_power_plant_site", "b2_oil_derrick", "b3_swiss_bank", "b9_la_hills_night", "d10b_singapore_towers", "d2_beverly_mansion", "d2c_london_townhouse", "e11_harbour_city_fog", "e3_courthouse_ny", "f6_street_morning", "h3_palace_justice", "k11_official_car", "k2_bank_tower", "k5_desert_tower", "t1_superyacht_night", "t1b_yacht_pool_deck", "t2_yacht_helipad", "t3_bali_harbour", "t5_kl_skyline_night", "d9_yacht_stern", "f5b_superyacht_dawn"}
FOG = {}
_D = os.path.join(ROOT, "illustrations", "ep020")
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
    L("t1", IL("t1_superyacht_night", "in", kicker="2014 · A SUPERYACHT · 90 METRES", source="[S5]"),
        IL("t1b_yacht_pool_deck", "left", statement="A pool. A cinema. A helicopter pad."))
    L("t2", IL("t2_yacht_helipad", "in", kicker="\u2248 $250 MILLION", source="[S5]"),
        ST("Paid for, prosecutors say, by a fund meant to build a country.", G_, v=0))
    L("t3", IL("t3_bali_harbour", "in", kicker="2018 · SEIZED OFF BALI", source="[S5]"), P(G.yacht_card, source="[S5]"))
    L("t4", IL("t4_evidence_boxes", "in", statement="One small piece."),
        ST("The largest seizure case the US Justice Department has ever brought.", A, v=1))
    L("t5", IL("t5_kl_skyline_night", "in", kicker="MALAYSIA · A STATE FUND CALLED 1MDB", source="[S2]"),
        P(E.big_number_v, v=2, value=4.5, prefix="> $", suffix=" BILLION", decimals=1,
          caption="TAKEN FROM 1MDB, 2009-2015 · US JUSTICE DEPARTMENT", source="[S2]"))
    L("t6", IL("t6_ledger_2039", "in", statement="The bill is still being paid."), IL("t6b_tax_envelopes", "in", kicker="UNTIL 2039", source="[S10]"))
    L("t6b", IL("e10_wanted_board", "in", statement="The man accused of planning it has never been tried."))
    L("t7", IL("t7_door_light", "in", statement="This is where the money went."))
    L("c0", P(G.title_ep))

    # ---------------- 1 · THE FUND ----------------
    C("c1", 1, "THE FUND")
    L("a1", IL("a1_ministry_atrium", "in", kicker="2009 · CREATED BY THE MALAYSIAN GOVERNMENT", source="[S1]"))
    L("a2", P(G.fund_promise, source="[S1]"), IL("a2_power_plant_site", "in", statement="Power plants. Property. Jobs."))
    L("a3", IL("a3_bond_certificate", "in", statement="A state fund."), ST("If it failed, the public held the debts.", R_, v=2))
    L("a4", IL("a4_vip_lounge", "in", statement="Around it, from the start: a young businessman."),
        IL("a6_shadow_office", "in", kicker="JHO LOW · NO OFFICIAL ROLE", source="[S1] [S13]"))
    L("a5", IL("a5_champagne_tower", "in", statement="Late twenties. Famous for his parties."))
    L("a6", ST("The hidden hand behind the biggest deals, the US says.", I_, v=3), ST("He has always denied any wrongdoing.", G_, v=4))
    L("a7", IL("a7_bank_statements", "in", kicker="A MALAYSIAN COURT, 2025: HE RAN THE PRIME MINISTER'S ACCOUNTS AT THE FUND", source="[S9]"),
        ST("Proxy. Conduit. Agent.", A, v=5))
    L("a8", IL("a8_three_doors", "in", statement="Three waves. Three doors."), P(G.three_doors, upto=0, v=0, source="[S1]"))

    # ---------------- 2 · THE FIRST DOOR ----------------
    C("c2", 2, "THE FIRST DOOR")
    L("b1", IL("b1_desk_calendar_2009", "in", kicker="SEPTEMBER 2009", source="[S1]"), ST("Months after the fund was born.", G_, v=6))
    L("b2", IL("b2_oil_derrick", "in", kicker="A JOINT VENTURE WITH AN OIL COMPANY", source="[S1]"),
        IL("b2b_signing_table", "in", statement="A billion dollars."))
    L("b3", IL("b3_swiss_bank", "in", kicker="A SWISS BANK ACCOUNT · GOOD STAR", source="[S1]"), IL("b3b_wire_terminal", "in"))
    L("b4", IL("b4_letter_bank", "in", statement="What the banks were told."))
    L("b5", P(G.good_star_flow, source="[S1]"))
    L("b6", P(G.three_doors, upto=1, v=2, source="[S1]"), IL("b5_safe_deposit", "in", statement="2009 to 2011."))
    L("b7", IL("b7_jet_window", "in", kicker="> $400 MILLION · ON INTO THE UNITED STATES", source="[S1]"))
    L("b8", IL("b8_world_map_pins", "in", statement="Sent to an account its own officials misdescribed."),
        ST("Within two years of the fund's birth.", G_, v=7))
    L("b9", IL("b9_la_hills_night", "in", statement="And the spending began."))

    # ---------------- 3 · THE FAKE NAME ----------------
    C("c3", 3, "THE FAKE NAME")
    L("k1", IL("k4b_shell_office", "in", statement="A name nobody would question."))
    L("k1b", IL("k1b_promissory_note", "in", statement="A bond is a loan."), ST("Paid back later. With interest.", A, v=8))
    L("k2", IL("k1_bond_trading_floor", "in", kicker="2012 · TWO BOND SALES", source="[S1] [S6]"),
        IL("k2_bank_tower", "in", kicker="ARRANGED BY GOLDMAN SACHS", source="[S6]"))
    L("k3", IL("k3_cash_flow_lines", "in", kicker="\u2248 $1.37 BILLION LEAVES AGAIN", source="[S1]"))
    L("k4", IL("k4_island_postbox", "in", kicker="BRITISH VIRGIN ISLANDS", source="[S1]"), IL("k6_two_nameplates", "in"))
    L("k5", IL("k5_desert_tower", "in", kicker="THE REAL AABAR · ABU DHABI", source="[S1]"), P(G.name_compare, source="[S1]"))
    L("k6", ST("A payment to Aabar looked completely normal.", G_, v=9))
    L("k7", IL("k7_mirror_reflection", "in", statement="Same name. Different owners."), ST("The copy had nothing to do with the original.", R_, v=10))
    L("k8", P(G.bond_split, source="[S1]"))
    L("k9", IL("k9_third_door", "in", statement="Then, in 2013, the third door."))
    L("k10", IL("k10b_bank_lobby_kl", "in", kicker="2013 · ANOTHER BOND SALE", source="[S1]"), P(G.official_one, source="[S1]"))
    L("k11", IL("k11_official_car", "in", kicker="\u201cA HIGH-RANKING OFFICIAL\u201d · THE COMPLAINTS", source="[S1]"),
        IL("k10_private_account", "in", kicker="THE PRIME MINISTER'S ACCOUNT · NAJIB RAZAK", source="[S8]"))
    L("k12", IL("k12_gift_box", "in", statement="He said he believed it was a donation."))

    # ---------------- 4 · THE SHOPPING LIST ----------------
    C("c4", 4, "THE SHOPPING LIST")
    L("d1", IL("d1_receipt_roll", "in", statement="Where did the money actually go?"), ST("Written down, item by item.", G_, v=11))
    L("d2", IL("d2_beverly_mansion", "in", kicker="BEVERLY HILLS · NEW YORK · LONDON", source="[S3]"),
        IL("d2b_ny_penthouse", "in"))
    L("d3", IL("d3_hotel_lobby", "in", kicker="A BOUTIQUE HOTEL STAKE", source="[S4]"))
    L("d4", IL("d4_gallery_wall", "in", kicker="VAN GOGH · MONET · PICASSO · BASQUIAT", source="[S3]"))
    L("d5", IL("d5_diamond_box", "in", statement="Diamond jewellery."))
    L("d5b", ST("Private jets. Lavish parties.", G_, v=12))
    L("d6", IL("d6_casino_table", "in", statement="Nights in casinos."))
    L("d7", IL("d7_film_reels", "in", kicker="THE WOLF OF WALL STREET", source="[S3]"))
    L("d8", IL("d8_clapperboard", "in", statement="A film about a fraudster."))
    L("d9", IL("d9_yacht_stern", "in", kicker="EQUANIMITY", source="[S5]"))
    L("d10", P(G.shopping_list, upto=8, v=1, source="[S3] [S4] [S5]"), IL("d10b_singapore_towers", "in", kicker="SWISS ACCOUNTS · SINGAPORE ACCOUNTS · SHELL COMPANIES", source="[S1]"))
    L("d11", IL("d11b_press_room", "in", statement="The fund is doing fine, the public was told."))

    # ---------------- 5 · THE BANKERS ----------------
    C("c5", 5, "THE BANKERS")
    L("e1", IL("e1_bank_lobby_ny", "in", statement="Moving that much money needed help."), ST("From inside one of the biggest banks in the world.", G_, v=13))
    L("e2", IL("e2_fee_cheque", "in", statement="Fees."), P(G.bank_numbers, source="[S2] [S6]"))
    L("e3", IL("e3_courthouse_ny", "in", kicker="TWO SENIOR BANKERS · CONVICTED", source="[S7]"))
    L("e4", IL("e4_envelope_cash", "in", kicker="> $1.6 BILLION IN BRIBES, PROSECUTORS SAID", source="[S6]"), ST("To win the business.", G_, v=14))
    L("e4b", ST("Project Magnolia.", I_, v=15), ST("Project Maximus. Project Catalyze.", A, v=16))
    L("e5", IL("e5_witness_stand", "in", kicker="TIM LEISSNER · PLEADED GUILTY · TESTIFIED", source="[S7]"),
        P(E.big_number_v, v=1, value=73, prefix="\u2248 $", suffix=" MILLION", decimals=0,
          caption="WHAT HE MADE FROM THE SCHEME · PROSECUTORS", source="[S7]"))
    L("e6", IL("e6_jury_box", "in", kicker="ROGER NG · A JURY: GUILTY · 10 YEARS", source="[S7]"))
    L("e7", P(G.sentences, upto=2, v=0, source="[S7]"))
    L("e8", IL("e8_settlement_papers", "in", kicker="GOLDMAN · > $2.9 BILLION IN THE US", source="[S6]"), P(G.sentences, upto=3, v=1, source="[S6]"))
    L("e8b", IL("e9_suitcase_cash_empty", "in", kicker="\u2248 $174 MILLION IN PAY CLAWED BACK", source="[S7]"), ST("From its own executives.", G_, v=17))
    L("e9", ST("A separate deal with Malaysia: two and a half billion.", A, v=18))
    L("e10", IL("e11_harbour_city_fog", "in", kicker="JHO LOW · CHARGED IN THE US (2018) AND MALAYSIA", source="[S13]"), ST("Charged in Malaysia too.", G_, v=19))
    L("e11", P(G.sentences, upto=5, v=2, source="[S7] [S8] [S13]"), ST("Nobody can say publicly where he is.", R_, v=20))

    # ---------------- 6 · WHO PAYS ----------------
    C("c6", 6, "WHO PAYS")
    L("h1", IL("h1_ballot_box", "in", kicker="2018 · NAJIB'S GOVERNMENT LOSES THE ELECTION", source="[S8]"))
    L("h2", IL("h14_court_empty_dock", "in", kicker="2020 · FIRST CONVICTION · 12 YEARS", source="[S8]"), ST("Later cut in half.", G_, v=21))
    L("h3", IL("h3_palace_justice", "in", kicker="26 DECEMBER 2025", source="[S8]"), P(G.verdict_card, source="[S8]"))
    L("h4", ST("Fifteen more years.", R_, v=22), ST("A fine of about two point eight billion dollars.", A, v=23))
    L("h5", IL("h5_appeal_files", "in", statement="He is appealing."))
    L("h6", IL("h6_seized_tags", "in", statement="The money hunt went around the world."), IL("t3b_auction_gavel", "in", statement="The yacht. The paintings. The houses."))
    L("h6b", IL("d2c_london_townhouse", "in", kicker="2019 · > $700 MILLION IN ASSETS GIVEN UP", source="[S4]"),
        IL("d4b_painting_crate", "in", kicker="AMERICA · BRITAIN · SWITZERLAND · NO ADMISSION OF GUILT", source="[S4]"))
    L("h7", IL("h8_vault_return", "in", kicker="RETURNED BY THE US", source="[S14]"),
        P(E.big_number_v, v=0, value=1.4, prefix="\u2248 $", suffix=" BILLION", decimals=1, caption="RETURNED OR HELPED RETURN · US", source="[S14]"))
    L("h8", P(G.debt_ledger, v=0, source="[S10]"), IL("h4b_plain_notes", "in", kicker="RM 31.3 BILLION RECOVERED", source="[S10]"))
    L("h9", ST("That sounds like a happy ending.", I_, v=24))
    L("h10", IL("h10_interest_clock", "in", statement="Borrowed money comes with interest."))
    L("h11", IL("h11_payment_slips", "in", kicker="THE BILL: RM 51.4 BILLION · PAID: RM 42.5 BILLION", source="[S10]"), P(G.debt_ledger, v=1, source="[S10]"))
    L("h12", IL("f6_street_morning", "in", kicker="LEFT FOR THE PUBLIC: \u2248 RM 20 BILLION", source="[S10]"), ST("Even after everything recovered so far.", G_, v=25))
    L("h12b", IL("k8b_bar_chart", "in", statement="Recovering assets doesn't give back the interest."), ST("Malaysia's finance ministry.", G_, v=26))
    L("h13", P(G.payments_2039, source="[S10]"))
    L("h14", IL("e7_prison_corridor", "in", statement="October: a new chance."), P(G.judgment_card, source="[S11]"))
    L("h15", ST("Neither of them in court. No lawyer either.", G_, v=27))

    # ---------------- ENDING ----------------
    L("c7a", P(G.status_board, source="[S2] [S10] [S13] [S14]"))
    L("f1", ST("More than four and a half billion dollars out of the fund.", R_, v=28))
    L("f2", P(G.three_doors, upto=3, v=1, source="[S1]"))
    L("f3", IL("h13_calendar_2039", "in", statement="A former prime minister in prison, appealing."), ST("Two bankers sentenced. A bank fined billions.", G_, v=29))
    L("f4", IL("d10_document_pages", "in", statement="Still nowhere to be found."), ST("The man at the centre of it all: never tried.", R_, v=30))
    L("f5", IL("f5b_superyacht_dawn", "in", kicker="THE YACHT NOW BELONGS TO A CASINO COMPANY", source="[S5]"))
    L("f6", IL("a2b_blueprints", "in", statement="Every year until 2039."), P(G.doors_finale, source="[S10]"))
    end_at = st["f7"]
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
