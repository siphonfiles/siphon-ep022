"""Description for ep. 022 with chapter times read from the timeline. -> episodes/publish/022-description.txt"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep022_full.timeline.json")))
st = {b["id"]: b["start"] for b in tl["beats"]}


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


CH = [(0, "The man off the plane"), (st["c1"], "The prince"), (st["c2"], "The compounds"),
      (st["c3"], "The mine"), (st["c4"], "The vanishing"), (st["c5"], "Who has the keys"),
      (st["c6"], "The handcuffs"), (st["c7"], "Who gets paid"), (st["c8a"], "Status as of 30 December 2026")]
intro = ("In October 2025 the US Justice Department announced the largest forfeiture in its history: 127,271 bitcoin, then worth about $15 billion, "
         "linked to Chen Zhi, the chairman of Cambodia's Prince Group, who is charged in New York with running forced-labour scam compounds. "
         "The coins had sat untouched since a mysterious 2020 'hack' of the LuBian mining pool. Nobody has explained publicly how the keys changed hands: "
         "the Justice Department says the seizure was lawful, China claims a state-level hack, and one analytics firm says an unknown hacker may have taken them first. "
         "Chen Zhi is now held in China. We follow the money from the compounds to the mine, the vanishing, the seizure, and the court fight over who gets paid.")
src = """Sources
[S1] US Department of Justice, EDNY press release, 14 October 2025: indictment of Chen Zhi (25-CR-312) and civil forfeiture complaint (25-CV-5745)
[S2] Arkham Intelligence, 2 August 2025 (via The Block, CoinDesk, Cointelegraph): the LuBian mining pool and the December 2020 movement of 127,426 BTC
[S3] Elliptic, 14 October 2025: LuBian's on-chain messages, the dormant coins, the 25 addresses
[S4] TRM Labs, "Operation Prince", October 2025: 146 sanctioned targets, the dormant wallets
[S5] China's National Computer Virus Emergency Response Center (CVERC), November 2025 (via Bloomberg, Reuters, The Register)
[S6] UK Foreign, Commonwealth & Development Office, 14 October 2025 and 2026 updates; Bloomberg: the London properties
[S7] Caixin and The Block, January 2026: arrest in Cambodia and transfer to China; Caixin, SCMP and others, July 2026: charges in China
[S8] ICIJ, "Questions swirl...", 18 March 2026: the Justice Department's silence on how it obtained the coins; the Prince Group's response; victims' claims
[S9] Order of Judge Rachel P. Kovner, EDNY, 25 September 2026 (via CryptoSlate, 1 October 2026)
[S10] CryptoSlate, 10 December 2026: value of the coins, the appeal of 24 November 2026, the Strategic Bitcoin Reserve exception
[S11] EDNY order, 16 December 2026, case 25-cv-05745
[S12] Bitcoin price, 25-28 December 2026 (Cointelegraph, Fortune, Coinbase)"""
tail = """All images in the video are illustrations; no real faces are shown in the video. Chen Zhi is charged in the United States and in China and has not been convicted; the Prince Group denies the charges. China's claims about the 2020 hack are claims; no proof has been made public for any version of how the keys changed hands. The forfeiture case is not final.
Thumbnail photo of John A. Eisenberg, US Assistant Attorney General for National Security, whose division brought the forfeiture case with the Eastern District of New York and who was quoted in the announcement of 14 October 2025: official portrait, United States Department of Justice, public domain, via Wikimedia Commons, cropped, darkened and with text added. He is shown as an official involved in announcing the case; he is not accused of any wrongdoing.
Figures are as of the date this video was made (30 December 2026). This video is not financial advice. AI tools helped create this video.

#bitcoin #crypto #scam"""
with open(os.path.join(ROOT, "episodes/publish/022-description.txt"), "w") as f:
    f.write(intro + "\n\nChapters\n" + "\n".join(f"{mmss(t)} {n}" for t, n in CH) + "\n\n" + src + "\n\n" + tail + "\n")
print(open(os.path.join(ROOT, "episodes/publish/022-description.txt")).read()[:900])
