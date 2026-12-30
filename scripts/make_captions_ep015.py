"""English captions (SRT) for ep. 015 (Binance hack): one cue per sentence (long sentences split
at a comma), timed by character share inside each spoken line.
Usage: python3 scripts/make_captions_ep015.py -> episodes/publish/015-captions-en.srt"""
import json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep015_full.timeline.json")))
MAXC = 80

SHOW = [("At five past eight in the evening, on the twenty-ninth of October, 2026,", "At 20:05 on 29 October 2026,"),
        ("two hundred and thirty-three million XRP", "233 million XRP"), ("about six point three billion dollars", "about $6.3 billion"),
        ("six point three billion", "$6.3 billion"), ("More than four times", "More than 4 times"),
        ("six billion dollars", "$6 billion"), ("the twentieth of October", "20 October"), ("fifty-seven attacks", "57 attacks"),
        ("Nine days later", "Nine days later"), ("the twenty-ninth", "29 October"),
        ("eighteen thousand two hundred and seventy bitcoin", "18,270 bitcoin"), ("fifty transactions", "50 transactions"),
        ("Two thousand nine hundred and sixty-two ether", "2,962 ether"), ("four minutes to midnight", "23:56"),
        ("ten past midnight", "00:10"), ("thirty-seven minutes", "37 minutes"), ("more than one and a half billion", "more than $1.5 billion"), ("More than one and a half billion", "More than $1.5 billion"), ("About seven thousand seven hundred", "About 7,700"), ("About eight hundred and sixty million dollars", "About $860 million"), ("About eight hundred and thirty million dollars", "About $830 million"),
        ("all eight hundred and twenty-three million of its USDC", "all $823 million of its USDC"),
        ("about seven hundred and eighty-six million dollars of stablecoins", "about $786 million of stablecoins"),
        ("two point eight five billion dollars", "$2.85 billion"), ("ninety-eight per cent", "98%"),
        ("more than six hundred wallet addresses", "more than 600 wallet addresses"),
        ("about seven thousand seven hundred", "about 7,700"), ("every three seconds", "every 3 seconds"),
        ("Six of them, in two and a half hours", "Six of them, in 2.5 hours"), ("nearly seven million dollars", "nearly $7 million"),
        ("the seventeenth of November", "17 November"), ("almost half a million ether", "almost 500,000 ether"),
        ("about eight hundred and sixty million dollars", "about $860 million"), ("batches of twelve thousand", "batches of 12,000"),
        ("at least fourteen thousand three hundred bitcoin", "at least 14,300 bitcoin"),
        ("about eight hundred and thirty million dollars", "about $830 million"),
        ("more than twenty-seven thousand wallets, on sixteen blockchains, and about ninety thousand transactions", "more than 27,000 wallets, on 16 blockchains, and about 90,000 transactions"),
        ("about nine times", "about 9 times"), ("about sixteen million dollars", "about $16 million"),
        ("seventeen thousand ether", "17,000 ether"), ("Then twelve thousand. Then twenty-six thousand.", "Then 12,000. Then 26,000."),
        ("Thirty-eight million dollars in twenty-four hours", "$38 million in 24 hours"),
        ("the fifteenth of December", "15 December"), ("more than a hundred and fifty thousand ether", "more than 150,000 ether"),
        ("around one and a half billion dollars", "around $1.5 billion"), ("nineteen addresses", "19 addresses"),
        ("twenty-nine minutes", "29 minutes"), ("more than ten billion dollars", "more than $10 billion"),
        ("roughly eight billion", "roughly $8 billion"), ("the twenty-sixth of November", "26 November")]

def chunks(text):
    for a, b in SHOW:
        text = text.replace(a, b)
    text = text.replace("J.P. ", "J.P.\u00a0")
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

with open(os.path.join(ROOT, "episodes/publish/015-captions-en.srt"), "w") as f:
    for i, (a, e, c) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(e)}\n{c}\n\n")
print(len(cues), "cues")
