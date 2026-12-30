"""Ep. 014 — "Where Did FTX's $8 Billion Actually Go?" Single source of truth for the script.

Writes:
  sound/ep014/ep014_vo.json      Thomas (narration, off screen) -> tts-lines.yml
  sound/ep014/ep014_beats.json   full order: vo + cards
  episodes/014-ftx.md            readable script
Facts: research/ep014-facts.md (S1-S17). Information date: 29 December 2026.
No presenter intro and no mention of AI in the video; disclosure stays in the description.
"""
import json, os

B = []


def vo(i, text, src=None):
    B.append(dict(id=i, kind="vo", text=text, src=src))


def card(i, dur, text):
    B.append(dict(id=i, kind="card", dur=dur, text=text))


# ------------------------------------------------------------------ cold open
vo("t1", "On the eighth of November, 2022, the head of one of the world's biggest crypto exchanges sent his staff a short message.", "S8")
vo("t2", "In the last seventy-two hours, he wrote, customers had pulled out roughly six billion dollars.", "S8")
vo("t3", "The rest of them never got the chance. Withdrawals stopped. Three days later, FTX was bankrupt.", "S8, S2")
vo("t4", "Customers of its main exchange were short about eight point seven billion dollars.", "S3")
vo("t5", "Here's the strange part. Today, most of those customers have been paid back more than a hundred per cent.", "S12")
vo("t5b", "And yet many of them will tell you they lost most of what they had.", "S17")
vo("t6", "So where did the eight billion actually go? And where did the money that came back come from?", None)
card("c0", 2.4, "WHERE DID FTX'S $8 BILLION GO?")

# ------------------------------------------------------------------ act 1: the back door
card("c1", 1.8, "1 · THE BACK DOOR")
vo("a1", "FTX was run by Sam Bankman-Fried. He also owned a trading firm called Alameda Research.", "S4")
vo("a2", "In public, he said the two were kept apart. Alameda was a customer like any other.", "S4, S5")
vo("a3", "In the code, it wasn't. His co-founder, Gary Wang, later testified that in 2019, Bankman-Fried asked for a special setting.", "S5")
vo("a4", "It was called allow negative. It meant Alameda could keep withdrawing, even when its balance was below zero.", "S5")
vo("a5", "Other big traders had credit lines in the millions. Alameda's, Wang testified, was raised step by step to about sixty-five billion dollars.", "S5")
vo("a6", "And the money behind that credit line belonged to FTX's customers.", "S4")
vo("a7", "Customer cash often didn't even land at FTX. For years, deposits were sent to bank accounts controlled by Alameda.", "S3")
vo("a7b", "One of those accounts belonged to a company called North Dimension. By the end of 2021, it had taken in at least a billion dollars of customer deposits.", "S3")
vo("a8", "Picture it simply. You send a thousand dollars to buy bitcoin. Your screen shows the money, and the coin.", None)
vo("a9", "But the money itself is already somewhere else. Working for a trading firm you never chose.", "S3, S6")
vo("a10", "As long as only a few customers ask for their money at the same time, nobody sees the hole.", None)

# ------------------------------------------------------------------ act 2: where it went
card("c2", 1.8, "2 · WHERE IT WENT")
vo("b1", "So what did Alameda do with it? At the trial, the people closest to Bankman-Fried laid it out.", "S6, S7")
vo("b2", "In 2021, he wanted the rival exchange Binance off his list of shareholders. The price was about two point one billion dollars.", "S6")
vo("b3", "Caroline Ellison, who ran Alameda, testified that money borrowed from FTX helped pay for it.", "S6")
vo("b4", "Then came the venture bets. In January 2022, he announced a two billion dollar fund, FTX Ventures.", "S6")
vo("b5", "According to Ellison, that money came from Alameda too.", "S6")
vo("b6", "Some of those bets were wild. One was five hundred million dollars in a young artificial intelligence company called Anthropic.", "S13")
vo("b7", "Another was a stake in the trading app Robinhood. Five hundred and forty-six million dollars, borrowed from Alameda.", "S14")
vo("b8", "Then there was the money that went straight to the people at the top.", "S2")
vo("b9", "According to the bankruptcy filings, Alameda lent Bankman-Fried one billion dollars personally.", "S2")
vo("b10", "Another two point three billion went to a company he controlled. Five hundred and forty-three million to his engineering chief, Nishad Singh.", "S2")
vo("b11", "In the Bahamas, where FTX was based, the group spent more than two hundred and forty million dollars on property. One penthouse alone cost thirty million.", "S3")
vo("b12", "And more than a hundred million went into American political donations, routed through so-called loans. Investigators found no sign they were ever repaid.", "S3")
vo("b13", "Then endorsement deals, and even a sports stadium. Nishad Singh testified that customer money went into all of it.", "S7")

# ------------------------------------------------------------------ act 3: the hole
card("c3", 1.8, "3 · THE HOLE")
vo("d1", "Then, in the spring of 2022, the crypto market crashed.", "S6")
vo("d2", "Lenders who had given Alameda billions wanted it back. All at once.", "S6")
vo("d2b", "Crypto lenders like Genesis were calling in their loans.", "S6")
vo("d3", "Ellison testified that the only way to repay them was with FTX customers' money. And that Bankman-Fried told her to do it.", "S6")
vo("d4", "By that June, she said, Alameda owed FTX customers around nine point nine billion dollars.", "S6")
vo("d5", "When one lender asked for a balance sheet, she prepared seven different versions. The one they sent made the hole far harder to see.", "S6")
vo("d6", "According to the estate's investigators, by August 2022 the executives knew that more than eight billion dollars of customer cash was missing.", "S3")
vo("d6b", "In Alameda's records, part of the hole sat in an account labelled as belonging to a Korean friend. The investigators called it a sham. It showed eight point nine billion dollars.", "S3")
vo("d7", "They kept going. For three more months.", "S3")
vo("d8", "On the second of November, a news site published Alameda's balance sheet. Billions of it were in FTX's own token.", "S9")
vo("d9", "Four days later, Binance said it would sell all of its tokens. Customers ran for the door.", "S9")
vo("d9b", "On the eighth, Binance agreed to buy FTX. The next day, it walked away.", "S19")
vo("d10", "Six billion dollars left in three days. Then the door closed.", "S8")
vo("d11", "On the eleventh of November, FTX filed for bankruptcy. Bankman-Fried resigned.", "S2")
vo("d12", "The man brought in to clean up was John Ray, who had once done the same job at Enron. He said he had never seen such a complete failure of corporate controls.", "S2")
vo("d12b", "In December, Bankman-Fried was arrested in the Bahamas, and flown to New York to face charges.", "S1")
vo("d13", "A year later, a jury in New York convicted Bankman-Fried on all seven counts.", "S1")
vo("d14", "The judge gave him twenty-five years. And ordered him to forfeit eleven billion dollars.", "S1")

# ------------------------------------------------------------------ act 4: where it came back from
card("c4", 1.8, "4 · THE RETURN")
vo("e1", "So now the second question. If eight billion dollars was gone, how did customers get more than a hundred per cent back?", None)
vo("e2", "Because most of it wasn't burned. It had been spent on things. And many of those things could be sold.", "S10")
vo("e3", "Ray's team went after every stake, every token, every property, and anyone who had been paid with customer money.", "S10")
vo("e4", "The Anthropic shares were the most famous. Bought for five hundred million. Sold by the estate in 2024 for about one point three billion.", "S13")
vo("e4b", "If the estate had kept them, they would be worth many times that today. But a bankruptcy pays debts. It doesn't hold on to bets.", "S13")
vo("e5", "The Robinhood shares were seized by the Justice Department.", "S14")
vo("e6", "In 2024, the estate said it expected to have between fourteen point five and sixteen point three billion dollars to hand out. More than it owed.", "S10")
vo("e6b", "Most of it came from selling what Alameda and FTX Ventures had bought, and from lawsuits.", "S10")
vo("e7", "Payments started in February 2025. Then came the big round in May, and three more after it.", "S12")
vo("e8", "As of the end of 2026, five rounds have paid out close to eleven billion dollars.", "S12")
vo("e9", "On paper, customers of the main exchange are now at a hundred and five per cent. Smaller accounts, at a hundred and twenty.", "S12")
vo("e10", "But there's a catch. Customers weren't paid back in crypto. They were paid in dollars.", "S11")
vo("e11", "And the court valued every coin at its price on the day FTX went bankrupt. That was close to the bottom of the market.", "S11")
vo("e12", "One bitcoin was counted as sixteen thousand, eight hundred and seventy-one dollars.", "S11")
vo("e13", "So a customer who had one bitcoin got back about seventeen thousand seven hundred dollars. Or about twenty thousand, on a small account.", "S17")
vo("e14", "As we make this video, a bitcoin is worth around fifty thousand. More than twice that.", "S17")
vo("e15", "The paper says over a hundred per cent. For someone who held bitcoin, it's less than half.", "S17")

# ------------------------------------------------------------------ act 5: the last door
card("c5", 1.8, "5 · THE LAST DOOR")
vo("f1", "Bankman-Fried has always argued that there was enough money all along. That FTX was short of cash, not broke.", "S15")
vo("f2", "The repayments, his lawyers say, prove it.", "S15")
vo("f3", "The courts disagree. The appeals court said customers were defrauded the moment their money was taken without their consent. Whether it came back later doesn't change that.", "S15")
vo("f4", "In June 2026, it upheld his conviction. He has now asked the Supreme Court to hear his case.", "S15")
vo("f4b", "He has also asked for a presidential pardon. The White House has said there are no plans for one.", "S18")
vo("f5", "The justices are due to discuss it in private on the eighth of January, 2027.", "S15")
vo("f6", "The others have mostly moved on. Gary Wang and Nishad Singh cooperated, and were spared prison.", "S16")
vo("f6b", "Ryan Salame, who ran FTX's business in the Bahamas and did not cooperate, got seven and a half years.", "S16")
vo("f7", "Caroline Ellison served about fourteen months, and walked free in January 2026.", "S16")
vo("f8", "And the payments aren't finished. The trust says more are still to come.", "S12")
card("c6", 3.2, "STATUS AS OF 29 DECEMBER 2026\n~$10.9B paid in 5 rounds · Supreme Court conference: 8 Jan 2027")
vo("f9", "So where did the eight billion go?", None)
vo("f10", "Into a trading firm, a buyout, a fund, a stock, a penthouse, and a stack of loans to the people at the top.", "S2, S3, S6")
vo("f11", "Much of it was found, and sold. But for the customers, it came back as something smaller than what they lost.", "S12, S17")
vo("f12", "This is Siphon Files. Every claim in this video is sourced in the description.", None)
card("c7", 3.0, "SOURCES IN THE DESCRIPTION")

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(f"{root}/sound/ep014", exist_ok=True)
    os.makedirs(f"{root}/episodes", exist_ok=True)
    v = [dict(id=b["id"], text=b["text"], seed=1) for b in B if b["kind"] == "vo"]
    json.dump(v, open(f"{root}/sound/ep014/ep014_vo.json", "w"), indent=1)
    json.dump(B, open(f"{root}/sound/ep014/ep014_beats.json", "w"), indent=1)
    n = (len(v) + 2) // 3
    for k in range(3):
        json.dump(v[k * n:(k + 1) * n], open(f"{root}/sound/ep014/ep014_vo_part{k + 1}.json", "w"), indent=1)
    words = sum(len(b["text"].split()) for b in B if b["kind"] == "vo")
    with open(f"{root}/episodes/014-ftx.md", "w") as f:
        f.write("# Ep. 014 — Where Did FTX's $8 Billion Actually Go?\n\n")
        f.write(f"Script v1, {len(v)} lines, {words} words. Facts: research/ep014-facts.md.\n\n")
        for b in B:
            if b["kind"] == "card":
                f.write(f"\n**[CARD {b['dur']}s] {b['text']}**\n\n")
            else:
                f.write(f"- `{b['id']}` {b['text']}" + (f"  _[{b['src']}]_" if b.get("src") else "") + "\n")
    print("lines", len(v), "words", words)
