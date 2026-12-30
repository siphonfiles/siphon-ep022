"""Description for ep. 016 with chapter times read from the timeline. -> episodes/publish/016-description.txt"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep016_full.timeline.json")))
st = {b["id"]: b["start"] for b in tl["beats"]}
def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"
CH = [(0, "The alarm nobody followed"), (st["c1"], "The quiet days"), (st["c2"], "The way in"),
      (st["c3"], "Inside the vault"), (st["c4"], "The hunt"), (st["c5"], "Who pays"),
      (st["c6"], "Status as of December 2026")]
intro = ("Over Christmas 2025, thieves drilled into the vault of a Sparkasse savings bank in Gelsenkirchen-Buer, Germany, and broke open more than 3,000 safe deposit boxes. "
         "A fire alarm went off on the Saturday morning; police and firefighters came, found nothing wrong, and left. Police now put the loss at more than €150 million. "
         "One year later, nobody has been arrested. We go through what is known: the route from the car park, the drilled wall, the boxes opened between 10:45 and 14:44, "
         "what the thieves left behind, the Audi on fake plates, the expert report on the vault's security, and the customers suing the bank.")
src = """Sources
[S1] BBC News, "The spectacular multimillion-euro heist nobody noticed" (January 2026)
[S2] AFP, statements by North Rhine-Westphalia interior minister Herbert Reul to a state parliament committee (January 2026), reported by Al Jazeera and The News
[S3] Associated Press, "Thieves drill into a German bank vault and steal tens of millions of euros' worth of property" (30 December 2025)
[S4] dpa, "Ein Jahr nach dem Sparkassen-Coup: Täter über alle Berge?" (27 December 2026), via Stuttgarter Zeitung
[S5] ZDFheute, "Sparkasse Gelsenkirchen: War das Sicherheitssystem überholt?" (December 2026), reporting the VdS expert report first described by Der Spiegel
[S6] dpa via web.de, "Vorwürfe, offene Fragen" (December 2026): the 83-page VdS report
[S7] ZDF, "Aktenzeichen XY… ungelöst" (9 December 2026) and "Aktenzeichen XY… Update" (16 December 2026)
[S8] Reuters via Insurance Journal, "Lawsuits Filed by Victims of Spectacular German Bank Heist" (28 January 2026)
[S9] dpa via Tagesspiegel, "Millionen-Coup von Gelsenkirchen: 120 zusätzliche Ermittler" (22 January 2026)"""
tail = """All images are illustrations; the route, the timings and the diagrams on screen are reconstructions for illustration. No real people and no police images are shown.
Nobody has been charged. The loss figure is the police estimate. The bank disputes the criticism of its security, and the court cases are ongoing.
Figures are as of the date this video was made (30 December 2026). AI tools helped create this video.

Hinweise an die Kripo Gelsenkirchen: 0209 / 365 81 12

#heist #truecrime #germany"""
with open(os.path.join(ROOT, "episodes/publish/016-description.txt"), "w") as f:
    f.write(intro + "\n\nChapters\n" + "\n".join(f"{mmss(t)} {n}" for t, n in CH) + "\n\n" + src + "\n\n" + tail + "\n")
print(open(os.path.join(ROOT, "episodes/publish/016-description.txt")).read()[:700])
