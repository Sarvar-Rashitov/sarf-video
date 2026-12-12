# REVIEW — Sarf AI promo, "Tanga yo'li" (90 s, 1080×1920, 30 fps)

## Creative calls
- Storyline **A "Tanga yo'li"** (chosen by the user). B "Ko'rinmas pullar" and C "Bir kun SARF bilan" were not built (see `../STORYLINES.md`).
- **One continuous Three.js world** (`compositions/world.html`) carries the whole film with no hard cuts, like the reference. The titles are 11 HTML sub-compositions (`s01`–`s11`) placed over a floor gradient.
- **The glass coin** is the through-line: it is the voice orb, it knocks the "hidden money" cards, enters the app icon, presses the UI, and finally drops into the logo arc.
- The skill's "no 3D-tilted product UI" default was overridden because the user asked for 3D. Cards tilt only while the camera moves and sit at ≤ 10° when they are read.
- All copy and numbers come from the real app and site screens. The two screenshots that contain private Telegram/admin data are excluded.
- The camera's principal point is raised 380 px (`setViewOffset`), so the 3D action sits above the title band.

## What was measured
- `check`: ok. 0 errors, 2 warnings kept on purpose:
  - `composition_file_too_large` (world.html, ~875 lines): a single continuous camera has to live in one scene graph.
  - `console_warning`: an ANGLE shader precision note, harmless.
- Safe zones (TikTok, Reels, Shorts): all titles and the CTA pass after the fixes.
- Determinism: `snapshot --at 47.5,10,47.5` gives the same frame twice (max pixel diff 0).
- **Sound was measured, not heard.**
  - The offline mix of the bed plus 63 SFX cues (`../.mixcheck.py`) measures −14.0 LUFS integrated and −1.0 dBFS peak. A master bus (+1.4 dB gain, limiter at −1.5) is on group `mix`.
  - Every SFX peak lands one frame after its picture. Measured transient peaks sit 4–11 dB over the bed (median +6.8).

## Fixes made in review
- Texture V-flip and tone mapping (UI was mirrored and washed out).
- Titles moved inside the platform safe zones; CTA contrast raised.
- s10:
  - removed the website headline card, which repeated the title and was cropped at the left edge;
  - the phone now sits small and high;
  - the three title lines are reserved in the layout from the start, so the block no longer jumps as lines appear.
- s09: the gauge and the forecast cards were spread apart, so "94 / 100" stays visible.
- The phone fades out (79.4–80.1) before the logo bars rise, so the logo no longer sits over a ghosted dashboard.

## Weakest shots / with more time
- **15.0–16.0 s, portal dive:** the push into the app icon reads for a moment as abstract cyan stripes. A faster dolly or a white flash would sell it better.
- **62–64 s:** the gauge needle starts at 0 for about 1 s, which reads as a "0 score" for a beat.
- **Clutter:** the chat at 44–52 s and the alert stack at 54–60 s are dense. A third fewer moving cards would lead the eye better.
- **Licence:** the music is Infraction "Endless Sunrise". Credit it as `../PLAN.md` §6 says. The SFX credits are in `assets/sfx/CREDITS.md`.

## Delivery
- `renders/sarf-promo-90s-final.mp4`: 1080×1920, 30 fps, 90.0 s, H.264 + AAC 256k. Measured −13.9 LUFS integrated, −3.9 dBTP peak, audio offset ≈ 1 ms.
- The HyperFrames renderer lowered the whole mix by about 1.5 dB at its own delivery ceiling, even with the true-peak master on the `mix` bus.
- The final audio is therefore the render's mix with +1.5 dB, through a limiter oversampled at 192 kHz (ceiling −4 dBFS), encoded with `aac_mf` at 256k and muxed over the rendered video (video stream copied).
- The native `aac` encoder at 256k/320k added 3–5 dB of peak overshoot, so it was not used.
- To redo this after a new render, start from the render's MP4. The commands are in the session log; the chain is: `aresample=192000,volume=1.5dB,alimiter=limit=0.63,aresample=48000` → `aac_mf -b:a 256k`.

## Rebuild
- `python tools/sfx_cues.py`, then `python tools/gen_scenes.py`. This regenerates the SFX tags, the s01–s11 scenes and `index.html`.
- `bash ../tools/make_bgm.sh` rebuilds the 90 s music edit.
