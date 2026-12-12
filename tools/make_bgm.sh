#!/usr/bin/env bash
# 90 s bar-aligned edit of Infraction - "Endless Sunrise" (120 BPM, bar = 2 s).
# track 112.196-196.236 -> video 0-84 (every even video second is a downbeat; drop at 16, gap 62-64, slam at 64)
# 40 ms phase-matched crossfade -> track ending 268.197 -> video 84-90 (final hit at 87.75)
# Usage: bash tools/make_bgm.sh [source]   (run from the project root)
set -euo pipefail
SRC="${1:-assets/audio/source/bgm-original-endless-sunrise.mp4}"
OUT=assets/audio
FC="[0:a]atrim=112.196:196.236,asetpts=PTS-STARTPTS[a];[0:a]atrim=268.197:276,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=0.04:c1=tri:c2=tri,atrim=0:90,afade=t=in:d=0.25,afade=t=out:st=89.2:d=0.8"
J=$(ffmpeg -hide_banner -nostats -i "$SRC" -filter_complex "$FC,loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
M=$(echo "$J" | python -c "import sys,json;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -v error -y -i "$SRC" -filter_complex "$FC,loudnorm=I=-16:TP=-1.5:LRA=11:linear=true:$M,aresample=48000" -ac 2 "$OUT/bgm-90s.wav"
ffmpeg -v error -y -i "$OUT/bgm-90s.wav" -c:a libmp3lame -b:a 320k "$OUT/bgm.mp3"
echo "wrote $OUT/bgm-90s.wav and $OUT/bgm.mp3"
