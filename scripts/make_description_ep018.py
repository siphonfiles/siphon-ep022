"""Description for ep. 018 with chapter times read from the timeline. -> episodes/publish/018-description.txt"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep018_full.timeline.json")))
st = {b["id"]: b["start"] for b in tl["beats"]}


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


CH = [(0, "Two men, a key, an hour"), (st["c1"], "The machine in the wall"), (st["c2"], "The show in Las Vegas"),
      (st["c3"], "From a stage to the street"), (st["c4"], "Seven hundred times"), (st["c5"], "The crews"),
      (st["c6"], "Closing the door"), (st["c7a"], "Status as of 30 December 2026")]
intro = ("No card. No PIN. In Glendale, Wisconsin, two men opened a bank's cash machine with a key, drove away, and came back an hour later "
         "to collect about $110,000. The FBI calls ATM jackpotting a new way to rob a bank: 1,900 attacks in the US since 2020, more than 700 of them in 2025 alone, "
         "with over $20 million lost that year. How a cash machine is made to pay out without the bank ever being asked, how a 2010 stage demo in Las Vegas became a crime wave, "
         "who prosecutors say is behind it, and why your own account was never at risk.")
src = """Sources
[S1] FBI FLASH-20260219-001, "Increase in Malware Enabled ATM Jackpotting Incidents Across United States" (19 February 2026)
[S2] WISN 12 / CNN, "FBI warns of growing bank robbery trend where thieves install malware on ATMs" (15 November 2026): Glendale and Greenfield, Wisconsin
[S3] US Department of Justice, Office of Public Affairs, "Six More Defendants Charged in International 'ATM Jackpotting' Scheme" (20 February 2026)
[S4] US Department of Justice, 87 defendants charged (26 January 2026); earlier charges reported by SecurityWeek and The Register (December 2025); total DOJ jackpotting losses as reported by Security Affairs (20 February 2026)
[S5] Wired and Computerworld on Barnaby Jack's Black Hat demonstration (July 2010); The Register and Computerworld on the pulled 2009 talk
[S6] Symantec on Ploutus in Mexico (2013); The Hacker News citing the FBI (February 2026)
[S7] KrebsOnSecurity (27 January 2018) and the US Secret Service (January 2018) on the first jackpotting attacks in the US; Fortune, Washington Post / Newser and Reuters coverage
[S8] FDIC Office of Inspector General, "ATM Jackpotting" alert (2026)
[S9] US Attorney's Office, District of Massachusetts, as reported by Yahoo News (February 2026): Augusta, Maine and Norwich, Connecticut
[S10] Moneywise / Yahoo on jackpotting in Harris County, Texas (2026)
[S11] Payments Journal, "FBI Warns ATM Jackpotting Fraud Attempts Are Back on the Rise" (23 February 2026)"""
tail = """All images are illustrations. No real people, banks or ATM makers are shown; the bank camera sequence is described from news reports, not reproduced.
Everyone mentioned in the federal cases has been charged, not convicted, and is presumed innocent. This video describes what happened and how banks are told to defend themselves; it is not a guide.
Figures are as of the date this video was made (30 December 2026). AI tools helped create this video.
If you see a cash machine with its front open and no bank staff around, tell the bank or call the police.

#atm #jackpotting #truecrime"""
with open(os.path.join(ROOT, "episodes/publish/018-description.txt"), "w") as f:
    f.write(intro + "\n\nChapters\n" + "\n".join(f"{mmss(t)} {n}" for t, n in CH) + "\n\n" + src + "\n\n" + tail + "\n")
print(open(os.path.join(ROOT, "episodes/publish/018-description.txt")).read()[:600])
