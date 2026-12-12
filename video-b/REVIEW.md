# Video B "Ko'rinmas pullar": review

## What makes it different from A
- A opens on a mint glass world with a coin. B opens on a dark warm wooden desk (0-24 s, music silent until 8 s, foley only) with a wallet, banknotes, a debt notebook and receipts, then dives into one receipt and comes out in SARF's mint world.
- In A, titles are centred low and blur in word by word. In B they sit top-left, with a kicker line and an accent rule, and each word is masked as it slides up. Amber on dark before 24 s, teal on mint after.
- Different camera language: overhead desk tracking, a 300° orbit around a helix of feature cards, and a top-down reveal.
- The ending differs. A flies a coin into the logo. In B the "last month / this month" bars sink and four mint blocks rise into the logo bars.

## Real copy and numbers only
- The site's feature cards, compare and persona copy, the question chips, and the AI answer (14% kamroq, 520 000 so'm, the Oziq-ovqat hint) all come from the website.
- Transaction lines on the receipts come from the app's own transaction list.
- Transport 34% is the app's figure.
- The Telegram screenshots with admin stats or a personal ID are not used.

## Fixes made in review
- The camera was too tight (cropped notes, chips, answer card). It now sits further back on a per-section multiplier `K_KEYS`, at 1.0 only during the receipt dive.
- The flipped notebook page showed mirrored text, so its back is now blank.
- The answer card and labels used to rise into the title zone. They now leave down and back, the bars are shorter, and the labels sit lower.
- Feature-card backs used to cover the title during the orbit. They now fade out when they face away from the lens.
- Logo blocks used to grow while the bars were still up. They now wait until the bars have sunk.
- The CTA sat on top of the logo. It moved to the top and is centred.
- SFX: the riser-into-impact pre-roll was 12 dB over the musical gap at 62-64 s. It is now a quiet riser plus a thud. The room tone was raised so the silent open is not dead.

## Weakest moments
- 29-31 s, the top-down reveal: the cards sit near the frame edges and the centre is empty.
- 1 s: the curled back of the receipt reads as a blank sheet while it flutters.

## Rebuild
```
bash ../video/tools/make_bgm_b.sh   # music edit -> assets/audio/bgm-b-90s.wav
python tools/sfx_cues.py && python tools/gen_scenes.py
```
Delivery audio: the same post-process as A (+gain, a 192 kHz limiter at 0.63, aac_mf at 256k).
