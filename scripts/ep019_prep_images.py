"""Ep. 019: accepted Z-Image stills (siphon-ep013 renders branch, runs 16-17) -> illustrations/ep019/img/<id>.jpg
+ <id>_depth.png (8-bit 1024x576, blurred) + lights.json.
CPU fixes: a face on a TV / card / monitor and invented lettering blurred. Usage: python scripts/ep019_prep_images.py <renders_illustrations_dir>"""
import os, sys, json, math
import numpy as np, cv2

R = sys.argv[1]
OUT = "illustrations/ep019/img"; os.makedirs(OUT, exist_ok=True)
RUNS = ["run-16", "run-17"]           # later runs replace earlier ones (fixes)
REJECT = set(json.load(open("illustrations/ep019/rejected.json")))
BLUR = {"a5_package_box": [(744, 680, 1284, 920), (1040, 0, 1540, 210), (380, 660, 960, 800)], "b1_living_room_meeting": [(280, 150, 720, 450)],
        "d3_bvi_office": [(1124, 540, 1352, 688)], "k6_empty_seat": [(712, 728, 1092, 860)],
        "h3_reward_envelope": [(1072, 0, 1492, 170)], "t4_sofia_departures": [(300, 100, 2048, 620)],
        "k4_boarding_pass": [(632, 680, 1272, 920)], "k1b_india_street": [(1600, 200, 2040, 360), (1480, 800, 1720, 940)],
        "b8_calendar_wait": [(900, 280, 1160, 440)]}
OUTSIDE = {"a2_sofia_office", "t4b_runway_night", "d3_bvi_office", "d8_yacht_marina", "d8b_cape_cod_house", "d9_two_glasses_balcony", "d13_london_flats", "e2_thai_island_house", "e9_estate_sign", "k1b_india_street", "k2_courthouse_ny", "h4_two_courts", "h5_ionian_yacht", "h8_crowd_street", "h9_open_sea"}


def blur(im, box):
    x0, y0, x1, y1 = box
    b = cv2.GaussianBlur(im, (0, 0), 14)
    m = np.zeros(im.shape[:2], np.float32)
    cv2.ellipse(m, ((x0 + x1) // 2, (y0 + y1) // 2), ((x1 - x0) // 2, (y1 - y0) // 2), 0, 0, 360, 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), 8)[..., None]
    return (im * (1 - m) + b * m).astype(np.uint8)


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
json.dump(lights, open("illustrations/ep019/lights.json", "w"), indent=1)
print(len(src), "images,", len(lights), "lights")
