"""Writes compositions/s01..s11.html (title overlays) and index.html from one table.
Edit the table and re-run:  python tools/gen_scenes.py   (from the video/ folder)
Times are absolute seconds; they are converted to scene-local times in each file.
"""
from pathlib import Path
import html

ROOT = Path(__file__).resolve().parent.parent
A = "’"  # typographic apostrophe

# (id, start, end, [blocks])
# block: dict(kind=title|sub|bubble|cta|ctasub, text, at, out, accent=[words], hold=False (visible from frame 0))
SCENES = [
    ("s01", 0, 5, [
        dict(kind="bubble", text="Tushlik 45 ming, taksi 20 ming", at=1.0, out=3.8),
        dict(kind="title", text="Pulingiz haqida gaplashing", at=0.0, out=4.7, accent=["gaplashing"], hold=True),
    ]),
    ("s02", 5, 12, [
        dict(kind="title", text=f"Monitoring ko{A}rmaydigan pullar", at=5.4, out=11.6, accent=[f"ko{A}rmaydigan"]),
    ]),
    ("s03", 12, 18, [
        dict(kind="title", text="Sarf Finance", at=16.3, out=17.8, accent=["Sarf"]),
        dict(kind="sub", text="Aqlli moliya boshqaruvi", at=16.6, out=17.8),
    ]),
    ("s04", 18, 26, [
        dict(kind="title", text="Ayting", at=18.3, out=25.6, accent=["Ayting"]),
        dict(kind="sub", text="3 soniyada yozing", at=18.7, out=25.6),
    ]),
    ("s05", 26, 34, [
        dict(kind="title", text="Chekni skanerlang", at=26.6, out=33.6, accent=["skanerlang"]),
        dict(kind="sub", text=f"Kamerani Soliq QR chekiga yo{A}naltiring", at=27.0, out=33.6),
    ]),
    ("s06", 34, 44, [
        dict(kind="title", text=f"Ko{A}ring", at=34.4, out=43.6, accent=[f"Ko{A}ring"]),
        dict(kind="sub", text="Naqd va qarzlar ham hisobda", at=34.8, out=43.6),
    ]),
    ("s07", 44, 52, [
        dict(kind="title", text=f"So{A}rang", at=44.5, out=51.6, accent=[f"So{A}rang"]),
        dict(kind="number", text=f"320 000 so{A}m", at=48.0, out=51.6),
        dict(kind="sub", text="bu oy qahvaxonalar uchun", at=48.3, out=51.6),
    ]),
    ("s08", 52, 62, [
        dict(kind="title", text=f"U o{A}zi eslatadi", at=52.4, out=61.5, accent=["eslatadi"]),
        dict(kind="sub", text=f"Siz so{A}ramasingizdan oldin", at=52.8, out=61.5),
    ]),
    ("s09", 62, 74, [
        dict(kind="title", text="Kelgusi oylar uchun AI prognoz", at=66.2, out=73.6, accent=["AI", "prognoz"]),
    ]),
    ("s10", 74, 80, [
        dict(kind="title", text="SARF tushunadi,", at=74.0, out=79.6, accent=["SARF"]),
        dict(kind="title2", text="hisoblaydi", at=76.0, out=79.6, reserve=True),
        dict(kind="title3", text="va maslahat beradi", at=78.0, out=79.6, accent=["maslahat"], reserve=True),
    ]),
    ("s11", 80, 90, [
        dict(kind="cta", text=f"14 kun bepul sinab ko{A}rish", at=84.0, out=None),
        dict(kind="ctasub", text="Karta kerak emas · Avtomatik pul yechilmaydi", at=84.4, out=None),
    ]),
]

STYLE = """
    #root { position: absolute; inset: 0; pointer-events: none; }
    .ttl-wrap { position: absolute; left: 110px; right: 250px; bottom: 704px; display: flex; flex-direction: column; align-items: center; gap: 14px; }
    .ttl { font-family: Outfit; font-weight: 800; font-size: 86px; line-height: 1.04; letter-spacing: -0.02em; color: #06343A; text-align: center; max-width: 600px; }
    .ttl .w { display: inline-block; }
    .ttl .acc { color: #00838A; }
    .num { font-family: Outfit; font-weight: 800; font-size: 120px; line-height: 1; letter-spacing: -0.03em; color: #00838A; text-align: center; }
    .sub { font-family: Outfit; font-weight: 600; font-size: 40px; line-height: 1.15; color: rgba(6,52,58,0.78); text-align: center; }
    .sub .w { display: inline-block; }
    .bubble { position: absolute; left: 50%; top: 815px; transform: translateX(-50%); display: flex; align-items: center; gap: 18px; padding: 22px 34px 22px 26px;
      background: rgba(255,255,255,0.82); border: 2px solid rgba(255,255,255,0.95); border-radius: 44px; box-shadow: 0 18px 48px rgba(2,90,96,0.18);
      font-family: Outfit; font-weight: 700; font-size: 44px; color: #06343A; white-space: nowrap; }
    .bubble .mic { width: 56px; height: 56px; border-radius: 28px; background: #02B7BE; display: flex; align-items: center; justify-content: center; }
    .cta-wrap { position: absolute; left: 110px; right: 250px; top: 980px; display: flex; flex-direction: column; align-items: center; gap: 22px; }
    .cta { font-family: Outfit; font-weight: 800; font-size: 44px; color: #ffffff; padding: 28px 46px; border-radius: 60px;
      background: linear-gradient(180deg, #0B8E9B 0%, #036C77 100%); box-shadow: 0 20px 50px rgba(2,110,118,0.35), inset 0 2px 0 rgba(255,255,255,0.35); white-space: nowrap; }
    .ctasub { font-family: Outfit; font-weight: 600; font-size: 30px; color: rgba(6,52,58,0.8); text-align: center; max-width: 560px; }
"""

MIC = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>'


def words_html(text, accent):
    out = []
    for w in text.split(" "):
        cls = "w acc" if w.strip(",.!") in (accent or []) else "w"
        out.append(f'<span class="{cls}">{html.escape(w)}</span>')
    return " ".join(out)


def scene_file(sid, start, end, blocks):
    dur = end - start
    els, js = [], []
    wrap_items = []
    for i, b in enumerate(blocks):
        bid = f"{sid}-{b['kind']}{i}"
        at = round(b["at"] - start, 3)
        lay = 0.0 if b.get("reserve") else at  # reserved lines sit in the layout from the scene start, hidden until `at`
        out = None if b["out"] is None else round(b["out"] - start, 3)
        cdur = round((out if out is not None else dur) - lay + (0.25 if out is not None else 0), 3)
        cdur = min(cdur, round(dur - lay, 3))
        attrs = f'id="{bid}" class="clip {{cls}}" data-start="{lay}" data-duration="{cdur}"'
        k = b["kind"]
        if k == "bubble":
            els.append(f'<div {attrs.format(cls="bubble")} data-var-text-skip><span class="mic">{MIC}</span><span>{html.escape(b["text"])}</span></div>')
            js.append(f'tl.fromTo("#{bid}", {{opacity: 0, y: 24, filter: "blur(8px)"}}, {{opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out"}}, {at});')
        elif k in ("title", "title2", "title3", "sub", "number"):
            cls = "sub" if k == "sub" else ("num" if k == "number" else "ttl")
            inner = words_html(b["text"], b.get("accent"))
            wrap_items.append(f'<div {attrs.format(cls=cls)}>{inner}</div>')
            if not b.get("hold"):
                if k == "number":
                    js.append(f'tl.fromTo("#{bid}", {{opacity: 0, scale: 0.86, filter: "blur(10px)"}}, {{opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "back.out(1.6)"}}, {at});')
                else:
                    js.append(f'tl.fromTo("#{bid} .w", {{opacity: 0, filter: "blur(6px)"}}, {{opacity: 1, filter: "blur(0px)", duration: 0.13, stagger: 0.08, ease: "power2.out"}}, {at});')
        elif k == "cta":
            els.append(f'<div class="cta-wrap"><div {attrs.format(cls="cta")}>{html.escape(b["text"])} →</div>__CTASUB__</div>')
            js.append(f'tl.fromTo("#{bid}", {{opacity: 0, y: 40, scale: 0.92}}, {{opacity: 1, y: 0, scale: 1, duration: 0.6, ease: "expo.out"}}, {at});')
            js.append(f'tl.to("#{bid}", {{scale: 1.05, duration: 0.12, ease: "power2.out", yoyo: true, repeat: 1}}, {round(87.75 - start, 3)});')
        elif k == "ctasub":
            sub = f'<div {attrs.format(cls="ctasub")}>{html.escape(b["text"])}</div>'
            els = [e.replace("__CTASUB__", sub) for e in els]
            js.append(f'tl.fromTo("#{bid}", {{opacity: 0, filter: "blur(6px)"}}, {{opacity: 1, filter: "blur(0px)", duration: 0.3, ease: "power2.out"}}, {at});')
        if out is not None and k != "bubble":
            js.append(f'tl.to("#{bid}", {{opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power3.in"}}, {out});')
        elif out is not None:
            js.append(f'tl.to("#{bid}", {{opacity: 0, y: -16, filter: "blur(8px)", duration: 0.22, ease: "power3.in"}}, {out});')
    if wrap_items:
        els.append('<div class="ttl-wrap">' + "".join(wrap_items) + "</div>")
    body = "\n    ".join(e.replace(" data-var-text-skip", "") for e in els)
    jsb = "\n    ".join(js)
    extra = "    .ttl { font-size: 74px; max-width: 640px; }\n" if sid == "s10" else ""
    return f"""<template>
  <style>{STYLE}{extra}  </style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
    {body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {jsb}
    tl.set({{}}, {{}}, {dur});
    window.__timelines["{sid}"] = tl;
  </script>
</template>
"""


for sid, s, e, blocks in SCENES:
    (ROOT / "compositions" / f"{sid}.html").write_text(scene_file(sid, s, e, blocks), encoding="utf-8")

hosts = "\n".join(
    f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{s}" data-duration="{e - s}" '
    f'data-track-index="2" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 3"></div>'
    for sid, s, e, _ in SCENES
)

MASTER = '      <hf-audio-group id="mix" data-fx-chain="{&quot;version&quot;:1,&quot;nodes&quot;:[{&quot;type&quot;:&quot;gain&quot;,&quot;id&quot;:&quot;m1&quot;,&quot;label&quot;:&quot;Master trim to -14 LUFS&quot;,&quot;params&quot;:{&quot;gain&quot;:1.8}},{&quot;type&quot;:&quot;truepeak&quot;,&quot;id&quot;:&quot;m2&quot;,&quot;label&quot;:&quot;Master true-peak limiter&quot;,&quot;params&quot;:{&quot;ceiling&quot;:-3,&quot;lookahead&quot;:3,&quot;release&quot;:80}}]}"></hf-audio-group>'
SFX = (ROOT / "tools" / "sfx_tags.html").read_text(encoding="utf-8") if (ROOT / "tools" / "sfx_tags.html").exists() else ""

INDEX = f"""<!doctype html>
<html lang="uz">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #CFF7EF; }}
      #root {{ position: relative; width: 1080px; height: 1920px; font-family: Outfit; }}
      #floor {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 2;
        background: linear-gradient(180deg, rgba(207,247,239,0) 0%, rgba(207,247,239,0) 50%, rgba(196,245,236,0.88) 57%, rgba(176,240,230,0.97) 62%, #9BE9DF 78%, #7FE0D6 100%); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="90" data-width="1080" data-height="1920" data-fps="30">
      <div id="world" data-composition-id="world" data-composition-src="compositions/world.html" data-start="0" data-duration="90"
        data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 1"></div>
      <div id="floor" class="clip" data-start="0" data-duration="90" data-track-index="1"></div>
{hosts}
      <audio id="bgm" class="clip" src="assets/audio/bgm-90s.wav" data-start="0" data-duration="90" data-track-index="10" data-volume="1" data-audio-group="mix"></audio>
{MASTER}
{SFX}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.set({{}}, {{}}, 90);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
(ROOT / "index.html").write_text(INDEX, encoding="utf-8")
print("wrote", len(SCENES), "scenes + index.html")
