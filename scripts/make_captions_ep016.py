"""English captions (SRT) for ep. 015 (Gelsenkirchen heist): one cue per sentence (long sentences split
at a comma), timed by character share inside each spoken line.
Usage: python3 scripts/make_captions_ep016.py -> episodes/publish/016-captions-en.srt"""
import json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep016_full.timeline.json")))
MAXC = 80

SHOW = [("At six in the morning, on the Saturday after Christmas,", "At 6 a.m. on the Saturday after Christmas,"),
        ("twenty firefighters", "20 firefighters"), ("Four and a half hours later", "Four and a half hours later"),
        ("More than three thousand of them", "More than 3,000 of them"),
        ("more than a hundred and fifty million euros", "more than €150 million"),
        ("over a hundred and fifty million euros", "over €150 million"),
        ("three thousand two hundred and fifty safe deposit boxes", "3,250 safe deposit boxes"),
        ("Almost four hundred thousand euros", "Almost €400,000"), ("ten thousand three hundred euros", "€10,300"), ("pays ten thousand three hundred", "pays €10,300"),
        ("about forty centimetres wide", "about 40 cm wide"), ("ten forty-five on Saturday morning", "10:45 on Saturday morning"),
        ("two forty-four in the afternoon", "14:44"), ("two minutes to four in the morning", "3:58 a.m."),
        ("about two hundred customers", "about 200 customers"), ("ten and ninety million euros", "€10 million and €90 million"),
        ("nearly three hundred officers", "nearly 300 officers"), ("a hundred and twenty more investigators", "120 more investigators"),
        ("Audi R S 6", "Audi RS 6"), ("more than two hundred kilometres", "more than 200 kilometres"),
        ("about three hundred usable traces", "about 300 usable traces"), ("some fifty thousand recovered items", "some 50,000 recovered items"),
        ("almost a thousand boxes", "almost 1,000 boxes"), ("more than seven hundred cases", "more than 700 cases"),
        ("about forty-nine thousand euros", "about €49,000"), ("about four hundred thousand", "about €400,000"),
        ("Thirty-three cases", "33 cases"), ("up to a hundred more", "up to 100 more"),
        ("Eighty-three pages", "83 pages"), ("January nineteen ninety-eight", "January 1998"),
        ("about thirty bank staff", "about 30 bank staff"), ("More than three thousand boxes opened", "More than 3,000 boxes opened"),
        ("Three hundred traces", "300 traces"), ("Twelve, thirteen hours a day", "12, 13 hours a day")]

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

with open(os.path.join(ROOT, "episodes/publish/016-captions-en.srt"), "w") as f:
    for i, (a, e, c) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(e)}\n{c}\n\n")
print(len(cues), "cues")
