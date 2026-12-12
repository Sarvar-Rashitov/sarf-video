# SPEC: Sarf AI — "Tanga yo'li"

GOAL:    The viewer understands that with SARF they simply talk about their money (voice, receipt, a question) and it records, analyses and advises; they remember "SARF — pul haqida gaplashadigan yordamchi" and the free 14-day trial.
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps, MP4 (H.264, yuv420p)
TIME:    90 s x 30 = 2700 frames. Music: Infraction "Endless Sunrise" edit, 120 BPM, 15 frames per beat, 60 frames per bar.
         Every even second is a downbeat; phrases at 0, 16, 32, 48, 64, 80 s. Drop at 16.0. One-bar near-silence 62.0–64.0, slam at 64.0. Final hit 87.75.

LOOK:
  ground   vertical gradient #F2FFFC (0%) → #CFF7EF (45%) → #7FE0D6 (80%) → #3CC9C2 (100%); two soft white cloud streaks
           (radial ellipses 1400x420 px, opacity 0.35, blur baked in the gradient) drifting 12 px/s; no grain, no vignette.
  ink      #06343A for every word; accent #00A3A8 on one word per title only; mint #00FFD1 only on the brand bars and the coin rim.
  display  Outfit 800, 96 px, tracking -2%, line-height 1.02, centred, max 2 lines, max 6 words a line.
  sub      Outfit 600, 40 px, #06343A at 72% opacity, 18 px under the title.
  medium   glass and white enamel UI slabs in a bright studio:
           cards = rounded slabs, thickness 0.22 u (22 px), corner radius 0.36 u, front face = the real screenshot,
           body MeshPhysical white (roughness 0.35, clearcoat 1, clearcoat roughness 0.12), rim tinted #BFF7EE;
           coin = glass disc Ø 1.8 u, thickness 0.28 u, transmission 1, roughness 0.06, ior 1.5, thickness 0.6,
           attenuation #7FF5DE at distance 2.5, emboss = the four SARF bars in mint, inset 0.05 u.
  light    key: directional from upper left (−4, 8, 10) intensity 2.2 warm #FFF6EC; rim: from behind right (6, 2, −6) 1.4 #BFFFF4;
           RoomEnvironment PMREM at intensity 0.6; contact shadow under hero objects: soft radial #06343A at 0.18.
  depth    scene fog to #CFF7EF from 22 u to 60 u so far layers soften (stand-in for DOF).
  units    1 u = 100 px at the focal plane (camera fov 35°, distance 30.45 u frames exactly 10.8 x 19.2 u).

OBJECTS:
  voice orb   glass sphere Ø 4.2 u with a mint→teal ring (torus, tube 0.12 u) and 7 waveform bars inside (real app's orb, rebuilt).
  coin        as above; it is the carrier the eye follows from 3.6 s to 80 s.
  phone       slab 7.2 x 15.0 u, radius 1.0 u, body #F4FBFA enamel with a 0.06 u mint edge line; screen inset 0.25 u.
  cards       every UI card is a real crop from assets/ui at its real aspect ratio.
  gauge       Financial Health gauge rebuilt live on a canvas texture from the app's own values (0–100 arc: red, orange, blue, green; needle; "94 / 100"; "Excellent").
  chat        Telegram-style chat rebuilt live on a canvas texture: question "Bu oy kofega qancha sarfladim?", answer
              "Siz bu oy Qahvaxonalar uchun 320 000 so'm sarfladingiz." (both verbatim from sarf website).
  logo        assets/brand/logo.svg extruded: bars depth 0.5 u, base depth 0.5 u, bevel 0.03 u.

MOTION:
  enter     expo.out 0.6 s (18 f); cards spring with damping 0.65 (closed form) on position and scale only.
  move      power2.inOut 0.5–0.8 s; camera moves power2.inOut 1.0–2.0 s, never two camera moves at once.
  exit      power3.in, 60% of the entrance length.
  titles    per word blur 6 px → 0 and opacity 0 → 1 in 0.13 s, 0.08 s apart, no translate; dead still after landing; out: blur-out 0.18 s.
  stagger   list rows 0.5 s (on beats), cards 1 beat apart.
  coin      always moving at a readable speed (≤ 14 u/s), spins 1.5 turns/s while rolling, squashes 8% on each press.

SHOTS (absolute seconds):
  01 0.0–5.0    voice orb fills 45% of the frame, waveform pulses on 8th notes; bubble "Tushlik 45 ming, taksi 20 ming" 1.0–3.8; 4.0 orb collapses into the coin. Title on screen from frame 0: "Pulingiz haqida gaplashing". → coin rolls right.
  02 5.0–12.0   three cash-gap cards in a diagonal stair; the coin hits each on 6.0 / 8.0 / 10.0; each card tips back, blurs into fog and drops. Title "Monitoring ko'rmaydigan pullar". → coin bounces up toward the camera.
  03 12.0–18.0  coin lands in the SARF app icon (12.0); portal push through 3 nested rounded frames (12–16); on the 16.0 drop the icon becomes the phone, which swings from edge-on (yaw 80°) to 18° and splits into layers. Title "Sarf Finance" + "Aqlli moliya boshqaruvi" 16.3–17.8.
  04 18.0–26.0  balance card lifts forward; 20.0 coin presses the mic; rows fly into the list on 21.0 / 21.5. Title "Ayting" / "3 soniyada yozing".
  05 26.0–34.0  low-angle macro on the QR scanner screen; scan line 28.0–29.0; 30.0 Add Transaction card springs out. Title "Chekni skanerlang" / "Kamerani Soliq QR chekiga yo'naltiring".
  06 34.0–44.0  trend chart card, line draws 34.5–35.7; 38.0 income and expense cards fan out in z; 40.0 coin taps the expense card. Title "Ko'ring" / "Naqd va qarzlar ham hisobda".
  07 44.0–52.0  44.0 whip-tilt down to the Telegram chat; question sent 46.0, answer 47.5. Title "So'rang"; 48.0 the number "320 000 so'm" lands as the title's second line.
  08 52.0–62.0  three alert cards drop into a stack 54 / 55 / 56; "420 000 so'm tejaldi!" card ends on top; 58.0 New debt card opens. Title "U o'zi eslatadi".
  09 62.0–74.0  62–64 dive into the gauge while the needle creeps; 64.0 needle slams to 94, "Excellent"; 66–68 predicted balance counts to 1 401 056 so'm; 70.0 what-if sliders move. Title "Kelgusi oylar uchun AI prognoz" 66.2–73.6.
  10 74.0–80.0  three verbs land on 74 / 76 / 78: "tushunadi" "hisoblaydi" "maslahat beradi" under "SARF"; web headline panel behind at 30% depth.
  11 80.0–90.0  80.0 coin drops into the logo arc; bars rise 80.5 / 81.0 / 81.5 / 82.0; wordmark 83.0; CTA 84.0 "14 kun bepul sinab ko'ring" + "Karta kerak emas · Telegram"; 87.75 one pulse; hold to 90.

BANNED: dark or navy ground; decorative particles, lens flares, bloom; every element fading and sliding up; titles that move after landing;
        the logo docked in a corner; the same whoosh on every move; three cards in a flat row; invented UI or numbers;
        product text smaller than 26 px when it is meant to be read (read the number from the title instead).

QA (seconds): 0.0 (thumbnail: orb + title), 4.0, 8.0, 12.5, 16.2, 21.5, 30.2, 38.5, 48.2, 56.2, 63.0, 64.2, 67.5, 76.2, 82.2, 85.0, 89.5.
