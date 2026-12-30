"""Description for ep. 019 with chapter times read from the timeline. -> episodes/publish/019-description.txt"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep019_full.timeline.json")))
st = {b["id"]: b["start"] for b in tl["beats"]}


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


CH = [(0, "The exit strategy"), (st["c1"], "The coin"), (st["c2"], "The money machine"),
      (st["c3"], "Thirteen days"), (st["c4"], "Following the money"), (st["c5"], "The people left behind"),
      (st["c6"], "Where is she?"), (st["c7a"], "Status as of 30 December 2026")]
intro = ("In 2014, the founder of OneCoin wrote down her exit strategy: \"Take the money and run and blame someone else for this.\" "
         "Three years later, Ruja Ignatova, the self-styled Cryptoqueen, boarded a flight from Sofia to Athens and was never seen again. "
         "People around the world had put more than $4 billion into a coin with no public record behind it. "
         "Where did the money go? We follow the trails that reached a courtroom: the Fenero funds, the laundering, the London flats, "
         "and the roughly $50 million now on its way back to victims.")
src = """Sources
[S1] US Department of Justice, SDNY: "Manhattan U.S. Attorney Announces Charges Against Leaders Of 'OneCoin'" (March 2019)
[S2] US Department of Justice, SDNY: OneCoin co-founder Karl Sebastian Greenwood pleads guilty (16 December 2022), incl. the 2014-2015 emails
[S3] US Department of Justice, SDNY: Greenwood sentenced to 20 years (12 September 2023); CNBC, Bloomberg, CoinDesk coverage
[S4] US Department of Justice, SDNY: Mark Scott convicted (21 November 2019) and sentenced to 10 years (25 January 2024); The Record, Bloomberg Law
[S5] Bloomberg: Gilbert Armenta sentenced to five years (February 2023)
[S6] US Department of Justice, SDNY: Irina Dilkinska, OneCoin's head of legal and compliance (2023-2024)
[S7] Bloomberg: Konstantin Ignatov sentenced to time served (5 March 2024)
[S8] FBI Ten Most Wanted Fugitives: Ruja Ignatova; FBI "Inside the FBI" (August 2022); US State Department reward of up to $5 million (June 2024)
[S9] US Department of Justice / IRS-CI: OneCoin remission process, more than $40 million available to victims (13 April 2026)
[S10] BIRD (Bureau for Investigative Reporting and Data), February 2023, as reported by Fortune and Decrypt: an unconfirmed report of her death
[S11] Bielefeld public prosecutor, via BTA (September 2025): German charges
[S12] Bielefeld public prosecutor, via Cryptopolitan / Cryptonews (6 October 2026): about EUR 10.1 million from two London flats
[S13] Reuters (2024) and BTA (2026): charges in Bulgaria
[S14] Court documents as reported by The Daily Beast: revenue Q4 2014 - Q4 2016
[S15] Bielefeld public prosecutor and LKA NRW via CIO.de
[S16] The Register (20 December 2022), on DOJ documents
[S17] CNN (January 2023), on DOJ documents
[S18] FBI via Taipei Times (July 2022); Europol most wanted (May 2022)"""
tail = """All images are illustrations; no real faces are shown. Ruja Ignatova has been charged, never tried, and is presumed innocent; the report of her death is unconfirmed.
Figures are as of the date this video was made (30 December 2026). This video is not financial advice. AI tools helped create this video.
OneCoin victims in the US: the official remission process was run by the Department of Justice at onecoinremission.com. Nobody legitimate will ask you to pay to recover your money.

#onecoin #cryptoqueen #truecrime"""
with open(os.path.join(ROOT, "episodes/publish/019-description.txt"), "w") as f:
    f.write(intro + "\n\nChapters\n" + "\n".join(f"{mmss(t)} {n}" for t, n in CH) + "\n\n" + src + "\n\n" + tail + "\n")
print(open(os.path.join(ROOT, "episodes/publish/019-description.txt")).read()[:900])
