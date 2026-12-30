"""Ep. 020 — "Where Did 1MDB's $4.5 Billion Go?". Single source of truth.

Writes:
  sound/ep020/ep020_vo.json      Thomas (narration, off screen) -> tts-lines.yml
  sound/ep020/ep020_beats.json   full order: vo + cards
  episodes/020-1mdb.md        readable script
Facts: research/ep020-facts.md (S1-S14). Information date: 30 December 2026.
Jho Low: charged, never tried, denies wrongdoing. Najib: convicted, appeal pending. No presenter intro, no mention of AI.
"""
import json, os

B = []


def vo(i, text, src=None):
    B.append(dict(id=i, kind="vo", text=text, src=src))


def card(i, dur, text):
    B.append(dict(id=i, kind="card", dur=dur, text=text))


# ------------------------------------------------------------------ cold open
vo("t1", "In twenty fourteen, a superyacht changed hands. Ninety metres long. A pool, a cinema, a helicopter pad.", "S5")
vo("t2", "It cost about two hundred and fifty million dollars. And according to American prosecutors, the money for it came out of a fund meant to build a country.", "S3, S5")
vo("t3", "Five years later, the yacht was seized off the coast of Bali. It was sold for half of what it cost.", "S5")
vo("t4", "It became one small piece of the largest case the American Justice Department has ever brought to seize stolen money.", "S1, S3")
vo("t5", "More than four and a half billion dollars, taken from a Malaysian state fund called one M D B.", "S2")
vo("t6", "The bill for that money is still being paid today. By Malaysian taxpayers. Until twenty thirty-nine.", "S10")
vo("t6b", "And the man accused of planning it has never spent a single day on trial.", "S13")
vo("t7", "This is where the money went.", None)
card("c0", 2.4, "WHERE DID 1MDB'S $4.5 BILLION GO?")

# ------------------------------------------------------------------ act 1: the fund
card("c1", 1.8, "1 · THE FUND")
vo("a1", "One M D B was created in two thousand and nine, by the Malaysian government.", "S1")
vo("a2", "The idea sounded sensible. Borrow money, invest it, and use the profits to build power plants, property and jobs.", "S1, S2")
vo("a3", "It was a state fund. Which meant that if it failed, the government, and the public, would be left holding its debts.", "S10")
vo("a4", "Around it, from the very start, was a young businessman with no official role at all. His name was Jho Low.", "S1, S13")
vo("a5", "He was in his late twenties, and he was famous for his parties.", "S13")
vo("a6", "The American government says he was the hidden hand behind the fund's biggest deals. He has always denied any wrongdoing.", "S1, S13")
vo("a7", "And a Malaysian court would later find that he managed the prime minister's affairs at the fund, and even his bank accounts.", "S9")
vo("a8", "According to the American complaints, the money left in three big waves. Each one through a different door.", "S1")

# ------------------------------------------------------------------ act 2: door one
card("c2", 1.8, "2 · THE FIRST DOOR")
vo("b1", "The first door opened in September two thousand and nine. Just months after the fund was born.", "S1")
vo("b2", "One M D B agreed to invest a billion dollars in a joint venture with an oil company, Petro Saudi.", "S1")
vo("b3", "It was told to send most of the money to a Swiss bank account, in the name of a company called Good Star.", "S1")
vo("b4", "Fund officials told the banks that Good Star belonged to the joint venture.", "S1")
vo("b5", "It didn't, according to the Justice Department. The account belonged to Jho Low.", "S1")
vo("b6", "Between two thousand and nine and two thousand and eleven, more than a billion dollars went through that one door.", "S1")
vo("b7", "Over four hundred million of it flowed on, into the United States.", "S1")
vo("b8", "So within two years, a fund created to build power plants had sent a billion dollars to an account its own officials had misdescribed.", "S1")
vo("b9", "And in America, the spending began.", "S3")

# ------------------------------------------------------------------ act 3: door two
card("c3", 1.8, "3 · THE FAKE NAME")
vo("k1", "The second door was cleverer. It needed a name that nobody would question.", "S1")
vo("k1b", "First, a word on how the fund got its money. It sold bonds. A bond is simply a loan from investors, paid back later, with interest.", "S2")
vo("k2", "In twenty twelve, the fund raised billions through two bond sales, arranged by the American bank Goldman Sachs.", "S1, S6")
vo("k3", "Almost immediately, about one point three seven billion dollars left again.", "S1")
vo("k4", "This time it went to a company in the British Virgin Islands, called Aabar Investments P J S Limited.", "S1")
vo("k5", "The name was almost identical to a real company. Aabar, a respected investment firm from Abu Dhabi.", "S1")
vo("k6", "The real Aabar was guaranteeing the bonds. So a payment to Aabar looked completely normal.", "S1")
vo("k7", "But prosecutors say the copy had nothing to do with the original. Same name. Different owners.", "S1")
vo("k8", "More than forty percent of the money raised from those bonds went through that fake name.", "S1")
vo("k9", "And then, in twenty thirteen, came the third door.", "S1")
vo("k10", "Another bond sale. And this time, according to the complaints, six hundred and eighty-one million dollars landed in the personal bank account of Malaysian Official One.", "S1")
vo("k11", "The complaints described him as a high-ranking official with authority over the fund. In Malaysia, it was the prime minister's account. Najib Razak.", "S1, S8")
vo("k12", "Najib said he believed the money was a donation from Saudi Arabia.", "S8")

# ------------------------------------------------------------------ act 4: the spending
card("c4", 1.8, "4 · THE SHOPPING LIST")
vo("d1", "So where did the money actually go? The Justice Department wrote it down, item by item.", "S3")
vo("d2", "A mansion in Beverly Hills. An apartment in New York. A house in London.", "S3")
vo("d3", "A share in a boutique hotel in Beverly Hills.", "S4")
vo("d4", "Paintings by Van Gogh, Monet, Picasso and Basquiat.", "S3")
vo("d5", "Diamond jewellery worth millions.", "S3")
vo("d5b", "Chartered private jets. Lavish parties, prosecutors say.", "S7")
vo("d6", "Nights in casinos.", "S3")
vo("d7", "And a Hollywood film. The Wolf of Wall Street.", "S3")
vo("d8", "A film about a fraudster, paid for, prosecutors say, with stolen money.", "S3")
vo("d9", "And of course, the yacht. Equanimity.", "S5")
vo("d10", "In the complaints, page after page lists the transfers. Swiss accounts. Singapore accounts. Shell companies with empty offices.", "S1, S3")
vo("d11", "And the Malaysian public was told the fund was doing just fine.", "S2")

# ------------------------------------------------------------------ act 5: the bankers
card("c5", 1.8, "5 · THE BANKERS")
vo("e1", "Moving that much money needed help. And some of that help came from inside one of the biggest banks in the world.", "S6, S7")
vo("e2", "Goldman Sachs earned about six hundred million dollars in fees, for arranging bonds worth six and a half billion.", "S2, S6")
vo("e3", "Two of its senior bankers were later convicted. Tim Leissner and Roger Ng.", "S7")
vo("e4", "Prosecutors said more than one point six billion dollars in bribes went to officials in Malaysia and Abu Dhabi, to win the business.", "S6")
vo("e4b", "Inside the bank, the bond deals had code names. Project Magnolia. Project Maximus. Project Catalyze.", "S7")
vo("e5", "Leissner pleaded guilty, and testified against his colleague. Prosecutors say he made about seventy-three million dollars from the scheme.", "S7")
vo("e6", "Roger Ng went to trial. A jury found him guilty. Ten years in prison.", "S7")
vo("e7", "Leissner, the cooperator, got two.", "S7")
vo("e8", "Goldman itself paid more than two point nine billion dollars in America, and its Malaysian unit pleaded guilty.", "S6")
vo("e8b", "The bank also clawed back about a hundred and seventy-four million dollars in pay from its own executives.", "S7")
vo("e9", "It also agreed a separate deal with Malaysia. Two and a half billion in cash.", "S6")
vo("e10", "And Jho Low? Charged in America in twenty eighteen. Charged in Malaysia too.", "S13")
vo("e11", "He has never stood trial. He denies everything. And nobody can say publicly where he is.", "S13")

# ------------------------------------------------------------------ act 6: who pays
card("c6", 1.8, "6 · WHO PAYS")
vo("h1", "In twenty eighteen, as the scandal grew, Najib's government lost the election.", "S8")
vo("h2", "Najib was convicted in a first case in twenty twenty. Twelve years, later cut in half.", "S8")
vo("h3", "Then, on the twenty-sixth of December twenty twenty-five, the main one M D B verdict. Guilty on all twenty-five charges.", "S8")
vo("h4", "Fifteen more years in prison. And a fine of eleven point four billion ringgit. About two point eight billion dollars.", "S8")
vo("h5", "He is appealing. That appeal is still pending.", "S8")
vo("h6", "Meanwhile, the money hunt continued around the world. The yacht. The paintings. The houses. The film rights.", "S3, S4, S5")
vo("h6b", "In twenty nineteen, Jho Low and his family agreed to give up more than seven hundred million dollars in assets, in America, Britain and Switzerland. Without admitting guilt.", "S4")
vo("h7", "The Americans alone have returned, or helped return, about one point four billion dollars.", "S14")
vo("h8", "In total, Malaysia says it has recovered thirty-one point three billion ringgit. Roughly seven billion dollars.", "S6, S10")
vo("h9", "That sounds like a happy ending. It isn't.", "S10")
vo("h10", "Because one M D B had borrowed the money. And borrowed money comes with interest.", "S10")
vo("h11", "The government's bill for the fund's debts is fifty-one point four billion ringgit. It has already paid forty-two and a half.", "S10")
vo("h12", "Even after everything recovered so far, the public is still left with about twenty billion ringgit.", "S10")
vo("h12b", "As Malaysia's finance ministry put it, recovering assets does not give back the interest the public has already paid.", "S10")
vo("h13", "And the last payments are due in twenty thirty-nine.", "S10")
vo("h14", "In October, a court gave the fund a new chance to go after Jho Low and his father. For three point seven eight billion dollars.", "S11")
vo("h15", "Neither of them was in court. Neither of them sent a lawyer.", "S11")

# ------------------------------------------------------------------ status
card("c7a", 2.4, "STATUS · 30 DECEMBER 2026")
vo("f1", "So, as of the end of December. More than four and a half billion dollars out of the fund.", "S2")
vo("f2", "Three doors. Good Star. A fake Aabar. A personal bank account.", "S1")
vo("f3", "A former prime minister in prison, appealing. Two bankers sentenced. A bank fined billions.", "S6, S7, S8")
vo("f4", "And the man at the centre of it all, charged, never tried, and still nowhere to be found.", "S13")
vo("f5", "The yacht that started this story now belongs to a casino company.", "S5")
vo("f6", "And every year until twenty thirty-nine, Malaysian taxpayers keep paying for the fund.", "S10")
vo("f7", "This is Siphon Files. Every claim in this video is sourced in the description.", None)
card("c7", 3.0, "SOURCES IN THE DESCRIPTION")

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(f"{root}/sound/ep020", exist_ok=True)
    os.makedirs(f"{root}/episodes", exist_ok=True)
    v = [dict(id=b["id"], text=b["text"], seed=1) for b in B if b["kind"] == "vo"]
    json.dump(v, open(f"{root}/sound/ep020/ep020_vo.json", "w"), indent=1)
    json.dump(B, open(f"{root}/sound/ep020/ep020_beats.json", "w"), indent=1)
    n = (len(v) + 2) // 3
    for k in range(3):
        json.dump(v[k * n:(k + 1) * n], open(f"{root}/sound/ep020/ep020_vo_part{k + 1}.json", "w"), indent=1)
    words = sum(len(b["text"].split()) for b in B if b["kind"] == "vo")
    with open(f"{root}/episodes/020-1mdb.md", "w") as f:
        f.write("# Ep. 020 — Where Did 1MDB's $4.5 Billion Go?\n\n")
        f.write(f"Script v1, {len(v)} lines, {words} words. Facts: research/ep020-facts.md.\n\n")
        for b in B:
            if b["kind"] == "card":
                f.write(f"\n**[CARD {b['dur']}s] {b['text']}**\n\n")
            else:
                f.write(f"- `{b['id']}` {b['text']}" + (f"  _[{b['src']}]_" if b.get("src") else "") + "\n")
    print("lines", len(v), "words", words)
