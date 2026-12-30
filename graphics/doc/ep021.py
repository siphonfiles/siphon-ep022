"""Episode 021 (documentary): "Satoshi's $50 billion: why nobody can touch it". Thomas is the narrating voice only.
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
import scenes_ep021 as G  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep021", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
MAX_SHOT = 5.0

OUTSIDE = {"a10_mansion_dark", "d2_ny_courthouse", "e1_storm_horizon", "e5_key_in_open", "e12_many_hands_lights", "f5_empty_bench_park", "h11_fork_road", "k7_court_london_exterior", "k2b_newsstand_blank", "h1_sunrise_city"}
FOG = {}
_D = os.path.join(ROOT, "illustrations", "ep021")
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
    L("t1", IL("t1_phone_alert_breakfast", "in", kicker="5 DECEMBER 2026 · MORNING IN EUROPE", source="[S1]"),
        ST("\u201cSatoshi's coins are moving.\u201d", R_, v=0))
    L("t2", IL("t2_old_coin_dust", "in", kicker="50 BTC · MINED DECEMBER 2009", source="[S1]"), P(G.alert_card, source="[S1]"))
    L("t3", IL("t3_tracking_screens", "in", kicker="A BLOCKCHAIN TRACKING FIRM", source="[S1]"),
        ST("Labelled as Satoshi Nakamoto's.", I_, v=1))
    L("t4", P(G.label_flip, source="[S1]"), IL("t4_label_peeled", "in", statement="Not Satoshi."))
    L("t5", IL("t5_trading_floor_night", "in", statement="A false alarm."), ST("The whole market held its breath.", G_, v=2))
    L("t6", IL("t6_vault_gold_coins", "in", kicker="\u2248 1.1 MILLION BTC", source="[S4]"),
        P(E.big_number_v, v=0, value=50, prefix="\u2248 $", suffix=" BILLION", decimals=0,
          caption="AT LATE-DECEMBER 2026 PRICES", source="[S4]"))
    L("t7", IL("t7_glass_vault", "in", statement="Visible to anyone."), ST("Out of reach of everyone.", A, v=3))
    L("t8", IL("t8_long_corridor_door", "in", statement="The money that never moved."), ST("And everyone trying to get to it.", G_, v=0))
    L("c0", P(G.title_ep))

    # ---------------- 1 · THE COINS ----------------
    C("c1", 1, "THE COINS")
    L("a1", IL("a1_old_computer_2009", "in", kicker="JANUARY 2009 · THE FIRST BITCOIN COMPUTER", source="[S5]"),
        ST("Someone using the name Satoshi Nakamoto.", G_, v=1))
    L("a2", P(G.block_rewards, source="[S4]"), IL("a2_server_led_blink", "in", statement="Fifty new coins at a time."))
    L("a3", IL("a3_coins_falling_chute", "in", statement="Block after block. Day after day."), ST("One machine, most of the rewards.", A, v=2))
    L("a4", IL("a4_printout_pattern", "in", kicker="2013 · A PATTERN IN THE EARLY BLOCKS", source="[S4]"), P(G.patoshi_chart, source="[S4]"))
    L("a5", IL("a5_fingerprint_glass", "in", statement="A fingerprint."), ST("\u2248 1.1 million coins.", A, v=3))
    L("a6", IL("a6_magnifier_ledger", "in", statement="Nobody can prove they belong to Satoshi."),
        ST("Almost everyone who studies them believes they do.", G_, v=0))
    L("a7", IL("a7_two_desks_wire", "in", statement="Only one transfer from that era is famous."), P(G.finney_tx, source="[S5]"))
    L("a8", IL("a8_envelope_ten", "in", statement="A test."))
    L("a9", IL("a9_pile_untouched", "in", statement="After that, the pile just sat there."), ST("Around fifty billion dollars today.", A, v=1))
    L("a10", IL("a10_mansion_dark", "in", statement="Among the richest people on Earth."), ST("Without a single coin ever being spent.", R_, v=2))

    # ---------------- 2 · THE MAN WHO LEFT ----------------
    C("c2", 2, "THE MAN WHO LEFT")
    L("b1", IL("b1_forum_screen", "in", kicker="12 DECEMBER 2010 · THE LAST FORUM POST", source="[S2]"), P(G.last_words, source="[S2] [S3]"))
    L("b2", IL("b2_floppy_disk", "in", statement="A note about a new version. Nothing about leaving."))
    L("b3", IL("b3_email_inbox", "in", kicker="APRIL 2011 · AN EMAIL TO MIKE HEARN", source="[S3]"), ST("A few months later.", G_, v=3))
    L("b4", ST("\u201cI've moved on to other things.\u201d", I_, v=1), IL("b4_empty_chair_desk", "in", kicker="\u201cIT'S IN GOOD HANDS WITH GAVIN AND EVERYONE.\u201d", source="[S3]"))
    L("b5", IL("b5_dust_keyboard", "in", statement="Then, silence. More than fifteen years."))
    L("b6", IL("b6_blank_frame", "in", statement="No interviews. No photographs."), ST("No signed message. Not one coin moved.", R_, v=2))
    L("b7", P(G.three_options), IL("b7_three_keys", "in", statement="Or both are still out there."))
    L("b8", IL("b8_fog_window", "in", statement="Nobody knows which."), ST("That is what makes the fortune so strange.", G_, v=3))

    # ---------------- 3 · THE NAMES ----------------
    C("c3", 3, "THE NAMES")
    L("k1", IL("k1b_lineup_wall_empty", "in", statement="If you can't find the owner, people name one."))
    L("k2", IL("k2b_newsstand_blank", "in", kicker="2014 · NEWSWEEK · DORIAN NAKAMOTO", source="[S11]"), ST("He said he had nothing to do with it.", G_, v=0))
    L("k3", IL("k3_cards_on_table", "in", statement="A long list of names."), P(G.names_board, v=0, upto=5, source="[S11] [S12]"))
    L("k4", IL("k4_two_candles", "in", statement="Two of them died before the theories appeared."), P(G.names_board, v=1, upto=7, source="[S12]"))
    L("k5", IL("k5_newspaper_stack", "in", kicker="APRIL 2026 · NEW YORK TIMES · ADAM BACK", source="[S6]"), ST("He denied it.", A, v=1))
    L("k6", IL("k6_phone_viral", "in", kicker="DECEMBER 2026 · A VIRAL POST · DAVID SCHWARTZ", source="[S12]"),
        ST("He denied it too. The post was called fake.", G_, v=2))
    L("k7", IL("k7_court_london_exterior", "in", statement="Only one man ever tried to prove it in court."))
    L("k8", IL("k8_witness_box", "in", kicker="CRAIG WRIGHT · SAID FOR YEARS HE WAS SATOSHI", source="[S10]"),
        ST("An Australian computer scientist.", G_, v=3))
    L("k9", IL("k9_judge_bench_empty", "in", kicker="2024 · HIGH COURT, LONDON", source="[S10]"), P(G.wright_ruling, v=0, source="[S10]"))
    L("k10", IL("k10_forged_documents", "in", statement="Documents forged on a grand scale."), P(G.wright_ruling, v=1, source="[S10]"))
    L("k11", IL("k11_gavel_suspended", "in", kicker="DEC 2024 · NEW LAWSUITS, SAME CLAIM", source="[S10]"), ST("A suspended prison sentence.", R_, v=0))
    L("k12", P(G.simple_test), IL("k12_signature_seal", "in", statement="Sign one message with an early key."))
    L("k13", IL("k13_empty_podium", "in", statement="No one has."), ST("Not once.", R_, v=1))

    # ---------------- 4 · THE COURT ----------------
    C("c4", 4, "THE COURT")
    L("d1", IL("d1_lost_and_found", "in", statement="Can somebody else take them?"))
    L("d2", IL("d2_ny_courthouse", "in", kicker="2026 · A NEW YORK COURTROOM", source="[S7]"))
    L("d3", IL("d3_court_filing_box", "in", statement="Someone tried."), P(G.lawsuit_card, source="[S7]"))
    L("d4", IL("d4_server_racks_rows", "in", kicker="INCLUDING THE COINS LINKED TO SATOSHI · GALAXY RESEARCH", source="[S7]"),
        P(E.big_number_v, v=1, value=3.7, prefix="\u2248 ", suffix=" MILLION BTC", decimals=1,
          caption="INSIDE THE ADDRESSES THEY ASKED FOR", source="[S7]"))
    L("d5", IL("d5_wallet_on_train", "in", kicker="NEW YORK'S LAW ON LOST PROPERTY", source="[S7]"), ST("Like a wallet left on a train.", G_, v=2))
    L("d6", IL("d6_police_desk", "in", statement="Reported to the police. Nobody came forward."), ST("So now the coins should be theirs.", A, v=3))
    L("d7", IL("d7_price_tag", "in", kicker="UNDER $10 PER ADDRESS · THEIR FILING", source="[S7]"))
    L("d8", IL("d8_lawyer_briefcase", "in", kicker="IAN COHEN · UNPAID, AGAINST IT", source="[S7]"), ST("A lawyer who owns bitcoin.", G_, v=0))
    L("d9", ST("\u201cMere inactivity, no matter how long, is not abandonment.\u201d", I_, v=1), IL("d9_hourglass_dust", "in"))
    L("d10", IL("d10_paused_clock", "in", kicker="JUNE · THE CASE IS PAUSED", source="[S7]"))
    L("d11", IL("d11_lights_coming_on", "in", statement="Then the blockchain answered for itself."), ST("\u201cLost\u201d addresses started moving coins.", A, v=1))
    L("d12", IL("d12_crossed_list", "in", kicker="JULY · 44 ADDRESSES DROPPED", source="[S7]"), ST("Their owners never lost anything.", G_, v=3))
    L("d13", P(G.case_steps, upto=4, source="[S7]"), IL("d13_scales_still", "in", statement="Not one coin changed hands."))

    # ---------------- 5 · THE CODE ----------------
    C("c5", 5, "THE CODE")
    L("e1", IL("e1_storm_horizon", "in", statement="A second threat."), ST("This one doesn't need a judge.", R_, v=0))
    L("e2", IL("e2_lock_mechanism", "in", statement="Maths today's computers can't break."))
    L("e3", IL("e3b_quantum_cryostat", "in", statement="A big enough quantum computer, one day, could."))
    L("e4", IL("e4_glass_safe", "in", statement="The oldest kind of address."), P(G.exposed_key, source="[S13]"))
    L("e5", IL("e5_key_in_open", "in", statement="Nobody can break them today."), ST("The biggest prize on the blockchain, in plain view.", A, v=1))
    L("e6", IL("e6_podcast_studio", "in", kicker="JUNE 2026 · CHANGPENG ZHAO, ON A PODCAST", source="[S8]"), ST("The founder of Binance.", G_, v=2))
    L("e7", P(G.freeze_plan, source="[S8]"), IL("e7_ice_coins", "in", statement="Freeze them?"), ST("If Satoshi's coins still don't move.", I_, v=3))
    L("e8", IL("e8_crack_in_ground", "in", statement="The idea split the Bitcoin world."))
    L("e9", P(G.split_debate), IL("e9_balance_ice_fire", "in", statement="Which is worse?"))
    L("e10", IL("e10_draft_papers", "in", statement="A draft. Nothing adopted."), P(G.draft_board, v=0, source="[S9]"))
    L("e11", IL("e11_whiteboard_room", "in", kicker="3 DECEMBER · NINE BITCOIN DEVELOPERS", source="[S9]"), P(G.draft_board, v=1, source="[S9]"))
    L("e12", IL("e12_many_hands_lights", "in", statement="Up to the people who run Bitcoin."), ST("Not to them. And not to Satoshi.", A, v=0))

    # ---------------- 6 · THE LAST MOVE ----------------
    C("c6", 6, "THE LAST MOVE")
    L("h1", IL("h1_sunrise_city", "in", statement="Back to the fifth of December."))
    L("h2", IL("h2_old_safe_open", "in", statement="Not Satoshi's. But from the same era."))
    L("h3", P(G.rewards_moving, source="[S1]"), IL("h3_coins_moving_line", "in", kicker="> 130 EARLY REWARDS MOVED · SINCE 3 DECEMBER", source="[S1]"))
    L("h4", IL("h4_rusty_key_turning", "in", statement="Someone still had the keys. Seventeen years later."))
    L("h5", IL("h5_vault_door_closed", "in", statement="And people wonder about the big pile."))
    L("h6", IL("h6_laptop_night_post", "in", kicker="20 DECEMBER · ADAM BACK, ON X", source="[S6]"), P(G.back_posts, source="[S6]"))
    L("h7", IL("h7_steam_coffee", "in", statement="A day later: speculation too."))
    L("h8", IL("h8_calendar_2027", "in", kicker="2027 · \u201cA KIND OF TEST\u201d", source="[S6]"), ST("When a safer address type could arrive.", G_, v=1))
    L("h9", IL("h9_door_ajar_light", "in", statement="That may be the moment."))
    L("h10", IL("h10_hand_shadow", "in", statement="Someone still holds the keys."))
    L("h11", P(G.fork_card), IL("h11_fork_road", "in", statement="Freeze them, or leave them."))

    # ---------------- ENDING ----------------
    L("c7a", P(G.status_board, source="[S1] [S4] [S7] [S9] [S10]"))
    L("f1", IL("f1_blockchain_wall", "in", kicker="\u2248 1.1 MILLION BTC · AS OF 30 DECEMBER 2026", source="[S4]"),
        ST("Linked to Satoshi by a pattern in the oldest blocks.", G_, v=2))
    L("f2", IL("f2_timeline_dust", "in", statement="Untouched since 2010."))
    L("f3", IL("f3_two_doors", "in", statement="One claimant ruled a fraud."), ST("Everyone else named has denied it.", G_, v=3))
    L("f4", IL("f4_paused_machine", "in", statement="A lawsuit stalled. A freeze still a debate."), ST("Nothing settled.", A, v=0))
    L("f5", IL("f5_empty_bench_park", "in", statement="Not a word since 2011."))
    L("f6", IL("f6_glass_vault_final", "in", statement="Fifty billion dollars."), P(G.gold_finale, source="[S4]"))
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
