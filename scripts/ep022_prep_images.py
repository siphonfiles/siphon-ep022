"""Ep. 022: accepted Z-Image stills (siphon-ep013 renders branch, runs 24-25) -> illustrations/ep022/img/<id>.jpg
+ <id>_depth.png (8-bit 1024x576, blurred) + lights.json.
CPU fixes: a face on a TV / card / monitor and invented lettering blurred. Usage: python scripts/ep022_prep_images.py <renders_illustrations_dir>"""
import os, sys, json, math
import numpy as np, cv2

R = sys.argv[1]
OUT = "illustrations/ep022/img"; os.makedirs(OUT, exist_ok=True)
RUNS = ["run-24", "run-25"]           # later runs replace earlier ones (fixes)
REJECT = set(json.load(open("illustrations/ep022/rejected.json")))
BLUR = {"a5c_picasso_auction": [(880, 360, 1080, 540)],     # the small figure at the podium
        "e7_note_bottle": [(480, 640, 960, 900)],           # invented label lettering
        "e1_calendar_dec28": [(420, 230, 1220, 900)],         # invented calendar dates
        "k6_reserve_vault": [(200, 0, 400, 100)]}           # invented red digits
OUTSIDE = {"t1_plane_stairs_night", "t2_phnom_penh_tower", "a3_office_tower_city", "a5_london_office_tower", "a5b_mansion_gate",
           "a6_yacht_night", "a7_barbed_wall", "b3b_brooklyn_street", "b4_compound_gate", "b8_power_lines",
           "d3_mining_farm_desert", "d3b_mining_farm_mountains", "g3_courthouse_brooklyn", "g7_beijing_skyline", "k4_broken_trail"}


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
json.dump(lights, open("illustrations/ep022/lights.json", "w"), indent=1)
print(len(src), "images,", len(lights), "lights")
