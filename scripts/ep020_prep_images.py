"""Ep. 020: accepted Z-Image stills (siphon-ep013 renders branch, runs 18-19) -> illustrations/ep020/img/<id>.jpg
+ <id>_depth.png (8-bit 1024x576, blurred) + lights.json.
CPU fixes: a face on a TV / card / monitor and invented lettering blurred. Usage: python scripts/ep020_prep_images.py <renders_illustrations_dir>"""
import os, sys, json, math
import numpy as np, cv2

R = sys.argv[1]
OUT = "illustrations/ep020/img"; os.makedirs(OUT, exist_ok=True)
RUNS = ["run-18", "run-19"]           # later runs replace earlier ones (fixes)
REJECT = set(json.load(open("illustrations/ep020/rejected.json")))
BLUR = {"e10_wanted_board": [(500, 150, 800, 250), (1270, 150, 1560, 260), (1300, 470, 1560, 560)],
        "h13_calendar_2039": [(230, 100, 1560, 175), (860, 200, 1000, 280)],
        "k6_two_nameplates": [(190, 680, 930, 900), (1110, 680, 1860, 900), (190, 860, 930, 1010), (1110, 860, 1860, 1010), (300, 700, 830, 880), (300, 700, 830, 880), (1200, 700, 1780, 880)],
        "d8_clapperboard": [(320, 200, 880, 620), (430, 620, 1000, 900), (480, 660, 960, 880)]}
OUTSIDE = {"a2_power_plant_site", "b2_oil_derrick", "b3_swiss_bank", "b9_la_hills_night", "d10b_singapore_towers",
           "d2_beverly_mansion", "d2c_london_townhouse", "e11_harbour_city_fog", "e3_courthouse_ny", "f6_street_morning",
           "h3_palace_justice", "k11_official_car", "k2_bank_tower", "k5_desert_tower", "t1_superyacht_night",
           "t1b_yacht_pool_deck", "t2_yacht_helipad", "t3_bali_harbour", "t5_kl_skyline_night", "d9_yacht_stern",
           "f5b_superyacht_dawn"}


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
json.dump(lights, open("illustrations/ep020/lights.json", "w"), indent=1)
print(len(src), "images,", len(lights), "lights")
