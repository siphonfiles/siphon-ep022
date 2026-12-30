"""Ep. 018 — "ATM Jackpotting: The New Way to Rob a Bank". Single source of truth.

Writes:
  sound/ep018/ep018_vo.json      Thomas (narration, off screen) -> tts-lines.yml
  sound/ep018/ep018_beats.json   full order: vo + cards
  episodes/018-atm-jackpotting.md  readable script
Facts: research/ep018-facts.md (S1-S11). Information date: 30 December 2026.
Nobody named; "charged / prosecutors allege". No technical how-to. No presenter intro, no mention of AI in the video.
"""
import json, os

B = []


def vo(i, text, src=None):
    B.append(dict(id=i, kind="vo", text=text, src=src))


def card(i, dur, text):
    B.append(dict(id=i, kind="card", dur=dur, text=text))


# ------------------------------------------------------------------ cold open
vo("t1", "March, this year. A bank in Glendale, Wisconsin. Two men pull up to its cash machine.", "S2")
vo("t2", "Neither of them puts in a card. Neither of them types a PIN.", "S2")
vo("t3", "One of them opens the front of the machine with a key. The screen goes black. Then it starts again, as if nothing happened.", "S2")
vo("t4", "They drive away. About an hour later, they come back.", "S2")
vo("t5", "And the machine starts handing them money. Stack after stack. One of them fans the notes out and takes a selfie.", "S2")
vo("t5b", "Two men, a key, and about an hour.", "S2")
vo("t6", "Roughly a hundred and ten thousand dollars. Nobody's account was touched. Nobody's card was stolen.", "S2, S1")
vo("t6b", "The FBI has a name for this. It calls it a new way to rob a bank. And last year, it happened more than seven hundred times.", "S2, S1")
card("c0", 2.4, "ATM JACKPOTTING")

# ------------------------------------------------------------------ act 1: the machine
card("c1", 1.8, "1 · THE MACHINE IN THE WALL")
vo("a1", "To understand how this works, you have to forget what a cash machine looks like from the outside.", None)
vo("a2", "Inside, it's really three things. A safe full of notes. A mechanism that counts them out. And an ordinary computer.", "S1")
vo("a3", "Many of them run Windows. The same kind of system that might be on your desk.", "S1")
vo("a4", "When you put your card in, that computer asks your bank one question: is this person allowed to have the money?", "S1")
vo("a5", "If the bank says yes, the computer tells the mechanism how many notes to count.", "S1")
vo("a5b", "Engineers call that layer of orders XFS. It's a shared standard, so machines from different makers understand the same commands.", "S1")
vo("a6", "The safe is built to stop a crowbar. The weak point is the conversation between the computer and the cash.", "S1")
vo("a7", "Because the mechanism doesn't check who's asking. It just counts.", "S1")
vo("a8", "So if someone else is giving the orders, the bank never gets asked at all.", "S1")
vo("a8b", "No card. No account. No transaction for anyone to dispute. Just a machine doing what it was told.", "S1")

# ------------------------------------------------------------------ act 2: the stage
card("c2", 1.8, "2 · THE SHOW IN LAS VEGAS")
vo("b1", "The idea isn't new. In the summer of 2010, a security researcher named Barnaby Jack walked onto a stage in Las Vegas.", "S5")
vo("b2", "It was Black Hat, one of the biggest hacking conferences in the world. Beside him, two ordinary cash machines.", "S5")
vo("b2b", "He had tried to give the same talk a year earlier. It was pulled at the last minute, after an ATM maker objected.", "S5")
vo("b3", "He didn't touch the safe. He didn't pick a lock.", "S5")
vo("b4", "One of the machines, he reached from somewhere else entirely, over a network.", "S5")
vo("b5", "The screen lit up with a single word. Jackpot. A little tune started playing.", "S5")
vo("b6", "And the machines began to spit out money, in front of the whole room.", "S5")
vo("b7", "He wasn't stealing. He was warning the industry.", "S5")
vo("b7b", "The two makers whose machines he used had already fixed the flaws he showed.", "S5")
vo("b8", "His message was simple: these machines trust whatever is talking to them.", "S5")
vo("b9", "Barnaby Jack died in 2013. By then, the warning had already left the conference hall.", "S5, S6")

# ------------------------------------------------------------------ act 3: it arrives
card("c3", 1.8, "3 · FROM A STAGE TO THE STREET")
vo("k1", "That same year, 2013, security researchers found something new on cash machines in Mexico.", "S6")
vo("k2", "A piece of malware. They called it Ploutus, after the Greek god of wealth.", "S6")
vo("k3", "Once it was on a machine, the cash mechanism answered to it instead of the bank.", "S6, S1")
vo("k3b", "A later version could be told to pay out by a text message, sent from a phone.", "S6")
vo("k4", "For almost five years after that, there wasn't a single confirmed case in the United States.", "S7")
vo("k5", "Then, in January 2018, the US Secret Service sent a quiet warning to American banks.", "S7")
vo("k6", "The attacks had crossed the border. For the first time, cash machines in the United States had been emptied this way.", "S7")
vo("k6b", "According to the warning, the crews dressed as ATM technicians. Nobody looks twice at a man fixing a cash machine.", "S7")
vo("k6c", "To anyone walking past, the screen just said the machine was out of service.", "S7")
vo("k6d", "And in earlier attacks, the alert said, the notes came out at forty every twenty-three seconds.", "S7")
vo("k6e", "The cash went into a large bag. Then the technicians came back to collect their equipment.", "S7")
vo("k6f", "In those first American cases, the Secret Service said, more than a million dollars was taken.", "S7")
vo("k7", "The method needed one thing the stage show didn't. Somebody had to stand at the machine.", "S7, S1")
vo("k8", "Which is exactly what the camera in Glendale shows.", "S2")
vo("k9", "Not a hacker in a dark room on the other side of the world. Two men in a car park, with a key.", "S2")

# ------------------------------------------------------------------ act 4: the numbers
card("c4", 1.8, "4 · SEVEN HUNDRED TIMES")
vo("d1", "In February this year, the FBI put out an alert to banks across the country.", "S1")
vo("d2", "Since 2020, one thousand nine hundred jackpotting attacks had been reported in the United States.", "S1")
vo("d3", "More than seven hundred of them happened in 2025 alone.", "S1")
vo("d4", "That one year cost banks more than twenty million dollars.", "S1")
vo("d4b", "Across the cases it has brought since 2021, the Justice Department puts the losses at roughly forty million dollars.", "S4")
vo("d5", "In the FBI's words, the cash can come out in minutes. And often, nobody notices until it's gone.", "S1")
vo("d6", "A week after Glendale, in Greenfield, another town near Milwaukee, about two hundred and thirty thousand dollars came out of another bank's machine.", "S2")
vo("d6b", "Nobody has said whether the two were connected.", "S2")
vo("d7", "In Texas, across one county, more than two hundred and thirty-six thousand dollars went the same way.", "S10")
vo("d8", "On New Year's Eve 2025, prosecutors say, a machine in Norwich, Connecticut was hit too.", "S9")
vo("d9", "And here's the part people get wrong. If you used one of those machines, your money was never in danger.", "S10, S1")
vo("d10", "Jackpotting doesn't take money from accounts. It takes it from the machine. The bank, or the small business that owns the machine, pays.", "S10")
vo("d10b", "Which is also why most people have never heard of it.", None)

# ------------------------------------------------------------------ act 5: the crews
card("c5", 1.8, "5 · THE CREWS")
vo("e1", "So who is doing this?", None)
vo("e2", "In a courthouse in Nebraska, federal prosecutors have been building the biggest case of its kind.", "S3, S4")
vo("e3", "By February, ninety-three people had been charged.", "S3")
vo("e3b", "It started with fifty-four in December 2025. Then thirty-one more in January. Then six more.", "S3, S4")
vo("e4", "The Justice Department links the case to a Venezuelan gang that the US government has designated a terrorist organisation.", "S3")
vo("e5", "According to the indictments, the crews travelled in groups, with several vehicles.", "S4")
vo("e6", "They'd look at a bank or a credit union first. Where the machine stood. What kind of alarm it had.", "S4")
vo("e7", "Then, prosecutors allege, they opened the machine and put the malware on it.", "S4")
vo("e8", "The losses to the banks in that case, so far: more than six million dollars.", "S3")
vo("e8b", "And at least one point seven million more that they tried to take and didn't get.", "S3")
vo("e9", "Each attempt, according to the Justice Department, cost the bank more than a hundred thousand dollars.", "S3")
vo("e10", "The charges include bank fraud, bank burglary and damage to computers.", "S3")
vo("e11", "The maximum sentences run from twenty years to three hundred and thirty-five.", "S3")
vo("e11b", "It isn't only Nebraska. Earlier this year, two men were arrested in Augusta, Maine, after what prosecutors call an attempted jackpotting.", "S9")
vo("e12", "None of this has been proven in court yet. These are charges. Every one of them is presumed innocent.", "S3")

# ------------------------------------------------------------------ act 6: the defence
card("c6", 1.8, "6 · CLOSING THE DOOR")
vo("h1", "So why is a trick from a 2010 conference still working?", None)
vo("h2", "Because the weakness isn't a bug in one machine. It's in how these machines are built.", "S1")
vo("h2b", "Back in 2018, the Secret Service's advice was blunt. Machines still running Windows XP were the easiest targets. Update them.", "S7")
vo("h3", "The FBI's advice to banks reads almost like a list of what's been left open.", "S1")
vo("h4", "Locks you can't simply buy online. An alarm when the service door opens and nobody was due.", "S1")
vo("h5", "Sensors for vibration and heat. Cameras that keep their footage.", "S1")
vo("h6", "Encrypt the computer inside. Check, every time it starts, that it's still the computer the bank installed.", "S1")
vo("h7", "And if anything looks wrong, shut the machine down before it pays out.", "S1")
vo("h7b", "Train the people who service the machines to notice when something is off. And tell the other banks what you've seen.", "S1")
vo("h8", "None of that is new technology. It's the same idea Barnaby Jack showed on stage. Don't trust whatever is talking to you.", "S1, S5")
vo("h9", "If you ever see someone with the front of a cash machine open, and no bank van in sight, that's worth a call.", "S1")

# ------------------------------------------------------------------ ending
card("c7a", 2.4, "STATUS · 30 DECEMBER 2026")
vo("f1", "So, as of the end of December. Nineteen hundred attacks in the United States since 2020.", "S1")
vo("f2", "More than twenty million dollars in a single year. Ninety-three people charged in one case alone.", "S1, S3")
vo("f3", "No customer accounts emptied. Just the machines.", "S10")
vo("f4", "And in Glendale, the men from the video? In the reports we found, nobody has been charged for it yet.", "S2")
vo("f5", "Somewhere, there's a selfie with a fan of banknotes. Taken in front of a camera that recorded every second.", "S2")
vo("f6", "This is Siphon Files. Every claim in this video is sourced in the description.", None)
card("c7", 3.0, "SOURCES IN THE DESCRIPTION")

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(f"{root}/sound/ep018", exist_ok=True)
    os.makedirs(f"{root}/episodes", exist_ok=True)
    v = [dict(id=b["id"], text=b["text"], seed=1) for b in B if b["kind"] == "vo"]
    json.dump(v, open(f"{root}/sound/ep018/ep018_vo.json", "w"), indent=1)
    json.dump(B, open(f"{root}/sound/ep018/ep018_beats.json", "w"), indent=1)
    n = (len(v) + 2) // 3
    for k in range(3):
        json.dump(v[k * n:(k + 1) * n], open(f"{root}/sound/ep018/ep018_vo_part{k + 1}.json", "w"), indent=1)
    words = sum(len(b["text"].split()) for b in B if b["kind"] == "vo")
    with open(f"{root}/episodes/018-atm-jackpotting.md", "w") as f:
        f.write("# Ep. 018 — ATM Jackpotting: The New Way to Rob a Bank\n\n")
        f.write(f"Script v1, {len(v)} lines, {words} words. Facts: research/ep018-facts.md.\n\n")
        for b in B:
            if b["kind"] == "card":
                f.write(f"\n**[CARD {b['dur']}s] {b['text']}**\n\n")
            else:
                f.write(f"- `{b['id']}` {b['text']}" + (f"  _[{b['src']}]_" if b.get("src") else "") + "\n")
    print("lines", len(v), "words", words)
