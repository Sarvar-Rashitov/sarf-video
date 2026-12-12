# Sarf AI: 90 soniyalik 3D promo video rejasi

Asos: `STORYLINES.md` dagi **A "Tanga yo'li"** varianti (tasdiqlanishi kerak). Uslub manbasi: `references/style-ref-analysis.md`.

## 0. Asosiy parametrlar

| | |
|---|---|
| Format | 1080×1920 (9:16), 30 fps, 90 s = **2700 kadr** |
| Vosita | HyperFrames (HTML → video): Three.js 3D sahna + GSAP matn va UI |
| Til | O'zbek (lotin); faqat sayt va ilovadagi haqiqiy matnlar |
| Ovoz | Infraction — Endless Sunrise (120 BPM) + 35 SFX, diktor yo'q. Mix: −14 LUFS, true peak ≤ −1 dBTP |
| Platforma | Reels / TikTok / Shorts. Matn safe-zone'da: y 288–1248, x 120–888 |

## 1. Bitta g'oya
**"SARF bilan pulingiz haqida shunchaki gaplashasiz, u esa yozadi, hisoblaydi va maslahat beradi."**
Videoning umurtqasi bitta haqiqiy ma'lumot: **ovozli xabar ("Tushlik 45 ming, taksi 20 ming")**. U xarajat yozuviga, keyin tahlilga, maslahatga va prognozga aylanadi. Bu yo'lni qahramon-ob'ekt, ya'ni **shisha so'm tangasi**, bosib o'tadi. Style-ref'dagi sharning o'rnida u turadi va bizning brendga xos.

## 2. Ko'rinish (SPEC, raqamlarda)

- **Fon:** gradient #E9FCF8 → #9BEBDD → #2FC9C0 (yuqoridan pastga). Ustida 2–3 ta xira "bulut" chiziq, sekin siljiydi (0.5°/s). Pastki 20% da #02B7BE "pol" gradienti, matn o'qilishi uchun.
- **Material:** UI kartalari oq muzdek shisha: qalinligi 24 px, burchak radiusi 36 px, chetida iridescent rim (#00FFD1 → #8FD8FF), soya 0 30 60 rgba(2,80,90,.25).
- **Tanga:** shisha disk, diametri 180 px, `MeshPhysicalMaterial` (transmission 1, roughness 0.08, ior 1.45, thickness 40); markazida SARF ustunlari bo'rtma shaklida.
- **Urg'u rangi:** #00FFD1 (logodagi mint). Kadrda bitta joyda: bitta so'z, raqam yoki tugma.
- **Shrift:** Outfit 800. Sarlavhalar 104 px (kadr balandligining ~5.4%), tracking −2%, oq, soyasi 0 4 24 rgba(0,60,70,.35). Qo'shimcha satr Outfit 600, 44 px.
- **Kamera:** 35 mm, telefon 3/4 burchakda (yaw 18°, roll −6°), DOF fokus faol kartada, f/2.8 ekvivalent blur.
- **Matn qoidasi:** bitda bitta fe'l, satrda ≤ 6 so'z, ekranda bir vaqtda bitta sarlavha.

**3D va o'qilishi:** kamera harakatlanayotganda UI kartalari 3D'da qiyshayadi (style-ref kabi). Lekin karta **o'qiladigan paytda kameraga deyarli to'g'ri turadi** (≤ 10°) va matni ≥ 28 px bo'ladi. Muhim raqamlar (94, 1 401 056 so'm, 320 000 so'm, 420 000 so'm) skrinshotdan emas, **jonli HTML matn** sifatida tiniq qilib ustiga qo'yiladi.

**BANNED:** qora yoki to'q fon; dekorativ zarrachalar va lens flare; bir xil kirish animatsiyasi; burchakka "yopishtirilgan" logo; har kesishda bir xil whoosh; uchta kartani bir qatorda turg'izib qo'yish; o'ylab topilgan UI yoki raqamlar.

## 3. Musiqa xaritasi (video vaqtida)

Trek: **Infraction — "Endless Sunrise"**, **120 BPM** (bit 0.5 s, takt 2 s). 90 s bo'lak `assets/audio/bgm-90s.wav` (render uchun) va `bgm.mp3`:
- treknining 112.196–196.236 s oralig'i → video 0–84 s;
- 40 ms crossfade, bit fazasiga moslangan → treknining haqiqiy yakuni 268.197 s → video 84–90 s.

**Videodagi har bir juft soniya takt boshiga to'g'ri keladi; har 16 s bitta fraza** (0, 16, 32, 48, 64, 80).

| Video vaqti | Musiqada nima bor | Sahnadagi vazifasi |
|---|---|---|
| 0–16 | breakdown, sokin (−11…−14 dB) | hook va muammo: tinch, kutish hissi |
| **16.0** | **DROP**: bas va to'liq ritm kiradi | telefon ochiladi, SARF dunyosi boshlanadi |
| 16–62 | to'liq energiya, 4 fraza | 4 ta fe'l-bit: Ayting / Skanerlang / Ko'ring / So'rang |
| **62.0–64.0** | **bitta takt deyarli jimlik** (−20 dB) | gauge ichiga sho'ng'ish, nafasni ushlab turish |
| **64.0** | **katta zarba**, musiqa qaytadi | strelka 94 ga uriladi: PAYOFF |
| 64–84 | to'liq energiya | prognoz, da'vo, logo |
| 84.0 | trek yakuniga ulanish | CTA paydo bo'ladi |
| **87.75** | treknining so'nggi zarbasi | logo va CTA'ning yakuniy "urilishi" |
| 87.75–90 | dum (tail) + 0.8 s fade | kadr ushlab turiladi |

## 4. Kadrma-kadr ssenariy

| # | Vaqt (s) | Kadrlar | Nima bo'ladi | Kamera | Ekrandagi matn | Asset |
|---|---|---|---|---|---|---|
| 1 | 0.0–5.0 | 0–150 | **Hook.** Kadr 0 da yaltiroq ovoz-orb allaqachon bor. To'lqin pulsatsiyalanadi, "Tushlik 45 ming, taksi 20 ming" bubble chiqadi. 4.0 s da (takt) orb siqilib, shisha tangaga aylanadi | Orbga sekin push-in (1.0→1.12) | **Pulingiz haqida gaplashing** | `ui/voice-orb.png`, `screens/android/voice-input.png` |
| 2 | 5.0–12.0 | 150–360 | **Muammo.** Tanga 3 ta kartaga 6.0 / 8.0 / 10.0 s da (taktlarda) urilib o'tadi: Naqd pul / Nasiya va qarzlar / Unutilgan mayda xarajatlar. Har biri xiralashib kadrdan tushib ketadi | Kartalar bo'ylab lateral track, yaw 25°→−10° | **Monitoring ko'rmaydigan pullar** | `ui/web-cash-gaps.png` (3 karta qilib bo'linadi) |
| 3 | 12.0–18.0 | 360–540 | **Ochilish.** 12.0 da tanga SARF ikonkasiga tushadi. 12–16 s ichma-ich ramkalar orqali portal zoom (breakdown oxiridagi o'sish bilan). **16.0 DROP'da** ikonka telefonga aylanib yon tomondan buriladi va dashboard qatlamlarga ajraladi | Dolly-in → 16.0 da yaw 80°→18° | **Sarf Finance** / *Aqlli moliya boshqaruvi* | `ui/splash-icon.png`, `brand/logo-mark.png`, `screens/app/dashboard.png` |
| 4 | 18.0–26.0 | 540–780 | **AYTING.** Balans kartasi (90 970 792 so'm) oldinga chiqadi. 20.0 da tanga mikrofonni bosadi, transaksiya qatorlari bitlarda (21.0 / 21.5) ro'yxatga tushadi: Transport −7 000, Ovqatlanish −20 000 | Pull-out → ro'yxatga push-in | **Ayting** / *3 soniyada yozing* | `ui/balance-card.png`, `ui/transaction-list.png` |
| 5 | 26.0–34.0 | 780–1020 | **SKANERLANG.** QR skaner ramkasi, scan chizig'i 28.0–29.0 da pastga yuguradi. 30.0 da "Add Transaction" kartasi spring bilan ochiladi, Expense tanlangan | Makro, low-angle | **Chekni skanerlang** | `screens/android/qr-scanner.png`, `ui/add-transaction.png` |
| 6 | 34.0–44.0 | 1020–1320 | **KO'RING.** "Last 30 Days Trend" chizig'i chiziladi. 38.0 da Income va Expense breakdown kartalari Z bo'yicha yelpig'ich bo'lib ochiladi, 40.0 da tanga Expense kartasini bosadi | Orbit 20° + punch-in | **Ko'ring** / *Har bir so'm hisobda* | `ui/trend-chart.png`, `ui/income-breakdown.png`, `ui/expense-breakdown.png`, `ui/freedom-chart.png` |
| 7 | 44.0–52.0 | 1320–1560 | **SO'RANG.** 44.0 da whip-tilt bilan Telegram botga o'tiladi (tanga ekranni "varaqlaydi"). Savol: "Bu oy kofega qancha sarfladim?" → 48.0 da (fraza boshi) javob: **320 000 so'm** | Whip-tilt pastga, motion blur | **So'rang** | `ui/tg-welcome-bubble.png`, `ui/tg-advisor-bubble.png`, `screens/web/voice.png` matni |
| 8 | 52.0–62.0 | 1560–1860 | **ESLATADI.** 3 ta bildirishnoma kartasi 54.0 / 55.0 / 56.0 da dasta bo'lib tushadi: "Sardor R. qarzini qaytarish muddati ertaga", "Oziq-ovqat xarajatlari oshdi", "420 000 so'm tejaldi!". 58.0 da "Yangi qarz qo'shish" kartasi ochiladi | Kartalar stack/fan, sekin orbit | **U o'zi eslatadi** | `ui/web-alerts.png` (3 ga bo'linadi), `ui/new-debt.png` |
| 9 | 62.0–74.0 | 1860–2220 | **PAYOFF.** 62.0–64.0 jimlikda kamera Financial Health gauge ichiga sho'ng'iydi, strelka sekin ko'tariladi. **64.0 zarbada strelka 94 ga uriladi**, "Excellent" chiqadi. Keyin AI prognoz: Predicted balance **1 401 056 so'm** 66–68 s da sanab chiqadi, What-if slayderlari 70.0 da siljiydi. Filmning eng katta momenti | Dive-in → yarim orbit → pull-out | **Kelgusi oylar uchun AI prognoz** | `ui/health-score.png`, `ui/ai-forecast.png`, `ui/what-if.png` |
| 10 | 74.0–80.0 | 2220–2400 | **DA'VO.** Kinetik tipografiya, 3 fe'l taktlarda tushadi: *tushunadi* (74.0) · *hisoblaydi* (76.0) · *maslahat beradi* (78.0). Orqada sayt sarlavhasi 3D panel bo'lib turadi | Statikga yaqin, faqat drift | **SARF tushunadi, hisoblaydi va maslahat beradi** | `ui/web-headline.png` |
| 11 | 80.0–90.0 | 2400–2700 | **END CARD.** 80.0 (fraza boshi) da tanga logoning yoyiga tushadi. 4 ta mint ustun bitlarda (80.5 / 81.0 / 81.5 / 82.0) 3D extrude bo'lib ko'tariladi, 83.0 da "SARF" wordmark wipe. 84.0 da CTA tugma chiqadi, **87.75 so'nggi zarbada** logo va CTA bir marta "puls" qiladi, 90 gacha ushlab turiladi | Markaz, sekin push-in 1.0→1.04 | **14 kun bepul sinab ko'ring** / *Karta kerak emas · Telegram* | `brand/logo.svg` (extrude), `brand/logo-wordmark.png`, `ui/web-pricing.png` |

**O'tishlar** (5 tur, hammasi sababli, hard cut yo'q): (1) orb tangaga aylanadi, (2) portal zoom, (3) qahramon-ob'ekt orqali wipe (tanga), (4) whip-tilt + motion blur, (5) gauge ichiga dive.

## 5. SFX cue sheet

Qoidalar (`hyperframes/references/sound.md`):
- har SFX'ning sababi ekranda ko'rinadi;
- tovush cho'qqisi rasmdan **1 kadr (33 ms) keyin** tushadi (`npx hyperframes audio <fayl> --json` cho'qqi joyini ko'rsatadi);
- musiqadan 3–6 dB balandroq;
- takrorlanadigan tovushning 2–3 varianti almashtirib ishlatiladi;
- hammasi bitta SFX lane'da.

Musiqa −16 LUFS da, yakuniy mix −14 LUFS / −1 dBTP. Daraja ustuni klipning cho'qqi darajasini bildiradi.

| # | Vaqt (s) | Tovush | Sabab (ekranda) | Daraja | Variant |
|---|---|---|---|---|---|
| 1 | 0.20 | yumshoq "air" swell | orb paydo bo'ladi | −18 dB | — |
| 2 | 1.10 | mayda raqamli "blip" | ovoz bubble'i chiqadi | −20 | — |
| 3 | 4.03 | shisha "ting" + qisqa suck | orb tangaga siqiladi | −14 | glass-A |
| 4 | 6.03 / 8.03 / 10.03 | yumshoq zarba + shisha tirnash | tanga kartaga uriladi | −16 | hit-A/B/C |
| 5 | 6.3 / 8.3 / 10.3 | pastga tushayotgan whoosh | karta kadrdan tushadi | −20 | whoosh-A/B/A |
| 6 | 12.03 | tanga "plink" | tanga ikonkaga tushadi | −14 | glass-B |
| 7 | 12.0–16.0 | riser (breakdown bilan birga o'sadi) | portal zoom | −20 | — |
| 8 | 16.03 | keng whoosh + yumshoq impact (DROP ustiga) | telefon aylanib ochiladi | −14 | whoosh-B |
| 9 | 16.5–17.5 | 4 ta yengil "tick" (stagger) | dashboard qatlamlari ajraladi | −22 | tick-A/B |
| 10 | 20.03 | UI click | tanga mikrofonni bosadi | −14 | click-A |
| 11 | 21.03 / 21.53 | "pop" | transaksiya qatori ro'yxatga tushadi | −18 | pop-A/B |
| 12 | 28.0–29.0 | scan sweep (yuqori shitirlash) | QR chizig'i yuguradi | −20 | — |
| 13 | 29.03 | tasdiq "blip" | chek o'qildi | −16 | — |
| 14 | 30.03 | spring "whomp" | Add Transaction ochiladi | −16 | — |
| 15 | 34.5–35.7 | chiziq chizilish shitirlashi | trend grafigi chiziladi | −24 | — |
| 16 | 38.03 / 38.53 | kartalar "swish" | breakdown kartalari yelpig'ich bo'ladi | −18 | swish-A/B |
| 17 | 40.03 | UI click | tanga Expense'ni bosadi | −14 | click-B |
| 18 | 44.03 | whip whoosh | whip-tilt Telegramga | −14 | whoosh-C |
| 19 | 46.03 | xabar "send" | savol jo'natildi | −18 | — |
| 20 | 47.53 | xabar "receive" | javob keldi | −18 | — |
| 21 | 48.03 | "pop" (kuchliroq) | **320 000 so'm** tushadi | −14 | pop-A |
| 22 | 54.03 / 55.03 / 56.03 | yumshoq "tap" ("ding" emas) | bildirishnoma kartalari tushadi | −18 | tap-A/B/C |
| 23 | 56.3 | tanga "coin" | **420 000 so'm tejaldi!** | −14 | — |
| 24 | 58.03 | spring "whomp" | Yangi qarz kartasi ochiladi | −18 | — |
| 25 | 62.0–64.0 | dive whoosh + past rumble (jimlikni to'ldiradi) | gauge ichiga sho'ng'ish | −16 | — |
| 26 | 62.5–63.9 | mexanik ratchet (tezlashadi) | strelka ko'tariladi | −20 | — |
| 27 | **64.03** | "pop" + shisha (musiqa zarbasi ustiga) | **94 / Excellent** | −12 | pop-B |
| 28 | 66.0–68.0 | raqam ticking | 1 401 056 so'm sanalmoqda | −22 | tick-A |
| 29 | 70.03 | slider "slide" ×2 | What-if slayderlari | −20 | — |
| 30 | 74.03 / 76.03 / 78.03 | qisqa "thump" | 3 fe'l tushadi | −16 | thump-A/B/A |
| 31 | 78.0–80.0 | **riser** | logoga tayyorlanish | −18 | (filmda 1 marta) |
| 32 | 80.03 | **impact** + tanga plink | tanga yoyga tushadi | −10 | (filmda 1 marta) |
| 33 | 80.53 / 81.03 / 81.53 / 82.03 | 4 ta ko'tariluvchi thud | 4 ustun ko'tariladi | −16 | — |
| 34 | 83.03 | yumshoq wipe | wordmark chiqadi | −20 | — |
| 35 | 84.03 | UI click | CTA tugmasi tushadi | −16 | click-A |

87.75 dagi yakuniy zarba **musiqaning o'zida** bor, ustiga SFX qo'yilmaydi.

## 6. Musiqa litsenziyasi
Trek YouTube'dagi "No Copyright Music" videosidan olingan (asl fayl: `assets/audio/source/bgm-original-endless-sunrise.mp4`; u MP4 edi, ichida video oqimi ham bor). Bunday treklar odatda **muallifni ko'rsatish (credit)** sharti bilan beriladi. Reklama sifatida tarqatishdan oldin Infraction'ning rasmiy litsenziya shartlarini tekshirib chiqing va post tavsifiga credit qo'shing: *Music: Infraction — Endless Sunrise*.

Sifat: manba AAC 128 kbps (YouTube rip). Telefon karnayida yetarli, lekin imkon bo'lsa asl WAV/MP3 ni rasmiy manbadan oling va `bash tools/make_bgm.sh <fayl>` bilan qayta kesing: kesish nuqtalari o'zgarmaydi.

## 7. Skilllar va ish tartibi

| Bosqich | Skill / vosita | Vazifasi |
|---|---|---|
| Pre-flight | `hyperframes-cli` | `doctor --json`, `memory --json`, `usage --json`, `auth status` |
| Loyiha | `hyperframes-cli` | `npx hyperframes init sarf-promo --skip-skills`, `assets/` ni ko'chirish, `SPEC.md` |
| Tayyor bloklar | `hyperframes-registry` | portal zoom, kinetic type, 3D camera move, transition bloklarini **qo'lda yozishdan oldin** qidirish |
| 3D sahna | `hyperframes` (runtimes, types/3d) + `three-best-practices` + `threejs-shaders` | Three.js'ni `hf-seek` orqali boshqarish: shisha tanga (transmission), UI kartalar (qalin plane), extrude qilingan logo (`SVGLoader` + `ExtrudeGeometry`), DOF |
| 3D model (ixtiyoriy) | `blender-3d-modeling` | Agar tanga yoki logo GLB qilinsa (bevel, bo'rtma) |
| Musiqa va SFX | `media-use` | BGM tayyor (`bgm-90s.wav`); `resolve --type sfx` (HeyGen yoki Openverse CC BY), `normalize-audio`, SFX paytida musiqani 2 dB ducking |
| Matn va harakat | `hyperframes` (motion.md, vertical.md) | easing: enter `expo.out` 0.6 s, popup spring (damping 0.55), kamera `power3.inOut` 0.5 s |
| Tekshiruv | `hyperframes-cli` | `check --json`, `snapshot --review`, `REVIEW.md` |
| Render va eksport | `hyperframes-cli` + `ffmpeg-skill` | render → loudness tekshiruvi (−14 LUFS) → 9:16 yakuniy. Ixtiyoriy: 1:1 va 16:9 versiyalar |

Loyiha tuzilmasi:
```
sarf-promo-video/
  index.html                 root: 11 ta sahna host + audio
  compositions/s01-hook.html … s11-endcard.html
  compositions/world3d.html  doimiy Three.js sahna (fon, tanga, kamera)
  assets/brand|screens|ui|audio|sfx|fonts
  lib/three/                 three.module.js lokal (render tarmoqqa chiqmaydi)
  SPEC.md  STORYLINES.md  PLAN.md  REVIEW.md
```

## 8. Tayyorlangan assetlar (`tools/prepare_assets.py`, qayta ishga tushirsa bo'ladi)

| Papka | Nima | O'lcham |
|---|---|---|
| `assets/brand/` | `logo-full.png`, `logo-mark.png`, `logo-wordmark.png` (shaffof, 3× kattalashtirilgan), **`logo.svg`** (3 rang qatlami: mint #00FFD1, teal #02B7BE, ink #2D2D2D; 3D extrude uchun) | 1338×1275 va h.k. |
| `assets/screens/app/` | 16 ilova ekrani, nomlangan (dashboard, transactions, ai-health…) | **1080×2340** (19.5:9, telefon ekrani) |
| `assets/screens/android/` | splash, voice-input, qr-scanner, tg-welcome, tg-ai-advisor, tg-transactions | 1080×2340 |
| `assets/screens/web/` | 9 ta sayt bo'limi | 1920×876 |
| `assets/ui/` | 3D qatlamlar uchun 27 ta alohida karta (balance-card, trend-chart, health-score, web-alerts…) | ~1000 px kenglik |
| `assets/audio/bgm-90s.wav`, `bgm.mp3` | Infraction — Endless Sunrise, 90 s, taktga moslab kesilgan, −16 LUFS | 48 kHz WAV / 320 kbps MP3 |

**Sifat haqida:** asl ilova skrinshotlari 649 px kenglikda edi. Ular 1080 px ga Lanczos bilan kattalashtirilib, yengil sharpen berildi. Shuning uchun karta kadrda **1.2× dan ortiq yaqinlashtirilmaydi**. Yirik raqamlar jonli matn sifatida qayta chiziladi. Imkon bo'lsa telefondan **asl o'lchamdagi (1080+ px) skrinshotlar** olish sifatni ancha oshiradi.

**Maxfiylik:** ikkita Telegram skrinshoti ishlatilmadi. Birida haqiqiy Telegram ID va username bor (`100057`), ikkinchisida admin panelning ichki statistikasi (`100048`). "Sarvar" ismi bot salomlashuvi va sozlamalarda qoladi; kerak bo'lsa o'zgartiramiz.

## 9. Keyingi qadamlar
1. Syujetni tasdiqlash (A, B yoki C).
2. Musiqa litsenziyasini tekshirish (Infraction credit sharti).
3. `SPEC.md` + HyperFrames loyihasi → 1–3 sahnalar preview (birinchi 17 s) → ko'rib chiqish → qolgan sahnalar.
4. SFX yig'ish → mix → `check` / `snapshot --review` → render.
