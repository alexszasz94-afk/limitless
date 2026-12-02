# B-roll Puffly Pens — analiză cadru cu cadru (ref DgYbnqXOFFU, 4.0–13.2 s → 0–9.2 s în clip)
| t (clip) | cadru | ce se întâmplă exact |
|---|---|---|
| 0–2.57 | 3/4 peste insulă de bucătărie (marmură albă, dulapuri albe cu ghirlandă și luminițe, brad aprins în dreapta-spate, lustră), cană de cacao stânga, castron cu clementine + lumânare + crenguță de brad | cutia albastră deschis „Puffly Pens” (12 markere colorate vizibile prin fereastră, om de zăpadă stânga-jos, brăduț dreapta) stă oblic jos-stânga; mâna dreaptă a femeii (unghii roșu închis, inel auriu, mânecă crem) apasă cutia și trage tava cu markere spre dreapta afară din cutie; apoi ia un marker roz și scoate capacul roz spre cameră (prim-plan) |
| 2.57–3.57 | peste umăr, masă de lemn închis, scaune tapițate, fereastră, consolă cu poză și ghirlandă | băiat (păr castaniu, pulover bleumarin) colorează cu marker roșu conturul unei mașinuțe pe foaie albă; pe masă cutia, farfurie cu fursecuri decorate, bol cu globuri roșii/aurii, markere împrăștiate |
| 3.57–5.82 | aproape de sus | mașina colorată roșu cu roți gri; mâinile copilului țin foaia stânga/dreapta; mâna femeii ține un uscător de păr alb, mic, deasupra și suflă; cerneala se umflă în relief 3D lucios |
| 5.82–7.58 | 3/4, masa de lemn | alt copil (pulover tricotat de Crăciun crem cu roșu/verde) ține foaia; cap de unicorn colorat (față roz, coamă mov-albastră, corn auriu); uscătorul din lateral, coama se umflă |
| 7.58–9.2 | de sus | Moș Crăciun complet umflat (căciulă roșie, barbă albă pufoasă, față piersicie, nas roz); degetul arătător al copilului (pulover verde închis) apasă barba moale de 2 ori |
Text ars: sus „DON'T show this…” (0–7.58), apoi „Comment “Draw” if you want one! 💕” (7.58–9.2).

## 3 B-roll-uri noi (2 dec, Szasz): camere noi de Crăciun + alte desene, Seedance 2.5 video_edit 720p, input = acest clip (media 1f26d135), 78 credite/video
| # | cameră (ref) | desene (mașină → / unicorn → / Moș →) | job |
|---|---|---|---|
| B1 | fermă, carouri roșii, grinzi (0b7e015b, room1-farmhouse.png) | brad / om de zăpadă / omuleț de turtă dulce | 100bfcec-e668-460e-98c7-a626aaa0dcdc |
| B2 | scandinavă, ninsoare (16cfe272, room2-scandi.png) | ren / baston de bomboană / ciorap de Crăciun | 34cc7c69-0026-4780-892d-2d716aea5931 |
| B3 | elegantă, bleumarin + verde (84c20f5c, room3-navy.png) | cadou cu fundă / căsuță de turtă dulce / pinguin cu căciulă | f89a1463-05cd-4087-aa89-b7ca91f228d2 |

## Runda 2 (2 dec) — a doua trecere pe videourile din runda 1
- B1: input 100bfcec + room1 → job f404a9e2 (doar sufrageria 2.5s→final)
- B2: input 34cc7c69 + room2 → job 890f16fc (doar sufrageria 2.5s→final)
- B3: input f89a1463 → job 6cd8024a (doar ștergerea textului „Comment Draw…” 7.3s→final)
Motiv: desenele din runda 1 sunt bune; se schimbă doar ce a picat.
- Verificare runda 2: B2 OK (sufragerie scandinavă), B3 OK (text șters). B1 a picat din nou (scaune crem, comodă gri, poză) → runda 3 job 713e40f8 pe f404a9e2, cu fundalul descris obiect cu obiect (ce se scoate → ce se pune).
- Lecție: „schimbă doar camera” nu ajunge; trebuie numit fiecare obiect din original și cu ce se înlocuiește.
- Runda 3 B1 (713e40f8): OK — fundal fermă cu brad/ciorapi în toate cadrele de la masă; desene neschimbate. Masa a rămas lemn închis (acceptabil).

## Runda 4 (2 dec) — feedback Szasz: ultimul cadru mai umflat + analiza mea
- Găsit la analiză: desenul din ultimul cadru prea plat la toate 3 (turtă dulce cel mai plat); B3 are încă scaunele crem tapițate ale lor (camera noastră are catifea verde); B1 masa lemn închis (minor, rămâne).
- Joburi: B1 0ecc4c45 (pe 713e40f8), B2 fa747567 (pe 890f16fc), B3 ccb36be7 (pe 6cd8024a + room3).
- Plan: din rezultat iau DOAR segmentele reparate (ultimul cadru; la B3 și cadrele de masă) și le lipesc la tăieturile exacte în finalul bun.
- B2 r4 (fa747567) RESPINS: a transformat toate desenele în ciorapi, a pierdut steaua. LECȚIE: la video_edit pe tot clipul, o schimbare cerută pe un cadru se întinde pe tot. → editez DOAR segmentul tăiat.
- B3 r4 (ccb36be7) OK pentru scaune verzi (catifea) + desene intacte → devine baza B3; pinguinul tot plat.
- Segmente ultimul cadru, încetinite 2x (~3s), editate separat: B1 1cd0626f (media 4d66a8e5), B2 8b9ffa5a (192246ba), B3 a3acd451 (070abcee). Se accelerează 2x și se lipesc la tăieturi: B1 7.5, B2 7.5417, B3 7.4167.
- B1 r4 (0ecc4c45) RESPINS: toate desenele au devenit turtă dulce (aceeași propagare).
- FINAL r4: B1 = r3 0–7.5 + ultimul cadru editat (1cd0626f) accelerat; B2 = r3 0–7.5417 + 8b9ffa5a; B3 = ccb36be7 (scaune verzi) 0–7.4167 + a3acd451. Verificat cadru cu cadru: desene intacte, finaluri umflate, degetul apasă în spumă.
