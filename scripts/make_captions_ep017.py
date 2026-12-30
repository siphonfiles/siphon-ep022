"""English captions (SRT) for ep. 017 (Bank of Maharashtra cyber heist): one cue per sentence (long sentences split
at a comma), timed by character share inside each spoken line.
Usage: python3 scripts/make_captions_ep017.py -> episodes/publish/017-captions-en.srt"""
import json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep017_full.timeline.json")))
MAXC = 80

SHOW = [("On the seventeenth of December,", "On 17 December,"),
        ("Four hundred and fifty thousand rupees", "450,000 rupees (₹4.5 lakh)"),
        ("more than one thousand one hundred transfers", "more than 1,100 transfers"),
        ("Nine hundred and twenty-five million rupees", "925 million rupees (₹92.54 crore)"),
        ("About ten million dollars", "About $10 million"), ("fifty-seven different banks", "57 different banks"),
        ("since 1935", "since 1935"), ("Maha Pay", "MahaPay"),
        ("On Monday, the fourteenth of December,", "On Monday, 14 December,"),
        ("T, M, P, O, S.", "TMPOS."), ("One thousand, one hundred and thirteen of them", "1,113 of them"),
        ("About eight hundred and sixty million rupees", "About 860 million rupees (₹86.14 crore)"),
        ("Another thirty-nine million", "Another 39 million (₹3.92 crore)"), ("the B C C I", "the BCCI"),
        ("on the seventeenth", "on 17 December"), ("On the eighteenth,", "On 18 December,"),
        ("On the nineteenth,", "On 19 December,"), ("about six per cent", "about 6%"),
        ("On the twentieth,", "On 20 December,"),
        ("About eight hundred and sixty million rupees, put back by the bank", "About 860 million rupees, put back by the bank"),
        ("fifty-seven banks", "57 banks"), ("more than seventy-one thousand accounts", "more than 71,000 accounts"),
        ("Over thirty-five thousand", "Over 35,000"), ("more than a hundred million rupees", "more than 100 million rupees (₹10 crore)"),
        ("about five hundred and ten million rupees", "about 510 million rupees (₹51 crore)"),
        ("thirteen states", "13 states"), ("around four hundred and fifty million", "around 450 million"),
        ("about two hundred and ten million rupees", "about 210 million rupees (₹21 crore)"),
        ("On the fourth of December,", "On 4 December,"), ("On the nineteenth of November,", "On 19 November,"),
        ("about nine hundred and forty million rupees", "about 940 million rupees (₹94.42 crore)"),
        ("In August 2018", "In August 2018"), ("more than twenty countries", "more than 20 countries"),
        ("two hundred people", "200 people"), ("On the twenty-seventh of December,", "On 27 December,"),
        ("about thirteen million rupees", "about 13 million rupees (₹1.30 crore)"),
        ("more than sixteen people", "more than 16 people"),
        ("Nine hundred and twenty-five million rupees out", "925 million rupees out"),
        ("about four hundred and fifty thousand rupees", "about 450,000 rupees")]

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

with open(os.path.join(ROOT, "episodes/publish/017-captions-en.srt"), "w") as f:
    for i, (a, e, c) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(e)}\n{c}\n\n")
print(len(cues), "cues")
