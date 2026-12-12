#!/usr/bin/env bash
# Video B "Ko'rinmas pullar" music edit, 90 s, beat-aligned (120 BPM).
#   video 0-8     silence (foley only)
#   video 8-62    track 0.09-54.09   (quiet intro; main groove enters at video 24.0 = track 16.09)
#   video 62-84   track 174.193-196.193 (one-bar gap, slam at video 64.0)
#   video 84-90   track 268.197-274.197 (the track's real ending, final hit ~87.75)
set -euo pipefail
cd "$(dirname "$0")/.."
SRC=assets/audio/source/bgm-original-endless-sunrise.mp4
OUT=video-b/assets/audio
mkdir -p "$OUT"
FC="aevalsrc=0:c=stereo:s=48000:d=8[s0];
[0:a]aresample=48000,atrim=0.09:54.09,asetpts=PTS-STARTPTS,afade=t=in:d=1.5,afade=t=out:st=53.99:d=0.01[a1];
[0:a]aresample=48000,atrim=174.193:196.193,asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st=21.99:d=0.01[a2];
[0:a]aresample=48000,atrim=268.197:274.197,asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st=5.2:d=0.8[a3];
[s0][a1][a2][a3]concat=n=4:v=0:a=1,atrim=0:90"
J=$(ffmpeg -hide_banner -nostats -i "$SRC" -filter_complex "$FC,loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
M=$(echo "$J" | python -c "import sys,json;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -v error -y -i "$SRC" -filter_complex "$FC,loudnorm=I=-16:TP=-1.5:LRA=11:linear=true:$M,aresample=48000" -ac 2 "$OUT/bgm-b-90s.wav"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/bgm-b-90s.wav"
