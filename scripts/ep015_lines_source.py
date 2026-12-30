"""Ep. 015 — "The $6.3 Billion Binance Hack: Where Did the Money Go?" Single source of truth for the script.

Writes:
  sound/ep015/ep015_vo.json      Thomas (narration, off screen) -> tts-lines.yml
  sound/ep015/ep015_beats.json   full order: vo + cards
  episodes/015-binance.md        readable script
Facts: research/ep015-facts.md (S1-S10). Information date: 30 December 2026.
Attribution: "the FBI says" North Korea. No presenter intro, no mention of AI in the video.
"""
import json, os

B = []


def vo(i, text, src=None):
    B.append(dict(id=i, kind="vo", text=text, src=src))


def card(i, dur, text):
    B.append(dict(id=i, kind="card", dur=dur, text=text))


# ------------------------------------------------------------------ cold open
vo("t1", "At five past eight in the evening, on the twenty-ninth of October, 2026, five wallets inside the world's biggest crypto exchange started sending money out.", "S1")
vo("t2", "In four minutes, two hundred and thirty-three million XRP were gone.", "S1")
vo("t3", "By midnight, the total was about six point three billion dollars. The largest crypto theft ever recorded. More than four times the record before it.", "S1, S3, S10")
vo("t4", "Binance told its customers they would not lose a cent. And it paid the bill itself.", "S8, S9")
vo("t5", "But six billion dollars doesn't just vanish. It has to go somewhere.", None)
vo("t6", "Two months later, part of it is still moving. So where did the money go?", "S4, S6")
vo("t6b", "This is the story of that money, hop by hop. From a fake job interview, to a frozen fortune, to a pile of bitcoin nobody has touched.", None)
card("c0", 2.4, "WHERE DID THE $6.3 BILLION GO?")

# ------------------------------------------------------------------ act 1: the interview
card("c1", 1.8, "1 · THE JOB INTERVIEW")
vo("a1", "It didn't start with a broken lock. It started with a job offer.", "S1")
vo("a1b", "Actually, the first warning came months earlier. In June, another Binance engineer, looking for an AI coding tool, downloaded a poisoned installer.", "S1")
vo("a1c", "Security caught it. They replaced his laptop and changed his passwords. But his team was still in the sights of the same people.", "S1")
vo("a2", "In September, a Binance engineer was approached on a job platform by someone calling himself a project director.", "S1")
vo("a3", "There was a video interview with a friendly recruiter. Then a second one, with the CEO of a company that didn't exist.", "S1")
vo("a4", "At the end, he was given a test. Download this project, and run it. He did. On his work computer.", "S1")
vo("a5", "The setup script quietly swapped one of his tools for a copy. The copy called home to the attackers.", "S1")
vo("a5b", "That tool is one developers use every day. Nobody looks at it twice.", "S1")
vo("a6", "Binance says its security software never saw it.", "S1")
vo("a7", "That year, Binance says it had stopped fifty-seven attacks it linked to North Korea. This one got through.", "S1")
vo("a8", "On the twentieth of October, from that one laptop, the attackers used an internal AI tool to take over two more engineers.", "S1")
vo("a9", "One of them held a token that could launch new software inside the wallet system.", "S1")
vo("a10", "Nine days later, they used it.", "S1")

# ------------------------------------------------------------------ act 2: the four hours
card("c2", 1.8, "2 · FOUR HOURS")
vo("b1", "On the evening of the twenty-ninth, the attackers logged into an engineer's computer, launched their own program, and pointed it at the service that signs Binance's transactions.", "S1")
vo("b1b", "They had been inside that machine for almost three hours before the first coin moved.", "S1")
vo("b2", "Then the transfers began. XRP first. Then Solana, Optimism, and eighteen thousand two hundred and seventy bitcoin.", "S1")
vo("b3", "Binance's alarms went off. Withdrawals were stopped. And the money kept leaving.", "S1, S8")
vo("b4", "Because the attackers had done something cleverer than stealing a key.", "S1")
vo("b5", "Using a recent Ethereum feature, they had quietly given their own program the right to act for one of Binance's wallets.", "S1")
vo("b6", "Think of it as a spare key, cut and hidden on the blockchain itself. Shutting the front door didn't remove it.", "S1")
vo("b6b", "To set it up, they had signed fifty transactions in a row. Each one looked like routine work.", "S1")
vo("b7", "And no single person at Binance could cancel it. The wallet needed several parties to sign. So Binance had to build a way out, on the spot.", "S1")
vo("b8", "The last stolen transfer cleared at four minutes to midnight. Two thousand nine hundred and sixty-two ether.", "S1")
vo("b9", "At ten past midnight, the spare key was finally destroyed. Four hours after it began.", "S1")

# ------------------------------------------------------------------ act 3: the race against the freeze
card("c3", 1.8, "3 · THE RACE")
vo("r1", "Now the race began. More than half of what was taken wasn't bitcoin or ether. It was stablecoins. Digital dollars.", "S4")
vo("r2", "And digital dollars have a weakness. The companies that issue them can freeze them.", "S4, S5")
vo("r3", "Tether froze its coins thirty-seven minutes after they landed. More than one and a half billion.", "S4, S5")
vo("r4", "Circle froze all eight hundred and twenty-three million of its USDC before a single coin moved.", "S4, S5")
vo("r5", "But in those first minutes, the attackers had already swapped about seven hundred and eighty-six million dollars of stablecoins into things nobody can freeze.", "S4")
vo("r6", "Altogether, two point eight five billion dollars was frozen or caught. Almost half.", "S1, S4")
vo("r6b", "Binance's co-founder, Yi He, posted the line the market needed. User funds are safe. Binance will cover all hacking losses.", "S8")
vo("r6c", "Within two days, Binance said it had put back ninety-eight per cent of the missing coins, out of its own pocket.", "S1")
vo("r7", "Two days later, the FBI named the thieves. North Korea, it said. A unit it calls TraderTraitor.", "S2")
vo("r8", "It published more than six hundred wallet addresses, and asked every crypto company in the world to block them.", "S2")
vo("r9", "The other half was already on the run.", "S4")

# ------------------------------------------------------------------ act 4: the laundry
card("c4", 1.8, "4 · THE LAUNDRY")
vo("d1", "Six hours after the theft, a single wallet on the Tron network began paying out tiny amounts. To hundreds of brand-new addresses.", "S4")
vo("d2", "Then thousands. About seven thousand seven hundred in the end.", "S4")
vo("d3", "At its peak, it sent a transaction every three seconds. For two days.", "S4")
vo("d4", "From there, the money crossed into other blockchains through bridges. Six of them, in two and a half hours.", "S4")
vo("d4b", "A bridge locks coins on one blockchain and hands out matching coins on another. For anyone following the trail, the money suddenly changes language.", None)
vo("d5", "The XRP went out through a swap service called THORChain, until THORChain kept halting it.", "S4")
vo("d6", "The Solana was sold, bridged, and turned into bitcoin. Some ether went into Tornado Cash.", "S4")
vo("d6b", "A privacy service called Privacy Cash took in nearly seven million dollars, and then shut its doors to new deposits.", "S4")
vo("d7", "Then, for a while, it went quiet.", "S4")
vo("d8", "On the seventeenth of November, it woke up. In four mornings, almost half a million ether moved. About eight hundred and sixty million dollars.", "S4")
vo("d9", "Always in batches of twelve thousand. Always in the same early window.", "S4")
vo("d10", "The ether was swapped into bitcoin. And the bitcoin went into coinjoins.", "S4")
vo("d10b", "Why bitcoin? Because unlike a digital dollar, there is no company that can freeze it.", "S6")
vo("d11", "A coinjoin is a big shared transaction. Hundreds of people put coins in, and take coins out. Afterwards, nobody can say whose coin is whose.", "S4")
vo("d12", "By mid-December, at least fourteen thousand three hundred bitcoin from this theft had gone through them. About eight hundred and thirty million dollars.", "S4")
vo("d13", "The blockchain analysts at Elliptic counted more than twenty-seven thousand wallets, on sixteen blockchains, and about ninety thousand transactions.", "S4")
vo("d14", "On Tron, every dollar was moved about nine times.", "S4")
vo("d15", "And about sixteen million dollars landed in wallets that also held money from another exchange theft this year. The Bitget hack.", "S4")

# ------------------------------------------------------------------ act 5: what's left
card("c5", 1.8, "5 · WHAT'S LEFT")
vo("e1", "In December, the selling sped up.", "S6")
vo("e2", "One wallet sold seventeen thousand ether in a day. Then twelve thousand. Then twenty-six thousand. Thirty-eight million dollars in twenty-four hours.", "S6")
vo("e3", "Every batch took the same road. Ether into dollars. Dollars into bitcoin. Bitcoin into a coinjoin.", "S6")
vo("e4", "On the fifteenth of December, that wallet still held more than a hundred and fifty thousand ether.", "S6")
vo("e5", "And then there's the strangest part.", None)
vo("e6", "The eighteen thousand two hundred and seventy bitcoin taken on the first night, worth around one and a half billion dollars that day, have not moved. Not once.", "S4")
vo("e7", "They sit in nineteen addresses that the whole world is watching.", "S2, S4")
vo("e7b", "If they move, every exchange working from the FBI's list will see it.", "S2")
vo("e8", "As far as anyone can see on the blockchain, none of the money has been confirmed as cashed out. Not yet.", "S4")
vo("e9", "Chainalysis expects the cashing out to run well into 2027.", "S7")
vo("e9b", "In 2025, stolen stablecoins sat in wallets linked to North Korea for more than a day before moving. This year, Chainalysis says, the average was twenty-nine minutes.", "S7")
vo("e10", "Their count for the whole year: more than ten billion dollars stolen in crypto. About two thirds of it in this one night.", "S7")
vo("e11", "And North Korea, they say, is behind roughly eight billion of it.", "S7")
vo("e12", "Binance's customers were made whole. By the twenty-sixth of November, every withdrawal was open again.", "S9")
vo("e13", "The bill was paid by Binance itself, out of its own reserves.", "S1, S9")
card("c6", 3.2, "STATUS AS OF 30 DECEMBER 2026\n$2.85B frozen · 18,270 BTC unmoved · no cash-out confirmed")

# ------------------------------------------------------------------ ending
vo("f1", "So where did the six point three billion go?", None)
vo("f2", "Almost half was frozen within hours.", "S1, S4")
vo("f3", "A pile of bitcoin is sitting still, waiting.", "S4")
vo("f4", "And the rest went through thousands of wallets, a few bridges, and a mixer that never asks whose money it is.", "S4")
vo("f4b", "None of it needed a miracle. No blockchain was broken. What broke was one person's trust in a stranger who offered him a job.", "S1")
vo("f5", "It all began with a job interview, and a test run on the wrong computer.", "S1")
vo("f6", "This is Siphon Files. Every claim in this video is sourced in the description.", None)
card("c7", 3.0, "SOURCES IN THE DESCRIPTION")

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(f"{root}/sound/ep015", exist_ok=True)
    os.makedirs(f"{root}/episodes", exist_ok=True)
    v = [dict(id=b["id"], text=b["text"], seed=1) for b in B if b["kind"] == "vo"]
    json.dump(v, open(f"{root}/sound/ep015/ep015_vo.json", "w"), indent=1)
    json.dump(B, open(f"{root}/sound/ep015/ep015_beats.json", "w"), indent=1)
    n = (len(v) + 2) // 3
    for k in range(3):
        json.dump(v[k * n:(k + 1) * n], open(f"{root}/sound/ep015/ep015_vo_part{k + 1}.json", "w"), indent=1)
    words = sum(len(b["text"].split()) for b in B if b["kind"] == "vo")
    with open(f"{root}/episodes/015-binance.md", "w") as f:
        f.write("# Ep. 015 — The $6.3 Billion Binance Hack: Where Did the Money Go?\n\n")
        f.write(f"Script v1, {len(v)} lines, {words} words. Facts: research/ep015-facts.md.\n\n")
        for b in B:
            if b["kind"] == "card":
                f.write(f"\n**[CARD {b['dur']}s] {b['text']}**\n\n")
            else:
                f.write(f"- `{b['id']}` {b['text']}" + (f"  _[{b['src']}]_" if b.get("src") else "") + "\n")
    print("lines", len(v), "words", words)
