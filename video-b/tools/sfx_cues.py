"""SFX cue sheet -> normalized files in assets/sfx/n/ + tools/sfx_tags.html (embedded by gen_scenes.py).
Each cue: (picture time T in seconds, file key, level dB, why). The clip starts so its measured peak
lands one frame (1/30 s) after T. Run from video-b/:  python tools/sfx_cues.py && python tools/gen_scenes.py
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
    "room": "room-tone.mp3", "wallet": "wallet-a.mp3", "paperA": "paper-a.mp3", "paperB": "paper-b.mp3",
    "coins": "coins-a.mp3", "flip": "page-flip.mp3", "pen": "pen-short.mp3", "sthud": "soft-thud.mp3",
    "air": "soft-whoosh.mp3", "whA": "b-whoosh.mp3", "whB": "soft-whoosh.mp3", "whC": "whoosh.mp3", "whip": "b-whoosh-short.mp3",
    "dive": "b-whoosh-cinematic.mp3", "slam": "b-impact-bass-2.mp3", "thud": "impact-bass-1.mp3", "glass": "glass-ting.mp3",
    "shimmer": "b-sparkle.mp3", "popA": "pop.mp3", "popB": "b-pop.mp3", "click": "b-click.mp3", "tick": "ratchet-click.mp3",
    "key": "b-key-press.mp3", "sent": "message-sent.mp3", "riser": "riser.mp3", "coin": "coin-drop.mp3",
}

CUES = [
    # BEFORE: dry foley on a silent bed (bed level floored at -34 dB below)
    (0.05, "room", -17, "room tone under the silent open"),
    (0.45, "wallet", -16, "wallet flap opens"),
    (0.70, "paperA", -14, "receipt slides out of the wallet"),
    (1.80, "air", -22, "receipt flutters up"),
    (4.20, "whB", -22, "receipt flies off"),
    (7.20, "paperB", -18, "camera reaches the cash"), (6.40, "coins", -20, "coins come into view"),
    (8.50, "coins", -14, "Naqd pul"),
    (14.40, "flip", -14, "notebook page flips"), (15.60, "flip", -15, "page flips again"),
    (16.60, "pen", -22, "pen on the debt page"),
    (19.20, "paperB", -15, "receipt lands on the pile"), (19.20, "sthud", -22, "receipt lands"),
    (22.40, "riser", -26, "dive builds"),
    (23.95, "dive", -19, "dive into the receipt"),
    # AFTER: the music enters; UI sounds
    (24.00, "slam", -22, "receipt becomes a SARF row"), (24.00, "shimmer", -20, "mint flash"),
    (26.00, "popA", -18, "transaction list lands"), (26.50, "popB", -18, "balance replaces the wallet"),
    (27.00, "popA", -18, "Ko'p hamyonli hisob replaces the cash"), (27.50, "popB", -18, "Qarzlar nazorati replaces the notebook"),
    (31.10, "whA", -18, "cards lift off"),
    (33.60, "popA", -22, "feature 1"), (34.15, "popB", -22, "feature 2"), (34.70, "popA", -22, "feature 3"),
    (35.25, "popB", -22, "feature 4"), (35.80, "popA", -22, "feature 5"), (36.35, "popB", -22, "feature 6"),
    (34.00, "whC", -22, "orbit begins"),
    (45.70, "whB", -20, "tower drops away"),
    (46.30, "whA", -20, "donut sweeps in"),
    (49.00, "popA", -15, "Transport 34% lifts"), (49.30, "click", -18, "label lands"),
    (51.40, "whip", -16, "expense card rises"),
    (55.70, "whB", -22, "chart sinks"),
    (56.30, "tick", -24, "chip"), (56.52, "tick", -24, "chip"), (56.74, "tick", -24, "chip"),
    (56.96, "tick", -24, "chip"), (57.18, "tick", -24, "chip"), (57.40, "tick", -24, "chip"),
    (58.05, "click", -11, "Bu oy tejadimmi? pressed"),
    (58.50, "whC", -22, "other chips fall"),
    (59.00, "whip", -18, "question flies up"),
    (59.90, "sent", -16, "answer card opens"),
    (62.20, "key", -24, "thinking"), (62.60, "key", -24, "thinking"), (63.00, "key", -23, "thinking"), (63.40, "key", -22, "thinking"),
    (64.00, "thud", -12, "answer lands"), (63.95, "riser", -27, "build in the musical gap"), (64.00, "popB", -14, "answer lands"),
    (64.10, "tick", -25, "count"), (64.22, "tick", -25, "count"), (64.36, "tick", -25, "count"), (64.55, "tick", -25, "count"),
    (64.80, "tick", -25, "count"), (65.20, "tick", -24, "520 000 lands"), (65.20, "coin", -16, "520 000 lands"),
    (66.70, "whA", -20, "answer slides away"),
    (66.80, "thud", -17, "last month bar"), (67.30, "thud", -17, "this month bar"),
    (67.60, "popA", -19, "label"), (68.30, "popB", -18, "-14% label"),
    (74.40, "whB", -22, "quote"),
    (74.90, "whC", -22, "bars sink"),
    (76.90, "popA", -18, "block 1"), (77.30, "popB", -18, "block 2"), (77.70, "popA", -17, "block 3"), (78.10, "popB", -16, "block 4"),
    (80.00, "thud", -14, "logo base springs up"), (80.00, "glass", -17, "logo base"),
    (82.00, "whB", -21, "wordmark wipe"),
    (84.00, "click", -14, "CTA lands"),
    (87.75, "click", -18, "CTA pulse"), (87.75, "shimmer", -22, "CTA pulse"),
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

bed = decode(ROOT / "assets" / "audio" / "bgm-b-90s.wav")


def bed_db(t):
    i0 = int((t - 0.1) * 48000)
    w = bed[max(0, i0): i0 + int(0.25 * 48000)]
    return max(-34.0, 20 * np.log10(np.sqrt((w ** 2).mean()) + 1e-9))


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
