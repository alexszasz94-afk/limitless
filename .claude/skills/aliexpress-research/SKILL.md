---
name: aliexpress-research
description: Caută pe AliExpress produse noi bune de dropshipping, care trezesc o emoție puternică în video și se pot exagera vizual. Folosește la „research produse”, „produse noi”, „caută pe AliExpress”, „ce produs mai încercăm”.
---
# Research de produse pe AliExpress (emoție + exagerare)

Scop: o listă scurtă (5–10) de produse pe care **nu le rulează aproape nimeni organic**, care lovesc o emoție în primele 3 secunde și se pot exagera în video. Szasz alege; nimic nu intră în producție fără „da” de la el.

Argumente opționale: o nișă / un sezon / o emoție (ex. `aliexpress-research cadouri de Crăciun pentru mame`). Fără argument → sezonul de acum + evergreen.

## 0. Înainte
- Citește `docs/09-reguli-produs.md` (filtrul) și, din platformă, colecțiile `products` și `finder` — ca să nu propui ce avem deja sau ce rulează deja mulți.
- Citește `lessons` (Mistakes log).
- Research-ul e gratis (doar căutări web). Nu genera imagini/video aici și nu folosi Apify fără acordul lui Szasz pe cost.

## Regula de saturație (14 nov 2026, Szasz)
NU verificăm rețelele sociale la research. Dacă un produs e „nerulat” ne dăm seama din două lucruri de pe AliExpress:
1. **numărul listării** — cu cât e mai mare, cu atât e mai nou (14 nov 2026: cele mai noi încep cu `32568134…`; forma `1005…` = aceeași listare minus 2251799813685248);
2. **numărul de comenzi** — puține sau deloc = nu l-a prins încă nimeni.
Cel mai bun semn: tip de produs care există DOAR în listări noi, cu comenzi puține. Dacă același produs apare și în listări vechi cu mii de comenzi → e vechi relistat, afară.
Țintă: produse cu cel mai mare potențial pe ecran dintre cele prea noi ca să le ruleze cineva. Fără Apify și fără căutări pe Instagram/TikTok la pasul ăsta.

Învățat la runda 3 (14 nov 2026, „apărute în ultimele zile”): listările cu cele mai mari numere (ultimele zile) sunt aproape toate marfă banală sau produse vechi relistate — din ~165 de căutări au ieșit 3 produse. Zona bună e cea de **2–6 săptămâni**: tip de produs care există doar în listări noi, cu zeci de comenzi, nu mii. Acolo se caută întâi.

Învățat la rundele 4–5 (25 nov 2026):
- **Calibrarea numărului de listare:** crește ~5,3 milioane pe zi (14 nov maxim ≈ `3256813444…`, 25 nov ≈ `3256813510…`). „Ultimele N zile” = maximul de azi minus N × 5,3 milioane. Maximul de azi se ia din 3–4 căutări cu `?SortType=create_desc`.
- `?SortType=create_desc` (cele mai noi întâi) e sortarea bună pentru listări proaspete.
- Szasz (25 nov): gândește ca un dropshipper care trebuie să scoată 10.000 $ repede, după playbook-uri (`playbooks/esteban.md` §Produs, `playbooks/od-produse.md` §0 și §5): wow fără sunet, mic și ușor, preț ≥ 39 $, nișă pasionată, nou. **Produse generale, nu doar de Crăciun.** Livrabilul include un **top 15** cu nișa potrivită la fiecare.
- Nișare custom: caută baze care apar deja în mai multe teme/nișe la vânzători diferiți (ex. lumina cu aripi: câine, cal, alergători, motociclete) sau cu „custom/personalized” în titlu.
- Căutările se fac cu agenți `web-fetch` (WebFetch nu mai e direct); fiecare se oprește la ~30 de pagini, deci max ~22 de căutări pe agent, cu lista de căutări scrisă în prompt.
- Pozele produselor foarte noi sunt adesea generate pe calculator (una avea filigran de AI): nimic nu se filmează fără probă.

Reguli de la Szasz (25 nov 2026, seara):
- La fiecare produs din top scrii și **principiul din spatele lui**, **ce alte produse am putea inventa noi pe același principiu** și **nișele în care să le rulăm** (caseta „Invent next on the same principle” de pe board, dicționarul `INV` din `products/ideas/board/build_board.py`). Sunt idei: cer furnizor care chiar le poate face.
- **1688 și Alibaba.com nu se pot căuta de aici**: pagina de căutare cere verificare cu glisor (CAPTCHA), testat 25 nov. Nu se ocolește. Căi: Szasz caută logat și trimite linkuri/capturi, un agent de sourcing, sau un scraper plătit cu acord pe cost.
- Căutarea pe produse generale din ultimele 5 zile (casă, bucătărie, mașină, grădină, jucării, cadouri) a ieșit aproape goală în 2 runde: listările proaspete din zonele astea sunt marfă ieftină sau produse vechi. Lucrurile noi cu comenzi apar la animale și la decor cu lumină.

**ȚINTA (regula 25 nov 2026, Szasz): femei 35+, organic pe Facebook, la tot.** Fiecare produs se judecă prin ochii ei: îl cumpără pentru animalul ei, pentru casă sau cadou (soț, copii, nepoți, părinți). „Cui i-l vinzi” se scrie din perspectiva ei (ex. nu „pasionați de mașini”, ci „soții care cumpără pentru el”). Se pot propune și produse mai scumpe (99–169 $) când produsul duce prețul.

Învățat la runda 6 (26 nov 2026) — CUM SE CAUTĂ FĂRĂ PAGINI GOALE:
- Agenții `web-fetch` trag paginile foarte repede; la 20+ căutări una după alta AliExpress întoarce pagini goale (în runda 6: 15–19 din 22 goale la fiecare agent). **Regula: tranșe de 7–10 căutări, UNA CÂTE UNA (nu două deodată), apoi pauză de 2,5–4 minute** (`sleep` în fundal) înainte de tranșa următoare. Așa s-au citit 33 din 33.
- Căutările scurte merg (2–3 cuvinte: `cardinal-memorial-light`, `memorial-wind-chime`); cele lungi cu „new design / 2027” dau „did not match any products”.
- Cere la fiecare pagină și cele 2 listări cele mai vândute de orice vârstă: așa vezi pe loc dacă tipul e vechi.
- Szasz (26 nov): topul se face **fără produse de Crăciun** (și fără alte sărbători). Pe board există filtrul „Not Christmas”.
- Pentru femei 35+ au ieșit cel mai bine: piese memoriale (cardinal, animale), amintiri personalizate, cozy, grădină și păsări.

Învățat la runda 7 (2 dec 2026) — CEREREA DOVEDITĂ (Meta ads + TikTok Shop):
- Ce se poate citi de aici: AliExpress (comenzi, rating), Temu și Made-in-China (doar prețuri, fără vânzări). NU se pot citi: Alibaba, 1688, DHgate, CJ Dropshipping, Amazon, Shein, Etsy, Meta Ad Library (captcha, 403 sau pagini goale).
- Pentru cerere se citesc paginile publice ale uneltelor de urmărit: `eachspy.com/dropshipping-ads/` (reclame active în Meta Ad Library, cu număr de reclame pe produs), blogul FastMoss (`fastmoss.com/blog/...`: bucăți vândute pe TikTok Shop SUA, pe săptămână / produse noi / Black Friday), `trendtrack.io` (reach și zile de rulare), `sellthetrend.com` (doar venit estimat). Niciuna nu dă vârsta cumpărătorilor.
- Metoda bună: întâi iei tipurile de produs cu cifre de acolo, apoi le cauți țintit pe AliExpress (`?SortType=total_tranpro_desc`) ca să vezi prețul de furnizor și comenzile. Diferența dintre prețul din reclamă și cel de furnizor arată marja (ex.: șal încălzit 89,99 $ în reclame vs. 15–24 $ la furnizor).
- Pe categoriile generale de modă, AliExpress arată doar marfă veche și foarte ieftină (0,33–8 $); nu se caută așa.
- Haine și încălțăminte = mărimi și retururi; pe board vin după produsele fără mărimi. Verifică poza: modelele foarte tinere și siglele de brand din poză scot produsul (ex. un set de trening cu 10.000+ comenzi a fost scos pentru asta).
- Mai multe chaturi împing pe aceeași ramură: înainte de push, `git pull --rebase`.

**REGULA „CEVA UNIC” (2 dec 2026, Szasz): „trebuie mereu ceva unic ca să fie viral”.** La fiecare produs scrii care e elementul unic care se vede în video (funcție ascunsă, transformare, iluzie, ceva ce varianta obișnuită nu are). Fără el, produsul nu intră în top, oricâtă cerere ar avea. La haine: caută piese cu un „truc” (se poartă în mai multe feluri, modelator ascuns, buzunare ascunse, iluzie optică, se transformă), nu categorii generale.

## 1. Semințe de căutare (15–25 de căutări, în engleză)
Pornește de la **emoție**, nu de la categorie. Câte 2–4 căutări pe fiecare:

| Emoție | Ce cauți | Exemple de cuvinte |
|---|---|---|
| Cozy / căldură | senzație care se „simte” prin ecran | heated, plush, oversized, weighted, glowing |
| Cadou + reacție | cadou care scoate o reacție mare (mamă, iubită, bunic, copil) | gift for mom, personalized, surprise, keepsake |
| Nostalgie / copilărie | obiect care aduce înapoi o amintire | retro, 90s, childhood, vintage toy |
| Grijă / protecție | bebeluș, animal, părinte în vârstă | baby safety, pet, anti-fall, night light |
| Animale de companie | reacția animalului e vârful | cat, dog, pet bed, interactive pet |
| Umor / absurd | produs amuzant sau ciudat la prima vedere | funny, prank, giant, weird, novelty |
| „Prea bun ca să fie adevărat” | efect vizibil pe loc, satisfăcător | instant, magic, self-, automatic, satisfying |
| Nișă pasionată | fani care se recunosc imediat | racing, fishing, gym, golf, camping, gamer |
| Nesiguranță / problemă | problemă vizibilă + rezolvare vizibilă | posture, snoring, hair, sleep, back |
| Sezon | fereastra de acum (iarnă, Black Friday, Crăciun, Valentine's…) | christmas, winter, valentine |

Cum cauți (verificat 12 nov 2026 — merge cu WebFetch):
`https://www.aliexpress.com/w/wholesale-<cuvinte-cu-liniuță>.html?SortType=total_tranpro_desc` (sortat după comenzi).
Cere din pagină: titlu, preț, „sold”, rating, link. Dacă pagina dă captcha/login → încearcă alte cuvinte sau WebSearch (`site:aliexpress.com <cuvinte>`); nu inventa cifre.

Învățat la prima rulare (13 nov 2026):
- Paginile de produs (`/item/<id>.html`) cer login → nu se pot citi. Prețul, „sold” și ratingul se iau din pagina de căutare; livrarea rămâne „neverificat” până o verifică Szasz sau comandăm.
- Maxim ~6 căutări deodată; la mai multe, unele pagini vin goale (se reiau).
- „Nou pe piață” (estimare): numărul listării e mare (în nov 2026 cele mai noi încep cu `32568130…`–`32568134…`) ȘI apar deodată multe listări noi pentru același produs. Caută apoi numele exact al produsului ca să vezi tot valul.
- Căutarea web NU vede Instagram/TikTok → concurența organică se scrie „neverificat”; numărătoarea reală cere Apify (cu acordul lui Szasz pe cost).
- Board: pagina se generează în `products/ideas/board/` și se publică drept artifact (UI în engleză).

Învățat la a doua rulare (13 nov 2026, board de 30):
- Pozele: pagina de căutare dă și poza produsului (`ae-pic-a1.aliexpress-media.com/kf/...`). Se descarcă, se verifică pe o foaie de cadre (poza = produsul din link?) și se pun în board ca imagini încorporate (artifactul nu încarcă poze din afară).
- AliExpress blochează după ~8 căutări: pagini goale 2–4 minute; rezultatul gol se ține minte 15 min pe același URL → la reluare schimbă ordinea cuvintelor.
- Sortarea după comenzi îngroapă listările noi; fără `SortType` apar mai multe noi (bune pentru descoperire), apoi o căutare sortată pe numele exact.
- Prețul „$1.09” / „FREE with any purchase” e promoție de bun-venit, nu prețul real → scrie „preț real neafișat”.
- Număr de listare nou + zeci de mii de comenzi = produs vechi relistat, nu produs nou.
- Semințele scurte, concrete (2–3 cuvinte, numele produsului) merg; cele generice („christmas gift 2026 new”) nu dau nimic. Randament: ~1 produs la 3 căutări la decor, mult mai slab la „cozy/amuzant”.
- Pe board, fiecare produs are eticheta: Fresh wave (mai mulți vânzători noi) / Fresh, one seller / Already known, și 2 concepte pe familiile noastre de hook.

Surse în plus (WebSearch): „trending dropshipping products <luna anul>”, „tiktok made me buy it <nișă>”, Google Trends pe numele produsului. Astea dau doar idei — cifra de comenzi se ia tot de pe AliExpress.

## 2. Triere rapidă (aruncă imediat)
- Personaje / branduri / echipe / celebrități (IP) — afară. Forma generică e OK.
- Afirmații medicale (dureri, circulație, slăbit) — afară.
- Produse pentru adolescenți / școală / anime / scule de muncă — public fără bani.
- Fragil, foarte mare, cu baterii problematice, cu mărimi complicate (retururi).
- Rating sub 4,5 sau sub ~100 de comenzi fără nicio altă dovadă de cerere.
- Nu se poate vinde cu ≥ 38,99 $ (singur sau ca set).
- E deja în `products` / îl rulează > 4 conturi organice.

## 3. Scorul de emoție și exagerare (0–10 fiecare, total /50)
Pentru fiecare produs rămas, răspunde scurt și dă nota:

1. **Emoție în 3 secunde** — ce simte omul și cine anume (mama, proprietarul de pisică…)? Dacă nu poți spune într-o propoziție → max 3.
2. **Se poate exagera** — există o versiune „la maximum” a scenei, care rămâne adevărată despre produs? (vezi §4)
3. **Reacție filmabilă** — față de om / animal / copil care reacționează mare la produs.
4. **Se înțelege fără sunet** — în 1–3 s se vede ce e și ce face.
5. **Comentarii și share** — stârnește „îmi trebuie”, „trimite-i lui X”, ceartă sau râs.

Sub 30/50 → nu intră în listă.

## 4. Exagerare cinstită (regulă)
Exagerăm **scena, reacția și situația**, niciodată **ce face produsul**.
- DA: reacție uriașă, problemă dusă la absurd (doarme pe balcon de frig), scară comică, numărătoare 3-2-1, „Do NOT let a ___ mom see this”, 10 bucăți în loc de una, comparație cu alternativa ridicolă.
- NU: efect pe care produsul nu-l are, before/after fals, cifre neverificate, poveste falsă de „handmade”, magazin real în imagine.
- Testul: *un client care revede videoul după ce a primit produsul se simte păcălit?* Dacă da → ideea de exagerare se schimbă sau produsul iese.

Pentru fiecare produs scrie **2 idei de hook exagerat** (în engleză, text pe ecran + ce se vede), fiecare legată de un concept dovedit din `playbooks/carti-marketing-psihologie.md` §3 (3-2-1 reveal, gifting, pattern interrupt, problem/solution, reacție + unboxing…).

## 5. Verificări de dropshipping (pe ce a trecut de §3)
Deschide pagina produsului (WebFetch) și notează, cu link:
- **Cerere:** comenzi („sold”), rating, nr. de recenzii. Google Trends dacă e clar numele.
- **Cost:** preț + livrare în SUA; termenul de livrare (ideal ≤ 12 zile; peste 20 → risc de chargeback).
- **Marjă:** preț de vânzare propus (≥ 38,99 $) − cost − livrare. Țintă: costul total ≤ ~1/3 din preț.
- **Concurență (regula 14 nov):** se judecă după numărul listării + comenzi, vezi „Regula de saturație”. (Vechi, nu se mai face:) WebSearch `site:instagram.com/reel <nume produs>` și `site:tiktok.com <nume produs>` + colecția `finder`. Notează câte conturi ai găsit. E o estimare grosieră → scrie „estimare”, nu cifră sigură. > 4 conturi active → doar dacă avem un unghi pe care ei nu-l fac.
- **Se poate produce:** Kling 4.0 + Nano Banana Pro îl pot reda fidel din poze? (fără text mărunt, fără mecanisme fine care driftează, fără IP)
- **Variante:** culori / teme / personalizare posibile (pentru mai târziu).

## 6. Ce livrezi
Fișier `products/ideas/aliexpress-<AAAA-LL-ZZ>.md` + rezumat în chat, în română, simplu. Pentru fiecare produs:

```
## <N>. <Nume scurt> — scor <xx>/50
Link AliExpress: …
Emoția: <o propoziție: cine simte ce>
Cifre (de pe pagină, data): preț … · livrare … · sold … · rating …
Preț de vânzare propus: … $ → marjă ≈ … $
Concurență organică (estimare): … conturi — linkuri
Hook exagerat 1 (EN): "…" — ce se vede
Hook exagerat 2 (EN): "…" — ce se vede
Riscuri: …
Ce NU știm încă: $/1M views (test order), …
```

Sus de tot: **top 3 recomandate** și de ce, într-o frază fiecare.

Reguli la livrare:
- Orice cifră are link și dată. Ce nu ai putut verifica se scrie „neverificat”.
- „Va merge” nu se scrie. Produsele sunt **ipoteze** până la cifrele noastre (pilot → `results`).
- Verifică singur lista înainte s-o trimiți: fiecare link se deschide, produsul din link e cel descris, niciun IP scăpat.
- Commit + push.

## 7. După ce alege Szasz
- Produsul ales → skill `product-sheet` (referințe), apoi `pilot-video` (obligatoriu).
- Dacă zice el: adaugă-l în colecția `products` din platformă.
- Ce a ieșit prost în research (link mort, cifră greșită, produs cu IP) → skill `log-lesson`.
