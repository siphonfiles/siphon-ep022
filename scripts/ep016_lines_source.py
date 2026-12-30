"""Ep. 016 — "Germany's Christmas Bank Heist: One Year Later" (Sparkasse Gelsenkirchen-Buer). Single source of truth.

Writes:
  sound/ep016/ep016_vo.json      Thomas (narration, off screen) -> tts-lines.yml
  sound/ep016/ep016_beats.json   full order: vo + cards
  episodes/016-gelsenkirchen.md  readable script
Facts: research/ep016-facts.md (S1-S9). Information date: 30 December 2026.
Nobody is charged: no suspects named, no "insider" claim, the bank's position stated as the bank's.
No presenter intro, no mention of AI in the video.
"""
import json, os

B = []


def vo(i, text, src=None):
    B.append(dict(id=i, kind="vo", text=text, src=src))


def card(i, dur, text):
    B.append(dict(id=i, kind="card", dur=dur, text=text))


# ------------------------------------------------------------------ cold open
vo("t1", "At six in the morning, on the Saturday after Christmas, a fire alarm went off inside a savings bank in the German city of Gelsenkirchen.", "S1")
vo("t2", "Police and twenty firefighters arrived. No smoke. No smell of fire. No damage.", "S1, S2")
vo("t3", "The vault was behind a locked roll shutter. Nobody got past it. They called it a false alarm, and they left.", "S1, S2")
vo("t4", "Four and a half hours later, according to the bank's own system, the first safe deposit box was broken open.", "S1, S2")
vo("t5", "By the time anyone looked inside, almost every box in the vault was empty. More than three thousand of them.", "S1, S5")
vo("t6", "Police now put the loss at more than a hundred and fifty million euros.", "S5")
vo("t6b", "That was a year ago. Nobody has been arrested. Nobody has been named. So who were they, and where did the money go?", "S4")
card("c0", 2.4, "ONE YEAR LATER")

# ------------------------------------------------------------------ act 1: the quiet days
card("c1", 1.8, "1 · THE QUIET DAYS")
vo("a1", "The branch sits in Buer, a district in the north of Gelsenkirchen. Next door, a multi-storey car park.", "S1")
vo("a2", "Christmas Eve, 2025, fell on a Wednesday. The bank closed for the holidays, and then for the weekend.", "S4")
vo("a3", "For a few days, almost nobody had a reason to go near the basement.", "S4")
vo("a4", "Inside that basement were three thousand two hundred and fifty safe deposit boxes.", "S1")
vo("a5", "People kept cash there. Gold. Jewellery. Family things. Some kept their whole savings.", "S3, S8")
vo("a5b", "Almost no one tells the bank what is inside a box. That is the point of a box. Only the owner knows.", "S4")
vo("a6", "One retired customer had kept the money from selling a flat in there. Almost four hundred thousand euros, according to the lawyer.", "S8")
vo("a7", "Under the standard insurance, each box was covered for ten thousand three hundred euros.", "S1, S4")
vo("a8", "Remember that number.", None)
vo("a8b", "Because what happened next turned on two things. What was really in those boxes. And whether anyone could prove it.", None)

# ------------------------------------------------------------------ act 2: the way in
card("c2", 1.8, "2 · THE WAY IN")
vo("b1", "The thieves didn't come through the front door. They came from the car park.", "S1")
vo("b2", "An emergency exit between the garage and the bank had been tampered with, investigators believe, so it no longer closed properly.", "S1, S2")
vo("b3", "From there, they got past several security systems, down to an archive room in the basement.", "S1")
vo("b3b", "Officials think they may have come close to being caught, shortly before they reached the vault. They weren't.", "S1")
vo("b4", "They blocked the lock of the archive door with silicone.", "S4")
vo("b5", "And on the other side of the archive wall was the vault.", "S1")
vo("b6", "With a heavy industrial drill, they bored a hole about forty centimetres wide, straight through the concrete.", "S1, S4")
vo("b7", "Then they crawled through.", "S1")
vo("b8", "At some point, a fire alarm was triggered. Possibly by the thieves themselves.", "S1")
vo("b9", "That was the alarm on Saturday morning. The one everyone heard, and nobody followed into the vault.", "S1, S2")
vo("b10", "North Rhine-Westphalia's interior minister later explained why. Police had no right to search the bank without a warrant. It was a matter for the fire brigade.", "S1, S2")
vo("b10b", "Officers looked around, saw nothing wrong, and went back to their day. That, he said, was not unusual.", "S2")

# ------------------------------------------------------------------ act 3: inside
card("c3", 1.8, "3 · INSIDE THE VAULT")
vo("k1", "According to the bank's computer, the first box was opened at ten forty-five on Saturday morning.", "S2")
vo("k2", "The last one it recorded, at two forty-four in the afternoon.", "S2")
vo("k3", "Whether they really opened almost every box in four hours, or the system simply stopped counting, is still not clear.", "S2")
vo("k3b", "Either way, by Sunday, the work was done.", "S1, S2")
vo("k4", "That night, witnesses saw several men in the car park stairwell, carrying big bags.", "S1")
vo("k5", "And they did not take everything.", "S4")
vo("k6", "They left Rolex watches behind. Watches with serial numbers can be traced.", "S4")
vo("k7", "They left silver bars. Too heavy. They even left bundles of cash.", "S4")
vo("k8", "What they wanted was what disappears easily. Money that can't be traced. Gold that can be melted.", "S4")
vo("k9", "Before leaving, they sprayed ammonia and chlorine, and emptied fire extinguishers across the room.", "S4")
vo("k10", "And they left false clues. Tufts of hair, reportedly, laid down to mislead.", "S4")
vo("k11", "On Monday, at two minutes to four in the morning, another fire alarm went off.", "S1")
vo("k12", "This time, firefighters got into the vault. More than half a million items lay scattered across the floor.", "S1")
vo("k12b", "Papers, photographs, coins, letters. Many of them soaked by water and chemicals.", "S1")

# ------------------------------------------------------------------ act 4: the hunt
card("c4", 1.8, "4 · THE HUNT")
vo("d1", "That day, about two hundred customers were standing outside the bank, asking what was left of their boxes.", "S1")
vo("d2", "The police chief called it one of the biggest criminal cases in the history of the state.", "S1")
vo("d2b", "Its first estimate of the loss was anywhere between ten and ninety million euros. Within months, that number had climbed.", "S3, S5")
vo("d3", "At its peak, nearly three hundred officers worked on it. Twelve, thirteen hours a day. Seven days a week.", "S4")
vo("d3b", "In January alone, a hundred and twenty more investigators were added to the team.", "S9")
vo("d4", "They had cameras. Masked men. One wearing bright green gloves.", "S4")
vo("d5", "A black Audi R S 6, and a white Mercedes van. Both on fake plates.", "S1, S4")
vo("d6", "One of those plates came from a car stolen in Hanover, more than two hundred kilometres away.", "S1")
vo("d7", "Investigators collected about three hundred usable traces. Fingerprints. Shoe prints. Hair.", "S4")
vo("d8", "They sorted and catalogued some fifty thousand recovered items, one by one, so customers could claim back what was theirs.", "S4")
vo("d8b", "Customers had to come in by appointment, look at photographs, and point. That ring. That box. That envelope.", "S4")
vo("d9", "In December, the case went on German television's most famous manhunt show.", "S7")
vo("d10", "Police showed new photos of the Audi. Its sport rims. Its red seat belts.", "S4, S7")
vo("d11", "Viewers called in to say these were special options, configured by hand. Somebody had ordered that exact car.", "S7")
vo("d11b", "A car like that isn't picked from a showroom. It's built to order, option by option.", "S7")
vo("d12", "Police are still asking: who configured it?", "S7")
vo("d12b", "The state's interior minister had already listed the questions in public. How did they know where the vault was? Why did nobody hear the drill? Was the security simply too weak?", "S2")

# ------------------------------------------------------------------ act 5: who pays
card("c5", 1.8, "5 · WHO PAYS")
vo("e1", "So where did the money go? So far, nobody outside the gang knows.", "S4")
vo("e2", "A criminologist told the German news agency the chances are low without a breakthrough. Gold is probably melted down. Cash is almost impossible to follow.", "S4")
vo("e3", "Which leaves a second question. Who pays for it?", None)
vo("e4", "The bank says it was a victim too, and that its vault was secured to the recognised state of the art.", "S5, S8")
vo("e5", "It has handed back the contents of almost a thousand boxes, and paid out the ten thousand three hundred euros in more than seven hundred cases.", "S4")
vo("e6", "But for people who kept far more than that, it's not even close.", "S4, S8")
vo("e6b", "One claim in court is about forty-nine thousand euros. Another, about four hundred thousand. The insurance pays ten thousand three hundred.", "S4")
vo("e7", "Dozens of customers have sued. Thirty-three cases are waiting at the court in Essen. Their lawyer says up to a hundred more are coming.", "S4")
vo("e8", "Then, a few days before the anniversary, came a report.", "S5")
vo("e9", "Eighty-three pages, written for the Gelsenkirchen police by experts linked to the insurance industry.", "S5, S6")
vo("e9b", "It was commissioned by the police themselves, to answer one question. Was this vault protected the way a vault should be?", "S5")
vo("e10", "According to Der Spiegel, which has seen it, the vault had no separate electronic intrusion alarm. Its outer walls weren't monitored.", "S5")
vo("e11", "There were no vibration sensors that would have sounded while the drill was still in the wall.", "S5")
vo("e12", "And the surveillance had not changed, the report says, since January nineteen ninety-eight.", "S5")
vo("e13", "The bank says it hasn't seen the report. It firmly rejects the claim that its systems weren't updated.", "S5")
vo("e14", "The court cases are paused until a court-appointed expert gives a separate opinion.", "S4")
vo("e14b", "Almost a year after the break-in, about thirty bank staff are still working on the aftermath. The bank calls it a process with no end date.", "S4")
card("c6", 3.2, "STATUS AS OF 30 DECEMBER 2026")

# ------------------------------------------------------------------ ending
vo("f1", "So, one year later. More than three thousand boxes opened. A loss police put at over a hundred and fifty million euros.", "S5")
vo("f2", "Three hundred traces. One Audi. A pair of green gloves.", "S4")
vo("f3", "No arrests. And no public trace of the loot.", "S4")
vo("f3b", "Hundreds of families who still don't know if they'll see their savings again.", "S4")
vo("f4", "The investigator in charge of the evidence says he's almost certain they hold traces of the thieves, and that one day there will be an arrest. He won't say when.", "S4")
vo("f5", "Until then, it all comes back to one Saturday morning. An alarm that rang, a shutter nobody opened, and a vault that was already being emptied.", "S1, S2")
vo("f6", "This is Siphon Files. Every claim in this video is sourced in the description.", None)
card("c7", 3.0, "SOURCES IN THE DESCRIPTION")

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(f"{root}/sound/ep016", exist_ok=True)
    os.makedirs(f"{root}/episodes", exist_ok=True)
    v = [dict(id=b["id"], text=b["text"], seed=1) for b in B if b["kind"] == "vo"]
    json.dump(v, open(f"{root}/sound/ep016/ep016_vo.json", "w"), indent=1)
    json.dump(B, open(f"{root}/sound/ep016/ep016_beats.json", "w"), indent=1)
    n = (len(v) + 2) // 3
    for k in range(3):
        json.dump(v[k * n:(k + 1) * n], open(f"{root}/sound/ep016/ep016_vo_part{k + 1}.json", "w"), indent=1)
    words = sum(len(b["text"].split()) for b in B if b["kind"] == "vo")
    with open(f"{root}/episodes/016-gelsenkirchen.md", "w") as f:
        f.write("# Ep. 015 — The $6.3 Billion Binance Hack: Where Did the Money Go?\n\n")
        f.write(f"Script v1, {len(v)} lines, {words} words. Facts: research/ep016-facts.md.\n\n")
        for b in B:
            if b["kind"] == "card":
                f.write(f"\n**[CARD {b['dur']}s] {b['text']}**\n\n")
            else:
                f.write(f"- `{b['id']}` {b['text']}" + (f"  _[{b['src']}]_" if b.get("src") else "") + "\n")
    print("lines", len(v), "words", words)
