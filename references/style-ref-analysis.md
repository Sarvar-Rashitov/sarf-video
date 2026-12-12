# style-ref.mp4 tahlili

**Texnik:** 12.84 s · 1080×1920 (9:16) · 30 fps · H.264 + AAC stereo · ovoz ≈ −10 LUFS, LRA 2.4 LU, true peak +0.3 dBFS (juda baland, kuchli siqilgan)

**Asosiy xulosa:** videoda birorta ham keskin kesish (hard cut) yo'q. Hammasi bitta uzluksiz virtual 3D kamera harakati: dolly-in, pull-out va orbit bilan bir sahnadan ikkinchisiga "oqib" o'tadi. Asosiy qahramon interfeysning o'zi: shisha (glass) kartochkalarga bo'lingan 3D telefon ekrani. Barmoq o'rnini shaffof shisha shar bosadi.

## Bitlar bo'yicha timeline

| Vaqt | Sahna | Kamera / harakat | Matn |
|---|---|---|---|
| 0.00–0.80 | Ilova ikonkasi 3D shisha plitka ko'rinishida | Ichma-ich joylashgan yumaloq kvadratlar orqali tez push-in ("portal" zoom); ikonka kichrayib, telefonga aylanadi | — |
| 0.80–1.30 | Telefon yonidan (edge-on) ko'rinadi | Y o'qi bo'yicha aylanib (yaw ~80°→20°), 3/4 burchakka chiqadi, scale-up bilan kadrni to'ldiradi; UI qatlamlari ajralib chiqadi (exploded view) | — |
| 1.30–3.30 | Bosh ekran, "Откуда пополнить" popup | Sekin drift (dutch tilt ~5–8°); shar kartani bosadi → to'lqin (ripple) → popup spring/overshoot bilan Z o'qi bo'yicha oldinga chiqadi | Пополняйте |
| 3.30–3.65 | O'tish | Tez vertikal tilt/scroll pastga, motion blur; matn fade + blur bilan chiqib ketadi | — |
| 3.65–6.20 | Переводы bloki, bo'limlar ro'yxati | Shar blokni ushlab "sudraydi"; kartalar stek bo'lib yig'iladi va qayta tartiblanadi; qatlamlar orasida parallaks | Двигайте |
| 6.00–6.40 | Butun telefon | Pull-out (umumiy plan), qatlamlar orqada "dasta" bo'lib turadi | — |
| 6.50–7.10 | "Настроить для себя" tugmasi | Pastki qismga tez push-in, makro plan, sayoz DOF; shar tugmani bosadi (squash) | Настраивайте |
| 7.25–9.25 | Kartalar yelpig'ichi (Вклады, Кошелёк, Курсы валют) | Kartalar yelpig'ich (fan) bo'lib ochiladi, sekin orbit; 8.75 da bitta kartaga push-in | **matnsiz**, nafas olish pauzasi |
| 9.50–10.50 | "Добавить разделы" ekrani | Kartalar ro'yxatdagi joyiga uchib kirib "o'rnashadi" (slot-in) | Добавляйте |
| 10.75–11.90 | Ro'yxat qatorlari, axlat qutisi ikonkalari | Past burchakdan (low-angle) makro; shar qatorlar bo'ylab dumalab tushadi, bosilgan qator kamalakrang to'lqin bilan egiladi | Скрывайте |
| 11.90–12.20 | O'tish | Shar kameraga qarab dumalab, kadrni butunlay to'ldiradi va **linza refraksiyasi orqali wipe** qiladi | — |
| 12.20–12.84 | Packshot | Haqiqiy foto fon (mehmonxona), qiyshaytirilgan telefon mockup, deyarli statik | Теперь всё по-вашему! (2 qator, zinapoya shaklida) |

## Kamera tili
- **Virtual 3D kamera**, uzluksiz harakatda; statik kadr deyarli yo'q (faqat packshotda).
- Asosiy burchak: telefon **3/4 ko'rinishda**, Y bo'yicha ~15–25° burilgan va ozgina roll qilingan (dutch tilt).
- Plan turlari navbatlashadi: umumiy (butun telefon) → o'rta (blok) → makro (bitta tugma). Har bitda kamida bitta plan almashadi.
- **Sayoz fokus chuqurligi (DOF):** old va orqa fon xira, faqat faol karta keskin.
- Tez harakatlarda **motion blur** bor; sekinlarida yo'q.
- Kesish o'rniga **motivatsiyalangan o'tishlar** ishlatilgan: ichma-ich zoom, whip-tilt, ob'ekt orqali wipe (shar).

## Animatsiya prinsiplari
- **Easing:** tez boshlanib, sekin to'xtaydi (expo/quint out). Popup va kartalar **spring + yengil overshoot** bilan chiqadi.
- **Z-qatlamlar va parallaks:** har bir UI kartaning qalinligi bor (extrude ~20–40 px), kartalar Z bo'yicha ajralgan, kamera surilganda turli tezlikda siljiydi.
- **Kursor-qahramon:** shaffof shisha shar (refraksiya, yaltiroq highlight). Bosishda to'lqin yoki ripple, qatorni bosganda iridescent deformatsiya. Final o'tishni ham shu shar bajaradi, ya'ni u hikoyani bog'lab turadi.
- **Stek/yelpig'ich:** ro'yxatlar alohida kartalarga bo'linib, dasta yoki yelpig'ich ko'rinishida ochiladi.
- **Mikro-reaksiyalar:** bosilgan element ozgina botadi (squash), keyin qaytadi.

## Vizual uslub
- **Palitra:** yalpiz, firuza va yashil gradient fon, ustida yumshoq bulutsimon blur chiziqlar. UI elementlari oq yoki muzdek (frosted glass), urg'u rangi yorqin yashil.
- **Glassmorphism:** shaffof kartalar, chetlarida kamalakrang (iridescent) yorug'lik, rim light, yumshoq soyalar.
- Pastda yashil gradient "pol" bor, u matnni o'qishga yordam beradi.

## Tipografiya va matn ritmi
- Har bitda **bitta buyruq fe'li**: Пополняйте → Двигайте → Настраивайте → Добавляйте → Скрывайте. Oxirida payoff: "Теперь всё по-вашему!"
- Shrift oq, qalin, geometrik sans, markazda, ekranning ~80% balandligida (y ≈ 1540/1920).
- Har so'z ~1.5–2.5 s turadi. Kirishi tez fade-in, chiqishi fade + blur. 7.2–9.3 s oralig'ida ataylab matn yo'q.
- Final matn ikki qator, ikkinchi qator o'ngga surilgan (zinapoya), pastdan yuqoriga slide + fade bilan chiqadi.
- Doimiy elementlar: logotip yuqori chapda, yuridik disklaymer pastda (kichik, yarim shaffof).

## Ritm
- O'rtacha bit ~2.2 s; jami 6 ta mazmunli bit + intro + packshot.
- Kirish juda tez: 1.3 s ichida logo, aylanish va UI. Bu ilk soniyalarda tomoshabinni ushlab qoladi.

## Sarf promo uchun nimani olish kerak
1. Hard cut yo'q, bitta uzluksiz 3D kamera.
2. Ilova UI'sini qalin glass kartalarga ajratib, Z bo'yicha parallaks bilan ko'rsatish.
3. "Barmoq" o'rniga o'ziga xos kursor-qahramon (shar yoki boshqa ob'ekt) bilan bosish va sudrash, final o'tishni ham u bajaradi.
4. Bitga bitta fe'l, oxirida brend payoff.
5. Ichma-ich zoom bilan intro, ob'ekt orqali wipe bilan packshot.
6. Sber brendi (logo, ranglar, matnlar) ko'chirilmaydi, faqat uslub va harakat tili olinadi.
