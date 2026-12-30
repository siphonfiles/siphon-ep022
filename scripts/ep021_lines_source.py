"""Ep. 021 — "Satoshi's $50 Billion: Why Nobody Can Touch It". Single source of truth.

Writes:
  sound/ep021/ep021_vo.json      Thomas (narration, off screen) -> tts-lines.yml
  sound/ep021/ep021_beats.json   full order: vo + cards
  episodes/021-satoshi.md        readable script
Facts: research/ep021-facts.md (S1-S13). Information date: 30 December 2026.
Nobody is named as Satoshi. Every candidate: named / claimed / denied. No investment advice. No presenter intro, no mention of AI.
"""
import json, os

B = []


def vo(i, text, src=None):
    B.append(dict(id=i, kind="vo", text=text, src=src))


def card(i, dur, text):
    B.append(dict(id=i, kind="card", dur=dur, text=text))


# ------------------------------------------------------------------ cold open
vo("t1", "On the fifth of December, at breakfast time in Europe, an alert went round the world. Satoshi's coins are moving.", "S1, S2")
vo("t2", "Fifty bitcoin, mined in December two thousand and nine, had left a wallet for the first time in almost seventeen years.", "S1")
vo("t3", "One of the biggest blockchain tracking firms had that wallet labelled as Satoshi Nakamoto's. The inventor of Bitcoin.", "S1")
vo("t4", "Within hours, the label was gone. The firm said the coins belonged to an early miner. Not to Satoshi.", "S1")
vo("t5", "It was a false alarm. But for a few hours, the whole market held its breath.", "S1, S2")
vo("t6", "Because somewhere on the blockchain sit about one point one million bitcoin. Around fifty billion dollars.", "S4")
vo("t7", "Untouched since twenty ten. Visible to anyone. And, so far, out of reach of everyone.", "S1, S4")
vo("t8", "This is the story of the money that never moved. And of everyone trying to get to it.", None)
card("c0", 2.4, "SATOSHI'S $50 BILLION: WHY NOBODY CAN TOUCH IT")

# ------------------------------------------------------------------ act 1: the coins
card("c1", 1.8, "1 · THE COINS")
vo("a1", "In January two thousand and nine, someone using the name Satoshi Nakamoto switched on the first Bitcoin computer.", "S4")
vo("a2", "Every ten minutes or so, the network created new coins. Fifty at a time. And in the first year, almost nobody else was running it.", "S4")
vo("a3", "So one machine collected most of the rewards. Block after block, day after day.", "S4")
vo("a4", "In twenty thirteen, a researcher called Sergio Demian Lerner noticed a pattern in those early blocks. A fingerprint left by one dominant miner.", "S4")
vo("a5", "It became known as the Patoshi pattern. And it pointed to around one point one million coins.", "S4")
vo("a6", "Nobody can prove they belong to Satoshi. But almost everyone who studies the blockchain believes they do.", "S4")
vo("a7", "Only one transfer from that era is famous. In January two thousand and nine, Satoshi sent ten coins to a programmer called Hal Finney.", "S5")
vo("a8", "It was the first person-to-person payment in Bitcoin's history. A test.", "S5")
vo("a9", "After that, the big pile just sat there. At today's prices, around fifty billion dollars.", "S4")
vo("a10", "That would put whoever controls it among the richest people on Earth. Without a single coin ever being spent.", "S4")

# ------------------------------------------------------------------ act 2: the man who left
card("c2", 1.8, "2 · THE MAN WHO LEFT")
vo("b1", "On the twelfth of December, twenty ten, Satoshi posted on a Bitcoin forum for the last time.", "S2")
vo("b2", "A technical note about a new version of the software. Nothing about leaving.", "S2")
vo("b3", "A few months later, in April twenty eleven, a developer called Mike Hearn received an email.", "S3")
vo("b4", "It said: I've moved on to other things. It's in good hands with Gavin and everyone.", "S3")
vo("b5", "And then, silence. For more than fifteen years.", "S3")
vo("b6", "No interviews. No photographs. No signed message. Not one coin from the big pile moved.", "S1, S4")
vo("b7", "Which leaves three possibilities. The person is gone. The keys are gone. Or both are still out there, waiting.", "S6")
vo("b8", "Nobody knows which. And that uncertainty is exactly what makes the fortune so strange.", "S6")

# ------------------------------------------------------------------ act 3: the pretenders
card("c3", 1.8, "3 · THE NAMES")
vo("k1", "Because if you can't find the owner, people will try to name one.", "S12")
vo("k2", "In twenty fourteen, Newsweek put a Californian engineer called Dorian Nakamoto on its cover. He said he had nothing to do with it.", "S11")
vo("k3", "Over the years, journalists have named a long list of cryptographers and developers. Every living person named has denied it.", "S12")
vo("k4", "Two of the names, Hal Finney and Len Sassaman, died before the theories about them appeared. No keys were ever shown.", "S12")
vo("k5", "In April, a New York Times investigation pointed at a British cryptographer, Adam Back. He denied it.", "S6")
vo("k6", "This month, a viral post named another developer, David Schwartz. He denied it too. And the streamer it was credited to said the post was fake.", "S12")
vo("k7", "Only one man ever tried to prove it in court.", "S10")
vo("k8", "An Australian computer scientist called Craig Wright said for years that he was Satoshi.", "S10")
vo("k9", "In twenty twenty-four, a High Court judge in London ruled that he was not. That he had not written the Bitcoin paper.", "S10")
vo("k10", "The judge found that Wright had lied extensively and repeatedly, and forged documents on a grand scale.", "S10")
vo("k11", "Later that year, he kept making the claim in new lawsuits. He was given a twelve-month prison sentence, suspended for two years.", "S10")
vo("k12", "And there's a simple test that none of them has ever passed. Move one coin from the early blocks. Or sign one message with the original keys.", "S12")
vo("k13", "No one has.", "S12")

# ------------------------------------------------------------------ act 4: the court
card("c4", 1.8, "4 · THE COURT")
vo("d1", "If nobody claims the coins, can somebody else take them?", "S7")
vo("d2", "In twenty twenty-six, someone tried. In a New York courtroom.", "S7")
vo("d3", "A plaintiff calling himself Noah Doe, with two small companies from Wyoming, asked a judge to give them more than thirty-nine thousand old Bitcoin addresses.", "S7")
vo("d4", "Inside those addresses: about three point seven million coins. Including, by Galaxy Research's count, the ones linked to Satoshi.", "S7")
vo("d5", "Their argument was New York's law on lost property. The same kind of law that covers a wallet left on a train.", "S7")
vo("d6", "They said they had found the coins, reported them to the police, and nobody had come forward. So now the coins should be theirs.", "S7")
vo("d7", "In their filing, they valued each address at under ten dollars.", "S7")
vo("d8", "A lawyer who owns bitcoin, Ian Cohen, stepped in, unpaid, to argue against it.", "S7")
vo("d9", "His point was simple. Mere inactivity, no matter how long, is not abandonment.", "S7")
vo("d10", "In June, the judge paused the case.", "S7")
vo("d11", "And then the blockchain answered for itself. Dozens of the so-called lost addresses started moving coins.", "S7")
vo("d12", "In July, the plaintiffs quietly dropped forty-four of them. Their owners had clearly never lost anything.", "S7")
vo("d13", "As far as public filings show, the case is still unresolved. And not one coin has changed hands because of it.", "S7")

# ------------------------------------------------------------------ act 5: the code
card("c5", 1.8, "5 · THE CODE")
vo("e1", "The court can't reach the coins. But there's a second threat. And this one doesn't need a judge.", "S13")
vo("e2", "Bitcoin is protected by a kind of maths that today's computers can't break.", "S13")
vo("e3", "A big enough quantum computer, in theory, one day, could.", "S13")
vo("e4", "And Satoshi's coins sit in the oldest kind of address. The kind that shows its public key to the whole world.", "S13")
vo("e5", "Nobody can break them today. But if that day ever comes, the biggest prize on the blockchain is sitting in plain sight.", "S13")
vo("e6", "So in June, the founder of Binance, Changpeng Zhao, floated an idea on a podcast.", "S8")
vo("e7", "Upgrade Bitcoin to resist quantum computers. Give everyone six to twelve months to move their coins. And if Satoshi's coins still don't move, the community could decide to freeze them.", "S8")
vo("e8", "He said it was not his decision. But the idea split the Bitcoin world.", "S8")
vo("e9", "For some, freezing anyone's coins breaks the one promise Bitcoin makes. For others, leaving fifty billion dollars to the first quantum thief is worse.", "S8, S9")
vo("e10", "There is already a draft proposal, called BIP three six one, that would end the old signatures after a deadline. It's a draft. Nothing has been adopted.", "S9")
vo("e11", "And on the third of December, nine well-known Bitcoin developers made post-quantum signatures their top priority. With first drafts due by the end of January.", "S9")
vo("e12", "Whether any of it is adopted is up to the people who run Bitcoin. Not to them. And not to Satoshi.", "S9")

# ------------------------------------------------------------------ act 6: the last move
card("c6", 1.8, "6 · THE LAST MOVE")
vo("h1", "Which brings us back to the fifth of December.", "S1")
vo("h2", "The coins that moved that morning were not Satoshi's. But they came from the same era.", "S1")
vo("h3", "Since the third of December, more than a hundred and thirty early fifty-coin rewards had moved. Most of them, the trackers said, from one early miner.", "S1")
vo("h4", "Someone from those first years still had the keys. Seventeen years later.", "S1")
vo("h5", "And that is what makes people wonder about the big pile.", "S6")
vo("h6", "On the twentieth of December, Adam Back wrote that he thinks Satoshi will move the coins. The idea that he's dead, or burned his keys, he called pure speculation.", "S6")
vo("h7", "A day later, he called his own prediction speculation too.", "S6")
vo("h8", "But he pointed to twenty twenty-seven, when a safer address type could arrive, as a kind of test.", "S6")
vo("h9", "If the coins are ever going to move, that may be the moment.", "S6")
vo("h10", "If they move, the world learns that someone still holds the keys.", "S6")
vo("h11", "If they don't, the question gets harder. Freeze them, or leave them to whoever breaks the lock first.", "S8, S9")

# ------------------------------------------------------------------ status
card("c7a", 2.4, "STATUS · 30 DECEMBER 2026")
vo("f1", "So, as of the end of December. About one point one million bitcoin, linked to Satoshi by a pattern in the oldest blocks.", "S4")
vo("f2", "Untouched since twenty ten, according to the trackers.", "S1")
vo("f3", "One man who claimed them was ruled a fraud by a court. Every other person named has denied it.", "S10, S12")
vo("f4", "A lawsuit that tried to take them has stalled. A plan to freeze them is still only a debate.", "S7, S8")
vo("f5", "And the only person who can settle all of it has not said a word since twenty eleven.", "S3")
vo("f6", "Fifty billion dollars. In plain sight. And nobody can touch it.", "S4")
vo("f7", "This is Siphon Files. Every claim in this video is sourced in the description.", None)
card("c7", 3.0, "SOURCES IN THE DESCRIPTION")

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(f"{root}/sound/ep021", exist_ok=True)
    os.makedirs(f"{root}/episodes", exist_ok=True)
    v = [dict(id=b["id"], text=b["text"], seed=1) for b in B if b["kind"] == "vo"]
    json.dump(v, open(f"{root}/sound/ep021/ep021_vo.json", "w"), indent=1)
    json.dump(B, open(f"{root}/sound/ep021/ep021_beats.json", "w"), indent=1)
    n = (len(v) + 2) // 3
    for k in range(3):
        json.dump(v[k * n:(k + 1) * n], open(f"{root}/sound/ep021/ep021_vo_part{k + 1}.json", "w"), indent=1)
    words = sum(len(b["text"].split()) for b in B if b["kind"] == "vo")
    with open(f"{root}/episodes/021-satoshi.md", "w") as f:
        f.write("# Ep. 020 — Where Did 1MDB's $4.5 Billion Go?\n\n")
        f.write(f"Script v1, {len(v)} lines, {words} words. Facts: research/ep021-facts.md.\n\n")
        for b in B:
            if b["kind"] == "card":
                f.write(f"\n**[CARD {b['dur']}s] {b['text']}**\n\n")
            else:
                f.write(f"- `{b['id']}` {b['text']}" + (f"  _[{b['src']}]_" if b.get("src") else "") + "\n")
    print("lines", len(v), "words", words)
