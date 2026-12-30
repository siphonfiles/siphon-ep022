"""Ep. 014: accepted Z-Image stills from the renders branch -> illustrations/ep015/img/<id>.jpg (2048x1152)
+ <id>_depth.png (8-bit 1024x576, blurred) + lights.json. CPU fixes: the face in the
video call (a3) blurred further. Usage: python scripts/ep015_prep_images.py <renders_illustrations_dir>"""
import os, sys, json, glob
import numpy as np, cv2

R = sys.argv[1]
OUT = "illustrations/ep015/img"; os.makedirs(OUT, exist_ok=True)
REJECT = set(json.load(open("illustrations/ep015/rejected.json")))
SOFT = {}
BLUR = {"a3_video_call_blur": [(740, 140, 1020, 480)]}
OUTSIDE = {"d15_two_rivers_light", "d4_bridges_light_trails", "d4b_two_shores", "d5_toll_barrier_closing", "d7_quiet_street_dawn", "d8_harbor_dawn_containers", "e9_road_into_fog", "r9_footprints_snow_night", "t5_particles_leaving_building", "t6b_snow_trail_coins", "b8_midnight_window"}


def soften(im, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    pad = max(w, h) // 2
    X0, Y0, X1, Y1 = max(0, x0 - pad), max(0, y0 - pad), min(im.shape[1], x1 + pad), min(im.shape[0], y1 + pad)
    r = im[Y0:Y1, X0:X1]
    s = cv2.resize(r, (max(1, (X1 - X0) // 12), max(1, (Y1 - Y0) // 12)), interpolation=cv2.INTER_AREA)
    s = cv2.GaussianBlur(s, (0, 0), 2.5)
    b = cv2.resize(s, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_CUBIC)
    g = cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
    b = (cv2.cvtColor(g, cv2.COLOR_GRAY2BGR) * 0.55).astype(np.uint8)   # a dark plain drape, no colours
    m = np.zeros(im.shape[:2], np.float32)
    cv2.rectangle(m, (x0, y0), (x1, y1), 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), max(w, h) / 14)[..., None]
    full = im.copy(); full[Y0:Y1, X0:X1] = b
    return (im * (1 - m) + full * m).astype(np.uint8)


def blur(im, box):
    x0, y0, x1, y1 = box
    b = cv2.GaussianBlur(im, (0, 0), 22)
    m = np.zeros(im.shape[:2], np.float32)
    cv2.ellipse(m, ((x0 + x1) // 2, (y0 + y1) // 2), ((x1 - x0) // 2, (y1 - y0) // 2), 0, 0, 360, 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]
    return (im * (1 - m) + b * m).astype(np.uint8)


def lamp(im):
    b, g, r = [im[..., i].astype(int) for i in range(3)]
    lum = (b + g + r) / 3
    m = ((lum > 200) & (r > b + 20)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    if n < 2: return None
    i = 1 + int(np.argmax(st[1:, 4])); a = st[i, 4]
    if a < 250: return None
    rad = int(np.clip(np.sqrt(a) * 1.6, 70, 220))
    return [int(cen[i][0]), int(cen[i][1]), rad, "flicker" if a > 3000 else "slow"]


SKIP = {"run-5/r1_light_banknotes", "run-5/r4_frost_on_glass", "run-6/r1_light_banknotes_v2", "run-6/r4_frost_on_glass"}
RENAME = {"r4_frost_on_glass_v2": "r4_frost_on_glass"}
src = {}
for run in sorted(glob.glob(os.path.join(R, "run-*")), key=lambda p: int(p.rsplit("-", 1)[1])):
    for f in sorted(os.listdir(run)):
        k = f[:-4]
        if f.endswith(".png") and k not in REJECT and os.path.basename(run) + "/" + k not in SKIP:
            src[RENAME.get(k, k)] = (os.path.join(run, f), k)
lights = {}
for k, (p, orig) in sorted(src.items()):
    im = cv2.imread(p)
    for bx in SOFT.get(k, []):
        im = soften(im, bx)
    for bx in BLUR.get(k, []):
        im = blur(im, bx)
    cv2.imwrite(os.path.join(OUT, k + ".jpg"), im, [cv2.IMWRITE_JPEG_QUALITY, 92])
    dp = os.path.join(R, "depth", orig + "_depth.png")
    if os.path.exists(dp):
        d = cv2.imread(dp, cv2.IMREAD_UNCHANGED).astype(np.float32)
        d = cv2.resize(d / d.max() * 255, (1024, 576), interpolation=cv2.INTER_AREA)
        d = cv2.GaussianBlur(d, (0, 0), 14)
        cv2.imwrite(os.path.join(OUT, k + "_depth.png"), np.clip(d, 0, 255).astype(np.uint8))
    else:
        print("NO DEPTH", k)
    if k not in OUTSIDE:
        L = lamp(im)
        if L: lights[k] = L
json.dump(lights, open("illustrations/ep015/lights.json", "w"), indent=1)
print(len(src), "images,", len(lights), "lights")
