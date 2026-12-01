# Puffy pens (produs nou, 1 dec 2026) — markere care se umflă la căldură

Competitor: @pufflypens (Instagram), cutia „Puffly Pens” (albastru deschis, om de zăpadă + brad, „Draw Heat Puff!”), 12 markere; desenezi, sufli cu uscătorul de păr și cerneala se umflă în spumă 3D.
Reeluri de referință (descărcate în `new-dec1/ref*/original.mp4`):
| ref | cod | like / comentarii | hook | text |
|---|---|---|---|---|
| ref | DgYbnqXOFFU | 777 / 373 | oameni iau cutii de pe palet în Target | „DON'T show this to a parent with kids that DRAW 🎨” → „Comment “Draw” if you want one! 💕” |
| ref2 | DgWGd1hhvrN | 422 / 70 | mama scoate cutia de sub o pătură | „POV: you found the BEST Christmas gift for kids 🤩💕” → „Comment “DRAW” if you want one! 🎨” |
| ref3 | DgYASW_FdzY | 173 / 71 | femeie ghemuită în Walmart, șocată, arată raftul | „PARENTS.. RUNN to Walmart 😱” → „Jk we sell them 🎨” |
| ref4 | DgV6f-gM0R_ | 1.267 / 100 | bunicul acoperă ochii fetiței în Target, surpriză | „PARENTS.. Forget about BORING Christmas gifts! 😱🤩” → „Comment “DRAW” if you want this! 💕” |
B-roll comun: bucătărie (scoate markerele) → băiat colorează mașina → uscătorul umflă mașina → unicorn → Moș Crăciun apăsat cu degetul.
Analiza Higgsfield ref: `ref/analysis-a223ede0.json`.

## Genjutsu (Szasz 1 dec): hf_mult_replace_object 720p, video întreg, textul șters de Genjutsu
Fundaluri noi (nano banana pro): magazin tip warehouse 54d65f27 (`bg/store.png`), bucătărie 1 ed58dfc0 (`bg/kitchen.png`), sufragerie cu șemineu e8a4dc5b (`bg/dining.png`). Personaje: character-46/47/48.
Run 1 (98 credite/video): g1 5c8a7a18 (TEXTUL a rămas), g2 998f2bd4 (scenele de la masă neschimbate), g3 4fe5e3d3 (lipsește raftul, scene amestecate), g4 7d906800 (mașina desenată goală, doar contur) → toate refăcute.
Run 2: g1 19f37b20, g2 cd7662e0, g3 e94e9566, g4 b4f2ed48.
Run 2 rezultate: g1 19f37b20 (text ȘTERS, magazin+oameni noi; bucătăria/sufrageria au rămas originale) → FINAL v1; g2 cd7662e0 (totul schimbat, dar textul a rămas pe hook) → îmbinat: hook 0–3.375 din run1 (fără text) + 3.375→ din run2 = FINAL v2; g4 b4f2ed48 (totul bun, text șters, mașina colorată) → FINAL v4; g3 e94e9566 (scene corecte, dar textul a rămas tot videoul) → refăcut a 3-a oară.
LECȚIE: Genjutsu șterge textul doar uneori (2 din 4 la run 2); îmbinarea la tăieturi între rulări salvează videoul.
Montaj (`out/montage.sh`): Genjutsu 720p → 1080x1920, textul lor cu emoji noi (`out/c*.png`, ✨ se vedea slab → 🎄), schimbarea textului pe tăietura cu Moș Crăciun, sunetul originalului. FINAL: `out/puffy-v1.mp4`, `out/puffy-v2.mp4`, `out/puffy-v4.mp4`.
Run 3: g3 25287226 (text șters, raft, ordine corectă, unicorn; doar ultimele 1.7 s cu „Jk we sell them” rămas) → îmbinat: run3 0–10.1667 + Moș Crăciun din run1 (10.2083→, fără text) = FINAL v3 `out/puffy-v3.mp4` (text pe un rând, 62 px).
## ref5 — DgYpwDHz-IM (@pufflypens, 1 dec, 10.694 like / 872 comentarii — cel mai tare): angajat Walmart cu vestă albastră lângă paletul cu cutii, mame iau cutii; același B-roll. Text: „Walmart X Girl moms 😱” → „Jk we sell them 💕”. Video Higgsfield 0536370a. Genjutsu: 48d9514e-2cb8-4e53-9b74-9629790e2025.
- ref5 Genjutsu 48d9514e: hook + bucătărie perfecte (text șters), dar de la 6.5 s a scris „Jk we sell them” în mijlocul cadrului → îmbinat: g5 0–6.5 + B-roll-ul din g4-run2 de la 7.25 (aceeași filmare, fără text, sufragerie nouă) = FINAL `out/puffy-v5.mp4` (12.9 s). Text: „Walmart X Girl moms 🤭” → „Jk we sell them 🎁”.
LECȚIE: Genjutsu poate muta textul în alt loc în loc să-l șteargă; B-roll-ul comun al reelurilor se poate refolosi între videouri prin îmbinare la tăietură.

## 4K Topaz (Szasz: „dă-le upscale cu Topaz la 4K”)
Topaz video 2160p 9:16 pe montajele finale (cu text și muzică): v1 8290e03a, v2 b67cbf68, v3 d327b664, v4 55e49ef5, v5 c09906a6 → `out/puffy-vN-4k.mp4` (2160x3840, 30 fps, sunetul păstrat, 66–89 MB).
Descrieri Facebook: în chat (1 dec), cuvânt-cheie „DRAW”.
