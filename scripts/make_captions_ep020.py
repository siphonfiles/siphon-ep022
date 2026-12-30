"""English captions (SRT) for ep. 020 (1MDB): one cue per sentence (long sentences split
at a comma), timed by character share inside each spoken line.
Usage: python3 scripts/make_captions_ep020.py -> episodes/publish/020-captions-en.srt"""
import json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep020_full.timeline.json")))
MAXC = 80

SHOW = [("In twenty fourteen", "In 2014"), ("Ninety metres", "90 metres"),
        ("about two hundred and fifty million dollars", "about $250 million"),
        ("More than four and a half billion dollars", "More than $4.5 billion"), ("one M D B", "1MDB"), ("One M D B", "1MDB"),
        ("Until twenty thirty-nine", "Until 2039"), ("until twenty thirty-nine", "until 2039"),
        ("in two thousand and nine", "in 2009"), ("September two thousand and nine", "September 2009"),
        ("Between two thousand and nine and two thousand and eleven", "Between 2009 and 2011"),
        ("a billion dollars", "$1 billion"), ("Over four hundred million", "Over $400 million"),
        ("In twenty twelve", "In 2012"), ("about one point three seven billion dollars", "about $1.37 billion"),
        ("More than forty percent", "More than 40%"), ("in twenty thirteen", "in 2013"),
        ("six hundred and eighty-one million dollars", "$681 million"), ("Malaysian Official One", "Malaysian Official 1"),
        ("Petro Saudi", "PetroSaudi"), ("Aabar Investments P J S Limited", "Aabar Investments PJS Limited"),
        ("about six hundred million dollars", "about $600 million"), ("six and a half billion", "$6.5 billion"),
        ("more than one point six billion dollars", "more than $1.6 billion"),
        ("about seventy-three million dollars", "about $73 million"), ("Ten years", "10 years"),
        ("more than two point nine billion dollars", "more than $2.9 billion"),
        ("about a hundred and seventy-four million dollars", "about $174 million"),
        ("Two and a half billion", "$2.5 billion"), ("in twenty eighteen", "in 2018"), ("In twenty eighteen", "In 2018"),
        ("in twenty twenty", "in 2020"), ("Twelve years", "12 years"),
        ("the twenty-sixth of December twenty twenty-five", "26 December 2025"), ("all twenty-five charges", "all 25 charges"),
        ("Fifteen more years", "15 more years"), ("eleven point four billion ringgit", "RM 11.4 billion"),
        ("About two point eight billion dollars", "About $2.8 billion"), ("In twenty nineteen", "In 2019"),
        ("more than seven hundred million dollars", "more than $700 million"),
        ("about one point four billion dollars", "about $1.4 billion"),
        ("thirty-one point three billion ringgit", "RM 31.3 billion"), ("Roughly seven billion dollars", "Roughly $7 billion"),
        ("fifty-one point four billion ringgit", "RM 51.4 billion"), ("forty-two and a half", "RM 42.5 billion"),
        ("about twenty billion ringgit", "about RM 20 billion"), ("in twenty thirty-nine", "in 2039"),
        ("three point seven eight billion dollars", "$3.78 billion"),
        ("More than four and a half billion dollars out", "More than $4.5 billion out")]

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

with open(os.path.join(ROOT, "episodes/publish/020-captions-en.srt"), "w") as f:
    for i, (a, e, c) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(e)}\n{c}\n\n")
print(len(cues), "cues")
