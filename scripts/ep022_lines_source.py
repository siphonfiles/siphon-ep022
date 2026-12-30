"""Ep. 022 — "The $15 Billion Bitcoin Seizure: Who Really Has the Keys?" (working title). Single source of truth.

Writes:
  sound/ep022/ep022_vo.json      Thomas (narration, off screen) -> tts-lines.yml
  sound/ep022/ep022_beats.json   full order: vo + cards
  episodes/022-chen-zhi.md       readable script
Facts: research/ep022-facts.md (S1-S12). Information date: 30 December 2026.
Chen Zhi: charged / accused / alleged; never tried in public. Prince Group denies wrongdoing.
China's claim: claimed, no verdict. How the US got the keys: not disclosed (fact). No investment advice.
No presenter intro, no mention of AI.
"""
import json, os

B = []


def vo(i, text, src=None):
    B.append(dict(id=i, kind="vo", text=text, src=src))


def card(i, dur, text):
    B.append(dict(id=i, kind="card", dur=dur, text=text))


# ------------------------------------------------------------------ cold open
vo("t1", "On the seventh of January, a man was escorted off a plane in Beijing. Chinese state television filmed every step.", "S7")
vo("t2", "Three months earlier, he had been one of the most powerful businessmen in Cambodia. An adviser to the country's leaders. A philanthropist.", "S1, S7")
vo("t3", "And three months before that, the United States had announced that it held his money. One hundred and twenty-seven thousand bitcoin.", "S1")
vo("t4", "About fifteen billion dollars. The largest forfeiture in the history of the Justice Department.", "S1")
vo("t5", "But here is the part nobody has explained. Those coins had not moved in years. Nobody had broken into a bank. Nobody had seized a laptop.", "S3, S8")
vo("t6", "So how did the American government end up holding the keys?", "S8")
vo("t7", "China has an answer. The Justice Department has another. And the man in handcuffs has a third.", "S5, S8")
vo("t8", "This is the story of the biggest pile of seized money in history. And of everyone who wants it.", None)
card("c0", 2.4, "THE $15 BILLION BITCOIN SEIZURE")

# ------------------------------------------------------------------ act 1: the prince
card("c1", 1.8, "1 · THE PRINCE")
vo("a1", "His name is Chen Zhi. Born in China, he built his fortune in Cambodia, and later held passports from several other countries.", "S1, S7")
vo("a2", "Around twenty fifteen, he founded the Prince Group. Property. Banking. Hotels. Even aviation.", "S1")
vo("a3", "Officially, it was one of the biggest companies in the country. Dozens of businesses, in more than thirty countries.", "S1")
vo("a4", "He gave millions to charity. He collected business awards. He moved in the highest circles of government.", "S7")
vo("a5", "And in London, his companies bought a one hundred million pound office tower in the City, and a twelve million pound mansion.", "S6")
vo("a5b", "Prosecutors say the money also bought yachts, private jets, luxury watches, and a Picasso, through an auction house in New York.", "S1")
vo("a6", "But American prosecutors say the real business was somewhere else.", "S1")
vo("a7", "Behind high walls and barbed wire, in compounds across Cambodia.", "S1")

# ------------------------------------------------------------------ act 2: the compounds
card("c2", 1.8, "2 · THE COMPOUNDS")
vo("b1", "According to the indictment, hundreds of workers were trafficked into these compounds and forced to run scams.", "S1")
vo("b2", "The scams are known as pig butchering. A stranger messages you. Becomes your friend. Then shows you an investment that only goes up.", "S1")
vo("b3", "Every deposit is real. Every profit on the screen is not.", "S1")
vo("b3b", "Prosecutors say one money network in Brooklyn alone handled funds from more than two hundred and fifty victims.", "S1")
vo("b4", "Prosecutors allege the compounds worked like violent labour camps. That people who caused trouble were beaten.", "S1")
vo("b5", "And that, at one point, the operation was bringing in more than thirty million dollars a day.", "S1")
vo("b6", "Chen Zhi has denied all of this. The Prince Group calls the charges false.", "S8")
vo("b7", "But money on that scale has a problem. It has to look clean.", "S1")
vo("b8", "And according to prosecutors, one of the ways to clean it was a machine that makes money out of electricity.", "S1")

# ------------------------------------------------------------------ act 3: the mine
card("c3", 1.8, "3 · THE MINE")
vo("d1", "Bitcoin mining. Rooms full of computers, competing to secure the network. The winner gets brand new coins.", "S2")
vo("d2", "Brand new coins have no history. No victim. No trail.", "S1, S8")
vo("d3", "In twenty twenty, one mining pool called LuBian controlled almost six percent of all the bitcoin mining in the world. It ran machines in China and in Iran.", "S2")
vo("d4", "The Justice Department says LuBian was part of Chen Zhi's empire. And that scam money was turned into mining, and mining into clean bitcoin.", "S1, S8")
vo("d5", "Prosecutors quote him bragging about it. The profit, he allegedly said, is considerable, because there is no cost.", "S1")
vo("d6", "By the end of twenty twenty, LuBian was sitting on well over a hundred thousand bitcoin.", "S2")
vo("d7", "And then, on the twenty-eighth of December, almost all of it disappeared.", "S2")

# ------------------------------------------------------------------ act 4: the vanishing
card("c4", 1.8, "4 · THE VANISHING")
vo("e1", "One hundred and twenty-seven thousand bitcoin left LuBian's wallets. At the time, about three and a half billion dollars.", "S2")
vo("e2", "Nobody announced it. No police report. No headline.", "S2")
vo("e3", "Years later, blockchain investigators found a likely reason. The pool's private keys had been made with a weak random number generator.", "S2, S3")
vo("e4", "Weak enough that someone with enough computing power could guess them.", "S2, S3")
vo("e5", "What LuBian did next is still written on the blockchain.", "S3")
vo("e6", "It spent tens of thousands of dollars on hundreds of tiny transactions to the thief's addresses. Each one carried the same message.", "S3")
vo("e7", "Please return our funds. We'll pay a reward.", "S3")
vo("e8", "Nobody replied. Two months later, LuBian vanished from the network.", "S3")
vo("e9", "And the coins? They didn't move. For three and a half years, they sat in the same wallets. Untouched.", "S3")
vo("e10", "Most thieves cash out. These ones just waited.", "S3, S5")

# ------------------------------------------------------------------ act 5: the keys
vo("e10b", "Whoever held those keys was in no hurry at all.", "S3")
card("c5", 1.8, "5 · WHO HAS THE KEYS")
vo("g1", "In the summer of twenty twenty-four, the coins finally moved. Not to an exchange. Just to new wallets.", "S3")
vo("g2", "In August twenty twenty-five, the tracking firm Arkham made the theft public. The biggest bitcoin hack in history, it said. Hidden for almost five years.", "S2")
vo("g3", "Two months later, on the fourteenth of October, the Justice Department announced the charges against Chen Zhi.", "S1")
vo("g4", "And it said the government already had the coins. One hundred and twenty-seven thousand, two hundred and seventy-one bitcoin. In American custody.", "S1")
vo("g4b", "The indictment listed twenty-five wallet addresses. Blockchain analysts matched them to the coins that had left LuBian.", "S3, S4")
vo("g5", "The same coins that had left LuBian in twenty twenty.", "S3, S4")
vo("g6", "The Justice Department did not explain how it got them. Or when. It has declined to say.", "S8")
vo("g7", "In November twenty twenty-five, China's national computer virus response centre published its own version.", "S5")
vo("g8", "It claimed the twenty twenty hack looked like the work of a state. Possibly the United States. Thieves, it said, stealing from thieves.", "S5")
vo("g9", "The report did not mention the scam compounds. The Justice Department maintains the seizure was lawful.", "S5, S8")
vo("g10", "And one analytics firm raised a third possibility. That an unknown hacker took the coins first, and investigators found them later.", "S3")
vo("g11", "Three versions. No proof made public for any of them.", "S3, S5, S8")

# ------------------------------------------------------------------ act 6: the handcuffs
card("c6", 1.8, "6 · THE HANDCUFFS")
vo("h1", "The same day as the charges, Washington and London sanctioned the Prince Group. More than one hundred and forty people and companies.", "S4, S6")
vo("h2", "In London, nineteen properties were frozen. The office tower. The mansion. Seventeen flats.", "S6")
vo("h2b", "Later, even a helicopter was frozen.", "S6")
vo("h3", "Chen Zhi was charged in New York. But he was not in New York.", "S1")
vo("h4", "On the sixth of January, Cambodia arrested him. It stripped him of his Cambodian citizenship. And the next day, it sent him not to America, but to China.", "S7")
vo("h5", "China's police say he will be prosecuted under Chinese law. As of the end of December, no public verdict has been announced.", "S7")
vo("h6", "And from a distance, his lawyers fight for the bitcoin in an American court.", "S8, S11")
vo("h7", "Their argument: the government has never explained how it took coins that sat still since twenty twenty, and is using frauds from later years to justify keeping them.", "S8")
vo("h8", "The Prince Group calls the whole case cover for a giant cash grab.", "S8")

# ------------------------------------------------------------------ act 7: who gets paid
card("c7", 1.8, "7 · WHO GETS PAID")
vo("k1", "So who gets the money? The people who lost it would seem like the obvious answer.", "S9")
vo("k2", "Hundreds of alleged victims hired lawyers. Lawyers for thousands of victims of Iranian terrorism filed claims as well.", "S8")
vo("k3", "In September, a federal judge in Brooklyn rejected nine victims who tried to fight for the coins.", "S9")
vo("k4", "They had lost real money. But they couldn't trace their money into these exact wallets. So, in the eyes of the court, they had no claim to them.", "S9")
vo("k5", "The judge pointed them to another door. If the government wins, victims can ask the Justice Department for a share. It's called remission. And it isn't guaranteed.", "S9, S10")
vo("k5b", "And even then, what victims receive depends on what the coins are worth when they are finally sold.", "S10")
vo("k6", "Others worry the coins could end up in America's new strategic bitcoin reserve. The order that created it makes an exception for money owed to identifiable victims.", "S8, S10")
vo("k7", "And while everyone argues, the pile keeps changing size.", "S10")
vo("k8", "In October twenty twenty-five, it was worth fifteen billion dollars. By late December twenty twenty-six, with bitcoin near fifty thousand, about six billion.", "S10, S12")
vo("k9", "Nine billion dollars of value, gone. Without a single coin being spent.", "S10, S12")

# ------------------------------------------------------------------ status
card("c8a", 2.4, "STATUS · 30 DECEMBER 2026")
vo("f1", "So, as of the end of December. One hundred and twenty-seven thousand bitcoin are held by the United States. The forfeiture is not final.", "S10, S11")
vo("f2", "Chen Zhi is held in China. He has never been tried in public. His company denies the charges.", "S7, S8")
vo("f3", "China says America stole the coins. America says it seized them lawfully. Neither has shown how the keys changed hands.", "S5, S8")
vo("f4", "The victims are still waiting for a door that may or may not open.", "S9, S10")
vo("f5", "Somewhere, someone guessed a weak key in twenty twenty. We still don't know who.", "S2, S3")
vo("f6", "And the message is still there, written into the blockchain. Please return our funds.", "S3")
vo("f7", "This is Siphon Files. Every claim in this video is sourced in the description.", None)
card("c8", 3.0, "SOURCES IN THE DESCRIPTION")

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(f"{root}/sound/ep022", exist_ok=True)
    os.makedirs(f"{root}/episodes", exist_ok=True)
    v = [dict(id=b["id"], text=b["text"], seed=1) for b in B if b["kind"] == "vo"]
    json.dump(v, open(f"{root}/sound/ep022/ep022_vo.json", "w"), indent=1)
    json.dump(B, open(f"{root}/sound/ep022/ep022_beats.json", "w"), indent=1)
    n = (len(v) + 2) // 3
    for k in range(3):
        json.dump(v[k * n:(k + 1) * n], open(f"{root}/sound/ep022/ep022_vo_part{k + 1}.json", "w"), indent=1)
    words = sum(len(b["text"].split()) for b in B if b["kind"] == "vo")
    with open(f"{root}/episodes/022-chen-zhi.md", "w") as f:
        f.write("# Ep. 022 — The $15 Billion Bitcoin Seizure (working title)\n\n")
        f.write(f"Script v1, {len(v)} lines, {words} words. Facts: research/ep022-facts.md.\n\n")
        for b in B:
            if b["kind"] == "card":
                f.write(f"\n**[CARD {b['dur']}s] {b['text']}**\n\n")
            else:
                f.write(f"- `{b['id']}` {b['text']}" + (f"  _[{b['src']}]_" if b.get("src") else "") + "\n")
    print("lines", len(v), "words", words)
