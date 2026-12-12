"""Prepare Sarf promo assets from public/ into assets/ (re-runnable).

Outputs:
  assets/brand/   logo transparent PNG (mark, wordmark, full), logo SVG
  assets/screens/ phone screens at 1080x2340 (19.5:9), web pages at 1920 wide
  assets/ui/      single UI cards cut out of screens at 2x-ready size, for 3D layers
"""
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
OUT = ROOT / "assets"
SHOTS = PUB / "project-screenshots"
PHONE_W, PHONE_H = 1080, 2340

for d in ("brand", "screens/app", "screens/android", "screens/web", "ui"):
    (OUT / d).mkdir(parents=True, exist_ok=True)


def lanczos(img, w, h):
    return img.resize((w, h), Image.LANCZOS)


def sharpen(img):
    a = np.asarray(img).astype(np.float32)
    blur = cv2.GaussianBlur(a, (0, 0), 1.0)
    return Image.fromarray(np.clip(a * 1.35 - blur * 0.35, 0, 255).astype(np.uint8))


# ---------- logo ----------
logo = Image.open(PUB / "assets/logo.jpg").convert("RGB")
a = np.asarray(logo).astype(np.float32)
# alpha from distance to white, soft edge
dist = (255 - a).max(axis=2)
alpha = np.clip((dist - 12) * 255 / 60, 0, 255).astype(np.uint8)
rgba = np.dstack([a.astype(np.uint8), alpha])
# un-premultiply against white so edges keep true colour
af = alpha[..., None].astype(np.float32) / 255
rgb = np.where(af > 0.01, (a - 255 * (1 - af)) / np.maximum(af, 0.01), 0)
rgba[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
full = Image.fromarray(rgba, "RGBA")
ys, xs = np.where(alpha > 20)
full = full.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
W, H = full.size
# wordmark "SARF" is the dark band at the bottom; split by the empty row gap
rows = (np.asarray(full)[..., 3] > 20).any(axis=1)
gap = [i for i in range(int(H * 0.6), H) if not rows[i]]
split = gap[0] if gap else int(H * 0.75)
mark = full.crop((0, 0, W, split))
word = full.crop((0, split, W, H))
word = word.crop(word.getbbox())
mark = mark.crop(mark.getbbox())
for name, im in (("logo-full", full), ("logo-mark", mark), ("logo-wordmark", word)):
    big = lanczos(im, im.width * 3, im.height * 3)
    big.save(OUT / f"brand/{name}.png")

# vector trace for 3D extrusion: one path per colour layer
src = np.asarray(logo).astype(np.int16)
layers = {
    "mint": ((src[..., 1] > 200) & (src[..., 0] < 120)),
    "teal": ((src[..., 1] > 120) & (src[..., 1] <= 200) & (src[..., 0] < 80)),
    "ink": ((src.max(axis=2) < 110)),
}
colours = {}
paths = []
for key, m in layers.items():
    m = cv2.morphologyEx(m.astype(np.uint8) * 255, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    colours[key] = "#%02x%02x%02x" % tuple(int(v) for v in np.median(src[m > 0], axis=0)[:3])
    cnts, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    d = ""
    for c in cnts:
        if cv2.contourArea(c) < 30:
            continue
        c = cv2.approxPolyDP(c, 0.8, True).reshape(-1, 2)
        d += "M" + " L".join(f"{x},{y}" for x, y in c) + "Z "
    paths.append(f'  <path id="{key}" fill="{colours[key]}" fill-rule="evenodd" d="{d.strip()}"/>')
(OUT / "brand/logo.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 640">\n' + "\n".join(paths) + "\n</svg>\n",
    encoding="utf-8",
)
print("logo colours", colours)

# ---------- phone screens ----------
# Privacy: these show a real Telegram ID / username and internal admin stats; keep them out.
EXCLUDE = {"Screenshot_20261212-100048.jpg", "Screenshot_20261212-100057.jpg"}

app_files = sorted(SHOTS.glob("-2147483648_*.jpg"))
app_names = ["dashboard", "transactions", "add-transaction", "analytics-trend", "analytics-income",
             "analytics-expense", "ai-advisor", "profile-services", "ai-health", "what-if",
             "debts", "debt-history", "new-debt", "debt-stats", "settings", "premium"]
screens = {}
for f, name in zip(app_files, app_names):
    im = Image.open(f).convert("RGB")
    body = sharpen(lanczos(im, PHONE_W, round(PHONE_W * 1280 / 649)))  # 1080x2130
    top = np.asarray(body)[:6].reshape(-1, 3).mean(axis=0).astype(np.uint8)
    canvas = Image.new("RGB", (PHONE_W, PHONE_H), tuple(int(v) for v in top))
    canvas.paste(body, (0, PHONE_H - body.height))  # status-bar room on top
    canvas.save(OUT / f"screens/app/{name}.png")
    screens[name] = (canvas, PHONE_H - body.height)

android = {
    "Screenshot_20261212-102621.jpg": "splash",
    "Screenshot_20261212-102701.jpg": "voice-input",
    "Screenshot_20261212-102715.jpg": "qr-scanner",
    "telegram-bot/Screenshot_20261212-100031.jpg": "tg-welcome",
    "telegram-bot/Screenshot_20261212-100050.jpg": "tg-ai-advisor",
    "telegram-bot/Screenshot_20261212-100053.jpg": "tg-transactions",
}
for rel, name in android.items():
    if Path(rel).name in EXCLUDE:
        continue
    im = Image.open(SHOTS / rel).convert("RGB")
    big = sharpen(lanczos(im, PHONE_W, round(PHONE_W * im.height / im.width)))  # 1080x2418
    big.crop((0, big.height - PHONE_H, PHONE_W, big.height)).save(OUT / f"screens/android/{name}.png")
    screens[name] = (big, 0)

web_names = ["hero", "compare", "persona", "ask", "alerts", "cash-gaps", "voice", "features", "pricing"]
webs = {}
for f, name in zip(sorted((SHOTS / "web-site").glob("*.png")), web_names):
    im = Image.open(f).convert("RGB").crop((0, 0, 1897, 866))
    im = sharpen(lanczos(im, 1920, round(1920 * 866 / 1897)))
    im.save(OUT / f"screens/web/{name}.png")
    webs[name] = im

# ---------- UI cards for 3D layers ----------
# boxes in the 1080x2130 app body (x0, y0, x1, y1); the 1080x2340 screen adds the top offset
APP = {
    "balance-card": ("dashboard", (40, 355, 1000, 905)),
    "freedom-chart": ("dashboard", (40, 1070, 1040, 1880)),
    "transaction-list": ("transactions", (40, 465, 1045, 1890)),
    "add-transaction": ("add-transaction", (40, 400, 1045, 1730)),
    "trend-chart": ("analytics-trend", (40, 195, 1045, 1600)),
    "income-breakdown": ("analytics-income", (40, 195, 1045, 1900)),
    "expense-breakdown": ("analytics-expense", (40, 195, 1045, 1900)),
    "ai-forecast": ("ai-advisor", (40, 200, 1045, 1425)),
    "services-grid": ("profile-services", (20, 570, 1060, 1700)),
    "health-score": ("ai-health", (40, 455, 1040, 1405)),
    "what-if": ("what-if", (40, 465, 1040, 1660)),
    "new-debt": ("new-debt", (35, 285, 1045, 1845)),
    "settings-list": ("settings", (40, 195, 1040, 1535)),
    "premium": ("premium", (35, 285, 1045, 1840)),
}
for name, (scr, (x0, y0, x1, y1)) in APP.items():
    img, off = screens[scr]
    img.crop((x0, y0 + off, x1, y1 + off)).save(OUT / f"ui/{name}.png")

# android/telegram boxes in the 1080x2418 full image
DROID = {
    "splash-icon": ("splash", (250, 820, 830, 1640)),
    "voice-orb": ("voice-input", (110, 330, 970, 1620)),
    "tg-welcome-bubble": ("tg-welcome", (40, 380, 940, 1910)),
    "tg-advisor-bubble": ("tg-ai-advisor", (30, 600, 940, 1550)),
    "tg-transactions-bubble": ("tg-transactions", (30, 300, 945, 1900)),
}
for name, (scr, box) in DROID.items():
    screens[scr][0].crop(box).save(OUT / f"ui/{name}.png")

# web boxes in the 1920x876 image
# web boxes in the 1897 px source, scaled to the 1920 px copy
WEB = {
    "web-headline": ("hero", (218, 205, 1080, 780)),
    "web-phone": ("hero", (1215, 160, 1580, 832)),
    "web-compare": ("compare", (430, 355, 1468, 818)),
    "web-alerts": ("alerts", (295, 398, 1605, 710)),
    "web-cash-gaps": ("cash-gaps", (295, 348, 1605, 636)),
    "web-pricing": ("pricing", (368, 166, 992, 852)),
    "web-pricing-phone": ("pricing", (1130, 206, 1466, 805)),
    "web-features": ("features", (306, 116, 1606, 852)),
}
s = 1920 / 1897
for name, (scr, box) in WEB.items():
    im = webs[scr]
    x0, y0, x1, y1 = (round(v * s) for v in box)
    im.crop((max(0, x0), max(0, y0), min(x1, im.width), min(y1, im.height))).save(OUT / f"ui/{name}.png")

print("done")
