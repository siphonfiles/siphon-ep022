"""Description for ep. 017 with chapter times read from the timeline. -> episodes/publish/017-description.txt"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep017_full.timeline.json")))
st = {b["id"]: b["start"] for b in tl["beats"]}


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


CH = [(0, "One text message"), (st["c1"], "A door with two keys"), (st["c2"], "Four days"),
      (st["c3"], "The text message"), (st["c4"], "Where the money went"), (st["c5"], "The warning"),
      (st["c6"], "The hunt"), (st["c7a"], "Status as of 30 December 2026")]
intro = ("Between 14 and 17 December 2026, about ₹92.54 crore (roughly $10 million) left Bank of Maharashtra in 1,113 unauthorised transfers to accounts at 57 banks, "
         "including money from a Maharashtra rural roads fund and an account linked to the BCCI. Nobody clicked a bad link: police say the attackers got inside the bank's own systems "
         "and tampered with the maker-checker approvals and the one-time password step on its corporate payments platform. It was a customer's text alert that exposed it. "
         "Where did the money go? Mule accounts, about ₹51 crore withdrawn in cash across 13 states, some of it into crypto, about ₹21 crore frozen. "
         "Plus the warning a month earlier, and the first arrests.")
src = """Sources
[S1] Business Standard / PTI, report on the Bank of Maharashtra cyber fraud and Pune Police Commissioner Amitesh Kumar's briefing (20 December 2026); the bank's stock exchange filing (19 December 2026)
[S2] BCCI statement signed by Hon. Secretary Devajit Saikia (20 December 2026)
[S3] DQ India, report on how an SMS alert exposed the fraud, citing the bank's disclosure and the preliminary investigation reported by The Indian Express (29-30 December 2026)
[S4] Pune Police Commissioner Amitesh Kumar on the cash withdrawals (23 December 2026), as reported by NDTV Profit and others; Inc42 on the six people detained
[S5] The Indian Express on the IP addresses flagged at the 19 November 2026 meeting (23 December 2026), via Inc42 and The Quint
[S6] CERT-In advisories of 9 October and 4 November 2026 ("Crafty Falcon"), as reported by Inc42 and The420
[S7] ANI, The Statesman and Daily Pioneer on the first arrests in Pune (27 December 2026)
[S8] India Today, Deccan Chronicle and CNBC-TV18 on the further arrests and the crypto trail (28 December 2026)
[S9] Business Today on the share price (21-22 December 2026)
[S10] RBI Governor Sanjay Malhotra, monetary policy press conference (4 December 2026)
[S11] Hindustan Times on the Cosmos Bank cyber attack in Pune (15 and 17 August 2018)
[S12] Bank of Maharashtra: founded 1935, head office in Pune, nationalised 1969"""
tail = """All images are illustrations. Messages, screens, user IDs and addresses shown on screen are reconstructions for illustration; the IP addresses are masked. No real people are shown.
The investigation is ongoing and nobody has been convicted. The method described is what police and the preliminary investigation allege. Nobody has been publicly identified as the attacker, and no official source has linked the "Crafty Falcon" group to this case.
Rupee figures are converted to US dollars approximately. Figures are as of the date this video was made (30 December 2026). AI tools helped create this video.
Never let anyone use your bank account for a commission: in India, report cyber fraud at cybercrime.gov.in or on 1930.

#cybercrime #banking #india"""
with open(os.path.join(ROOT, "episodes/publish/017-description.txt"), "w") as f:
    f.write(intro + "\n\nChapters\n" + "\n".join(f"{mmss(t)} {n}" for t, n in CH) + "\n\n" + src + "\n\n" + tail + "\n")
print(open(os.path.join(ROOT, "episodes/publish/017-description.txt")).read()[:900])
