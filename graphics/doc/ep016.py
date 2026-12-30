"""Episode 015 (documentary): "The $6.3 billion Binance hack: where did the money go?" Thomas is the narrating voice only.
Illustrations are generated stills (no real people); the attack, the freezes and the laundering are drawn in code.
Built from ep014.py. Usage:
  python3 ep016.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E] [--list]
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
import scenes_ep016 as G  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep016", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
MAX_SHOT = 5.0

OUTSIDE = {"t2_fire_truck_dawn", "a1_town_street_night", "a1b_car_park_exterior", "a2_christmas_window", "b10b_patrol_car_away", "c3b_sunday_empty_street", "c11_alarm_night", "d1_crowd_outside_bank", "d2_police_tape_night", "d6_license_plate_blank", "d6b_highway_night", "e1_dark_road_out", "e4_bank_facade_day", "f3_family_window"}
FOG = {}
_D = os.path.join(ROOT, "illustrations", "ep016")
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
        L(k, P(M.chapter, n=n, title=title, v=n))

    A, R_, I_, G_ = S.AMBER, S.RED, S.INK, S.GREY

    # ---------------- COLD OPEN ----------------
    T.append((0.0, st["t1"], blank, {}))
    L("t1", IL("t1_alarm_light_dark_bank", "in", kicker="SATURDAY 27 DECEMBER 2025 · ~06:00", source="[S1]"),
        ST("A fire alarm, inside a savings bank.", I_, v=0))
    L("t2", IL("t2_fire_truck_dawn", "in", kicker="POLICE + 20 FIREFIGHTERS", source="[S1]"), ST("No smoke. No damage.", G_, v=1))
    L("t3", IL("t3_roll_shutter_closed", "in", statement="Nobody got past the shutter."),
        IL("t3b_footsteps_leaving", "in", statement="A false alarm. They left."))
    L("t4", IL("t4_clock_1045", "in", kicker="4.5 HOURS LATER · 10:45", source="[S2]"), ST("The first box was broken open.", R_, v=2))
    L("t5", IL("t5_empty_boxes_wall", "in", statement="Almost every box. Empty."),
        P(N.count_up, v=0, value=3200, prefix="", suffix="", caption="BOXES BROKEN OPEN · ABOUT", source="[S5]"))
    L("t6", P(E.big_number_v, v=0, value=150, prefix="€", suffix="M+", decimals=0, caption="THE LOSS · PER POLICE", source="[S5]"))
    L("t6b", IL("t6_cash_gold_pile", "in", kicker="ONE YEAR LATER · NO ARRESTS", source="[S4]"),
        IL("t6b_vault_hole_beam", "in", statement="So who were they?"))
    L("c0", P(G.title_ep))

    # ---------------- 1 · THE QUIET DAYS ----------------
    C("c1", 1, "THE QUIET DAYS")
    L("a1", IL("a1_town_street_night", "in", kicker="BUER · GELSENKIRCHEN · GERMANY", source="[S1]"),
        IL("a1b_car_park_exterior", "in", statement="Next door: a multi-storey car park."))
    L("a2", P(G.weekend, upto=3, source="[S4]"), IL("a2_christmas_window", "in"))
    L("a3", IL("a3_basement_stairs", "in", statement="Nobody had a reason to go down."))
    L("a4", IL("a4_box_wall_closed", "in", kicker="3,250 SAFE DEPOSIT BOXES", source="[S1]"))
    L("a5", IL("a5_open_box_valuables", "in", statement="Cash. Gold. Jewellery."), ST("Some kept their whole savings.", A, v=3))
    L("a5b", IL("a5b_key_in_lock", "in", statement="Only the owner knows what's inside."), ST("That is the point of a box.", G_, v=4))
    L("a6", IL("a6_envelope_cash", "in", kicker="ONE RETIRED CUSTOMER · PER THEIR LAWYER", source="[S8]"),
        P(N.count_up, v=1, value=400000, prefix="€", suffix="", caption="FROM SELLING A FLAT · ALMOST", source="[S8]"))
    L("a7", IL("a7_insurance_paper", "in", kicker="STANDARD INSURANCE · €10,300 PER BOX", source="[S1] [S4]"))
    L("a8", ST("Remember that number.", A, v=5))
    L("a8b", IL("a8_scale_coins", "in", statement="What was really in the boxes?"), ST("And could anyone prove it?", I_, v=6))

    # ---------------- 2 · THE WAY IN ----------------
    C("c2", 2, "THE WAY IN")
    L("b1", IL("b1_car_park_level", "in", statement="They came from the car park."))
    L("b2", P(G.floor_plan, upto=1, v=1, source="[S1] [S2]"), IL("b2_emergency_exit_door", "in", kicker="AN EMERGENCY EXIT · TAMPERED WITH, INVESTIGATORS BELIEVE"))
    L("b3", IL("b3_corridor_cameras", "in", statement="Past several security systems."), P(G.floor_plan, upto=3, v=3, source="[S1]"))
    L("b3b", IL("b3b_shadow_on_wall", "in", statement="They may have come close to being caught."), ST("They weren't.", R_, v=7))
    L("b4", IL("b4_silicone_lock", "in", kicker="SILICONE IN THE LOCK", source="[S4]"))
    L("b5", IL("b5_archive_shelves", "in", statement="On the other side: the vault."))
    L("b6", IL("b6_core_drill", "in", kicker="A HEAVY INDUSTRIAL DRILL", source="[S1] [S4]"), P(G.drill_hole, source="[S1]"))
    L("b7", IL("b6b_concrete_core", "in"))
    L("b8", IL("b7_crawl_hole_vault", "in", statement="Then they crawled through."))
    L("b9", IL("b8_smoke_detector", "in", statement="A fire alarm was triggered."), P(G.alarm_log, source="[S1] [S2]"))
    L("b10", IL("b9_firefighters_leaving", "in", statement="Everyone heard it. Nobody followed it in."),
        IL("b10_parliament_hall", "in", kicker="NRW INTERIOR MINISTER · STATE PARLIAMENT", source="[S2]"))
    L("b10b", P(E.quote_v, v=0, quote="No smoke, no smell of fire, or damage.", who="HERBERT REUL · NRW INTERIOR MINISTER", source="[S2]"),
        IL("b10b_patrol_car_away", "in", statement="Police had no warrant to search the bank."))

    # ---------------- 3 · INSIDE THE VAULT ----------------
    C("c3", 3, "INSIDE THE VAULT")
    L("k1", IL("c1_server_cabinet", "in", kicker="THE BANK'S COMPUTER", source="[S2]"), P(G.box_clock, source="[S2]"))
    L("k2", ST("The last one recorded: 14:44.", A, v=8))
    L("k3", P(G.box_counter, source="[S1] [S5]"), IL("c2_afternoon_light", "in", statement="Four hours? Or did it stop counting?"))
    L("k3b", IL("c3_counter_stopped", "in"))
    L("k4", IL("c3b_sunday_empty_street", "in", kicker="NIGHT OF 27–28 DECEMBER", source="[S1]"),
        IL("c4_stairwell_bags", "in", statement="Several men. Big bags."))
    L("k5", IL("c5_scattered_jewelry", "in"))
    L("k6", IL("c6_watches_left", "in", statement="Watches with serial numbers stayed."))
    L("k7", IL("c7_silver_bars", "in", statement="Silver bars. Too heavy."))
    L("k8", P(G.left_behind, source="[S4]"), IL("c7b_cash_bundles_floor", "in", statement="They even left cash."))
    L("k9", IL("c8_melting_gold", "in", statement="Gold that can be melted."), ST("Money that can't be traced.", A, v=9))
    L("k10", IL("c9_chemical_haze", "in", kicker="AMMONIA · CHLORINE · FIRE EXTINGUISHERS", source="[S4]"),
        IL("c9b_extinguisher_floor", "in"))
    L("k11", IL("c10_hair_evidence", "in", statement="False clues, reportedly."))
    L("k12", IL("c11_alarm_night", "in", kicker="MONDAY 29 DECEMBER · 03:58", source="[S1]"),
        IL("c12_vault_chaos", "in", statement="Half a million items on the floor."))
    L("k12b", IL("c12b_wet_photos", "in", statement="Soaked by water and chemicals."), ST("Papers. Photographs. Letters.", G_, v=10))

    # ---------------- 4 · THE HUNT ----------------
    C("c4", 4, "THE HUNT")
    L("d1", IL("d1_crowd_outside_bank", "in", kicker="ABOUT 200 CUSTOMERS OUTSIDE", source="[S1]"),
        ST("What is left of my box?", I_, v=11))
    L("d2", IL("d2_police_tape_night", "in", statement="One of the biggest cases in the state's history."))
    L("d2b", P(G.estimates, source="[S3] [S5]"), IL("d2b_rising_graph", "in"))
    L("d3", IL("d3_incident_room", "in", kicker="NEARLY 300 OFFICERS AT THE PEAK", source="[S4]"),
        ST("Seven days a week.", G_, v=12))
    L("d3b", IL("d3b_files_stack", "in", kicker="JANUARY 2026 · +120 INVESTIGATORS", source="[S9]"))
    L("d4", IL("d4_green_gloves", "in", statement="One of them wore bright green gloves."))
    L("d5", IL("d5_black_sport_car", "in", kicker="BLACK AUDI RS 6 · WHITE MERCEDES VAN · FAKE PLATES", source="[S1] [S4]"))
    L("d6", IL("d6_license_plate_blank", "in", statement="A plate from a car stolen in Hanover."), IL("d6b_highway_night", "in"))
    L("d7", IL("d7_fingerprint_powder", "in", kicker="~300 USABLE TRACES", source="[S4]"), IL("d7b_shoe_print", "in"))
    L("d8", IL("d8_evidence_shelves", "in", kicker="~50,000 ITEMS CATALOGUED", source="[S4]"), P(G.evidence_board, source="[S4]"))
    L("d8b", IL("d8b_viewing_table", "in", statement="That ring. That box. That envelope."), ST("By appointment.", G_, v=13))
    L("d9", IL("d9_tv_studio", "in", kicker="AKTENZEICHEN XY · ZDF · 9 DECEMBER 2026", source="[S7]"))
    L("d10", IL("d10_red_seatbelt", "in", statement="Red seat belts."), IL("d10b_sport_rim", "in", statement="Sport rims."))
    L("d11", P(G.audi_card, source="[S4] [S7]"), IL("d11_phone_ringing", "in", statement="Viewers called in."))
    L("d11b", IL("d11b_car_options", "in", statement="Built to order, option by option."), ST("Somebody ordered that exact car.", A, v=14))
    L("d12", ST("Who configured it?", R_, v=15))
    L("d12b", IL("d12_open_question", "in", kicker="THE INTERIOR MINISTER'S QUESTIONS", source="[S2]"),
        IL("d12b_drill_silence", "in", statement="Why did nobody hear the drill?"))

    # ---------------- 5 · WHO PAYS ----------------
    C("c5", 5, "WHO PAYS")
    L("e1", IL("e1_dark_road_out", "in", statement="Where did the money go? Nobody outside the gang knows."))
    L("e2", IL("e2_crucible_cooling", "in", kicker="A CRIMINOLOGIST · TO DPA", source="[S4]"), ST("Cash is almost impossible to follow.", G_, v=16))
    L("e3", IL("e3_scale_justice", "in", statement="Who pays for it?"))
    L("e4", IL("e4_bank_facade_day", "in", kicker="THE BANK'S POSITION", source="[S5] [S8]"),
        P(E.explainer_v, v=0, name="THE BANK SAYS", lines=[(0.3, "It was a victim too"), (1.2, "Secured to the recognised state of the art")], source="[S5] [S8]"))
    L("e5", IL("e5_returned_boxes", "in", kicker="ALMOST 1,000 BOXES HANDED BACK", source="[S4]"),
        P(N.count_up, v=4, value=740, prefix="", suffix="+", caption="PAYOUTS OF €10,300 · CASES", source="[S4]"))
    L("e6", IL("e6_kitchen_letter", "in", statement="For many, it's not even close."))
    L("e6b", P(G.insurance_gap, source="[S4]"), ST("The insurance pays €10,300.", R_, v=17))
    L("e7", IL("e7_court_corridor", "in", kicker="REGIONAL COURT ESSEN", source="[S4]"), P(G.court_board, source="[S4]"))
    L("e8", ST("Then, a few days before the anniversary, a report.", A, v=18))
    L("e9", IL("e8_report_binder", "in", kicker="83 PAGES · FOR THE GELSENKIRCHEN POLICE", source="[S5] [S6]"),
        ST("Experts linked to the insurance industry.", G_, v=19))
    L("e9b", P(E.explainer_v, v=1, name="ONE QUESTION", lines=[(0.3, "Was this vault protected"), (1.0, "the way a vault should be?")], source="[S5]"),
        ST("Commissioned by the police themselves.", I_, v=20))
    L("e10", IL("e10_alarm_panel_old", "in", kicker="AS REPORTED BY DER SPIEGEL", source="[S5]"), P(G.report_check, source="[S5]"))
    L("e11", IL("e11_wall_sensor_missing", "in", statement="No sensors in the wall while the drill was in it."))
    L("e12", IL("e12_old_camera_1998", "in", kicker="UNCHANGED SINCE JANUARY 1998 · THE REPORT SAYS", source="[S5]"),
        ST("Since 1998.", R_, v=21))
    L("e13", ST("The bank says it hasn't seen the report.", I_, v=22), ST("It firmly rejects the claim.", G_, v=23))
    L("e14", IL("e14_court_files", "in", statement="The court cases are paused."))
    L("e14b", IL("e14b_staff_desks", "in", kicker="~30 BANK STAFF · STILL ON IT", source="[S4]"), ST("A process with no end date.", A, v=24))
    L("c6", P(E.status_board, title="STATUS AS OF 30 DECEMBER 2026",
              rows=[("ARRESTS", "None"), ("LOSS · PER POLICE", "> €150 million"), ("LAWSUITS", "Paused")],
              source="[S4] [S5]"))

    # ---------------- ENDING ----------------
    L("f1", IL("f1_vault_now_empty", "in", statement="One year later."), ST("Over €150 million, police say.", A, v=25))
    L("f2", IL("f2_three_objects", "in", statement="300 traces. One Audi. Green gloves."))
    L("f3", ST("No arrests. No public trace of the loot.", R_, v=26))
    L("f3b", IL("f3_family_window", "in", statement="Families still waiting."))
    L("f4", P(N.count_up, v=5, value=300, prefix="", suffix="", caption="TRACES · 'ALMOST CERTAIN', SAYS THE INVESTIGATOR", source="[S4]"),
        ST("One day, an arrest. He won't say when.", I_, v=27))
    L("f5", IL("f5_alarm_dawn_return", "in", statement="One Saturday morning."), P(G.shutter_finale, source="[S1] [S2]"))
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
