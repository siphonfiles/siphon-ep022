"""Ep. 019 — "Where Did OneCoin's $4 Billion Go?". Single source of truth.

Writes:
  sound/ep019/ep019_vo.json      Thomas (narration, off screen) -> tts-lines.yml
  sound/ep019/ep019_beats.json   full order: vo + cards
  episodes/019-onecoin.md        readable script
Facts: research/ep019-facts.md (S1-S14). Information date: 30 December 2026.
Ignatova: charged, never tried. Her death: unconfirmed report only. No presenter intro, no mention of AI.
"""
import json, os

B = []


def vo(i, text, src=None):
    B.append(dict(id=i, kind="vo", text=text, src=src))


def card(i, dur, text):
    B.append(dict(id=i, kind="card", dur=dur, text=text))


# ------------------------------------------------------------------ cold open
vo("t1", "August 2014. Two people are planning a new cryptocurrency. One of them writes an email about how it should end.", "S2")
vo("t2", "She calls it the exit strategy. And the first option on her list is this.", "S2")
vo("t3", "Take the money and run, and blame someone else.", "S1, S2")
vo("t4", "Three years later, she got on a flight from Sofia to Athens, and she was never seen again.", "S8")
vo("t5", "By then, people around the world had put more than four billion dollars into her coin.", "S9")
vo("t6", "So far, American prosecutors have about forty million of it ready to give back. Roughly one dollar in every hundred.", "S9")
vo("t7", "This is the story of where the rest went.", None)
card("c0", 2.4, "WHERE DID ONECOIN'S $4 BILLION GO?")

# ------------------------------------------------------------------ act 1: the coin
card("c1", 1.8, "1 · THE COIN")
vo("a1", "The woman who wrote that email was Ruja Ignatova. Doctor Ruja, on stage. The Cryptoqueen, to her fans.", "S3, S8")
vo("a2", "She had a doctorate in law, and a company in Sofia, Bulgaria, called OneCoin.", "S1, S15")
vo("a3", "Her co-founder was a Swedish British salesman named Sebastian Greenwood.", "S3")
vo("a4", "The pitch was simple. Bitcoin had made early buyers rich. OneCoin would be the next one. Some called it the Bitcoin killer.", "S3")
vo("a5", "You didn't buy the coin directly. You bought an education package, and the coins came with it.", "S2")
vo("a6", "And then you were paid for bringing in the next buyer. And the one after that.", "S3")
vo("a7", "On a screen, your coins grew. The price only ever seemed to go one way.", "S2")
vo("a8", "But a real cryptocurrency keeps a public record that anyone can check. OneCoin didn't have one.", "S1, S3")
vo("a9", "Prosecutors say the price was simply set by the company. In one email, she talked about simulating ups and downs, to look real.", "S2")
vo("a10", "Privately, the founders had a name for their product. Trashy coin.", "S2")
vo("a10b", "In another email, she put it even more plainly. They weren't really mining anything. They were just telling people things.", "S16")
vo("a11", "Nobody could trace their money. And nobody could spend a single coin on anything.", "S1")

# ------------------------------------------------------------------ act 2: the money machine
card("c2", 1.8, "2 · THE MONEY MACHINE")
vo("b1", "None of that slowed it down. It ran on people recruiting people. Friends selling to friends. Families selling to families.", "S3")
vo("b2", "Then came the big events. Ruja on stage, under the lights, promising a coin that would change the world.", "S3")
vo("b3", "In just two years, from late 2014 to late 2016, the company took in more than four billion dollars.", "S14")
vo("b4", "According to the court filings, nearly three billion of that was counted as profit.", "S14")
vo("b5", "Greenwood alone took a cut of the sales every month. By the end, about three hundred million dollars.", "S3")
vo("b5b", "In one message to her brother, Greenwood called the people buying the coin idiots.", "S17")
vo("b6", "Millions of people. Real money in. Numbers on a screen out.", "S3")
vo("b7", "And a promise that, any day now, the coin would be listed on a real exchange, where you could finally sell it.", "S3")
vo("b7c", "Inside, one of her emails set out the goals for the price. Always close the day high. Build confidence.", "S2")
vo("b8", "That day never came.", "S3")
vo("b9", "Because you can't list a coin that doesn't really exist.", "S1")
vo("b9b", "In 2014 she had written to Greenwood that this might not be something to be proud of. Except in private, she added, when they made the money.", "S17")

# ------------------------------------------------------------------ act 3: the vanishing
card("c3", 1.8, "3 · THIRTEEN DAYS")
vo("k1", "By 2017, investigators in several countries were closing in.", "S8")
vo("k1b", "In India, police had already arrested eighteen people for selling it.", "S16")
vo("k2", "On the twelfth of October, a court in New York quietly charged Ruja Ignatova with fraud and money laundering. The charges were sealed.", "S8")
vo("k3", "The FBI believes she may have been tipped off.", "S8")
vo("k4", "Thirteen days later, on the twenty-fifth, she boarded an ordinary budget flight from Sofia to Athens.", "S8")
vo("k5", "She landed. And that is the last confirmed sighting of her.", "S8")
vo("k6", "No arrest. No body. No bank transfer anyone could follow. She just stopped.", "S8")
vo("k7", "Back in Sofia, her company kept selling. Her younger brother, Konstantin, stepped up to run it.", "S7")
vo("k8", "He told investors the coin was real, and that a public launch was coming. Prosecutors later said none of that was true.", "S7")
vo("k9", "The coins kept going on sale. The money kept coming in.", "S7")
vo("k10", "And the question the rest of this video is about is simple. Where did it all go?", None)

# ------------------------------------------------------------------ act 4: following the money
card("c4", 1.8, "4 · FOLLOWING THE MONEY")
vo("d1", "Most of it, nobody can point to. But some trails were followed all the way to a courtroom.", "S4")
vo("d2", "The biggest runs through a man named Mark Scott. A partner at a large American law firm.", "S4")
vo("d3", "In 2016, he set up a set of investment funds in the British Virgin Islands. He called them the Fenero funds.", "S4")
vo("d4", "On paper, the money inside came from wealthy European families.", "S4")
vo("d5", "In reality, according to the jury, it was about four hundred million dollars of OneCoin money.", "S4")
vo("d6", "The funds made the money look like a respectable investment. Then it moved on.", "S4")
vo("d7", "Scott was paid more than fifty million dollars for it.", "S4")
vo("d8", "He bought a yacht. Luxury cars. Houses by the sea.", "S4")
vo("d8b", "A fifty-seven-foot yacht. Homes on Cape Cod. All paid for, prosecutors said, with Ruja's money.", "S4")
vo("d9", "A second trail. A businessman named Gilbert Armenta. Her former boyfriend.", "S5")
vo("d10", "He admitted laundering about three hundred million dollars of OneCoin money.", "S5")
vo("d11", "A third. The company's own head of legal and compliance, the person meant to keep it honest.", "S6")
vo("d12", "Prosecutors say she arranged the transfer of a hundred and ten million dollars.", "S6")
vo("d12b", "And when Scott was arrested in 2018, prosecutors say she panicked, and started burning documents.", "S6")
vo("d13", "And then there were the homes. Two flats in London, registered to the woman who had vanished.", "S12")
vo("d14", "Add up the amounts named in these court cases, and you reach about a billion dollars.", "S3, S4, S5, S6")
vo("d15", "Out of more than four.", "S9")

# ------------------------------------------------------------------ act 5: the courtroom
card("c5", 1.8, "5 · THE PEOPLE LEFT BEHIND")
vo("e1", "The people around her were not so lucky.", None)
vo("e2", "Greenwood was arrested at his home on a Thai island in 2018. He pleaded guilty.", "S3")
vo("e3", "In 2023, a judge in New York gave him twenty years in prison, and ordered him to forfeit three hundred million dollars.", "S3")
vo("e3b", "I destroyed my life, he told the court, and caused irreparable harm to many others.", "S3")
vo("e4", "Mark Scott was convicted at trial. In 2024, he got ten years.", "S4")
vo("e4b", "Prosecutors had asked for seventeen.", "S4")
vo("e5", "Gilbert Armenta. Five years. The head of compliance. Four.", "S5, S6")
vo("e6", "Her brother cooperated with prosecutors, and testified against Scott. He walked free with the time he had already served.", "S7")
vo("e7", "And the victims? Prosecutors said most of them would probably never get any of their money back.", "S3")
vo("e8", "In April this year, the Justice Department finally opened a claims process. About forty million dollars, for people who bought between 2014 and 2019.", "S9")
vo("e9", "In Germany, prosecutors sold the two London flats. About ten million euros, set aside for victims.", "S12")
vo("e10", "Fifty million, give or take. Against four billion.", "S9, S12")

# ------------------------------------------------------------------ act 6: where is she
card("c6", 1.8, "6 · WHERE IS SHE?")
vo("h1", "Which leaves the one person who knows where the rest is.", None)
vo("h2", "In 2022, the FBI put Ruja Ignatova on its Ten Most Wanted list. Only the eleventh woman in the list's history.", "S8")
vo("h2b", "Europol had already added her to Europe's most wanted list that spring.", "S18")
vo("h3", "Two years later, the American government raised the reward to five million dollars.", "S8")
vo("h3b", "The FBI says she may be travelling on a German passport. To the Emirates, to Russia, to Germany, to Greece, or somewhere in Eastern Europe.", "S8")
vo("h4", "Germany has filed its own charges. So has Bulgaria. Both cases are waiting for a defendant who isn't there.", "S11, S13")
vo("h5", "There's a darker theory. In 2023, a Bulgarian investigative outlet published police documents claiming she was killed in 2018.", "S10")
vo("h6", "But the documents were unsigned. The source was reportedly drunk. And no authority has ever confirmed it.", "S10")
vo("h7", "As of this video, the FBI still lists her as wanted. Alive, as far as the law is concerned.", "S8")
vo("h8", "Maybe she's living somewhere under a new name. Maybe she's gone. Nobody can say.", "S8, S10")
vo("h9", "And wherever she is, the missing billions are somewhere too.", None)

# ------------------------------------------------------------------ ending
card("c7a", 2.4, "STATUS · 30 DECEMBER 2026")
vo("f1", "So, as of the end of December. More than four billion dollars in.", "S9")
vo("f2", "Roughly a billion traced in court. About fifty million on its way back to victims.", "S3, S4, S9, S12")
vo("f3", "Her partner, the lawyer, the ex-boyfriend and the compliance chief, all sentenced. Her brother, free. And the founder, missing for more than nine years.", "S3, S4, S5, S6, S7, S8")
vo("f4", "And an email from 2014, which laid out the plan before the first coin was ever sold.", "S2")
vo("f5", "Take the money. Run. Blame someone else.", "S1, S2")
vo("f6", "Nine years on, only one part of that plan is certain. She ran.", "S8")
vo("f7", "This is Siphon Files. Every claim in this video is sourced in the description.", None)
card("c7", 3.0, "SOURCES IN THE DESCRIPTION")

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(f"{root}/sound/ep019", exist_ok=True)
    os.makedirs(f"{root}/episodes", exist_ok=True)
    v = [dict(id=b["id"], text=b["text"], seed=1) for b in B if b["kind"] == "vo"]
    json.dump(v, open(f"{root}/sound/ep019/ep019_vo.json", "w"), indent=1)
    json.dump(B, open(f"{root}/sound/ep019/ep019_beats.json", "w"), indent=1)
    n = (len(v) + 2) // 3
    for k in range(3):
        json.dump(v[k * n:(k + 1) * n], open(f"{root}/sound/ep019/ep019_vo_part{k + 1}.json", "w"), indent=1)
    words = sum(len(b["text"].split()) for b in B if b["kind"] == "vo")
    with open(f"{root}/episodes/019-onecoin.md", "w") as f:
        f.write("# Ep. 019 — Where Did OneCoin's $4 Billion Go?\n\n")
        f.write(f"Script v1, {len(v)} lines, {words} words. Facts: research/ep019-facts.md.\n\n")
        for b in B:
            if b["kind"] == "card":
                f.write(f"\n**[CARD {b['dur']}s] {b['text']}**\n\n")
            else:
                f.write(f"- `{b['id']}` {b['text']}" + (f"  _[{b['src']}]_" if b.get("src") else "") + "\n")
    print("lines", len(v), "words", words)
