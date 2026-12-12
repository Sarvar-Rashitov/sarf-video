"""Video B "Ko'rinmas pullar": writes compositions/b01..b09.html (title overlays) and index.html.
Edit the table and re-run from video-b/:  python tools/gen_scenes.py
Times are absolute seconds. Each group is one title block (kicker / title / sub / number) at the top left.
"""
from pathlib import Path
import html

ROOT = Path(__file__).resolve().parent.parent
A = "’"

# (id, start, end, theme, [groups]); theme "dark" = the desk (0-24), "light" = SARF (24-90)
SCENES = [
    ("b01", 0, 8, "dark", [dict(at=1.2, out=7.5, title="Bu pul qayerga ketdi?", accent=["qayerga"])]),
    ("b02", 8, 24, "dark", [
        dict(at=8.5, out=12.9, kick="Ko" + A + "rinmas pul · 1", title="Naqd pul", sub="Bozor, taksi, kundalik xarajatlar"),
        dict(at=13.6, out=17.9, kick="Ko" + A + "rinmas pul · 2", title="Nasiya va qarzlar", sub="Kim kimga qancha qarz"),
        dict(at=18.6, out=21.7, kick="Ko" + A + "rinmas pul · 3", title="Unutilgan mayda xarajatlar", sub="Kichik, lekin uzluksiz chiqimlar"),
    ]),
    ("b03", 24, 34, "light", [
        dict(at=24.6, out=29.4, kick="SARF", title="Bank ilovalari ko" + A + "rmaydigan joyni yopadi", accent=["yopadi"]),
        dict(at=30.0, out=33.6, title="Naqd pul, nasiya va qarzlar ham to" + A + "liq hisobda", accent=["hisobda"]),
    ]),
    ("b04", 34, 46, "light", [dict(at=34.5, out=45.5, kick="Imkoniyatlar", title="Oddiy yozuvchi emas, aqlli yordamchi", accent=["aqlli", "yordamchi"])]),
    ("b05", 46, 56, "light", [dict(at=46.6, out=55.5, kick="Tahlil", title="Pullaringiz qayerga ketayotganini ko" + A + "rsatadi", accent=["qayerga"])]),
    ("b06", 56, 64, "light", [dict(at=56.3, out=63.6, kick="Nima so" + A + "rasam bo" + A + "ladi?", title="Istalgan savolingizni bosing", sub="SARF darhol tahlil qilib javob beradi", accent=["savolingizni"])]),
    ("b07", 64, 74, "light", [
        dict(at=64.0, out=68.4, num=520000, unit=" so" + A + "m", sub="rejadagidan ko" + A + "proq tejam"),
        dict(at=68.8, out=73.6, kick="O" + A + "tgan oyga nisbatan", title="Xarajatlar 14% kamroq", accent=["14%", "kamroq"]),
    ]),
    ("b08", 74, 80, "light", [dict(at=74.4, out=79.5, quote="Men SARF" + A + "man — shaxsiy moliyaviy AI yordamchingiz", accent=["SARF" + A + "man"])]),
    ("b09", 80, 90, "light", [dict(at=84.0, out=None, cta="Telegramda ochish", sub="14 kun bepul · Karta kerak emas")]),
]

THEMES = {
    "dark": dict(ink="#F5EDE0", acc="#F2B544", sub="rgba(245,237,224,0.78)", kick="#F2B544"),
    "light": dict(ink="#06343A", acc="#00838A", sub="rgba(6,52,58,0.74)", kick="#00838A"),
}

STYLE = """
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .blk {{ position: absolute; left: 150px; top: 330px; width: 650px; }}
    .kick {{ display: flex; align-items: center; gap: 16px; font-family: Outfit; font-weight: 700; font-size: 30px; letter-spacing: 0.12em; text-transform: uppercase; color: {kick}; margin-bottom: 22px; }}
    .kick i {{ display: block; width: 46px; height: 5px; border-radius: 3px; background: {kick}; }}
    .ttl {{ font-family: Outfit; font-weight: 800; font-size: {fs}px; line-height: 1.03; letter-spacing: -0.02em; color: {ink}; }}
    .m {{ display: inline-block; overflow: hidden; vertical-align: top; padding-bottom: 0.08em; margin-bottom: -0.08em; }}
    .w {{ display: inline-block; }}
    .acc {{ color: {acc}; }}
    .rule {{ width: 120px; height: 8px; border-radius: 4px; background: {acc}; margin-top: 30px; transform-origin: 0 50%; }}
    .sub {{ font-family: Outfit; font-weight: 500; font-size: 38px; line-height: 1.2; color: {sub}; margin-top: 22px; }}
    .num {{ font-family: Outfit; font-weight: 800; font-size: 150px; line-height: 1; letter-spacing: -0.035em; color: {acc}; white-space: nowrap; }}
    .num small {{ font-size: 76px; letter-spacing: -0.01em; }}
    .quote {{ font-family: Outfit; font-weight: 800; font-size: 70px; line-height: 1.06; letter-spacing: -0.02em; color: {ink}; }}
    .qmark {{ font-family: Outfit; font-weight: 800; font-size: 150px; line-height: 0.75; color: {acc}; height: 70px; }}
    .cta-wrap {{ position: absolute; left: 110px; right: 110px; top: 420px; display: flex; flex-direction: column; align-items: center; gap: 22px; }}
    .cta {{ display: flex; align-items: center; gap: 18px; font-family: Outfit; font-weight: 800; font-size: 44px; color: #ffffff; padding: 26px 46px 26px 34px; border-radius: 60px;
      background: linear-gradient(180deg, #0B8E9B 0%, #036C77 100%); box-shadow: 0 20px 50px rgba(2,110,118,0.35), inset 0 2px 0 rgba(255,255,255,0.35); white-space: nowrap; }}
    .cta svg {{ flex: none; }}
    .ctasub {{ font-family: Outfit; font-weight: 600; font-size: 32px; color: rgba(6,52,58,0.8); text-align: center; }}
"""

PLANE = '<svg width="44" height="44" viewBox="0 0 24 24" fill="#fff"><path d="M21.6 3.4 2.9 10.6c-1 .4-1 1.8.1 2.1l4.6 1.5 1.8 5.6c.3.9 1.4 1.1 2 .4l2.6-2.6 4.6 3.4c.7.5 1.8.1 2-.8L23 4.6c.2-.9-.6-1.6-1.4-1.2zM9.4 14.2l8.7-7.6-6.9 8.8-.3 3.3-1.5-4.5z"/></svg>'


def words(text, accent):
    out = []
    for w in text.split(" "):
        cls = "w acc" if w.strip(",.!?«»") in (accent or []) else "w"
        out.append(f'<span class="m"><span class="{cls}">{html.escape(w)}</span></span>')
    return " ".join(out)


def scene_file(sid, start, end, theme, groups):
    dur = end - start
    longest = max((len(g.get("title", "")) for g in groups), default=0)
    fs = 84 if longest <= 26 else 72
    style = STYLE.format(fs=fs, **THEMES[theme])
    els, js = [], []
    for i, g in enumerate(groups):
        gid = f"{sid}-g{i}"
        at = round(g["at"] - start, 3)
        out = None if g["out"] is None else round(g["out"] - start, 3)
        cdur = round(((out + 0.35) if out is not None else dur) - at, 3)
        cdur = min(cdur, round(dur - at, 3))
        if "cta" in g:
            els.append(f'<div id="{gid}" class="clip cta-wrap" data-start="{at}" data-duration="{cdur}">'
                       f'<div id="{gid}-btn" class="cta">{PLANE}<span>{html.escape(g["cta"])}</span></div>'
                       f'<div id="{gid}-sub" class="ctasub">{html.escape(g["sub"])}</div></div>')
            js.append(f'tl.fromTo("#{gid}-btn", {{opacity: 0, y: 46, scale: 0.9}}, {{opacity: 1, y: 0, scale: 1, duration: 0.65, ease: "expo.out"}}, {at});')
            js.append(f'tl.fromTo("#{gid}-sub", {{opacity: 0, y: 16}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}}, {round(at + 0.35, 3)});')
            js.append(f'tl.to("#{gid}-btn", {{scale: 1.06, duration: 0.12, ease: "power2.out", yoyo: true, repeat: 1}}, {round(87.75 - start, 3)});')
            continue
        parts = []
        if g.get("kick"):
            parts.append(f'<div id="{gid}-k" class="kick"><i></i><span>{html.escape(g["kick"])}</span></div>')
            js.append(f'tl.fromTo("#{gid}-k", {{opacity: 0, x: -24}}, {{opacity: 1, x: 0, duration: 0.4, ease: "power3.out"}}, {at});')
        t0 = at + (0.12 if g.get("kick") else 0)
        if g.get("title"):
            parts.append(f'<div id="{gid}-t" class="ttl">{words(g["title"], g.get("accent"))}</div>')
            parts.append(f'<div id="{gid}-r" class="rule"></div>')
            js.append(f'tl.fromTo("#{gid}-t .w", {{yPercent: 110}}, {{yPercent: 0, duration: 0.55, stagger: 0.07, ease: "expo.out"}}, {round(t0, 3)});')
            js.append(f'tl.fromTo("#{gid}-r", {{scaleX: 0}}, {{scaleX: 1, duration: 0.5, ease: "expo.out"}}, {round(t0 + 0.25, 3)});')
        if g.get("quote"):
            parts.append(f'<div id="{gid}-q" class="qmark">“</div><div id="{gid}-t" class="quote">{words(g["quote"], g.get("accent"))}</div>')
            js.append(f'tl.fromTo("#{gid}-q", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.5, ease: "expo.out"}}, {at});')
            js.append(f'tl.fromTo("#{gid}-t .w", {{yPercent: 110}}, {{yPercent: 0, duration: 0.5, stagger: 0.09, ease: "expo.out"}}, {round(at + 0.15, 3)});')
        if g.get("num") is not None:
            parts.append(f'<div id="{gid}-n" class="num"><span id="{gid}-v">0</span><small>{html.escape(g["unit"])}</small></div>')
            js.append(f'tl.fromTo("#{gid}-n", {{opacity: 0, scale: 0.8}}, {{opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.8)", transformOrigin: "0% 50%"}}, {at});')
            js.append(f'const c{i} = {{ v: 0 }}; const e{i} = document.getElementById("{gid}-v");')
            js.append(f'tl.fromTo(c{i}, {{v: 0}}, {{v: {g["num"]}, duration: 1.25, ease: "expo.out", onUpdate: () => {{ e{i}.textContent = Math.round(c{i}.v).toString().replace(/\\B(?=(\\d{{3}})+(?!\\d))/g, " "); }}}}, {at});')
        if g.get("sub"):
            parts.append(f'<div id="{gid}-s" class="sub">{html.escape(g["sub"])}</div>')
            js.append(f'tl.fromTo("#{gid}-s", {{opacity: 0, y: 18}}, {{opacity: 1, y: 0, duration: 0.45, ease: "power3.out"}}, {round(t0 + 0.4, 3)});')
        els.append(f'<div id="{gid}" class="clip blk" data-start="{at}" data-duration="{cdur}">' + "".join(parts) + "</div>")
        if out is not None:
            js.append(f'tl.to("#{gid} > *", {{opacity: 0, y: -30, duration: 0.3, stagger: 0.04, ease: "power3.in"}}, {out});')
    body = "\n    ".join(els)
    jsb = "\n    ".join(js)
    return f"""<template>
  <style>{style}  </style>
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


for sid, s, e, theme, groups in SCENES:
    (ROOT / "compositions" / f"{sid}.html").write_text(scene_file(sid, s, e, theme, groups), encoding="utf-8")

hosts = "\n".join(
    f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{s}" data-duration="{e - s}" '
    f'data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 3"></div>'
    for sid, s, e, _, _ in SCENES
)

MASTER = '      <hf-audio-group id="mix" data-fx-chain="{&quot;version&quot;:1,&quot;nodes&quot;:[{&quot;type&quot;:&quot;gain&quot;,&quot;id&quot;:&quot;m1&quot;,&quot;label&quot;:&quot;Master trim&quot;,&quot;params&quot;:{&quot;gain&quot;:1.5}},{&quot;type&quot;:&quot;truepeak&quot;,&quot;id&quot;:&quot;m2&quot;,&quot;label&quot;:&quot;Master true-peak limiter&quot;,&quot;params&quot;:{&quot;ceiling&quot;:-3,&quot;lookahead&quot;:3,&quot;release&quot;:80}}]}"></hf-audio-group>'
SFX = (ROOT / "tools" / "sfx_tags.html").read_text(encoding="utf-8") if (ROOT / "tools" / "sfx_tags.html").exists() else ""

INDEX = f"""<!doctype html>
<html lang="uz">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #120E0B; }}
      #root {{ position: relative; width: 1080px; height: 1920px; font-family: Outfit; }}
      .shade {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 2; }}
      #shade-dark {{ background: linear-gradient(180deg, rgba(14,10,8,0.88) 0%, rgba(14,10,8,0.62) 22%, rgba(14,10,8,0) 42%, rgba(14,10,8,0) 80%, rgba(14,10,8,0.55) 100%); }}
      #shade-light {{ background: linear-gradient(180deg, rgba(236,252,249,0.92) 0%, rgba(236,252,249,0.7) 22%, rgba(236,252,249,0) 42%); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="90" data-width="1080" data-height="1920" data-fps="30">
      <div id="world" data-composition-id="world" data-composition-src="compositions/world.html" data-start="0" data-duration="90"
        data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 1"></div>
      <div id="shade-dark" class="clip shade" data-start="0" data-duration="24" data-track-index="1"></div>
      <div id="shade-light" class="clip shade" data-start="24" data-duration="66" data-track-index="1"></div>
{hosts}
      <audio id="bgm" class="clip" src="assets/audio/bgm-b-90s.wav" data-start="0" data-duration="90" data-track-index="10" data-volume="1" data-audio-group="mix"></audio>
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
