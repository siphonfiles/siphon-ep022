"""Ep. 022 mix: Thomas's lines in beat order, cards as short silences with a soft hit, sparse music.

usage: python3 sound/ep022/ep022_mix.py <voice_dir> <out.wav>
<voice_dir> holds <id>.wav for every vo beat (fix takes override by being copied in last).
Writes graphics/doc/ep022_full.timeline.json: beats [{id, kind, start, end, text}], "total".
Music only in a few places (owner rule: not under the whole video), ducked under the voice.
"""
import json
import os
import sys

import numpy as np
import soundfile as sf
from scipy.signal import resample_poly

HERE = os.path.dirname(os.path.abspath(__file__))
SOUND = os.path.dirname(HERE)
ROOT = os.path.dirname(SOUND)
sys.path.insert(0, SOUND)
from sting_design import SR, lowpass  # noqa: E402
import heist_tracks as HT  # noqa: E402
import heist_design as HD  # noqa: E402


def _heist(seconds=30):
    bars = int(seconds / HD.BAR) + 2
    y = HD.build(bars)
    n = int(seconds * HD.SR)
    y = y[:n]
    f = int(5.0 * HD.SR)
    y[-f:] *= np.linspace(1, 0, f)
    return y


HT.heist = _heist

GAP_VO = 0.36
GAP_CARD = 0.35
LEAD_IN = 0.6
TAIL = 3.0
# (track, first beat id, last beat id) — music only here
MUSIC = [("heist", "t1", "t8"), ("vault_run", "e1", "e10b"), ("memory_piano", "f1", None)]
MUSIC_DB = -21.0
DUCK_DB = -9.0


def load(path):
    x, sr = sf.read(path, always_2d=True)
    x = x.mean(axis=1)
    if sr != SR:
        g = np.gcd(sr, SR)
        x = resample_poly(x, SR // g, sr // g)
    a = np.abs(x)
    thr = max(1e-4, a.max() * 0.02)
    idx = np.where(a > thr)[0]
    if len(idx):
        x = x[max(0, idx[0] - int(0.03 * SR)):min(len(x), idx[-1] + int(0.12 * SR))]
    v = x[np.abs(x) > thr]
    rms = np.sqrt(np.mean(v ** 2)) if len(v) else 1e-3
    x = x * (0.1 / max(rms, 1e-4))
    f = int(0.01 * SR)
    x[:f] *= np.linspace(0, 1, f)
    x[-f:] *= np.linspace(1, 0, f)
    return x


def soft_hit(dur=1.6):
    t = np.arange(int(dur * SR)) / SR
    sub = np.sin(2 * np.pi * (55 - 15 * t / dur) * t) * np.exp(-t * 2.2)
    return lowpass(sub, 200) * 0.25


def main():
    vdir, out = sys.argv[1], sys.argv[2]
    beats = json.load(open(os.path.join(ROOT, "sound/ep022/ep022_beats.json")))
    pieces, tl, t = [], [], LEAD_IN
    voice_spans = []
    for b in beats:
        if b["kind"] == "vo":
            x = load(os.path.join(vdir, b["id"] + ".wav"))
            pieces.append((t, x))
            d = len(x) / SR
            tl.append(dict(id=b["id"], kind="vo", start=round(t, 3), end=round(t + d, 3), text=b["text"]))
            voice_spans.append((t, t + d))
            t += d + GAP_VO
        else:
            t += GAP_CARD - GAP_VO if tl and tl[-1]["kind"] == "vo" else 0
            pieces.append((t, soft_hit()))
            tl.append(dict(id=b["id"], kind="card", start=round(t, 3), end=round(t + b["dur"], 3), text=b["text"]))
            t += b["dur"] + GAP_CARD
    total = t + TAIL
    n = int(total * SR)
    voice = np.zeros(n)
    for s, x in pieces:
        i = int(s * SR)
        voice[i:i + len(x)] += x[: max(0, n - i)]
    # music bed
    music = np.zeros(n)
    st = {b["id"]: b["start"] for b in tl}
    order = [b["id"] for b in tl]
    for name, a, z in MUSIC:
        s0 = st[a] - 0.4
        s1 = (tl[order.index(z)]["end"] + 0.8) if z else total
        dur = s1 - s0
        y = getattr(HT, name)(seconds=max(4.0, dur + 5.0))
        if y.ndim > 1:
            y = y.mean(axis=1)
        y = y[: int(dur * SR)]
        y = y / (np.sqrt(np.mean(y ** 2)) + 1e-9) * 0.1 * 10 ** (MUSIC_DB / 20)
        f_in, f_out = int(1.5 * SR), int(4.0 * SR)
        y[:f_in] *= np.linspace(0, 1, f_in)
        y[-min(f_out, len(y)):] *= np.linspace(1, 0, min(f_out, len(y)))
        i = int(s0 * SR)
        music[i:i + len(y)] += y[: max(0, n - i)]
    # ducking under the voice (smooth)
    g = np.ones(n)
    for a, b in voice_spans:
        g[int(a * SR):int(b * SR)] = 10 ** (DUCK_DB / 20)
    k = int(0.25 * SR)
    g = np.convolve(g, np.ones(k) / k, mode="same")
    mix = voice + music * g
    mix = mix / max(1e-6, np.abs(mix).max()) * 0.89
    sf.write(out, np.stack([mix, mix], axis=1), SR)
    os.makedirs(os.path.join(ROOT, "graphics/doc"), exist_ok=True)
    json.dump(dict(beats=tl, total=round(total, 3)), open(os.path.join(ROOT, "graphics/doc/ep022_full.timeline.json"), "w"),
              indent=1)
    print(f"total {total:.1f}s  ({int(total // 60)}:{total % 60:04.1f})")


if __name__ == "__main__":
    main()
