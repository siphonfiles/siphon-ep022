"""Episode 015 (documentary): "The $6.3 billion Binance hack: where did the money go?" Thomas is the narrating voice only.
Illustrations are generated stills (no real people); the attack, the freezes and the laundering are drawn in code.
Built from ep014.py. Usage:
  python3 ep015.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E] [--list]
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
import scenes_ep015 as G  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep015", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
MAX_SHOT = 5.0

OUTSIDE = {"t5_particles_leaving_building", "t6b_snow_trail_coins", "b8_midnight_window", "d4_bridges_light_trails", "d4b_two_shores", "d5_toll_barrier_closing", "d6b_shutter_closed", "d7_quiet_street_dawn", "d8_harbor_dawn_containers", "e9_road_into_fog", "f4_maze_from_above", "r9_footprints_snow_night"}
FOG = {}
_D = os.path.join(ROOT, "illustrations", "ep015")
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
    L("t1", IL("t1_server_aisle_night", "in", kicker="29 OCTOBER 2026 · 20:05 UTC"), IL("t2_ops_monitor_scroll", "in"),
        ST("Five wallets started sending money out.", I_, v=0))
    L("t2", P(G.xrp_ticker, source="[S1]"), ST("Four minutes.", R_, v=1))
    L("t3", IL("t3_vault_door_open_datacenter", "in", statement="About $6.3 billion."),
        P(E.big_number_v, v=0, value=6.34, prefix="$", suffix="B", decimals=2, caption="TAKEN · PER BINANCE", source="[S1] [S3]"),
        ST("The largest crypto theft ever recorded.", A, v=2))
    L("t4", IL("t4_trading_floor_alarm", "in"), ST("Customers would not lose a cent.", I_, v=3))
    L("t5", IL("t5_particles_leaving_building", "in", statement="It has to go somewhere."))
    L("t6", IL("t6_corridor_light_trail", "in", kicker="TWO MONTHS LATER"), ST("Part of it is still moving.", A, v=4))
    L("t6b", IL("t6b_snow_trail_coins", "in"), ST("Hop by hop.", G_, v=5), ST("From a job interview to a frozen fortune.", I_, v=6))
    L("c0", P(G.title_ep))

    # ---------------- 1 · THE JOB INTERVIEW ----------------
    C("c1", 1, "THE JOB INTERVIEW")
    L("a1", ST("It started with a job offer.", A, v=7))
    L("a1b", IL("a1b_dev_back_view", "in", kicker="JUNE 2026", source="[S1]"), P(G.intrusion_path, upto=1, v=1, source="[S1]"))
    L("a1c", IL("a1c_laptop_it_box", "in", statement="Caught. Laptop replaced."), ST("The team was still a target.", R_, v=8))
    L("a2", IL("a2_phone_message_glow", "in", kicker="SEPTEMBER 2026 · A JOB PLATFORM", source="[S1]"),
        ST("A 'project director' gets in touch.", I_, v=9))
    L("a3", IL("a3_video_call_blur", "in", kicker="INTERVIEW 1 · A FRIENDLY RECRUITER", source="[S1]"),
        IL("a3b_fake_lobby", "in", kicker="INTERVIEW 2 · A COMPANY THAT DIDN'T EXIST"), ST("A CEO of nothing.", G_, v=10))
    L("a4", IL("a4_terminal_badge", "in", statement="On his work computer."), ST("Download this project. Run it.", A, v=11))
    L("a5", IL("a5_toolbox_impostor", "in", kicker="ONE TOOL, SWAPPED FOR A COPY", source="[S1]"),
        IL("a5b_wrench_reflection", "in", statement="The copy called home."))
    L("a5b", ST("A tool developers use every day.", G_, v=12), ST("Nobody looks at it twice.", I_, v=13))
    L("a6", IL("a6_camera_wrong_way", "in", statement="Security software never saw it."))
    L("a7", IL("a7_wall_of_padlocks", "in", kicker="2026 · 57 ATTACKS STOPPED", source="[S1]"),
        ST("This one got through.", R_, v=14))
    L("a8", P(G.intrusion_path, upto=3, v=3, source="[S1]"), IL("a8_three_desks_glow", "in", kicker="20 OCTOBER · AN INTERNAL AI TOOL"))
    L("a9", IL("a9_token_card_lamp", "in", statement="A token to launch new software."), P(G.intrusion_path, upto=4, v=4, source="[S1]"))
    L("a10", IL("a10_hourglass_desk", "in", statement="Nine days later, they used it."))

    # ---------------- 2 · FOUR HOURS ----------------
    C("c2", 2, "FOUR HOURS")
    L("b1", IL("b1_empty_chair_screen", "in", kicker="29 OCTOBER · 17:15 UTC", source="[S1]"),
        IL("b1b_server_long_exposure", "in", statement="Pointed at the signing service."),
        ST("Their own program, inside the wallet system.", I_, v=15))
    L("b1b", ST("Almost three hours inside first.", A, v=16), ST("Before the first coin moved.", G_, v=17))
    L("b2", IL("b2_coin_waterfall", "in", kicker="XRP · SOL · OP · 18,270 BTC", source="[S1]"),
        P(N.count_up, v=0, value=18270, prefix="", suffix=" BTC", caption="FROM ONE HOT WALLET", source="[S1]"))
    L("b3", IL("b3_control_room_red", "in", statement="Alarms. Withdrawals stopped."), ST("And the money kept leaving.", R_, v=18))
    L("b4", IL("b4_key_and_ghost_copy", "in", statement="Cleverer than stealing a key."))
    L("b5", P(G.spare_key, source="[S1]"), IL("b5_key_in_glass_block", "in", kicker="A RECENT ETHEREUM FEATURE · EIP-7702"))
    L("b6", IL("b6_door_shut_window_open", "in", statement="Shutting the front door didn't remove it."),
        ST("A spare key, hidden on the blockchain.", A, v=19))
    L("b6b", IL("b6b_stack_signed_forms", "in", kicker="50 SIGNING TRANSACTIONS", source="[S1]"), ST("Each one looked routine.", G_, v=20))
    L("b7", IL("b7_round_table_empty_chairs", "in", statement="No single person could cancel it."),
        ST("Binance had to build a way out. On the spot.", I_, v=21))
    L("b8", IL("b8_midnight_window", "in", kicker="23:56 UTC · LAST STOLEN TRANSFER", source="[S1]"),
        P(N.count_up, v=1, value=2962, prefix="", suffix=" ETH", caption="THE LAST ONE", source="[S1]"))
    L("b9", IL("b9_key_in_forge", "in", kicker="00:10 UTC · SPARE KEY DESTROYED"), P(G.four_hours, source="[S1]"))

    # ---------------- 3 · THE RACE ----------------
    C("c3", 3, "THE RACE")
    L("r1", P(G.stable_split, source="[S4]"), IL("r1_light_banknotes", "in", statement="Digital dollars."))
    L("r2", IL("r2_frost_on_coins", "in", statement="Their issuers can freeze them."))
    L("r3", IL("r3_coins_in_ice_block", "in", kicker="TETHER · 37 MINUTES", source="[S4] [S5]"),
        P(E.big_number_v, v=1, value=1.567, prefix="$", suffix="B+", decimals=3, caption="USDT FROZEN · PER TETHER", source="[S5]"))
    L("r4", IL("r4_frost_on_glass", "in", kicker="CIRCLE · ALL OF IT", source="[S4] [S5]"),
        P(N.count_up, v=3, value=823, prefix="$", suffix="M", caption="USDC FROZEN BEFORE IT MOVED", source="[S4]"))
    L("r5", IL("r5_gate_closing_coins", "in", statement="Some slipped through."), P(G.freeze_board, source="[S4] [S5]"),
        ST("Swapped into coins nobody can freeze.", R_, v=22))
    L("r6", P(G.frozen_meter, source="[S1] [S4]"), IL("r6_vault_half_frozen", "in"))
    L("r6b", IL("r6b_phone_nightstand", "in", kicker="YI HE · BINANCE CO-FOUNDER", source="[S8]"),
        P(E.quote_v, v=0, quote="User funds are safe. Binance will cover all hacking losses.", who="YI HE · ON X · 29 OCTOBER 2026", source="[S8]"))
    L("r6c", IL("r6c_gold_bars_refill", "in", kicker="31 OCTOBER · 98% PUT BACK", source="[S1]"), ST("Out of its own pocket.", A, v=23))
    L("r7", IL("r7_evidence_room_map", "in", kicker="31 OCTOBER · THE FBI", source="[S2]"),
        P(E.explainer_v, v=0, name="TRADERTRAITOR", lines=[(0.3, "North Korea, says the FBI"), (1.2, "Converting the loot mostly into ether")], source="[S2]"))
    L("r8", IL("r8_wall_of_addresses", "in", kicker="608 ETH · 19 BTC · 1 SOL ADDRESSES", source="[S2]"), ST("Block them, everywhere.", A, v=24))
    L("r9", IL("r9_footprints_snow_night", "in", statement="The other half was already on the run."))

    # ---------------- 4 · THE LAUNDRY ----------------
    C("c4", 4, "THE LAUNDRY")
    L("d1", IL("d1_lantern_splits", "in", kicker="30 OCTOBER · 02:19 UTC · TRON", source="[S4]"), ST("Tiny amounts. Brand-new addresses.", I_, v=25))
    L("d2", P(G.fanout, source="[S4]"))
    L("d3", IL("d3_ticker_paper", "in", statement="Every three seconds. For two days."))
    L("d4", IL("d4_bridges_light_trails", "in", kicker="SIX BRIDGES · 2.5 HOURS", source="[S4]"), ST("Across to other blockchains.", G_, v=26))
    L("d4b", IL("d4b_two_shores", "in", statement="The trail changes language."), ST("Locked here. Reissued there.", I_, v=27))
    L("d5", IL("d5_toll_barrier_closing", "in", kicker="XRP · VIA THORCHAIN", source="[S4]"), ST("THORChain kept halting it.", R_, v=28))
    L("d6", IL("d6_coin_washing_machine", "in", kicker="SOL → BITCOIN · ETHER → TORNADO CASH", source="[S4]"),
        ST("Sold. Bridged. Turned into bitcoin.", I_, v=29))
    L("d6b", IL("d6b_shutter_closed", "in", kicker="PRIVACY CASH · ~$6.7M", source="[S4]"), ST("Then it shut its doors.", G_, v=30))
    L("d7", IL("d7_quiet_street_dawn", "in", statement="Then it went quiet."))
    L("d8", IL("d8_harbor_dawn_containers", "in", kicker="17–20 NOVEMBER", source="[S4]"),
        P(N.count_up, v=4, value=488000, prefix="", suffix=" ETH", caption="MOVED IN FOUR MORNINGS · ~$860M", source="[S4]"))
    L("d9", IL("d9_identical_crates", "in", statement="Batches of 12,000. Same early window."))
    L("d10", P(G.route_chain, v=1, source="[S4]"), IL("d10_conveyor_coins", "in"))
    L("d10b", IL("d10b_lock_no_keyhole", "in", statement="Nobody can freeze bitcoin."), ST("No issuer. No off switch.", G_, v=44))
    L("d11", P(G.coinjoin, source="[S4]"), IL("d11_jar_many_shadows", "in"), ST("Nobody can say whose coin is whose.", A, v=31))
    L("d12", IL("d12_jar_mixed_coins", "in", kicker="THROUGH COINJOINS · BY MID-DECEMBER", source="[S4]"),
        P(N.count_up, v=5, value=14330, prefix="", suffix="+ BTC", caption="ABOUT $830 MILLION", source="[S4]"))
    L("d13", P(G.scale_board, source="[S4]"), IL("d13_web_of_threads", "in"))
    L("d14", IL("d14_pinball_ball", "in", kicker="TRON", source="[S4]"), ST("Every dollar moved about nine times.", I_, v=32))
    L("d15", IL("d15_two_rivers_light", "in", kicker="~$16M · ALONGSIDE BITGET HACK MONEY", source="[S4]"),
        ST("Another exchange theft. The same wallets.", R_, v=33))

    # ---------------- 5 · WHAT'S LEFT ----------------
    C("c5", 5, "WHAT'S LEFT")
    L("e1", IL("e1_red_screens_room", "in", statement="In December, the selling sped up."))
    L("e2", P(G.sells_bars, source="[S6]"), ST("$38 million in 24 hours.", R_, v=34))
    L("e3", P(G.route_chain, v=0, source="[S6]"), IL("e3_three_steps_light", "in"))
    L("e4", IL("e4_warehouse_crates_glow", "in", kicker="15 DECEMBER · STILL HELD", source="[S6]"),
        P(N.count_up, v=6, value=158872, prefix="", suffix=" ETH", caption="ONE WALLET", source="[S6]"))
    L("e5", ST("And then, the strangest part.", A, v=35))
    L("e6", IL("e6_coin_pile_spotlight", "in", kicker="WORTH ~$1.5B THAT DAY", source="[S4]"), P(G.btc_pile, source="[S4]"),
        ST("Not once.", I_, v=36))
    L("e7", IL("e7_row_of_safes_cameras", "in", statement="Nineteen addresses. The whole world watching."))
    L("e7b", ST("If they move, everyone will see.", G_, v=37))
    L("e8", IL("e8_closed_teller_window", "in", statement="No cash-out confirmed."), ST("Not yet.", A, v=38))
    L("e9", IL("e9_road_into_fog", "in", kicker="CHAINALYSIS", source="[S7]"), ST("Into 2027.", I_, v=39))
    L("e9b", P(E.explainer_v, v=1, name="STOLEN STABLECOINS", lines=[(0.3, "2025: more than a day before moving"), (1.3, "2026: 29 minutes on average")],
                source="[S7]"), ST("Faster every year.", R_, v=40))
    L("e10", P(G.year_bars, source="[S7]"), IL("e10_world_map_control", "in"))
    L("e11", ST("North Korea, they say: about $8 billion.", R_, v=41))
    L("e12", P(G.recovery_line, source="[S1] [S9]"), IL("e12_open_door_daylight", "in"))
    L("e13", IL("e13_company_safe_open", "in", statement="Paid from Binance's own reserves."))
    L("c6", P(E.status_board, title="STATUS AS OF 30 DECEMBER 2026",
              rows=[("FROZEN OR INTERCEPTED", "$2.85B"), ("18,270 BTC", "Unmoved"), ("CASH-OUT", "None confirmed")],
              source="[S1] [S4]"))

    # ---------------- ENDING ----------------
    L("f1", IL("f1_empty_vault_dust", "in", statement="So where did the $6.3 billion go?"))
    L("f2", P(G.where_now, source="[S1] [S4] [S6]"))
    L("f3", ST("A pile of bitcoin, waiting.", A, v=42))
    L("f4", IL("f4_maze_from_above", "in", statement="Thousands of wallets. A few bridges."), ST("A mixer that never asks whose money it is.", I_, v=45))
    L("f4b", ST("No blockchain was broken.", I_, v=43), IL("f5_kitchen_laptop_offer", "in", statement="Just one person's trust."))
    L("f5", P(G.laptop_finale, line="It began with a job interview.", source="[S1]"))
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
