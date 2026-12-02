# START — citește doar asta la un chat nou (actualizat 6 nov 2026)

Fișier scurt, ca un chat nou să nu se blocheze citind tot. Nimic nu s-a șters: istoricul complet e în `docs/02-reguli.md` (toate regulile, datate) și în celelalte fișiere. Le deschizi DOAR când lucrul de acum le cere.

## Unde am rămas
- **2 dec — SKI SUIT: două videouri pe terase de Crăciun în lucru (cerute de Szasz: fundal mai diferit + decorațiuni de Crăciun; „fă ambele”, „cu muzică de Crăciun montate”).** Fundaluri: `refs/bg-terrace-v4-xmas-1.jpg` (pergolă de lemn deschis cu ghirlande, brad, felinare; job `16e68eba…`) și `refs/bg-terrace-v4-xmas-2.jpg` (pergolă albă cu luminițe, canapea de ratan, sanie; job `b7ed78e7…`). Cadre-cheie apă: `refs/key-water-*-x1.jpg` / `-x2.jpg`. Joburi Genjutsu 720p (clip de mișcare `motion/turq-drive-v2.mp4`, hook-ul la ~15,4–15,9 s): terasa 1 `699953c0-4ec6-4c1c-b533-63c0c8a44ce6`, terasa 2 `60164d73-ca1e-44d0-ac10-dc07922f8a21`. După: montaj brut ca la v3 (README), verificat cu originalul (colanți strâmți în primele secunde! dacă nu, cadrul 2 se reface separat cu `motion/turq-shot2-drive.mp4`), apoi `creator-kit/engine/montage.py` cu textul „I poured water on it.\nWatch what happens 💧” (size 72, y 0.1) + muzică (v3b a folosit Mariah, drop 53,4 → music_start 52,9, music_duck 0,5; următoarele: Bublé 35,35 și Wham 0). Deja montat și trimis: `creator-kit/output/ski-turquoise/ski-turquoise-v3b-FINAL.mp4` (v3b + text + Mariah).
- **2 dec — SKI SUIT turcoaz v3b GATA, așteaptă aprobarea lui Szasz:** `products/ski-suit/out/ski-turquoise-v3b.mp4` (17,8 s). Fundal nou `refs/bg-terrace-v3-A.jpg` (același tip de loc, altă terasă; regula precizată în 02-reguli, 2 dec), apa vizibilă la început și la turnat, curea corectă, cizme crem, colanți albi strâmți, tăieturi ca în original (0,50 / 7,00 / 13,67 / 14,33 / 14,83 / 15,88 față de 0,47 / 6,94 / 13,67 / 14,37 / 14,83 / 15,87). Rețeta: brut job `0551500f…` (clip de mișcare `motion/turq-drive-v2.mp4`, hook-ul mutat la 15,40–15,87 s) + cadrul 2 regenerat separat (job `9452e68e…`, `motion/turq-shot2-drive.mp4`, fiindcă în brut avea pantaloni largi 1,5 s). Montaj: `[hook = brut 15,396–15,896] + [cadrul 2 nou încetinit 1,0745x la 6,5 s] + [brut 6,5–15,375] + [brut 15,917–sfârșit]`, sunet = reelul. Rămas diferit: apa la turnat mai subțire decât în original; cadrul 2 e cu ~0,1 s în urmă; sunetul e al reelului. Sold: scăderile mari vin din alte chaturi (Seedance + Genjutsu 1080p în lista de generări). Roșu și negru: se refac după aceeași rețetă DOAR după ce Szasz aprobă turcoazul.
- **2 dec — SKI SUIT turcoaz v2 GATA, așteaptă aprobarea lui Szasz:** `products/ski-suit/out/ski-turquoise-v2.mp4` (17,8 s). Szasz a respins v1 (apa aproape invizibilă, fundal prea diferit). Regula nouă (02-reguli, 2 dec): se schimbă DOAR personajul și locul; locul = aproape identic cu originalul. Rețeta v2: terasă refăcută din cadrul original (`refs/bg-terrace-v2.jpg`), cadre-cheie cu apa ca referințe (`refs/key-water-*.jpg`), curea corectată (`refs/suit-front-v2.jpg`), hook-ul mutat în mijlocul clipului de mișcare (`motion/turq-drive-v2.mp4`) și pus înapoi la început în ffmpeg (accelerat 2,41x, Genjutsu îl lungise), ultimul cadru refăcut separat (`motion/turq-final-drive.mp4`, accelerat 2,3x). Rămas diferit de original: apa mai subțire, cizme bej, în ultimul cadru ea stă puțin mai departe de cameră, sunetul e al reelului. Cost v2: ~151 credite + ultimul cadru. ATENȚIE sold: 3.338 → 2.845 între 06:40 și 06:52 UTC (−493), deși aici s-a rulat doar un clip de 2,6 s; lista de tranzacții nu s-a putut citi (eroare unealtă) — de verificat de Szasz (alte chaturi?). Roșu și negru se refac la fel DOAR după ce Szasz aprobă turcoazul.
- **1 dec — produs nou: SKI SUIT (costum de schi o piesă; brand original Sportvers)**: copiem reelurile întregi cu Genjutsu motion control 720p + personaj real din `creator-kit/library/characters/` + fundal nou 4K GPT Image 2.6 + costumul păstrat exact (referințe făcute din cadrele reelului, fără watermark). Tot în `products/ski-suit/` (README cu ID-uri, `prompts/`, `refs/`, `ref/analysis-*.json`). **Turcoaz (`De8iUWYRHCj`) GATA v1:** `products/ski-suit/out/ski-turquoise-v1-hook.mp4` (17,8 s, fără watermark, tăieturi identice; hook-ul de 0,47 s l-a sărit Genjutsu → refăcut în ffmpeg din cadrele noastre cu apa). De știut: catarama a ieșit clemă neagră (în original e în culoarea costumului), cizmele bej în loc de crem, sunetul e încă al reelului. Cost real: 139,5 credite (126 video + 13 imagini + ~0,5 analiza). **Roșu (`DfOlCDixinb`) GATA v1:** `out/ski-red-v1-hook.mp4` (21,1 s; personaj 22, showroom nou; hook-ul ieșise de 1,5 s → tăiat la 0,54 s ca în original, deci videoul e cu ~1,2 s mai scurt decât reelul). **Negru (`DgUZ4jLCP6g`) GATA v1:** `out/ski-black-v1.mp4` (26,0 s; personaj 30, magazin nou). Fără watermark la amândouă. DEFECTE de reparat doar cu rulare nouă: roșu — cizmele au litere albe inventate; negru — mănușa are text alb inventat în prim-planul de la ~22 s și ochelarii un text mic. Cost real roșu+negru: 362 credite (336 video + 26 imagini); total sesiune 501,5; sold 3.489. **Pasul următor:** Szasz vede v1 → muzică/text/caption la montaj → postat și măsurat.
- **27 nov — produs nou Tornado Vortex Lamp, brand „VortiGlow” (pilot)**: concept Szasz „the problem vs the solution” — cameră de supraveghere alb-negru (copil agitat, mama doarme) → unboxing de sus → USB în priză → lampa pornește lângă copil → doarme. Pilot fără sunet: `products/tornado-vortex-lamp/out/vortiglow-pilot-v1-silent.mp4` (19,3 s). Tot (video real de funcționare, cadre, clipuri, logo, prompturi, verificări) în `products/tornado-vortex-lamp/` — citește `ref/how-it-works.md` și `frames/README.md`. Cadre cu GPT Image 2.6 2k (cerut de Szasz aici), video Kling 4.0. De știut: tornada reală se formează în ~6 s (Kling o grăbește → încetinit la montaj); produsul = modelul cilindric din linkul 3256813086972932; nu scriem că lampa adoarme copiii. **Pasul următor:** Szasz vede pilotul → corecturi / muzică → postat și măsurat; proba fizică și materialul tubului încă neverificate.
- **2 dec — research produse (skill `aliexpress-research`)**: board de 77 de produse → https://claude.ai/artifact/8XheU6FkHoaHgTLPfzZ32N , cu două clasamente: (1) top 15 produse NOI fără Crăciun pentru femei 35+; (2) „Selling right now” — 10 produse cu cerere dovedită pe Meta ads / TikTok Shop (șal încălzit pe USB, borcan cu versete, lumină de gât, husă pentru animale, perie de păr, colanți cu blană, cizme, body, cardigan, sutien). Lista în `products/ideas/aliexpress-2026-11-13.md`; script și poze în `products/ideas/board/`. Se pot citi: AliExpress, Temu, Made-in-China; NU: Alibaba, 1688, DHgate, CJ, Amazon, Shein, Etsy, Meta Ad Library. Toate sunt ipoteze. **Pasul următor:** Szasz alege → `product-sheet` → `pilot-video`.
- **7 nov — lot Snoopy (HeatPup), 3 videouri după reelul Grinch „Do NOT let a Grinch mom see this”** (metoda creatorilor: hook Kling video-edit + B-roll v4/v5 + conector + telecomandă + cozy): `products/snoopy-lot-nov7/snoopy-nov7-1..3.mp4` (720p mărit local la 1080x1920; 1080p din Higgsfield doar când zice Szasz).
- Ultimul lucru făcut: **proiectul `seedance-method/`** (separat de halate), testul 02 — reel Snoopy x In-N-Out → nișa **Grinch**.
  - FINAL gata, fără sunet: `seedance-method/tests/02-snoopy-to-grinch/out/FINAL-grinch-1080p-silent.mp4` (îmbinare v5/v4 la tăieturi, verificat la 0,1 s → `out/VERIFICARE-FINAL.md`).
  - **Pasul următor:** montajul (muzică, text pe ecran în engleză, caption „Comment “X” for the link”), apoi 2–3 variante postate și măsurate.
  - Metoda și lecțiile: `seedance-method/SKILL.md`; notițele testului: `.../02-snoopy-to-grinch/NOTES.md`.
- Halatele (Grinch / Snoopy-HeatPup / Prințesă) + kitul creatorilor: rețetele înghețate sunt în `recipes/`, metoda în `docs/11-metoda-one-click.md`.

## Regulile active (rezumat; „cea mai nouă câștigă”, detaliile în 02-reguli.md)
**Unelte**
- Halate / creator-kit: video DOAR **Kling 4.0 (`kling4_0`) 1080p** — `video-edit` pe clipul original FĂRĂ sunet; vocea o face tot Kling. Seedance și Genjutsu NU.
- Proiectul `seedance-method/`: Seedance 2.5 PERMIS; dacă dă `ip_detected` (Grinch, Snoopy) → Kling 4.0 `video-edit`.
- Imagini DOAR **Nano Banana Pro** (`nano_banana_pro`, 9:16, 4k) — regula 7 nov (înainte GPT Image 2.6 / 2.5).
- **Fundaluri MEREU 4K cu GPT Image 2.6** (`gpt_image_2_6`) — regula 1 dec.

**Înainte de orice generare**
0. **Niciun credit fără „da” explicit al lui Szasz** la suma + unealta spuse în același mesaj (regula 27 nov). „Upscale” = Topaz, nu finalizare Seedance.
1. Caută întâi în `recipes/` — ce a ieșit bine se copiază cuvânt cu cuvânt, se schimbă doar `<...>`. Orice modificare se scrie ÎNTÂI în rețetă, datată.
2. Hook copiat: analiza Higgsfield (`video_analysis_create`) + transcriere locală, salvate în `products/<lot>/ref/analysis-<id>.json`. Fără fișierul ăsta nu se generează nimic. Cuvintele vin din analiză.
3. Studiază originalul cadru cu cadru (0,1 s la tăieturi): încotro privește persoana, ce parte a produsului se vede, cine ține ce, harta obiectelor (produs / ambalaj / decor), logica scenei.
4. Citește `lessons` (Mistakes log) din platformă.

**În fiecare prompt**
- Lumina foarte moale și naturală: `prompts/blocks/light-soft-natural.txt`.
- Cadre noi: `prompts/blocks/new-shot-warm-iphone16.txt` (cald, Full HD, iPhone 16, realist).
- Produsul DOAR din referințe („REPRODUCE IT ONE TO ONE from Images N–M”), nu descris în cuvinte. Poza personajului mereu referință directă. Câte o referință pentru fiecare variantă de produs de pe ecran (nu grilă).
- Personajul în prim-plan; personaje doar cu piele deschisă; camere/personaje reale, ≥ Full HD (`creator-kit/engine/tools.py photo-ok` + ochii).

**După generare**
- Compar rezultatul cu originalul, una lângă alta, cadru cu cadru, ÎNAINTE de folosire sau trimis (și ce fac agenții). Nimic neverificat nu ajunge la Szasz.
- Cadrele bune din variante diferite se pot îmbina exact la tăieturi (ffmpeg), fără credite în plus.

**Montaj halate**
- Ordinea: hook → B-roll (îmbracă → săculeți → cozy) → conector → telecomandă. Textul de pe ecran = al originalului, sus, același tot videoul. Muzică de Crăciun în rotație, încet sub hook, drop la tăietura hook → B-roll.

**Lucru**
- Vorbesc cu Szasz în română, simplu. Text de marketing și UI în engleză.
- „Merge” = cifră. Fără cifră e ipoteză.
- Regulă nouă de la Szasz → linie datată în `docs/02-reguli.md` (și în `rules_en` din platformă).
- După fiecare lot: commit + push.
- Platforma = Artifactul din `dashboard/index.html` (date în ArtifactData). Ghidul creatorilor: actualizat după orice schimbare în creator-kit.

## Cum să nu se mai blocheze chatul
- Nu citi la pornire tot `docs/` + `playbooks/` (~500 KB). Citește acest fișier și apoi doar ce cere sarcina.
- Pozele și videourile mari: le verifici pe foi de cadre mici (scale=216), nu încărcate întregi.
- Un chat = un lot / un test. Când se termină, actualizează secțiunea „Unde am rămas” de mai sus, commit + push, și pornește un chat nou.
