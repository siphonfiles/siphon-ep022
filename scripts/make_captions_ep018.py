"""English captions (SRT) for ep. 018 (ATM jackpotting): one cue per sentence (long sentences split
at a comma), timed by character share inside each spoken line.
Usage: python3 scripts/make_captions_ep018.py -> episodes/publish/018-captions-en.srt"""
import json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep018_full.timeline.json")))
MAXC = 80

SHOW = [("a hundred and ten thousand dollars", "$110,000"), ("more than seven hundred times", "more than 700 times"),
        ("XFS", "XFS"), ("In 2010", "In 2010"), ("forty every twenty-three seconds", "40 every 23 seconds"),
        ("more than a million dollars", "more than $1 million"),
        ("one thousand nine hundred jackpotting attacks", "1,900 jackpotting attacks"),
        ("More than seven hundred of them", "More than 700 of them"),
        ("more than twenty million dollars", "more than $20 million"),
        ("roughly forty million dollars", "roughly $40 million"),
        ("about two hundred and thirty thousand dollars", "about $230,000"),
        ("more than two hundred and thirty-six thousand dollars", "more than $236,000"),
        ("ninety-three people", "93 people"), ("fifty-four", "54"), ("thirty-one more", "31 more"),
        ("more than six million dollars", "more than $6 million"),
        ("at least one point seven million more", "at least $1.7 million more"),
        ("more than a hundred thousand dollars", "more than $100,000"),
        ("from twenty years to three hundred and thirty-five", "from 20 years to 335"),
        ("Nineteen hundred attacks", "1,900 attacks"),
        ("More than twenty million dollars", "More than $20 million"), ("Ninety-three people", "93 people")]

def chunks(text):
    for a, b in SHOW:
        text = text.replace(a, b)
    text = text.replace("a.m. ", "a.m.\u00a0").replace("p.m. ", "p.m.\u00a0")
    out = []
    for s in re.split(r"(?<=[.?!])\s+", text.strip()):
        while len(s) > MAXC:
            cut = [m.end() for m in re.finditer(r",\s", s) if 20 < m.end() < len(s) - 10]
            if not cut:
                break
            k = min(cut, key=lambda c: abs(c - len(s) / 2))
            out.append(s[:k].strip()); s = s[k:].strip()
        out.append(s)
    out = [c.replace("\u00a0", ". ") for c in out if c]
    merged = []
    for c in out:
        if merged and len(merged[-1]) + 1 + len(c) <= 48:
            merged[-1] += " " + c
        else:
            merged.append(c)
    return merged

cues = []
for b in tl["beats"]:
    if b["kind"] == "vo":
        cs = chunks(b["text"]); tot = sum(len(c) for c in cs); t0 = b["start"]; span = b["end"] - b["start"]
        for c in cs:
            dt = span * len(c) / tot; cues.append((t0, t0 + dt, c)); t0 += dt

def ts(x):
    ms = int(round(x * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"

with open(os.path.join(ROOT, "episodes/publish/018-captions-en.srt"), "w") as f:
    for i, (a, e, c) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(e)}\n{c}\n\n")
print(len(cues), "cues")
