"""Ep. 021: accepted Z-Image stills (siphon-ep013 renders branch, runs 18-19) -> illustrations/ep021/img/<id>.jpg
+ <id>_depth.png (8-bit 1024x576, blurred) + lights.json.
CPU fixes: a face on a TV / card / monitor and invented lettering blurred. Usage: python scripts/ep021_prep_images.py <renders_illustrations_dir>"""
import os, sys, json, math
import numpy as np, cv2

R = sys.argv[1]
OUT = "illustrations/ep021/img"; os.makedirs(OUT, exist_ok=True)
RUNS = ["run-21", "run-22"]           # later runs replace earlier ones (fixes)
REJECT = set(json.load(open("illustrations/ep021/rejected.json")))
BLUR = {"k6_phone_viral": [(180, 480, 1400, 1000)],
        "k5_newspaper_stack": [(220, 440, 1440, 700), (600, 620, 1500, 860)]}
OUTSIDE = {"a10_mansion_dark", "d2_ny_courthouse", "e1_storm_horizon", "e5_key_in_open", "e12_many_hands_lights",
           "f5_empty_bench_park", "h11_fork_road", "k7_court_london_exterior", "k2b_newsstand_blank"}


RECT_BLUR = {"h8_calendar_2027": [(1160, 350, 1725, 1010), (1160, 235, 1280, 285)]}  # wrong dates: applied by hand, sigma 24, feathered rectangle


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
json.dump(lights, open("illustrations/ep021/lights.json", "w"), indent=1)
print(len(src), "images,", len(lights), "lights")
