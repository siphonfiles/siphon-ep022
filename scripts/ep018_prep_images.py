"""Ep. 018: accepted Z-Image stills (siphon-ep013 renders branch, runs 14-15) -> illustrations/ep018/img/<id>.jpg
+ <id>_depth.png (8-bit 1024x576, blurred) + lights.json.
CPU fixes: the invented lettering on the bank sign in t4b blurred. Usage: python scripts/ep018_prep_images.py <renders_illustrations_dir>"""
import os, sys, json, math
import numpy as np, cv2

R = sys.argv[1]
OUT = "illustrations/ep018/img"; os.makedirs(OUT, exist_ok=True)
RUNS = ["run-14", "run-15"]           # later runs replace earlier ones (fixes)
REJECT = set(json.load(open("illustrations/ep018/rejected.json")))
BLUR = {"t4b_parking_clock": [(815, 435, 945, 545)], "b2b_cancelled_badge": [(780, 790, 1060, 930)], "d1_alert_printout": [(380, 830, 840, 910)]}
OUTSIDE = {"t1_bank_drivethru_dusk", "t4_car_taillights_leaving", "t4b_parking_clock", "a1_atm_wall_outside", "b1_vegas_strip_night", "k1_mexico_street_atm", "k7_lone_machine_street", "k9_parking_lot_car", "d6_second_bank_dawn", "d7_texas_gas_station", "d8_new_years_eve", "e2_courthouse_nebraska", "e5_cars_convoy_highway", "e6_credit_union_night", "e11b_maine_town_winter", "h9_street_atm_watch"}


def blur(im, box):
    x0, y0, x1, y1 = box
    b = cv2.GaussianBlur(im, (0, 0), 14)
    m = np.zeros(im.shape[:2], np.float32)
    cv2.ellipse(m, ((x0 + x1) // 2, (y0 + y1) // 2), ((x1 - x0) // 2, (y1 - y0) // 2), 0, 0, 360, 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), 8)[..., None]
    return (im * (1 - m) + b * m).astype(np.uint8)


def clock_1045(im):
    H = np.array([952.0, 527.0]); Hi = tuple(H.astype(int)); ox, oy = 500, 150
    m = np.zeros(im.shape[:2], np.uint8)
    for p, w in [((665, 252), 40), ((600, 262), 46), ((398, 414), 40), ((360, 420), 40), ((435, 362), 30)]:
        cv2.line(m, Hi, (p[0] + ox, p[1] + oy), 255, w)
    cv2.circle(m, Hi, 40, 255, -1)
    yy, xx = np.mgrid[:im.shape[0], :im.shape[1]]
    m[np.sqrt(((xx - H[0]) / 232) ** 2 + ((yy - H[1]) / 258) ** 2) > 0.83] = 0
    out = cv2.inpaint(im, m, 15, cv2.INPAINT_TELEA)
    pt = lambda th, f: (H + np.array([math.sin(math.radians(th)) * 232 * f, -math.cos(math.radians(th)) * 258 * f])).astype(int)

    def hands(img, o, col):
        o = np.array(o)
        cv2.line(img, tuple(pt(90, 0.12) + o), tuple(pt(270, 0.86) + o), col, 9, cv2.LINE_AA)        # minute: 45
        cv2.line(img, tuple(pt(142.5, 0.1) + o), tuple(pt(322.5, 0.56) + o), col, 15, cv2.LINE_AA)   # hour: 10:45
    sh = np.zeros(im.shape[:2], np.uint8); hands(sh, (14, 16), 255)
    sh = cv2.GaussianBlur(sh, (0, 0), 7).astype(float) / 255 * 0.45
    out = (out * (1 - sh[..., None])).astype(np.uint8)
    hands(out, (0, 0), (48, 46, 44))
    cv2.circle(out, Hi, 13, (40, 150, 200), -1, cv2.LINE_AA)
    return out


def lamp(im):
    b, g, r = [im[..., i].astype(int) for i in range(3)]
    m = (((b + g + r) / 3 > 200) & (r > b + 20)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    if n < 2: return None
    i = 1 + int(np.argmax(st[1:, 4])); a = st[i, 4]
    if a < 250: return None
    rad = int(np.clip(np.sqrt(a) * 1.6, 70, 220))
    return [int(cen[i][0]), int(cen[i][1]), rad, "flicker" if a > 3000 else "slow"]


src = {}
for run in RUNS:
    d = os.path.join(R, run)
    for f in sorted(os.listdir(d)):
        k = f[:-4]
        if f.endswith(".png") and k not in REJECT:
            src[k] = os.path.join(d, f)
lights = {}
for k, p in sorted(src.items()):
    im = cv2.imread(p)
    for bx in BLUR.get(k, []): im = blur(im, bx)
    cv2.imwrite(os.path.join(OUT, k + ".jpg"), im, [cv2.IMWRITE_JPEG_QUALITY, 92])
    dp = os.path.join(R, "depth", k + "_depth.png")
    if os.path.exists(dp):
        d = cv2.imread(dp, cv2.IMREAD_UNCHANGED).astype(np.float32)
        d = cv2.GaussianBlur(cv2.resize(d / d.max() * 255, (1024, 576), interpolation=cv2.INTER_AREA), (0, 0), 14)
        cv2.imwrite(os.path.join(OUT, k + "_depth.png"), np.clip(d, 0, 255).astype(np.uint8))
    else:
        print("NO DEPTH", k)
    if k not in OUTSIDE:
        L = lamp(im)
        if L: lights[k] = L
json.dump(lights, open("illustrations/ep018/lights.json", "w"), indent=1)
print(len(src), "images,", len(lights), "lights")
