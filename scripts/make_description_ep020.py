"""Description for ep. 020 with chapter times read from the timeline. -> episodes/publish/020-description.txt"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep020_full.timeline.json")))
st = {b["id"]: b["start"] for b in tl["beats"]}


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


CH = [(0, "The superyacht"), (st["c1"], "The fund"), (st["c2"], "The first door"),
      (st["c3"], "The fake name"), (st["c4"], "The shopping list"), (st["c5"], "The bankers"),
      (st["c6"], "Who pays"), (st["c7a"], "Status as of 30 December 2026")]
intro = ("More than $4.5 billion was taken from 1MDB, a Malaysian state fund, between 2009 and 2015, according to the US Justice Department. "
         "We follow the money through three doors: the Good Star account, a company with a copied name, and the personal bank account of "
         "\"Malaysian Official 1\". Then the shopping list: a superyacht, mansions, Van Gogh and Monet, diamonds, a Hollywood film. "
         "Then the bankers, the verdicts, and the bill that Malaysian taxpayers keep paying until 2039.")
src = """Sources
[S1] US Department of Justice: civil forfeiture complaints (Central District of California, July 2016 onward), the Good Star, Aabar-BVI and Tanore phases
[S2] US Department of Justice / USAO Central District of California: more than $4.5 billion misappropriated, 2009-2015; $6.5 billion raised in bonds (prosecutors, as reported by AP / NBC News)
[S3] US Department of Justice: assets traced to 1MDB funds (real estate, "The Wolf of Wall Street" rights, artwork, jewellery)
[S4] US Department of Justice: settlement with Jho Low and his family for more than $700 million in assets (30 October 2019)
[S5] Reuters / AP / Bernama: Equanimity seized (2018) and sold to Genting Malaysia for $126 million (3 April 2019)
[S6] US Department of Justice; Banking Dive; Axios: Goldman Sachs resolution of more than $2.9 billion (October 2020); Malaysia settlement
[S7] US Department of Justice, EDNY: Roger Ng convicted (April 2022), sentenced to 10 years (March 2023); Reuters / NBC News: Tim Leissner sentenced to 2 years (May 2025)
[S8] Bernama, AP, Reuters, Al Jazeera: Najib Razak convicted on 26 December 2025, 15 years and RM 11.4 billion fine; appeal pending
[S9] Bernama: High Court judgment, 26 December 2025, on Jho Low's role
[S10] Malaysian Ministry of Finance, written parliamentary replies (September-October 2026), via Bernama, The Star, NST
[S11] Bernama / The Star: Court of Appeal, 19 October 2026, fresh hearing on the US$3.78 billion default judgment
[S12] The Star / The Vibes (25-26 November 2025): High Court order of about US$2.8 billion
[S13] US Department of Justice, EDNY 18-CR-538; NST / The Vibes (9 July 2026): Jho Low's status
[S14] US Department of Justice (13 June 2024): about $1.4 billion returned or helped return to Malaysia"""
tail = """All images are illustrations; no real faces are shown. Jho Low has been charged in the United States and Malaysia, has never been tried, denies wrongdoing and is presumed innocent. Najib Razak's appeal is pending. Civil forfeiture complaints are allegations until a court rules.
Figures are as of the date this video was made (30 December 2026). This video is not financial advice. AI tools helped create this video.

#1mdb #jholow #truecrime"""
with open(os.path.join(ROOT, "episodes/publish/020-description.txt"), "w") as f:
    f.write(intro + "\n\nChapters\n" + "\n".join(f"{mmss(t)} {n}" for t, n in CH) + "\n\n" + src + "\n\n" + tail + "\n")
print(open(os.path.join(ROOT, "episodes/publish/020-description.txt")).read()[:600])
