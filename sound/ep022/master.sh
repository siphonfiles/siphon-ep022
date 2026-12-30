#!/bin/bash
# Master ep. 017: mix -> compressor -> two-pass loudnorm (-14 LUFS, TP -1.5) -> AAC stereo.
# usage: bash sound/ep022/master.sh <voice_dir> [out.m4a]
# (the 4x Python limiter of ep. 012 took >15 min on this length; ffmpeg's loudnorm with a true-peak ceiling is used instead)
set -e
OUT="${2:-ep022_audio.m4a}"
python3 sound/ep022/ep022_mix.py "$1" /tmp/ep022_mix.wav
ffmpeg -y -loglevel error -i /tmp/ep022_mix.wav -af "acompressor=threshold=-26dB:ratio=3:attack=8:release=150:knee=4:makeup=1" /tmp/ep022_comp.wav
J=$(ffmpeg -hide_banner -i /tmp/ep022_comp.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -loglevel error -i /tmp/ep022_comp.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,alimiter=limit=0.84:level=false" -ar 48000 -ac 2 -c:a aac -b:a 256k "$OUT"
ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2
