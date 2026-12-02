# Ski suit (costum de schi, o piesă) — 1 dec 2026

Metoda (Szasz): copiem reelul întreg cu Genjutsu motion control 720p; personaj real din `creator-kit/library/characters/`, fundal regenerat 4K cu GPT Image 2.6, costumul păstrat exact ca în video (referințe făcute din cadrele reelului, fără watermark).

- `ref/<id>/reference.mp4` — reelurile originale: turcoaz `De8iUWYRHCj`, roșu `DfOlCDixinb`, negru `DgUZ4jLCP6g`.
- `ref/analysis-De8iUWYRHCj.json` — analiza Higgsfield.
- `frames/` — cadre din original. `refs/` — referințele generate. `prompts/` — prompturile exacte.

## ID-uri Higgsfield (turcoaz)
| Ce | Fișier | ID |
|---|---|---|
| Reel (mișcare) | ref/De8iUWYRHCj/reference.mp4 | media `ffb86f57-2c43-41be-8e43-9f283f707c0e` |
| Personaj 02 | creator-kit/library/characters/character-02.jpg | media `7efe1fb5-030c-4f99-b4aa-30083c838826` |
| Fundal terasă 4K | refs/bg-terrace.jpg | job `be6a6468-62c2-40cc-8a23-7c15d8d14706` |
| Costum față | refs/suit-front.jpg (pus pe gri; jobul `aa4fdebc…` e PNG transparent) | media `9f6f5da0-5034-4f21-9636-18f0f23a17f5` |
| Costum gluga sus | refs/suit-hood-up.jpg | job `495e3004-caf6-4524-9cef-0110c2ebf922` |
| Costum în pungă | refs/suit-bag.jpg | job `3df698a1-4e89-4c99-8367-2b38178b3c85` |
| Video v1 | out/ | job `4e2aa49e-1585-4111-81fd-5fe06e993f04` |

De știut: catarama curelei din referințe e dreptunghiulară, în original e mică și rotundă (de verificat în video).

## Roșu și negru (pornite 1 dec, 23:47 UTC)
| Ce | Roșu `DfOlCDixinb` | Negru `DgUZ4jLCP6g` |
|---|---|---|
| Reel (media) | `3904b862-9dbc-46ba-b790-6457e037b325` | `354bbd6e-f4af-4abb-871b-a1152bc45f49` |
| Personaj | 22 → `6273967a-05fa-4471-aa3a-ea94398a58ad` | 30 → `3a8041eb-e6ee-4f79-bd97-f923eece6300` |
| Fundal 4K (job) | `b3e30847-4eea-4312-a5e0-d4a041a94caf` | `e08cf0cc-63f8-4d19-965f-684ada0ad547` |
| Costum față / gluga sus / pungă (job) | `5c0ca171…` / `b6395228…` / `efc412bb…` | `65d1af5f…` / `25f3dfda…` / `82ccc255…` |
| Video Genjutsu 720p (job) | `26796f7c-4c07-4847-81c4-0728a27e7445` | `9cf0c899-d48a-4e70-8685-d4a8e0fc98c1` |

Turcoaz v1: cost real 139,5 credite. Lecție: Genjutsu sare peste un prim cadru sub ~0,5 s → se reface în ffmpeg (lessons `l16`).

## Turcoaz v2 / v3 (2 dec)
Montaj (același la v2 și v3), din clipul brut + ultimul cadru generat separat:
`[hook = brut 15,417–16,542 accelerat 2,41x] + [brut 0–15,333] + [ultimul cadru accelerat 2,3x, ținut la 2,05 s]`, sunet = reelul original.
- v2: brut job `07b79950…`, ultimul cadru `517286d4…`, fundal `refs/bg-terrace-v2.jpg` (aproape identic — respins: „trebe diferit”).
- v3: brut job `0551500f-682e-4749-81e5-e46f84d68852`, ultimul cadru `39aa7640-818d-4e05-b4de-96a7b0086dc3`, fundal `refs/bg-terrace-v3-A.jpg` (job `c746e63f…`), cadre-cheie apă job `de452d06…` / `3c7d684b…`, costum față v2 job `88294d99…`.

## Postare (2 dec) — brand Frost Femme
Szasz: se postează pe Frost Femme, un singur brand cu halatele. Descriere (ipoteză până la cifre):

```
I poured a whole bottle of water on it… and it just rolled off 💧

One piece, zips up in seconds, hood big enough to hide in ❄️
New at Frost Femme, just in time for Christmas.

Comment "SKI" and I'll send you the link 🎿

#frostfemme #skisuit #skioutfit #winteroutfit #christmasgift #giftsforher
```
