"""Episode 019 (documentary): "Where did OneCoin's $4 billion go?". Thomas is the narrating voice only.
Illustrations are generated stills (no real people); the machine, the numbers and the cases are drawn in code.
Built from ep018.py. Usage:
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
import scenes_ep019 as G  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep019", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
MAX_SHOT = 5.0

OUTSIDE = {"a2_sofia_office", "t4b_runway_night", "d3_bvi_office", "d8_yacht_marina", "d8b_cape_cod_house", "d9_two_glasses_balcony", "d13_london_flats", "e2_thai_island_house", "e9_estate_sign", "k1b_india_street", "k2_courthouse_ny", "h4_two_courts", "h5_ionian_yacht", "h8_crowd_street", "h9_open_sea"}
FOG = {}
_D = os.path.join(ROOT, "illustrations", "ep019")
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
    L("t1", IL("t1_email_printout", "in", kicker="AUGUST 2014", source="[S2]"), ST("Two founders. One email.", G_, v=0))
    L("t2", IL("t2_exit_list", "in", statement="She calls it the exit strategy."))
    L("t3", P(G.email_card, v=0, source="[S1] [S2]"))
    L("t4", IL("t4_sofia_departures", "in", kicker="25 OCTOBER 2017 · SOFIA \u2192 ATHENS", source="[S8]"),
        IL("t4b_runway_night", "in", statement="Never seen again."))
    L("t5", IL("t5_coin_pile_gold", "in", kicker="MORE THAN $4 BILLION PUT IN", source="[S9]"))
    L("t6", P(G.one_in_hundred, source="[S9]"), IL("t6_small_stack", "in", statement="Roughly one dollar in every hundred."))
    L("t7", IL("t7_empty_vault", "in", statement="Where did the rest go?"))
    L("c0", P(G.title_ep))

    # ---------------- 1 · THE COIN ----------------
    C("c1", 1, "THE COIN")
    L("a1", IL("a1_stage_spotlight", "in", kicker="RUJA IGNATOVA · \u201cDR RUJA\u201d", source="[S3] [S8]"),
        IL("a1b_gown_hanger", "in", statement="The Cryptoqueen, to her fans."))
    L("a2", IL("a2_sofia_office", "in", kicker="SOFIA, BULGARIA · ONECOIN", source="[S1]"), ST("A doctorate in law.", G_, v=1))
    L("a3", IL("a3_sales_hall", "in", kicker="CO-FOUNDER · SEBASTIAN GREENWOOD", source="[S3]"))
    L("a4", IL("a4_bitcoin_coin", "in", statement="The next Bitcoin."), ST("Some called it the Bitcoin killer.", A, v=2))
    L("a5", IL("a5_package_box", "in", statement="You bought an education package."), ST("The coins came with it.", G_, v=3))
    L("a6", P(G.recruit_tree, source="[S3]"))
    L("a7", IL("a7_laptop_chart", "in", statement="On a screen, your coins grew."))
    L("a8", P(G.ledger_compare, source="[S1]"), IL("a8_ledger_blank", "in", statement="OneCoin didn't have one."))
    L("a9", P(G.price_dial, source="[S2]"),
        IL("a9_control_dial", "in", kicker="\u201cSIMULATING SOME VOLATILITY\u201d · HER EMAIL, 2015", source="[S2]"))
    L("a10", IL("a10_trash_bin", "in", kicker="THEIR OWN NAME FOR IT: \u201cTRASHY COIN\u201d", source="[S2]"))
    L("a10b", IL("a10b_server_rack_empty", "in", statement="Not mining anything."), ST("Just telling people things.", G_, v=4))
    L("a11", IL("a11_card_declined", "in", statement="Nobody could spend a single coin."))

    # ---------------- 2 · THE MONEY MACHINE ----------------
    C("c2", 2, "THE MONEY MACHINE")
    L("b1", IL("b1_living_room_meeting", "in", statement="Friends selling to friends."), ST("Families selling to families.", G_, v=5))
    L("b2", IL("b2_stage_confetti", "in", statement="Then came the big events."), ST("A coin that would change the world.", A, v=6))
    L("b3", P(G.revenue_card, source="[S14]"), IL("b3_counting_machine", "in"))
    L("b4", IL("b4_profit_folder", "in", kicker="\u2248 $3 BILLION · COUNTED AS PROFIT", source="[S14]"))
    L("b5", IL("b5_monthly_calendar", "in", kicker="GREENWOOD · A CUT OF THE SALES, EVERY MONTH", source="[S3]"),
        P(E.big_number_v, v=1, value=300, prefix="\u2248 $", suffix=" MILLION", decimals=0,
          caption="GREENWOOD'S TOTAL · ACCORDING TO PROSECUTORS", source="[S3]"))
    L("b5b", IL("b5b_phone_message", "in", kicker="GREENWOOD, ABOUT THE BUYERS: \u201cIDIOTS\u201d", source="[S17]"))
    L("b6", IL("b6_many_screens", "in", statement="Real money in. Numbers on a screen out."))
    L("b7", IL("b7_exchange_board", "in", statement="Any day now: a real exchange."), ST("Where you could finally sell.", G_, v=7))
    L("b7c", IL("b7c_closing_bell", "in", kicker="HER GOAL: \u201cALWAYS CLOSE ON A HIGH PRICE\u201d", source="[S2]"),
        ST("Build confidence.", A, v=8))
    L("b8", IL("b8_calendar_wait", "in", statement="That day never came."))
    L("b9", IL("b9_mirror_coin", "in", statement="A coin that doesn't really exist."))
    L("b9b", IL("b9b_champagne", "in", kicker="\u201cIN PRIVATE WHEN WE MAKE THE MONEY\u201d · HER EMAIL, 2014", source="[S17]"),
        ST("Not something to be proud of, she wrote.", G_, v=10))

    # ---------------- 3 · THIRTEEN DAYS ----------------
    C("c3", 3, "THIRTEEN DAYS")
    L("k1", IL("k1_police_files", "in", statement="By 2017, investigators were closing in."))
    L("k1b", IL("k1b_india_street", "in", kicker="INDIA · 18 PEOPLE ARRESTED FOR SELLING IT", source="[S16]"))
    L("k2", IL("k2_courthouse_ny", "in", kicker="NEW YORK · 12 OCTOBER 2017", source="[S8]"),
        IL("k2b_sealed_envelope", "in", statement="The charges were sealed."))
    L("k3", IL("k3_phone_ringing", "in", kicker="THE FBI: SHE MAY HAVE BEEN TIPPED OFF", source="[S18]"))
    L("k4", P(G.flight_timeline, upto=2, v=0, source="[S8]"), IL("k4_boarding_pass", "in", statement="An ordinary budget flight."))
    L("k5", IL("k5_athens_arrivals", "in", kicker="ATHENS · THE LAST CONFIRMED SIGHTING", source="[S8]"))
    L("k6", IL("k4b_plane_window", "in", statement="No arrest. No body."), P(G.flight_timeline, upto=3, v=1, source="[S8]"))
    L("k7", IL("k7_office_lights", "in", statement="Her company kept selling."), ST("Her younger brother stepped up.", G_, v=11))
    L("k8", IL("k6_empty_seat", "in", statement="A public launch was coming, he said."), ST("Prosecutors: none of that was true.", R_, v=12))
    L("k9", IL("k9_queue_tickets", "in", statement="The money kept coming in."))
    L("k10", ST("Where did it all go?", A, v=13))

    # ---------------- 4 · FOLLOWING THE MONEY ----------------
    C("c4", 4, "FOLLOWING THE MONEY")
    L("d1", IL("d1_paper_trail", "in", statement="Most of it, nobody can point to."), ST("Some trails reached a courtroom.", G_, v=14))
    L("d2", IL("d2_law_office", "in", kicker="MARK SCOTT · PARTNER AT A LARGE US LAW FIRM", source="[S4]"),
        P(G.trails, upto=1, v=0, source="[S4]"))
    L("d3", IL("d3_bvi_office", "in", kicker="2016 · BRITISH VIRGIN ISLANDS", source="[S4]"), ST("He called them the Fenero funds.", I_, v=15))
    L("d4", IL("d4_family_portraits", "in", statement="On paper: wealthy European families."))
    L("d5", P(G.fenero_flow, v=0, source="[S4]"), IL("d5_briefcase_cash", "in", kicker="\u2248 $400 MILLION · ACCORDING TO THE JURY", source="[S4]"))
    L("d6", IL("d6_wire_transfers", "in", statement="Then it moved on."))
    L("d7", P(E.big_number_v, v=4, value=50, prefix="> $", suffix=" MILLION", decimals=0,
              caption="PAID TO SCOTT · ACCORDING TO PROSECUTORS", source="[S4]"))
    L("d8", IL("d8_yacht_marina", "in", statement="A yacht. Luxury cars."))
    L("d8b", IL("d8b_cape_cod_house", "in", kicker="CAPE COD · HOUSES BY THE SEA", source="[S4]"),
        ST("All paid for, prosecutors said, with Ruja's money.", G_, v=16))
    L("d9", IL("d9_two_glasses_balcony", "in", kicker="GILBERT ARMENTA · ONCE HER BOYFRIEND", source="[S5]"))
    L("d10", P(G.trails, upto=2, v=2, source="[S5]"))
    L("d11", IL("d11_compliance_desk", "in", statement="The person meant to keep it honest."), ST("The head of legal and compliance.", G_, v=17))
    L("d12", P(G.trails, upto=4, v=3, source="[S3] [S6]"))
    L("d12b", IL("d12b_fireplace_papers", "in", kicker="2018 · BURNING DOCUMENTS, PROSECUTORS SAY", source="[S6]"),
        ST("When Scott was arrested.", G_, v=18))
    L("d13", IL("d13_london_flats", "in", kicker="LONDON · TWO FLATS IN HER NAME", source="[S12]"), P(G.trails, upto=5, v=4, source="[S12]"))
    L("d14", P(G.trails, upto=5, v=1, source="[S3] [S4] [S5] [S6]"))
    L("d15", IL("d14_scales", "in", statement="Out of more than four."))

    # ---------------- 5 · THE PEOPLE LEFT BEHIND ----------------
    C("c5", 5, "THE PEOPLE LEFT BEHIND")
    L("e1", ST("Not so lucky.", G_, v=19))
    L("e2", IL("e2_thai_island_house", "in", kicker="THAILAND · 2018 · GREENWOOD ARRESTED", source="[S3]"), ST("He pleaded guilty.", I_, v=20))
    L("e3", IL("e3_courtroom_empty", "in", kicker="NEW YORK · 2023", source="[S3]"), P(G.sentences, upto=1, v=0, source="[S3]"))
    L("e3b", IL("e3b_gavel", "in", kicker="\u201cI DESTROYED MY LIFE\u201d · GREENWOOD, IN COURT", source="[S3]"))
    L("e4", P(G.sentences, upto=2, v=1, source="[S4]"))
    L("e4b", ST("Prosecutors had asked for seventeen.", G_, v=21))
    L("e5", P(G.sentences, upto=4, v=2, source="[S5] [S6]"))
    L("e6", IL("e6_witness_chair", "in", statement="Her brother testified against Scott."), P(G.sentences, upto=5, v=3, source="[S7]"))
    L("e7", IL("e7_letters_pile", "in", statement="Most would probably never get anything back."), ST("According to the prosecutors.", G_, v=22))
    L("e8", IL("e8_claim_form", "in", kicker="APRIL 2026 · A CLAIMS PROCESS OPENS", source="[S9]"),
        P(E.big_number_v, v=0, value=40, prefix="\u2248 $", suffix=" MILLION", decimals=0,
          caption="FOR PEOPLE WHO BOUGHT 2014-2019 · US", source="[S9]"))
    L("e9", IL("e9_estate_sign", "in", kicker="GERMANY · \u2248 \u20ac10 MILLION FOR VICTIMS", source="[S12]"), ST("Two flats in London, sold.", G_, v=23))
    L("e10", P(G.back_to_victims, source="[S9] [S12]"))

    # ---------------- 6 · WHERE IS SHE? ----------------
    C("c6", 6, "WHERE IS SHE?")
    L("h1", IL("h2_corkboard", "in", statement="The one person who knows."))
    L("h2", P(G.wanted_card, v=0, source="[S8]"), ST("Only the eleventh woman in the list's history.", G_, v=24))
    L("h2b", ST("Europol had already added her to Europe's most wanted list.", G_, v=25))
    L("h3", P(G.wanted_card, v=1, source="[S8]"))
    L("h3b", IL("h3b_passports", "in", kicker="MAY TRAVEL ON A GERMAN PASSPORT · FBI", source="[S8]"),
        ST("The Emirates. Russia. Germany. Greece.", G_, v=26))
    L("h4", IL("h4_two_courts", "in", kicker="GERMANY AND BULGARIA · CHARGES FILED", source="[S11] [S13]"),
        ST("Waiting for a defendant who isn't there.", G_, v=27))
    L("h5", IL("h5_ionian_yacht", "in", kicker="THE IONIAN SEA · A REPORTED THEORY", source="[S10]"), P(G.theory_card, source="[S10]"))
    L("h6", IL("h6_unsigned_papers", "in", statement="Unsigned."), ST("No authority has ever confirmed it.", R_, v=28))
    L("h7", IL("h3_reward_envelope", "in", statement="Still listed as wanted."), ST("Alive, as far as the law is concerned.", G_, v=29))
    L("h8", IL("h8_crowd_street", "in", statement="Living under a new name?"), ST("Or gone. Nobody can say.", G_, v=30))
    L("h9", IL("t3_suitcase_door", "in", statement="The missing billions are somewhere too."))

    # ---------------- ENDING ----------------
    L("c7a", P(G.status_board, source="[S3] [S4] [S8] [S9] [S12]"))
    L("f1", ST("More than four billion dollars in.", R_, v=31))
    L("f2", ST("Roughly a billion traced in court.", A, v=32), ST("About fifty million on its way back.", G_, v=33))
    L("f3", IL("e5_prison_corridor", "in", statement="All sentenced. Her brother, free."),
        IL("f5_airport_corridor", "in", statement="The founder: missing for nine years."))
    L("f4", IL("f4_email_old", "in", kicker="9 AUGUST 2014", source="[S2]"), P(G.email_card, v=1, source="[S1] [S2]"))
    L("f5", P(G.plan_finale, v=0))
    L("f6", P(G.plan_finale, v=1, source="[S8]"))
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
