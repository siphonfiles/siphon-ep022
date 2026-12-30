"""English captions (SRT) for ep. 019 (OneCoin): one cue per sentence (long sentences split
at a comma), timed by character share inside each spoken line.
Usage: python3 scripts/make_captions_ep019.py -> episodes/publish/019-captions-en.srt"""
import json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep019_full.timeline.json")))
MAXC = 80

SHOW = [("more than four billion dollars", "more than $4 billion"), ("about forty million", "about $40 million"),
        ("Roughly one dollar in every hundred", "Roughly $1 in every $100"),
        ("more than four billion dollars", "more than $4 billion"),
        ("nearly three billion", "nearly $3 billion"), ("about three hundred million dollars", "about $300 million"),
        ("eighteen people", "18 people"), ("the twelfth of October", "12 October"), ("on the twenty-fifth", "on the 25th"),
        ("about four hundred million dollars", "about $400 million"), ("more than fifty million dollars", "more than $50 million"),
        ("fifty-seven-foot", "57-foot"), ("about three hundred million dollars", "about $300 million"),
        ("a hundred and ten million dollars", "$110 million"), ("about a billion dollars", "about $1 billion"),
        ("twenty years", "20 years"), ("forfeit three hundred million dollars", "forfeit $300 million"),
        ("seventeen", "17"), ("About forty million dollars", "About $40 million"),
        ("About ten million euros", "About €10 million"), ("Fifty million, give or take. Against four billion.", "$50 million, give or take. Against $4 billion."),
        ("the eleventh woman", "the 11th woman"), ("five million dollars", "$5 million"),
        ("More than four billion dollars in", "More than $4 billion in"), ("Roughly a billion traced", "Roughly $1 billion traced"),
        ("About fifty million on its way", "About $50 million on its way"), ("more than nine years", "more than 9 years"),
        ("Ten years", "10 years"), ("Five years", "5 years"), ("Four.", "4."), ("ten years", "10 years")]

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

with open(os.path.join(ROOT, "episodes/publish/019-captions-en.srt"), "w") as f:
    for i, (a, e, c) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(e)}\n{c}\n\n")
print(len(cues), "cues")
