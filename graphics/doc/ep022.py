"""Episode 022 (documentary): "The $15 billion bitcoin seizure: who really has the keys?". Thomas is the narrating voice only.
Illustrations are generated stills (no real people); the chain, the court and the code are drawn in code.
Built from ep020.py. Usage:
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
import scenes_ep021 as G21  # noqa: E402
import scenes_ep022 as G  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep022", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
MAX_SHOT = 5.0

OUTSIDE = {"t1_plane_stairs_night", "t2_phnom_penh_tower", "a3_office_tower_city", "a5_london_office_tower", "a5b_mansion_gate", "a6_yacht_night", "a7_barbed_wall", "b3b_brooklyn_street", "b4_compound_gate", "b8_power_lines", "d3_mining_farm_desert", "d3b_mining_farm_mountains", "e7_note_bottle", "g3_courthouse_brooklyn", "g7_beijing_skyline", "k4_broken_trail"}
FOG = {}
_D = os.path.join(ROOT, "illustrations", "ep022")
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
        L(k, P(M.chapter, n=n, title=title, v=n, total=7))

    A, R_, I_, G_ = S.AMBER, S.RED, S.INK, S.GREY

    # ---------------- COLD OPEN ----------------
    T.append((0.0, st["t1"], blank, {}))
    L("t1", IL("t1_plane_stairs_night", "in", kicker="7 JANUARY 2026 \u00b7 BEIJING", source="[S7]"),
        ST("Chinese state television filmed every step.", G_, v=0))
    L("t2", IL("t2_phnom_penh_tower", "in", statement="One of the most powerful businessmen in Cambodia."),
        ST("An adviser. A philanthropist.", G_, v=1))
    L("t3", IL("t3_bitcoin_vault_door", "in", kicker="OCTOBER 2025 \u00b7 THE UNITED STATES", source="[S1]"),
        P(E.big_number_v, v=0, value=127271, prefix="", suffix=" BTC", decimals=0, caption="HELD BY THE U.S.", source="[S1]"))
    L("t4", IL("t4_justice_podium", "in", statement="The largest forfeiture in Justice Department history."),
        P(E.big_number_v, v=1, value=15, prefix="\u2248 $", suffix=" BILLION", decimals=0, caption="AT THE TIME OF THE ANNOUNCEMENT", source="[S1]"))
    L("t5", IL("t5_untouched_wallet_dust", "in", statement="Those coins had not moved in years."),
        ST("No bank broken into. No laptop seized.", G_, v=2))
    L("t6", IL("t6_key_in_dark", "in", statement="So who handed over the keys?"), ST("How did the U.S. end up holding them?", A, v=3))
    L("t7", IL("t7_three_doors", "in", statement="Three answers."), ST("China. The Justice Department. The man in handcuffs.", G_, v=0))
    L("t8", IL("t8_mountain_of_coins", "in", statement="The biggest pile of seized money in history."), ST("And everyone who wants it.", A, v=1))
    L("c0", P(G.title_ep))

    # ---------------- 1 · THE PRINCE ----------------
    C("c1", 1, "THE PRINCE")
    L("a1", IL("a1_passports_table", "in", kicker="CHEN ZHI \u00b7 CHARGED, NEVER TRIED", source="[S1] [S7]"),
        ST("Born in China. Rich in Cambodia. Many passports.", G_, v=2))
    L("a2", IL("a2_luxury_lobby", "in", statement="The Prince Group."), P(G.prince_card, source="[S1]"))
    L("a3", IL("a3_office_tower_city", "in", statement="One of the biggest companies in the country."), ST("Dozens of businesses. 30+ countries.", A, v=3))
    L("a4", IL("a4_charity_gala_hall", "in", statement="Charity. Awards. Ministers."), ST("The highest circles of government.", G_, v=0))
    L("a5", P(G.london_assets, source="[S6]"), IL("a5_london_office_tower", "in", kicker="THE CITY OF LONDON", source="[S6]"),
        IL("a5b_mansion_gate", "in", kicker="AVENUE ROAD \u00b7 \u00a312M", source="[S6]"))
    L("a5b", P(G.spending_list, source="[S1]"), IL("a5c_picasso_auction", "in", statement="A Picasso, through New York."),
        IL("a6_yacht_night", "in", statement="Yachts. Private jets."))
    L("a6", IL("a7_barbed_wall", "in", statement="But prosecutors say the real business was elsewhere."))
    L("a7", IL("b4_compound_gate", "in", statement="Behind high walls and barbed wire."), ST("Compounds across Cambodia.", R_, v=1))

    # ---------------- 2 · THE COMPOUNDS ----------------
    C("c2", 2, "THE COMPOUNDS")
    L("b1", IL("b1_dormitory_bunks", "in", kicker="ACCORDING TO THE INDICTMENT", source="[S1]"), ST("Trafficked. Forced to run scams.", R_, v=2))
    L("b2", P(G.pig_steps, source="[S1]"), IL("b2_phone_farm_desks", "in", statement="A stranger messages you."))
    L("b3", IL("b3_fake_chart_screen", "in", statement="An investment that only goes up."), ST("Every profit on the screen is fake.", R_, v=3))
    L("b3b", IL("b3b_brooklyn_street", "in", kicker="BROOKLYN \u00b7 250+ VICTIMS", source="[S1]"), ST("One money network in New York alone.", G_, v=1))
    L("b4", IL("b5_cash_counting", "in", statement="Violent labour camps, prosecutors allege."), ST("People who caused trouble were beaten.", R_, v=0))
    L("b5", P(E.big_number_v, v=2, value=30, prefix="> $", suffix=" MILLION / DAY", decimals=0, caption="PROSECUTORS ALLEGE \u00b7 AT ONE POINT", source="[S1]"),
        IL("b8_power_lines", "in", statement="Every single day."))
    L("b6", IL("b6_lawyer_letter", "in", kicker="THE PRINCE GROUP \u00b7 \u201cTHE CHARGES ARE FALSE\u201d", source="[S8]"), ST("Chen Zhi denies all of it.", A, v=2))
    L("b7", IL("b7_washing_machine", "in", statement="Money on that scale has to look clean."))
    L("b8", IL("d1_mining_racks", "in", statement="A machine that makes money out of electricity."), ST("Bitcoin mining.", A, v=3))

    # ---------------- 3 · THE MINE ----------------
    C("c3", 3, "THE MINE")
    L("d1", IL("d3b_mining_farm_mountains", "in", statement="Computers competing to secure the network."), ST("The winner gets brand-new coins.", A, v=0))
    L("d2", IL("d2_fresh_coin_mint", "in", statement="No history. No victim. No trail."))
    L("d3", P(G.hash_share, source="[S2]"), IL("d3_mining_farm_desert", "in", kicker="LUBIAN \u00b7 CHINA AND IRAN", source="[S2]"),
        ST("Almost 6% of all bitcoin mining.", G_, v=1))
    L("d4", P(G.wash_flow, source="[S1] [S8]"), IL("d4_pipe_money", "in", statement="Scam money in. Clean bitcoin out."))
    L("d5", IL("d5_counting_room", "in", kicker="QUOTED BY PROSECUTORS", source="[S1]"),
        ST("\u201cThe profit is considerable, because there is no cost.\u201d", I_, v=2))
    L("d6", IL("d6_coins_vault_shelves", "in", kicker="END OF 2020 \u00b7 WELL OVER 100,000 BTC", source="[S2]"))
    L("d7", IL("d7_empty_vault_shelves", "in", kicker="28 DECEMBER 2020", source="[S2]"), ST("Almost all of it disappeared.", R_, v=3))

    # ---------------- 4 · THE VANISHING ----------------
    C("c4", 4, "THE VANISHING")
    L("e1", P(G.vanish_card, source="[S2]"), IL("e1_calendar_dec28", "in", statement="About $3.5 billion at the time."))
    L("e2", IL("e2_silent_newsroom", "in", statement="No police report. No headline."))
    L("e3", IL("e3_dice_random", "in", kicker="ANALYSTS: A WEAK RANDOM NUMBER GENERATOR", source="[S2] [S3]"), P(G.weak_key, source="[S2] [S3]"))
    L("e4", IL("e4_padlock_cracked", "in", statement="Weak enough to guess."))
    L("e5", IL("e5_ledger_book", "in", statement="What LuBian did next is still on the blockchain."))
    L("e6", IL("e6_glowing_messages", "in", statement="Hundreds of tiny transactions to the thief."), P(G.op_return, source="[S3]"))
    L("e7", ST("\u201cPlease return our funds. We'll pay a reward.\u201d", A, v=1), IL("e7_note_bottle", "in"))
    L("e8", IL("e8_abandoned_mine", "in", kicker="FEBRUARY 2021 \u00b7 LUBIAN VANISHES", source="[S3]"), ST("Nobody replied.", G_, v=2))
    L("e9", IL("e9_dust_clock", "in", statement="3\u00bd years. Untouched."), ST("No coin moved. Not one.", G_, v=0))
    L("e10", IL("e10_waiting_chair", "in", statement="Most thieves cash out."), ST("These just waited.", R_, v=3))
    L("e10b", IL("g1_new_wallets", "in", statement="In no hurry at all."))

    # ---------------- 5 · WHO HAS THE KEYS ----------------
    C("c5", 5, "WHO HAS THE KEYS")
    L("g1", P(G.dormant_line, source="[S2] [S3] [S1]"), IL("g2_analytics_screens", "in", kicker="MID-2024 \u00b7 FIRST MOVE", source="[S3]"))
    L("g2", IL("g11_three_folders", "in", kicker="AUGUST 2025 \u00b7 ARKHAM", source="[S2]"),
        ST("\u201cThe biggest bitcoin hack in history.\u201d", I_, v=0))
    L("g3", IL("g3_courthouse_brooklyn", "in", kicker="14 OCTOBER 2025 \u00b7 CHARGES UNSEALED", source="[S1]"), ST("Wire fraud. Money laundering.", G_, v=1))
    L("g4", P(G.custody_card, source="[S1] [S4] [S8]"), IL("g4_evidence_safe", "in", statement="Already in American custody."))
    L("g4b", IL("g5_two_wallets_match", "in", kicker="25 ADDRESSES \u00b7 MATCHED TO LUBIAN", source="[S3] [S4]"), ST("The same wallets the analysts had been watching.", A, v=2))
    L("g5", IL("h7_still_coins_hourglass", "in", statement="The same coins. From 2020."))
    L("g6", IL("g6_closed_files", "in", statement="How? When? Not explained."), ST("The Justice Department declined to say.", R_, v=1))
    L("g7", IL("g7_beijing_skyline", "in", kicker="NOVEMBER 2025 \u00b7 CHINA'S CVERC", source="[S5]"), ST("Then Beijing told its own version.", R_, v=3))
    L("g8", IL("g8_spy_terminal", "in", statement="\u201cA state-level hacker operation.\u201d"), ST("Thieves stealing from thieves, it claimed.", R_, v=2))
    L("g9", IL("g9_two_flags_table", "in", statement="No mention of the scam compounds."), ST("The U.S. says the seizure was lawful.", G_, v=3))
    L("g10", IL("g10_shadow_hacker_room", "in", kicker="A THIRD POSSIBILITY \u00b7 ELLIPTIC", source="[S3]"), ST("An unknown hacker, first.", G_, v=0))
    L("g11", P(G.three_versions, source="[S1] [S3] [S5]"), IL("f5_keyhole_light", "in", statement="No proof made public."))

    # ---------------- 6 · THE HANDCUFFS ----------------
    C("c6", 6, "THE HANDCUFFS")
    L("h1", P(G.sanctions_card, source="[S4] [S6]"), IL("h1_sanctions_stamp", "in", statement="Washington and London, the same day."))
    L("h2", IL("h2_frozen_window", "in", kicker="19 LONDON PROPERTIES FROZEN", source="[S6]"), ST("The tower. The mansion. Seventeen flats.", G_, v=1))
    L("h2b", IL("h2b_helicopter_hangar", "in", statement="Even a helicopter."))
    L("h3", IL("h3_empty_courtroom_ny", "in", statement="Charged in New York."), ST("But not in New York.", R_, v=2))
    L("h4", P(G.route_map, source="[S7]"), IL("h4_handcuffs_table", "in", kicker="6 JANUARY 2026 \u00b7 ARRESTED IN CAMBODIA", source="[S7]"))
    L("h5", IL("h5_corridor_prison", "in", kicker="CHINA \u00b7 \u201cPROSECUTED UNDER CHINESE LAW\u201d", source="[S7]"), ST("No public verdict.", G_, v=3))
    L("h6", IL("h6_lawyer_desk_night", "in", statement="His lawyers fight for the bitcoin in America."))
    L("h7", ST("\u201cCoins that sat still since 2020.\u201d", I_, v=3), IL("h8_cash_grab_safe", "in", statement="How did the government take them?"))
    L("h8", IL("k6_reserve_vault", "in", kicker="THE PRINCE GROUP", source="[S8]"),
        ST("\u201cA giant cash grab.\u201d", R_, v=0))

    # ---------------- 7 · WHO GETS PAID ----------------
    C("c7", 7, "WHO GETS PAID")
    L("k1", IL("k1_crowd_of_chairs", "in", statement="So who gets the money?"))
    L("k2", IL("k2_claim_forms", "in", kicker="HUNDREDS OF ALLEGED VICTIMS \u00b7 THOUSANDS MORE CLAIMS", source="[S8]"), ST("Victims of Iranian terrorism filed claims too.", G_, v=0))
    L("k3", P(G.court_steps, upto=5, source="[S9] [S10] [S11]"), IL("k3_gavel_bench", "in", kicker="25 SEPTEMBER 2026 \u00b7 BROOKLYN", source="[S9]"))
    L("k4", IL("k4_broken_trail", "in", statement="Real losses. No trail into these wallets."), ST("No claim, in the eyes of the court.", R_, v=1))
    L("k5", IL("k5_side_door", "in", kicker="REMISSION \u00b7 IF THE GOVERNMENT WINS", source="[S9] [S10]"), ST("Not guaranteed.", G_, v=2))
    L("k5b", IL("k5b_scales_coins", "in", statement="It depends on the price when they're sold."), ST("And who is first in line.", A, v=1))
    L("k6", IL("f3_two_doors_dark", "in", kicker="THE STRATEGIC BITCOIN RESERVE", source="[S8] [S10]"),
        ST("Exception: money owed to identifiable victims.", A, v=3))
    L("k7", IL("k7_shrinking_pile", "in", statement="And the pile keeps changing size."))
    L("k8", P(G.value_drop, source="[S10] [S12]"), IL("k8_price_screen_red", "in", kicker="BITCOIN NEAR $50,000", source="[S12]"))
    L("k9", IL("k9_ash_coins", "in", statement="Nine billion dollars of value, gone."), ST("Without a single coin being spent.", R_, v=0))

    # ---------------- ENDING ----------------
    L("c8a", P(G.status_board, source="[S7] [S9] [S10] [S11]"))
    L("f1", IL("f1_sealed_vault", "in", kicker="127,271 BTC \u00b7 AS OF 30 DECEMBER 2026", source="[S10] [S11]"), ST("The forfeiture is not final.", G_, v=1))
    L("f2", IL("f2_empty_cell", "in", statement="Held in China. Never tried in public."), ST("His company calls the charges false.", G_, v=2))
    L("f3", ST("16 December: the court fight goes on.", A, v=3), IL("f6_blockchain_chain", "in", statement="Neither side has shown how the keys moved."))
    L("f4", IL("f4_waiting_room", "in", statement="The victims are still waiting."))
    L("f5", IL("t5_untouched_wallet_dust", "in", statement="Someone guessed a weak key in 2020."))
    L("f6", P(G.finale_msg, source="[S3]"))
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
