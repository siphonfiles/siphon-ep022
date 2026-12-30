"""English captions (SRT) for ep. 021 (Satoshi): one cue per sentence (long sentences split
at a comma), timed by character share inside each spoken line.
Usage: python3 scripts/make_captions_ep022.py -> episodes/publish/022-captions-en.srt"""
import json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep022_full.timeline.json")))
MAXC = 80

SHOW = [("On the fifth of December", "On 5 December"), ("to the fifth of December", "to 5 December"),
        ("Fifty bitcoin, mined in December two thousand and nine", "50 bitcoin, mined in December 2009"),
        ("almost seventeen years", "almost 17 years"), ("Seventeen years later", "17 years later"),
        ("about one point one million bitcoin", "about 1.1 million bitcoin"), ("About one point one million bitcoin", "About 1.1 million bitcoin"),
        ("around one point one million coins", "around 1.1 million coins"),
        ("Around fifty billion dollars", "Around $50 billion"), ("around fifty billion dollars", "around $50 billion"),
        ("leaving fifty billion dollars", "leaving $50 billion"), ("Fifty billion dollars", "$50 billion"),
        ("Untouched since twenty ten", "Untouched since 2010"), ("untouched since twenty ten", "untouched since 2010"),
        ("In January two thousand and nine", "In January 2009"), ("Every ten minutes", "Every 10 minutes"),
        ("Fifty at a time", "50 at a time"), ("In twenty thirteen", "In 2013"), ("ten coins", "10 coins"),
        ("the twelfth of December, twenty ten", "12 December 2010"), ("April twenty eleven", "April 2011"),
        ("since twenty eleven", "since 2011"), ("more than fifteen years", "more than 15 years"),
        ("In twenty fourteen", "In 2014"), ("In twenty twenty-four", "In 2024"), ("twelve-month", "12-month"),
        ("for two years", "for 2 years"), ("In twenty twenty-six", "In 2026"),
        ("more than thirty-nine thousand", "more than 39,000"), ("about three point seven million coins", "about 3.7 million coins"),
        ("under ten dollars", "under $10"), ("forty-four of them", "44 of them"),
        ("six to twelve months", "6 to 12 months"), ("BIP three six one", "BIP-361"),
        ("the third of December", "3 December"), ("a hundred and thirty early fifty-coin rewards", "130 early 50-coin rewards"),
        ("the twentieth of December", "20 December"), ("twenty twenty-seven", "2027")]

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
