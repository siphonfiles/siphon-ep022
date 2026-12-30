"""Description for ep. 015 with chapter times read from the timeline. -> episodes/publish/015-description.txt"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep015_full.timeline.json")))
st = {b["id"]: b["start"] for b in tl["beats"]}
def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"
CH = [(0, "$6.3 billion in one night"), (st["c1"], "The job interview"), (st["c2"], "Four hours"),
      (st["c3"], "The race against the freeze"), (st["c4"], "The laundry"), (st["c5"], "What's left"),
      (st["c6"], "Status as of December 2026")]
intro = ("On 29 October 2026, about $6.3 billion in crypto left Binance's hot wallets in a single night: the largest crypto theft ever recorded. "
         "Binance says it started with a fake job interview and a coding test run on a work computer. The FBI says North Korea's TraderTraitor unit was behind it. "
         "Binance paid its customers back out of its own reserves. But the stolen money didn't vanish. We follow it hop by hop: the stablecoins frozen within minutes, "
         "the Tron fan-out to 7,700 addresses, the bridges, THORChain, Tornado Cash, the coinjoins, the December ether sales, and the 18,270 bitcoin that still haven't moved.")
src = """Sources
[S1] Binance, "29 October 2026 Binance Security Incident: Initial Findings and Response Update": binance.com/en/blog/community/3229153443759566763
[S2] FBI public alert (31 Oct 2026), "North Korea Responsible for $6 Billion+ Binance Attack" (TraderTraitor; 608 Ethereum, 19 Bitcoin and 1 Solana addresses), reported by Cointelegraph (1 Nov 2026) and Korea Times
[S3] TRM Labs investigation (29 Oct 2026): about $6.36 billion across ten blockchains, reported by Securities.io and Korea Times
[S4] Elliptic, Dr. Tom Robinson, "How North Korea is laundering the $6.4 billion stolen from Binance" (3 Nov 2026, updated 14 Dec 2026): elliptic.co/insights/how-north-korea-is-laundering-the-6-4-billion-stolen-from-binance/
[S5] Tether CEO Paolo Ardoino and Circle CEO Jeremy Allaire on X (30 Oct 2026), reported by CoinMarketCap Academy and Finance Magnates
[S6] Lookonchain on X (8-15 Dec 2026), reported by Cryptopolitan and The Coin Republic (15 Dec 2026)
[S7] Chainalysis, 2027 Crypto Crime Report, stolen funds chapter (17 Dec 2026)
[S8] Axios, "Binance halts trading after biggest-ever crypto hack" (29 Oct 2026); Yi He on X
[S9] Binance updates on withdrawals (1 Nov), covered customer assets (12 Nov) and the last hack-related restriction (26 Nov 2026), reported by CryptoSlate
[S10] Bybit hack, February 2025 (~$1.5 billion), the previous record"""
tail = """All images are illustrations; screens, wallets, balances and diagrams shown on screen are reconstructions for illustration. No real people are shown.
Attribution to North Korea is the FBI's. Figures are as of the date this video was made (30 December 2026); the stolen funds are still moving.
Nothing in this video is financial advice. AI tools helped create this video.

#binance #crypto #hack"""
with open(os.path.join(ROOT, "episodes/publish/015-description.txt"), "w") as f:
    f.write(intro + "\n\nChapters\n" + "\n".join(f"{mmss(t)} {n}" for t, n in CH) + "\n\n" + src + "\n\n" + tail + "\n")
print(open(os.path.join(ROOT, "episodes/publish/015-description.txt")).read()[:900])
