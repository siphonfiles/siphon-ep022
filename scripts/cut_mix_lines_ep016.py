"""Cut every spoken line (Thomas) out of the final ep. 013 audio for an ASR check.
Usage: python3 scripts/cut_mix_lines_ep016.py <audio.m4a> <timeline.json> <out_dir>"""
import json, os, subprocess, sys
audio, tl, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
T = json.load(open(tl))
used = {}
for b in T["beats"]:
    if b["kind"] != "vo":
        continue
    s = max(0, b["start"] - 0.15); d = b["end"] - b["start"] + 0.3
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-t", f"{d:.3f}", "-i", audio,
                    "-ac", "1", "-ar", "16000", os.path.join(out, b["id"] + ".flac")], check=True)
    used[b["id"]] = b["text"]
print(len(used), "lines cut")
json.dump(used, open(os.path.join(out, "texts.json"), "w"), indent=1)
