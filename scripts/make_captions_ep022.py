"""English captions (SRT) for ep. 022 (Chen Zhi): one cue per sentence (long sentences split
at a comma), timed by character share inside each spoken line.
Usage: python3 scripts/make_captions_ep022.py -> episodes/publish/022-captions-en.srt"""
import json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep022_full.timeline.json")))
MAXC = 80

SHOW = [("One hundred and twenty-seven thousand, two hundred and seventy-one bitcoin", "127,271 bitcoin"),
        ("One hundred and twenty-seven thousand bitcoin", "127,000 bitcoin"),
        ("About fifteen billion dollars", "About $15 billion"), ("fifteen billion dollars", "$15 billion"),
        ("Around twenty fifteen", "Around 2015"), ("more than thirty countries", "more than 30 countries"),
        ("a one hundred million pound office tower", "a £100 million office tower"), ("a twelve million pound mansion", "a £12 million mansion"),
        ("more than two hundred and fifty victims", "more than 250 victims"), ("more than thirty million dollars a day", "more than $30 million a day"),
        ("almost six percent", "almost 6%"), ("a hundred thousand bitcoin", "100,000 bitcoin"),
        ("the twenty-eighth of December", "28 December"), ("about three and a half billion dollars", "about $3.5 billion"),
        ("three and a half years", "3\u00bd years"), ("twenty twenty-four", "2024"), ("twenty twenty-five", "2025"),
        ("twenty twenty-six", "2026"), ("twenty twenty", "2020"), ("the fourteenth of October", "14 October"),
        ("twenty-five wallet addresses", "25 wallet addresses"), ("more than one hundred and forty", "more than 140"), ("More than one hundred and forty", "More than 140"),
        ("nineteen properties", "19 properties"), ("Seventeen flats", "17 flats"), ("the sixth of January", "6 January"),
        ("nine victims", "9 victims"), ("near fifty thousand", "near $50,000"), ("about six billion", "about $6 billion"),
        ("Nine billion dollars", "$9 billion"), ("almost five years", "almost 5 years")]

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

with open(os.path.join(ROOT, "episodes/publish/022-captions-en.srt"), "w") as f:
    for i, (a, e, c) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(e)}\n{c}\n\n")
print(len(cues), "cues")
