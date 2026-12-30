"""Description for ep. 021 with chapter times read from the timeline. -> episodes/publish/021-description.txt"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep021_full.timeline.json")))
st = {b["id"]: b["start"] for b in tl["beats"]}


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


CH = [(0, "The false alarm"), (st["c1"], "The coins"), (st["c2"], "The man who left"),
      (st["c3"], "The names"), (st["c4"], "The court"), (st["c5"], "The code"),
      (st["c6"], "The last move"), (st["c7a"], "Status as of 30 December 2026")]
intro = ("About 1.1 million bitcoin, linked to Satoshi Nakamoto by a pattern in Bitcoin's oldest blocks, have not moved since 2010. "
         "At late-December 2026 prices that is around $50 billion, in plain sight on the blockchain. "
         "On 5 December a false alarm made the whole market hold its breath. We look at who has been named as Satoshi (and denied it), "
         "the man a London court ruled was not Satoshi, the New York lawsuit that tried to claim the coins as lost property, "
         "and the quantum-computing debate over whether they should one day be frozen. Nobody in this video is identified as Satoshi.")
src = """Sources
[S1] Arkham Intelligence on X, 5 December 2026 (reported by Crypto Briefing, ForkLog, BitcoinWorld): 50 BTC from block 30,178 moved, the Satoshi label removed, attributed to an early miner; more than 130 early 50-BTC rewards moved since 3 December (Arkham; mononaut)
[S2] Bitcoin.com News: Google Trends 90-day peak for "Satoshi Nakamoto", 5 December 2026; BitcoinTalk: Satoshi's last public post, 12 December 2010 (version 0.3.19)
[S3] Mike Hearn's email archive (via Cointelegraph): Satoshi's last known email, April 2011
[S4] Sergio Demian Lerner (2013): the "Patoshi" pattern; current estimate of about 1.1 million BTC (BIT Knowledge Hub, December 2026); value at late-December 2026 prices (Benzinga, 21 December 2026)
[S5] CryptoSlate (21 December 2026); Hal Finney (2013): block 170, the first Bitcoin transaction, January 2009
[S6] Adam Back on X, 20-21 December 2026 (via Cointribune, Cryptoticker); Benzinga interview (21 December 2026); The New York Times, April 2026; Back's denials
[S7] Galaxy Research: "Noah Doe" et al., New York County Supreme Court, Index No. 153119/2026 (39,069 addresses, about 3.7 million BTC); stay of 5 June 2026; 44 addresses dropped in July 2026
[S8] Changpeng Zhao on the Galaxy Brains podcast, 18 June 2026 (via BeInCrypto, Bitcoinist)
[S9] Bitcoin BIPs repository: BIP-360 and BIP-361 (drafts); joint statement by nine Bitcoin developers on Delving Bitcoin, 3 December 2026
[S10] High Court of England and Wales, COPA v Wright: judgment of Mr Justice Mellor (March and May 2024); contempt ruling, 19 December 2024 ([2024] EWHC 3315 (Ch))
[S11] Newsweek, March 2014: Dorian Nakamoto; his denial
[S12] The New York Times (2015, Nick Szabo); HBO "Money Electric" (October 2024, Peter Todd); reporting on Hal Finney and Len Sassaman; December 2026 coverage of the viral post about David Schwartz and his denial
[S13] Coinpaprika (March 2026): share of bitcoin with exposed public keys; BeInCrypto: Google Quantum AI research, March 2026"""
tail = """All images in the video are illustrations; no real faces are shown in the video. Nobody in this video is identified as Satoshi Nakamoto: every living person named has denied it, and Hal Finney and Len Sassaman died before the theories about them appeared. The New York lawsuit is unresolved; filings are allegations until a court rules.
Thumbnail photo of Changpeng Zhao: Web Summit, CC BY 2.0, via Wikimedia Commons (File:2022 - Press Conferences BE6 1620 (52472404534).jpg), mirrored, cropped, darkened and with text added. He floated the freeze idea discussed in the video and said it was not his decision.
Figures are as of the date this video was made (30 December 2026). This video is not financial advice. AI tools helped create this video.

#bitcoin #satoshinakamoto #crypto"""
with open(os.path.join(ROOT, "episodes/publish/021-description.txt"), "w") as f:
    f.write(intro + "\n\nChapters\n" + "\n".join(f"{mmss(t)} {n}" for t, n in CH) + "\n\n" + src + "\n\n" + tail + "\n")
print(open(os.path.join(ROOT, "episodes/publish/021-description.txt")).read()[:900])
