"""Episode 018 (documentary): "ATM jackpotting: the new way to rob a bank". Thomas is the narrating voice only.
Illustrations are generated stills (no real people); the machine, the numbers and the cases are drawn in code.
Built from ep017.py. Usage:
  python3 ep018.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E] [--list]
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
import scenes_ep018 as G  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep018", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
MAX_SHOT = 5.0

OUTSIDE = {"t1_bank_drivethru_dusk", "t4_car_taillights_leaving", "t4b_parking_clock", "a1_atm_wall_outside", "b1_vegas_strip_night", "k1_mexico_street_atm", "k7_lone_machine_street", "k9_parking_lot_car", "d6_second_bank_dawn", "d7_texas_gas_station", "d8_new_years_eve", "e2_courthouse_nebraska", "e5_cars_convoy_highway", "e6_credit_union_night", "e11b_maine_town_winter", "h9_street_atm_watch"}
FOG = {}
_D = os.path.join(ROOT, "illustrations", "ep018")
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
    L("t1", IL("t1_bank_drivethru_dusk", "in", kicker="GLENDALE, WISCONSIN · MARCH 2026", source="[S2]"), P(G.cam_timeline, upto=1, v=0, source="[S2]"))
    L("t2", IL("t2_atm_keypad_close", "in", statement="No card. No PIN."), ST("Neither of them types a thing.", G_, v=0))
    L("t3", IL("t3_atm_front_open", "in", kicker="THE FRONT OPENS · WITH A KEY", source="[S2]"), IL("t3b_atm_screen_black", "in", statement="The screen goes black."),
        P(G.cam_timeline, upto=3, v=2, source="[S2]"))
    L("t4", IL("t4_car_taillights_leaving", "in"), IL("t4b_parking_clock", "in", kicker="ABOUT AN HOUR LATER", source="[S2]"))
    L("t5", IL("t5_cash_slot_notes", "in", statement="Stack after stack."), P(G.cam_timeline, upto=6, v=1, source="[S2]"))
    L("t5b", IL("t5b_key_on_hood", "in"))
    L("t6", IL("t6_untouched_card", "in", statement="Nobody's account was touched."), ST("Nobody's card was stolen.", G_, v=1))
    L("t6b", IL("t6b_fbi_style_folder", "in", kicker="THE FBI: \u201cA NEW WAY TO ROB A BANK\u201d", source="[S2]"),
        ST("Last year: more than 700 times.", R_, v=2))
    L("c0", P(G.title_ep))

    # ---------------- 1 · THE MACHINE IN THE WALL ----------------
    C("c1", 1, "THE MACHINE IN THE WALL")
    L("a1", IL("a1_atm_wall_outside", "in", statement="Forget what it looks like from the outside."), ST("Look inside.", A, v=31))
    L("a2", P(G.atm_cutaway, v=0, source="[S1]"), IL("a2b_cash_cassettes", "in"))
    L("a3", IL("a3_computer_board", "in", statement="Many of them run Windows."))
    L("a4", IL("a4_card_inserted", "in", statement="Is this person allowed to have the money?"), P(G.atm_cutaway, v=1, source="[S1]"))
    L("a5", IL("a5_dispenser_rollers", "in", statement="Then: how many notes to count."))
    L("a5b", P(G.xfs_card, source="[S1]"), IL("a5b_cable_bundle", "in"))
    L("a6", IL("a6_crowbar_safe", "in", statement="Built to stop a crowbar."), ST("The weak point is the conversation.", A, v=3))
    L("a7", IL("a7_counting_blur", "in", statement="It doesn't check who's asking."))
    L("a8", P(G.atm_cutaway, v=2, source="[S1]"), IL("a8_bank_phone_silent", "in"))
    L("a8b", IL("a8b_receipt_blank", "in", statement="No transaction for anyone to dispute."), ST("Just a machine doing what it was told.", G_, v=4))

    # ---------------- 2 · THE SHOW IN LAS VEGAS ----------------
    C("c2", 2, "THE SHOW IN LAS VEGAS")
    L("b1", IL("b1_vegas_strip_night", "in", kicker="LAS VEGAS · SUMMER 2010", source="[S5]"), ST("A security researcher: Barnaby Jack.", I_, v=5))
    L("b2", IL("b2_conference_stage", "in", kicker="BLACK HAT · TWO ORDINARY CASH MACHINES", source="[S5]"), ST("One of the biggest hacking conferences in the world.", G_, v=32))
    L("b2b", IL("b2b_cancelled_badge", "in", kicker="2009 · THE TALK WAS PULLED", source="[S5]"), P(G.spread_line, upto=1, v=0, source="[S5]"))
    L("b3", ST("He didn't touch the safe.", G_, v=6))
    L("b4", IL("b4_network_cable_floor", "in", statement="One of them, from somewhere else entirely."))
    L("b5", P(G.jackpot_screen, source="[S5]"), ST("A little tune started playing.", G_, v=33))
    L("b6", IL("b6_notes_falling_stage", "in", statement="In front of the whole room."))
    L("b7", ST("Not stealing. Warning.", A, v=7))
    L("b7b", ST("Both makers had already fixed the flaws.", G_, v=8))
    L("b8", IL("b8_two_machines_spot", "in", statement="These machines trust whatever is talking to them."))
    L("b9", IL("b9_empty_stage_after", "out", kicker="BARNABY JACK · DIED 2013", source="[S5]"), P(G.spread_line, upto=2, v=1, source="[S5]"))

    # ---------------- 3 · FROM A STAGE TO THE STREET ----------------
    C("c3", 3, "FROM A STAGE TO THE STREET")
    L("k1", IL("k1_mexico_street_atm", "in", kicker="MEXICO · 2013", source="[S6]"), P(G.spread_line, upto=3, v=2, source="[S6]"))
    L("k2", IL("k2_greek_coin", "in", kicker="\u201cPLOUTUS\u201d · THE GREEK GOD OF WEALTH", source="[S6]"))
    L("k3", IL("k3_puppet_strings", "in", statement="The cash answered to it, not the bank."))
    L("k3b", IL("k3b_phone_text_glow", "in", statement="Later: pay out by text message."))
    L("k4", ST("Almost five years: no confirmed US case.", G_, v=9), ST("Then that changed.", A, v=34))
    L("k5", IL("k5_secret_service_desk", "in", kicker="JANUARY 2018 · US SECRET SERVICE WARNING", source="[S7]"), ST("A quiet warning to American banks.", G_, v=35))
    L("k6", P(G.spread_line, upto=4, v=3, source="[S7]"), ST("The first American machines, emptied.", R_, v=10))
    L("k6b", IL("k6b_tech_toolbox", "in", kicker="DRESSED AS ATM TECHNICIANS", source="[S7]"), IL("k6_pharmacy_atm", "in"))
    L("k6c", IL("k6c_out_of_service", "in", statement="\u201cOut of service.\u201d"))
    L("k6d", P(N.count_up, v=0, value=40, prefix="", suffix=" NOTES", caption="EVERY 23 SECONDS · PAST ATTACKS · SECRET SERVICE", source="[S7]"), ST("Forty notes. Every twenty-three seconds.", R_, v=36))
    L("k6e", ST("Into a large bag.", I_, v=11), ST("Then the technicians came back for their kit.", G_, v=12))
    L("k6f", P(E.big_number_v, v=0, value=1, prefix="> $", suffix=" MILLION", decimals=0, caption="THE FIRST US CASES · SECRET SERVICE", source="[S7]"), ST("The first American cases.", G_, v=49))
    L("k7", IL("k7_lone_machine_street", "in", statement="Somebody had to stand at the machine."))
    L("k8", P(G.cam_timeline, upto=2, v=3, source="[S2]"))
    L("k9", ST("Not a hacker on the other side of the world.", G_, v=37), IL("k9_parking_lot_car", "in", statement="Two men in a car park, with a key."))

    # ---------------- 4 · SEVEN HUNDRED TIMES ----------------
    C("c4", 4, "SEVEN HUNDRED TIMES")
    L("d1", IL("d1_alert_printout", "in", kicker="FBI · FLASH ALERT · FEBRUARY 2026", source="[S1]"))
    L("d2", P(G.fbi_numbers, source="[S1]"), IL("d2_map_pins", "in"))
    L("d3", P(G.share_ring, source="[S1]"))
    L("d4", IL("d4_cash_cassette_empty", "in", kicker="2025 · MORE THAN $20 MILLION", source="[S1]"))
    L("d4b", P(E.big_number_v, v=2, value=40, prefix="≈ $", suffix=" MILLION", decimals=0, caption="LOSSES IN DOJ CASES SINCE 2021 · ROUGHLY", source="[S4]"), ST("According to the Justice Department.", G_, v=38))
    L("d5", IL("d5_stopwatch_atm", "in", statement="Minutes."), ST("Often, nobody notices until it's gone.", G_, v=13))
    L("d6", IL("d6_second_bank_dawn", "in", kicker="GREENFIELD, WI · ≈ $230,000", source="[S2]"), P(G.incident_map, upto=2, v=0, source="[S2]"))
    L("d6b", ST("Connected? Nobody has said.", G_, v=14))
    L("d7", IL("d7_texas_gas_station", "in", kicker="HARRIS COUNTY, TEXAS · > $236,000", source="[S10]"), P(G.incident_map, upto=4, v=1, source="[S10]"))
    L("d8", IL("d8_new_years_eve", "in", kicker="NORWICH, CT · 31 DEC 2025 · PROSECUTORS SAY", source="[S9]"), ST("New Year's Eve.", G_, v=39))
    L("d9", ST("The part people get wrong.", A, v=40), IL("d9_wallet_safe", "in", statement="Your money was never in danger."))
    L("d10", P(G.who_pays, source="[S10]"), IL("d10_small_shop_atm", "in"))
    L("d10b", ST("Why most people have never heard of it.", A, v=15))

    # ---------------- 5 · THE CREWS ----------------
    C("c5", 5, "THE CREWS")
    L("e1", ST("So who is doing this?", I_, v=16))
    L("e2", IL("e2_courthouse_nebraska", "in", kicker="FEDERAL COURT · DISTRICT OF NEBRASKA", source="[S3] [S4]"), ST("The biggest case of its kind.", G_, v=41))
    L("e3", IL("e3_indictment_stack", "in", statement="Ninety-three people charged."))
    L("e3b", P(G.case_counter, source="[S3] [S4]"), ST("Fifty-four. Thirty-one more. Six more.", G_, v=42))
    L("e4", ST("Linked by the Justice Department to a Venezuelan gang.", G_, v=17), ST("Designated a terrorist organisation by the US.", G_, v=18))
    L("e5", IL("e5_cars_convoy_highway", "in", kicker="IN GROUPS · SEVERAL VEHICLES · THE INDICTMENTS SAY", source="[S4]"))
    L("e6", ST("A bank or a credit union first.", G_, v=43), IL("e6_credit_union_night", "in", statement="Where the machine stood. What alarm it had."))
    L("e7", IL("e7_usb_drive_dark", "in", kicker="THEN THE MALWARE · PROSECUTORS ALLEGE", source="[S4]"))
    L("e8", P(G.losses_card, source="[S3]"), IL("e8_ledger_losses", "in"))
    L("e8b", ST("Tried to take. Didn't get.", G_, v=19))
    L("e9", ST("Each attempt: more than $100,000.", R_, v=20), ST("According to the Justice Department's figures.", G_, v=44))
    L("e10", P(G.charges_list, source="[S3]"))
    L("e11", IL("e10_gavel_block", "in", kicker="MAXIMUM · 20 TO 335 YEARS", source="[S3]"))
    L("e11b", IL("e11b_maine_town_winter", "in", kicker="AUGUSTA, MAINE · AN ATTEMPTED JACKPOTTING", source="[S9]"), P(G.incident_map, upto=5, v=2, source="[S2] [S9] [S10]"))
    L("e12", ST("Charges. Not proven in court.", I_, v=21), ST("Every one of them is presumed innocent.", G_, v=22))

    # ---------------- 6 · CLOSING THE DOOR ----------------
    C("c6", 6, "CLOSING THE DOOR")
    L("h1", IL("h1_old_atm_basement", "in", statement="A trick from 2010. Still working."))
    L("h2", ST("Not a bug in one machine.", G_, v=23), ST("It's in how they're built.", A, v=24))
    L("h2b", IL("h6_padlock_drive", "in", kicker="2018 · \u201cUPDATE FROM WINDOWS XP\u201d", source="[S7]"), ST("Old systems were the easiest targets.", G_, v=25))
    L("h3", P(G.defence_list, upto=0, v=0, source="[S1]"))
    L("h4", IL("h4_lock_close", "in"), P(G.defence_list, upto=2, v=1, source="[S1]"))
    L("h5", IL("h5_camera_atm", "in"), P(G.defence_list, upto=4, v=2, source="[S1]"))
    L("h6", P(G.defence_list, upto=6, v=3, source="[S1]"), IL("h4b_alarm_light", "in"))
    L("h7", IL("h7_power_switch", "in", statement="Shut it down before it pays out."))
    L("h7b", IL("h7b_bank_training_room", "in"), P(G.defence_list, upto=8, v=4, source="[S1]"))
    L("h8", ST("None of it is new technology.", G_, v=45), ST("Don't trust whatever is talking to you.", A, v=26))
    L("h9", IL("h9_street_atm_watch", "in", statement="Front open, no bank van? Worth a call."), ST("That's worth a call.", I_, v=46))

    # ---------------- ENDING ----------------
    L("c7a", P(G.status_board, source="[S1] [S2] [S3] [S10]"))
    L("f1", ST("As of the end of December.", G_, v=47), IL("f1_us_map_glow", "in", kicker="1,900 ATTACKS SINCE 2020", source="[S1]"))
    L("f2", ST("More than $20 million in one year.", R_, v=27), ST("93 charged in one case alone.", G_, v=28))
    L("f3", ST("No accounts emptied. Just the machines.", I_, v=29))
    L("f4", ST("And the men from the video?", I_, v=48), ST("Glendale: nobody charged yet, in the reports we found.", G_, v=30))
    L("f5", IL("f5_phone_selfie_glow", "in"), P(G.selfie_finale, source="[S2]"))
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
