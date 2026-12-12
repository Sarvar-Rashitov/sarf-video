#!/usr/bin/env bash
# Video C "Bir kun SARF bilan" music edit, 60 s, beat-aligned (120 BPM).
set -euo pipefail
cd "$(dirname "$0")/.."
SRC=assets/audio/source/bgm-original-endless-sunrise.mp4
OUT=video-c/assets/audio
mkdir -p "$OUT"
# video 0-20 track 16.09-36.09 (main groove from its downbeat: the hook hits at once)
# video 20-30 track 112.197-122.197 (breakdown: the "so what" beat)
# video 30-50 track 128.197-148.197 (the drop: SARF enters)
# video 50-60 track 266.197-276.197 (the real ending; final hit ~57.8)
FC="[0:a]aresample=48000,atrim=16.09:36.09,asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st=19.99:d=0.01[a1];
[0:a]aresample=48000,atrim=112.197:122.197,asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st=9.99:d=0.01[a2];
[0:a]aresample=48000,atrim=128.197:148.197,asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st=19.99:d=0.01[a3];
[0:a]aresample=48000,atrim=266.197:276.197,asetpts=PTS-STARTPTS,afade=t=in:d=0.01,apad=whole_dur=10[a4];
[a1][a2][a3][a4]concat=n=4:v=0:a=1,atrim=0:60"
J=$(ffmpeg -hide_banner -nostats -i "$SRC" -filter_complex "$FC,loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
M=$(echo "$J" | python -c "import sys,json;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -v error -y -i "$SRC" -filter_complex "$FC,loudnorm=I=-16:TP=-1.5:LRA=11:linear=true:$M,aresample=48000" -ac 2 "$OUT/bgm-c-60s.wav"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/bgm-c-60s.wav"
