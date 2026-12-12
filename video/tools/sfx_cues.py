"""SFX cue sheet -> normalized files in assets/sfx/n/ + tools/sfx_tags.html (embedded by gen_scenes.py).
Each cue: (picture time T in seconds, file key, level dB, why). The clip starts so its measured peak
lands one frame (1/30 s) after T. Run from video/:  python tools/sfx_cues.py && python tools/gen_scenes.py
"""
from pathlib import Path
import subprocess
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "sfx"
OUT = SRC / "n"
OUT.mkdir(exist_ok=True)
FRAME = 1 / 30
PEAK_DBFS = -3.0  # every file normalized to this sample peak; level below is applied as data-volume

FILES = {
    "air": "soft-whoosh.mp3",
    "blip": "b-key-press.mp3",
    "glass": "glass-ting.mp3",
    "thud": "impact-bass-1.mp3",
    "whA": "b-whoosh.mp3",
    "whB": "soft-whoosh.mp3",
    "whC": "whoosh.mp3",
    "whip": "b-whoosh-short.mp3",
    "coin": "coin-drop.mp3",
    "riser": "riser.mp3",
    "tick": "ratchet-click.mp3",
    "click": "b-click.mp3",
    "popA": "pop.mp3",
    "popB": "b-pop.mp3",
    "shimmer": "b-sparkle.mp3",
    "sent": "message-sent.mp3",
    "dive": "b-whoosh-cinematic.mp3",
    "slam": "b-impact-bass-2.mp3",
}

CUES = [
    (0.40, "air", -22, "orb appears"),
    (1.00, "blip", -20, "voice bubble"),
    (4.00, "glass", -14, "orb collapses into the coin"),
    (6.00, "thud", -18, "coin hits card 1"), (6.00, "glass", -18, "coin hits card 1"),
    (8.00, "thud", -18, "coin hits card 2"), (8.00, "glass", -19, "coin hits card 2"),
    (10.00, "thud", -18, "coin hits card 3"), (10.00, "glass", -18, "coin hits card 3"),
    (6.55, "whA", -22, "card 1 falls"), (8.55, "whB", -22, "card 2 falls"), (10.55, "whC", -22, "card 3 falls"),
    (12.00, "coin", -16, "coin lands in the app icon"),
    (16.00, "riser", -18, "portal push into the drop"),
    (16.05, "whip", -14, "phone swings open"), (16.00, "thud", -17, "phone swings open"),
    (16.70, "tick", -24, "layer lifts"), (17.00, "tick", -25, "layer lifts"),
    (20.00, "click", -14, "coin presses +"),
    (21.05, "popA", -18, "row lands"), (21.55, "popB", -18, "row lands"),
    (28.05, "shimmer", -22, "scan line sweeps"),
    (29.00, "glass", -16, "receipt read"),
    (30.20, "whB", -18, "Add Transaction springs out"),
    (38.10, "whA", -20, "income card fans out"), (38.60, "whC", -20, "expense card fans out"),
    (40.00, "click", -16, "coin taps expense"),
    (44.17, "whip", -12, "whip-tilt to Telegram"),
    (46.00, "sent", -18, "question sent"),
    (47.50, "popB", -18, "answer arrives"),
    (48.00, "popA", -14, "320 000 so'm lands"),
    (54.10, "thud", -22, "alert card lands"), (55.10, "thud", -22, "alert card lands"), (56.10, "thud", -21, "alert card lands"),
    (56.00, "coin", -14, "420 000 so'm tejaldi"),
    (58.25, "whB", -20, "new debt card"),
    (63.90, "dive", -16, "dive into the gauge"),
    (62.60, "tick", -25, "needle creeps"), (63.00, "tick", -24, "needle creeps"), (63.35, "tick", -23, "needle creeps"), (63.65, "tick", -22, "needle creeps"),
    (64.00, "popB", -12, "94 Excellent"), (64.00, "thud", -15, "94 Excellent"),
    (66.00, "tick", -26, "count"), (66.10, "tick", -26, "count"), (66.22, "tick", -26, "count"), (66.36, "tick", -26, "count"),
    (66.55, "tick", -26, "count"), (66.80, "tick", -26, "count"), (67.15, "tick", -26, "count"), (67.60, "tick", -25, "count lands"),
    (70.15, "whA", -22, "what-if card"),
    (74.00, "thud", -16, "verb: tushunadi"), (76.00, "thud", -16, "verb: hisoblaydi"), (78.00, "thud", -19, "verb: maslahat beradi"),
    (80.00, "slam", -10, "riser into impact: coin into the logo"), (80.00, "coin", -15, "coin into the logo"),
    (80.55, "popA", -18, "bar 1"), (81.05, "popB", -18, "bar 2"), (81.55, "popA", -17, "bar 3"), (82.05, "popB", -16, "bar 4"),
    (83.35, "whB", -22, "wordmark wipe"),
    (84.00, "click", -16, "CTA lands"),
]


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", "48000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


meta = {}
for key, fn in FILES.items():
    src = SRC / fn
    x = decode(src)
    peak = float(np.abs(x).max())
    n = 960
    r = np.sqrt((x[: len(x) // n * n].reshape(-1, n) ** 2).mean(1))
    pk_t = float(np.argmax(r) * 0.02 + 0.01)
    gain_db = PEAK_DBFS - 20 * np.log10(peak + 1e-9)
    dst = OUT / f"{key}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", f"volume={gain_db:.2f}dB,aresample=48000",
                    "-ac", "2", str(dst)], check=True)
    i0 = max(0, int((pk_t - 0.05) * 48000))
    def body_of(arr):
        w = arr[i0:i0 + int(0.15 * 48000)]
        return 20 * np.log10(np.sqrt((w ** 2).mean()) + 1e-9)
    lift = max(0.0, min(12.0, -14.0 - body_of(x * 10 ** (gain_db / 20))))  # transient-heavy hits get up to +12 dB into the limiter
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af",
                    f"volume={gain_db + lift:.2f}dB,alimiter=limit=0.708:attack=1:release=40:level=disabled,aresample=48000",
                    "-ac", "2", str(dst)], check=True)
    body_db = body_of(decode(dst))
    meta[key] = (pk_t, len(x) / 48000, body_db)

bed = decode(ROOT / "assets" / "audio" / "bgm-90s.wav")


def bed_db(t):
    i0 = int((t - 0.1) * 48000)
    w = bed[max(0, i0): i0 + int(0.25 * 48000)]
    return 20 * np.log10(np.sqrt((w ** 2).mean()) + 1e-9)


# level column -> dB relative to the music bed at that moment: -14 (accent) = +5 dB over, -26 (texture) = -7 dB
lanes = []
tags = []
for i, (T, key, db, why) in enumerate(sorted(CUES, key=lambda c: c[0])):
    pk, dur, body = meta[key]
    rel = db + 19
    vol = round(min(0.71, 10 ** ((bed_db(T) + rel - body) / 20)), 3)
    start = max(0.0, round(T + FRAME - pk, 3))
    end = start + dur
    lane = next((j for j, e in enumerate(lanes) if e <= start), None)
    if lane is None:
        lanes.append(end); lane = len(lanes) - 1
    else:
        lanes[lane] = end
    tags.append(f'      <audio id="sfx{i:02d}" class="clip" src="assets/sfx/n/{key}.wav" data-start="{start}" data-duration="{round(dur, 3)}" '
                f'data-track-index="{11 + lane}" data-volume="{vol}" data-audio-group="mix"></audio><!-- {T:.2f} {why} -->')
(ROOT / "tools" / "sfx_tags.html").write_text("\n".join(tags) + "\n", encoding="utf-8")
print(len(tags), "cues on", len(lanes), "lanes")
for k, (pk, d, bd) in meta.items():
    print(f"  {k:8s} peak {pk:.2f}s  dur {d:.2f}s  body {bd:.1f} dB")
