import html, sys, os, io, base64
from PIL import Image
OUT_MD, OUT_HTML, IMG = sys.argv[1], sys.argv[2], sys.argv[3]
e = html.escape
AE = "https://www.aliexpress.us/item/%s.html"
DATE = "2 Dec 2026"

DEMAND = [
 ("Waffle button-neck pullover", "$35", "35,900"),
 ("Batwing sweater", "$33", "29,400"),
 ("Ruffle-sleeve V-neck blouse", "$24", "26,500"),
 ("Leopard print jumpsuit", "$27", "21,400"),
 ("Fleece top and pants set", "$50", "20,300"),
 ("Oversized corduroy sweatshirt", "$47", "18,500"),
 ("V-neck tunic", "$24 to $26", "10,700 to 12,500"),
 ("Plaid vest coat", "$28", "12,300"),
 ("Boho overall jumpsuit", "$30", "12,200"),
 ("Pull-on wide-leg jeans with pockets", "$52", "12,100"),
 ("Mock-neck sweater and pants set", "$49", "11,100"),
 ("Kimono cardigan", "$56", "10,400"),
]
HOOKS = [
 ("Stop Looking. Start Wearing. Every style in sizes 00-40.", "171 days"),
 ("Everything actually fit me!", "93 days"),
 ("Our Viral Pant Is Back", "97 days"),
 ("Same dresses, different body shapes", "40 days"),
 ("Built for Big Boobs", "135 days, a T-shirt brand"),
 ("Our design process starts and ends with Curves.", "309 days"),
]
# name, img, unique, demand, supplier, sell, hook, see, risk, links
P = [
 ("Pull-On Jeans That Look Like Real Denim", "stretchjeans.jpg",
  "No button and no zip. A hand pulls the waistband wide open, lets go, and they look like ordinary jeans.",
  "Pull-on wide-leg jeans with pockets: 12,100 sold at $52 on TikTok Shop. 'Our Viral Pant Is Back' ran 97 days on Meta.",
  "AliExpress: stretch-waist straight jeans at $19.18, 130 orders, 4.8. Factory (Made-in-China): Dongguan Xixiang lists plus-size stretch jeans as private label, OEM and ODM at $6.99 to $13.99, minimum 50 pieces.",
  "$49 to $55",
  "I have not buttoned a pair of jeans since March",
  "She pulls the waistband out with one hand, steps in, sits down on the floor to play with the dog. No tugging, no lying on the bed.",
  "Jeans are the hardest fit of all: length and rise differ per body. The AliExpress listing says 'stretch waist', not 'pull-on'; a sample must confirm it.",
  [("AliExpress, $19.18", "3256805315175865")]),
 ("The Gala Dress With Pockets", "formalpocket.jpg",
  "It looks like an evening dress until both hands disappear into the pockets.",
  "Plus-size dresses on TikTok Shop: 5,900 to 7,400 sold per listing at $20 to $31. 'Plus Size Wedding Guest Dresses' is a running ad theme on Meta.",
  "AliExpress: black midi with a rose detail and pockets at $19.75, 124 orders, 4.3; red sparkle dress with a knot front and pockets at $18.52, 148 orders, 4.5.",
  "$49 to $59",
  "The invitation said formal. The dress has POCKETS.",
  "Wedding table, she stands up, slides both hands into the pockets, the friend next to her grabs the fabric to check.",
  "Ratings of 4.3 and 4.5 are at or under our 4.5 rule. Occasion dresses are returned more often when the fit is off.",
  [("Black rose dress", "3256812208848763"), ("Red sparkle dress", "3256809802004791")]),
 ("One Dress, Worn Many Ways", None,
  "A long dress with two wide straps that tie into a halter, one shoulder, a wrap, a bandeau: a transformation in every cut of the video.",
  "Not measured on the pages we could read. Wedding-guest dresses are a steady Meta ad theme for plus-size brands.",
  "Factory (Made-in-China): Dongguan Xiuyu lists a plus-size modest convertible long infinity dress at $11.80 to $13.80, minimum 100 pieces. AliExpress shows only bridal or club versions.",
  "$59 to $69",
  "Four weddings this year. One dress.",
  "Same woman, same dress, four fast changes of the straps, four different looks.",
  "No demand number yet and no photo good enough to show. Needs 100 pieces up front, so it is not a first test.",
  []),
 ("The Matching Knit Set", "batwingset.jpg",
  "One decision instead of two: loose top and wide trousers in the same ribbed knit, with an elastic waist.",
  "Sets are the most common plus-size item on TikTok Shop: fleece set 20,300 sold at $50, sweater set 11,100 at $49.",
  "AliExpress: textured batwing tee and elastic-waist trousers at $15.79, 57 orders, 4.8.",
  "$49",
  "I look like I tried. I did not.",
  "She pulls it from a drawer already folded together, puts it on in ten seconds, walks out with a coffee.",
  "Low order count at the supplier. The 'unique' part is weaker here than on the jeans or the pocket dress.",
  [("AliExpress, $15.79", "3256809496626789")]),
 ("Wide-Leg Jumpsuit With Pockets", "pocketjumpsuit.jpg",
  "One piece, deep pockets, and it hangs straight from the shoulders, so nothing clings.",
  "Jumpsuits: 21,400 sold (leopard print, $27) and 12,200 (boho overall, $30) on TikTok Shop.",
  "AliExpress: solid jumpsuit with pockets, sizes 0XL to 5XL, $16.48, 49 orders, 5.0.",
  "$39 to $45",
  "It is one piece. It has pockets. I own it in three colours.",
  "She steps into it, pulls two straps up, hands in pockets, turns once.",
  "Torso length decides whether a jumpsuit fits. A leopard print version would match the best seller but needs a supplier.",
  [("AliExpress, $16.48", "3256810272059311")]),
 ("Leopard Panel Maxi Dress", "leopardmaxi.png",
  "Black down the middle, leopard panels at the sides: the vertical lines make the body read longer.",
  "Plus-size dresses 5,900 to 7,400 sold per listing on TikTok Shop; leopard is the print on the top jumpsuit.",
  "AliExpress: long-sleeve maxi with leopard panels at $21.39, 100 orders, 4.5.",
  "$49 to $55",
  "Same me. Different lines.",
  "She holds a plain dress up to herself, then this one, in the same mirror. No body 'before and after', only the two dresses.",
  "We may show how the dress looks, never promise it makes anyone slimmer.",
  [("AliExpress, $21.39", "3256811753884683")]),
 ("The Cape Blouse", "capeblouse.jpg",
  "Loose wings that cover the upper arm and float when she moves.",
  "Tunics and loose tops are the widest plus-size category on TikTok Shop: 10,700 to 35,900 sold per listing at $24 to $35.",
  "AliExpress: cape blouse in sizes 6XL to 7XL at $21.06, 50 orders, 5.0. Factory (Made-in-China): Hangzhou Weimei lists plus-size tunic blouses at $7 to $9 from a single piece.",
  "$35 to $39",
  "The top I wear when I do not want to think about my arms",
  "Sleeveless top in the mirror, a sigh, then the cape blouse and a twirl in the hallway.",
  "Under our $38.99 rule unless sold with a second colour. Simple shape, easy for anyone to copy.",
  [("AliExpress, $21.06", "3256804179434678")]),
 ("Long Cable Cardigan", "longcardigan.jpg",
  "Knee-length chunky knit with a hood: a coat that feels like a blanket.",
  "Kimono cardigan 10,400 sold at $56 and plaid vest coat 12,300 at $28 on TikTok Shop.",
  "AliExpress: long knitted cardigan, sizes S to 5XL, $14.36, 130 orders, 4.3.",
  "$49",
  "My husband thinks I bought a coat. It is a blanket with buttons.",
  "She wraps it round herself on the porch with a mug, hood up.",
  "Rating 4.3, under our 4.5 rule. Winter only. Nothing unique about it beyond size range.",
  [("AliExpress, $14.36", "3256806677734484")]),
]
FACT = [
 ("Dongguan Xixiang E-Commerce (Guangdong)", "Plus-size stretch jeans; titles say Private Label, OEM, ODM", "$6.99 to $13.99", "50 pieces"),
 ("Dongguan Xiuyu Fashion Garment (Guangdong)", "Plus-size convertible infinity dress; floral dresses", "$6.45 to $13.80", "100 pieces"),
 ("Hangzhou Weimei Garments (Zhejiang)", "Plus-size tunics, blouses and dresses", "$6 to $9", "1 piece"),
 ("Dongguan Tinglu Apparel (Guangdong)", "Linen tunic, titled OEM Custom", "$16.10 to $18.10", "50 pieces"),
 ("Quanzhou Gaomei Trading (Fujian)", "Pleated plus-size party dress; two-piece set", "$33 to $36", "5 to 50 pieces"),
]

def datauri(n):
    im = Image.open(os.path.join(IMG, n)).convert("RGB").resize((420, 420), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "WEBP", quality=74)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()

# ---------- markdown (Romanian) ----------
md = [f"# Brand de haine plus size — cercetare și colecție de pornire ({DATE})\n",
 "Regulile lui Szasz: țintă femei 35+ (aici: femei plus size), haine frumoase, și MEREU ceva unic care se vede în video. Totul e ipoteză până la cifrele noastre.\n",
 "## Cererea (TikTok Shop SUA, bucăți vândute pe listare, cumulat; cifrele paginilor, nu ale noastre)\n",
 "| Piesă | Preț | Bucăți |", "|---|---|---|"]
md += [f"| {a} | {b} | {c} |" for a, b, c in DEMAND]
md += ["\n## Cârligele reclamelor care țin pe Meta (20 de branduri plus size; reclama mediană rulează 47 de zile)\n"]
md += [f"- \"{h}\" — {d}" for h, d in HOOKS]
md += ["\n## Colecția de pornire propusă (8 piese)\n"]
for i, (n, img, uniq, dem, sup, sell, hook, see, risk, links) in enumerate(P, 1):
    md += [f"### {i}. {n} — preț propus {sell}\n", f"Unicul care se vede: {uniq}\n", f"Cerere: {dem}\n", f"Furnizor: {sup}\n",
           f"Hook (EN): \"{hook}\" — {see}\n", f"Riscuri: {risk}\n",
           ("Linkuri: " + " · ".join(f"[{t}]({AE % k})" for t, k in links) + "\n") if links else ""]
md += ["## Fabrici (Made-in-China, prețuri de pe paginile de căutare, neverificate pe pagina produsului)\n", "| Fabrică | Ce face | Preț | Comandă minimă |", "|---|---|---|---|"]
md += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in FACT]
md += ["\n## De știut\n",
 "- AliExpress e slab pentru plus size: 50–300 de comenzi pe listare, multe de la magazine cu marcă proprie.",
 "- Rata de retur la haine cumpărate online în SUA: 24,4% (cifra sursei); mărimea e motivul nr. 1.",
 "- Alibaba, 1688, DHgate, Amazon, Shein și Meta Ad Library nu se pot citi de aici.",
 "- Două drumuri: (A) test fără stoc cu piesele de pe AliExpress; (B) marcă proprie la fabrică, cu comandă minimă de 50–100 de bucăți pe model."]
open(OUT_MD, "w").write("\n".join(md))

# ---------- html (English UI) ----------
cards = []
for i, (n, img, uniq, dem, sup, sell, hook, see, risk, links) in enumerate(P, 1):
    pic = f'<img src="{datauri(img)}" alt="{e(n)}, supplier photo" width="420" height="420" loading="lazy">' if img else '<div class="nopic">No usable photo yet</div>'
    lk = "".join(f'<a href="{AE % k}" target="_blank" rel="noopener">{e(t)}</a>' for t, k in links)
    cards.append(f'''<article class="card">{pic}<div class="body">
<div class="line"><span class="rank">{i}</span><span class="price">{e(sell)}</span></div>
<h3>{e(n)}</h3>
<p class="uniq"><span class="lab">The unique thing you see</span>{e(uniq)}</p>
<p><span class="lab">Demand</span>{e(dem)}</p>
<p><span class="lab">Supplier</span>{e(sup)}</p>
<div class="hook"><span class="lab">Video idea</span><q>{e(hook)}</q><span>{e(see)}</span></div>
<p><span class="lab">Risks</span>{e(risk)}</p>
{('<div class="links"><span class="lab">Listings</span>' + lk + '</div>') if lk else ''}
</div></article>''')
dem_rows = "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td><td class='num'>{e(c)}</td></tr>" for a, b, c in DEMAND)
hook_rows = "".join(f"<li><q>{e(h)}</q><span>{e(d)}</span></li>" for h, d in HOOKS)
fact_rows = "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td><td>{e(d)}</td></tr>" for a, b, c, d in FACT)
page = f'''<title>Plus-Size Brand Plan</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,700&family=Inter:wght@400;500;600&display=swap">
<style>
/* layout: verdict header, demand table beside ad hooks, then the 8-piece starting collection as photo cards, then factories and the open decisions */
:root{{--bg:#f7f3f4;--surface:#ffffff;--ink:#2a1a22;--muted:#6d5a63;--line:#e4d8dd;--plum:#7a2850;--teal:#1f6f6b;--soft:#f0e6ea;
--display:"Fraunces",Georgia,serif;--body:"Inter",system-ui,sans-serif}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#170f13;--surface:#21161b;--ink:#f1e6ea;--muted:#b39da7;--line:#3a2a31;--plum:#e58fb6;--teal:#6fcac4;--soft:#2a1c22;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#170f13;--surface:#21161b;--ink:#f1e6ea;--muted:#b39da7;--line:#3a2a31;--plum:#e58fb6;--teal:#6fcac4;--soft:#2a1c22;color-scheme:dark}}
body{{background:var(--bg);color:var(--ink);font-family:var(--body);font-size:15px;line-height:1.55}}
.wrap{{max-width:1180px;margin:0 auto;padding-block:30px 60px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));display:flex;flex-direction:column;gap:26px}}
.kicker{{font-size:12px;letter-spacing:.09em;text-transform:uppercase;color:var(--plum);font-weight:600}}
h1{{font:700 clamp(28px,4.4vw,44px)/1.08 var(--display);margin:4px 0 0;text-wrap:balance}}
h2{{font:700 22px/1.2 var(--display);margin:0 0 10px;text-wrap:balance}}
h3{{font:700 19px/1.2 var(--display);margin:0;text-wrap:balance}}
.lede{{max-width:68ch;color:var(--muted);margin:0}}
p{{margin:0}}
.two{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:22px;align-items:start}}
.tw{{overflow-x:auto}}
table{{border-collapse:collapse;width:100%;font-size:14px}}
th{{text-align:left;font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);font-weight:600;padding:6px 10px 6px 0;border-bottom:1px solid var(--line)}}
td{{padding:7px 10px 7px 0;border-bottom:1px solid var(--line);vertical-align:top}}
.num{{font-variant-numeric:tabular-nums;font-weight:600;white-space:nowrap}}
.hooks{{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px}}
.hooks q,.hook q{{display:block;font:500 17px/1.3 var(--display);quotes:"\\201C" "\\201D"}}
.hooks span,.hook span{{font-size:13px;color:var(--muted)}}
.note{{border-left:3px solid var(--teal);padding:2px 0 2px 12px;color:var(--muted);font-size:13.5px;max-width:84ch}}
.note b{{color:var(--ink)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,520px),1fr));gap:18px;align-items:start}}
.card{{background:var(--surface);border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;gap:0;min-width:0}}
.card img,.nopic{{width:190px;flex:none;align-self:stretch;object-fit:cover;background:var(--soft);min-height:190px}}
.nopic{{display:grid;place-items:center;color:var(--muted);font-size:13px;text-align:center;padding:10px}}
.body{{padding:14px 16px;display:flex;flex-direction:column;gap:9px;min-width:0;font-size:13.5px}}
.line{{display:flex;justify-content:space-between;align-items:center}}
.rank{{font:700 14px var(--body);color:var(--muted);border:1px solid var(--line);border-radius:6px;min-width:28px;height:26px;display:grid;place-items:center}}
.price{{font:700 17px var(--display);color:var(--plum);font-variant-numeric:tabular-nums}}
.lab{{display:block;font-size:11px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:1px}}
.uniq{{font-size:14.5px;font-weight:500;background:var(--soft);border-radius:8px;padding:8px 10px}}
.links{{display:flex;flex-wrap:wrap;gap:4px 14px}} .links .lab{{flex-basis:100%}}
a{{color:var(--teal);text-underline-offset:2px}} a:focus-visible{{outline:2px solid var(--plum);outline-offset:2px}}
.paths{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:14px}}
.path{{background:var(--soft);border-radius:12px;padding:14px 16px;font-size:14px}} .path b{{font:700 17px var(--display);display:block;margin-bottom:4px}}
footer{{color:var(--muted);font-size:13px;max-width:84ch}}
@media (max-width:560px){{.card{{flex-direction:column}} .card img,.nopic{{width:100%;height:260px}}}}
</style>
<div class="wrap">
<div><div class="kicker">Brand research · plus-size women · {DATE}</div><h1>Beautiful plus-size clothes, each with one thing you can see</h1></div>
<p class="lede">The demand is real and it is large: single plus-size listings on TikTok Shop US show 10,000 to 36,000 units sold. What follows is where that demand sits, what the long-running ads say, and a first collection of eight pieces. Every piece is chosen for one visible reason to stop scrolling. Nothing here has our own sales numbers yet.</p>
<div class="two">
<section><h2>What plus-size women are buying</h2><div class="tw"><table><thead><tr><th>Piece</th><th>Price</th><th>Units sold</th></tr></thead><tbody>{dem_rows}</tbody></table></div></section>
<section><h2>What the long-running ads say</h2><ul class="hooks">{hook_rows}</ul></section>
</div>
<p class="note"><b>How to read this.</b> Units are cumulative counts shown on TikTok Shop US listing pages; most prices sit between $20 and $60. The ad lines come from a public analysis of 20 plus-size brands in the Meta Ad Library, where the median ad ran 47 days. The ads that last talk about fit, not about the pattern of the fabric. None of these sources states the buyers' age.</p>
<section><h2>The starting collection</h2><div class="grid">{''.join(cards)}</div></section>
<section><h2>Factories that make these</h2><div class="tw"><table><thead><tr><th>Factory</th><th>What they list</th><th>Price</th><th>Minimum order</th></tr></thead><tbody>{fact_rows}</tbody></table></div></section>
<section><h2>Two ways to start</h2><div class="paths">
<div class="path"><b>Test first, no stock</b>Sell the AliExpress pieces above one by one, with our videos. Cheap to try and slow to ship; the garments carry no label of ours. It tells us which pieces women actually buy.</div>
<div class="path"><b>Own label from a factory</b>Order 50 to 100 pieces per style with our label and our size chart. Better margin ($7 to $14 per piece) and a real brand, but money sits in stock before the first sale.</div>
</div></section>
<p class="note"><b>Know before starting.</b> One source puts the US return rate for clothes bought online at 24.4%, with size as the first reason. A size chart in inches, the model's height and size on every photo, and a clear exchange policy matter as much as the video. AliExpress is a weak supplier for this category: 50 to 300 orders per listing, many from shops with their own label. Alibaba, 1688, DHgate, Amazon, Shein and the Meta Ad Library cannot be read from here, so factory prices are from Made-in-China search pages and not yet confirmed on the product pages.</p>
<footer>Sources: TikTok Shop US listing pages (plus-size tunic, plus-size outfits, clothes for women plus size); Sprites plus-size ads analysis; AdDogs clothing ad examples; AliExpress and Made-in-China search pages, read on {DATE}. Photos are the suppliers' own listing photos.</footer>
</div>'''
open(OUT_HTML, "w").write(page)
print(len(page) // 1024, "KB")
