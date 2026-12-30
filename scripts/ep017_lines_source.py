"""Ep. 017 — "The Bank of Maharashtra Cyber Heist: Where Did the Money Go?" Single source of truth.

Writes:
  sound/ep017/ep017_vo.json      Thomas (narration, off screen) -> tts-lines.yml
  sound/ep017/ep017_beats.json   full order: vo + cards
  episodes/016-gelsenkirchen.md  readable script
Facts: research/ep017-facts.md (S1-S12). Information date: 30 December 2026.
Investigation open, nobody convicted: no arrested person named, method = "police say / allegedly", no claim about who the hackers are.
No presenter intro, no mention of AI in the video.
"""
import json, os

B = []


def vo(i, text, src=None):
    B.append(dict(id=i, kind="vo", text=text, src=src))


def card(i, dur, text):
    B.append(dict(id=i, kind="card", dur=dur, text=text))


# ------------------------------------------------------------------ cold open
vo("t1", "On the seventeenth of December, a company in the Indian city of Pune got a text message from its bank.", "S3")
vo("t2", "Four hundred and fifty thousand rupees had just left its account. Nobody at the company had sent it.", "S3")
vo("t3", "They wrote to the bank. The bank's engineers went looking. And the small transfer turned out to be the end of a very long thread.", "S3")
vo("t4", "Over four days, more than one thousand one hundred transfers had left Bank of Maharashtra, one of India's state-owned banks.", "S1")
vo("t5", "Nine hundred and twenty-five million rupees. About ten million dollars. Sent to accounts at fifty-seven different banks.", "S1")
vo("t6", "Among the accounts that were drained: a state fund for rural roads, and India's cricket board.", "S1, S2")
vo("t6b", "Nobody clicked a bad link. Nobody gave away a password. So how did the money get out, and where did it go?", "S1, S3")
card("c0", 2.4, "WHERE DID THE MONEY GO?")

# ------------------------------------------------------------------ act 1: two keys
card("c1", 1.8, "1 · A DOOR WITH TWO KEYS")
vo("a0", "Bank of Maharashtra has been around since 1935. Its head office is in Pune, and it's owned by the Indian state.", "S12")
vo("a1", "Big companies and government departments don't pay people one at a time. They upload a whole list, and the bank sends it.", "S3")
vo("a2", "At Bank of Maharashtra, that service is called Maha Pay.", "S3")
vo("a3", "And because a single upload can move millions, it's protected like a door with two keys.", "S1")
vo("a4", "The first key is a person called the maker. The maker prepares the payment.", "S1")
vo("a5", "The second key is a different person, the checker. The checker approves it.", "S1")
vo("a6", "One person can never do both. That's the whole point.", "S1")
vo("a7", "And on top of that, a one-time password, sent to the customer's own phone, before anything leaves.", "S1")
vo("a8", "Two people and a code. For years, that was enough.", "S1")

# ------------------------------------------------------------------ act 2: four days
card("c2", 1.8, "2 · FOUR DAYS")
vo("b1", "On Monday, the fourteenth of December, the first unauthorised payment went out.", "S1, S3")
vo("b2", "Police say the attackers had got inside the bank's own systems.", "S1")
vo("b3", "Not into a customer's phone. Not into a customer's laptop. Into the bank.", "S1, S3")
vo("b4", "According to the preliminary investigation reported in the Indian press, they changed who was allowed to approve what.", "S3")
vo("b5", "One identity, they allege, ended up holding both keys.", "S3")
vo("b6", "Investigators found a user name nobody could explain. Five letters. T, M, P, O, S.", "S3")
vo("b7", "And the one-time passwords? Police say that step was tampered with too. The payments went through without the real account holders ever confirming them.", "S1, S3")
vo("b8", "So for four days, the bank was sending out money, and every check it ran said yes.", "S1")
vo("b9", "Transfer after transfer. One thousand, one hundred and thirteen of them.", "S1")
vo("b9b", "Not one big transfer. Hundreds and hundreds of smaller ones, spread over four days.", "S1, S3")
vo("b10", "Most of it came out of one account: a Maharashtra government fund that pays for roads in villages. About eight hundred and sixty million rupees.", "S1, S3")
vo("b11", "Another thirty-nine million came out of an account linked to the B C C I, the body that runs cricket in India.", "S2")
vo("b12", "How the attackers first got in is still not known.", "S1, S3")
vo("b13", "And for four days, nobody at the bank noticed.", "S3")

# ------------------------------------------------------------------ act 3: the alert
card("c3", 1.8, "3 · THE TEXT MESSAGE")
vo("k1", "It wasn't the bank's monitoring that noticed. It was a customer.", "S3")
vo("k2", "A company in Pune, with text alerts switched on, saw a debit it didn't recognise, on the seventeenth.", "S3")
vo("k3", "It emailed the bank: we never made this payment.", "S3")
vo("k4", "The bank's software team opened Maha Pay. And found the trail.", "S3")
vo("k5", "On the eighteenth, the bank went to the police. On the nineteenth, it told the stock exchanges.", "S1")
vo("k6", "That first filing didn't say how much was gone. It said the impact was not expected to be material.", "S1")
vo("k7", "The next trading day, the bank's shares fell about six per cent.", "S9")
vo("k8", "On the twentieth, the cricket board put out its own statement. The bank had put every rupee back. The board had lost nothing.", "S2")
vo("k8b", "The board added that the attack had hit the bank's systems, not its own controls, which need two people to sign.", "S2")
vo("k9", "The money for the village roads came back as well. About eight hundred and sixty million rupees, put back by the bank.", "S3")
vo("k10", "So the customers were made whole. Which means the money that's missing now is the bank's.", "S3")
vo("k11", "And that money was already moving.", "S4")

# ------------------------------------------------------------------ act 4: where it went
card("c4", 1.8, "4 · WHERE IT WENT")
vo("d1", "The transfers didn't go to one account. They went to accounts at fifty-seven banks.", "S1")
vo("d2", "Many of them, police say, are what investigators call money mule accounts.", "S7")
vo("d3", "A mule account is a bank account rented out. The owner gets a commission. Someone else uses it to move money.", "S7")
vo("d4", "Investigators have now flagged more than seventy-one thousand accounts. Over thirty-five thousand are frozen.", "S3")
vo("d4b", "The first six people police detained had, police say, received more than a hundred million rupees between them.", "S4")
vo("d5", "But a lot of the money didn't stay digital for long.", "S4")
vo("d6", "Pune's police commissioner says about five hundred and ten million rupees was taken out in cash. More than half of everything.", "S4")
vo("d6b", "And once cash leaves a branch, following it gets much harder.", "S4")
vo("d7", "Across thirteen states. Maharashtra. Kerala. Karnataka. Delhi. Gujarat.", "S4")
vo("d8", "Cash machines have daily limits. So most of it, around four hundred and fifty million, came out over the counter, with cheques and withdrawal slips.", "S4")
vo("d9", "Ordinary branches. Ordinary forms. Real names on real accounts.", "S4, S7")
vo("d10", "Some of the rest, investigators say, was turned into crypto. They're tracing wallets and exchange accounts.", "S8")
vo("d11", "Frozen so far: about two hundred and ten million rupees.", "S3")
vo("d12", "So roughly a quarter is stopped. More than half is cash. And somewhere, someone is holding it.", "S3, S4")

# ------------------------------------------------------------------ act 5: the warning
card("c5", 1.8, "5 · THE WARNING")
vo("e1", "Here's the part that made headlines in India.", "S5")
vo("e1b", "On the fourth of December, ten days before the first transfer, the governor of India's central bank had warned in public about cyber threats to banks.", "S10")
vo("e2", "On the nineteenth of November, almost a month before the attack, India's deputy national security adviser chaired a meeting on cyber threats to banks.", "S5")
vo("e3", "The central bank was there. The national cyber agency was there. Banks were there.", "S5")
vo("e4", "A list of suspicious internet addresses was handed out, with an instruction: tighten your defences, and watch for these.", "S5")
vo("e5", "According to the Indian Express, some of the addresses used against Bank of Maharashtra were on that list. Addresses traced to China and Hong Kong.", "S5")
vo("e6", "An address is where a connection comes from. It isn't who's behind it. Nobody has been publicly identified as the attacker.", "S5")
vo("e7", "Weeks earlier, India's cyber agency had also warned about a group it calls Crafty Falcon, using public AI tools to automate attacks on payment systems.", "S6")
vo("e8", "No official source has linked that group to this case.", "S6")
vo("e9", "What the sources don't say is what the bank did with the list.", "S5")
vo("e10", "And Pune has seen this before.", "S11")
vo("e11", "In August 2018, another bank in the same city, Cosmos, lost about nine hundred and forty million rupees in two days.", "S11")
vo("e12", "That time, the attackers went through the system that talks to cash machines. Cloned cards were used to pull out money in more than twenty countries.", "S11")
vo("e13", "Eight years later, almost the same amount. A different door.", "S1, S11")

# ------------------------------------------------------------------ act 6: the hunt
card("c6", 1.8, "6 · THE HUNT")
vo("h1", "The police in Pune put two hundred people on the case.", "S1")
vo("h2", "On the twenty-seventh of December, they made the first arrests. A couple, picked up in Pune.", "S7")
vo("h2b", "By then, police had questioned more than sixteen people.", "S7")
vo("h3", "Police allege they used about thirteen million rupees of the stolen money.", "S7")
vo("h4", "And they allege the couple found bank accounts through middlemen, by offering the owners a commission, dressed up as an investment.", "S7")
vo("h5", "The next day, two more. Two men from Barmer, in Rajasthan, accused of making cash withdrawals.", "S8")
vo("h6", "Four people arrested. All of them, so far, on the money's way out.", "S7, S8")
vo("h7", "None of them is accused of breaking into the bank.", "S7, S8")
vo("h8", "The people who got inside the bank's systems, who rewrote the keys, haven't been named.", "S1, S3")
vo("h9", "Police are still following the money, crypto included. The investigation is open.", "S8")

# ------------------------------------------------------------------ ending
card("c7a", 2.4, "STATUS · 30 DECEMBER 2026")
vo("f1", "So, as of the end of December. Nine hundred and twenty-five million rupees out, in four days.", "S1")
vo("f2", "Every customer refunded, by the bank. More than half of the money gone in cash. About a quarter frozen.", "S2, S3, S4")
vo("f3", "Four arrests, on the cash side. The door itself, still a mystery.", "S7, S8")
vo("f3b", "And the people who actually broke in? No names. No faces. No arrests.", "S7, S8")
vo("f4", "And if anyone offers you money to use your bank account, now you know what it's for.", "S7")
vo("f5", "It all started with one text message, about four hundred and fifty thousand rupees, that one company refused to ignore.", "S3")
vo("f6", "This is Siphon Files. Every claim in this video is sourced in the description.", None)
card("c7", 3.0, "SOURCES IN THE DESCRIPTION")

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(f"{root}/sound/ep017", exist_ok=True)
    os.makedirs(f"{root}/episodes", exist_ok=True)
    v = [dict(id=b["id"], text=b["text"], seed=1) for b in B if b["kind"] == "vo"]
    json.dump(v, open(f"{root}/sound/ep017/ep017_vo.json", "w"), indent=1)
    json.dump(B, open(f"{root}/sound/ep017/ep017_beats.json", "w"), indent=1)
    n = (len(v) + 2) // 3
    for k in range(3):
        json.dump(v[k * n:(k + 1) * n], open(f"{root}/sound/ep017/ep017_vo_part{k + 1}.json", "w"), indent=1)
    words = sum(len(b["text"].split()) for b in B if b["kind"] == "vo")
    with open(f"{root}/episodes/017-bank-of-maharashtra.md", "w") as f:
        f.write("# Ep. 017 — The Bank of Maharashtra Cyber Heist: Where Did the Money Go?\n\n")
        f.write(f"Script v1, {len(v)} lines, {words} words. Facts: research/ep017-facts.md.\n\n")
        for b in B:
            if b["kind"] == "card":
                f.write(f"\n**[CARD {b['dur']}s] {b['text']}**\n\n")
            else:
                f.write(f"- `{b['id']}` {b['text']}" + (f"  _[{b['src']}]_" if b.get("src") else "") + "\n")
    print("lines", len(v), "words", words)
